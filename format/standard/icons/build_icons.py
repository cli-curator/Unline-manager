#!/usr/bin/env python3
"""UOTX/WEIF icon concepts: 3 directions x (colour / mono). SVG source + PNG via Typst."""
import subprocess, os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
TYPST = os.path.expanduser("~/.local/bin/typst")

HEAD = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">\n'
TAIL = '</svg>\n'

def grad(gid, c1, c2):
    return (f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/>'
            f'</linearGradient></defs>\n')

# ---------- Direction A: parallel arrangement (two thin sets + binding) ----------
def icon_a(colour=True):
    if colour:
        left, right = "url(#ga1)", "url(#ga2)"
        defs = grad("ga1", "#1B8BD4", "#0A4E86") + grad("ga2", "#1FC2A8", "#0B7A6E")
        stroke, rivet, mark = "#06365E", "#083B66", "#FFFFFF"
    else:
        left, right, defs = "#232323", "#8C8C8C", ""
        stroke, rivet, mark = "#111111", "#111111", "#FFFFFF"
    s = HEAD + defs
    # two thin sets
    s += f'<rect x="92" y="72" width="150" height="368" rx="20" fill="{left}" stroke="{stroke}" stroke-width="7"/>\n'
    s += f'<rect x="270" y="72" width="150" height="368" rx="20" fill="{right}" stroke="{stroke}" stroke-width="7"/>\n'
    if colour:  # Frutiger Aero gloss
        s += '<path d="M92 92 a20 20 0 0 1 20-20 h110 a20 20 0 0 1 20 20 v54 q-75 34 -150 0 z" fill="#FFFFFF" opacity="0.20"/>\n'
        s += '<path d="M270 92 a20 20 0 0 1 20-20 h110 a20 20 0 0 1 20 20 v54 q-75 34 -150 0 z" fill="#FFFFFF" opacity="0.20"/>\n'
    # left set: text lines; right set: IR box outline
    for y in (196, 252, 308):
        s += f'<rect x="122" y="{y}" width="90" height="17" rx="8.5" fill="{mark}" opacity="0.85"/>\n'
    s += f'<rect x="306" y="196" width="78" height="78" rx="8" fill="none" stroke="{mark}" stroke-width="13" opacity="0.9"/>\n'
    s += f'<rect x="306" y="308" width="52" height="17" rx="8.5" fill="{mark}" opacity="0.85"/>\n'
    # binding mechanism: three links across the seam with rivets
    for y in (140, 243, 346):
        s += f'<rect x="216" y="{y}" width="80" height="30" rx="15" fill="#FFFFFF" stroke="{stroke}" stroke-width="7"/>\n'
        s += f'<circle cx="256" cy="{y+15}" r="9" fill="{rivet}"/>\n'
    return s + TAIL

# ---------- Direction B: magic beacon (document page + UOTX wordmark) ----------
def icon_b(colour=True):
    if colour:
        band, defs = "url(#gb)", grad("gb", "#1283C4", "#0B7A6E")
        stroke, fold, line, beacon = "#0B4F7C", "#D9F0F7", "#9DB8C6", "#7FE7D2"
    else:
        band, defs = "#232323", ""
        stroke, fold, line, beacon = "#111111", "#DDDDDD", "#AAAAAA", "#FFFFFF"
    page = "M150 52 H336 L388 104 V444 a16 16 0 0 1 -16 16 H150 a16 16 0 0 1 -16 -16 V68 a16 16 0 0 1 16 -16 Z"
    s = HEAD + defs
    s += f'<defs><clipPath id="pageclip"><path d="{page}"/></clipPath></defs>\n'
    s += f'<path d="{page}" fill="#FFFFFF"/>\n'
    s += f'<g clip-path="url(#pageclip)"><rect x="134" y="52" width="254" height="78" fill="{band}"/></g>\n'
    if colour:
        s += '<g clip-path="url(#pageclip)"><path d="M134 52 h254 v26 q-127 30 -254 0 z" fill="#FFFFFF" opacity="0.18"/></g>\n'
    # beacon diamond centred on the header band (magic marker)
    s += f'<path d="M256 66 L276 91 L256 116 L236 91 Z" fill="none" stroke="{beacon}" stroke-width="9" stroke-linejoin="round"/>\n'
    s += f'<circle cx="256" cy="91" r="8" fill="{beacon}"/>\n'
    # folded corner
    s += f'<path d="M336 52 L388 104 H352 a16 16 0 0 1 -16 -16 Z" fill="{fold}" stroke="{stroke}" stroke-width="7" stroke-linejoin="round"/>\n'
    s += f'<path d="{page}" fill="none" stroke="{stroke}" stroke-width="13" stroke-linejoin="round"/>\n'
    # UOTX wordmark
    s += (f'<text x="261" y="240" font-family="DejaVu Sans, Noto Sans, sans-serif" '
          f'font-size="72" font-weight="700" letter-spacing="2" fill="{stroke}" '
          f'text-anchor="middle">UOTX</text>\n')
    s += f'<rect x="172" y="268" width="178" height="10" rx="5" fill="{band}"/>\n'
    # body text lines + one IR box
    for y, w in ((312, 196), (356, 140)):
        s += f'<rect x="172" y="{y}" width="{w}" height="19" rx="9.5" fill="{line}"/>\n'
    s += f'<rect x="172" y="392" width="42" height="42" rx="7" fill="{band}"/>\n'
    s += f'<rect x="232" y="404" width="136" height="19" rx="9.5" fill="{line}"/>\n'
    return s + TAIL

# ---------- Direction C: fixed-coordinate boxes (grid + boxes) ----------
def icon_c(colour=True):
    if colour:
        box1, box2 = "url(#gc1)", "url(#gc2)"
        defs = grad("gc1", "#1B8BD4", "#0A4E86") + grad("gc2", "#1FC2A8", "#0B7A6E")
        frame, bg, grid, axis = "#0B4F7C", "#F2FAFC", "#BFE3EC", "#0B7A6E"
    else:
        box1, box2, defs = "#232323", "#8C8C8C", ""
        frame, bg, grid, axis = "#111111", "#FFFFFF", "#DDDDDD", "#111111"
    s = HEAD + defs
    s += '<defs><clipPath id="frameclip"><rect x="76" y="76" width="360" height="360" rx="26"/></clipPath></defs>\n'
    s += f'<rect x="76" y="76" width="360" height="360" rx="26" fill="{bg}"/>\n'
    s += '<g clip-path="url(#frameclip)">\n'
    for p in (148, 220, 292, 364):
        s += f'<line x1="{p}" y1="76" x2="{p}" y2="436" stroke="{grid}" stroke-width="6"/>\n'
        s += f'<line x1="76" y1="{p}" x2="436" y2="{p}" stroke="{grid}" stroke-width="6"/>\n'
    s += '</g>\n'
    # boxes at fixed coordinates
    s += f'<rect x="156" y="128" width="140" height="94" rx="10" fill="{box1}"/>\n'
    s += f'<rect x="312" y="238" width="92" height="130" rx="10" fill="{box2}"/>\n'
    s += f'<rect x="156" y="288" width="110" height="80" rx="10" fill="#FFFFFF" stroke="{frame}" stroke-width="11"/>\n'
    # origin axes
    s += f'<path d="M108 404 V120" stroke="{axis}" stroke-width="12" stroke-linecap="round"/>\n'
    s += f'<path d="M108 404 H392" stroke="{axis}" stroke-width="12" stroke-linecap="round"/>\n'
    s += f'<path d="M108 100 L90 134 H126 Z" fill="{axis}"/>\n'
    s += f'<path d="M412 404 L378 386 V422 Z" fill="{axis}"/>\n'
    # coordinate anchor dots at box origins
    for cx, cy in ((156, 128), (312, 238), (156, 288)):
        s += f'<circle cx="{cx}" cy="{cy}" r="13" fill="#FFFFFF" stroke="{frame}" stroke-width="8"/>\n'
    s += f'<rect x="76" y="76" width="360" height="360" rx="26" fill="none" stroke="{frame}" stroke-width="14"/>\n'
    return s + TAIL

ICONS = {
    "a-parallel": icon_a, "b-beacon": icon_b, "c-coordinate": icon_c,
}

def render_png(svg_name, png_name, size=512):
    typ = os.path.join(HERE, "_render.typ")
    with open(typ, "w") as f:
        f.write(f'#set page(width: {size}pt, height: {size}pt, margin: 0pt)\n')
        f.write(f'#image("{svg_name}", width: {size}pt, height: {size}pt)\n')
    subprocess.run([TYPST, "compile", "--format", "png", "--ppi", "72", typ,
                    os.path.join(HERE, png_name)], check=True, cwd=HERE)
    os.remove(typ)

def main():
    pngs = {}
    for name, fn in ICONS.items():
        for variant, colour in (("colour", True), ("mono", False)):
            svg = f"{name}-{variant}.svg"
            with open(os.path.join(HERE, svg), "w") as f:
                f.write(fn(colour))
            png = f"{name}-{variant}.png"
            render_png(svg, png)
            pngs[(name, variant)] = Image.open(os.path.join(HERE, png)).convert("RGBA")
            print(svg, png, os.path.getsize(os.path.join(HERE, png)))
    collage(pngs)

def collage(pngs):
    W, H = 1680, 1560
    img = Image.new("RGB", (W, H), "#FFFFFF")
    d = ImageDraw.Draw(img)
    cjk_b = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
    cjk_r = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
    def F(path, size): return ImageFont.truetype(path, size, index=2)
    title, label, small = F(cjk_b, 46), F(cjk_b, 34), F(cjk_r, 26)
    d.text((60, 44), "UOTX / WEIF 图标方案 Icon Concepts", font=title, fill="#0B3A5C")
    d.text((60, 108), "三方向 × 蓝绿版 / 黑白灰版 · 方案待选，未定稿", font=small, fill="#5A6B76")
    rows = [
        ("a-parallel", "方向一 双套并列", "Parallel arrangement"),
        ("b-beacon", "方向二 魔数信标", "Magic beacon · wordmark"),
        ("c-coordinate", "方向三 坐标盒子", "Fixed-coordinate boxes"),
    ]
    y = 176
    for name, zh, en in rows:
        d.line([(60, y - 18), (W - 60, y - 18)], fill="#D5E4EC", width=2)
        d.text((60, y + 8), zh, font=label, fill="#10222E")
        d.text((60, y + 58), en, font=small, fill="#5A6B76")
        for col, variant in ((470, "colour"), (860, "mono")):
            icon = pngs[(name, variant)].resize((330, 330), Image.LANCZOS)
            img.paste(icon, (col, y), icon)
        # small-size legibility: actual 64/32/16 + 16 enlarged x8 (nearest)
        sx = 1300
        d.text((sx, y + 8), "小尺寸", font=small, fill="#5A6B76")
        src = pngs[(name, "colour")]
        yy = y + 52
        for size in (64, 32, 16):
            small_icon = src.resize((size, size), Image.LANCZOS)
            img.paste(small_icon, (sx, yy), small_icon)
            d.text((sx + 84, yy + size // 2 - 14), f"{size}px", font=small, fill="#5A6B76")
            yy += size + 22
        px = src.resize((16, 16), Image.LANCZOS).resize((128, 128), Image.NEAREST)
        img.paste(px, (sx + 170, y + 52), px)
        d.rectangle([sx + 170, y + 52, sx + 298, y + 180], outline="#D5E4EC", width=2)
        d.text((sx + 170, y + 192), "16px ×8", font=small, fill="#5A6B76")
        y += 428
    d.text((60, H - 64), "SVG 矢量源同目录 · 16px 下靠色块与轮廓辨认 · 等选定方向再定稿细化",
           font=small, fill="#5A6B76")
    out = os.path.join(HERE, "icon-concepts-collage.png")
    img.save(out)
    print(out, img.size, os.path.getsize(out))

if __name__ == "__main__":
    main()
