#!/usr/bin/env python3
"""UOTX magic immediately behind the PDF magic (head beacon).

Layout of the main sample (fusion-head.uotx / .pdf, same bytes):

  offset 0   %PDF-1.7\\n                      PDF magic + version
  offset 9   %\\xe2\\xe3\\xcf\\xd3 + MAGIC + \\n   PDF binary comment line;
                                             MAGIC (16B) starts at offset 14
  offset 31  1 0 obj ... %%EOF               complete PDF set (PDF/A-2b)
  ...        MAGIC + OPC/ZIP ... EOCD        complete UOTX set, shared tail

Why the 4 binary bytes sit between "%PDF-1.7\\n%" and our magic:
PDF/A (ISO 19005-2 clause 6.1.2) requires the second line to be a comment
whose first bytes are >127. Putting MAGIC first on that line (offset 10),
or literally right after %PDF-1.7 (offset 8), still opens in qpdf/Poppler/
Ghostscript but FAILS veraPDF 2b 6.1.2 (measured 2026-12-27). Keeping the
standard binary marker first and MAGIC right behind it on the same comment
line passes veraPDF 2b and puts our magic inside the first 14 bytes.

The head MAGIC is a beacon (identification only, not followed by PK);
the payload MAGIC is the one followed by PK\\x03\\x04. WEIF scanners must
scan for MAGIC+PK for the payload and may report an earlier beacon.

Also emits fusion-head-literal.uotx (%PDF-1.7+MAGIC at offset 8) as a
comparison variant: opens in the tested PDF readers, PDF/A-2b FAIL.
"""
import hashlib, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAGIC = b"UOTX\x00\x01\x01\x00WEIF\x10\x03\x00\x01"
OLD_HEAD = b"%PDF-1.7\n%\xe2\xe3\xcf\xd3\n"
HEADS = {
    # name: (head bytes, outputs)
    "fusion-head": (b"%PDF-1.7\n%\xe2\xe3\xcf\xd3" + MAGIC + b"\n",
                    ("fusion-head.pdf", "fusion-head.uotx")),
    "fusion-head-literal": (b"%PDF-1.7" + MAGIC + b"\n%\xe2\xe3\xcf\xd3\n",
                            ("fusion-head-literal.uotx",)),
}

def rehead(dual: bytes, head: bytes) -> bytes:
    assert dual.startswith(OLD_HEAD), "unexpected dual header"
    delta = len(head) - len(OLD_HEAD)
    out = bytearray(head + dual[len(OLD_HEAD):])
    m = re.search(rb"\nxref\n0 (\d+)\n", bytes(out))
    assert m, "xref table not found"
    start = m.end()
    for i in range(int(m.group(1))):
        off = int(bytes(out[start + i * 20:start + i * 20 + 10]))
        if off:
            out[start + i * 20:start + i * 20 + 10] = f"{off + delta:010d}".encode()
    hits = list(re.finditer(rb"startxref\n(\d+)\n%%EOF", bytes(out)))
    assert len(hits) == 2, f"expected 2 startxref (PDF set + ZIP comment), got {len(hits)}"
    for m2 in hits:
        nv = str(int(m2.group(1)) + delta).encode()
        assert len(nv) == len(m2.group(1)), "startxref digit count changed"
        out[m2.start(1):m2.end(1)] = nv
    return bytes(out)

def main():
    dual = (ROOT / "samples/fusion-dual.uotx").read_bytes()
    meta = {}
    for name, (head, outs) in HEADS.items():
        data = rehead(dual, head)
        for o in outs:
            (ROOT / "samples" / o).write_bytes(data)
        payload = data.index(MAGIC + b"PK\x03\x04")
        meta[name] = dict(
            head=head.hex(), head_len=len(head),
            beacon_magic_offset=data.index(MAGIC),
            payload_magic_offset=payload,
            bytes=len(data), sha256=hashlib.sha256(data).hexdigest(),
            outputs=list(outs))
        print(name, json.dumps(meta[name], indent=2))
    (ROOT / "samples/fusion-head.json").write_text(json.dumps(meta, indent=2))

if __name__ == "__main__":
    main()
