#!/usr/bin/env python3
"""Verify head-beacon samples: PDF magic, UOTX beacon, payload scan, parity."""
import hashlib, io, json, re, sys, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAGIC = b"UOTX\x00\x01\x01\x00WEIF\x10\x03\x00\x01"

def main():
    meta = json.loads((ROOT / "samples/fusion-head.json").read_text())
    dual_meta = json.loads((ROOT / "samples/fusion-dual.json").read_text())
    checks = []
    def ck(name, ok, detail=""):
        checks.append(ok); print(f"{'PASS' if ok else 'FAIL'} {name} {detail}")

    a = (ROOT / "samples/fusion-head.pdf").read_bytes()
    b = (ROOT / "samples/fusion-head.uotx").read_bytes()
    m = meta["fusion-head"]
    ck("same bytes under .pdf/.uotx", a == b, hashlib.sha256(a).hexdigest()[:16])
    ck("PDF magic at offset 0", a.startswith(b"%PDF-1.7\n"))
    ck("head is %PDF-1.7 + binary comment + MAGIC",
       a[:m["head_len"]] == bytes.fromhex(m["head"]), repr(a[:m["head_len"]]))
    ck("beacon MAGIC right behind PDF head", a.index(MAGIC) == 14 == m["beacon_magic_offset"])
    ck("beacon not payload (no PK after it)", a[14 + 16:14 + 20] != b"PK\x03\x04")
    payload = a.index(MAGIC + b"PK\x03\x04")
    ck("WEIF payload scan MAGIC+PK", payload == m["payload_magic_offset"], f"offset={payload}")
    ck("%%EOF at file end (shared tail)", a.rstrip().endswith(b"%%EOF"))
    ck("no attachment warehouse", b"/EmbeddedFiles" not in a)
    z = zipfile.ZipFile(io.BytesIO(a[payload + 16:]))
    names = z.namelist()
    ck("UOTX parts", "uotx/document.fb" in names and "engine/core.wasm" in names, str(names))
    ir = z.read("uotx/document.fb")
    ck("IR parity with dual sample", hashlib.sha256(ir).hexdigest() == dual_meta["ir_sha256"])
    xmp = re.search(rb"uotx:irSha256>([0-9a-f]{64})<", a)
    ck("PDF XMP IR sha256 parity", bool(xmp) and xmp.group(1).decode() == dual_meta["ir_sha256"])

    lit = (ROOT / "samples/fusion-head-literal.uotx").read_bytes()
    ck("literal variant MAGIC at offset 8", lit.index(MAGIC) == 8)
    ck("literal variant payload scan", lit.index(MAGIC + b"PK\x03\x04")
       == meta["fusion-head-literal"]["payload_magic_offset"])
    print("HEAD MAGIC VERIFY", "PASS" if all(checks) else "FAIL")
    return 0 if all(checks) else 1

if __name__ == "__main__":
    sys.exit(main())
