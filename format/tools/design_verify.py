#!/usr/bin/env python3
"""Verify design-dual sample: dual triggers, parity, extraction, render."""
import hashlib, io, json, re, subprocess, sys, zipfile
import xml.etree.ElementTree as ET
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
MAGIC = b"UOTX\x00\x01\x01\x00WEIF\x10\x03\x00\x01"
def main():
    a = (ROOT / "samples/design-dual.pdf").read_bytes()
    b = (ROOT / "samples/design-dual.uotx").read_bytes()
    meta = json.loads((ROOT / "samples/design-dual.json").read_text())
    checks = []
    def ck(name, ok, detail=""):
        checks.append(ok); print(f"{'PASS' if ok else 'FAIL'} {name} {detail}")
    ck("same bytes .pdf/.uotx", a == b, hashlib.sha256(a).hexdigest()[:16])
    ck("PDF trigger %PDF- @0, %%EOF at end",
       a.startswith(b"%PDF-1.7") and a.rstrip().endswith(b"%%EOF"))
    ck("no attachment warehouse", b"/EmbeddedFiles" not in a and b"/AF " not in a)
    off = a.index(MAGIC)
    ck("WEIF magic offset", off == meta["uotx_set_offset"], f"offset={off}")
    z = zipfile.ZipFile(io.BytesIO(a)); names = z.namelist()
    ck("UOTX parts incl media+fallback",
       {"uotx/document.fb", "engine/core.wasm", "media/hero.png",
        "fallback/page.svg"} <= set(names), str(names))
    ck("no PDF part inside UOTX", not any(n.endswith(".pdf") for n in names))
    ir = z.read("uotx/document.fb")
    m = re.search(rb"uotx:irSha256>([0-9a-f]{64})<", a)
    ck("IR parity XMP=manifest=meta",
       hashlib.sha256(ir).hexdigest() == meta["ir_sha256"]
       and m and m.group(1).decode() == meta["ir_sha256"]
       and json.loads(z.read("META-INF/manifest.json"))["sha256"]["uotx/document.fb"] == meta["ir_sha256"])
    ck("shared tail in ZIP comment", z.comment.rstrip().endswith(b"%%EOF"))
    ck("image PNG signature+size", z.read("media/hero.png")[:8] == b"\x89PNG\r\n\x1a\n"
       and len(z.read("media/hero.png")) == meta["image_png_bytes"])
    svg = z.read("fallback/page.svg").decode()
    ET.fromstring(svg)
    ck("SVG fallback parses, has text+image ref",
       "固定版式" in svg and "../media/hero.png" in svg)
    txt = subprocess.run(["pdftotext", str(ROOT / "samples/design-dual.pdf"), "-"],
                         capture_output=True, text=True).stdout
    flat = re.sub(r"\s+", "", txt)
    keys = ["固定版式，也可以好好排版", "一、双栏正文", "二、为什么不会不同步",
            "图1", "本页验了什么", "三、表格：五层架构一览", "容器", "沙盒",
            "排版", "FlatBuffersIR", "四、结论", "个盒子，一份IR", "1/1"]
    missing = [k for k in keys if re.sub(r"\s+", "", k) not in flat]
    ck("pdftotext extraction keys", not missing, f"missing={missing} chars={len(flat)}")
    ck("no line-start punctuation in extraction",
       not re.search(r"(?m)^[，。、；：！？]", txt))
    fonts = subprocess.run(["pdffonts", str(ROOT / "samples/design-dual.pdf")],
                           capture_output=True, text=True).stdout
    ck("3 subset fonts embedded", fonts.count("ABCDEE+") == 3
       and " yes " in fonts, "; ".join(fonts.splitlines()[2:]))
    imgs = subprocess.run(["pdfimages", "-list", str(ROOT / "samples/design-dual.pdf")],
                          capture_output=True, text=True).stdout
    ck("PDF image XObject present", "image" in imgs and "870" in imgs,
       imgs.splitlines()[-1].strip() if imgs.splitlines() else "")
    bad = checks.count(False)
    print("DESIGN VERIFY", "PASS" if not bad else f"FAIL {bad}")
    return 1 if bad else 0
if __name__ == "__main__":
    sys.exit(main())
