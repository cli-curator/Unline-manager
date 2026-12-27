#!/usr/bin/env python3
"""UOTX high-difficulty trial: rebuild the Qingye (Kunase Aoba) cover.

Source chosen: locker-pdfs/九濑青叶设定志-设计样张.pdf p.1 (richer than
V2.1 pre-synpdfa cover: sparkles, fine grid, SAMPLE label, band glow).
Typographic poster, no character image on the cover itself.

Method: one IR (XPS fixed coords 1/100mm) drives both sets.
PDF set: cover text drawn as glyph OUTLINE paths (no Tj, no embedded
font, no ToUnicode) -> cover text is NOT extractable from the PDF set,
per the user's cover rule. IR side carries the text, declared.
Shared resource stored once: background gradient+glow image stream in
the PDF set; UOTX manifest sharedResources points at it.
Beacon MAGIC @14, PDF/A-3b, dual parallel sets, shared tail.
"""
import hashlib, io, json, math, re, struct, subprocess, sys, zlib
from pathlib import Path
from PIL import Image
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import RecordingPen

sys.path.insert(0, str(Path(__file__).resolve().parent))
import light_build

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "samples/qingye-cover"
OUT.mkdir(parents=True, exist_ok=True)
MM = 72 / 25.4
W, H = 210 * MM, 297 * MM
TITLE = "九濑青叶 · 人物设定志（UOTX 复刻封面）"
FONTS = {
    "serif-black": Path.home() / "workspace/m200/rebuild/fonts/NotoSerifSC-Black.ttf",
    "sans": Path.home() / "workspace/m200/rebuild/fonts/NotoSansSC-Regular.ttf",
    "sans-bold": Path.home() / "workspace/m200/rebuild/fonts/NotoSansSC-Bold.ttf",
}
ICC = Path.home() / ".local/pdfa-kit/pdfa/srgb.icc"
GO = Path.home() / ".local/bin/go"
MAGIC = light_build.MAGIC

# colors sampled from the rendered source cover
BG = (4, 9, 11); INK = (0.957, 0.992, 0.984); TEAL = (0.05, 0.85, 0.78)
TEAL_D = (0.04, 0.55, 0.52); LABEL = (0.02, 0.72, 0.68)
GREY = (0.62, 0.70, 0.70); DARKTXT = (0.02, 0.20, 0.23)

# ---------------- IR boxes (1/100mm) ----------------
boxes = []
def box(x, y, w, h, kind, text, style, size_pt, ref=""):
    b = dict(id=len(boxes) + 1, x=int(x * 100), y=int(y * 100),
             w=int(w * 100), h=int(h * 100), kind=kind, text=text,
             style=style, size=int(size_pt * 10), ref=ref)
    boxes.append(b); return b

box(0, 0, 210, 297, 1, "封面底：深色渐变与斜带辉光（共享资源）", 0, 0,
    ref="media/cover-bg.flate-rgb")
box(128.5, 174.5, 81.5, 122.5, 2, "右下网格", 0, 0)
box(17, 268, 62, 5, 0, "KUNASE AOBA", 8, 9)
box(17, 275.5, 78, 4, 0, "CHARACTER ARCHIVE · COMPLETE COLLECTION", 8, 6)
box(59, 0, 82, 297, 2, "青绿斜带与双细线", 0, 0)
for i, ch in enumerate("九濑青叶"):
    box(15, 19 + i * 60, 68, 60, 0, ch, 1, 170)
box(87, 20, 15, 104, 0, "人物设定志", 2, 42)
for cx, cy, r in [(114, 41.5, 4.2), (31, 177, 2.6), (16, 246, 3.4), (124, 202, 2.4)]:
    box(cx - r, cy - r, 2 * r, 2 * r, 2, "四角星芒", 0, 0)
box(186, 16, 6, 140, 0, "SYNTHESIZER PDF/A · DESIGN PROOF · VOL.1-9", 8, 6.5)
box(137.8, 232.8, 63, 10.5, 2, "标签投影层", 0, 0)
box(136, 231, 63, 10.5, 2, "SAMPLE 标签底", 0, 0)
box(136, 231, 63, 10.5, 0, "SAMPLE · 设计风格样张", 3, 8.5)
box(128, 251, 78, 5, 0, "全九卷 · 122 KB 原文 · 图三幅", 4, 7.5)
box(128, 257.5, 78, 5, 0, "SYNTHESIZER PDF/A 设计层 · 无元数据", 4, 7.5)

layout = dict(title=TITLE, width=21000, height=29700, boxes=boxes)
ir = subprocess.run([str(GO), "run", "./tools/design-ir"],
                    input=json.dumps(layout, ensure_ascii=False).encode(),
                    capture_output=True, cwd=ROOT, check=True).stdout
ir_sha = hashlib.sha256(ir).hexdigest()

# ---------------- shared background image ----------------
def make_bg():
    w, h = 420, 594
    im = Image.new("RGB", (w, h)); px = im.load()
    # band centre line in mm: x = 128.2 - 0.2345*y
    for yy in range(h):
        ymm = yy / h * 297
        for xx in range(w):
            xmm = xx / w * 210
            t = (xmm / 210 * 0.4 + ymm / 297 * 0.6)
            r, g, b = 4 + 4 * t, 9 + 9 * t, 11 + 9 * t
            d = abs(xmm - (130.8 - 0.224 * ymm))  # distance-ish to band
            glow = max(0.0, 1 - d / 20) ** 2
            g += 20 * glow; b += 18 * glow; r += 2 * glow
            px[xx, yy] = (int(r), int(g), int(b))
    raw, stride = im.tobytes(), w * 3
    rows, prev = bytearray(), bytes(stride)
    for y in range(h):
        r = raw[y * stride:(y + 1) * stride]
        rows.append(2); rows += bytes((r[i] - prev[i]) & 255 for i in range(stride))
        prev = r
    return im, zlib.compress(bytes(rows), 9)
bg_im, bg_stream = make_bg()

# ---------------- glyph outlines -> PDF paths ----------------
_fonts = {}
def glyph_ops(ch, font, size_pt, x_pt, baseline_pt, rot=0.0, cx=0.0, cy=0.0, xscale=1.0):
    """Outline path ops for one glyph; baseline_pt is PDF y of baseline."""
    if font not in _fonts:
        f = TTFont(str(FONTS[font])); _fonts[font] = (f, f.getGlyphSet(), f.getBestCmap())
    f, gs, cmap = _fonts[font]
    gname = cmap.get(ord(ch))
    if gname is None: return [], size_pt * 0.5
    pen = RecordingPen(); gs[gname].draw(pen)
    scale = size_pt / f["head"].unitsPerEm
    adv = gs[gname].width * scale
    def T(p):
        x, y = x_pt + p[0] * scale * xscale, baseline_pt + p[1] * scale
        if rot:
            a = math.radians(rot); dx, dy = x - cx, y - cy
            x, y = cx + dx * math.cos(a) - dy * math.sin(a), cy + dx * math.sin(a) + dy * math.cos(a)
        return f"{x:.1f} {y:.1f}"
    ops, cur = [], None
    for cmd, pts in pen.value:
        if cmd == "moveTo":
            ops.append(f"{T(pts[0])} m"); cur = pts[0]
        elif cmd == "lineTo":
            ops.append(f"{T(pts[0])} l"); cur = pts[0]
        elif cmd == "curveTo":
            ops.append(f"{T(pts[0])} {T(pts[1])} {T(pts[2])} c"); cur = pts[2]
        elif cmd == "qCurveTo":
            # expand quadratic chain with implied on-curve points
            ctrls, end = pts[:-1], pts[-1]
            start = cur
            for i, c in enumerate(ctrls):
                if i + 1 < len(ctrls):
                    nxt = ((c[0] + ctrls[i + 1][0]) / 2, (c[1] + ctrls[i + 1][1]) / 2)
                else:
                    nxt = end if end is not None else start
                c1 = (start[0] + 2 / 3 * (c[0] - start[0]), start[1] + 2 / 3 * (c[1] - start[1]))
                c2 = (nxt[0] + 2 / 3 * (c[0] - nxt[0]), nxt[1] + 2 / 3 * (c[1] - nxt[1]))
                ops.append(f"{T(c1)} {T(c2)} {T(nxt)} c"); start = nxt
            cur = start
        elif cmd in ("closePath", "endPath"):
            ops.append("h")
    return ops, adv

def text_ops(text, font, size_pt, x_mm, top_mm, tracking_pt=0.0, rot=0.0, center_mm=None):
    """Horizontal outline text; top_mm = em top. Returns ops (fill set by caller)."""
    x = x_mm * MM
    if center_mm is not None:
        w = sum(glyph_ops(c, font, size_pt, 0, 0)[1] + tracking_pt for c in text) - tracking_pt
        x = center_mm * MM - w / 2
    baseline = H - top_mm * MM - size_pt * 0.88
    cx, cy = (center_mm or x_mm) * MM, baseline + size_pt * 0.35
    ops = []
    for ch in text:
        if ch != " ":
            o, adv = glyph_ops(ch, font, size_pt, x, baseline, rot, cx, cy)
            ops += o
        else:
            adv = size_pt * 0.32
        x += adv + tracking_pt
    return ops

def vtext_ops(text, font, size_pt, x_mm, top_mm, step_mm, xscale=1.0):
    ops = []
    for i, ch in enumerate(text):
        baseline = H - (top_mm + i * step_mm) * MM - size_pt * 0.88
        o, _ = glyph_ops(ch, font, size_pt, x_mm * MM, baseline, xscale=xscale)
        ops += o
    return ops

# ---------------- PDF content ----------------
ops = []
def fill(c): ops.append(("/CS1 cs %.3f %.3f %.3f sc" % c).encode())
def stroke(c, w): ops.append(("/CS1 CS %.3f %.3f %.3f SC %.2f w" % (*c, w)).encode())
def poly(points_mm, close=True):
    p = [(x * MM, H - y * MM) for x, y in points_mm]
    s = f"{p[0][0]:.2f} {p[0][1]:.2f} m " + " ".join(f"{x:.2f} {y:.2f} l" for x, y in p[1:])
    return (s + (" h f" if close else " S")).encode()

ops.append(f"q {W:.2f} 0 0 {H:.2f} 0 0 cm /Im1 Do Q".encode())   # shared bg
# grid
stroke((0.04, 0.20, 0.21), 0.35)
gx = 128.5
while gx <= 210.1:
    ops.append(poly([(gx, 174.5), (gx, 297)], close=False)); gx += 7.1
gy = 174.5
while gy <= 297.1:
    ops.append(poly([(128.5, gy), (210, gy)], close=False)); gy += 7.1
# bottom-left latin (under band, as source)
fill(INK); ops += [o.encode() for o in text_ops("KUNASE AOBA", "sans-bold", 10, 17, 267.5, tracking_pt=4.5)]
ops.append(b"f")
fill(TEAL); ops += [o.encode() for o in text_ops(
    "CHARACTER ARCHIVE · COMPLETE COLLECTION", "sans", 6, 17, 275.5, tracking_pt=2.4)]
ops.append(b"f")
# diagonal band + thin lines
fill(TEAL)
ops.append(poly([(128, -5), (133.6, -5), (65.1, 302), (59.5, 302)]))
fill((0.85, 0.92, 0.92))
ops.append(poly([(137.2, -5), (137.65, -5), (69.15, 302), (68.7, 302)]))
fill(TEAL_D)
ops.append(poly([(140.6, -5), (140.9, -5), (72.4, 302), (72.1, 302)]))
# main title (serif black outlines)
fill(INK)
for i, ch in enumerate("九濑青叶"):
    ops += [o.encode() for o in vtext_ops(ch, "serif-black", 170, 15, 19 + i * 60, 60, xscale=1.14)]
ops.append(b"f")
# vertical subtitle
fill(TEAL)
ops += [o.encode() for o in vtext_ops("人物设定志", "serif-black", 42, 87, 20, 20.5)]
ops.append(b"f")
# sparkles
def sparkle(cx, cy, r, col):
    pts = []
    for k in range(8):
        a = math.pi / 2 + k * math.pi / 4
        rr = r if k % 2 == 0 else r * 0.16
        pts.append((cx + rr * math.cos(a), cy - rr * math.sin(a)))
    fill(col); ops.append(poly(pts))
sparkle(114, 41.5, 4.2, TEAL); sparkle(31, 177, 2.6, TEAL)
sparkle(16, 246, 3.4, TEAL); sparkle(124, 202, 2.4, INK)
# side vertical text: glyphs rotated -90, stacked downward
fill(GREY)
side = "SYNTHESIZER PDF/A · DESIGN PROOF · VOL.1-9"
y_mm = 16
for ch in side:
    if ch != " ":
        baseline = H - y_mm * MM
        o, adv = glyph_ops(ch, "sans", 6.5, 189 * MM, baseline,
                           rot=-90, cx=189 * MM, cy=baseline)
        ops += [s.encode() for s in o]
    y_mm += (6.5 * 0.62 + 3.2) / MM
ops.append(b"f")
# label shadow + label + text (slight tilt)
fill(TEAL_D); ops.append(poly([(139.8, 232.8), (197.8, 230.8), (197.8, 241.3), (139.8, 243.3)]))
fill(LABEL);  ops.append(poly([(138, 231), (196, 229), (196, 239.5), (138, 241.5)]))
fill(DARKTXT)
ops += [o.encode() for o in text_ops("SAMPLE · 设计风格样张", "sans-bold", 8.5, 0, 234.0,
                                     tracking_pt=1.2, rot=1.8, center_mm=167)]
ops.append(b"f")
# small lines
fill(GREY)
ops += [o.encode() for o in text_ops("全九卷 · 122 KB 原文 · 图三幅", "sans", 7.5, 0, 251,
                                     tracking_pt=1.5, center_mm=167)]
ops.append(b"f")
fill(TEAL)
ops += [o.encode() for o in text_ops("SYNTHESIZER PDF/A 设计层 · 无元数据", "sans", 7.5, 0, 257.5,
                                     tracking_pt=1.2, center_mm=167)]
ops.append(b"f")
content = zlib.compress(b"\n".join(ops), 9)

# ---------------- PDF set assembly (no fonts at all) ----------------
xmp = light_build.compact_xmp("Kunase Aoba Character Archive - UOTX cover replica", ir_sha, part=3)
icc = ICC.read_bytes(); ic = zlib.compress(icc, 9)
objs = [None] * 8
# 1 catalog 2 pages 3 page 4 content 5 image 6 icc 7 cs 8 xmp 9 info
objs += [None]
objs[3] = b"<< /Length %d /Filter /FlateDecode >>\nstream\n" % len(content) + content + b"\nendstream"
objs[4] = (f"<< /Type /XObject /Subtype /Image /Width {bg_im.width} /Height {bg_im.height} "
           f"/ColorSpace 7 0 R /BitsPerComponent 8 /Filter /FlateDecode "
           f"/DecodeParms << /Predictor 15 /Colors 3 /BitsPerComponent 8 /Columns {bg_im.width} >> "
           f"/Length {len(bg_stream)} >>\nstream\n").encode() + bg_stream + b"\nendstream"
objs[5] = b"<< /Length %d /Filter /FlateDecode /N 3 >>\nstream\n" % len(ic) + ic + b"\nendstream"
objs[6] = b"[/ICCBased 6 0 R]"
objs[7] = b"<< /Type /Metadata /Subtype /XML /Length %d >>\nstream\n" % len(xmp) + xmp + b"\nendstream"
objs[8] = b"<< /Title (Kunase Aoba - UOTX cover replica) /Producer (UOTX qingye cover builder) >>"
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

# shared resource location (beacon adds 16B at head)
m = re.search(rb"/Subtype /Image.*?/Length (\d+).*?>>\nstream\n", pdf, re.S)
img_off, img_len = m.end() + 16, int(m.group(1))
assert img_len == len(bg_stream)
shared = {"media/cover-bg.flate-rgb": {
    "in": "pdf-set", "offset": img_off, "length": img_len,
    "sha256": hashlib.sha256(bg_stream).hexdigest(),
    "width": bg_im.width, "height": bg_im.height, "codec": "flate-rgb-predictor15"}}

parts = {"mimetype": b"application/vnd.uotx+zip; weif=10003-1(1.1)",
         "[Content_Types].xml": light_build.XML_CT,
         "_rels/.rels": light_build.XML_RELS,
         "engine/core.wasm": (ROOT / "engine/core.wasm").read_bytes(),
         "uotx/document.fb": ir}
uset = light_build.light_uotx(parts, shared=shared)
data = light_build.assemble(pdf, xref, uset)
assert data[14:14 + 16] == MAGIC, data[:40]
assert data[img_off:img_off + img_len] == bg_stream
for name in ("qingye-cover-light.uotx", "qingye-cover-light.pdf"):
    (OUT / name).write_bytes(data)
meta = dict(title=TITLE, boxes=len(boxes), ir_sha256=ir_sha,
            dual_bytes=len(data), pdf_set_bytes=len(pdf) + 16,
            uotx_set_bytes=len(data) - len(pdf) - 16,
            shared_bg_bytes=len(bg_stream), content_bytes=len(content),
            sha256=hashlib.sha256(data).hexdigest())
(OUT / "qingye-cover-light.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2))
print(json.dumps(meta, ensure_ascii=False, indent=2))
