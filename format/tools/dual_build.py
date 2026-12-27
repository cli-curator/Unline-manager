#!/usr/bin/env python3
"""UOTX dual parallel sets — NOT shell/core.

One file, two complete independent document sets side by side:
  [PDF set: %PDF-1.7 ... %%EOF][UOTX set: 16B magic + OPC/ZIP ... EOCD]
Neither embeds the other (no /AF, no /EmbeddedFiles in the PDF set;
no PDF part inside the UOTX set). Both are generated from the same IR
(uotx/document.fb). Whichever renderer is triggered reads its own set:
  - PDF software / pdf.js / application/pdf / .pdf  -> PDF set at offset 0
  - WEIF viewer / application/vnd.uotx+zip / .uotx -> scan magic, UOTX set
Parity is pinned by the IR sha256 carried in the PDF set's XMP
(uotx:irSha256) and in the UOTX set's manifest (document.fb entry).
"""
import hashlib, io, json, struct, sys, zipfile, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FONT = Path("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
ICC = Path.home() / ".local/pdfa-kit/pdfa/srgb.icc"
NOTE = "Dual parallel sets: PDF renderer reads this set; WEIF renderer reads the parallel UOTX set. Neither embeds the other."

# ---------- read UOTX set / IR ----------
def read_ir(uotx: bytes):
    magic = b"UOTX\x00\x01\x01\x00WEIF\x10\x03\x00\x01"
    off = uotx.index(magic)
    z = zipfile.ZipFile(io.BytesIO(uotx[off + 16:]))
    buf = z.read("uotx/document.fb")
    rd32 = lambda o: struct.unpack_from("<I", buf, o)[0]
    rdi = lambda o: struct.unpack_from("<i", buf, o)[0]
    def field(t, s):
        vt = t - rdi(t); vtl = struct.unpack_from("<H", buf, vt)[0]
        if 4 + s * 2 + 2 > vtl: return 0
        fo = struct.unpack_from("<H", buf, vt + 4 + s * 2)[0]
        return t + fo if fo else 0
    def s(t, slot):
        fo = field(t, slot)
        if not fo: return ""
        sp = fo + rd32(fo); n = rd32(sp)
        return buf[sp + 4:sp + 4 + n].decode()
    def vec(t, slot):
        fo = field(t, slot); vp = fo + rd32(fo); return vp, rd32(vp)
    def num(t, slot, fmt):
        fo = field(t, slot)
        return struct.unpack_from(fmt, buf, fo)[0] if fo else 0
    root = rd32(0); title = s(root, 3)
    pp, _ = vec(root, 4); page = pp + 4 + rd32(pp + 4)
    pw, ph = num(page, 0, "<i"), num(page, 1, "<i")
    bp, nb = vec(page, 2); boxes = []
    for i in range(nb):
        e = bp + 4 + i * 4; t = e + rd32(e)
        boxes.append(dict(id=num(t,0,"<I"), x=num(t,1,"<i"), y=num(t,2,"<i"),
                          w=num(t,3,"<i"), h=num(t,4,"<i"), kind=num(t,5,"<B"),
                          text=s(t,6)))
    return title, pw, ph, boxes, hashlib.sha256(buf).hexdigest()

# ---------- subset font ----------
def subset_font(text):
    from fontTools import subset
    from fontTools.ttLib import TTFont
    f = TTFont(str(FONT))
    opts = subset.Options(flavor=None, layout_features=[], name_IDs=[],
                          notdef_outline=True, recalc_bounds=True)
    ss = subset.Subsetter(options=opts)
    ss.populate(text=text)
    ss.subset(f)
    out = io.BytesIO(); f.save(out)
    cmap = f.getBestCmap()                      # unicode -> glyph name
    order = f.getGlyphOrder()                   # index = GID = CID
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

# ---------- build PDF set (PDF/A-2b default / 3b, no attachments) ----------
def build_pdf(title, pw, ph, boxes, ir_sha, pdfa_part=2):
    mm = 72 / 25.4 / 100.0                      # 1/100mm -> pt
    W, H = pw * mm, ph * mm
    all_text = title + NOTE + "".join(b["text"] for b in boxes)
    font_bytes, c2c, widths, bbox, _ = subset_font(all_text)
    def enc(t): return b"".join(struct.pack(">H", c2c.get(c, 0)) for c in t)
    def text_w(t, size): return sum(widths.get(c2c.get(c,0), 500) for c in t) / 1000 * size

    ops = [b"0.15 0.35 0.65 CS 0.7 w"]          # ICCBased via /CS1 below (replaced)
    ops = [b"/CS1 cs 0.10 0.30 0.60 sc /CS1 CS 0.10 0.30 0.60 SC 0.7 w"]
    for b in boxes:
        x, ytop = b["x"] * mm, H - b["y"] * mm
        w, h = b["w"] * mm, b["h"] * mm
        ops.append(f"{x:.2f} {ytop-h:.2f} {w:.2f} {h:.2f} re S".encode())
        size = min(11.0, h * 0.62)
        while size > 4 and text_w(b["text"], size) > w - 6:
            size -= 0.5
        ops.append(b"BT /F1 %.2f Tf %.2f %.2f Td <%s> Tj ET" %
                   (size, x + 3, ytop - h / 2 - size * 0.35, enc(b["text"]).hex().encode()))
    # PDF-set-only chrome note (declared; IR boxes above are identical)
    size = 7.5
    while text_w(NOTE, size) > W - 85 and size > 4: size -= 0.5
    ops.append(b"BT /F1 %.2f Tf %.2f %.2f Td <%s> Tj ET" %
               (size, 42, 36, enc(NOTE).hex().encode()))
    content = zlib.compress(b"\n".join(ops))

    # ToUnicode CMap
    pairs = sorted((cid, ord(ch)) for ch, cid in c2c.items())
    bf = [f"<{cid:04X}> <{u:04X}>" for cid, u in pairs]
    chunks = [bf[i:i+100] for i in range(0, len(bf), 100)]
    cmap_txt = ("/CIDInit /ProcSet findresource begin\n12 dict begin\nbegincmap\n"
                "/CIDSystemInfo << /Registry (Adobe) /Ordering (UCS) /Supplement 0 >> def\n"
                "/CMapName /Adobe-Identity-UCS def\n/CMapType 2 def\n"
                "1 begincodespacerange\n<0000> <FFFF>\nendcodespacerange\n" +
                "".join(f"{len(c)} beginbfchar\n" + "\n".join(c) + "\nendbfchar\n" for c in chunks) +
                "endcmap\nCMapName currentdict /CMap defineresource pop\nend\nend\n")
    w_arr = " ".join(f"{cid} [{w}]" for cid, w in sorted(widths.items()))
    icc = ICC.read_bytes()
    xmp = f'''<?xpacket begin="\ufeff" id="W5M0MpCehiHzreSzNTczkc9d"?>
<x:xmpmeta xmlns:x="adobe:ns:meta/"><rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">
<rdf:Description rdf:about="" xmlns:pdfaid="http://www.aiim.org/pdfa/ns/id/">
<pdfaid:part>{pdfa_part}</pdfaid:part><pdfaid:conformance>B</pdfaid:conformance></rdf:Description>
<rdf:Description rdf:about="" xmlns:dc="http://purl.org/dc/elements/1.1/">
<dc:title><rdf:Alt><rdf:li xml:lang="x-default">{title}</rdf:li></rdf:Alt></dc:title></rdf:Description>
<rdf:Description rdf:about="" xmlns:pdf="http://ns.adobe.com/pdf/1.3/">
<pdf:Producer>UOTX dual builder (WEIF 10003-1(1.1))</pdf:Producer></rdf:Description>
<rdf:Description rdf:about="" xmlns:uotx="urn:weif:10003-1:uotx">
<uotx:weif>10003-1(1.1)</uotx:weif><uotx:dual>parallel-sets</uotx:dual>
<uotx:irSha256>{ir_sha}</uotx:irSha256></rdf:Description>
<rdf:Description rdf:about="" xmlns:pdfaExtension="http://www.aiim.org/pdfa/ns/extension/" xmlns:pdfaSchema="http://www.aiim.org/pdfa/ns/schema#" xmlns:pdfaProperty="http://www.aiim.org/pdfa/ns/property#">
<pdfaExtension:schemas><rdf:Bag><rdf:li rdf:parseType="Resource">
<pdfaSchema:schema>UOTX dual parallel sets</pdfaSchema:schema>
<pdfaSchema:namespaceURI>urn:weif:10003-1:uotx</pdfaSchema:namespaceURI>
<pdfaSchema:prefix>uotx</pdfaSchema:prefix>
<pdfaSchema:property><rdf:Seq>
<rdf:li rdf:parseType="Resource"><pdfaProperty:name>weif</pdfaProperty:name><pdfaProperty:valueType>Text</pdfaProperty:valueType><pdfaProperty:category>internal</pdfaProperty:category><pdfaProperty:description>WEIF protocol version</pdfaProperty:description></rdf:li>
<rdf:li rdf:parseType="Resource"><pdfaProperty:name>dual</pdfaProperty:name><pdfaProperty:valueType>Text</pdfaProperty:valueType><pdfaProperty:category>internal</pdfaProperty:category><pdfaProperty:description>Parallel PDF and UOTX sets, neither embeds the other</pdfaProperty:description></rdf:li>
<rdf:li rdf:parseType="Resource"><pdfaProperty:name>irSha256</pdfaProperty:name><pdfaProperty:valueType>Text</pdfaProperty:valueType><pdfaProperty:category>internal</pdfaProperty:category><pdfaProperty:description>SHA-256 of shared IR uotx/document.fb</pdfaProperty:description></rdf:li>
</rdf:Seq></pdfaSchema:property></rdf:li></rdf:Bag></pdfaExtension:schemas></rdf:Description>
</rdf:RDF></x:xmpmeta>
<?xpacket end="w"?>'''.encode()

    objs = []
    def obj(body): objs.append(body); return len(objs)
    # placeholders resolved by fixed numbering below
    content_id, fontfile_id, descriptor_id, cidfont_id = 4, 5, 6, 7
    font_id, touni_id, icc_id, cs_id = 8, 9, 10, 11
    xmp_id, info_id = 12, 13
    objs = [None] * 13
    objs[0] = (f"<< /Type /Catalog /Pages 2 0 R /Metadata {xmp_id} 0 R "
               f"/OutputIntents [<< /Type /OutputIntent /S /GTS_PDFA1 "
               f"/OutputConditionIdentifier (sRGB IEC61966-2.1) "
               f"/Info (sRGB IEC61966-2.1) /DestOutputProfile {icc_id} 0 R >>] >>").encode()
    objs[1] = b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>"
    objs[2] = (f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {W:.2f} {H:.2f}] "
               f"/Resources << /Font << /F1 {font_id} 0 R >> "
               f"/ColorSpace << /CS1 {cs_id} 0 R >> >> /Contents {content_id} 0 R >>").encode()
    objs[3] = b"<< /Length %d /Filter /FlateDecode >>\nstream\n" % len(content) + content + b"\nendstream"
    fc = zlib.compress(font_bytes)
    objs[4] = (b"<< /Length %d /Filter /FlateDecode /Length1 %d >>\nstream\n"
               % (len(fc), len(font_bytes))) + fc + b"\nendstream"
    objs[5] = (f"<< /Type /FontDescriptor /FontName /ABCDEE+DejaVuSans /Flags 4 "
               f"/FontBBox [{bbox[0]} {bbox[1]} {bbox[2]} {bbox[3]}] /ItalicAngle 0 "
               f"/Ascent 928 /Descent -236 /CapHeight 729 /StemV 80 "
               f"/FontFile2 {fontfile_id} 0 R >>").encode()
    objs[6] = (f"<< /Type /Font /Subtype /CIDFontType2 /BaseFont /ABCDEE+DejaVuSans "
               f"/CIDSystemInfo << /Registry (Adobe) /Ordering (Identity) /Supplement 0 >> "
               f"/FontDescriptor {descriptor_id} 0 R /DW 500 /W [{w_arr}] "
               f"/CIDToGIDMap /Identity >>").encode()
    objs[7] = (f"<< /Type /Font /Subtype /Type0 /BaseFont /ABCDEE+DejaVuSans "
               f"/Encoding /Identity-H /DescendantFonts [{cidfont_id} 0 R] "
               f"/ToUnicode {touni_id} 0 R >>").encode()
    tc = zlib.compress(cmap_txt.encode())
    objs[8] = b"<< /Length %d /Filter /FlateDecode >>\nstream\n" % len(tc) + tc + b"\nendstream"
    ic = zlib.compress(icc)
    objs[9] = (b"<< /Length %d /Filter /FlateDecode /N 3 >>\nstream\n" % len(ic)) + ic + b"\nendstream"
    objs[10] = f"[/ICCBased {icc_id} 0 R]".encode()
    objs[11] = (b"<< /Type /Metadata /Subtype /XML /Length %d >>\nstream\n" % len(xmp)) + xmp + b"\nendstream"
    objs[12] = (f"<< /Title ({title}) /Producer (UOTX dual builder \\(WEIF 10003-1\\(1.1\\)\\)) >>").encode()

    out = bytearray(b"%PDF-1.7\n%\xe2\xe3\xcf\xd3\n")
    offsets = []
    for i, body in enumerate(objs, 1):
        offsets.append(len(out))
        out += f"{i} 0 obj\n".encode() + body + b"\nendobj\n"
    xref = len(out)
    out += f"xref\n0 {len(objs)+1}\n0000000000 65535 f \n".encode()
    for o in offsets:
        out += f"{o:010d} 00000 n \n".encode()
    docid = hashlib.md5(ir_sha.encode()).hexdigest()
    out += (f"trailer\n<< /Size {len(objs)+1} /Root 1 0 R /Info {info_id} 0 R "
            f"/ID [<{docid}><{docid}>] >>\nstartxref\n{xref}\n%%EOF\n").encode()
    return bytes(out), xref

def main():
    src = ROOT / "samples/fusion.uotx"
    uotx = src.read_bytes()
    title, pw, ph, boxes, ir_sha = read_ir(uotx)
    pdf, xref = build_pdf(title, pw, ph, boxes, ir_sha)
    # Shared-tail polyglot: the PDF startxref/%%EOF tail lives in the ZIP
    # EOCD comment of the UOTX set, so the file ends with %%EOF (PDF
    # readers find startxref within the last bytes, no reconstruction)
    # and is still a valid ZIP (comment is part of the format). Without
    # this, strict parsers (veraPDF) reject trailing data after %%EOF.
    tail = b"\nstartxref\n%d\n%%%%EOF\n" % xref
    u = bytearray(uotx)
    eocd = u.rfind(b"PK\x05\x06")
    assert eocd > 0 and struct.unpack_from("<H", u, eocd + 20)[0] == 0
    struct.pack_into("<H", u, eocd + 20, len(tail))
    dual = pdf + bytes(u) + tail          # parallel sets, no embedding
    for name in ("fusion-dual.pdf", "fusion-dual.uotx"):
        (ROOT / "samples" / name).write_bytes(dual)
    meta = dict(title=title, boxes=len(boxes), ir_sha256=ir_sha,
                pdf_set_bytes=len(pdf), uotx_set_bytes=len(uotx) + len(tail), zip_comment_tail=tail.decode(),
                uotx_set_offset=len(pdf), dual_bytes=len(dual),
                dual_sha256=hashlib.sha256(dual).hexdigest())
    (ROOT / "samples/fusion-dual.json").write_text(json.dumps(meta, indent=2))
    print(json.dumps(meta, indent=2))

if __name__ == "__main__":
    main()
