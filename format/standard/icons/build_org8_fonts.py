#!/usr/bin/env python3
"""WEIF logo wordmark font variants (org8): same curved-globe emblem, 4 bold typefaces."""
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
import subprocess, hashlib

OUT = Path(__file__).parent
F = "/usr/share/fonts/truetype/noto/"

def text_path(font_path, text, size, cx, baseline, letter_spacing=0, target_width=None, xscale=1.0):
    f = TTFont(font_path)
    upem = f["head"].unitsPerEm
    cmap = f.getBestCmap(); hmtx = f["hmtx"]; gs = f.getGlyphSet()
    scale = size / upem
    advances = [hmtx[cmap[ord(c)]][0] * scale * xscale for c in text]
    total = sum(advances) + letter_spacing * (len(text) - 1)
    extra = 0.0
    if target_width:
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
    return " ".join(paths), total

# key: (label, wordmark font, size, letter_spacing, xscale, fullname font, fullname size)
VARIANTS = {
    "a-serif-black": ("A 粗衬线 Serif Black", F+"NotoSerif-Black.ttf", 185, 6, 1.0, F+"NotoSerif-SemiBold.ttf", 30),
    "b-sans-condensed-black": ("B 粗无衬线窄体 Sans Condensed Black", F+"NotoSans-CondensedBlack.ttf", 225, 14, 1.0, F+"NotoSans-CondensedSemiBold.ttf", 34),
    "c-sans-wide-black": ("C 粗无衬线宽体 Sans Display Black wide", F+"NotoSansDisplay-Black.ttf", 185, 22, 1.18, F+"NotoSans-SemiBold.ttf", 30),
    "d-mono-black": ("D 等宽技术体 Sans Mono Black", F+"NotoSansMono-Black.ttf", 185, 34, 1.0, F+"NotoSansMono-SemiBold.ttf", 26),
}
PALETTES = {
    "colour": ("#FFFFFF", "#1B6FA8", "#123A6D", "#123A6D", "#FFFFFF", "#123A6D", "#4A6572"),
    "mono":   ("#FFFFFF", "#555555", "#111111", "#111111", "#FFFFFF", "#111111", "#555555"),
}

def svg(key, pal):
    label, wf, size, ls, xs, ff, fsize = VARIANTS[key]
    bg, arc, main, side, trap, wm, fn = PALETTES[pal]
    weif, w = text_path(wf, "WEIF", size, 600, 447, letter_spacing=ls, xscale=xs)
    assert w <= 660, (key, w)
    full, _ = text_path(ff, "WEBASSEMBLY ENGINE INTERFACE FRAMEWORK", fsize, 600, 812, target_width=1040)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 900" width="1200" height="900">
<title>WEIF — {label}</title>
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
<path d="{weif}" fill="{wm}"/>
<path d="{full}" fill="{fn}"/>
</svg>
''', w

files = []
for key in VARIANTS:
    for pal in PALETTES:
        name = f"org8-{key}-{pal}.svg"
        p = OUT / name
        content, w = svg(key, pal)
        p.write_text(content, encoding="utf-8")
        assert "<text" not in content
        files.append(p)
        png = p.with_suffix(".png")
        typ = OUT / "_render8.typ"
        typ.write_text(f'#set page(width: 1200pt, height: 900pt, margin: 0pt)\n#image("{name}", width: 100%)\n')
        r = subprocess.run([str(Path.home()/".local/bin/typst"), "compile", "--format", "png",
                            "--ppi", "150", str(typ), str(png)], capture_output=True, text=True)
        assert r.returncode == 0, r.stderr
        files.append(png)
        print(name, "wordmark_w", round(w), p.stat().st_size, hashlib.sha256(p.read_bytes()).hexdigest()[:12])
(OUT / "_render8.typ").unlink(missing_ok=True)

# collage 2x2 colour with labels
from PIL import Image, ImageDraw, ImageFont
cell_w, cell_h, label_h = 900, 675, 64
collage = Image.new("RGB", (cell_w*2+30, (cell_h+label_h)*2+30), "white")
d = ImageDraw.Draw(collage)
try:
    lf = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoSansCJK-Bold.ttc", 34)
except Exception:
    lf = ImageFont.truetype(F+"NotoSans-Bold.ttf", 34)
for i, key in enumerate(VARIANTS):
    img = Image.open(OUT / f"org8-{key}-colour.png").convert("RGB").resize((cell_w, cell_h))
    x = 10 + (i % 2) * (cell_w + 10); y = 10 + (i // 2) * (cell_h + label_h + 10)
    collage.paste(img, (x, y))
    d.text((x+16, y+cell_h+12), VARIANTS[key][0], fill="#123A6D", font=lf)
collage.save(OUT / "org8-font-variants-collage.png")
print("collage", collage.size)
