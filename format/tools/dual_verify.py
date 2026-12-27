#!/usr/bin/env python3
"""Verify dual parallel sets: PDF trigger and WEIF trigger, same bytes."""
import hashlib, io, json, re, struct, sys, zipfile
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
MAGIC = b"UOTX\x00\x01\x01\x00WEIF\x10\x03\x00\x01"
def main():
    a = (ROOT/"samples/fusion-dual.pdf").read_bytes()
    b = (ROOT/"samples/fusion-dual.uotx").read_bytes()
    meta = json.loads((ROOT/"samples/fusion-dual.json").read_text())
    checks = []
    def ck(name, ok, detail=""):
        checks.append((name, ok, detail)); print(f"{'PASS' if ok else 'FAIL'} {name} {detail}")
    ck("same bytes under .pdf/.uotx names", a == b, hashlib.sha256(a).hexdigest()[:16])
    ck("PDF trigger: %PDF- at offset 0", a.startswith(b"%PDF-1.7"))
    ck("PDF trigger: %%EOF at file end", a.rstrip().endswith(b"%%EOF"))
    ck("PDF set has no attachment warehouse",
       b"/EmbeddedFiles" not in a and b"/AF" not in a.replace(b"/ABCDEE", b""))
    m = re.search(rb"uotx:irSha256>([0-9a-f]{64})<", a)
    ck("PDF XMP carries IR sha256", bool(m) and m.group(1).decode() == meta["ir_sha256"])
    off = a.index(MAGIC)
    ck("WEIF trigger: UOTX magic scan", off == meta["uotx_set_offset"], f"offset={off}")
    z = zipfile.ZipFile(io.BytesIO(a))          # whole file, prepended PDF tolerated
    names = z.namelist()
    ck("UOTX set parts", "uotx/document.fb" in names and "engine/core.wasm" in names, str(names))
    ck("UOTX set contains no PDF part", not any(n.lower().endswith(".pdf") for n in names))
    ir = z.read("uotx/document.fb")
    ck("parity: IR sha256 matches PDF XMP",
       hashlib.sha256(ir).hexdigest() == meta["ir_sha256"])
    man = json.loads(z.read("META-INF/manifest.json"))
    ck("parity: manifest document.fb hash",
       man["sha256"]["uotx/document.fb"] == meta["ir_sha256"])
    ck("shared tail in ZIP comment", z.comment.rstrip().endswith(b"%%EOF"),
       repr(z.comment))
    bad = [n for n, ok, _ in checks if not ok]
    print("DUAL VERIFY", "PASS" if not bad else f"FAIL {bad}")
    return 1 if bad else 0
if __name__ == "__main__":
    sys.exit(main())
