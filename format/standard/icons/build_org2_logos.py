#!/usr/bin/env python3
"""WEIF organisation logo revision (org2): scheme A without the three binding
links. Two variants only — equal-height slabs / offset slabs — colour + mono.
Feedback applied: diamond scheme dropped (too close to IEEE), coordinate
scheme dropped (too complex), connectors removed for minimalism."""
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

def slabs(colour, offset):
    left = NAVY if colour else "#111111"
    right = TEAL if colour else "#8C8C8C"
    # two slabs only, clean seam gap, no connectors
    if offset:
        # left raised, right lowered; same slab size, staggered
        return (f'<rect x="70" y="42" width="96" height="260" fill="{left}"/>\n'
                f'<rect x="196" y="78" width="96" height="260" fill="{right}"/>\n')
    return (f'<rect x="70" y="60" width="96" height="260" fill="{left}"/>\n'
            f'<rect x="196" y="60" width="96" height="260" fill="{right}"/>\n')

def logo_equal(colour=True):
    return head() + slabs(colour, False) + wordmark(colour) + '</svg>\n'

def logo_offset(colour=True):
    return head() + slabs(colour, True) + wordmark(colour) + '</svg>\n'

LOGOS = {"org2-a-equal": logo_equal, "org2-b-offset": logo_offset}

def render_png(svg, png):
    typ = os.path.join(HERE, "_org2_render.typ")
    with open(typ, "w") as f:
        f.write(f'#set page(width: {W}pt, height: {H}pt, margin: 0pt)\n'
                f'#image("{svg}", width: {W}pt, height: {H}pt)\n')
    subprocess.run([TYPST, "compile", "--format", "png", "--ppi", "110",
                    typ, os.path.join(HERE, png)], check=True, capture_output=True)
    os.remove(typ)

def collage(pngs):
    CW, CH = 1760, 1180
    img = Image.new("RGB", (CW, CH), "#FFFFFF")
    d = ImageDraw.Draw(img)
    cjk_b = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
    cjk_r = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
    def F(p, s): return ImageFont.truetype(p, s, index=2)
    title, label, small = F(cjk_b, 44), F(cjk_b, 32), F(cjk_r, 25)
    d.text((60, 40), "WEIF 标准组织标志修订 Organisation Logo Revision", font=title, fill=NAVY)
    d.text((60, 102), "方案一双套并列 · 已去掉中间三道连接件 · 只留两片并列 + 字标 · 双色 / 黑白单色",
           font=small, fill=GREY)
    rows = [("org2-a-equal", "变体一 两片等高齐平", "Equal-height parallel slabs"),
            ("org2-b-offset", "变体二 两片错位", "Offset parallel slabs")]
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
    d.text((60, CH - 56), "SVG 矢量源同目录（org2- 前缀）· 菱形与坐标方案已按反馈弃用 · 待选定",
           font=small, fill=GREY)
    out = os.path.join(HERE, "org2-logo-revision-collage.png")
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
