#!/usr/bin/env python3
"""WEIF org logo org4: fusion of org2 (two parallel slabs, restrained)
and org3/user original (wordmark band cutting across the slabs).
Variant A: horizontal lockup — two equal slabs left, white band cuts
through slabs and carries WEIF wordmark to the right, full name below.
Variant B: centred emblem — two wider slabs behind, wordmark band
across the centre, full name below. Colour + mono each. Proposal only."""
import subprocess, os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
TYPST = os.path.expanduser("~/.local/bin/typst")
NAVY, TEAL, GREY = "#0B3A6E", "#0E7C86", "#4A6572"
FULL = "WEBASSEMBLY ENGINE INTERFACE FRAMEWORK"

def head(w, h):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
            f'width="{w}" height="{h}">\n<rect width="{w}" height="{h}" fill="#FFFFFF"/>\n')

def cols(colour):
    return (NAVY, TEAL, NAVY, GREY) if colour else ("#111111", "#8C8C8C", "#111111", "#555555")

# ---- Variant A: horizontal lockup, band cuts slabs, wordmark right ----
AW, AH = 1400, 460
def logo_a(colour=True):
    left, right, main, sub = cols(colour)
    s = head(AW, AH)
    # two equal slabs (org2 restraint)
    s += f'<rect x="80" y="60" width="104" height="340" fill="{left}"/>\n'
    s += f'<rect x="212" y="60" width="104" height="340" fill="{right}"/>\n'
    # white band cutting across slabs (org3 composition), wordmark in band
    s += f'<rect x="40" y="178" width="1320" height="128" fill="#FFFFFF"/>\n'
    s += (f'<text x="356" y="290" font-family="Noto Sans" font-weight="900" '
          f'font-size="150" letter-spacing="4" fill="{main}">WEIF</text>\n')
    # full name below band, aligned with wordmark
    s += (f'<text x="362" y="368" font-family="Noto Sans" font-weight="600" '
          f'font-size="25" letter-spacing="2.5" fill="{sub}">{FULL}</text>\n')
    return s + '</svg>\n'

# ---- Variant B: centred emblem, slabs behind, band across centre ----
BW, BH = 1000, 780
def logo_b(colour=True):
    left, right, main, sub = cols(colour)
    s = head(BW, BH)
    # two wider slabs, centred, slight offset for life but restrained
    s += f'<rect x="290" y="70" width="190" height="500" fill="{left}"/>\n'
    s += f'<rect x="520" y="110" width="190" height="500" fill="{right}"/>\n'
    # white band across centre cutting both slabs, wordmark centred in it
    s += f'<rect x="60" y="292" width="880" height="156" fill="#FFFFFF"/>\n'
    s += (f'<text x="500" y="422" text-anchor="middle" font-family="Noto Sans" '
          f'font-weight="900" font-size="164" letter-spacing="6" fill="{main}">WEIF</text>\n')
    s += (f'<text x="500" y="712" text-anchor="middle" font-family="Noto Sans" '
          f'font-weight="600" font-size="24" letter-spacing="2.2" fill="{sub}">{FULL}</text>\n')
    return s + '</svg>\n'

LOGOS = {"org4-a-lockup": (logo_a, AW, AH), "org4-b-emblem": (logo_b, BW, BH)}

def render_png(svg, png, w, h):
    typ = os.path.join(HERE, "_org4_render.typ")
    with open(typ, "w") as f:
        f.write(f'#set page(width: {w}pt, height: {h}pt, margin: 0pt)\n'
                f'#image("{svg}", width: {w}pt, height: {h}pt)\n')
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
    d.text((60, 40), "WEIF 标志融合版 Fusion", font=title, fill=NAVY)
    d.text((60, 102), "两片并列的克制 + 字标横贯切断的构图 · 双色 / 黑白单色 · 小尺寸实测",
           font=small, fill=GREY)
    rows = [("org4-a-lockup", "融合一 横贯锁定", "Horizontal lockup, band cuts slabs"),
            ("org4-b-emblem", "融合二 居中徽记", "Centred emblem, band across centre")]
    y = 168
    for name, zh, en in rows:
        d.line([(60, y - 14), (CW - 60, y - 14)], fill="#D5E4EC", width=2)
        d.text((60, y + 6), zh, font=label, fill="#10222E")
        d.text((60, y + 52), en, font=small, fill=GREY)
        for x0, variant, cap in ((60, "colour", "双色"), (700, "mono", "黑白单色")):
            src = pngs[(name, variant)]
            w = 600 if name.endswith("lockup") else 460
            h = round(w * src.height / src.width)
            img.paste(src.resize((w, h), Image.LANCZOS), (x0, y + 96))
            d.text((x0, y + 96 + h + 8), cap, font=small, fill=GREY)
        src = pngs[(name, "colour")]
        sx = 1360
        d.text((sx, y + 96), "小尺寸", font=small, fill=GREY)
        yy = y + 140
        for px in (160, 96, 48):
            hh = round(px * src.height / src.width)
            img.paste(src.resize((px, hh), Image.LANCZOS), (sx, yy))
            d.text((sx + px + 16, yy + hh // 2 - 14), f"{px}px", font=small, fill=GREY)
            yy += hh + 24
        y += 640
    d.text((60, CH - 56), "SVG 矢量源同目录（org4- 前缀）· 融合方案，未定稿 · 待选定",
           font=small, fill=GREY)
    out = os.path.join(HERE, "org4-logo-fusion-collage.png")
    img.save(out)
    print(out, img.size, os.path.getsize(out))

def main():
    pngs = {}
    for name, (fn, w, h) in LOGOS.items():
        for variant, colour in (("colour", True), ("mono", False)):
            svg = f"{name}-{variant}.svg"
            with open(os.path.join(HERE, svg), "w") as f:
                f.write(fn(colour))
            png = f"{name}-{variant}.png"
            render_png(svg, png, w, h)
            pngs[(name, variant)] = Image.open(os.path.join(HERE, png)).convert("RGB")
            print(svg, png, os.path.getsize(os.path.join(HERE, png)))
    collage(pngs)

if __name__ == "__main__":
    main()
