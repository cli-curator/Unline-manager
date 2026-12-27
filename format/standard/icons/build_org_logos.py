#!/usr/bin/env python3
"""WEIF standards-organisation logo concepts: 3 schemes x (colour / mono).
Horizontal lockup: geometric symbol + bold WEIF wordmark + full name.
SVG source + PNG via Typst. Concepts only, not finalised."""
import subprocess, os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
TYPST = os.path.expanduser("~/.local/bin/typst")
W, H = 1400, 380
NAVY, TEAL, GREY = "#0B3A6E", "#0E7C86", "#4A6572"
FULL = "WEBASSEMBLY ENGINE INTERFACE FRAMEWORK"

def wordmark(colour, x=360):
    main = NAVY if colour else "#111111"
    sub = GREY if colour else "#555555"
    return (
        f'<text x="{x}" y="212" font-family="Noto Sans" font-weight="900" '
        f'font-size="168" letter-spacing="4" fill="{main}">WEIF</text>\n'
        f'<rect x="{x+6}" y="238" width="640" height="5" fill="{"#0E7C86" if colour else "#111111"}"/>\n'
        f'<text x="{x+6}" y="292" font-family="Noto Sans" font-weight="600" '
        f'font-size="25" letter-spacing="2.5" fill="{sub}">{FULL}</text>\n'
    )

def head():
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
            f'width="{W}" height="{H}">\n<rect width="{W}" height="{H}" fill="#FFFFFF"/>\n')

# Scheme A: parallel sets — two slabs + three binding links (cf. ASTM/IEEE restraint)
def logo_a(colour=True):
    left = NAVY if colour else "#111111"
    right = TEAL if colour else "#8C8C8C"
    link = "#FFFFFF"
    s = head()
    s += f'<rect x="70" y="60" width="96" height="260" fill="{left}"/>\n'
    s += f'<rect x="196" y="60" width="96" height="260" fill="{right}"/>\n'
    for y in (104, 172, 240):  # binding mechanism links across the seam
        s += (f'<rect x="146" y="{y}" width="70" height="26" rx="13" fill="{link}" '
              f'stroke="{left}" stroke-width="7"/>\n')
        s += f'<circle cx="181" cy="{y+13}" r="7" fill="{left}"/>\n'
    return s + wordmark(colour) + '</svg>\n'

# Scheme B: binding diamond — diamond frame, vertical spine, centre beacon
def logo_b(colour=True):
    main = NAVY if colour else "#111111"
    accent = TEAL if colour else "#8C8C8C"
    s = head()
    s += (f'<path d="M181 42 L292 190 L181 338 L70 190 Z" fill="none" '
          f'stroke="{main}" stroke-width="26" stroke-linejoin="miter"/>\n')
    s += f'<rect x="170" y="96" width="22" height="188" fill="{main}"/>\n'
    s += f'<path d="M181 152 L219 190 L181 228 L143 190 Z" fill="{accent}"/>\n'
    s += f'<rect x="96" y="179" width="47" height="22" fill="{main}"/>\n'
    s += f'<rect x="219" y="179" width="47" height="22" fill="{main}"/>\n'
    return s + wordmark(colour) + '</svg>\n'

# Scheme C: coordinate frame — fixed-coordinate grid, origin, placed boxes
def logo_c(colour=True):
    main = NAVY if colour else "#111111"
    accent = TEAL if colour else "#8C8C8C"
    grid = "#B9CBD8" if colour else "#CCCCCC"
    s = head()
    s += f'<rect x="70" y="60" width="222" height="260" fill="none" stroke="{main}" stroke-width="14"/>\n'
    for gx in (125, 181, 236):
        s += f'<line x1="{gx}" y1="67" x2="{gx}" y2="313" stroke="{grid}" stroke-width="5"/>\n'
    for gy in (125, 190, 255):
        s += f'<line x1="77" y1="{gy}" x2="285" y2="{gy}" stroke="{grid}" stroke-width="5"/>\n'
    s += f'<rect x="125" y="92" width="92" height="66" fill="{main}"/>\n'
    s += f'<rect x="181" y="190" width="64" height="65" fill="{accent}"/>\n'
    s += f'<circle cx="92" cy="298" r="13" fill="{accent}"/>\n'  # origin anchor
    s += f'<path d="M92 268 V298 H122" fill="none" stroke="{main}" stroke-width="9"/>\n'
    return s + wordmark(colour) + '</svg>\n'

LOGOS = {"org-a-parallel": logo_a, "org-b-diamond": logo_b, "org-c-coordinate": logo_c}

def render_png(svg, png):
    typ = os.path.join(HERE, "_org_render.typ")
    with open(typ, "w") as f:
        f.write(f'#set page(width: {W}pt, height: {H}pt, margin: 0pt)\n'
                f'#image("{svg}", width: {W}pt, height: {H}pt)\n')
    subprocess.run([TYPST, "compile", "--format", "png", "--ppi", "110",
                    typ, os.path.join(HERE, png)], check=True, capture_output=True)
    os.remove(typ)

def collage(pngs):
    CW, CH = 1760, 1620
    img = Image.new("RGB", (CW, CH), "#FFFFFF")
    d = ImageDraw.Draw(img)
    cjk_b = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
    cjk_r = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
    def F(p, s): return ImageFont.truetype(p, s, index=2)
    title, label, small = F(cjk_b, 44), F(cjk_b, 32), F(cjk_r, 25)
    d.text((60, 40), "WEIF 标准组织标志方案 Organisation Logo Concepts", font=title, fill=NAVY)
    d.text((60, 102), "粗壮字标 + 简洁几何符号 · 深蓝双色 / 黑白单色 · 横排锁定 · 方案待选，未定稿",
           font=small, fill=GREY)
    rows = [("org-a-parallel", "方案一 双套并列", "Parallel sets · binding links"),
            ("org-b-diamond", "方案二 绑定菱形", "Binding diamond · beacon"),
            ("org-c-coordinate", "方案三 坐标框架", "Coordinate frame · fixed boxes")]
    y = 168
    for name, zh, en in rows:
        d.line([(60, y - 14), (CW - 60, y - 14)], fill="#D5E4EC", width=2)
        d.text((60, y + 6), zh, font=label, fill="#10222E")
        d.text((60, y + 52), en, font=small, fill=GREY)
        for x0, variant, cap in ((60, "colour", "双色"), (920, "mono", "黑白单色")):
            src = pngs[(name, variant)]
            w = 780
            h = round(w * src.height / src.width)
            img.paste(src.resize((w, h), Image.LANCZOS), (x0, y + 96))
            d.text((x0, y + 96 + h + 8), cap, font=small, fill=GREY)
        y += 468
    d.text((60, CH - 56), "SVG 矢量源同目录（org- 前缀）· 白底横排锁定版式 · 选定方向再定稿细化",
           font=small, fill=GREY)
    out = os.path.join(HERE, "org-logo-concepts-collage.png")
    img.save(out)
    print(out, img.size, os.path.getsize(out))

def main():
    pngs = {}
    for name, fn in LOGOS.items():
        for variant, colour in (("colour", True), ("mono", False)):
            svg = f"{name}-{variant}.svg"
            with open(os.path.join(HERE, svg), "w") as f:
                f.write(fn(colour))
            png = f"{name}-{variant}.png"
            render_png(svg, png)
            pngs[(name, variant)] = Image.open(os.path.join(HERE, png)).convert("RGB")
            print(svg, png, os.path.getsize(os.path.join(HERE, png)))
    collage(pngs)

if __name__ == "__main__":
    main()
