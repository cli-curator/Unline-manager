#!/usr/bin/env python3
"""UOTX dual sample with the PDF set upgraded to PDF/A-3b.

User ruling 2026-12-27: PDF set must be the 3 series (3b), not the old
2 series. Same construction as fusion-head (dual parallel sets, head
beacon MAGIC at offset 14 right behind the PDF magic/binary comment),
only the PDF set's XMP identification changes: pdfaid:part 2 -> 3,
conformance stays B. PDF/A-3 (ISO 19005-3) is PDF 1.7 based like
PDF/A-2; its headline addition is allowing embedded files, which we do
NOT use -- the sets stay parallel, no /AF, no /EmbeddedFiles warehouse.
For this document the 2b->3b delta is exactly the part number
(measured: veraPDF -f 3b PASS, see pdfa3_head_verify.py / report).

Outputs (same bytes): samples/fusion-head-3b.pdf / .uotx
Meta: samples/fusion-head-3b.json
The 2b samples (fusion-dual.*, fusion-head.*) are left untouched as
comparison/history; dual_build.build_pdf(pdfa_part=...) defaults to 2.
"""
import hashlib, json, struct, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import dual_build, head_magic_build

ROOT = Path(__file__).resolve().parent.parent
MAGIC = head_magic_build.MAGIC
HEAD = b"%PDF-1.7\n%\xe2\xe3\xcf\xd3" + MAGIC + b"\n"   # beacon @14

def main():
    uotx = (ROOT / "samples/fusion.uotx").read_bytes()
    title, pw, ph, boxes, ir_sha = dual_build.read_ir(uotx)
    pdf, xref = dual_build.build_pdf(title, pw, ph, boxes, ir_sha, pdfa_part=3)
    assert b"<pdfaid:part>3</pdfaid:part>" in pdf
    assert b"<pdfaid:part>2</pdfaid:part>" not in pdf
    # shared-tail dual assembly, identical to dual_build.main()
    tail = b"\nstartxref\n%d\n%%%%EOF\n" % xref
    u = bytearray(uotx)
    eocd = u.rfind(b"PK\x05\x06")
    assert eocd > 0 and struct.unpack_from("<H", u, eocd + 20)[0] == 0
    struct.pack_into("<H", u, eocd + 20, len(tail))
    dual = pdf + bytes(u) + tail
    data = head_magic_build.rehead(dual, HEAD)
    outs = ("fusion-head-3b.pdf", "fusion-head-3b.uotx")
    for o in outs:
        (ROOT / "samples" / o).write_bytes(data)
    meta = dict(
        pdfa="3b", title=title, boxes=len(boxes), ir_sha256=ir_sha,
        head=HEAD.hex(), head_len=len(HEAD),
        beacon_magic_offset=data.index(MAGIC),
        payload_magic_offset=data.index(MAGIC + b"PK\x03\x04"),
        bytes=len(data), sha256=hashlib.sha256(data).hexdigest(),
        outputs=list(outs))
    (ROOT / "samples/fusion-head-3b.json").write_text(json.dumps(meta, indent=2))
    print(json.dumps(meta, indent=2))

if __name__ == "__main__":
    main()
