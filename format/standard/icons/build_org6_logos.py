#!/usr/bin/env python3
"""WEIF org6: vector replica of user's globe emblem + tuned version.
Replica: faithful (tilt -14, 5 slanted meridians, strong trapezoid taper).
Tuned: tilt -10, 3 meridians + 1 lat/side thicker (small-size safe,
distances from ISO graticule), gentler trapezoid, locked full-name width.
Colour + mono each. SVG + PNG via Typst, collage with original reference."""
import subprocess, os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ORIG = os.path.expanduser("~/workspace/user/files/1000251007_17_k8wq.jpg")
TYPST = os.path.expanduser("~/.local/bin/typst")
NAVY, STEEL, SLATE = "#123A6D", "#1B6FA8", "#4A6572"
FULL = "WEBASSEMBLY ENGINE INTERFACE FRAMEWORK"
W, H = 1200, 900
CX, CY, RX, RY = 600, 375, 520, 300

PARAMS = {
    # tilt, meridian offsets, slant, lat offsets, stroke, trap(topHW,botHW,halfH),
    # wordmark size, letter-spacing, full-name textLength
    "replica": dict(tilt=-14, mer=[-360, -180, 0, 180, 360], slant=95,
                    lat=[-195, 195], sw=17, trap=(405, 288, 118),
                    fs=205, ls=2, full_len=985),
    "tuned":   dict(tilt=-10, mer=[-265, 0, 265], slant=72,
                    lat=[-178, 178], sw=23, trap=(415, 325, 122),
                    fs=200, ls=10, full_len=1040),
}

def logo(kind, colour=True):
    p = PARAMS[kind]
    main = NAVY if colour else "#111111"
    grat = (STEEL if kind == "tuned" else NAVY) if colour else "#111111"
    sub = SLATE if colour else "#555555"
    thw, bhw, hh = p["trap"]
    top, bot = CY - hh, CY + hh
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
         f'width="{W}" height="{H}">',
         f'<rect width="{W}" height="{H}" fill="#FFFFFF"/>',
         f'<defs><clipPath id="globe"><ellipse cx="{CX}" cy="{CY}" rx="{RX}" '
         f'ry="{RY}" transform="rotate({p["tilt"]} {CX} {CY})"/></clipPath></defs>',
         f'<g clip-path="url(#globe)">',
         f'<g stroke="{grat}" stroke-width="{p["sw"]}">']
    for off in p["mer"]:  # slanted meridians (kept, unlike ISO verticals)
        s.append(f'<line x1="{CX+off+p["slant"]}" y1="{CY-RY-30}" '
                 f'x2="{CX+off-p["slant"]}" y2="{CY+RY+30}"/>')
    for off in p["lat"]:
        s.append(f'<line x1="{CX-RX-30}" y1="{CY+off}" x2="{CX+RX+30}" y2="{CY+off}"/>')
    s.append('</g>')
    # solid side fields of the band, then white trapezoid
    s.append(f'<rect x="0" y="{top}" width="{W}" height="{2*hh}" fill="{main}"/>')
    s.append(f'<polygon points="{CX-thw},{top} {CX+thw},{top} '
             f'{CX+bhw},{bot} {CX-bhw},{bot}" fill="#FFFFFF"/>')
    s.append('</g>')
    s.append(f'<ellipse cx="{CX}" cy="{CY}" rx="{RX}" ry="{RY}" fill="none" '
             f'stroke="{main}" stroke-width="{p["sw"]+6}" '
             f'transform="rotate({p["tilt"]} {CX} {CY})"/>')
    s.append(f'<g clip-path="url(#globe)" stroke="{main}" stroke-width="{p["sw"]}">'
             f'<line x1="0" y1="{top}" x2="{W}" y2="{top}"/>'
             f'<line x1="0" y1="{bot}" x2="{W}" y2="{bot}"/></g>')
    s.append(f'<text x="{CX}" y="{CY+p["fs"]*0.36:.0f}" text-anchor="middle" '
             f'font-family="Noto Sans" font-weight="900" font-size="{p["fs"]}" '
             f'letter-spacing="{p["ls"]}" fill="{main}">WEIF</text>')
    s.append(f'<text x="{CX}" y="812" text-anchor="middle" font-family="Noto Sans" '
             f'font-weight="600" font-size="30" textLength="{p["full_len"]}" '
             f'lengthAdjust="spacing" fill="{sub}">{FULL}</text>')
    s.append('</svg>')
    return "\n".join(s) + "\n"

LOGOS = {"org6-a-replica": "replica", "org6-b-tuned": "tuned"}

def render_png(svg, png):
    typ = os.path.join(HERE, "_org6_render.typ")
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
    d.text((60, 36), "WEIF 组织标志 原稿复刻与微调 Globe Emblem", font=title, fill=NAVY)
    d.text((60, 96), "微调：斜经线保留减至 3 条 · 纬线每侧 1 条加粗 · 倾斜 -14°→-10° · 梯形收分 · 全称锁定宽度",
           font=small, fill=SLATE)
    # original reference thumbnail
    orig = Image.open(ORIG).convert("RGB")
    ow = 430; oh = round(ow * orig.height / orig.width)
    img.paste(orig.resize((ow, oh), Image.LANCZOS), (60, 150))
    d.text((60, 150 + oh + 8), "用户原稿（位图）", font=small, fill=SLATE)
    d.text((560, 170), "设定微调说明", font=label, fill="#10222E")
    notes = ["· 经纬：斜经线是本标志与 ISO 竖经线球的区别，保留；",
             "  线数 5→3、线宽加大，32px 下不糊成一团",
             "· 椭圆倾斜 -14°→-10°，更稳重；梯形下底加宽，",
             "  白带比例更舒展，字标字距放开",
             "· 双色版经纬用钢蓝与深蓝拉开层次；黑白版单色",
             "· 全称小字锁定与徽记同宽，横排版式固定"]
    yy = 225
    for n in notes:
        d.text((560, yy), n, font=small, fill="#33424E"); yy += 40
    rows = [("org6-a-replica", "原稿复刻版", "Faithful vector replica"),
            ("org6-b-tuned", "微调版", "Tuned")]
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
    d.text((60, CH - 50), "SVG 矢量源同目录（org6- 前缀）· 微调方案，未定稿 · 待选定",
           font=small, fill=SLATE)
    out = os.path.join(HERE, "org6-logo-globe-collage.png")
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
