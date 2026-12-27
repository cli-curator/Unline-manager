#!/usr/bin/env python3
"""WEIF org logo org3: simplified remake of user's own design
(three offset squares diagonal NW->SE, WEIF wordmark band cutting across).
Variant A keeps three squares, same size, equal diagonal step, colours
converged to navy / mid-blue / sky outline. Variant B reduces to two
squares (navy solid + sky outline) for maximum simplicity / small sizes.
Colour + mono each. Proposal only, not finalised."""
import subprocess, os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
TYPST = os.path.expanduser("~/.local/bin/typst")
W, H = 1000, 880
NAVY, MID, SKY = "#16365E", "#5B8DEF", "#00A9E0"

def head():
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
            f'width="{W}" height="{H}">\n<rect width="{W}" height="{H}" fill="#FFFFFF"/>\n')

def band(colour):
    main = NAVY if colour else "#111111"
    # white band cutting across the squares, wordmark sits in it
    return (f'<rect x="0" y="392" width="{W}" height="176" fill="#FFFFFF"/>\n'
            f'<text x="500" y="532" text-anchor="middle" font-family="Noto Sans" '
            f'font-weight="900" font-size="176" letter-spacing="6" fill="{main}">WEIF</text>\n')

def logo_a(colour=True):
    # three equal squares, equal diagonal step 170, aligned to grid
    c1 = NAVY if colour else "#111111"
    c2 = MID if colour else "#8C8C8C"
    c3 = SKY if colour else "#111111"
    s = head()
    s += f'<rect x="120" y="70" width="360" height="360" fill="{c1}"/>\n'
    s += f'<rect x="290" y="240" width="360" height="360" fill="{c2}"/>\n'
    s += f'<rect x="460" y="410" width="360" height="360" fill="none" stroke="{c3}" stroke-width="26"/>\n'
    s += band(colour) + '</svg>\n'
    return s

def logo_b(colour=True):
    # two squares only: navy solid + sky outline, diagonal offset
    c1 = NAVY if colour else "#111111"
    c3 = SKY if colour else "#111111"
    s = head()
    s += f'<rect x="150" y="70" width="400" height="400" fill="{c1}"/>\n'
    s += f'<rect x="450" y="410" width="400" height="400" fill="none" stroke="{c3}" stroke-width="28"/>\n'
    s += band(colour) + '</svg>\n'
    return s

LOGOS = {"org3-a-three": logo_a, "org3-b-two": logo_b}

def render_png(svg, png):
    typ = os.path.join(HERE, "_org3_render.typ")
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
    title, label, small = F(cjk_b, 44), F(cjk_b, 32), F(cjk_r, 25)
    d.text((60, 40), "WEIF 标志简单版 Simplified Remake", font=title, fill=NAVY)
    d.text((60, 102), "保留三片错位 + 字标横贯 · 同尺寸等步距对齐网格 · 颜色收敛 · 双色 / 黑白单色",
           font=small, fill="#4A6572")
    rows = [("org3-a-three", "变体一 三片收敛", "Three equal squares, equal diagonal step"),
            ("org3-b-two", "变体二 两片极简", "Two squares only, navy solid + sky outline")]
    y = 168
    for name, zh, en in rows:
        d.line([(60, y - 14), (CW - 60, y - 14)], fill="#D5E4EC", width=2)
        d.text((60, y + 6), zh, font=label, fill="#10222E")
        d.text((60, y + 52), en, font=small, fill="#4A6572")
        for x0, variant, cap in ((60, "colour", "双色"), (620, "mono", "黑白单色")):
            src = pngs[(name, variant)]
            w = 500
            h = round(w * src.height / src.width)
            img.paste(src.resize((w, h), Image.LANCZOS), (x0, y + 96))
            d.text((x0, y + 96 + h + 8), cap, font=small, fill="#4A6572")
        # small-size check from colour version
        src = pngs[(name, "colour")]
        sx = 1220
        d.text((sx, y + 96), "小尺寸", font=small, fill="#4A6572")
        yy = y + 140
        for px in (128, 64, 32):
            hh = round(px * src.height / src.width)
            img.paste(src.resize((px, hh), Image.LANCZOS), (sx, yy))
            d.text((sx + px + 16, yy + hh // 2 - 14), f"{px}px", font=small, fill="#4A6572")
            yy += hh + 24
        y += 640
    d.text((60, CH - 56), "SVG 矢量源同目录（org3- 前缀）· 只复刻简化，未定稿 · 待选定",
           font=small, fill="#4A6572")
    out = os.path.join(HERE, "org3-logo-simplified-collage.png")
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
