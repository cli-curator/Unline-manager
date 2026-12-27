#!/usr/bin/env python3
"""10.1: rebuild independent-protocol IR as designed 2-page layout.
Old IR was 1-page plain MD boxes (# markers, overlapping). PDF set already
has designed 2 pages; IR now mirrors it: cover (WEIF wordmark, title,
subtitle, date, rule) + body (headings/body, proper line height).
Reseals manifest + XMP hashes (same-length patch, PDF bytes otherwise same).
"""
import hashlib, io, json, struct, sys, zipfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
from reattach_complete import MAGIC, seal_pdf, integrity, patch_tag, sha

HERE = Path(__file__).parent
NAVY = "|fmt:c=cmyk-91-74-0-57;f=serif"   # approx #123A6D
SERIF = "|fmt:f=serif"

class Fb:
    def __init__(self):
        self.o = bytearray(); self.patches = []
    def pos(self): return len(self.o)
    def align(self, a):
        while len(self.o) % a: self.o.append(0)
    def u16(self, v): self.o += struct.pack('<H', v & 0xffff)
    def u32(self, v): self.o += struct.pack('<I', v & 0xffffffff)
    def string(self, s):
        b = s.encode(); self.align(4); p = self.pos()
        self.u32(len(b)); self.o += b + b'\0'; self.align(4); return p
    def table(self, slots, fields):
        offs = [0]*slots; cur = 4
        for s in range(slots):
            if fields[s] is None: continue
            a = fields[s][1]; cur = (cur+a-1)//a*a; offs[s] = cur; cur += fields[s][0]
        self.align(2); vt = self.pos()
        self.u16(4+slots*2); self.u16(cur)
        for s in range(slots): self.u16(offs[s])
        self.align(4); t = self.pos(); self.u32(t-vt)
        for s in range(slots):
            if fields[s] is None: continue
            while self.pos() < t+offs[s]: self.o.append(0)
            size, val, isoff = fields[s][0], fields[s][2], fields[s][3]
            if isoff: self.patches.append([self.pos(), val]); self.u32(0)
            elif size == 1: self.o.append(val & 0xff)
            elif size == 2: self.u16(val)
            else: self.u32(val)
        while self.pos() < t+cur: self.o.append(0)
        self.align(4); return t
    def vec(self, n):
        self.align(4); p = self.pos(); self.u32(n)
        for _ in range(n): self.u32(0)
        return p
    def patch_elem(self, vec, i, target): self.patches.append([vec+4+i*4, target])
    def finish(self, root):
        b = bytearray(self.o); struct.pack_into('<I', b, 0, root)
        for p, t in self.patches: struct.pack_into('<I', b, p, t-p)
        return bytes(b)

def f(size, align, val): return [size, align, val, 0]
def fo(t): return [4, 4, t, 1]

def build_fb(title, pages):
    """pages: list of boxes (x,y,w,h,kind,style,font,text,ref) units 1/100mm, font pt*10"""
    fb = Fb(); fb.u32(0); fb.o += b'UOTX'
    d = [fo(-1), f(2,2,1), f(2,2,1), fo(-1), fo(-1)]
    doc = fb.table(5, d)
    magic = fb.string("UOTX"); tit = fb.string(title); pv = fb.vec(len(pages))
    fb.patches[0][1] = magic; fb.patches[1][1] = tit; fb.patches[2][1] = pv
    idc = 1
    for i, boxes in enumerate(pages):
        base = len(fb.patches)
        pg = [f(4,4,21000), f(4,4,29700), fo(-1)]
        page = fb.table(3, pg); fb.patch_elem(pv, i, page)
        bv = fb.vec(len(boxes)); fb.patches[base][1] = bv
        for j, (x,y,w,h,kind,style,font,text,ref) in enumerate(boxes):
            bb = len(fb.patches)
            bx = [f(4,4,idc), f(4,4,x), f(4,4,y), f(4,4,w), f(4,4,h),
                  f(1,1,kind), fo(-1), f(1,1,style), f(2,2,font), fo(-1)]
            idc += 1
            box = fb.table(10, bx); fb.patch_elem(bv, j, box)
            tp = fb.string(text); rp = fb.string(ref)
            fb.patches[bb][1] = tp; fb.patches[bb+1][1] = rp
    return fb.finish(doc)

def wrap(text, per):
    lines, cur = [], ""
    for ch in text:
        cur += ch
        if len(cur) >= per: lines.append(cur); cur = ""
    if cur: lines.append(cur)
    return lines

def design_pages(md):
    lines = [l.rstrip() for l in md.splitlines()]
    title = lines[0].lstrip('# ').strip()
    subtitle = next(l for l in lines[1:] if l.strip())
    # cover page: wordmark, rule, title, subtitle, date (centered via x offsets)
    cover = [
        (7500, 4200, 6000, 1400, 0, 65, 360, "WEIF", NAVY),          # bold+center(64)
        (7500, 5800, 6000, 500, 0, 64, 110, "WebAssembly Engine Interface Framework", NAVY),
        (4500, 6600, 12000, 120, 0, 0, 100, "", "shape:line"+NAVY),
        (2500, 9800, 16000, 2200, 0, 65, 220, title, NAVY),
        (3500, 12600, 14000, 800, 0, 64, 120, "WEIF 1.5 体系 · 独立协议 · 官方正式", SERIF),
        (3500, 13800, 14000, 800, 0, 64, 110, subtitle, SERIF),
        (7500, 15800, 6000, 700, 0, 64, 110, "2026-12-27", SERIF),
        (4500, 25000, 12000, 120, 0, 0, 100, "", "shape:line"+NAVY),
        (3500, 25600, 14000, 700, 0, 64, 100, "WEIF 标准 · 双套并列交付 · PDF/A-3b", NAVY),
    ]
    # body page: header, sections; heading h=750 gap, body lines 560 each
    body = [(2200, 1400, 16600, 500, 0, 0, 90, title, NAVY),
            (2200, 2000, 16600, 80, 0, 0, 100, "", "shape:line"+NAVY)]
    y = 2600
    i = lines.index(subtitle) + 1
    while i < len(lines):
        l = lines[i].strip(); i += 1
        if not l: continue
        if l.startswith('## '):
            y += 350
            body.append((2200, y, 16600, 750, 0, 1, 140, l[3:], NAVY)); y += 850
        else:
            ls = wrap(l, 42)
            body.append((2200, y, 16600, 560*len(ls), 0, 0, 110, l, SERIF))
            y += 560*len(ls) + 200
    body.append((9500, 28200, 2000, 500, 0, 64, 100, "2", SERIF))
    assert y < 27800, y
    return title, [cover, body]

def overlaps(pages):
    bad = []
    for pi, boxes in enumerate(pages):
        for a in range(len(boxes)):
            for b in range(a+1, len(boxes)):
                A, B = boxes[a], boxes[b]
                if A[0] < B[0]+B[2] and B[0] < A[0]+A[2] and A[1] < B[1]+B[3] and B[1] < A[1]+A[3]:
                    bad.append((pi, A[7][:20], B[7][:20]))
    return bad

for stem in ["WEIF-10031-3-UOTXX", "WEIF-12007-3-part", "WEIF-12007-9-micb"]:
    md = (HERE/f"{stem}.md").read_text()
    title, pages = design_pages(md)
    bad = overlaps(pages); assert not bad, bad
    fb = build_fb(title, pages)
    dual_path = HERE/f"{stem}-dual.uotx"
    data = dual_path.read_bytes()
    payload = data.find(MAGIC + b"PK\x03\x04"); assert payload > 0
    pdf = data[:payload]
    z = zipfile.ZipFile(io.BytesIO(data[payload+16:]))
    order = [i.filename for i in z.infolist()]
    parts = {n: z.read(n) for n in order}
    parts["uotx/document.fb"] = fb
    (HERE/f"{stem}.fb").write_bytes(fb)
    ir_sha = sha(fb)
    pdf = patch_tag(pdf, "irSha256", ir_sha)
    pdf = seal_pdf(pdf, parts, order)
    manifest = json.loads(parts["META-INF/manifest.json"])
    manifest["integrity"] = integrity(pdf, parts, order, ir_sha)
    manifest["pdfDesign"] = False
    manifest["designIr"] = "10.1 designed IR: cover+body 2 pages, zero overlap"
    manifest["sha256"] = {n: sha(parts[n]) for n in order if n != "META-INF/manifest.json"}
    parts["META-INF/manifest.json"] = json.dumps(manifest, ensure_ascii=False, indent=1).encode()
    xref = pdf.rindex(b"\nxref\n") + 1
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as zo:
        for name in order:
            zi = zipfile.ZipInfo(name)
            zi.compress_type = zipfile.ZIP_STORED if name == "mimetype" else zipfile.ZIP_DEFLATED
            zo.writestr(zi, parts[name])
        zo.comment = f"\nstartxref\n{xref}\n%%EOF\n".encode()
    dual = pdf + MAGIC + buf.getvalue()
    dual_path.write_bytes(dual)
    (HERE/f"{stem}-dual.pdf").write_bytes(dual)
    print(stem, "pages", len(pages), "boxes", [len(p) for p in pages],
          "overlap", len(bad), "dual", len(dual), sha(dual)[:16])
print("REBUILD PASS")
