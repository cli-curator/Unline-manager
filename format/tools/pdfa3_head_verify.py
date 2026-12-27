#!/usr/bin/env python3
"""Verify fusion-head-3b: PDF/A-3b identification, beacon, payload, parity.
veraPDF/qpdf/Poppler checks are run externally (see report)."""
import hashlib, io, json, re, sys, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAGIC = b"UOTX\x00\x01\x01\x00WEIF\x10\x03\x00\x01"

def main():
    meta = json.loads((ROOT / "samples/fusion-head-3b.json").read_text())
    checks = []
    def ck(name, ok, detail=""):
        checks.append(ok); print(f"{'PASS' if ok else 'FAIL'} {name} {detail}")

    a = (ROOT / "samples/fusion-head-3b.pdf").read_bytes()
    b = (ROOT / "samples/fusion-head-3b.uotx").read_bytes()
    ck("same bytes under .pdf/.uotx", a == b, hashlib.sha256(a).hexdigest()[:16])
    ck("sha256 matches meta", hashlib.sha256(a).hexdigest() == meta["sha256"])
    ck("PDF magic at offset 0", a.startswith(b"%PDF-1.7\n"))
    ck("head is %PDF-1.7 + binary comment + MAGIC",
       a[:meta["head_len"]] == bytes.fromhex(meta["head"]), repr(a[:meta["head_len"]]))
    ck("beacon MAGIC right behind PDF head", a.index(MAGIC) == 14 == meta["beacon_magic_offset"])
    ck("beacon not payload (no PK after it)", a[14 + 16:14 + 20] != b"PK\x03\x04")
    payload = a.index(MAGIC + b"PK\x03\x04")
    ck("WEIF payload scan MAGIC+PK", payload == meta["payload_magic_offset"], f"offset={payload}")
    ck("%%EOF at file end (shared tail)", a.rstrip().endswith(b"%%EOF"))
    ck("XMP pdfaid part=3 conformance=B",
       b"<pdfaid:part>3</pdfaid:part><pdfaid:conformance>B</pdfaid:conformance>" in a)
    ck("no pdfaid part=2 left", b"<pdfaid:part>2</pdfaid:part>" not in a)
    ck("no attachment warehouse (3b allows, we do not use)",
       b"/EmbeddedFiles" not in a and b"/AF" not in a.replace(b"/ABCDEE", b""))
    z = zipfile.ZipFile(io.BytesIO(a[payload + 16:]))
    names = z.namelist()
    ck("UOTX parts", "uotx/document.fb" in names and "engine/core.wasm" in names, str(names))
    ir = z.read("uotx/document.fb")
    ck("IR parity with meta", hashlib.sha256(ir).hexdigest() == meta["ir_sha256"])
    xmp = re.search(rb"uotx:irSha256>([0-9a-f]{64})<", a)
    ck("PDF XMP IR sha256 parity", bool(xmp) and xmp.group(1).decode() == meta["ir_sha256"])
    # vs the 2b head sample: same beacon/IR; font subset rebuild is not
    # byte-deterministic, so lengths may differ by a few bytes.
    old = (ROOT / "samples/fusion-head.pdf").read_bytes()
    ck("beacon offset unchanged vs 2b sample", old.index(MAGIC) == a.index(MAGIC) == 14)
    ck("size in same range vs 2b sample", abs(len(a) - len(old)) < 64,
       f"len {len(old)}->{len(a)}")
    print("PDFA3 HEAD VERIFY", "PASS" if all(checks) else "FAIL",
          f"{sum(checks)}/{len(checks)}")
    return 0 if all(checks) else 1

if __name__ == "__main__":
    sys.exit(main())
