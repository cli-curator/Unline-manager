#!/usr/bin/env python3
"""Re-attach WEIF standard dual-sets complete (user 2026-12-27: 全都齐).

Preserve-mode duals lacked: head beacon @14, binary marker, XMP
uotx:irSha256, manifest part hashes. This rewrites the PDF set head,
injects the XMP property (with pdfaExtension schema, as in
tools/light_build.py which passes veraPDF 3b), rebuilds the classic
xref, completes the manifest, and re-zips the UOTX set unchanged
otherwise. IR/fonts/parts bytes are untouched.
"""
import hashlib, io, json, re, sys, zipfile
from pathlib import Path

STD = Path(__file__).parent
MAGIC = b"UOTX\x00\x01\x01\x00WEIF\x10\x03\x00\x01"  # 16B
HEAD = b"%PDF-1.7\n%\xe2\xe3\xcf\xd3" + MAGIC + b"\n"  # beacon @14
sha = lambda b: hashlib.sha256(b).hexdigest()

ZERO64 = "0" * 64
XMP_PROP = (
 '<rdf:Description rdf:about="" xmlns:uotx="urn:weif:10003-1:uotx">'
 '<uotx:irSha256>{}</uotx:irSha256>'
 '<uotx:pdfSha256>' + ZERO64 + '</uotx:pdfSha256>'
 '<uotx:uotxPartsSha256>' + ZERO64 + '</uotx:uotxPartsSha256>'
 '</rdf:Description>')

def _prop(name, desc):
    return ('<rdf:li rdf:parseType="Resource">'
     f'<pdfaProperty:name>{name}</pdfaProperty:name>'
     '<pdfaProperty:valueType>Text</pdfaProperty:valueType>'
     '<pdfaProperty:category>internal</pdfaProperty:category>'
     f'<pdfaProperty:description>{desc}</pdfaProperty:description></rdf:li>')

def parts_digest(parts, order):
    seg = ",".join(f'"{n}":"{sha(parts[n])}"' for n in order
                   if n != "META-INF/manifest.json")
    return sha(seg.encode())

def patch_tag(pdf, tag, value):
    open_b = f"<uotx:{tag}>".encode()
    i = pdf.find(open_b); assert i >= 0, tag
    v = i + len(open_b)
    return pdf[:v] + value.encode() + pdf[v+64:]

def seal_pdf(pdf, parts, order):
    a = patch_tag(pdf, "uotxPartsSha256", parts_digest(parts, order))
    zeroed = patch_tag(a, "pdfSha256", ZERO64)
    return patch_tag(a, "pdfSha256", sha(zeroed))

def integrity(pdf, parts, order, ir_sha):
    return {"sealVersion": 1, "irSha256": ir_sha,
            "pdfSha256": sha(patch_tag(pdf, "pdfSha256", ZERO64)),
            "uotxPartsSha256": parts_digest(parts, order),
            "payloadOffset": len(pdf), "beaconOffset": 14}
# merged into the existing pdfaExtension:schemas Bag (a second schemas
# node makes veraPDF reject the XMP packet as duplicate)
XMP_SCHEMA_LI = (
 '<rdf:li rdf:parseType="Resource">'
 '<pdfaSchema:schema>UOTX</pdfaSchema:schema>'
 '<pdfaSchema:namespaceURI>urn:weif:10003-1:uotx</pdfaSchema:namespaceURI>'
 '<pdfaSchema:prefix>uotx</pdfaSchema:prefix>'
 '<pdfaSchema:property><rdf:Seq><rdf:li rdf:parseType="Resource">'
 '<pdfaProperty:name>irSha256</pdfaProperty:name>'
 '<pdfaProperty:valueType>Text</pdfaProperty:valueType>'
 '<pdfaProperty:category>internal</pdfaProperty:category>'
 '<pdfaProperty:description>SHA-256 of shared IR (uotx/document.fb)'
 '</pdfaProperty:description></rdf:li>'
 + _prop("pdfSha256", "SHA-256 of PDF set with this field zeroed")
 + _prop("uotxPartsSha256", "SHA-256 of UOTX parts hash table")
 + '</rdf:Seq></pdfaSchema:property>'
 '</rdf:li>')

def rebuild_xref(pdf: bytes):
    cut = pdf.rindex(b"\nxref\n")
    body = pdf[:cut + 1]
    trailer = re.search(rb"trailer\n(<<.*?>>)\nstartxref", pdf, re.S).group(1)
    size = int(re.search(rb"/Size (\d+)", trailer).group(1))
    offs = {}
    for m in re.finditer(rb"(?m)^(\d+) 0 obj\b", body):
        offs[int(m.group(1))] = m.start()
    assert len(offs) == size - 1, (len(offs), size)
    xref = len(body)
    out = bytearray(body)
    out += f"xref\n0 {size}\n0000000000 65535 f\r\n".encode()
    for i in range(1, size):
        out += f"{offs[i]:010d} 00000 n\r\n".encode()
    out += b"trailer\n" + trailer + f"\nstartxref\n{xref}\n%%EOF".encode()
    return bytes(out), xref

def edit_pdf(pdf: bytes, ir_sha: str):
    assert pdf.startswith(b"%PDF-1.7\n")
    body = pdf[pdf.index(b"1 0 obj"):]
    pdf = HEAD + body
    # XMP stream: insert irSha256 + schema before </rdf:RDF>
    m = re.search(rb"(\d+) 0 obj\n(<<[^>]*?/Subtype/XML[^>]*?>>)\nstream\n", pdf)
    assert m, "XMP stream not found"
    ln = int(re.search(rb"/Length (\d+)", m.group(2)).group(1))
    start, end = m.end(), m.end() + ln
    xmp = pdf[start:end].decode("utf-8")
    assert "irSha256" not in xmp
    assert "</rdf:RDF>" in xmp
    anchor = "<pdfaExtension:schemas><rdf:Bag>"
    assert anchor in xmp, "existing pdfaExtension:schemas Bag not found"
    xmp = xmp.replace(anchor, anchor + XMP_SCHEMA_LI, 1)
    xmp = xmp.replace("</rdf:RDF>", XMP_PROP.format(ir_sha) + "</rdf:RDF>", 1)
    xb = xmp.encode("utf-8")
    d = re.sub(rb"/Length \d+", b"/Length %d" % len(xb), m.group(2))
    pdf = pdf[:m.start(2)] + d + b"\nstream\n" + xb + pdf[end:]
    return rebuild_xref(pdf)

def reattach(part: int, out_dir: Path):
    src = STD / f"WEIF-10003-{part}-dual.uotx"
    data = src.read_bytes()
    payload = data.find(MAGIC + b"PK\x03\x04")
    assert payload > 0
    pdf_old = data[:payload]
    z = zipfile.ZipFile(io.BytesIO(data[payload + 16:]))
    order = [i.filename for i in z.infolist()]
    parts = {n: z.read(n) for n in order}
    manifest = json.loads(parts["META-INF/manifest.json"])
    ir_sha = sha(parts["uotx/document.fb"])
    pdf, xref = edit_pdf(pdf_old, ir_sha)
    pdf = seal_pdf(pdf, parts, order)
    manifest.update({
        "formatVersion": "1.5", "weif": "10031-1(1.5)",
        "branchDesignation": "10031-3",
        "integrity": integrity(pdf, parts, order, ir_sha),
        "mode": "dual-complete",
        "beacon": "@14 (after PDF magic + binary marker)",
        "pdfSetBytes": len(pdf), "pdfSetSha256": sha(pdf),
        "irSha256": ir_sha, "irFbSha256": ir_sha,
        "irJsonSha256": sha(parts["uotx/document.json"]),
        "sha256": {n: sha(parts[n]) for n in order
                   if n != "META-INF/manifest.json"},
        "hashNote": "sha256 covers every part except META-INF/manifest.json "
                    "itself (self-reference); irSha256 is the SHA-256 of "
                    "uotx/document.fb, identical in PDF XMP and here.",
    })
    parts["META-INF/manifest.json"] = json.dumps(
        manifest, ensure_ascii=False, indent=1).encode()
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as zo:
        for name in order:
            zi = zipfile.ZipInfo(name)
            zi.compress_type = (zipfile.ZIP_STORED if name == "mimetype"
                                else zipfile.ZIP_DEFLATED)
            zo.writestr(zi, parts[name])
        zo.comment = f"\nstartxref\n{xref}\n%%EOF\n".encode()
    dual = pdf + MAGIC + buf.getvalue()
    out_dir.mkdir(parents=True, exist_ok=True)
    for ext in ("uotx", "pdf"):
        (out_dir / f"WEIF-10003-{part}-dual.{ext}").write_bytes(dual)
    (out_dir / f"WEIF-10003-{part}.pdf").write_bytes(pdf)
    return {"part": part, "oldDual": len(data), "oldSha256": sha(data),
            "pdfBytes": len(pdf), "dualBytes": len(dual),
            "sha256": sha(dual), "irSha256": ir_sha,
            "parts": len(order), "hashEntries": len(manifest["sha256"])}

if __name__ == "__main__":
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else STD
    parts = [int(x) for x in sys.argv[2:]] or [1, 2, 3, 4]
    for p in parts:
        print(json.dumps(reattach(p, out), indent=1))
