#!/usr/bin/env python3
"""WEIF org logo final: org7-a-curved + org8 B+C combined wordmark (B condensed-black glyphs, C 1.18x horizontal expansion + wide tracking), outlined (no <text>)."""
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
import subprocess, hashlib, json

OUT = Path(__file__).parent
BLACK = "/usr/share/fonts/truetype/noto/NotoSans-CondensedBlack.ttf"
SEMI = "/usr/share/fonts/truetype/noto/NotoSans-CondensedSemiBold.ttf"

def text_path(font_path, text, size, cx, baseline, letter_spacing=0, target_width=None, xscale=1.0):
    f = TTFont(font_path)
    upem = f["head"].unitsPerEm
    cmap = f.getBestCmap(); hmtx = f["hmtx"]; gs = f.getGlyphSet()
    scale = size / upem
    advances = [hmtx[cmap[ord(c)]][0] * scale * xscale for c in text]
    total = sum(advances) + letter_spacing * (len(text) - 1)
    extra = 0.0
    if target_width:  # textLength spacing distribution
        extra = (target_width - total) / (len(text) - 1)
        total = target_width
    x = cx - total / 2
    paths = []
    for c, adv in zip(text, advances):
        if c != " ":
            pen = SVGPathPen(gs)
            gs[cmap[ord(c)]].draw(TransformPen(pen, (scale * xscale, 0, 0, -scale, x, baseline)))
            paths.append(pen.getCommands())
        x += adv + letter_spacing + extra
    return " ".join(paths)

WEIF = text_path(BLACK, "WEIF", 225, 600, 447, letter_spacing=22, xscale=1.18)  # B+C: width 650 <= 660 band
FULL = text_path(SEMI, "WEBASSEMBLY ENGINE INTERFACE FRAMEWORK", 34, 600, 812, target_width=1040)

# variant: bg, arc, main, band_side, trapezoid, wordmark, fullname
VARIANTS = {
    "colour":   ("#FFFFFF", "#1B6FA8", "#123A6D", "#123A6D", "#FFFFFF", "#123A6D", "#4A6572"),
    "mono":     ("#FFFFFF", "#555555", "#111111", "#111111", "#FFFFFF", "#111111", "#555555"),
    "reversed": ("#123A6D", "#7FB3D9", "#FFFFFF", "#FFFFFF", "#FFFFFF", "#123A6D", "#FFFFFF"),
}

def svg(v, emblem_only=False):
    bg, arc, main, side, trap, wm, fn = VARIANTS[v]
    vb = "40 40 1120 670" if emblem_only else "0 0 1200 900"
    w, h = (1120, 670) if emblem_only else (1200, 900)
    full = "" if emblem_only else f'<path d="{FULL}" fill="{fn}"/>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{w}" height="{h}">
<title>WEIF — WebAssembly Engine Interface Framework</title>
<rect x="0" y="0" width="1200" height="900" fill="{bg}"/>
<defs><clipPath id="globe"><ellipse cx="600" cy="375" rx="520" ry="300" transform="rotate(-10 600 375)"/></clipPath></defs>
<g clip-path="url(#globe)">
<g transform="rotate(-10 600 375)" stroke="{arc}" stroke-width="22" fill="none">
<ellipse cx="600" cy="375" rx="175" ry="300"/>
<ellipse cx="600" cy="375" rx="385" ry="300"/>
<path d="M 191 190 Q 600 306 1009 190" fill="none"/>
<path d="M 191 560 Q 600 444 1009 560" fill="none"/>
</g>
<rect x="0" y="253" width="1200" height="244" fill="{side}"/>
<polygon points="185,253 1015,253 925,497 275,497" fill="{trap}"/>
</g>
<ellipse cx="600" cy="375" rx="520" ry="300" fill="none" stroke="{main}" stroke-width="29" transform="rotate(-10 600 375)"/>
<g clip-path="url(#globe)" stroke="{main}" stroke-width="22"><line x1="0" y1="253" x2="1200" y2="253"/><line x1="0" y1="497" x2="1200" y2="497"/></g>
<path d="{WEIF}" fill="{wm}"/>
{full}
</svg>
'''

files = []
for v in VARIANTS:
    for emblem in (False, True):
        name = f"weif-logo-{v}" + ("-emblem" if emblem else "") + ".svg"
        p = OUT / name
        p.write_text(svg(v, emblem), encoding="utf-8")
        assert "<text" not in p.read_text()
        files.append(p)
        # PNG via typst render wrapper
        png = p.with_suffix(".png")
        w = 1120 if emblem else 1200
        typ = OUT / "_render.typ"
        typ.write_text(f'#set page(width: {w}pt, height: {670 if emblem else 900}pt, margin: 0pt)\n'
                       f'#image("{name}", width: 100%)\n')
        r = subprocess.run([str(Path.home()/".local/bin/typst"), "compile", "--format", "png",
                            "--ppi", "150", str(typ), str(png)], capture_output=True, text=True)
        assert r.returncode == 0, r.stderr
        files.append(png)
(OUT / "_render.typ").unlink(missing_ok=True)
for p in files:
    print(p.name, p.stat().st_size, hashlib.sha256(p.read_bytes()).hexdigest()[:12])

# final collage: colour/mono/reversed lockups + emblems
from PIL import Image
rows = [("weif-logo-colour.png","weif-logo-mono.png"),("weif-logo-reversed.png","weif-logo-colour-emblem.png")]
cw, ch = 900, 675
collage = Image.new("RGB", (cw*2+30, ch*2+30), "white")
for r,row in enumerate(rows):
    for c,name in enumerate(row):
        img = Image.open(OUT/name).convert("RGB")
        img.thumbnail((cw,ch))
        collage.paste(img, (10+c*(cw+10)+(cw-img.width)//2, 10+r*(ch+10)+(ch-img.height)//2))
collage.save(OUT/"final-collage.png")
print("final-collage.png", collage.size)
