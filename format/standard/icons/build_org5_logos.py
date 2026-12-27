#!/usr/bin/env python3
"""WEIF org5: orbit ring only, wordmark inside ring, slabs removed.
Variant A tilted orbit, variant B horizontal orbit. Colour + mono."""
import subprocess, os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
TYPST = os.path.expanduser("~/.local/bin/typst")
NAVY, TEAL, GREY = "#0B3A6E", "#0E7C86", "#4A6572"
FULL = "WEBASSEMBLY ENGINE INTERFACE FRAMEWORK"
W, H = 1100, 760

def logo(tilt, colour=True):
    main = NAVY if colour else "#111111"
    ring = TEAL if colour else "#111111"
    sub = GREY if colour else "#555555"
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
         f'width="{W}" height="{H}">\n<rect width="{W}" height="{H}" fill="#FFFFFF"/>\n')
    # orbit ellipse centred; wordmark inside it
    s += (f'<ellipse cx="550" cy="320" rx="460" ry="240" fill="none" '
          f'stroke="{ring}" stroke-width="20" transform="rotate({tilt} 550 320)"/>\n')
    s += (f'<text x="550" y="392" text-anchor="middle" font-family="Noto Sans" '
          f'font-weight="900" font-size="190" letter-spacing="8" fill="{main}">WEIF</text>\n')
    s += (f'<text x="550" y="700" text-anchor="middle" font-family="Noto Sans" '
          f'font-weight="600" font-size="27" letter-spacing="2.6" fill="{sub}">{FULL}</text>\n')
    return s + '</svg>\n'

LOGOS = {"org5-a-orbit-tilted": -14, "org5-b-orbit-horizontal": 0}

def render_png(svg, png):
    typ = os.path.join(HERE, "_org5_render.typ")
    with open(typ, "w") as f:
        f.write(f'#set page(width: {W}pt, height: {H}pt, margin: 0pt)\n'
                f'#image("{svg}", width: {W}pt, height: {H}pt)\n')
    subprocess.run([TYPST, "compile", "--format", "png", "--ppi", "110",
                    typ, os.path.join(HERE, png)], check=True, capture_output=True)
    os.remove(typ)

def collage(pngs):
    CW, CH = 1760, 1560
    img = Image.new("RGB", (CW, CH), "#FFFFFF")
    d = ImageDraw.Draw(img)
    cjk_b = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
    cjk_r = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
    def F(p, s): return ImageFont.truetype(p, s, index=2)
    title, label, small = F(cjk_b, 44), F(cjk_b, 30), F(cjk_r, 24)
    d.text((60, 36), "WEIF 标志轨道版修订 Orbit Revision", font=title, fill=NAVY)
    d.text((60, 96), "字标移入轨道环内 · 去掉方块 · 双色 / 黑白 · 小尺寸实测",
           font=small, fill=GREY)
    rows = [("org5-a-orbit-tilted", "变体一 轨道倾斜", "Tilted orbit"),
            ("org5-b-orbit-horizontal", "变体二 轨道水平", "Horizontal orbit")]
    y = 150
    for name, zh, en in rows:
        d.line([(60, y - 12), (CW - 60, y - 12)], fill="#D5E4EC", width=2)
        d.text((60, y + 4), zh, font=label, fill="#10222E")
        d.text((430, y + 10), en, font=small, fill=GREY)
        for x0, variant, cap in ((60, "colour", "双色"), (720, "mono", "黑白单色")):
            src = pngs[(name, variant)]
            w = 600; h = round(w * src.height / src.width)
            img.paste(src.resize((w, h), Image.LANCZOS), (x0, y + 56))
            d.text((x0, y + 56 + h + 6), cap, font=small, fill=GREY)
        src = pngs[(name, "colour")]
        sx = 1420
        d.text((sx, y + 56), "小尺寸", font=small, fill=GREY)
        yy = y + 96
        for px in (160, 96, 48):
            hh = round(px * src.height / src.width)
            img.paste(src.resize((px, hh), Image.LANCZOS), (sx, yy))
            d.text((sx + px + 14, yy + hh // 2 - 13), f"{px}px", font=small, fill=GREY)
            yy += hh + 16
        y += 640
    d.text((60, CH - 50), "SVG 矢量源同目录（org5- 前缀）· 修订方案，未定稿 · 待选定",
           font=small, fill=GREY)
    out = os.path.join(HERE, "org5-logo-orbit-collage.png")
    img.save(out)
    print(out, img.size, os.path.getsize(out))

def main():
    pngs = {}
    for name, tilt in LOGOS.items():
        for variant, colour in (("colour", True), ("mono", False)):
            svg = f"{name}-{variant}.svg"
            with open(os.path.join(HERE, svg), "w") as f:
                f.write(logo(tilt, colour))
            png = f"{name}-{variant}.png"
            render_png(svg, png)
            pngs[(name, variant)] = Image.open(os.path.join(HERE, png)).convert("RGB")
            print(svg, png, os.path.getsize(os.path.join(HERE, png)))
    collage(pngs)

if __name__ == "__main__":
    main()
