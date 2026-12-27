#!/usr/bin/env python3
"""Build the combined dual-set volumes: Parts 1-4 in ONE dual-set
document, format 1.3, in BOTH branches (user 2026-12-27:
四部合并一个双套合订本; UOTX/X 第一次分支).
Outputs (same PDF set bytes, same IR/fonts; only the XML element
layer, its rels entries and the manifest branch declaration differ):
  WEIF-10003-combined-dual.uotx/.pdf        = UOTX/X 1.3 (retained name)
  WEIF-10003-combined-UOTXX-dual.uotx/.pdf  = same bytes, explicit name
  WEIF-10003-combined-UOTX-dual.uotx/.pdf   = UOTX 1.3 (no XML layer)

PDF set: combined front matter (WEIF-10003-combined-front.typ, 3 pp,
declaring this a dual-set document) + each part's PDF set as issued,
bound by build_circulation.py machinery (bookmarks, page labels,
PDF/A-3b XMP), then head beacon @14 + XMP uotx:irSha256 injected
(reattach_complete.py method, regex adapted to qpdf spacing).
UOTX set: same-source IR (pdftotext -bbox line grouping over all
111 pages, as each part), FlatBuffers via tools/standard-ir,
UOTX/X 1.5 XML element layer (document.xml + PublicRes.xml) in the
UOTX/X branch and none in the UOTX branch,
embedded subset fonts covering the whole volume charset, rels and
manifest with part hashes. Normative pages unchanged; each part's
own dual-set edition remains authoritative for that part.
"""
import hashlib, io, json, re, subprocess, sys, zipfile
from pathlib import Path
from xml.sax.saxutils import escape as xesc

STD = Path(__file__).resolve().parent
HOME = Path.home()
MAGIC = b"UOTX\x00\x01\x01\x00WEIF\x10\x03\x00\x01"
HEAD = b"%PDF-1.7\n%\xe2\xe3\xcf\xd3" + MAGIC + b"\n"  # beacon @14
sha = lambda b: hashlib.sha256(b).hexdigest()
TITLE = ("WEIF 10003:2026(E/ZH) WebAssembly Engine Interface Framework "
         "— Parts 1–4, Combined dual-set edition")

# 1) PDF set via circulation binding machinery, combined metadata.
sys.path.insert(0, str(STD))
import build_circulation as bc
bc.TITLE = TITLE
bc.TITLE_ZH = "WEIF 10003:2026(E/ZH) WebAssembly 引擎接口框架——四部合一·双套合订本"
bc.SUBJECT = ("Combined dual-set edition (format 1.5, UOTX and UOTX/X branches) binding the first "
              "editions of WEIF 10003-1 Framework, WEIF 10003-2 UOTX "
              "format, WEIF 10003-3 UOTP conversion protocol and WEIF "
              "10003-4 Conformance testing in one dual-set document: "
              "complete PDF/A-3b PDF set first, complete UOTX set in "
              "parallel arrangement. The authoritative publication of "
              "each part remains its own dual-set edition.")
bc.KEYWORDS = ("WEIF 10003, UOTX, UOTP, dual-set document, combined "
               "edition, format 1.3, UOTX, UOTX/X, PDF/A-3b, ISO 32000, ISO 19005-3")
bc.FRONT_TYP = STD / "WEIF-10003-combined-front.typ"
bc.OUT = STD / "WEIF-10003-combined.pdf"  # PDF set alone, pre-beacon
bc.OUTLINE_FRONT = "Combined front matter 合订前置页"
bc.OUTLINE_NOTE = "Combined dual-set note — tribute to PDF 双套合订说明——致敬 PDF"
sys.argv = [sys.argv[0]]
bc.main()
# Lossless flate recompression: Part 3's compressed streams contain a
# random "/AF" byte sequence that naive byte-scan gates misread as an
# /AF key (the issued Part 3 dual trips the same false positive).
# Recompression changes no content; veraPDF re-checked after.
_tmp = STD / ".combined-recomp.pdf"
subprocess.run([str(HOME / ".local/bin/qpdf"), "--newline-before-endstream",
                "--recompress-flate", "--deterministic-id",
                str(bc.OUT), str(_tmp)], check=True)
_tmp.replace(bc.OUT)
pdf_raw = bc.OUT.read_bytes()

# 2) IR boxes over all pages (same grouping as each part).
bbox = subprocess.run(["pdftotext", "-bbox", str(bc.OUT), "-"],
                      capture_output=True, text=True).stdout
pages, cur = [], None
for line in bbox.splitlines():
    pm = re.search(r'<page width="([\d.]+)" height="([\d.]+)"', line)
    if pm:
        cur = {"w": float(pm.group(1)), "h": float(pm.group(2)), "words": []}
        pages.append(cur)
    wm = re.search(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" '
                   r'yMax="([\d.]+)">([^<]*)</word>', line)
    if wm and cur is not None:
        cur["words"].append(tuple(float(wm.group(i)) for i in range(1, 5))
                            + (wm.group(5),))
boxes = []
for pi, p in enumerate(pages):
    lines = {}
    for x0, y0, x1, y1, w in p["words"]:
        lines.setdefault(round(y0 / 4), []).append((x0, y0, x1, y1, w))
    for k in sorted(lines):
        ws = sorted(lines[k])
        boxes.append({"page": pi + 1,
                      "x": round(min(w[0] for w in ws) * 2540 / 72),
                      "y": round(min(w[1] for w in ws) * 2540 / 72),
                      "w": round((max(w[2] for w in ws)
                                  - min(w[0] for w in ws)) * 2540 / 72),
                      "h": round((max(w[3] for w in ws)
                                  - min(w[1] for w in ws)) * 2540 / 72),
                      "kind": "text", "text": " ".join(w[4] for w in ws)})
assert len(pages) == 113, len(pages)
ir = {"unit": "1/100mm", "pages": len(pages), "boxes": boxes,
      "source": "pdftotext -bbox line grouping (coarse-grained, declared)"}
ir_bytes = json.dumps(ir, ensure_ascii=False).encode()
fb_in = json.dumps({"title": TITLE, "pages": len(pages), "boxes": boxes},
                   ensure_ascii=False).encode()
r = subprocess.run([str(HOME / ".local/bin/go"), "run", "./tools/standard-ir"],
                   input=fb_in, capture_output=True, cwd=str(STD.parent))
assert r.returncode == 0 and r.stdout[4:8] == b"UOTX", r.stderr.decode()
ir_fb = r.stdout
ir_sha = sha(ir_fb)

# 3) Embedded fonts: subsets covering the whole-volume charset.
from fontTools import subset as ft_subset
from fontTools.ttLib import TTFont
doc_text = subprocess.run(["pdftotext", str(bc.OUT), "-"],
                          capture_output=True, text=True).stdout
charset = "".join(sorted(set(doc_text) | {chr(c) for c in range(0x20, 0x7F)}))
FONT_DEFS = [
    ("fonts/NotoSerif-Bold.woff2", "Noto Serif", "Bold",
     "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf", None,
     "EN headings/clause numbers (Cambria-class substitute, declared)"),
    ("fonts/NotoSerif-Regular.woff2", "Noto Serif", "Regular",
     "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf", None,
     "EN body/tables (Cambria-class substitute, declared)"),
    ("fonts/NotoSerif-Italic.woff2", "Noto Serif", "Italic",
     "/usr/share/fonts/truetype/noto/NotoSerif-Italic.ttf", None,
     "EN body italic"),
    ("fonts/NotoSerif-BoldItalic.woff2", "Noto Serif", "Bold Italic",
     "/usr/share/fonts/truetype/noto/NotoSerif-BoldItalic.ttf", None,
     "EN headings italic/emphasis"),
    ("fonts/NotoSerif-CondensedBold.woff2", "Noto Serif", "Condensed Bold",
     "/usr/share/fonts/truetype/noto/NotoSerif-CondensedBold.ttf", None,
     "EN cover standard number (stretch-selected)"),
    ("fonts/NotoSerif-SemiCondensedBold.woff2", "Noto Serif",
     "SemiCondensed Bold",
     "/usr/share/fonts/truetype/noto/NotoSerif-SemiCondensedBold.ttf", None,
     "EN cover title (stretch-selected)"),
    ("fonts/LiberationMono-Bold.woff2", "Liberation Mono", "Bold",
     "/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf", None,
     "code/identifiers"),
    ("fonts/NotoSansCJKsc-Bold.woff2", "Noto Sans CJK SC", "Bold",
     "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 2,
     "ZH headings （黑体）"),
    ("fonts/NotoSansCJKsc-Regular.woff2", "Noto Sans CJK SC", "Regular",
     "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", 2,
     "ZH headings/tables"),
    ("fonts/NotoSerifCJKsc-Regular.woff2", "Noto Serif CJK SC", "Regular",
     "/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc", 2,
     "ZH body （宋体；仿宋可同法内嵌）"),
]
font_parts, font_manifest = {}, []
for part, family, style, src, idx, role in FONT_DEFS:
    f = TTFont(src, fontNumber=idx) if idx is not None else TTFont(src)
    opts = ft_subset.Options(flavor="woff2", layout_features=["kern", "liga"],
                             name_IDs=[1, 2, 4, 6], hinting=False,
                             desubroutinize=True, notdef_outline=True,
                             recalc_bounds=True)
    ss = ft_subset.Subsetter(options=opts)
    ss.populate(text=charset)
    ss.subset(f)
    buf = io.BytesIO(); f.save(buf); raw = buf.getvalue()
    cmap = f.getBestCmap() or {}
    coverage = sorted(cmap.keys())
    ranges = []
    for cp in coverage:
        if ranges and cp == ranges[-1][1] + 1:
            ranges[-1][1] = cp
        else:
            ranges.append([cp, cp])
    font_parts[part] = raw
    font_manifest.append({
        "part": part, "family": family, "style": style, "role": role,
        "format": "woff2", "subset": True, "subsetScope": "full-combined",
        "glyphs": len(f.getGlyphOrder()),
        "postScriptName": f["name"].getDebugName(6),
        "coverageCodepoints": len(coverage),
        "coverageRanges": [f"U+{a:04X}" if a == b else f"U+{a:04X}-{b:04X}"
                           for a, b in ranges],
        "dualRole": ["uotx-preview", "pdf-font-library"],
        "bytes": len(raw), "sha256": sha(raw),
        "license": "SIL Open Font License 1.1 (redistributable, embedding permitted)",
        "source": src})
for lic_part, lic_src in (
        ("fonts/LICENSE-Liberation.txt", "/usr/share/doc/fonts-liberation/copyright"),
        ("fonts/LICENSE-Noto.txt", "/usr/share/doc/fonts-noto-core/copyright"),
        ("fonts/LICENSE-NotoCJK.txt", "/usr/share/doc/fonts-noto-cjk/copyright")):
    font_parts[lic_part] = Path(lic_src).read_bytes()

# 4) XML element layer (UOTX/X 1.3), same-source with IR.
def mm(u):
    return f"{u/100:.2f}"
xml = ['<?xml version="1.0" encoding="UTF-8"?>\n',
       '<!-- UOTX/X 1.5 XML element layer: same-source with '
       'uotx/document.fb, zero rasterization -->\n',
       '<ofd:Document xmlns:ofd="http://www.ofdspec.org/2016" Format="UOTX" '
       'FormatVersion="1.5" Version="1.5">\n<ofd:CommonData>\n',
       f'<ofd:PageArea><ofd:PhysicalBox>0 0 {mm(21000)} {mm(29700)}'
       '</ofd:PhysicalBox></ofd:PageArea>\n',
       '<ofd:PublicRes>PublicRes.xml</ofd:PublicRes>\n</ofd:CommonData>\n'
       '<ofd:Pages>\n']
by_page = {}
for b in boxes:
    by_page.setdefault(b["page"], []).append(b)
for pi in range(1, len(pages) + 1):
    xml.append(f'<ofd:Page ID="{pi}" BaseLoc="Pages/Page_{pi-1}/Content.xml">\n'
               f'<ofd:Area><ofd:PhysicalBox>0 0 {mm(21000)} {mm(29700)}'
               '</ofd:PhysicalBox></ofd:Area>\n'
               '<ofd:Content><ofd:Layer ID="1">\n')
    for oid, b in enumerate([b for b in by_page.get(pi, []) if b["text"]], 1):
        size = max(b["h"] / 100 * 0.8, 1.0)
        xml.append(f'<ofd:TextObject ID="{oid}" Boundary="{mm(b["x"])} '
                   f'{mm(b["y"])} {mm(b["w"])} {mm(b["h"])}" Font="1" '
                   f'Size="{size:.3f}">\n<ofd:TextCode X="0" '
                   f'Y="{size*0.88:.2f}">{xesc(b["text"])}</ofd:TextCode>\n'
                   '</ofd:TextObject>\n')
    xml.append('</ofd:Layer></ofd:Content>\n</ofd:Page>\n')
xml.append('</ofd:Pages>\n</ofd:Document>\n')
document_xml = "".join(xml).encode()
res = ['<?xml version="1.0" encoding="UTF-8"?>\n',
       '<ofd:Res xmlns:ofd="http://www.ofdspec.org/2016" Format="UOTX" '
       'FormatVersion="1.5" BaseLoc="../media">\n<ofd:Fonts>\n']
for i, fm in enumerate(font_manifest, 1):
    res.append(f'<ofd:Font ID="{i}" FontName="{xesc(fm["family"])}" '
               f'FamilyName="{xesc(fm["family"])}"/>\n')
res.append('</ofd:Fonts>\n<ofd:MultiMedias>\n</ofd:MultiMedias>\n</ofd:Res>\n')
public_res_xml = "".join(res).encode()

# 5) PDF set: beacon @14 + XMP irSha256 + rebuilt classic xref.
from reattach_complete import XMP_PROP, XMP_SCHEMA_LI, seal_pdf, integrity

def rebuild_xref(pdf):
    cut = pdf.rindex(b"\nxref\n")
    body = pdf[:cut + 1]
    trailer = re.search(rb"trailer\s*(<<.*?>>)\s*startxref", pdf, re.S).group(1)
    size = int(re.search(rb"/Size (\d+)", trailer).group(1))
    offs = {int(m.group(1)): m.start()
            for m in re.finditer(rb"(?m)^(\d+) 0 obj\b", body)}
    assert len(offs) == size - 1, (len(offs), size)
    xref = len(body)
    out = bytearray(body)
    out += f"xref\n0 {size}\n0000000000 65535 f\r\n".encode()
    for i in range(1, size):
        out += f"{offs[i]:010d} 00000 n\r\n".encode()
    out += b"trailer\n" + trailer + f"\nstartxref\n{xref}\n%%EOF".encode()
    return bytes(out), xref

def edit_pdf(pdf):
    assert pdf.startswith(b"%PDF-1.7\n")
    pdf = HEAD + pdf[pdf.index(b"1 0 obj"):]
    m = re.search(rb"(\d+) 0 obj\n(<<[^>]*?/Subtype\s*/XML[^>]*?>>)\nstream\n", pdf)
    assert m, "XMP stream not found"
    ln = int(re.search(rb"/Length (\d+)", m.group(2)).group(1))
    start, end = m.end(), m.end() + ln
    xmp = pdf[start:end].decode("utf-8")
    assert "irSha256" not in xmp and "</rdf:RDF>" in xmp
    anchor = "<pdfaExtension:schemas><rdf:Bag>"
    assert anchor in xmp
    xmp = xmp.replace(anchor, anchor + XMP_SCHEMA_LI, 1)
    xmp = xmp.replace("</rdf:RDF>", XMP_PROP.format(ir_sha) + "</rdf:RDF>", 1)
    xb = xmp.encode("utf-8")
    d = re.sub(rb"/Length \d+", b"/Length %d" % len(xb), m.group(2))
    pdf = pdf[:m.start(2)] + d + b"\nstream\n" + xb + pdf[end:]
    return rebuild_xref(pdf)

pdf_set, xref = edit_pdf(pdf_raw)

# 6) Manifest, rels, parts, dual assembly.
manifest = {
    "format": "UOTX", "weif": "10031-1(1.5)", "formatVersion": "1.5",
    "branch": "UOTX/X", "branchDesignation": "10031-3",
    "xmlElements": True, "xmlReference": "uotx/document.xml",
    "xmlPublicRes": "uotx/PublicRes.xml",
    "referenceApplication": "UOTP Office (formerly UOTX Office)",
    "mode": "dual-complete", "class": "dual-set", "profile": "base",
    "document": TITLE,
    "edition": "first edition, 2026-12-27, WEIF 1.5 amendment 10031-1, combined dual-set volume (this file: UOTX/X 1.5, 10031-3 formerly 10003-5)",
    "series": ["WEIF 10003-1:2026 Framework", "WEIF 10003-2:2026 UOTX format",
               "WEIF 10003-3:2026 UOTP conversion protocol",
               "WEIF 10003-4:2026 Conformance testing"],
    "parts": [
        {"part": "front matter", "volumePages": "1-3", "pages": 3},
        {"part": "WEIF 10003-1 Framework", "volumePages": "4-32", "pages": 29},
        {"part": "WEIF 10003-2 UOTX format", "volumePages": "33-57", "pages": 25},
        {"part": "WEIF 10003-3 UOTP conversion protocol",
         "volumePages": "58-88", "pages": 31},
        {"part": "WEIF 10003-4 Conformance testing",
         "volumePages": "89-113", "pages": 25}],
    "pages": len(pages),
    "pdfSetBytes": len(pdf_set), "pdfSetSha256": sha(pdf_set),
    "irSha256": ir_sha, "irBoxes": len(boxes),
    "irPart": "uotx/document.fb", "irFbSha256": ir_sha,
    "irJsonPart": "uotx/document.json", "irJsonSha256": sha(ir_bytes),
    "beacon": "@14 (after PDF magic + binary marker)", "tier": "PDF/A-3b",
    "fonts": font_manifest,
    "fontEmbedding": "UOTX set carries subset fonts under fonts/, declared by "
                     "OPC relationships (type https://weif.example/font) in "
                     "_rels/.rels and uotx/_rels/document.fb.rels; "
                     "viewers/parsers render from the embedded subsets "
                     "without system fonts or downloads.",
    "fontLibrary": "Font parts are dual-role: (1) UOTX-set preview rendering, "
                   "and (2) a font library for the PDF set, resolved by "
                   "postScriptName/family+style through the rels font "
                   "relationships and the manifest coverage registration.",
    "hashNote": "sha256 covers every part except META-INF/manifest.json "
                "itself (self-reference); irSha256 is the SHA-256 of "
                "uotx/document.fb, identical in PDF XMP and here.",
}
rels = ['<?xml version="1.0"?>',
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">',
        '<Relationship Id="rId1" Type="https://weif.example/ir" Target="uotx/document.fb"/>']
doc_rels = ['<?xml version="1.0"?>',
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">']
for n, fm in enumerate(font_manifest, start=2):
    rels.append(f'<Relationship Id="rId{n}" Type="https://weif.example/font" '
                f'Target="{fm["part"]}"/>')
    doc_rels.append(f'<Relationship Id="rId{n-1}" '
                    f'Type="https://weif.example/font" Target="../{fm["part"]}"/>')
rels_base = list(rels)  # UOTX branch: no XML rels entries
rels.append('<Relationship Id="rId100" Type="https://weif.example/xml-document" '
            'Target="uotx/document.xml"/>')
rels.append('<Relationship Id="rId101" Type="https://weif.example/xml-public-res" '
            'Target="uotx/PublicRes.xml"/>')
rels.append("</Relationships>"); doc_rels.append("</Relationships>")
rels_uotx = rels_base + ["</Relationships>"]
parts = {
    "mimetype": b"application/vnd.weif.uotx",
    "[Content_Types].xml": b'<?xml version="1.0"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="json" ContentType="application/json"/><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="woff2" ContentType="font/woff2"/><Default Extension="txt" ContentType="text/plain"/><Default Extension="xml" ContentType="application/xml"/><Default Extension="fb" ContentType="application/vnd.uotx.document+flatbuffers"/></Types>',
    "_rels/.rels": "".join(rels).encode(),
    "uotx/document.json": ir_bytes,
    "uotx/document.fb": ir_fb,
    "uotx/document.xml": document_xml,
    "uotx/PublicRes.xml": public_res_xml,
    "uotx/_rels/document.fb.rels": "".join(doc_rels).encode(),
    **font_parts,
}
def assemble(parts_in, manifest_in):
    order = ["mimetype", "META-INF/manifest.json"] + \
        [n for n in parts_in if n != "mimetype"]
    manifest_in["sha256"] = {n: sha(parts_in[n]) for n in order
                             if n != "META-INF/manifest.json"}
    sealed = seal_pdf(pdf_set, parts_in, order)
    manifest_in["integrity"] = integrity(sealed, parts_in, order, ir_sha)
    manifest_in["pdfSetBytes"] = len(sealed)
    manifest_in["pdfSetSha256"] = sha(sealed)
    parts_in["META-INF/manifest.json"] = json.dumps(
        manifest_in, ensure_ascii=False, indent=1).encode()
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED,
                         compresslevel=9) as z:
        for name in order:
            zi = zipfile.ZipInfo(name)
            zi.compress_type = (zipfile.ZIP_STORED if name == "mimetype"
                                else zipfile.ZIP_DEFLATED)
            z.writestr(zi, parts_in[name])
        z.comment = f"\nstartxref\n{xref}\n%%EOF\n".encode()
    return sealed + MAGIC + buf.getvalue(), order

# UOTX/X 1.3 branch (retained combined-dual name + explicit UOTXX name,
# identical bytes).
dual_x, order_x = assemble(parts, manifest)
for stem in ("WEIF-10003-combined-dual", "WEIF-10003-combined-UOTXX-dual"):
    for ext in ("uotx", "pdf"):
        (STD / f"{stem}.{ext}").write_bytes(dual_x)
(STD / "WEIF-10003-combined.pdf").write_bytes(dual_x[:dual_x.find(MAGIC + b"PK\x03\x04")])

# UOTX 1.3 branch: same PDF set, IR and fonts byte-for-byte; only the
# XML element layer, its rels entries and the manifest branch
# declaration are removed/changed (WEIF 10003-1, 5.1/5.2; -3, 6.7).
import copy
parts_u = {n: b for n, b in parts.items()
           if n not in ("uotx/document.xml", "uotx/PublicRes.xml",
                        "META-INF/manifest.json")}
parts_u["_rels/.rels"] = "".join(rels_uotx).encode()
manifest_u = copy.deepcopy(manifest)
manifest_u.update({
    "branch": "UOTX", "branchDesignation": "10031-1 (1.5)",
    "xmlElements": False,
    "edition": "first edition, 2026-12-27, WEIF 1.5 amendment 10031-1, combined dual-set volume "
               "(this file: UOTX 1.5, no XML element layer)"})
del manifest_u["xmlReference"], manifest_u["xmlPublicRes"]
dual_u, order_u = assemble(parts_u, manifest_u)
for ext in ("uotx", "pdf"):
    (STD / f"WEIF-10003-combined-UOTX-dual.{ext}").write_bytes(dual_u)
print(json.dumps({"pages": len(pages), "boxes": len(boxes),
                  "pdfSetBytes": len(pdf_set), "irSha256": ir_sha,
                  "UOTX/X": {"dualBytes": len(dual_x),
                             "sha256": sha(dual_x), "parts": len(order_x)},
                  "UOTX": {"dualBytes": len(dual_u),
                           "sha256": sha(dual_u), "parts": len(order_u)}},
                 indent=1))
