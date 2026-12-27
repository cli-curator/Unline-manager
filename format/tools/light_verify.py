#!/usr/bin/env python3
"""Verify light dual samples: sizes vs original single PDF set, beacon,
shared image reference, no duplicated hero/fallback in UOTX set, IR parity."""
import hashlib, io, json, zipfile, zlib
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
MAGIC = b"UOTX\x00\x01\x01\x00WEIF\x10\x03\x00\x01"
led = json.loads((ROOT / "samples/light.json").read_text())
ok = []
def check(name, cond): ok.append(cond); print(("PASS " if cond else "FAIL ") + name)

for key, orig_single in (("fusion", 15406), ("design", 87754)):
    d = (ROOT / f"samples/{key}-light.uotx").read_bytes()
    check(f"{key} beacon @14", d.index(MAGIC) == 14)
    check(f"{key} light dual {len(d)} <= orig single PDF {orig_single}",
          len(d) <= orig_single)
    check(f"{key} ledger bytes", led[key]["light_dual"] == len(d))
    off = d.index(MAGIC + b"PK\x03\x04")
    z = zipfile.ZipFile(io.BytesIO(d[off + 16:]))
    names = z.namelist()
    check(f"{key} no fallback/hero duplicate in UOTX set",
          not any("fallback" in n or "hero" in n for n in names))
    check(f"{key} entries deflated except mimetype",
          all(i.compress_type == (zipfile.ZIP_STORED if i.filename == "mimetype"
                                  else zipfile.ZIP_DEFLATED)
              for i in z.infolist()))
    man = json.loads(z.read("META-INF/manifest.json"))
    ir = z.read("uotx/document.fb")
    check(f"{key} IR sha in manifest+XMP",
          man["sha256"]["uotx/document.fb"] == hashlib.sha256(ir).hexdigest()
          and hashlib.sha256(ir).hexdigest().encode() in d[:off])
    if key == "design":
        ref = man["sharedResources"]["media/hero.flate-rgb"]
        blob = d[ref["offset"]:ref["offset"] + ref["length"]]
        check("design shared image hash", hashlib.sha256(blob).hexdigest() == ref["sha256"])
        raw = zlib.decompress(blob)
        check("design shared image predictor rows",
              len(raw) == ref["height"] * (1 + ref["width"] * 3)
              and all(raw[y * (1 + ref["width"] * 3)] == 2
                      for y in range(ref["height"])))
print(f"{sum(ok)}/{len(ok)} PASS")
raise SystemExit(0 if all(ok) else 1)
