#!/usr/bin/env python3
"""UOTX design/typesetting trial: complex page, dual parallel sets.

One shared IR (XPS-style fixed coordinates, 1/100mm) drives BOTH sets:
  [PDF set %PDF-1.7 .. %%EOF][UOTX set magic + OPC/ZIP]
so editing the layout once regenerates both -- no drift. Layout:
masthead + title, two columns (text | image+caption+panel), pull quote,
full-width table (header + zebra rows), footer. Chinese text, embedded
subset fonts (Noto Serif/Sans SC), embedded raster image in both sets
(PDF XObject / UOTX media/hero.png), SVG fallback in the UOTX set.
"""
import hashlib, io, json, math, struct, subprocess, sys, zipfile, zlib
from pathlib import Path
from PIL import Image, ImageDraw
from fontTools import subset
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
FONTS = {
    "serif": Path.home() / "workspace/m200/rebuild/fonts/NotoSerifSC-Medium.ttf",
    "sans":  Path.home() / "workspace/m200/rebuild/fonts/NotoSansSC-Regular.ttf",
    "bold":  Path.home() / "workspace/m200/rebuild/fonts/NotoSansSC-Bold.ttf",
}
ICC = Path.home() / ".local/pdfa-kit/pdfa/srgb.icc"
GO = Path.home() / ".local/bin/go"
MAGIC = b"UOTX\x00\x01\x01\x00WEIF\x10\x03\x00\x01"
TITLE = "UOTX 设计排版试用"
MM = 72 / 25.4                      # pt per mm
# style: (font, size_pt, color rgb, line_height factor)
STYLES = {
    0: ("sans", 9.5, (0.13, 0.16, 0.20), 1.55),   # body
    1: ("serif", 26.0, (0.04, 0.20, 0.38), 1.25), # title
    2: ("bold", 8.0, (0.00, 0.45, 0.55), 1.4),     # kicker
    3: ("bold", 12.0, (0.04, 0.28, 0.50), 1.35),   # heading
    4: ("sans", 8.0, (0.35, 0.40, 0.45), 1.45),    # caption
    5: ("bold", 9.0, (1, 1, 1), 1.35),             # table header
    6: ("sans", 9.0, (0.13, 0.16, 0.20), 1.35),    # table cell
    7: ("serif", 12.5, (0.04, 0.28, 0.50), 1.5),   # quote
    8: ("sans", 7.5, (0.45, 0.50, 0.55), 1.4),     # footer
    9: ("sans", 9.5, (0.13, 0.16, 0.20), 1.5),     # bullet
}
_metrics = {}
def metrics(font):
    if font not in _metrics:
        f = TTFont(str(FONTS[font]))
        _metrics[font] = (f.getBestCmap(), f["hmtx"], f["head"].unitsPerEm)
    return _metrics[font]
def text_w_mm(text, font, size_pt):
    cmap, hmtx, upm = metrics(font)
    return sum(hmtx[cmap[ord(c)]][0] if ord(c) in cmap else upm // 2
               for c in text) / upm * size_pt / MM
def wrap(text, font, size_pt, width_mm, indent_mm=0.0):
    """CJK breaks anywhere; Latin breaks at spaces. Returns lines."""
    lines, cur, first = [], "", True
    def limit(): return width_mm - (indent_mm if first else 0)
    for para in text.split("\n"):
        tokens, buf = [], ""
        for c in para:
            if ord(c) < 0x2E80 and c != " ":
                buf += c
            else:
                if buf: tokens.append(buf); buf = ""
                tokens.append(c)
        if buf: tokens.append(buf)
        for tok in tokens:
            trial = cur + tok
            if cur and text_w_mm(trial.strip(), font, size_pt) > limit():
                if tok in "，。、；：！？）」』%":   # kinsoku: never start a line
                    lines.append(cur.strip()[:-1])
                    cur = cur.strip()[-1] + tok
                else:
                    lines.append(cur.strip()); cur = "" if tok == " " else tok
                first = False
            else:
                cur = trial
        if cur.strip(): lines.append(cur.strip()); cur = ""
        first = False
    return lines

# ---------------- layout (1/100mm, A4) ----------------
boxes, _id = [], 0
def box(x, y, w, kind, text, style, ref="", h=None, indent=0.0):
    global _id; _id += 1
    font, size, _, lh = STYLES[style]
    if h is None:
        lines = wrap(text, font, size, w / 100, indent) if kind in (0, 3) else [text]
        h = int(len(lines) * size * lh / MM * 100) + 60
    b = dict(id=_id, x=x, y=y, w=w, h=h, kind=kind, text=text,
             style=style, size=int(size * 10), ref=ref, indent=indent)
    boxes.append(b); return b

L, CW = 1500, 18000                    # margin, content width
y = 1300
box(L, y, CW, 0, "UOTX · WEIF 10003-1(1.1) — 双栏 / 图片 / 表格", 2); y += 620
box(L, y, CW, 0, "固定版式，也可以好好排版", 1); y += 1250
box(L, y, CW, 0, "XPS 的干净坐标做地基，PDF 套与 UOTX 套共用同一份版式数据："
                 "改一处，两套一起变，不会出现不同步。", 0); y += 980
box(L, y, CW, 2, "", 0, h=28); y += 520           # rule (vector)
col_w, gutter = 8700, 600
lx, rx, top = L, L + col_w + gutter, y
# left column
ly = top
b = box(lx, ly, col_w, 0, "一、双栏正文", 3); ly += b["h"] + 180
for para in (
    "左栏是正文。文字按固定坐标落位，行长由栏宽决定，中文逐字断行、"
    "英文按词断行，首行缩进两个字。版式数据只存盒子与样式，渲染器"
    "照坐标画，不猜测、不重排，所以在哪个浏览器打开都长一个样。",
    "这正是 XPS 当年干净的地方：ZIP 容器、关系图、固定坐标指令，"
    "没有历史包袱。UOTX 在这块地基上补它缺的表单、多媒体、签章与"
    "档案规范，排版能力则直接用这一页来验。"):
    b = box(lx, ly, col_w, 0, para, 0, indent=6.7); ly += b["h"] + 260
box(lx, ly, 70, 2, "", 0, h=1500)                  # quote bar
b = box(lx + 420, ly + 60, col_w - 420, 0,
        "“编辑的那一套和 PDF 共用，数据结构依旧是 XPS。”", 7)
ly += 1750
b = box(lx, ly, col_w, 0, "二、为什么不会不同步", 3); ly += b["h"] + 180
b = box(lx, ly, col_w, 0,
        "PDF 套不是另一份文档，而是同一份盒子数据的另一种画法。"
        "两套并列在同一个文件里，触发哪个渲染器就用哪套；"
        "一致性由 IR 的 SHA-256 钉住，写在 PDF 的 XMP 与 UOTX 的清单里。",
        0, indent=6.7); ly += b["h"]
# right column: image + caption + panel
ry = top
img = box(rx, ry, col_w, 1, "蓝绿渐变与柱状示意图", 4, ref="media/hero.png", h=5800)
ry += img["h"] + 160
b = box(rx, ry, col_w, 0, "图 1  图片盒子：同一张图进 PDF 套作 XObject、"
        "进 UOTX 套作 media/hero.png，坐标与尺寸共用。", 4); ry += b["h"] + 300
panel_y = ry
b = box(rx, ry, col_w, 0, "本页验了什么", 3); ry += b["h"] + 140
for item in ("双栏：栏宽、栏距、首行缩进、引文条",
             "图片：嵌入、图注、替代文本进 IR",
             "表格：表头、斑马纹、单元格对齐",
             "文字：中文子集字体嵌入，可提取"):
    b = box(rx + 500, ry, col_w - 500, 0, item, 9); ry += b["h"] + 90
panel = box(rx, panel_y - 220, col_w, 2, "", 0, h=ry - panel_y + 420)
boxes.remove(panel); boxes.insert(boxes.index(img) + 2, panel)  # bg under panel text
# table, full width
ty = max(ly, ry) + 650
b = box(L, ty, CW, 0, "三、表格：五层架构一览", 3); ty += b["h"] + 220
cols = [3600, 4200, 6600, 3600]
rows = [("层", "部件", "作用", "状态"),
        ("容器", "OPC / ZIP + .rels", "干净底座，元数据可附加", "已跑通"),
        ("沙盒", "Go + wazero", "Wasm 机芯零权限运行", "已跑通"),
        ("排版", "XPS 坐标 + 样式", "双栏、图片、表格（本页）", "试用中"),
        ("数据", "FlatBuffers IR", "几何守卫，突出一角就报错", "已跑通"),
        ("吸收", "XPS + XLS + XSL", "三重融合导入同一 IR", "已跑通")]
for r, row in enumerate(rows):
    rh = 780 if r == 0 else 720
    cx = L
    for c, cell in enumerate(row):
        box(cx, ty, cols[c], 3, cell, 5 if r == 0 else 6, h=rh)
        cx += cols[c]
    ty += rh
ty += 620
b = box(L, ty, CW, 0, "四、结论", 3); ty += b["h"] + 180
b = box(L, ty, CW, 0,
        "这一页证明的是：UOTX 的盒子数据足够表达真实版式——双栏、图片、"
        "表格、引文、面板、页脚都在同一份 IR 里，PDF 套与 UOTX 套照同一份"
        "坐标渲染。缺的不是表达力，而是样式字段的正式定版与查看器实现；"
        "本样品用到的 style、字号与图片引用三个字段，已按附加槽位写进 IR，"
        "旧读取器不受影响。", 0, indent=6.7); ty += b["h"] + 520
for i, (num, lab) in enumerate(((str(len(boxes) + 12), "个盒子，一份 IR"),
                                ("2 套", "PDF 与 UOTX 并列"),
                                ("1 次", "编辑，两套同步"))):
    cx = L + i * 6200
    box(cx, ty, 5600, 2, "", 0, h=2100)
    box(cx + 500, ty + 280, 4600, 0, num, 1, h=1100)
    box(cx + 500, ty + 1450, 4600, 0, lab, 4, h=520)
ty += 2100 + 700
box(L, ty, CW, 2, "", 0, h=22); ty += 260
box(L, ty, 14000, 0, "UOTX 设计排版试用样品 · 双套并列，互不内嵌", 8)
box(L + 15000, ty, 3000, 0, "1 / 1", 8)
assert ty + 500 < 29700, f"overflow {ty}"
# geometry guard + overlap (vector bgs may underlap by design)
for b in boxes:
    assert 0 <= b["x"] and 0 <= b["y"] and b["x"] + b["w"] <= 21000 \
        and b["y"] + b["h"] <= 29700 and b["w"] > 0 and b["h"] > 0, b
solid = [b for b in boxes if b["kind"] != 2]
for i, a in enumerate(solid):
    for c in solid[i + 1:]:
        assert not (a["x"] < c["x"] + c["w"] and c["x"] < a["x"] + a["w"]
                    and a["y"] < c["y"] + c["h"] and c["y"] < a["y"] + a["h"]), (a, c)

# ---------------- image ----------------
def make_image():
    W, H = 870, 580
    im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im, "RGBA")
    for yy in range(H):
        t = yy / H
        d.line([(0, yy), (W, yy)],
               fill=(int(30 + 40 * t), int(130 + 70 * t), int(190 - 60 * t)))
    for cx, cy, r, a in [(150, 120, 130, 70), (720, 90, 90, 55), (620, 430, 160, 45)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255, a))
    for gx in range(0, W, 58):
        d.line([(gx, 0), (gx, H)], fill=(255, 255, 255, 36))
    bars = [0.42, 0.63, 0.55, 0.82, 0.95]
    for i, v in enumerate(bars):
        x0 = 110 + i * 140; y0 = H - 70 - int(v * 300)
        d.rounded_rectangle([x0, y0, x0 + 84, H - 70], 12,
                            fill=(255, 255, 255, 205))
    d.line([(70, H - 70), (W - 60, H - 70)], fill=(255, 255, 255, 230), width=4)
    buf = io.BytesIO(); im.save(buf, "PNG", optimize=True)
    return buf.getvalue(), im
png, pil_im = make_image()

# ---------------- IR via Go helper ----------------
layout = dict(title=TITLE, width=21000, height=29700,
              boxes=[{k: b[k] for k in ("id", "x", "y", "w", "h", "kind",
                                         "text", "style", "size", "ref")}
                     for b in boxes])
ir = subprocess.run([str(GO), "run", "./tools/design-ir"],
                    input=json.dumps(layout, ensure_ascii=False).encode(),
                    capture_output=True, cwd=ROOT, check=True).stdout
ir_sha = hashlib.sha256(ir).hexdigest()

# ---------------- SVG fallback (UOTX set alone renders) ----------------
def esc(s): return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="210mm" height="297mm" '
       'viewBox="0 0 210 297"><rect width="210" height="297" fill="white"/>']
for b in boxes:
    x, y, w, h = b["x"] / 100, b["y"] / 100, b["w"] / 100, b["h"] / 100
    font, size, col, lh = STYLES[b["style"]]
    fill = "#%02x%02x%02x" % tuple(int(c * 255) for c in col)
    if b["kind"] == 2:
        bg = "#e8f3f8" if w > 20 and h > 5 else "#0a7d8c"
        svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{bg}"/>')
    elif b["kind"] == 1:
        svg.append(f'<image x="{x}" y="{y}" width="{w}" height="{h}" '
                   f'href="../media/hero.png"><title>{esc(b["text"])}</title></image>')
    else:
        if b["kind"] == 3:
            row = (b["y"] - (ty - 0))  # shading decided below by style
            bg = "#0b4773" if b["style"] == 5 else "#f2f7fa"
            svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" '
                       f'fill="{bg}" stroke="#b9cdd8" stroke-width="0.2"/>')
        lines = wrap(b["text"], font, size, w - (6 if b["kind"] == 3 else 0),
                     b.get("indent", 0))
        for i, ln in enumerate(lines):
            ind = b.get("indent", 0) if i == 0 else 0
            pad = 3 if b["kind"] == 3 else 0
            yy = y + (h / 2 + size / MM * 0.35 if b["kind"] == 3
                      else (i + 0.85) * size * lh / MM)
            svg.append(f'<text x="{x + pad + ind:.1f}" y="{yy:.1f}" '
                       f'font-size="{size / MM:.2f}" fill="{fill}" '
                       f'font-family="sans-serif">{esc(ln)}</text>')
        if b["style"] == 9:
            svg.append(f'<circle cx="{x - 2.6}" cy="{y + 2.2}" r="0.9" fill="#0a7d8c"/>')
svg.append("</svg>")
svg_bytes = "".join(svg).encode()

# ---------------- UOTX set ----------------
core_wasm = (ROOT / "engine/core.wasm").read_bytes()
parts = {
    "mimetype": b"application/vnd.uotx+zip; weif=10003-1(1.1)",
    "[Content_Types].xml": ('<?xml version="1.0"?><Types xmlns="http://schemas.'
        'openxmlformats.org/package/2006/content-types">'
        '<Default Extension="fb" ContentType="application/vnd.uotx.document+flatbuffers"/>'
        '<Default Extension="wasm" ContentType="application/wasm"/>'
        '<Default Extension="svg" ContentType="image/svg+xml"/>'
        '<Default Extension="png" ContentType="image/png"/>'
        '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/></Types>').encode(),
    "_rels/.rels": ('<?xml version="1.0"?><Relationships xmlns="http://schemas.'
        'openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" Type="urn:weif:10003-1:document" Target="uotx/document.fb"/>'
        '<Relationship Id="rId2" Type="urn:weif:10003-1:engine" Target="engine/core.wasm"/>'
        '<Relationship Id="rId3" Type="urn:weif:10003-1:fallback" Target="fallback/page.svg"/>'
        '<Relationship Id="rId4" Type="urn:weif:10003-1:media" Target="media/hero.png"/></Relationships>').encode(),
    "uotx/document.fb": ir,
    "engine/core.wasm": core_wasm,
    "fallback/page.svg": svg_bytes,
    "media/hero.png": png,
}
manifest = {n: hashlib.sha256(d).hexdigest() for n, d in parts.items()}
parts["META-INF/manifest.json"] = json.dumps(
    {"format": "UOTX", "weif": "10003-1(1.1)", "title": TITLE,
     "sha256": manifest}, ensure_ascii=False, indent=2).encode()
zbuf = io.BytesIO()
with zipfile.ZipFile(zbuf, "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr(zipfile.ZipInfo("mimetype"), parts["mimetype"],
               compress_type=zipfile.ZIP_STORED)
    for n in sorted(parts):
        if n != "mimetype":
            z.writestr(zipfile.ZipInfo(n), parts[n])
uotx_set = MAGIC + zbuf.getvalue()

# ---------------- PDF set (PDF/A-2b, same boxes) ----------------
def subset_font(font, text):
    f = TTFont(str(FONTS[font]))
    opts = subset.Options(flavor=None, layout_features=[], name_IDs=[],
                          notdef_outline=True, recalc_bounds=True)
    ss = subset.Subsetter(options=opts); ss.populate(text=text); ss.subset(f)
    out = io.BytesIO(); f.save(out)
    cmap, order, hmtx, upm = f.getBestCmap(), f.getGlyphOrder(), f["hmtx"], f["head"].unitsPerEm
    c2c, widths = {}, {}
    for ch in sorted(set(text)):
        g = cmap.get(ord(ch))
        if g is None: continue
        c2c[ch] = order.index(g)
        widths[c2c[ch]] = round(hmtx[g][0] * 1000 / upm)
    bbox = [round(v * 1000 / upm) for v in
            (f["head"].xMin, f["head"].yMin, f["head"].xMax, f["head"].yMax)]
    return out.getvalue(), c2c, widths, bbox

all_text = TITLE + "".join(b["text"] for b in boxes)
font_objs = {}
for name in FONTS:
    used = "".join(b["text"] for b in boxes if STYLES[b["style"]][0] == name)
    if name == "sans": used += TITLE
    font_objs[name] = subset_font(name, used + " ")

W, H = 210 * MM, 297 * MM
def X(mm100): return mm100 / 100 * MM
def Ytop(mm100): return H - mm100 / 100 * MM
ops = []
def fill(col): ops.append(("/CS1 cs %.3f %.3f %.3f sc" % col).encode())
def stroke(col, wdt=0.6):
    ops.append(("/CS1 CS %.3f %.3f %.3f SC %.2f w" % (*col, wdt)).encode())
def rect(b, col, do_fill=True, do_stroke=False):
    fill(col)
    ops.append(f"{X(b['x']):.2f} {Ytop(b['y']+b['h']):.2f} {X(b['w']):.2f} "
               f"{X(b['h']):.2f} re {'B' if do_fill and do_stroke else 'f' if do_fill else 'S'}".encode())
table_top = min(b["y"] for b in boxes if b["kind"] == 3)
for b in boxes:
    font, size, col, lh = STYLES[b["style"]]
    if b["kind"] == 2:
        rect(b, (0.91, 0.95, 0.97) if b["w"] > 2000 and b["h"] > 500 else (0.04, 0.49, 0.55))
        continue
    if b["kind"] == 1:
        ops.append(f"q {X(b['w']):.2f} 0 0 {X(b['h']):.2f} {X(b['x']):.2f} "
                   f"{Ytop(b['y']+b['h']):.2f} cm /Im1 Do Q".encode())
        continue
    if b["kind"] == 3:
        row_idx = (b["y"] - table_top) // 720
        bg = (0.04, 0.28, 0.45) if b["style"] == 5 else \
             ((0.95, 0.97, 0.98) if row_idx % 2 == 0 else (1, 1, 1))
        stroke((0.73, 0.80, 0.85), 0.5); rect(b, bg, do_stroke=True)
    if b["style"] == 9:
        fill((0.04, 0.49, 0.55))
        cx, cy, r = X(b["x"]) - 7.5, Ytop(b["y"]) - 6.5, 2.6
        k = 0.5523 * r
        ops.append((f"{cx-r:.2f} {cy:.2f} m {cx-r:.2f} {cy+k:.2f} {cx-k:.2f} {cy+r:.2f} {cx:.2f} {cy+r:.2f} c "
                    f"{cx+k:.2f} {cy+r:.2f} {cx+r:.2f} {cy+k:.2f} {cx+r:.2f} {cy:.2f} c "
                    f"{cx+r:.2f} {cy-k:.2f} {cx+k:.2f} {cy-r:.2f} {cx:.2f} {cy-r:.2f} c "
                    f"{cx-k:.2f} {cy-r:.2f} {cx-r:.2f} {cy-k:.2f} {cx-r:.2f} {cy:.2f} c f").encode())
    _, c2c, _, _ = font_objs[font]
    enc = lambda t: b"".join(struct.pack(">H", c2c.get(c, 0)) for c in t).hex().encode()
    pad_mm = 3.0 if b["kind"] == 3 else 0.0
    lines = wrap(b["text"], font, size, b["w"] / 100 - 2 * pad_mm, b.get("indent", 0))
    fill(col)
    for i, ln in enumerate(lines):
        ind = b.get("indent", 0) if i == 0 else 0
        tx = X(b["x"]) + pad_mm * MM + ind * MM
        if b["kind"] == 3:
            ty_ = Ytop(b["y"] + b["h"] // 2) - size * 0.35
        elif b["style"] == 8 and b["text"] == "1 / 1":
            tx = X(b["x"] + b["w"]) - text_w_mm(ln, font, size) * MM
            ty_ = Ytop(b["y"]) - size * 0.85
        else:
            ty_ = Ytop(b["y"]) - (i + 0.85) * size * lh
        ops.append(b"BT /F_%s %.2f Tf %.2f %.2f Td <%s> Tj ET" %
                   (font.encode(), size, tx, ty_, enc(ln)))
content = zlib.compress(b"\n".join(ops))

def cmap_stream(c2c):
    pairs = sorted((cid, ord(ch)) for ch, cid in c2c.items())
    bf = [f"<{cid:04X}> <{u:04X}>" for cid, u in pairs]
    chunks = [bf[i:i+100] for i in range(0, len(bf), 100)]
    txt = ("/CIDInit /ProcSet findresource begin\n12 dict begin\nbegincmap\n"
           "/CIDSystemInfo << /Registry (Adobe) /Ordering (UCS) /Supplement 0 >> def\n"
           "/CMapName /Adobe-Identity-UCS def\n/CMapType 2 def\n"
           "1 begincodespacerange\n<0000> <FFFF>\nendcodespacerange\n" +
           "".join(f"{len(c)} beginbfchar\n" + "\n".join(c) + "\nendbfchar\n" for c in chunks) +
           "endcmap\nCMapName currentdict /CMap defineresource pop\nend\nend\n")
    return zlib.compress(txt.encode())

xmp = f'''<?xpacket begin="\ufeff" id="W5M0MpCehiHzreSzNTczkc9d"?>
<x:xmpmeta xmlns:x="adobe:ns:meta/"><rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">
<rdf:Description rdf:about="" xmlns:pdfaid="http://www.aiim.org/pdfa/ns/id/">
<pdfaid:part>2</pdfaid:part><pdfaid:conformance>B</pdfaid:conformance></rdf:Description>
<rdf:Description rdf:about="" xmlns:dc="http://purl.org/dc/elements/1.1/">
<dc:title><rdf:Alt><rdf:li xml:lang="x-default">{TITLE}</rdf:li></rdf:Alt></dc:title></rdf:Description>
<rdf:Description rdf:about="" xmlns:pdf="http://ns.adobe.com/pdf/1.3/">
<pdf:Producer>UOTX design builder (WEIF 10003-1(1.1))</pdf:Producer></rdf:Description>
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
def add(body): objs.append(body); return len(objs)
# reserve: 1 catalog 2 pages 3 page 4 content, then fonts/image/icc/xmp/info
objs = [None] * 4
font_ids = {}
for name, (fb, c2c, widths, bbox) in font_objs.items():
    fc = zlib.compress(fb)
    fid = add(b"<< /Length %d /Filter /FlateDecode /Length1 %d >>\nstream\n"
              % (len(fc), len(fb)) + fc + b"\nendstream")
    base = {"serif": "NotoSerifSC-Medium", "sans": "NotoSansSC-Regular",
            "bold": "NotoSansSC-Bold"}[name]
    desc = add((f"<< /Type /FontDescriptor /FontName /ABCDEE+{base} /Flags 4 "
                f"/FontBBox [{bbox[0]} {bbox[1]} {bbox[2]} {bbox[3]}] /ItalicAngle 0 "
                f"/Ascent 880 /Descent -120 /CapHeight 700 /StemV 80 "
                f"/FontFile2 {fid} 0 R >>").encode())
    w_arr = " ".join(f"{cid} [{w}]" for cid, w in sorted(widths.items()))
    cidf = add((f"<< /Type /Font /Subtype /CIDFontType2 /BaseFont /ABCDEE+{base} "
                f"/CIDSystemInfo << /Registry (Adobe) /Ordering (Identity) /Supplement 0 >> "
                f"/FontDescriptor {desc} 0 R /DW 1000 /W [{w_arr}] "
                f"/CIDToGIDMap /Identity >>").encode())
    tu = add(b"<< /Length %d /Filter /FlateDecode >>\nstream\n"
             % len(cmap_stream(c2c)) + cmap_stream(c2c) + b"\nendstream")
    font_ids[name] = add((f"<< /Type /Font /Subtype /Type0 /BaseFont /ABCDEE+{base} "
                          f"/Encoding /Identity-H /DescendantFonts [{cidf} 0 R] "
                          f"/ToUnicode {tu} 0 R >>").encode())
icc = ICC.read_bytes(); ic = zlib.compress(icc)
icc_id = add(b"<< /Length %d /Filter /FlateDecode /N 3 >>\nstream\n" % len(ic) + ic + b"\nendstream")
cs_id = add(f"[/ICCBased {icc_id} 0 R]".encode())
raw_img = zlib.compress(pil_im.tobytes(), 9)
img_id = add((f"<< /Type /XObject /Subtype /Image /Width {pil_im.width} "
              f"/Height {pil_im.height} /ColorSpace {cs_id} 0 R "
              f"/BitsPerComponent 8 /Filter /FlateDecode /Length {len(raw_img)} >>\nstream\n"
              ).encode() + raw_img + b"\nendstream")
xmp_id = add(b"<< /Type /Metadata /Subtype /XML /Length %d >>\nstream\n" % len(xmp) + xmp + b"\nendstream")
info_id = add(f"<< /Title ({TITLE}) /Producer (UOTX design builder) >>".encode()
              .replace(TITLE.encode(), b"UOTX Design Typesetting Trial"))
objs[0] = (f"<< /Type /Catalog /Pages 2 0 R /Metadata {xmp_id} 0 R "
           f"/OutputIntents [<< /Type /OutputIntent /S /GTS_PDFA1 "
           f"/OutputConditionIdentifier (sRGB IEC61966-2.1) "
           f"/Info (sRGB IEC61966-2.1) /DestOutputProfile {icc_id} 0 R >>] >>").encode()
objs[1] = b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>"
font_res = " ".join(f"/F_{n} {i} 0 R" for n, i in font_ids.items())
objs[2] = (f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {W:.2f} {H:.2f}] "
           f"/Resources << /Font << {font_res} >> /ColorSpace << /CS1 {cs_id} 0 R >> "
           f"/XObject << /Im1 {img_id} 0 R >> >> /Contents 4 0 R >>").encode()
objs[3] = b"<< /Length %d /Filter /FlateDecode >>\nstream\n" % len(content) + content + b"\nendstream"

out = bytearray(b"%PDF-1.7\n%\xe2\xe3\xcf\xd3\n"); offsets = []
for i, body in enumerate(objs, 1):
    offsets.append(len(out)); out += f"{i} 0 obj\n".encode() + body + b"\nendobj\n"
xref = len(out)
out += f"xref\n0 {len(objs)+1}\n0000000000 65535 f \n".encode()
for o in offsets: out += f"{o:010d} 00000 n \n".encode()
docid = hashlib.md5(ir_sha.encode()).hexdigest()
out += (f"trailer\n<< /Size {len(objs)+1} /Root 1 0 R /Info {info_id} 0 R "
        f"/ID [<{docid}><{docid}>] >>\nstartxref\n{xref}\n%%EOF\n").encode()
pdf_set = bytes(out)

# shared tail: PDF startxref/%%EOF in ZIP EOCD comment (as dual_build.py)
tail = b"\nstartxref\n%d\n%%%%EOF\n" % xref
u = bytearray(uotx_set)
eocd = u.rfind(b"PK\x05\x06")
assert eocd > 0 and struct.unpack_from("<H", u, eocd + 20)[0] == 0
struct.pack_into("<H", u, eocd + 20, len(tail))
dual = pdf_set + bytes(u) + tail
for name in ("design-dual.pdf", "design-dual.uotx"):
    (ROOT / "samples" / name).write_bytes(dual)
meta = dict(title=TITLE, boxes=len(boxes),
            kinds={str(k): sum(1 for b in boxes if b["kind"] == k) for k in range(4)},
            ir_sha256=ir_sha, pdf_set_bytes=len(pdf_set),
            uotx_set_offset=len(pdf_set), uotx_set_bytes=len(uotx_set) + len(tail),
            dual_bytes=len(dual), dual_sha256=hashlib.sha256(dual).hexdigest(),
            image_png_bytes=len(png), page_bottom_100mm=ty)
(ROOT / "samples/design-dual.json").write_text(
    json.dumps(meta, ensure_ascii=False, indent=2))
print(json.dumps(meta, ensure_ascii=False, indent=2))
