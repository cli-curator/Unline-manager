#!/usr/bin/env python3
"""WEIF org7: de-wafer globe emblem, two versions.
User feedback: org6 straight slanted meridians + straight latitudes read as
silicon-wafer dicing lines. Fix by curvature only, keep composition
(tilted ellipse + trapezoid white band + WEIF + full name):
  A curved-graticule: meridians are elliptical arcs sharing the poles,
    latitudes are arcs sagging toward the equator. No straight graticule.
  B latitude-only: no meridians at all, two latitude arcs per side.
Colour (navy + steel) + mono each. SVG + PNG via Typst, collage with
org6 tuned thumbnail for before/after and small-size test."""
import subprocess, os, math
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
TYPST = os.path.expanduser("~/.local/bin/typst")
NAVY, STEEL, SLATE = "#123A6D", "#1B6FA8", "#4A6572"
FULL = "WEBASSEMBLY ENGINE INTERFACE FRAMEWORK"
W, H = 1200, 900
CX, CY, RX, RY = 600, 375, 520, 300
TILT = -10
TRAP = (415, 325, 122)   # top half-width, bottom half-width, half height
SW = 22

def lat_arc(off, sag):
    """Latitude arc at vertical offset off (signed), sagging toward equator.
    Endpoints on the ellipse boundary; quadratic Bezier through centre."""
    y = CY + off
    hw = RX * math.sqrt(max(0.0, 1 - (off / RY) ** 2))
    mid_y = y + (sag if off < 0 else -sag)   # bulge toward equator
    # quadratic control point so curve midpoint reaches mid_y
    ctrl_y = 2 * mid_y - y
    return (f'<path d="M {CX-hw:.0f} {y:.0f} Q {CX} {ctrl_y:.0f} '
            f'{CX+hw:.0f} {y:.0f}" fill="none"/>')

def graticule(kind, grat):
    s = [f'<g transform="rotate({TILT} {CX} {CY})" stroke="{grat}" '
         f'stroke-width="{SW}" fill="none">']
    if kind == "curved":
        # meridians: ellipses sharing poles, no straight lines anywhere
        for mrx in (175, 385):
            s.append(f'<ellipse cx="{CX}" cy="{CY}" rx="{mrx}" ry="{RY}"/>')
        for off, sag in ((-185, 58), (185, 58)):
            s.append(lat_arc(off, sag))
    else:  # latitude-only
        for off, sag in ((-150, 62), (-238, 40), (150, 62), (238, 40)):
            s.append(lat_arc(off, sag))
    s.append('</g>')
    return s

def logo(kind, colour=True):
    main = NAVY if colour else "#111111"
    grat = STEEL if colour else "#111111"
    sub = SLATE if colour else "#555555"
    thw, bhw, hh = TRAP
    top, bot = CY - hh, CY + hh
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
         f'width="{W}" height="{H}">',
         f'<rect width="{W}" height="{H}" fill="#FFFFFF"/>',
         f'<defs><clipPath id="globe"><ellipse cx="{CX}" cy="{CY}" rx="{RX}" '
         f'ry="{RY}" transform="rotate({TILT} {CX} {CY})"/></clipPath></defs>',
         '<g clip-path="url(#globe)">']
    s += graticule(kind, grat)
    s.append(f'<rect x="0" y="{top}" width="{W}" height="{2*hh}" fill="{main}"/>')
    s.append(f'<polygon points="{CX-thw},{top} {CX+thw},{top} '
             f'{CX+bhw},{bot} {CX-bhw},{bot}" fill="#FFFFFF"/>')
    s.append('</g>')
    s.append(f'<ellipse cx="{CX}" cy="{CY}" rx="{RX}" ry="{RY}" fill="none" '
             f'stroke="{main}" stroke-width="{SW+7}" '
             f'transform="rotate({TILT} {CX} {CY})"/>')
    s.append(f'<g clip-path="url(#globe)" stroke="{main}" stroke-width="{SW}">'
             f'<line x1="0" y1="{top}" x2="{W}" y2="{top}"/>'
             f'<line x1="0" y1="{bot}" x2="{W}" y2="{bot}"/></g>')
    s.append(f'<text x="{CX}" y="{CY+72}" text-anchor="middle" '
             f'font-family="Noto Sans" font-weight="900" font-size="200" '
             f'letter-spacing="10" fill="{main}">WEIF</text>')
    s.append(f'<text x="{CX}" y="812" text-anchor="middle" font-family="Noto Sans" '
             f'font-weight="600" font-size="30" textLength="1040" '
             f'lengthAdjust="spacing" fill="{sub}">{FULL}</text>')
    s.append('</svg>')
    return "\n".join(s) + "\n"

LOGOS = {"org7-a-curved": "curved", "org7-b-latitude": "latitude"}

def render_png(svg, png):
    typ = os.path.join(HERE, "_org7_render.typ")
    with open(typ, "w") as f:
        f.write(f'#set page(width: {W}pt, height: {H}pt, margin: 0pt)\n'
                f'#image("{svg}", width: {W}pt, height: {H}pt)\n')
    subprocess.run([TYPST, "compile", "--format", "png", "--ppi", "110",
                    typ, os.path.join(HERE, png)], check=True, capture_output=True)
    os.remove(typ)

def collage(pngs):
    CW, CH = 1760, 2050
    img = Image.new("RGB", (CW, CH), "#FFFFFF")
    d = ImageDraw.Draw(img)
    cjk_b = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
    cjk_r = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
    def F(pth, s): return ImageFont.truetype(pth, s, index=2)
    title, label, small = F(cjk_b, 44), F(cjk_b, 30), F(cjk_r, 24)
    d.text((60, 36), "WEIF 组织标志 去晶圆感两版 De-wafer Globe", font=title, fill=NAVY)
    d.text((60, 96), "org6 直线经纬像硅晶片划片线 → 全改弧线，构图不变（椭圆+梯形白带+WEIF+全称）",
           font=small, fill=SLATE)
    before = Image.open(os.path.join(HERE, "org6-b-tuned-colour.png")).convert("RGB")
    bw = 430; bh = round(bw * before.height / before.width)
    img.paste(before.resize((bw, bh), Image.LANCZOS), (60, 150))
    d.text((60, 150 + bh + 8), "org6 微调版（改前：直线经纬）", font=small, fill=SLATE)
    d.text((560, 170), "改法", font=label, fill="#10222E")
    notes = ["· 版一 全弧线：经线改共极点椭圆弧、纬线改向赤道",
             "  弯曲的弧，经纬网里一条直线都没有，球面感回来",
             "· 版二 只留纬线弧：经线全去掉，每侧两道纬线弧，",
             "  最简、最不像晶圆，也最不撞 ISO 经纬球",
             "· 两版线宽加粗，32px 下弧线不糊；双色/黑白各一"]
    yy = 225
    for n in notes:
        d.text((560, yy), n, font=small, fill="#33424E"); yy += 40
    rows = [("org7-a-curved", "版一 全弧线球面", "Curved graticule"),
            ("org7-b-latitude", "版二 只留纬线弧", "Latitude arcs only")]
    y = 560
    for name, zh, en in rows:
        d.line([(60, y - 12), (CW - 60, y - 12)], fill="#D5E4EC", width=2)
        d.text((60, y + 4), zh, font=label, fill="#10222E")
        d.text((430, y + 10), en, font=small, fill=SLATE)
        for x0, variant, cap in ((60, "colour", "双色"), (720, "mono", "黑白单色")):
            src = pngs[(name, variant)]
            w = 600; h = round(w * src.height / src.width)
            img.paste(src.resize((w, h), Image.LANCZOS), (x0, y + 56))
            d.text((x0, y + 56 + h + 6), cap, font=small, fill=SLATE)
        src = pngs[(name, "colour")]
        sx = 1420
        d.text((sx, y + 56), "小尺寸", font=small, fill=SLATE)
        yy = y + 96
        for px in (160, 96, 48, 32):
            hh = round(px * src.height / src.width)
            img.paste(src.resize((px, hh), Image.LANCZOS), (sx, yy))
            d.text((sx + px + 14, yy + hh // 2 - 13), f"{px}px", font=small, fill=SLATE)
            yy += hh + 14
        y += 700
    d.text((60, CH - 50), "SVG 矢量源同目录（org7- 前缀）· 去晶圆感两版，未定稿 · 待选定",
           font=small, fill=SLATE)
    out = os.path.join(HERE, "org7-logo-dewafer-collage.png")
    img.save(out)
    print(out, img.size, os.path.getsize(out))

def main():
    pngs = {}
    for name, kind in LOGOS.items():
        for variant, colour in (("colour", True), ("mono", False)):
            svg = f"{name}-{variant}.svg"
            with open(os.path.join(HERE, svg), "w") as f:
                f.write(logo(kind, colour))
            png = f"{name}-{variant}.png"
            render_png(svg, png)
            pngs[(name, variant)] = Image.open(os.path.join(HERE, png)).convert("RGB")
            print(svg, png, os.path.getsize(os.path.join(HERE, png)))
    collage(pngs)

if __name__ == "__main__":
    main()
