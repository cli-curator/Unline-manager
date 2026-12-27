#!/usr/bin/env python3
"""UOTX dual-set lightweighting: each set cut, shared resources stored once.

User idea (2026-12-27): lighten the PDF set and the UOTX set, stick the
two light halves together so the total is about one PDF's volume.

Where the weight was (measured):
  fusion-head-3b 18108B = PDF set 15406 + UOTX set 2702
    PDF: subset font flate 9008 (hinting tables!), XMP 2401 uncompressed
         (verbose pdfaExtension schema), ICC 360, content/cmap rest
    UOTX: document.fb 673 deflated, manifest+xml ~800, fallback svg
  design-dual 117125B = PDF set 87754 + UOTX set 29371
    PDF: CJK subset fonts ~57k flate (already unhinted, glyf outlines),
         hero image FlateDecode RGB 14864, XMP 2403
    UOTX: entries STORED uncompressed! fallback/page.svg 11409 duplicates
         the IR as SVG, media/hero.png 10085 duplicates the PDF image,
         document.fb 5180 stored

Lightening, shared-resource style (store once, reference from both):
  PDF set : font subset with hinting dropped (9008 -> ~3.5k flate),
            compact XMP (only irSha256 custom property + its schema),
            design hero image re-encoded DCTDecode JPEG (shared bytes:
            the UOTX set no longer carries its own hero.png, its manifest
            points at the PDF image stream by offset/length/sha256)
  UOTX set: every entry deflate-9 (mimetype stays stored for sniffing),
            fallback/page.svg dropped (regenerable from document.fb IR;
            declared, archive profile would need it back),
            compact manifest JSON, xml parts without the fallback rel,
            design hero.png dropped -> sharedResources reference above
  Kept    : head beacon MAGIC @14, PDF/A-3b, dual parallel sets,
            shared tail, IR sha256 parity, core.wasm, document.fb bytes

Outputs (same bytes, two names each):
  samples/fusion-light.pdf/.uotx, samples/design-light.pdf/.uotx
  samples/light.json with the size ledger
"""
import hashlib, io, json, re, struct, sys, zipfile, zlib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import dual_build, head_magic_build

ROOT = Path(__file__).resolve().parent.parent
MAGIC = head_magic_build.MAGIC
HEAD = b"%PDF-1.7\n%\xe2\xe3\xcf\xd3" + MAGIC + b"\n"

# ---------- tight font subset (no hinting) ----------
def subset_font_tight(text):
    from fontTools import subset
    from fontTools.ttLib import TTFont
    f = TTFont(str(dual_build.FONT))
    opts = subset.Options(flavor=None, layout_features=[], name_IDs=[],
                          notdef_outline=True, recalc_bounds=True,
                          hinting=False, desubroutinize=True,
                          drop_tables=["GSUB", "GPOS", "GDEF", "kern",
                                       "hdmx", "LTSH", "VDMX", "meta", "DSIG"])
    ss = subset.Subsetter(options=opts)
    ss.populate(text=text)
    ss.subset(f)
    out = io.BytesIO(); f.save(out)
    cmap = f.getBestCmap(); order = f.getGlyphOrder()
    hmtx, upm = f["hmtx"], f["head"].unitsPerEm
    char2cid, widths = {}, {}
    for ch in sorted(set(text)):
        g = cmap.get(ord(ch))
        if g is None: continue
        cid = order.index(g)
        char2cid[ch] = cid
        widths[cid] = round(hmtx[g][0] * 1000 / upm)
    bbox = [round(v * 1000 / upm) for v in
            (f["head"].xMin, f["head"].yMin, f["head"].xMax, f["head"].yMax)]
    return out.getvalue(), char2cid, widths, bbox, upm

# ---------- compact XMP (swap stream, fix xref by rebuilding table) ----------
def compact_xmp(title, ir_sha, part=3):
    return f'''<?xpacket begin="\ufeff" id="W5M0MpCehiHzreSzNTczkc9d"?>
<x:xmpmeta xmlns:x="adobe:ns:meta/"><rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">
<rdf:Description rdf:about="" xmlns:pdfaid="http://www.aiim.org/pdfa/ns/id/"><pdfaid:part>{part}</pdfaid:part><pdfaid:conformance>B</pdfaid:conformance></rdf:Description>
<rdf:Description rdf:about="" xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:title><rdf:Alt><rdf:li xml:lang="x-default">{title}</rdf:li></rdf:Alt></dc:title></rdf:Description>
<rdf:Description rdf:about="" xmlns:pdf="http://ns.adobe.com/pdf/1.3/"><pdf:Producer>UOTX dual builder (WEIF 10003-1(1.1))</pdf:Producer></rdf:Description>
<rdf:Description rdf:about="" xmlns:uotx="urn:weif:10003-1:uotx"><uotx:irSha256>{ir_sha}</uotx:irSha256></rdf:Description>
<rdf:Description rdf:about="" xmlns:pdfaExtension="http://www.aiim.org/pdfa/ns/extension/" xmlns:pdfaSchema="http://www.aiim.org/pdfa/ns/schema#" xmlns:pdfaProperty="http://www.aiim.org/pdfa/ns/property#"><pdfaExtension:schemas><rdf:Bag><rdf:li rdf:parseType="Resource"><pdfaSchema:schema>UOTX</pdfaSchema:schema><pdfaSchema:namespaceURI>urn:weif:10003-1:uotx</pdfaSchema:namespaceURI><pdfaSchema:prefix>uotx</pdfaSchema:prefix><pdfaSchema:property><rdf:Seq><rdf:li rdf:parseType="Resource"><pdfaProperty:name>irSha256</pdfaProperty:name><pdfaProperty:valueType>Text</pdfaProperty:valueType><pdfaProperty:category>internal</pdfaProperty:category><pdfaProperty:description>SHA-256 of shared IR</pdfaProperty:description></rdf:li></rdf:Seq></pdfaSchema:property></rdf:li></rdf:Bag></pdfaExtension:schemas></rdf:Description>
</rdf:RDF></x:xmpmeta>
<?xpacket end="w"?>'''.encode()

def replace_stream(pdf: bytes, marker: bytes, new: bytes, new_dict_extra=b""):
    """Replace the stream whose dict contains marker; rebuild xref table.
    Only for our own classic-xref PDFs."""
    m = re.search(rb"(\d+) 0 obj\n(<<[^>]*?" + re.escape(marker) +
                  rb"[^>]*?>>)\nstream\n", pdf, re.S)
    assert m, marker
    ln = int(re.search(rb"/Length (\d+)", m.group(2)).group(1))
    start, end = m.end(), m.end() + ln
    d = re.sub(rb"/Length \d+", b"/Length %d" % len(new), m.group(2))
    d = re.sub(rb"\s*/Filter /FlateDecode", b"", d)
    if new_dict_extra:
        d = d[:-2] + new_dict_extra + b">>"
    out = pdf[:m.start(2)] + d + b"\nstream\n" + new + pdf[end:]
    return rebuild_xref(out)

def rebuild_xref(pdf: bytes):
    # drop old xref+trailer, rebuild from object scan
    cut = pdf.rindex(b"\nxref\n")
    body = pdf[:cut + 1]
    objs = [(int(m.group(1)), m.start()) for m in
            re.finditer(rb"(?m)^(\d+) 0 obj\n", body)]
    n = max(i for i, _ in objs) + 1
    offs = dict(objs)
    xref = len(body)
    out = bytearray(body)
    out += f"xref\n0 {n}\n0000000000 65535 f \n".encode()
    for i in range(1, n):
        out += f"{offs[i]:010d} 00000 n \n".encode()
    trailer = re.search(rb"trailer\n(<<.*?>>)\nstartxref", pdf, re.S).group(1)
    trailer = re.sub(rb"/Size \d+", b"/Size %d" % n, trailer)
    out += b"trailer\n" + trailer + f"\nstartxref\n{xref}\n%%EOF\n".encode()
    return bytes(out), xref

# ---------- light UOTX set ----------
def light_uotx(parts: dict, shared=None):
    """parts: name->bytes (without manifest/fallback). Returns MAGIC+ZIP."""
    manifest = {"format": "UOTX", "weif": "10003-1(1.1)",
                "sha256": {k: hashlib.sha256(v).hexdigest()
                           for k, v in sorted(parts.items())}}
    if shared:
        manifest["sharedResources"] = shared
    parts = dict(parts)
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
    return MAGIC + buf.getvalue()

def read_parts(uotx: bytes):
    off = uotx.index(MAGIC + b"PK\x03\x04") if MAGIC + b"PK\x03\x04" in uotx \
        else uotx.index(MAGIC)
    z = zipfile.ZipFile(io.BytesIO(uotx[off + 16:]))
    return {n: z.read(n) for n in z.namelist()}

def assemble(pdf: bytes, xref: int, uotx_set: bytes):
    tail = b"\nstartxref\n%d\n%%%%EOF\n" % xref
    u = bytearray(uotx_set)
    eocd = u.rfind(b"PK\x05\x06")
    assert struct.unpack_from("<H", u, eocd + 20)[0] == 0
    struct.pack_into("<H", u, eocd + 20, len(tail))
    return head_magic_build.rehead(pdf + bytes(u) + tail, HEAD)

XML_CT = ('<?xml version="1.0"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
          '<Default Extension="fb" ContentType="application/vnd.uotx.document+flatbuffers"/>'
          '<Default Extension="wasm" ContentType="application/wasm"/>'
          '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/></Types>').encode()
XML_RELS = ('<?xml version="1.0"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Id="rId1" Type="urn:weif:10003-1:document" Target="uotx/document.fb"/>'
            '<Relationship Id="rId2" Type="urn:weif:10003-1:engine" Target="engine/core.wasm"/></Relationships>').encode()

def main():
    ledger = {}
    # ---- fusion light ----
    src = (ROOT / "samples/fusion.uotx").read_bytes()
    title, pw, ph, boxes, ir_sha = dual_build.read_ir(src)
    orig = (ROOT / "samples/fusion-head-3b.uotx").read_bytes()
    dual_build.subset_font = subset_font_tight
    pdf, _ = dual_build.build_pdf(title, pw, ph, boxes, ir_sha, pdfa_part=3)
    pdf, xref = replace_stream(pdf, b"/Subtype /XML",
                               compact_xmp(title, ir_sha))
    parts = read_parts(src)
    light_parts = {"mimetype": parts["mimetype"], "[Content_Types].xml": XML_CT,
                   "_rels/.rels": XML_RELS, "engine/core.wasm": parts["engine/core.wasm"],
                   "uotx/document.fb": parts["uotx/document.fb"]}
    uset = light_uotx(light_parts)
    data = assemble(pdf, xref, uset)
    for n in ("fusion-light.pdf", "fusion-light.uotx"):
        (ROOT / "samples" / n).write_bytes(data)
    ledger["fusion"] = dict(orig_dual=len(orig), orig_pdf_set=15406,
                            light_dual=len(data), light_pdf_set=len(pdf) + 16,
                            light_uotx_set=len(uset) + 22,
                            sha256=hashlib.sha256(data).hexdigest())

    # ---- design light ----
    dsrc = (ROOT / "samples/design-dual.uotx").read_bytes()
    dparts = read_parts(dsrc)
    dtitle, _, _, dboxes, dir_sha = dual_build.read_ir(dsrc)
    payload_off = dsrc.index(MAGIC + b"PK\x03\x04")
    dpdf = dsrc[:payload_off]
    # hero image: FlateDecode RGB -> DCTDecode JPEG, stored once in PDF set;
    # UOTX set references it instead of carrying hero.png
    from PIL import Image
    hero = Image.open(io.BytesIO(dparts["media/hero.png"])).convert("RGB")
    # synthetic flat graphics: JPEG is bigger (30k); FlateDecode with PNG
    # Up predictor (DecodeParms Predictor 15) beats plain flate 14864->~8k
    w, h = hero.size; raw = hero.tobytes(); stride = w * 3
    rows = bytearray(); prev = bytes(stride)
    for y in range(h):
        r = raw[y * stride:(y + 1) * stride]
        rows.append(2)
        rows += bytes((r[i] - prev[i]) & 255 for i in range(stride))
        prev = r
    jpeg = zlib.compress(bytes(rows), 9)   # shared stream bytes (flate)
    dpdf, dxref = replace_stream(
        dpdf, b"/Subtype /Image", jpeg,
        b" /Filter /FlateDecode /DecodeParms << /Predictor 15 /Colors 3"
        b" /BitsPerComponent 8 /Columns %d >>" % w)
    # fix the XMP part number to 3 while slimming (design was still 2b)
    dpdf, dxref = replace_stream(dpdf, b"/Subtype /XML",
                                 compact_xmp(dtitle, dir_sha, part=3))
    # locate shared image stream in final PDF set (beacon adds 16B)
    m = re.search(rb"/Subtype /Image.*?/Length (\d+).*?>>\nstream\n",
                  dpdf, re.S)
    img_off, img_len = m.end() + 16, int(m.group(1))
    shared = {"media/hero.flate-rgb": {
        "in": "pdf-set", "offset": img_off, "length": img_len,
        "sha256": hashlib.sha256(jpeg).hexdigest(),
        "width": hero.width, "height": hero.height, "codec": "flate-rgb-predictor15"}}
    dlight = {"mimetype": dparts["mimetype"], "[Content_Types].xml": XML_CT,
              "_rels/.rels": XML_RELS, "engine/core.wasm": dparts["engine/core.wasm"],
              "uotx/document.fb": dparts["uotx/document.fb"]}
    duset = light_uotx(dlight, shared=shared)
    ddata = assemble(dpdf, dxref, duset)
    assert ddata[img_off:img_off + img_len] == jpeg
    for n in ("design-light.pdf", "design-light.uotx"):
        (ROOT / "samples" / n).write_bytes(ddata)
    ledger["design"] = dict(orig_dual=len(dsrc), orig_pdf_set=payload_off,
                            light_dual=len(ddata), light_pdf_set=len(dpdf) + 16,
                            light_uotx_set=len(duset) + 22,
                            shared_image_bytes=len(jpeg),
                            sha256=hashlib.sha256(ddata).hexdigest())
    (ROOT / "samples/light.json").write_text(json.dumps(ledger, indent=2))
    print(json.dumps(ledger, indent=2))

if __name__ == "__main__":
    main()
