#!/usr/bin/env python3
"""Assemble qingye-cover-go.uotx from Go-typeset parts.

Typesetting (shaping, metrics, vector paths, bg) is done by
tools/qingye-go (go-text/typesetting + tdewolff/canvas). This script is
only the dual-set assembler reusing light_build, same as the Python
cover: PDF/A-3b set + UOTX set, beacon @14, shared bg stream, IR from
layout.json via the Go design-ir builder. No CSS anywhere: XPS fixed
coordinates + IR boxes, style is a box attribute.
"""
import hashlib, json, re, subprocess, sys, zlib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import light_build

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "samples/qingye-cover"
WORK = OUT / "go-work"
MM = 72 / 25.4
W, H = 210 * MM, 297 * MM
ICC = Path.home() / ".local/pdfa-kit/pdfa/srgb.icc"
GO = Path.home() / ".local/bin/go"
MAGIC = light_build.MAGIC

layout = json.loads((WORK / "layout.json").read_text())
ir = subprocess.run([str(GO), "run", "./tools/design-ir"],
                    input=json.dumps(layout, ensure_ascii=False).encode(),
                    capture_output=True, cwd=ROOT, check=True).stdout
ir_sha = hashlib.sha256(ir).hexdigest()
content = zlib.compress((WORK / "content.ops").read_bytes(), 9)
bg_stream = (WORK / "bg.flate").read_bytes()

xmp = light_build.compact_xmp("Kunase Aoba Character Archive - UOTX Go-typeset cover", ir_sha, part=3)
icc = zlib.compress(ICC.read_bytes(), 9)
objs = [None] * 9
objs[3] = b"<< /Length %d /Filter /FlateDecode >>\nstream\n" % len(content) + content + b"\nendstream"
objs[4] = (f"<< /Type /XObject /Subtype /Image /Width 420 /Height 594 "
           f"/ColorSpace 7 0 R /BitsPerComponent 8 /Filter /FlateDecode "
           f"/DecodeParms << /Predictor 15 /Colors 3 /BitsPerComponent 8 /Columns 420 >> "
           f"/Length {len(bg_stream)} >>\nstream\n").encode() + bg_stream + b"\nendstream"
objs[5] = b"<< /Length %d /Filter /FlateDecode /N 3 >>\nstream\n" % len(icc) + icc + b"\nendstream"
objs[6] = b"[/ICCBased 6 0 R]"
objs[7] = b"<< /Type /Metadata /Subtype /XML /Length %d >>\nstream\n" % len(xmp) + xmp + b"\nendstream"
objs[8] = b"<< /Title (Kunase Aoba - UOTX Go-typeset cover) /Producer (UOTX qingye-go typesetter) >>"
objs[0] = (b"<< /Type /Catalog /Pages 2 0 R /Metadata 8 0 R "
           b"/OutputIntents [<< /Type /OutputIntent /S /GTS_PDFA1 "
           b"/OutputConditionIdentifier (sRGB IEC61966-2.1) "
           b"/Info (sRGB IEC61966-2.1) /DestOutputProfile 6 0 R >>] >>")
objs[1] = b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>"
objs[2] = (f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {W:.2f} {H:.2f}] "
           f"/Resources << /ColorSpace << /CS1 7 0 R >> /XObject << /Im1 5 0 R >> >> "
           f"/Contents 4 0 R >>").encode()
out = bytearray(b"%PDF-1.7\n%\xe2\xe3\xcf\xd3\n"); offsets = []
for i, body in enumerate(objs, 1):
    offsets.append(len(out)); out += f"{i} 0 obj\n".encode() + body + b"\nendobj\n"
xref = len(out)
out += f"xref\n0 {len(objs)+1}\n0000000000 65535 f \n".encode()
for o in offsets: out += f"{o:010d} 00000 n \n".encode()
docid = hashlib.md5(ir_sha.encode()).hexdigest()
out += (f"trailer\n<< /Size {len(objs)+1} /Root 1 0 R /Info 9 0 R "
        f"/ID [<{docid}><{docid}>] >>\nstartxref\n{xref}\n%%EOF\n").encode()
pdf = bytes(out)

m = re.search(rb"/Subtype /Image.*?/Length (\d+).*?>>\nstream\n", pdf, re.S)
img_off, img_len = m.end() + 16, int(m.group(1))
assert img_len == len(bg_stream)
shared = {"media/cover-bg.flate-rgb": {
    "in": "pdf-set", "offset": img_off, "length": img_len,
    "sha256": hashlib.sha256(bg_stream).hexdigest(),
    "width": 420, "height": 594, "codec": "flate-rgb-predictor15"}}
parts = {"mimetype": b"application/vnd.uotx+zip; weif=10003-1(1.1)",
         "[Content_Types].xml": light_build.XML_CT,
         "_rels/.rels": light_build.XML_RELS,
         "engine/core.wasm": (ROOT / "engine/core.wasm").read_bytes(),
         "uotx/document.fb": ir}
uset = light_build.light_uotx(parts, shared=shared)
data = light_build.assemble(pdf, xref, uset)
assert data[14:14 + 16] == MAGIC
assert data[img_off:img_off + img_len] == bg_stream
for name in ("qingye-cover-go.uotx", "qingye-cover-go.pdf"):
    (OUT / name).write_bytes(data)
meta = dict(boxes=len(layout["boxes"]), ir_sha256=ir_sha,
            dual_bytes=len(data), pdf_set_bytes=len(pdf) + 16,
            uotx_set_bytes=len(data) - len(pdf) - 16,
            shared_bg_bytes=len(bg_stream), content_bytes=len(content),
            sha256=hashlib.sha256(data).hexdigest())
(OUT / "qingye-cover-go.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2))
print(json.dumps(meta, ensure_ascii=False, indent=2))
