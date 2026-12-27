#!/usr/bin/env python3
"""WEIF org4 globe additions: international feel without copying ISO's
meridian globe. Variant C: orbit ring tilted around the two slabs.
Variant D: latitude-arc hemisphere behind slabs (horizontal arcs only,
no vertical meridians). Both keep fusion composition: two parallel
slabs + white wordmark band cutting across. Colour + mono."""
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

# ---- C: orbit ring around slabs, horizontal lockup ----
CW_, CH_ = 1400, 460
def logo_c(colour=True):
    left, right, main, sub = cols(colour)
    ring = TEAL if colour else "#111111"
    s = head(CW_, CH_)
    # orbit ellipse tilted around slab pair (behind slabs)
    s += (f'<ellipse cx="238" cy="230" rx="192" ry="148" fill="none" '
          f'stroke="{ring}" stroke-width="16" transform="rotate(-16 238 230)"/>\n')
    s += f'<rect x="92" y="60" width="104" height="340" fill="{left}"/>\n'
    s += f'<rect x="224" y="60" width="104" height="340" fill="{right}"/>\n'
    # front arc of orbit passing in front of slabs (lower half)
    s += (f'<path d="M 30 300 A 190 74 -18 0 0 366 160" fill="none" '
          f'stroke="{ring}" stroke-width="13"/>\n')
    # white band cuts slabs + ring, wordmark in band
    s += f'<rect x="30" y="178" width="410" height="128" fill="#FFFFFF"/>\n'
    s += (f'<text x="400" y="290" font-family="Noto Sans" font-weight="900" '
          f'font-size="150" letter-spacing="4" fill="{main}">WEIF</text>\n')
    s += (f'<text x="406" y="368" font-family="Noto Sans" font-weight="600" '
          f'font-size="25" letter-spacing="2.5" fill="{sub}">{FULL}</text>\n')
    return s + '</svg>\n'

# ---- D: latitude arcs behind slabs, centred emblem ----
DW, DH = 1000, 780
def logo_d(colour=True):
    left, right, main, sub = cols(colour)
    arc = TEAL if colour else "#8C8C8C"
    s = head(DW, DH)
    # globe suggested by horizontal latitude arcs only (no meridians)
    # outer circle + three curved latitude bands, clipped feel via arcs
    s += f'<circle cx="500" cy="330" r="272" fill="none" stroke="{arc}" stroke-width="12"/>\n'
    for dy, rx in ((-150, 226), (-60, 265), (60, 265), (150, 226)):
        y = 330 + dy
        s += (f'<path d="M {500-rx} {y} Q 500 {y+64} {500+rx} {y}" fill="none" '
              f'stroke="{arc}" stroke-width="9"/>\n')
    # two slabs over the globe
    s += f'<rect x="360" y="110" width="128" height="440" fill="{left}"/>\n'
    s += f'<rect x="512" y="110" width="128" height="440" fill="{right}"/>\n'
    # white band across centre cutting slabs + globe, wordmark centred
    s += f'<rect x="60" y="292" width="880" height="156" fill="#FFFFFF"/>\n'
    s += (f'<text x="500" y="422" text-anchor="middle" font-family="Noto Sans" '
          f'font-weight="900" font-size="164" letter-spacing="6" fill="{main}">WEIF</text>\n')
    s += (f'<text x="500" y="712" text-anchor="middle" font-family="Noto Sans" '
          f'font-weight="600" font-size="24" letter-spacing="2.2" fill="{sub}">{FULL}</text>\n')
    return s + '</svg>\n'

LOGOS = {"org4-c-orbit": (logo_c, CW_, CH_), "org4-d-latitude": (logo_d, DW, DH)}

def render_png(svg, png, w, h):
    typ = os.path.join(HERE, "_org4g_render.typ")
    with open(typ, "w") as f:
        f.write(f'#set page(width: {w}pt, height: {h}pt, margin: 0pt)\n'
                f'#image("{svg}", width: {w}pt, height: {h}pt)\n')
    subprocess.run([TYPST, "compile", "--format", "png", "--ppi", "110",
                    typ, os.path.join(HERE, png)], check=True, capture_output=True)
    os.remove(typ)

def collage(pngs):
    # include org4 A/B already rendered for full comparison
    for name in ("org4-a-lockup", "org4-b-emblem"):
        for variant in ("colour", "mono"):
            pngs[(name, variant)] = Image.open(
                os.path.join(HERE, f"{name}-{variant}.png")).convert("RGB")
    CW, CH = 1760, 2620
    img = Image.new("RGB", (CW, CH), "#FFFFFF")
    d = ImageDraw.Draw(img)
    cjk_b = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
    cjk_r = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
    def F(p, s): return ImageFont.truetype(p, s, index=2)
    title, label, small = F(cjk_b, 44), F(cjk_b, 30), F(cjk_r, 24)
    d.text((60, 36), "WEIF 标志融合版 + 国际球 Fusion with Globe", font=title, fill=NAVY)
    d.text((60, 96), "两片并列 + 字标横贯 · 球用轨道环 / 纬线弧，不模仿 ISO 经纬球 · 双色 / 黑白",
           font=small, fill=GREY)
    rows = [("org4-a-lockup", "融合一 横贯锁定", "Horizontal lockup"),
            ("org4-b-emblem", "融合二 居中徽记", "Centred emblem"),
            ("org4-c-orbit", "融合三 轨道环绕两片", "Orbit ring around slabs"),
            ("org4-d-latitude", "融合四 纬线弧半球", "Latitude arcs, no meridians")]
    y = 150
    for name, zh, en in rows:
        d.line([(60, y - 12), (CW - 60, y - 12)], fill="#D5E4EC", width=2)
        d.text((60, y + 4), zh, font=label, fill="#10222E")
        d.text((430, y + 10), en, font=small, fill=GREY)
        for x0, variant, cap in ((60, "colour", "双色"), (720, "mono", "黑白单色")):
            src = pngs[(name, variant)]
            w = 620 if src.width > src.height else 360
            h = round(w * src.height / src.width)
            img.paste(src.resize((w, h), Image.LANCZOS), (x0, y + 56))
            d.text((x0, y + 56 + h + 6), cap, font=small, fill=GREY)
        src = pngs[(name, "colour")]
        sx = 1420
        d.text((sx, y + 56), "小尺寸", font=small, fill=GREY)
        yy = y + 96
        for px in (160, 96):
            hh = round(px * src.height / src.width)
            img.paste(src.resize((px, hh), Image.LANCZOS), (sx, yy))
            d.text((sx + px + 14, yy + hh // 2 - 13), f"{px}px", font=small, fill=GREY)
            yy += hh + 20
        y += 600
    d.text((60, CH - 50), "SVG 矢量源同目录（org4- 前缀）· 融合方案，未定稿 · 待选定",
           font=small, fill=GREY)
    out = os.path.join(HERE, "org4-logo-fusion-globe-collage.png")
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
