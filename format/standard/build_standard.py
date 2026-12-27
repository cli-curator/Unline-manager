#!/usr/bin/env python3
"""WEIF 10003-1 standard publication build: MD source -> Typst -> PDF/A-3b -> UOTX dual-set.
MD is source only; deliverable is the dual-set .uotx/.pdf (same bytes)."""
import re, json, hashlib, zipfile, io, subprocess, struct, sys
from pathlib import Path

STD = Path(__file__).parent
FW = (STD / "WEIF-10003-1-framework.md").read_text(encoding="utf-8")
TERMS = (STD / "terms.md").read_text(encoding="utf-8")

def esc(s):
    s = s.replace("\\", "\\\\")
    for c in "#$@[]{}<>*_`~":
        s = s.replace(c, "\\" + c)
    return s

def inline(s):
    # code, bold, italic (MD) -> typst, escaping plain segments
    out, i = [], 0
    pat = re.compile(r"(`[^`]+`|\*\*[^*]+\*\*|\*[^*]+\*)")
    for m in pat.finditer(s):
        out.append(esc(s[i:m.start()]))
        t = m.group(0)
        if t.startswith("`"): out.append("#raw(" + json.dumps(t[1:-1], ensure_ascii=False) + ")")
        elif t.startswith("**"): out.append("*" + esc(t[2:-2]) + "*")
        else: out.append("_" + esc(t[1:-1]) + "_")
        i = m.end()
    out.append(esc(s[i:]))
    return "".join(out)

def md_to_typ(md, term_table=False):
    lines, out, para, lst = md.splitlines(), [], [], []
    def flush():
        if para: out.append(inline(" ".join(para)) + "\n"); para.clear()
        if lst: out.extend(lst); lst.clear()
    i = 0
    while i < len(lines):
        ln = lines[i].rstrip()
        if ln.startswith("|"):
            flush(); rows = []
            while i < len(lines) and lines[i].startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r"-+", c) for c in cells): rows.append(cells)
                i += 1
            n = len(rows[0])
            out.append(f"#table(columns: {n}, inset: 5pt, stroke: 0.4pt + luma(160), "
                       "fill: (x, y) => if y == 0 { rgb(\"#123A6D\") } else if calc.odd(y) { rgb(\"#EEF3F8\") },")
            for r, row in enumerate(rows):
                for c in row:
                    cell = inline(c)
                    out.append(f"  [#text(fill: white, weight: \"bold\")[{cell}]]," if r == 0 else f"  [{cell}],")
            out.append(")\n"); continue
        m = re.match(r"^(#{2,4})\s+(.*)", ln)
        if m:
            flush(); lvl = len(m.group(1)) - 1
            out.append("=" * lvl + " " + inline(m.group(2)) + "\n"); i += 1; continue
        if ln.strip() in ("---", ""):
            flush(); i += 1; continue
        m = re.match(r"^\s*-\s+(.*)", ln)
        if m:
            if para: flush()
            item = m.group(1); i += 1
            while i < len(lines) and re.match(r"^\s{2,}\S", lines[i]):
                item += " " + lines[i].strip(); i += 1
            lst.append("- " + inline(item)); continue
        m = re.match(r"^([a-z])\)\s+(.*)", ln)
        if m:
            if para: flush()
            item = m.group(2); i += 1
            while i < len(lines) and lines[i].strip() and not re.match(r"^([a-z]\)|#|- )", lines[i]):
                item += " " + lines[i].strip(); i += 1
            lst.append(f"+ {inline(item)}"); continue
        para.append(ln.strip()); i += 1
    flush()
    return "\n".join(out)

# --- assemble body: framework with terms inserted at Clause 3 ---
fw_lines = FW.splitlines()
# drop title block (first 24 lines up to ---) -> cover replaces it
start = next(i for i, l in enumerate(fw_lines) if l.startswith("## Foreword"))
fw = "\n".join(fw_lines[start:])
# clause 3 placeholder paragraph replaced by full terms (drop its md-ref wording)
terms_body = "\n".join(TERMS.splitlines()[next(i for i, l in enumerate(TERMS.splitlines()) if l.startswith("## 3.1")):])
fw = re.sub(r"(## 3 Terms and definitions\n).*?(\n## 4 Notation)",
            lambda m: m.group(1) + "\nFor the purposes of this document, the following terms and definitions apply. "
            "本文件使用下列术语和定义。A term used in a normative clause and not defined in "
            "Clause 3 constitutes a defect in this document. 规范性条款中使用而未在第 3 章定义"
            "的术语，构成文件缺陷。\n\n" + terms_body + m.group(2), fw, flags=re.S)
assert "## 3.66" in fw
# terms as table-like entries: heading level 3 already; add index table after clause 3 intro
term_rows = re.findall(r"^## (3\.\d+) (.+?) — (.+)$", TERMS, re.M)
assert len(term_rows) == 66, len(term_rows)
index = ["#table(columns: (auto, 1fr, 1fr), inset: 4pt, stroke: 0.4pt + luma(170), "
         "fill: (x, y) => if y == 0 { rgb(\"#123A6D\") } else if calc.odd(y) { rgb(\"#EEF3F8\") },",
         "  [#text(fill: white, weight: \"bold\")[Clause]], [#text(fill: white, weight: \"bold\")[Term (EN)]], "
         "[#text(fill: white, weight: \"bold\")[术语（中文）]],"]
for num, en, zh in term_rows:
    index.append(f"  [{num}], [{inline(en)}], [{inline(zh)}],")
index.append(")\n")
body_typ = md_to_typ(fw)
# insert index right after clause-3 intro paragraph (before first 3.1 heading)
assert "= 3.1 " in body_typ
body_typ = body_typ.replace("= 3.1 ", "\n".join(index) + "\n= 3.1 ", 1)

PREAMBLE = r'''
// Typography system (GB + ISO publication conventions, local substitutes declared):
//   EN headings/clause numbers (ISO 32000-2 actual: Cambria-class serif bold):
//     Noto Serif Bold (local sturdy-serif substitute; no Caladea/Cambria locally, declared)
//   EN body (ISO 32000-2 actual: Cambria-class serif): Noto Serif (same substitute, declared)
//   ZH headings/clause numbers (GB 黑体): Noto Sans CJK SC Bold (local 黑体 substitute)
//   ZH body (GB 宋体/仿宋): Noto Serif CJK SC (local 宋体 substitute; no FangSong locally, declared)
//   code: Liberation Mono (Courier metric-compatible)
#set document(title: "WEIF 10003-1:2026(E/ZH) WebAssembly Engine Interface Framework — Part 1: Framework",
  author: "WebAssembly Engine Interface Framework (WEIF)")
#set page(paper: "a4", margin: (top: 22mm, bottom: 20mm, left: 20mm, right: 20mm),
  header: context if counter(page).get().first() > 1 [
    #set text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 8pt, weight: "bold", fill: rgb("#123A6D"))
    WEIF 10003-1:2026(E/ZH) #h(1fr) #text(weight: "regular", fill: luma(90))[International Standard — First edition]
    #v(2pt) #line(length: 100%, stroke: 0.6pt + rgb("#123A6D"))],
  footer: context if counter(page).get().first() > 1 {
    set text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 8.5pt, weight: "bold", fill: luma(90))
    align(center)[— #counter(page).display() —] })
#set text(font: ("Noto Serif", "Noto Serif CJK SC"), size: 10.5pt, lang: "en")
#set par(justify: true, leading: 0.75em, spacing: 0.95em, first-line-indent: 0pt)
#show strong: set text(weight: "bold")
#show heading: set text(font: ("Noto Serif", "Noto Sans CJK SC"), fill: rgb("#123A6D"))
#show heading.where(level: 1): it => { v(16pt, weak: true)
  block(below: 8pt)[#text(size: 15pt, weight: "bold")[#it.body]
  #v(3pt) #line(length: 100%, stroke: 0.8pt + rgb("#1B6FA8"))] }
#show heading.where(level: 2): it => { v(12pt, weak: true)
  block(below: 5pt)[#text(size: 12pt, weight: "bold")[#it.body]] }
#show heading.where(level: 3): it => { v(9pt, weak: true)
  block(below: 4pt)[#text(size: 10.5pt, weight: "bold")[#it.body]] }
#show heading.where(level: 4): it => { v(7pt, weak: true)
  block(below: 3pt)[#text(size: 10pt, weight: "bold", style: "italic")[#it.body]] }
#show table: set text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 9pt)
#show raw: set text(font: ("Liberation Mono", "Noto Sans Mono CJK SC"), size: 9pt, weight: "bold")
#set list(marker: text(fill: rgb("#123A6D"), weight: "bold")[•])
#set enum(numbering: "a)")

// ---- Cover ----
#v(2mm)
#align(center)[#image("icons/final/weif-logo-colour.svg", width: 62mm)]
#v(5mm)
#align(center)[
  #text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 14pt, weight: "bold", stretch: 75%, tracking: 2pt, fill: rgb("#123A6D"))[WEIF 10003-1:2026(E/ZH)]
  #v(6mm) #line(length: 55%, stroke: 1.4pt + rgb("#123A6D"))
  #v(10mm)
  #text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 24pt, weight: "bold", stretch: 87.5%)[WebAssembly Engine\ Interface Framework]
  #v(5mm) #text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 16pt, weight: "bold")[Part 1: Framework]
  #v(10mm)
  #text(font: ("Noto Sans CJK SC", "Noto Serif"), size: 19pt, weight: "bold")[WebAssembly 引擎接口框架]
  #v(5mm) #text(font: ("Noto Sans CJK SC", "Noto Serif"), size: 14pt, weight: "bold")[第 1 部：框架]
  #v(9mm)
  #box(stroke: 1pt + rgb("#123A6D"), inset: 10pt)[
    #text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 11pt, weight: "bold")[INTERNATIONAL STANDARD\ 国际标准]
    #v(3pt) #text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 10pt)[WEIF 1.5 修订版 · WEIF 10031-1 (1.5) 现行 · UOTX/X · 2026-12-27]]
  #v(6mm)
  #text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 9.5pt, fill: luma(70))[
    WEIF 10003 series, Part 1 of 4 — 10003-2 UOTX format · 10003-3 UOTP conversion protocol · 10003-4 Conformance testing\
    WEIF 10003 系列四部之第 1 部 — 10003-2 UOTX 格式 · 10003-3 UOTP 转换协议 · 10003-4 一致性测试]
  #v(6mm)
  #text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 9.5pt, fill: luma(70))[
    English text is normative; Chinese text is an annotated translation （注译）.\
    英文文本为规范性文本；中文文本为注译，如有歧义以英文为准。\
    #text(weight: "bold")[shall / should / may = 应 / 宜 / 可]. Notes and examples are informative.]
]
#pagebreak()

// ---- Contents ----
#text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 15pt, weight: "bold", fill: rgb("#123A6D"))[Contents 目录]
#v(3pt) #line(length: 100%, stroke: 0.8pt + rgb("#1B6FA8")) #v(4mm)
#show outline.entry.where(level: 1): set text(font: ("Noto Serif", "Noto Sans CJK SC"), weight: "bold", size: 10.5pt)
#show outline.entry: set text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 10pt)
#outline(title: none, indent: 14pt, depth: 2)
#pagebreak()
'''

typ = PREAMBLE + "\n" + body_typ + "\n#align(center)[— End of WEIF 10003-1:2026, first edition —]\n"
(STD / "WEIF-10003-1.typ").write_text(typ, encoding="utf-8")

pdf = STD / "WEIF-10003-1.pdf"
r = subprocess.run([str(Path.home() / ".local/bin/typst"), "compile",
                    "--pdf-standard", "a-3b", str(STD / "WEIF-10003-1.typ"), str(pdf)],
                   capture_output=True, text=True)
print(r.stdout, r.stderr)
assert r.returncode == 0 and pdf.exists()

# --- UOTX set: preserve-append (PDF set byte-identical) ---
data = pdf.read_bytes()
m = list(re.finditer(rb"startxref\s+(\d+)\s+%%EOF", data))
assert m, "no startxref"
tail = b"\nstartxref\n" + m[-1].group(1) + b"\n%%EOF\n"
# IR boxes from pdftotext -bbox (line-grouped)
bbox = subprocess.run(["pdftotext", "-bbox", str(pdf), "-"], capture_output=True, text=True).stdout
pages, cur = [], None
for line in bbox.splitlines():
    pm = re.search(r'<page width="([\d.]+)" height="([\d.]+)"', line)
    if pm: cur = {"w": float(pm.group(1)), "h": float(pm.group(2)), "words": []}; pages.append(cur)
    wm = re.search(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]*)</word>', line)
    if wm and cur is not None:
        cur["words"].append((float(wm.group(1)), float(wm.group(2)), float(wm.group(3)), float(wm.group(4)), wm.group(5)))
boxes = []
for pi, p in enumerate(pages):
    lines = {}
    for x0, y0, x1, y1, w in p["words"]:
        lines.setdefault(round(y0 / 4), []).append((x0, y0, x1, y1, w))
    for k in sorted(lines):
        ws = sorted(lines[k])
        boxes.append({"page": pi + 1, "x": round(min(w[0] for w in ws) * 2540 / 72),
                      "y": round(min(w[1] for w in ws) * 2540 / 72),
                      "w": round((max(w[2] for w in ws) - min(w[0] for w in ws)) * 2540 / 72),
                      "h": round((max(w[3] for w in ws) - min(w[1] for w in ws)) * 2540 / 72),
                      "kind": "text", "text": " ".join(w[4] for w in ws)})
ir = {"unit": "1/100mm", "pages": len(pages), "boxes": boxes,
      "source": "pdftotext -bbox line grouping (coarse-grained, declared)"}
ir_bytes = json.dumps(ir, ensure_ascii=False).encode()
# canonical FlatBuffers IR (parser contract): multi-page via Go helper
fb_in = json.dumps({"title": "WEIF 10003-1:2026(E/ZH) International Standard, first edition",
                    "pages": ir["pages"], "boxes": boxes}, ensure_ascii=False).encode()
r_fb = subprocess.run([str(Path.home() / ".local/bin/go"), "run", "./tools/standard-ir"],
                      input=fb_in, capture_output=True, cwd=str(STD.parent))
assert r_fb.returncode == 0 and r_fb.stdout[4:8] == b"UOTX", r_fb.stderr.decode()
ir_fb = r_fb.stdout

# --- Embedded fonts (UOTX set): subsets of every font the PDF set uses,
# declared via OPC relationships so a viewer/parser renders the UOTX set
# from the file itself, without system fonts or downloads. ---
from fontTools import subset as ft_subset
from fontTools.ttLib import TTFont
doc_text = subprocess.run(["pdftotext", str(pdf), "-"], capture_output=True, text=True).stdout
charset = "".join(sorted(set(doc_text) | {chr(c) for c in range(0x20, 0x7F)}))
latin_charset = "".join(c for c in charset if ord(c) < 0x2500)
# ZH sans faces serve headings/cover/tables only: subset to those lines of the .typ
head_text = "\n".join(l for l in typ.splitlines()
                      if l.startswith(("=", "#", "  [", "- ", "+ ")))
head_charset = "".join(sorted(set(head_text) & set(charset) | set(latin_charset)))
CHARSETS = {"latin": latin_charset, "zh-headings": head_charset, "full": charset}
FONT_DEFS = [  # (part, family, style, source path, TTC index or None, role)
    ("fonts/NotoSerif-Bold.woff2", "Noto Serif", "Bold",
     "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf", None, "EN headings/clause numbers (Cambria-class substitute, declared)", "latin"),
    ("fonts/NotoSerif-Regular.woff2", "Noto Serif", "Regular",
     "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf", None, "EN body/tables (Cambria-class substitute, declared)", "latin"),
    ("fonts/NotoSerif-Italic.woff2", "Noto Serif", "Italic",
     "/usr/share/fonts/truetype/noto/NotoSerif-Italic.ttf", None, "EN body italic", "latin"),
    ("fonts/NotoSerif-BoldItalic.woff2", "Noto Serif", "Bold Italic",
     "/usr/share/fonts/truetype/noto/NotoSerif-BoldItalic.ttf", None, "EN headings italic/emphasis", "latin"),
    ("fonts/NotoSerif-CondensedBold.woff2", "Noto Serif", "Condensed Bold",
     "/usr/share/fonts/truetype/noto/NotoSerif-CondensedBold.ttf", None, "EN cover standard number (stretch-selected)", "latin"),
    ("fonts/NotoSerif-SemiCondensedBold.woff2", "Noto Serif", "SemiCondensed Bold",
     "/usr/share/fonts/truetype/noto/NotoSerif-SemiCondensedBold.ttf", None, "EN cover title (stretch-selected)", "latin"),
    ("fonts/LiberationMono-Bold.woff2", "Liberation Mono", "Bold",
     "/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf", None, "code/identifiers", "latin"),
    ("fonts/NotoSansCJKsc-Bold.woff2", "Noto Sans CJK SC", "Bold",
     "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 2, "ZH headings （黑体）", "zh-headings"),
    ("fonts/NotoSansCJKsc-Regular.woff2", "Noto Sans CJK SC", "Regular",
     "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", 2, "ZH headings/tables", "zh-headings"),
    ("fonts/NotoSerifCJKsc-Regular.woff2", "Noto Serif CJK SC", "Regular",
     "/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc", 2, "ZH body （宋体；仿宋可同法内嵌）", "full"),
]
font_parts, font_manifest = {}, []
for part, family, style, src, idx, role, scope in FONT_DEFS:
    f = TTFont(src, fontNumber=idx) if idx is not None else TTFont(src)
    opts = ft_subset.Options(flavor="woff2", layout_features=["kern", "liga"],
                             name_IDs=[1, 2, 4, 6], hinting=False, desubroutinize=True,
                             notdef_outline=True, recalc_bounds=True)
    ss = ft_subset.Subsetter(options=opts)
    ss.populate(text=CHARSETS[scope])
    ss.subset(f)
    buf_f = io.BytesIO(); f.save(buf_f); raw = buf_f.getvalue()
    glyphs = len(f.getGlyphOrder())
    cmap = f.getBestCmap() or {}
    coverage = sorted(cmap.keys())
    ranges = []
    for cp in coverage:
        if ranges and cp == ranges[-1][1] + 1: ranges[-1][1] = cp
        else: ranges.append([cp, cp])
    font_parts[part] = raw
    font_manifest.append({"part": part, "family": family, "style": style, "role": role,
                          "format": "woff2", "subset": True, "subsetScope": scope, "glyphs": glyphs,
                          "postScriptName": f["name"].getDebugName(6),
                          "coverageCodepoints": len(coverage),
                          "coverageRanges": [f"U+{a:04X}" if a == b else f"U+{a:04X}-{b:04X}"
                                             for a, b in ranges],
                          "dualRole": ["uotx-preview", "pdf-font-library"],
                          "bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest(),
                          "license": "SIL Open Font License 1.1 (redistributable, embedding permitted)",
                          "source": src})
# licence texts travel with the fonts (OFL condition)
for lic_part, lic_src in (("fonts/LICENSE-Liberation.txt", "/usr/share/doc/fonts-liberation/copyright"),
                          ("fonts/LICENSE-Noto.txt", "/usr/share/doc/fonts-noto-core/copyright"),
                          ("fonts/LICENSE-NotoCJK.txt", "/usr/share/doc/fonts-noto-cjk/copyright")):
    font_parts[lic_part] = Path(lic_src).read_bytes()

# --- XML element layer (UOTX/X 1.5, WEIF 10003-2 7.9); this dual-set
# edition is itself a UOTX/X 1.5 file (branch declared in manifest): same-source
# with the IR boxes above; OFD-style ZIP+XML elements on the XPS
# fixed-coordinate base, zero rasterization. ---
from xml.sax.saxutils import escape as _xesc
def _mm(u): return f"{u/100:.2f}"
_xml=['<?xml version="1.0" encoding="UTF-8"?>\n',
  '<!-- UOTX/X 1.5 XML element layer: same-source with uotx/document.fb, zero rasterization -->\n',
  '<ofd:Document xmlns:ofd="http://www.ofdspec.org/2016" Format="UOTX" FormatVersion="1.3" Version="1.3">\n<ofd:CommonData>\n',
  f'<ofd:PageArea><ofd:PhysicalBox>0 0 {_mm(21000)} {_mm(29700)}</ofd:PhysicalBox></ofd:PageArea>\n',
  '<ofd:PublicRes>PublicRes.xml</ofd:PublicRes>\n</ofd:CommonData>\n<ofd:Pages>\n']
for _pi in range(1, len(pages)+1):
    _xml.append(f'<ofd:Page ID="{_pi}" BaseLoc="Pages/Page_{_pi-1}/Content.xml">\n'
      f'<ofd:Area><ofd:PhysicalBox>0 0 {_mm(21000)} {_mm(29700)}</ofd:PhysicalBox></ofd:Area>\n'
      '<ofd:Content><ofd:Layer ID="1">\n')
    _oid=1
    for _b in boxes:
        if _b["page"]!=_pi or not _b["text"]: continue
        _size=max(_b["h"]/100*0.8, 1.0)
        _xml.append(f'<ofd:TextObject ID="{_oid}" Boundary="{_mm(_b["x"])} {_mm(_b["y"])} {_mm(_b["w"])} {_mm(_b["h"])}" Font="1" Size="{_size:.3f}">\n'
          f'<ofd:TextCode X="0" Y="{_size*0.88:.2f}">{_xesc(_b["text"])}</ofd:TextCode>\n</ofd:TextObject>\n')
        _oid+=1
    _xml.append('</ofd:Layer></ofd:Content>\n</ofd:Page>\n')
_xml.append('</ofd:Pages>\n</ofd:Document>\n')
document_xml="".join(_xml).encode()
_res=['<?xml version="1.0" encoding="UTF-8"?>\n',
  '<ofd:Res xmlns:ofd="http://www.ofdspec.org/2016" Format="UOTX" FormatVersion="1.3" BaseLoc="../media">\n<ofd:Fonts>\n']
for _i,_fm in enumerate(font_manifest, start=1):
    _res.append(f'<ofd:Font ID="{_i}" FontName="{_xesc(_fm["family"])}" FamilyName="{_xesc(_fm["family"])}"/>\n')
_res.append('</ofd:Fonts>\n<ofd:MultiMedias>\n</ofd:MultiMedias>\n</ofd:Res>\n')
public_res_xml="".join(_res).encode()

manifest = {"format": "UOTX", "weif": "10031-1(1.5)", "formatVersion": "1.5", "branch": "UOTX/X", "branchDesignation": "10031-3", "xmlElements": True, "xmlReference": "uotx/document.xml", "xmlPublicRes": "uotx/PublicRes.xml", "referenceApplication": "UOTP Office (formerly UOTX Office)", "mode": "preserve",
            "document": "WEIF 10003-1:2026(E/ZH) International Standard, first edition", "edition": "first edition, 2026-12-27, format 1.3 amendment and first branching (this file: UOTX/X 1.5)", "series": ["WEIF 10003-1:2026 Framework", "WEIF 10003-2:2026 UOTX format", "WEIF 10003-3:2026 UOTP conversion protocol", "WEIF 10003-4:2026 Conformance testing"],
            "pdfSetBytes": len(data), "pdfSetSha256": hashlib.sha256(data).hexdigest(),
            "irSha256": hashlib.sha256(ir_bytes).hexdigest(), "irBoxes": len(boxes),
            "irPart": "uotx/document.fb", "irFbSha256": hashlib.sha256(ir_fb).hexdigest(),
            "irJsonPart": "uotx/document.json",
            "beacon": "absent (preserve mode, declared)", "tier": "PDF/A-3b",
            "fonts": font_manifest,
            "fontEmbedding": "UOTX set carries subset fonts under fonts/, declared by "
                             "OPC relationships (type https://weif.example/font) in _rels/.rels "
                             "and uotx/_rels/document.fb.rels; viewers/parsers render from "
                             "the embedded subsets without system fonts or downloads. "
                             "FangSong or any other face embeds the same way when used.",
            "fontLibrary": "Font parts are dual-role: (1) UOTX-set preview rendering, and "
                           "(2) a font library for the PDF set — when a PDF processor lacks a "
                           "face named by the PDF set (or a future edit needs glyphs beyond the "
                           "PDF set's embedded subsets), it resolves the face by postScriptName/"
                           "family+style through the rels font relationships and the manifest "
                           "coverage registration, instead of downloading fonts. Subsets cover "
                           "the characters registered in coverageRanges; FangSong or any other "
                           "face joins the library the same way when used."}
rels = ['<?xml version="1.0"?>',
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">',
        '<Relationship Id="rId1" Type="https://weif.example/ir" Target="uotx/document.fb"/>']
doc_rels = ['<?xml version="1.0"?>',
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">']
for n, fm in enumerate(font_manifest, start=2):
    rels.append(f'<Relationship Id="rId{n}" Type="https://weif.example/font" Target="{fm["part"]}"/>')
    doc_rels.append(f'<Relationship Id="rId{n - 1}" Type="https://weif.example/font" '
                    f'Target="../{fm["part"]}"/>')
rels.append('<Relationship Id="rId100" Type="https://weif.example/xml-document" Target="uotx/document.xml"/>')
rels.append('<Relationship Id="rId101" Type="https://weif.example/xml-public-res" Target="uotx/PublicRes.xml"/>')
rels.append("</Relationships>"); doc_rels.append("</Relationships>")
parts = {
    "mimetype": b"application/vnd.weif.uotx",
    "META-INF/manifest.json": json.dumps(manifest, ensure_ascii=False, indent=1).encode(),
    "[Content_Types].xml": b'<?xml version="1.0"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="json" ContentType="application/json"/><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="woff2" ContentType="font/woff2"/><Default Extension="txt" ContentType="text/plain"/><Default Extension="xml" ContentType="application/xml"/><Default Extension="fb" ContentType="application/vnd.uotx.document+flatbuffers"/></Types>',
    "_rels/.rels": "".join(rels).encode(),
    "uotx/document.json": ir_bytes,
    "uotx/document.fb": ir_fb,
    "uotx/document.xml": document_xml,
    "uotx/PublicRes.xml": public_res_xml,
    "uotx/_rels/document.fb.rels": "".join(doc_rels).encode(),
    **font_parts,
}
buf = io.BytesIO()
with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    for name, content in parts.items():
        zi = zipfile.ZipInfo(name)
        zi.compress_type = zipfile.ZIP_STORED if name == "mimetype" else zipfile.ZIP_DEFLATED
        z.writestr(zi, content)
    z.comment = tail
magic = b"UOTX\x00\x01\x01\x00WEIF\x10\x03\x00\x01"  # canonical 16B payload magic (parser SPEC)
dual = data + magic + buf.getvalue()
for ext in ("uotx", "pdf"):
    (STD / f"WEIF-10003-1-dual.{ext}").write_bytes(dual)
print(json.dumps({"pages": len(pages), "pdfBytes": len(data), "dualBytes": len(dual),
                  "added": len(dual) - len(data), "boxes": len(boxes),
                  "sha256": hashlib.sha256(dual).hexdigest()}, indent=1))
