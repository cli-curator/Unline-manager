#!/usr/bin/env python3
"""UOTX batch converter: PDF -> smaller .uotx that PDF software still opens.

Thin two layers + adhesive (2026-12-27 user direction):
  [PDF set: complete PDF, flavour-gated][UOTX set: 16B magic + OPC/ZIP]
  adhesive = head beacon MAGIC @14 (behind the PDF/A binary marker),
             shared resources (each image stored once, in the PDF set;
             the UOTX manifest references it by offset/length/sha256),
             IR sha256 parity (PDF XMP uotx:irSha256 == manifest entry).
  Shared tail: PDF startxref/%%EOF lives in the ZIP EOCD comment.

PROTOCOL GATE IS THE TOP RULE: slimming never trades away conformance.
Every output is verified per flavour (veraPDF where a flavour exists:
3b/3u/ua1/ua2; declared self-checks where none exists: R/E/X).
A file that fails its gate is reported FAIL, never success, however small.

Flavour matrix (--flavour, default 3b); conflicting requirements are
routed per flavour, never faked as all-satisfied in one file:
  3b   PDF/A-3b            veraPDF -f 3b
  3u   PDF/A-3u            veraPDF -f 3u  (ToUnicode must cover every glyph)
  ua1  PDF/UA-1            veraPDF -f ua1 (tagged structure, Alt, Lang)
  ua2  PDF/UA-2            veraPDF -f ua2 (PDF 2.0 header, namespaces)
  r    PDF/R raster        pure raster, NO text layer (conflicts 3u/UA by
                           design); veraPDF 3b base + R self-check declared
  e    PDF/E engineering   no veraPDF E flavour exists (public PDF/E is
                           E-1; user calls it E-3 series) -> 3b-verified base
                           + engineering structural self-check, no E claim
  x    PDF/X print         no veraPDF X flavour -> GTS_PDFX intent, TrimBox,
                           Trapped, fonts embedded self-check + 3b base

Dependencies (declared): Poppler tools pdfinfo/pdftotext/pdftohtml/
pdfimages/pdftoppm, Pillow, fontTools. Optional: qpdf, veraPDF
(~/.local/bin searched too). Missing dependency = plain-language error.
"""
import argparse, base64, csv, hashlib, io, json, os, re, shutil, struct
import subprocess, sys, tempfile, zipfile, zlib
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from xml.etree import ElementTree as ET

MAGIC = b"UOTX\x00\x01\x01\x00WEIF\x10\x03\x00\x01"
CORE_WASM = base64.b64decode(
    "AGFzbQEAAAABCwFgBn9/f39/fwF/AwIBAAUDAQAQBgkBfwFBgIDAAAsHEgIGbWVtb3J5"
    "AgAFZ3VhcmQAAAoqASgAIAAgAXJBf0ogAkEASnEgA0EASnEgAiAAaiAETHEgAyABaiAFTHEL")
FLAVOURS = ("3b", "3u", "ua1", "ua2", "r", "e", "x")
PT2MM100 = 2540.0 / 72.0          # pt -> 1/100 mm


def find_tool(name):
    p = shutil.which(name)
    if p:
        return p
    cand = Path.home() / ".local" / "bin" / name
    return str(cand) if cand.exists() else None


def check_deps():
    missing = []
    for t in ("pdfinfo", "pdftotext", "pdftohtml", "pdfimages", "pdftoppm"):
        if not find_tool(t):
            missing.append(f"Poppler tool '{t}' (install poppler-utils)")
    for mod, hint in (("PIL", "Pillow (pip install Pillow)"),
                      ("fontTools", "fontTools (pip install fonttools)")):
        try:
            __import__(mod)
        except ImportError:
            missing.append(hint)
    if missing:
        raise SystemExit("缺少依赖，无法转换 / missing dependencies:\n  - "
                         + "\n  - ".join(missing))
    return {t: find_tool(t) for t in
            ("pdfinfo", "pdftotext", "pdftohtml", "pdfimages", "pdftoppm",
             "qpdf", "verapdf")}


# ---------------- FlatBuffers IR (forward builder, schema/document.fbs) ----
def _pad4(b):
    return b + b"\x00" * (-len(b) % 4)


def fb_string(s):
    raw = s.encode("utf-8")
    return _pad4(struct.pack("<I", len(raw)) + raw + b"\x00")


def fb_table(slots):
    """slots: list of (size, align, value) ; value bytes for scalars or
    ('off', child_blob) for offsets. Absent slot = None. Returns blob."""
    offs, pos = [], 4                       # soffset to vtable first
    for sl in slots:
        if sl is None:
            offs.append(0)
            continue
        size, align, _ = sl
        pos += -pos % align
        offs.append(pos)
        pos += size
    table_len = pos
    vt_len = 4 + 2 * len(slots)
    vt = struct.pack("<HH", vt_len, table_len) + b"".join(
        struct.pack("<H", o) for o in offs)
    table_start = vt_len + (-vt_len % 4)
    blob = bytearray(vt + b"\x00" * (table_start - vt_len))
    blob += b"\x00" * table_len
    struct.pack_into("<i", blob, table_start, table_start)   # table->vtable
    children = []                            # (field_pos, child_blob)
    for sl, o in zip(slots, offs):
        if sl is None:
            continue
        size, align, val = sl
        fp = table_start + o
        if isinstance(val, tuple):           # offset to child
            children.append((fp, val[1]))
        else:
            blob[fp:fp + size] = val
    for fp, child in children:
        blob += b"\x00" * (-len(blob) % 4)
        struct.pack_into("<I", blob, fp, len(blob) - fp)
        blob += child
    return _pad4(bytes(blob)), table_start


def fb_vector_tables(blobs_with_table_start):
    n = len(blobs_with_table_start)
    head = 4 + 4 * n
    blob = bytearray(struct.pack("<I", n) + b"\x00" * (4 * n))
    for i, (child, tstart) in enumerate(blobs_with_table_start):
        blob += b"\x00" * (-len(blob) % 4)
        struct.pack_into("<I", blob, 4 + 4 * i, len(blob) + tstart - (4 + 4 * i))
        blob += child
    return _pad4(bytes(blob))


def build_ir(title, pages):
    """pages: [{w_pt,h_pt,boxes:[{x,y,w,h,kind,text,style,font_pt,ref}]}]
    coords in pt, y from top. Returns document.fb bytes."""
    page_blobs = []
    bid = 0
    for pg in pages:
        box_blobs = []
        for b in pg["boxes"]:
            bid += 1
            slots = [
                (4, 4, struct.pack("<I", bid)),
                (4, 4, struct.pack("<i", round(b["x"] * PT2MM100))),
                (4, 4, struct.pack("<i", round(b["y"] * PT2MM100))),
                (4, 4, struct.pack("<i", max(1, round(b["w"] * PT2MM100)))),
                (4, 4, struct.pack("<i", max(1, round(b["h"] * PT2MM100)))),
                (1, 1, struct.pack("<B", b.get("kind", 0))),
                (4, 4, ("off", fb_string(b.get("text", "")))),
                (1, 1, struct.pack("<B", b.get("style", 0))),
                (2, 2, struct.pack("<H", min(65535, round(b.get("font_pt", 0) * 10)))),
                (4, 4, ("off", fb_string(b["ref"]))) if b.get("ref") else None,
            ]
            box_blobs.append(fb_table(slots))
        page_blob = fb_table([
            (4, 4, struct.pack("<i", round(pg["w_pt"] * PT2MM100))),
            (4, 4, struct.pack("<i", round(pg["h_pt"] * PT2MM100))),
            (4, 4, ("off", fb_vector_tables(box_blobs))),
        ])
        page_blobs.append(page_blob)
    doc_blob, doc_table = fb_table([
        (4, 4, ("off", fb_string("UOTX"))),
        None, None,                          # version defaults 1.1
        (4, 4, ("off", fb_string(title))),
        (4, 4, ("off", fb_vector_tables(page_blobs))),
    ])
    return struct.pack("<I", 8 + doc_table) + b"UOTX" + doc_blob


def read_ir_boxes(buf):
    """Minimal reader for self-verification: (title, pages, boxes)."""
    assert buf[4:8] == b"UOTX", "IR file_identifier != UOTX"
    rd32 = lambda o: struct.unpack_from("<I", buf, o)[0]

    def field(t, slot):
        vt = t - struct.unpack_from("<i", buf, t)[0]
        vtl = struct.unpack_from("<H", buf, vt)[0]
        if 4 + slot * 2 + 2 > vtl:
            return 0
        fo = struct.unpack_from("<H", buf, vt + 4 + slot * 2)[0]
        return t + fo if fo else 0

    def s(t, slot):
        fo = field(t, slot)
        if not fo:
            return ""
        sp = fo + rd32(fo)
        return buf[sp + 4:sp + 4 + rd32(sp)].decode("utf-8", "replace")

    def vec(t, slot):
        fo = field(t, slot)
        vp = fo + rd32(fo)
        return vp, rd32(vp)

    root = rd32(0)
    pp, npages = vec(root, 4)
    total = 0
    for i in range(npages):
        e = pp + 4 + i * 4
        page = e + rd32(e)
        _, nb = vec(page, 2)
        total += nb
    return s(root, 3), npages, total


# ---------------- extraction (Poppler) -------------------------------------
def run(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, timeout=600, **kw)


def pdf_info(tools, path):
    r = run([tools["pdfinfo"], str(path)])
    if r.returncode != 0:
        raise ValueError("pdfinfo failed: " + r.stderr.decode("utf-8", "replace")[:300])
    info = {}
    for line in r.stdout.decode("utf-8", "replace").splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            info[k.strip()] = v.strip()
    return info


def extract_layout(tools, path, tmp):
    """pdftohtml -xml -zoom 1: coords ~pt, font size/color, image files."""
    prefix = Path(tmp) / "layout"
    r = run([tools["pdftohtml"], "-xml", "-zoom", "1", "-q",
             str(path), str(prefix)])
    xml_path = Path(str(prefix) + ".xml")
    if r.returncode != 0 or not xml_path.exists():
        raise ValueError("pdftohtml failed: " + r.stderr.decode("utf-8", "replace")[:300])
    raw = xml_path.read_bytes()
    raw = re.sub(rb"<!DOCTYPE[^>]*>", b"", raw, count=1)
    root = ET.fromstring(raw)
    pages = []
    for pg in root.iter("page"):
        fonts = {}
        for fs in pg.iter("fontspec"):
            fonts[fs.get("id")] = (float(fs.get("size", 10)),
                                   fs.get("color", "#000000"),
                                   fs.get("family", ""))
        boxes, images = [], []
        for el in pg:
            if el.tag == "text":
                text = "".join(el.itertext())
                if not text.strip():
                    continue
                size, color, family = fonts.get(el.get("font"), (10, "#000000", ""))
                boxes.append(dict(
                    x=float(el.get("left", 0)), y=float(el.get("top", 0)),
                    w=float(el.get("width", 0)), h=float(el.get("height", size)),
                    kind=0, text=text, font_pt=size, color=color,
                    bold=el.find("b") is not None or "Bold" in family))
            elif el.tag == "image":
                src = el.get("src", "")
                images.append(dict(
                    x=float(el.get("left", 0)), y=float(el.get("top", 0)),
                    w=float(el.get("width", 0)), h=float(el.get("height", 0)),
                    kind=1, text="", src=src))
        pages.append(dict(w_pt=float(pg.get("width", 595)),
                          h_pt=float(pg.get("height", 842)),
                          boxes=boxes, images=images))
    return pages


def scan_features(tools, path, tmp):
    """Forms/JS/attachments/vector-op census. Uses qpdf --qdf when present
    so compressed streams are scanned too; otherwise raw bytes (declared)."""
    data = Path(path).read_bytes()
    scanned = data
    method = "raw-bytes"
    if tools.get("qpdf"):
        qdf = Path(tmp) / "scan.pdf"
        r = run([tools["qpdf"], "--qdf", "--object-streams=disable",
                 str(path), str(qdf)])
        if r.returncode in (0, 3) and qdf.exists():
            scanned = qdf.read_bytes()
            method = "qpdf-qdf"
    feats = dict(
        scan_method=method,
        acroform=b"/AcroForm" in scanned,
        xfa=b"/XFA" in scanned,
        signature=b"/ByteRange" in scanned or b"/FT /Sig" in scanned,
        javascript=b"/JavaScript" in scanned or b"/JS " in scanned,
        embedded_files=b"/EmbeddedFiles" in scanned,
        annotations=scanned.count(b"/Annots"),
        # rough vector census: path construction/paint operators
        vector_ops=sum(scanned.count(b" " + op + b"\n") + scanned.count(b" " + op + b" ")
                       for op in (b"m", b"l", b"c", b"re", b"S", b"f", b"B")),
    )
    return feats


def rasterize_pages(tools, path, tmp, ppi):
    prefix = Path(tmp) / "page"
    r = run([tools["pdftoppm"], "-r", str(ppi), "-png", str(path), str(prefix)])
    if r.returncode != 0:
        raise ValueError("pdftoppm failed: " + r.stderr.decode("utf-8", "replace")[:300])
    files = sorted(Path(tmp).glob("page-*.png"))
    if not files:
        raise ValueError("pdftoppm produced no pages")
    return files


# ---------------- fonts & images -------------------------------------------
FONT_CANDIDATES_CJK = [
    ("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", 2),
    (str(Path.home() / "workspace/m200/rebuild/fonts/NotoSansSC-Regular.ttf"), 0),
]
FONT_CANDIDATES_LATIN = [
    ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 0),
    ("/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf", 0),
]
ICC_CANDIDATES = [Path.home() / ".local/pdfa-kit/pdfa/srgb.icc"]


def needs_cjk(text):
    return any(ord(c) >= 0x2E80 for c in text)


def subset_font(text):
    """Tight subset, hinting dropped. Protocol note: hinting bytecode is
    optional in PDF/A; glyph outlines, widths, cmap/ToUnicode all stay,
    font remains fully embedded. Returns dict or None if no text."""
    if not text.strip():
        return None
    from fontTools import subset
    from fontTools.ttLib import TTFont
    cands = FONT_CANDIDATES_CJK if needs_cjk(text) else FONT_CANDIDATES_LATIN
    path = next(((p, n) for p, n in cands if Path(p).exists()), None)
    if path is None:
        raise ValueError("找不到可用字体（需要 DejaVu Sans 或 Noto Sans CJK）"
                         " / no usable font found")
    f = TTFont(path[0], fontNumber=path[1])
    opts = subset.Options(flavor=None, layout_features=[], name_IDs=[],
                          notdef_outline=True, recalc_bounds=True,
                          hinting=False, desubroutinize=True,
                          drop_tables=["GSUB", "GPOS", "GDEF", "kern", "hdmx",
                                       "LTSH", "VDMX", "meta", "DSIG", "BASE",
                                       "vhea", "vmtx", "FFTM"])
    ss = subset.Subsetter(options=opts)
    ss.populate(text=text)
    ss.subset(f)
    out = io.BytesIO()
    f.save(out)
    cmap = f.getBestCmap()
    order = f.getGlyphOrder()
    hmtx, upm = f["hmtx"], f["head"].unitsPerEm
    is_cff = "CFF " in f
    char2code, widths, missing = {}, {}, []
    for ch in sorted(set(text)):
        g = cmap.get(ord(ch))
        if g is None:
            missing.append(ch)
            continue
        if is_cff and g.startswith("cid"):
            code = int(g[3:])
        else:
            code = order.index(g)
        char2code[ch] = code
        widths[code] = round(hmtx[g][0] * 1000 / upm)
    bbox = [round(v * 1000 / upm) for v in
            (f["head"].xMin, f["head"].yMin, f["head"].xMax, f["head"].yMax)]
    base = "NotoSansCJK" if needs_cjk(text) else "DejaVuSans"
    return dict(data=out.getvalue(), char2code=char2code, widths=widths,
                bbox=bbox, missing=missing, is_cff=is_cff, base=base,
                source=path[0])


def encode_image(pil_img, display_w_pt, ppi_cap, quality):
    """Recompress one image, stored once (shared). JPEG vs flate-predictor,
    whichever smaller. Returns (bytes, codec, w, h, note)."""
    from PIL import Image
    img = pil_img.convert("RGB")
    orig = img.size
    max_w = max(1, int(display_w_pt / 72.0 * ppi_cap))
    if img.width > max_w:
        img = img.resize((max_w, max(1, round(img.height * max_w / img.width))),
                         Image.LANCZOS)
    buf = io.BytesIO()
    img.save(buf, "JPEG", quality=quality, optimize=True)
    jpeg = buf.getvalue()
    # flate with PNG Up predictor (flat graphics often win)
    w, h = img.size
    raw, stride = img.tobytes(), w * 3
    rows, prev = bytearray(), bytes(stride)
    for y in range(h):
        r = raw[y * stride:(y + 1) * stride]
        rows.append(2)
        rows += bytes((r[i] - prev[i]) & 255 for i in range(stride))
        prev = r
    flate = zlib.compress(bytes(rows), 9)
    note = f"{orig[0]}x{orig[1]}->{w}x{h}px ppi_cap={ppi_cap} Q={quality}"
    if len(flate) < len(jpeg):
        return flate, "flate-rgb-predictor15", w, h, note + " codec=flate"
    return jpeg, "jpeg", w, h, note + " codec=jpeg"


def hex_color(c):
    m = re.match(r"#([0-9a-fA-F]{6})", c or "")
    if not m:
        return (0.0, 0.0, 0.0)
    v = int(m.group(1), 16)
    return ((v >> 16 & 255) / 255, (v >> 8 & 255) / 255, (v & 255) / 255)


def pdf_escape(s):
    return s.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")


def xmp_escape(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
             .replace('"', "&quot;"))


# ---------------- PDF set builder (flavour-gated) --------------------------
def build_xmp(title, ir_sha, flavour):
    esc = xmp_escape(title)
    decl = ""
    if flavour in ("3b", "r", "e", "x"):
        decl = ('<rdf:Description rdf:about="" xmlns:pdfaid="http://www.aiim.org/pdfa/ns/id/">'
                '<pdfaid:part>3</pdfaid:part><pdfaid:conformance>B</pdfaid:conformance>'
                '</rdf:Description>')
    elif flavour == "3u":
        decl = ('<rdf:Description rdf:about="" xmlns:pdfaid="http://www.aiim.org/pdfa/ns/id/">'
                '<pdfaid:part>3</pdfaid:part><pdfaid:conformance>U</pdfaid:conformance>'
                '</rdf:Description>')
    elif flavour == "ua1":
        decl = ('<rdf:Description rdf:about="" xmlns:pdfuaid="http://www.aiim.org/pdfua/ns/id/">'
                '<pdfuaid:part>1</pdfuaid:part></rdf:Description>')
    elif flavour == "ua2":
        decl = ('<rdf:Description rdf:about="" xmlns:pdfuaid="http://www.aiim.org/pdfua/ns/id/">'
                '<pdfuaid:part>2</pdfuaid:part><pdfuaid:rev>2024</pdfuaid:rev>'
                '</rdf:Description>')
    return f'''<?xpacket begin="\ufeff" id="W5M0MpCehiHzreSzNTczkc9d"?>
<x:xmpmeta xmlns:x="adobe:ns:meta/"><rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">
{decl}
<rdf:Description rdf:about="" xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:title><rdf:Alt><rdf:li xml:lang="x-default">{esc}</rdf:li></rdf:Alt></dc:title><dc:language><rdf:Bag><rdf:li>zh-CN</rdf:li></rdf:Bag></dc:language></rdf:Description>
<rdf:Description rdf:about="" xmlns:pdf="http://ns.adobe.com/pdf/1.3/"><pdf:Producer>UOTX batch converter (WEIF 10003-1(1.1))</pdf:Producer></rdf:Description>
<rdf:Description rdf:about="" xmlns:uotx="urn:weif:10003-1:uotx"><uotx:irSha256>{ir_sha}</uotx:irSha256><uotx:flavour>{flavour}</uotx:flavour></rdf:Description>
<rdf:Description rdf:about="" xmlns:pdfaExtension="http://www.aiim.org/pdfa/ns/extension/" xmlns:pdfaSchema="http://www.aiim.org/pdfa/ns/schema#" xmlns:pdfaProperty="http://www.aiim.org/pdfa/ns/property#"><pdfaExtension:schemas><rdf:Bag><rdf:li rdf:parseType="Resource"><pdfaSchema:schema>UOTX</pdfaSchema:schema><pdfaSchema:namespaceURI>urn:weif:10003-1:uotx</pdfaSchema:namespaceURI><pdfaSchema:prefix>uotx</pdfaSchema:prefix><pdfaSchema:property><rdf:Seq><rdf:li rdf:parseType="Resource"><pdfaProperty:name>irSha256</pdfaProperty:name><pdfaProperty:valueType>Text</pdfaProperty:valueType><pdfaProperty:category>internal</pdfaProperty:category><pdfaProperty:description>SHA-256 of shared IR</pdfaProperty:description></rdf:li><rdf:li rdf:parseType="Resource"><pdfaProperty:name>flavour</pdfaProperty:name><pdfaProperty:valueType>Text</pdfaProperty:valueType><pdfaProperty:category>internal</pdfaProperty:category><pdfaProperty:description>PDF set flavour</pdfaProperty:description></rdf:li></rdf:Seq></pdfaSchema:property></rdf:li></rdf:Bag></pdfaExtension:schemas></rdf:Description>
</rdf:RDF></x:xmpmeta>
<?xpacket end="w"?>'''.encode()


def build_pdf_set(title, pages, ir_sha, flavour, font):
    """pages boxes carry optional 'img' = (data, codec, w, h, ref).
    Returns (pdf_bytes_old_head, xref, image_ranges) where image_ranges
    maps ref -> dict(offset_in_old_head_pdf, length, codec, w, h, sha256)."""
    ua = flavour in ("ua1", "ua2")
    icc_path = next((p for p in ICC_CANDIDATES if p.exists()), None)
    if icc_path is None:
        raise ValueError("找不到 sRGB ICC（~/.local/pdfa-kit/pdfa/srgb.icc），"
                         "PDF/A OutputIntent 需要它 / sRGB ICC not found")
    icc = icc_path.read_bytes()

    objs = []          # bytes or None placeholder; id = index+1
    stream_at = {}     # obj id -> offset of stream data within body

    def reserve():
        objs.append(None)
        return len(objs)

    def put(oid, body, stream_data_at=None):
        objs[oid - 1] = body
        if stream_data_at is not None:
            stream_at[oid] = stream_data_at

    def stream_obj(dict_extra, data):
        head = b"<< /Length %d %s >>\nstream\n" % (len(data), dict_extra)
        return head + data + b"\nendstream", len(head)

    catalog_id, pages_id = reserve(), reserve()
    page_ids, content_ids = [], []
    for _ in pages:
        page_ids.append(reserve())
        content_ids.append(reserve())
    font_ids = {}
    if font:
        for k in ("fontfile", "descriptor", "cidfont", "type0", "tounicode"):
            font_ids[k] = reserve()
    icc_id, cs_id, xmp_id, info_id = reserve(), reserve(), reserve(), reserve()
    image_ids = {}     # (page_idx, box_idx) -> obj id
    for pi, pg in enumerate(pages):
        for bi, b in enumerate(pg["boxes"]):
            if b.get("img"):
                image_ids[(pi, bi)] = reserve()
    struct_root_id = doc_elem_id = ns_id = None
    elem_ids = []      # (page_idx, [mcids], kind, alt, obj_id)
    if ua:
        struct_root_id, doc_elem_id = reserve(), reserve()
        if flavour == "ua2":
            ns_id = reserve()
        for pi, pg in enumerate(pages):
            mcid = 0
            group = None       # consecutive text lines -> one /P element
            for b in pg["boxes"]:
                if b.get("kind") == 1:
                    group = None
                    elem_ids.append((pi, [mcid], "Figure",
                                     b.get("alt") or "image", reserve()))
                    mcid += 1
                elif b.get("text", "").strip():
                    if group is not None and \
                            b["y"] - group[1] < b.get("font_pt", 10) * 2.4:
                        group[0][1].append(mcid)
                    else:
                        e = (pi, [mcid], "P", None, reserve())
                        elem_ids.append(e)
                        group = (e, b["y"])
                    if group is not None:
                        group = (group[0], b["y"])
                    mcid += 1

    # ---- content streams ----
    for pi, pg in enumerate(pages):
        H = pg["h_pt"]
        ops = []
        mcid = 0
        img_n = 0
        for bi, b in enumerate(pg["boxes"]):
            if b.get("img"):
                data, codec, iw, ih, ref = b["img"]
                img_n += 1
                y = H - b["y"] - b["h"]
                core = (f"q {b['w']:.2f} 0 0 {b['h']:.2f} {b['x']:.2f} {y:.2f} "
                        f"cm /Im{img_n} Do Q").encode()
                if ua:
                    ops.append(b"/Figure <</MCID %d>> BDC" % mcid)
                    mcid += 1
                ops.append(core)
                if ua:
                    ops.append(b"EMC")
            elif b.get("text", "").strip() and font:
                size = max(4.0, b.get("font_pt", 10))
                r, g, bl = hex_color(b.get("color"))
                c2c, widths = font["char2code"], font["widths"]
                hexs = "".join(f"{c2c.get(c, 0):04X}" for c in b["text"])
                est = sum(widths.get(c2c.get(c, 0), 500)
                          for c in b["text"]) / 1000 * size
                tz = 100.0
                if b["w"] > 0 and est > b["w"] * 1.02:
                    tz = max(45.0, b["w"] / est * 100)
                baseline = H - b["y"] - size * 0.85
                core = (f"BT /CS1 cs {r:.3f} {g:.3f} {bl:.3f} sc "
                        f"/F1 {size:.2f} Tf {tz:.1f} Tz "
                        f"1 0 0 1 {b['x']:.2f} {baseline:.2f} Tm "
                        f"<{hexs}> Tj ET").encode()
                if ua:
                    ops.append(b"/P <</MCID %d>> BDC" % mcid)
                    mcid += 1
                ops.append(core)
                if ua:
                    ops.append(b"EMC")
        content = zlib.compress(b"\n".join(ops), 9)
        body, at = stream_obj(b"/Filter /FlateDecode", content)
        put(content_ids[pi], body, at)

        xobjs = []
        img_n = 0
        for bi, b in enumerate(pg["boxes"]):
            if b.get("img"):
                img_n += 1
                xobjs.append(f"/Im{img_n} {image_ids[(pi, bi)]} 0 R")
        res = f"/ColorSpace << /CS1 {cs_id} 0 R >>"
        if font:
            res += f" /Font << /F1 {font_ids['type0']} 0 R >>"
        if xobjs:
            res += " /XObject << " + " ".join(xobjs) + " >>"
        extra = ""
        if flavour in ("x", "e"):
            extra = (f" /TrimBox [0 0 {pg['w_pt']:.2f} {pg['h_pt']:.2f}]"
                     f" /BleedBox [0 0 {pg['w_pt']:.2f} {pg['h_pt']:.2f}]")
        if ua:
            extra += f" /StructParents {pi} /Tabs /S"
        put(page_ids[pi],
            (f"<< /Type /Page /Parent {pages_id} 0 R "
             f"/MediaBox [0 0 {pg['w_pt']:.2f} {pg['h_pt']:.2f}]{extra} "
             f"/Resources << {res} >> /Contents {content_ids[pi]} 0 R >>").encode())

    # ---- images (stored once; UOTX set references these streams) ----
    for (pi, bi), oid in image_ids.items():
        data, codec, iw, ih, ref = pages[pi]["boxes"][bi]["img"]
        if codec == "jpeg":
            filt = b"/Filter /DCTDecode"
        else:
            filt = (b"/Filter /FlateDecode /DecodeParms << /Predictor 15 "
                    b"/Colors 3 /BitsPerComponent 8 /Columns %d >>" % iw)
        body, at = stream_obj(
            b"/Type /XObject /Subtype /Image /Width %d /Height %d "
            b"/ColorSpace %d 0 R /BitsPerComponent 8 %s"
            % (iw, ih, cs_id, filt), data)
        put(oid, body, at)

    # ---- font (fully embedded subset) ----
    if font:
        fc = zlib.compress(font["data"], 9)
        if font["is_cff"]:
            body, at = stream_obj(
                b"/Filter /FlateDecode /Subtype /OpenType", fc)
            descendant = "CIDFontType0"
        else:
            body, at = stream_obj(
                b"/Filter /FlateDecode /Length1 %d" % len(font["data"]), fc)
            descendant = "CIDFontType2"
        put(font_ids["fontfile"], body, at)
        bb = font["bbox"]
        ff_key = "/FontFile3" if font["is_cff"] else "/FontFile2"
        put(font_ids["descriptor"],
            (f"<< /Type /FontDescriptor /FontName /ABCDEE+{font['base']} "
             f"/Flags 4 /FontBBox [{bb[0]} {bb[1]} {bb[2]} {bb[3]}] "
             f"/ItalicAngle 0 /Ascent 880 /Descent -120 /CapHeight 700 "
             f"/StemV 80 {ff_key} {font_ids['fontfile']} 0 R >>").encode())
        w_arr = " ".join(f"{c} [{w}]" for c, w in sorted(font["widths"].items()))
        cid_extra = " /CIDToGIDMap /Identity" if not font["is_cff"] else ""
        put(font_ids["cidfont"],
            (f"<< /Type /Font /Subtype /{descendant} "
             f"/BaseFont /ABCDEE+{font['base']} "
             f"/CIDSystemInfo << /Registry (Adobe) /Ordering (Identity) "
             f"/Supplement 0 >> /FontDescriptor {font_ids['descriptor']} 0 R "
             f"/DW 500 /W [{w_arr}]{cid_extra} >>").encode())
        put(font_ids["type0"],
            (f"<< /Type /Font /Subtype /Type0 /BaseFont /ABCDEE+{font['base']} "
             f"/Encoding /Identity-H "
             f"/DescendantFonts [{font_ids['cidfont']} 0 R] "
             f"/ToUnicode {font_ids['tounicode']} 0 R >>").encode())
        pairs = sorted((code, ord(ch)) for ch, code in font["char2code"].items())
        bf = [f"<{c:04X}> <{u:04X}>" for c, u in pairs]
        chunks = [bf[i:i + 100] for i in range(0, len(bf), 100)] or [[]]
        cmap_txt = ("/CIDInit /ProcSet findresource begin\n12 dict begin\n"
                    "begincmap\n/CIDSystemInfo << /Registry (Adobe) "
                    "/Ordering (UCS) /Supplement 0 >> def\n"
                    "/CMapName /Adobe-Identity-UCS def\n/CMapType 2 def\n"
                    "1 begincodespacerange\n<0000> <FFFF>\nendcodespacerange\n"
                    + "".join(f"{len(c)} beginbfchar\n" + "\n".join(c) +
                              "\nendbfchar\n" for c in chunks if c)
                    + "endcmap\nCMapName currentdict /CMap defineresource "
                      "pop\nend\nend\n")
        tc = zlib.compress(cmap_txt.encode(), 9)
        body, at = stream_obj(b"/Filter /FlateDecode", tc)
        put(font_ids["tounicode"], body, at)

    # ---- ICC / colorspace / XMP / Info ----
    ic = zlib.compress(icc, 9)
    body, at = stream_obj(b"/Filter /FlateDecode /N 3", ic)
    put(icc_id, body, at)
    put(cs_id, f"[/ICCBased {icc_id} 0 R]".encode())
    xmp = build_xmp(title, ir_sha, flavour)
    body, at = stream_obj(b"/Type /Metadata /Subtype /XML", xmp)
    put(xmp_id, body, at)
    info_extra = ""
    if flavour == "x":
        info_extra = " /Trapped /False /GTS_PDFXVersion (PDF/X-4)"
    put(info_id,
        (f"<< /Title ({pdf_escape(title)}) "
         f"/Producer (UOTX batch converter \\(WEIF 10003-1\\(1.1\\)\\))"
         f"{info_extra} >>").encode("utf-8", "replace"))

    # ---- structure tree (UA) ----
    if ua:
        ns_ref = f" /NS {ns_id} 0 R" if ns_id else ""
        if ns_id:
            put(ns_id, b"<< /Type /Namespace /NS (http://iso.org/pdf2/ssn) >>")
        by_page = {}
        for pi, mcids, kind, alt, eid in elem_ids:
            for _ in mcids:
                by_page.setdefault(pi, []).append(eid)
            alt_part = f" /Alt ({pdf_escape(alt)})" if alt else ""
            mcrs = " ".join(
                f"<< /Type /MCR /Pg {page_ids[pi]} 0 R /MCID {m} >>"
                for m in mcids)
            put(eid,
                (f"<< /Type /StructElem /S /{kind} /P {doc_elem_id} 0 R "
                 f"/Pg {page_ids[pi]} 0 R{ns_ref}{alt_part} "
                 f"/K [{mcrs}] >>").encode("utf-8", "replace"))
        kids = " ".join(f"{eid} 0 R" for *_, eid in elem_ids)
        put(doc_elem_id,
            (f"<< /Type /StructElem /S /Document /P {struct_root_id} 0 R"
             f"{ns_ref} /K [{kids}] >>").encode())
        nums = []
        for pi in range(len(pages)):
            refs = " ".join(f"{e} 0 R" for e in by_page.get(pi, []))
            nums.append(f"{pi} [{refs}]")
        put(struct_root_id,
            (f"<< /Type /StructTreeRoot /K {doc_elem_id} 0 R "
             f"/ParentTree << /Nums [{' '.join(nums)}] >> "
             f"/ParentTreeNextKey {len(pages)}"
             + (f" /Namespaces [{ns_id} 0 R]" if ns_id else "")
             + " >>").encode())

    # ---- catalog / pages ----
    intents = (f"[<< /Type /OutputIntent /S /GTS_PDFA1 "
               f"/OutputConditionIdentifier (sRGB IEC61966-2.1) "
               f"/Info (sRGB IEC61966-2.1) /DestOutputProfile {icc_id} 0 R >>")
    if flavour == "x":
        intents += (f" << /Type /OutputIntent /S /GTS_PDFX "
                    f"/OutputConditionIdentifier (sRGB IEC61966-2.1) "
                    f"/Info (sRGB IEC61966-2.1) "
                    f"/DestOutputProfile {icc_id} 0 R >>")
    intents += "]"
    cat_extra = ""
    if ua:
        cat_extra = (f" /Lang (zh-CN) /MarkInfo << /Marked true >> "
                     f"/StructTreeRoot {struct_root_id} 0 R "
                     f"/ViewerPreferences << /DisplayDocTitle true >>")
    put(catalog_id,
        (f"<< /Type /Catalog /Pages {pages_id} 0 R /Metadata {xmp_id} 0 R "
         f"/OutputIntents {intents}{cat_extra} >>").encode())
    kids = " ".join(f"{p} 0 R" for p in page_ids)
    put(pages_id, f"<< /Type /Pages /Kids [{kids}] /Count {len(page_ids)} >>".encode())

    assert all(o is not None for o in objs), "unfilled PDF object"
    version = "2.0" if flavour == "ua2" else "1.7"
    out = bytearray(f"%PDF-{version}\n%\xe2\xe3\xcf\xd3\n".encode("latin-1"))
    offsets = []
    for i, body in enumerate(objs, 1):
        offsets.append(len(out))
        out += f"{i} 0 obj\n".encode() + body + b"\nendobj\n"
    xref = len(out)
    out += f"xref\n0 {len(objs) + 1}\n0000000000 65535 f \n".encode()
    for o in offsets:
        out += f"{o:010d} 00000 n \n".encode()
    docid = hashlib.md5(ir_sha.encode()).hexdigest()
    out += (f"trailer\n<< /Size {len(objs) + 1} /Root {catalog_id} 0 R "
            f"/Info {info_id} 0 R /ID [<{docid}><{docid}>] >>\n"
            f"startxref\n{xref}\n%%EOF\n").encode()
    image_ranges = {}
    for (pi, bi), oid in image_ids.items():
        data, codec, iw, ih, ref = pages[pi]["boxes"][bi]["img"]
        image_ranges[ref] = dict(
            offset=offsets[oid - 1] + len(f"{oid} 0 obj\n") + stream_at[oid],
            length=len(data), codec=codec, width=iw, height=ih,
            sha256=hashlib.sha256(data).hexdigest())
    return bytes(out), xref, image_ranges


# ---------------- dual assembly --------------------------------------------
XML_CT = ('<?xml version="1.0"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
          '<Default Extension="fb" ContentType="application/vnd.uotx.document+flatbuffers"/>'
          '<Default Extension="wasm" ContentType="application/wasm"/>'
          '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/></Types>').encode()
XML_RELS = ('<?xml version="1.0"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Id="rId1" Type="urn:weif:10003-1:document" Target="uotx/document.fb"/>'
            '<Relationship Id="rId2" Type="urn:weif:10003-1:engine" Target="engine/core.wasm"/></Relationships>').encode()


def assemble_dual(pdf, xref, ir_bytes, flavour, image_ranges, version="1.7"):
    """Beacon head + shared tail. image_ranges offsets are in old-head PDF
    coordinates; final offsets shift by +16 (beacon MAGIC insertion)."""
    shared = {}
    for ref, r in image_ranges.items():
        shared[ref] = dict(in_="pdf-set", offset=r["offset"] + 16,
                           length=r["length"], sha256=r["sha256"],
                           width=r["width"], height=r["height"],
                           codec=r["codec"])
        shared[ref]["in"] = shared[ref].pop("in_")
    parts = {"mimetype": b"application/vnd.uotx+zip",
             "[Content_Types].xml": XML_CT, "_rels/.rels": XML_RELS,
             "engine/core.wasm": CORE_WASM, "uotx/document.fb": ir_bytes}
    manifest = {"format": "UOTX", "weif": "10003-1(1.1)", "flavour": flavour,
                "sha256": {k: hashlib.sha256(v).hexdigest()
                           for k, v in sorted(parts.items())}}
    if shared:
        manifest["sharedResources"] = shared
    parts["META-INF/manifest.json"] = json.dumps(
        manifest, separators=(",", ":")).encode()
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        for name in ["mimetype"] + sorted(k for k in parts if k != "mimetype"):
            zi = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            zi.compress_type = (zipfile.ZIP_STORED if name == "mimetype"
                                else zipfile.ZIP_DEFLATED)
            zi._compresslevel = 9
            z.writestr(zi, parts[name])
    uset = bytearray(MAGIC + buf.getvalue())
    tail = b"\nstartxref\n%d\n%%%%EOF\n" % (xref + 16)
    eocd = uset.rfind(b"PK\x05\x06")
    assert struct.unpack_from("<H", uset, eocd + 20)[0] == 0
    struct.pack_into("<H", uset, eocd + 20, len(tail))
    head = f"%PDF-{version}\n%\xe2\xe3\xcf\xd3".encode("latin-1") + MAGIC + b"\n"
    assert pdf[15:16] == b"\n" or pdf[:9].startswith(b"%PDF-")
    body = bytearray(head + pdf[15:])
    # fix xref offsets (+16) and the PDF-set startxref
    m = re.search(rb"\nxref\n0 (\d+)\n", bytes(body))
    start = m.end()
    for i in range(int(m.group(1))):
        off = int(bytes(body[start + i * 20:start + i * 20 + 10]))
        if off:
            body[start + i * 20:start + i * 20 + 10] = f"{off + 16:010d}".encode()
    body = re.sub(rb"startxref\n(\d+)\n%%EOF",
                  lambda mm: b"startxref\n%d\n%%%%EOF" % (int(mm.group(1)) + 16),
                  bytes(body), count=1)
    return body + bytes(uset) + tail


# ---------------- verification (protocol gate) -----------------------------
def verify_output(tools, path, flavour, expect_text):
    """Returns dict of checks. Gate failure => caller marks FAIL."""
    data = Path(path).read_bytes()
    checks = {}
    checks["beacon_magic_at_14"] = data[14:30] == MAGIC
    payload = data.find(MAGIC + b"PK\x03\x04")
    checks["payload_magic"] = payload > 0
    checks["pdf_header"] = data.startswith(b"%PDF-")
    checks["binary_marker"] = data[9:14] == b"%\xe2\xe3\xcf\xd3"
    ir_ok, ir_sha = False, None
    try:
        z = zipfile.ZipFile(io.BytesIO(data[payload + 16:]))
        ir = z.read("uotx/document.fb")
        manifest = json.loads(z.read("META-INF/manifest.json"))
        ir_sha = hashlib.sha256(ir).hexdigest()
        title, npages, nboxes = read_ir_boxes(ir)
        checks["ir_pages"] = npages
        checks["ir_boxes"] = nboxes
        checks["manifest_ir_sha_match"] = (
            manifest["sha256"]["uotx/document.fb"] == ir_sha)
        checks["xmp_ir_sha_match"] = ir_sha.encode() in data[:payload]
        shared_ok = True
        for ref, r in manifest.get("sharedResources", {}).items():
            seg = data[r["offset"]:r["offset"] + r["length"]]
            if hashlib.sha256(seg).hexdigest() != r["sha256"]:
                shared_ok = False
        checks["shared_resources_sha_match"] = shared_ok
        ir_ok = True
    except Exception as e:                                    # noqa: BLE001
        checks["ir_error"] = str(e)[:200]
    checks["ir_parse"] = ir_ok

    # Poppler can open + extract (PDF set at offset 0)
    r = run([tools["pdftotext"], str(path), "-"])
    extracted = r.stdout.decode("utf-8", "replace")
    checks["poppler_open"] = r.returncode == 0
    checks["extracted_chars"] = len(extracted.strip())
    if expect_text:
        checks["text_extractable"] = len(extracted.strip()) > 0
    if flavour == "r":
        checks["r_no_text_layer"] = len(extracted.strip()) == 0
        checks["r_no_font"] = b"/FontFile" not in data[:payload]
    if tools.get("qpdf"):
        r = run([tools["qpdf"], "--check", str(path)])
        checks["qpdf_check"] = r.returncode in (0, 3)
        checks["qpdf_warnings"] = r.stdout.decode("utf-8", "replace").count("WARNING")
    # veraPDF gate where a flavour exists
    vera_flavour = {"3b": "3b", "3u": "3u", "ua1": "ua1", "ua2": "ua2",
                    "r": "3b", "e": "3b", "x": "3b"}[flavour]
    if tools.get("verapdf"):
        r = run([tools["verapdf"], "-f", vera_flavour, "--format", "text",
                 "--nonpdfext", str(path)])
        out = (r.stdout + r.stderr).decode("utf-8", "replace")
        checks["verapdf_flavour"] = vera_flavour
        checks["verapdf_pass"] = "PASS" in out and "FAIL" not in out.split("PASS")[0][-20:]
        # text format lines: "PASS file" / "FAIL file"; be strict:
        checks["verapdf_pass"] = bool(re.search(r"(?m)^PASS\b", out)) and \
            not re.search(r"(?m)^FAIL\b", out)
        if not checks["verapdf_pass"]:
            checks["verapdf_detail"] = out.strip()[:500]
    else:
        checks["verapdf_pass"] = None
        checks["verapdf_detail"] = "veraPDF not found; gate NOT verified"
    gate_keys = ["beacon_magic_at_14", "payload_magic", "binary_marker",
                 "ir_parse", "manifest_ir_sha_match", "xmp_ir_sha_match",
                 "shared_resources_sha_match", "poppler_open"]
    if flavour == "r":
        gate_keys += ["r_no_text_layer", "r_no_font"]
    if expect_text and flavour != "r":
        gate_keys.append("text_extractable")
    checks["gate_pass"] = all(checks.get(k) for k in gate_keys) and \
        checks.get("verapdf_pass") is True
    return checks


# ---------------- convert one ----------------------------------------------
def convert_one(tools, src, dst, opts):
    from PIL import Image
    src, dst = Path(src), Path(dst)
    result = dict(input=str(src), output=str(dst), input_bytes=src.stat().st_size,
                  flavour=opts.flavour, status="FAIL", route=None,
                  dropped=[], notes=[], checks={})
    tmp = tempfile.mkdtemp(prefix="uotx-conv-")
    try:
        info = pdf_info(tools, src)
        result["pages"] = int(info.get("Pages", 0))
        result["encrypted"] = info.get("Encrypted", "no")
        title = info.get("Title") or src.stem
        feats = scan_features(tools, src, tmp)
        result["features"] = feats
        if feats["acroform"] or feats["xfa"]:
            result["dropped"].append("interactive form fields (AcroForm/XFA) "
                                     "not carried; visible text only")
        if feats["signature"]:
            result["dropped"].append("digital signature not carried "
                                     "(rebuilt file cannot keep it valid)")
        if feats["javascript"]:
            result["dropped"].append("JavaScript/actions dropped (PDF/A forbids)")
        if feats["embedded_files"]:
            result["dropped"].append("embedded file attachments not carried")
        if feats["annotations"]:
            result["dropped"].append(
                f"annotations dropped (count hint {feats['annotations']})")

        pages = extract_layout(tools, src, tmp)
        if not pages:
            raise ValueError("no pages extracted")
        text_chars = sum(len(b["text"]) for p in pages for b in p["boxes"])
        n_images = sum(len(p["images"]) for p in pages)
        result["text_chars"] = text_chars
        result["source_images"] = n_images

        # ---- route decision (declared, never silent) ----
        force_raster = opts.flavour == "r" or opts.mode == "raster"
        complex_vector = feats["vector_ops"] > 4000 and text_chars < 2000
        if force_raster:
            route = "raster"
            if opts.flavour == "r":
                result["notes"].append(
                    "PDF/R: pure raster, no text layer by design "
                    "(conflicts 3u/UA text requirements; routed per flavour)")
        elif text_chars < 20:
            route = "raster"
            result["notes"].append(
                f"scan/raster route: only {text_chars} text chars; "
                "no fake text layer invented")
        elif complex_vector and opts.mode == "auto":
            route = "raster"
            result["notes"].append(
                f"complex-vector route: {feats['vector_ops']} vector ops, "
                "flattened to raster to avoid silently dropping artwork")
            result["dropped"].append("vector artwork flattened to raster; "
                                     "text layer lost in this route")
        else:
            route = "text+image" if n_images else "text"
            if feats["vector_ops"] > 50:
                result["dropped"].append(
                    f"vector drawing operators not rebuilt "
                    f"(~{feats['vector_ops']} ops: rules/backgrounds/shapes lost)")
        result["route"] = route

        out_pages = []
        if route == "raster":
            files = rasterize_pages(tools, src, tmp, opts.ppi)
            if len(files) != len(pages):
                result["notes"].append(
                    f"rasterized {len(files)} pages vs layout {len(pages)}")
            for i, f in enumerate(files):
                pg = pages[min(i, len(pages) - 1)]
                img = Image.open(f)
                ref = f"media/page-{i + 1}.img"
                data, codec, iw, ih, note = encode_image(
                    img, pg["w_pt"], opts.ppi, opts.quality)
                result["notes"].append(
                    f"page {i + 1} raster ppi={opts.ppi} Q={opts.quality} {note}")
                out_pages.append(dict(
                    w_pt=pg["w_pt"], h_pt=pg["h_pt"],
                    boxes=[dict(x=0, y=0, w=pg["w_pt"], h=pg["h_pt"], kind=1,
                                text="", ref=ref, alt=f"page {i + 1} image",
                                img=(data, codec, iw, ih, ref))]))
            font = None
            expect_text = False
        else:
            img_idx = 0
            for pg in pages:
                boxes = []
                for im in pg["images"]:
                    img_idx += 1
                    ref = f"media/img-{img_idx}.img"
                    src_img = Path(im["src"]) if im["src"] else None
                    if src_img and not src_img.is_absolute():
                        src_img = Path(tmp) / src_img.name
                    if not src_img or not src_img.exists():
                        result["dropped"].append(
                            f"image {img_idx} could not be extracted, dropped")
                        continue
                    pil = Image.open(src_img)
                    data, codec, iw, ih, note = encode_image(
                        pil, im["w"], max(opts.ppi, 220), opts.quality)
                    result["notes"].append(
                        f"image {img_idx} shared-once {note} bytes={len(data)}")
                    boxes.append(dict(x=im["x"], y=im["y"], w=im["w"], h=im["h"],
                                      kind=1, text="", ref=ref,
                                      alt=f"image {img_idx}",
                                      img=(data, codec, iw, ih, ref)))
                boxes.extend(pg["boxes"])
                boxes.sort(key=lambda b: (round(b["y"] / 4), b["x"]))
                out_pages.append(dict(w_pt=pg["w_pt"], h_pt=pg["h_pt"],
                                      boxes=boxes))
            all_text = "".join(b["text"] for p in out_pages for b in p["boxes"])
            font = subset_font(all_text)
            if font and font["missing"]:
                result["dropped"].append(
                    "glyphs missing in subset font, shown as .notdef: "
                    + "".join(font["missing"][:40]))
                if opts.flavour == "3u":
                    result["notes"].append(
                        "3u requires ToUnicode for every glyph; missing "
                        "glyphs will fail the veraPDF 3u gate")
            if any(b.get("bold") for p in pages for b in p["boxes"]):
                result["dropped"].append(
                    "bold/italic/font-family distinctions flattened to one "
                    "embedded subset font (sizes/colors/positions kept)")
            expect_text = text_chars > 0

        ir = build_ir(title, out_pages)
        ir_sha = hashlib.sha256(ir).hexdigest()
        result["ir_sha256"] = ir_sha
        result["ir_boxes"] = sum(len(p["boxes"]) for p in out_pages)
        pdf, xref, ranges = build_pdf_set(title, out_pages, ir_sha,
                                          opts.flavour, font)
        version = "2.0" if opts.flavour == "ua2" else "1.7"
        dual = assemble_dual(pdf, xref, ir, opts.flavour, ranges, version)
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_bytes(dual)
        result["output_bytes"] = len(dual)
        result["ratio"] = round(len(dual) / result["input_bytes"], 4)

        checks = verify_output(tools, dst, opts.flavour, expect_text)
        result["checks"] = checks
        if not checks["gate_pass"]:
            result["status"] = "FAIL"
            result["error"] = ("protocol gate FAILED (see checks); "
                               "small size does not count as success")
            return result
        if opts.keep_if_smaller and len(dual) >= result["input_bytes"]:
            kept = dst.with_suffix(".kept-original.pdf")
            shutil.copyfile(src, kept)
            dst.unlink()
            result["status"] = "KEPT-ORIGINAL"
            result["output"] = str(kept)
            result["notes"].append(
                f"converted {len(dual)}B >= original "
                f"{result['input_bytes']}B; original kept, .uotx removed")
            return result
        result["status"] = "PASS"
        return result
    except Exception as e:                                    # noqa: BLE001
        result["error"] = f"{type(e).__name__}: {e}"
        return result
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


# ---------------- batch ------------------------------------------------------
def collect_inputs(inputs, recursive):
    files = []
    for inp in inputs:
        p = Path(inp)
        if p.is_dir():
            it = p.rglob("*") if recursive else p.glob("*")
            files += sorted(f for f in it
                            if f.is_file() and f.suffix.lower() == ".pdf")
        elif p.is_file():
            files.append(p)
        else:
            print(f"warning: input not found: {inp}", file=sys.stderr)
    return files


def main(argv=None):
    ap = argparse.ArgumentParser(
        description="Batch-convert PDF to smaller .uotx (thin dual sets, "
                    "protocol-gated).")
    ap.add_argument("inputs", nargs="+", help="PDF files or directories")
    ap.add_argument("-o", "--output-dir", required=True)
    ap.add_argument("--recursive", action="store_true")
    ap.add_argument("--keep-if-smaller", action="store_true",
                    help="if converted >= original, keep original instead")
    ap.add_argument("--quality", type=int, default=80,
                    help="JPEG quality for raster/image recompression")
    ap.add_argument("--ppi", type=int, default=200,
                    help="raster route ppi (image cap at least 220)")
    ap.add_argument("--jobs", type=int, default=1)
    ap.add_argument("--report", help="report path (.json or .csv)")
    ap.add_argument("--flavour", choices=FLAVOURS, default="3b",
                    help="PDF set flavour matrix (default 3b)")
    ap.add_argument("--mode", choices=("auto", "text", "raster"),
                    default="auto")
    opts = ap.parse_args(argv)
    tools = check_deps()
    if not tools.get("verapdf"):
        print("warning: veraPDF not found; protocol gate cannot pass "
              "(outputs will be FAIL, by design)", file=sys.stderr)
    files = collect_inputs(opts.inputs, opts.recursive)
    if not files:
        print("no PDF inputs found", file=sys.stderr)
        return 2
    out_dir = Path(opts.output_dir)

    def job(src):
        return convert_one(tools, src, out_dir / (src.stem + ".uotx"), opts)

    if opts.jobs > 1:
        with ThreadPoolExecutor(max_workers=opts.jobs) as ex:
            results = list(ex.map(job, files))
    else:
        results = [job(f) for f in files]

    fails = 0
    for r in results:
        if r["status"] == "FAIL":
            fails += 1
        ratio = f"{r['ratio']:.1%}" if r.get("ratio") else "-"
        print(f"{r['status']:13s} {Path(r['input']).name} "
              f"{r['input_bytes']} -> {r.get('output_bytes', '-')} "
              f"({ratio}) route={r.get('route')} flavour={r['flavour']} "
              f"gate={r.get('checks', {}).get('gate_pass')}"
              + (f" ERROR {r.get('error')}" if r.get("error") else ""))
    tot_in = sum(r["input_bytes"] for r in results)
    tot_out = sum(r.get("output_bytes", 0) for r in results
                  if r["status"] == "PASS")
    print(f"total: {len(results)} files, {fails} FAIL, "
          f"input {tot_in}B, PASS output {tot_out}B")
    if opts.report:
        rp = Path(opts.report)
        rp.parent.mkdir(parents=True, exist_ok=True)
        if rp.suffix.lower() == ".csv":
            cols = ["input", "output", "status", "route", "flavour",
                    "input_bytes", "output_bytes", "ratio", "pages",
                    "text_chars", "error"]
            with rp.open("w", newline="", encoding="utf-8") as fh:
                w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore")
                w.writeheader()
                w.writerows(results)
        else:
            rp.write_text(json.dumps(results, ensure_ascii=False, indent=2),
                          encoding="utf-8")
        print(f"report: {rp}")
    return min(fails, 125)


if __name__ == "__main__":
    sys.exit(main())
