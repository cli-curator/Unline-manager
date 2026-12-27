#!/usr/bin/env python3
"""UOTX-TEXT 1.0 — pure-text envelope for .uotx (WEIF 10003-1(1.1)).

Idea: wrap a .uotx as plain UTF-8 text so a colleague / AI with NO UOTX
parser can still read everything that matters, just by reading text.

Two flavours, same header + same readable IR section:
  plain  (*.uotx.txt)       header + IR as JSON-lines. No binary at all.
                            Complete for reading/editing the document IR;
                            cannot byte-exact rebuild fonts/image/PDF set.
  full   (*.uotx.full.txt)  plain + the original file as chunked base64,
                            each chunk with its own sha256. Decodes back
                            to the original .uotx byte-for-byte.

Envelope layout (LF, UTF-8, no BOM):
  UOTX-TEXT/1.0
  # human-readable explanation lines
  Key: value            header (format/version/offsets/hashes/counts)
  [IR-JSON]             one JSON object per line: page line, then boxes
  {"page":1,...}
  {"id":..,"x":..,"y":..,"w":..,"h":..,"x_mm":..,...,"text":".."}
  [/IR-JSON]
  [REBUILD-BASE64]      full flavour only
  @chunk 0 offset=0 bytes=1024 sha256=<hex>
  <base64 wrapped at 76 cols>
  [/REBUILD-BASE64]
  [END]

Coordinates: x/y/w/h are the authoritative IR integers (1/100 mm,
XPS-style fixed coordinates, origin top-left). x_mm etc. are derived
readable copies. kind/style carry both the raw code and its name.
source is inferred from the fusion text prefix ([XPS]/[XLS]/[XSL-FO]);
when the IR does not record a source it says so instead of inventing one.

Zero dependencies: Python 3 standard library only.

Usage:
  uotx_text_envelope.py build  in.uotx out.uotx.txt [--full]
  uotx_text_envelope.py parse  in.uotx.txt [--boxes]   # verify + summarise
  uotx_text_envelope.py rebuild in.uotx.full.txt out.uotx
"""
import base64
import hashlib
import io
import json
import re
import struct
import sys
import zipfile
from pathlib import Path

MAGIC = b"UOTX\x00\x01\x01\x00WEIF\x10\x03\x00\x01"  # 16B UOTX/WEIF magic
CHUNK = 1024          # raw bytes per base64 chunk
WRAP = 76             # base64 line width
KIND = {0: "text", 1: "image", 2: "vector", 3: "table-cell"}
STYLE = {0: "body", 1: "title", 2: "kicker", 3: "heading", 4: "caption",
         5: "table-header", 6: "table-cell", 7: "quote", 8: "footer",
         9: "bullet"}
SRC_RE = re.compile(r"^\[(XPS|XLS|XSL-FO)\]")


def sha256(b):
    return hashlib.sha256(b).hexdigest()


# ---------- read IR out of a .uotx (dual parallel sets or single set) ----------
def read_uotx(data):
    """Return dict: offsets, title, page size, boxes, ir_sha, manifest."""
    offs, i = [], 0
    while True:
        j = data.find(MAGIC, i)
        if j < 0:
            break
        offs.append(j)
        i = j + 1
    if not offs:
        raise ValueError("no UOTX magic found")
    # beacon = first magic (in PDF head comment, offset 14); payload =
    # magic immediately followed by PK\x03\x04 (OPC/ZIP). Single-set
    # files have only the payload magic at offset 0.
    payload = next((o for o in offs
                    if data[o + 16:o + 20] == b"PK\x03\x04"), None)
    if payload is None:
        raise ValueError("no payload magic (MAGIC+PK) found")
    beacon = offs[0] if offs[0] != payload else None
    z = zipfile.ZipFile(io.BytesIO(data[payload + 16:]))
    buf = z.read("uotx/document.fb")
    manifest = {}
    if "META-INF/manifest.json" in z.namelist():
        manifest = json.loads(z.read("META-INF/manifest.json"))
    title, pw, ph, boxes = decode_fb(buf)
    return dict(beacon=beacon, payload=payload, zip_at=payload + 16,
                pdf_len=payload, uotx_len=len(data) - payload,
                title=title, pw=pw, ph=ph, boxes=boxes,
                ir_sha=sha256(buf), ir_bytes=len(buf), manifest=manifest,
                parts=z.namelist(),
                part_bytes={n: z.read(n) for n in z.namelist()})


def decode_fb(buf):
    """Minimal FlatBuffers reader for schema/document.fbs (no deps)."""
    rd32 = lambda o: struct.unpack_from("<I", buf, o)[0]
    rdi = lambda o: struct.unpack_from("<i", buf, o)[0]

    def field(t, slot):
        vt = t - rdi(t)
        vtl = struct.unpack_from("<H", buf, vt)[0]
        if 4 + slot * 2 + 2 > vtl:
            return 0
        fo = struct.unpack_from("<H", buf, vt + 4 + slot * 2)[0]
        return t + fo if fo else 0

    def s(t, slot):
        fo = field(t, slot)
        if not fo:
            return ""
        sp = fo + rd32(fo)
        n = rd32(sp)
        return buf[sp + 4:sp + 4 + n].decode()

    def vec(t, slot):
        fo = field(t, slot)
        vp = fo + rd32(fo)
        return vp, rd32(vp)

    def num(t, slot, fmt):
        fo = field(t, slot)
        return struct.unpack_from(fmt, buf, fo)[0] if fo else 0

    root = rd32(0)
    title = s(root, 3)
    pp, npages = vec(root, 4)
    if npages != 1:
        raise ValueError(f"prototype handles 1 page, got {npages}")
    page = pp + 4 + rd32(pp + 4)
    pw, ph = num(page, 0, "<i"), num(page, 1, "<i")
    bp, nb = vec(page, 2)
    boxes = []
    for i in range(nb):
        e = bp + 4 + i * 4
        t = e + rd32(e)
        boxes.append(dict(
            id=num(t, 0, "<I"), x=num(t, 1, "<i"), y=num(t, 2, "<i"),
            w=num(t, 3, "<i"), h=num(t, 4, "<i"), kind=num(t, 5, "<B"),
            text=s(t, 6), style=num(t, 7, "<B"),
            font_size=num(t, 8, "<H"), ref=s(t, 9)))
    return title, pw, ph, boxes


def box_line(b):
    """One readable JSON object for a box (raw ints + derived mm/pt)."""
    m = SRC_RE.match(b["text"])
    out = {
        "id": b["id"], "x": b["x"], "y": b["y"], "w": b["w"], "h": b["h"],
        "x_mm": round(b["x"] / 100, 2), "y_mm": round(b["y"] / 100, 2),
        "w_mm": round(b["w"] / 100, 2), "h_mm": round(b["h"] / 100, 2),
        "kind": KIND.get(b["kind"], f"kind-{b['kind']}"),
        "kind_code": b["kind"],
        "style": STYLE.get(b["style"], f"style-{b['style']}"),
        "style_code": b["style"],
        "font_pt": round(b["font_size"] / 10, 1) if b["font_size"] else None,
        "source": m.group(1) if m else "not-recorded-in-IR",
        "text": b["text"],
    }
    if b["ref"]:
        out["ref"] = b["ref"]
    return json.dumps(out, ensure_ascii=False, separators=(",", ":"))



# ---------- transparent flavour ----------
TEXT_PARTS = {  # OPC parts that are already text: carried verbatim
    "mimetype": "text", "META-INF/manifest.json": "json",
    "[Content_Types].xml": "xml", "_rels/.rels": "xml",
    "uotx/forms.xml": "xml", "uotx/media.xml": "xml",
}
VALIDATION_RULES = [
    "R1 header Boxes count must equal the number of box lines in [IR-JSON]",
    "R2 every box: 0<=x, 0<=y, x+w<=page width, y+h<=page height (1/100mm)",
    "R3 every box w>0 and h>0; kind_code in 0..3; style_code in 0..9",
    "R4 [STYLES-TSV] box counts must sum to the header Boxes count",
    "R5 verbatim [PART] bodies must match their declared bytes and sha256",
    "R6 every base64 chunk must match its declared bytes and sha256",
    "R7 every binary resource, reassembled, must match its declared sha256",
    "R8 IR sha256 in header must equal the manifest document.fb entry",
    "R9 source labels come from the box text prefix [XPS]/[XLS]/[XSL-FO];",
    "   absent a prefix the source is not-recorded-in-IR, never invented",
]

def chunk_lines(raw):
    out = []
    for ci in range((len(raw) + CHUNK - 1) // CHUNK):
        chunk = raw[ci * CHUNK:(ci + 1) * CHUNK]
        out.append(f"@chunk {ci} offset={ci * CHUNK} bytes={len(chunk)} "
                   f"sha256={sha256(chunk)}")
        b64 = base64.b64encode(chunk).decode()
        out += [b64[k:k + WRAP] for k in range(0, len(b64), WRAP)]
    return out

def xmp_fields(data):
    def grab(pat):
        m = re.search(pat, data)
        return m.group(1).decode("utf-8", "replace") if m else None
    return {"pdfaid_part": grab(rb"pdfaid:part>(\d+)"),
            "pdfaid_conformance": grab(rb"pdfaid:conformance>(\w+)"),
            "uotx_ir_sha256": grab(rb"uotx:irSha256>([0-9a-f]+)")}

def transparent_sections(data, info):
    """All-plaintext body: only inherently-binary resources stay base64."""
    lines = []
    meta = {"title": info["title"], "weif": "10003-1(1.1)",
            "page_mm": [info["pw"] / 100, info["ph"] / 100],
            "boxes": len(info["boxes"]), "ir_sha256": info["ir_sha"],
            "pdf_set_xmp": xmp_fields(data),
            "shared_resources": info["manifest"].get("sharedResources", {}),
            "fonts": "not in UOTX set (PDF-set subsets only); style and "
                     "font_pt are plaintext in [IR-JSON]/[STYLES-TSV], "
                     "exact glyphs need an external font"}
    lines += ["[METADATA-JSON]",
              json.dumps(meta, ensure_ascii=False, indent=1),
              "[/METADATA-JSON]"]
    # parts inventory with disposition of every original part
    lines += ["[PARTS-TSV]", "part\tbytes\tsha256\tdisposition"]
    for name in info["parts"]:
        raw = info["part_bytes"][name]
        if name in TEXT_PARTS:
            disp = f"plaintext-verbatim ({TEXT_PARTS[name]}) in [PART]"
        elif name == "uotx/document.fb":
            disp = "replaced-by-plaintext [IR-JSON]; FlatBuffers bytes NOT carried"
        elif name == "engine/core.wasm":
            disp = "base64-binary-resource (wasm bytecode) in [BINARY-RESOURCES]"
        else:
            disp = "base64-binary-resource in [BINARY-RESOURCES]"
        lines.append(f"{name}\t{len(raw)}\t{sha256(raw)}\t{disp}")
    lines.append("pdf-set (whole)\t%d\t-\tnot carried; PDF/A-3b twin, "
                 "regenerable from [IR-JSON]" % info["pdf_len"])
    lines.append("[/PARTS-TSV]")
    for name in info["parts"]:
        if name in TEXT_PARTS:
            raw = info["part_bytes"][name]
            lines.append(f"[PART name={name} encoding={TEXT_PARTS[name]} "
                         f"bytes={len(raw)} sha256={sha256(raw)}]")
            lines.append(raw.decode("utf-8"))
            lines.append("[/PART]")
    lines.append("[IR-JSON]")
    lines.append(json.dumps(
        {"page": 1, "width": info["pw"], "height": info["ph"],
         "unit": "1/100mm", "title": info["title"]},
        ensure_ascii=False, separators=(",", ":")))
    lines += [box_line(b) for b in info["boxes"]]
    lines.append("[/IR-JSON]")
    # styles actually used, plaintext TSV
    used = {}
    for b in info["boxes"]:
        u = used.setdefault(b["style"], {"n": 0, "fonts": set()})
        u["n"] += 1
        if b["font_size"]:
            u["fonts"].add(b["font_size"] / 10)
    lines += ["[STYLES-TSV]", "style_code\tstyle\tboxes\tfont_pt_used"]
    for code in sorted(used):
        fonts = ",".join(str(f) for f in sorted(used[code]["fonts"])) or "-"
        lines.append(f"{code}\t{STYLE.get(code, code)}\t{used[code]['n']}\t{fonts}")
    lines.append("[/STYLES-TSV]")
    forms = [n for n in info["parts"] if "form" in n]
    lines += ["[FORMS-JSON]",
              json.dumps({"form_parts": forms,
                          "note": "no form parts in this sample" if not forms
                                  else "form parts carried verbatim in [PART]"},
                         ensure_ascii=False),
              "[/FORMS-JSON]"]
    lines += ["[VALIDATION-RULES]"] + VALIDATION_RULES + ["[/VALIDATION-RULES]"]
    # inherently binary resources only, each labelled with why
    resources = []
    if "engine/core.wasm" in info["part_bytes"]:
        resources.append(("engine/core.wasm", info["part_bytes"]["engine/core.wasm"],
                          "WebAssembly bytecode; not needed to understand the IR"))
    for name, v in info["manifest"].get("sharedResources", {}).items():
        seg = data[v["offset"]:v["offset"] + v["length"]]
        assert sha256(seg) == v["sha256"], f"shared resource {name} hash"
        resources.append((name, seg,
                          f"image pixel stream codec={v.get('codec')} "
                          f"{v.get('width')}x{v.get('height')}; pixels are "
                          f"inherently binary"))
    for name in info["parts"]:
        if name not in TEXT_PARTS and name not in ("uotx/document.fb",
                                                  "engine/core.wasm"):
            resources.append((name, info["part_bytes"][name],
                              "binary part with no plaintext form"))
    lines.append("[BINARY-RESOURCES]")
    for name, raw, why in resources:
        lines.append(f"@resource name={name} bytes={len(raw)} "
                     f"sha256={sha256(raw)} why={why}")
        lines += chunk_lines(raw)
    lines.append("[/BINARY-RESOURCES]")
    return lines

# ---------- build ----------
def build(src_path, out_path, full, transparent=False):
    data = Path(src_path).read_bytes()
    info = read_uotx(data)
    flavour = ("transparent (all plaintext; only inherently-binary "
               "resources base64)") if transparent else \
        "full (plain IR + base64 exact-rebuild)" if full \
        else "plain (readable IR only, no binary)"
    lines = [
        "UOTX-TEXT/1.0",
        "# Pure-text envelope for a .uotx file. Read me as plain UTF-8 text:",
        "# the header below states format/version/offsets/hashes, then [IR-JSON]",
        "# lists every box (XPS fixed coordinates, 1/100 mm) as readable JSON,",
        "# one box per line. No UOTX parser needed to read or edit the IR.",
        "# " + ("[REBUILD-BASE64] carries the original file in sha256-checked"
                 " chunks;" if full else
                 "Transparent flavour: IR/styles/forms/metadata/relations/"
                 "manifest/rules" if transparent else
                 "This plain flavour carries no binary: fonts/image/PDF set"
                 " are not"),
        "# " + ("decode it to rebuild the .uotx byte-for-byte."
                 if full else
                 "are all plaintext; only inherently-binary resources "
                 "(image/font/audio/video/wasm) are base64, each labelled why."
                 if transparent else
                 "in here, so it cannot byte-exact rebuild the original."),
        f"Format: UOTX (Universal Open Typesetting eXtension / Xsolution)",
        f"WEIF: 10003-1(1.1)",
        f"Envelope: UOTX-TEXT/1.0",
        f"Flavour: {flavour}",
        f"Source-File: {Path(src_path).name}",
        f"Source-Bytes: {len(data)}",
        f"Source-SHA256: {sha256(data)}",
        f"Dual-Sets: pdf-set offset=0 length={info['pdf_len']} ; "
        f"uotx-set offset={info['payload']} length={info['uotx_len']}",
        f"Beacon-Magic-Offset: {info['beacon'] if info['beacon'] is not None else 'none'}",
        f"Payload-Magic-Offset: {info['payload']}",
        f"Zip-Offset: {info['zip_at']}",
        f"IR-Part: uotx/document.fb bytes={info['ir_bytes']} "
        f"sha256={info['ir_sha']}",
        f"Title: {info['title']}",
        f"Page: 1 width={info['pw']} height={info['ph']} unit=1/100mm "
        f"({info['pw']/100:.2f} x {info['ph']/100:.2f} mm)",
        f"Boxes: {len(info['boxes'])}",
        f"Parts: {', '.join(info['parts'])}",
    ]
    if info["manifest"].get("sharedResources"):
        lines.append("Shared-Resources: " + json.dumps(
            info["manifest"]["sharedResources"], ensure_ascii=False,
            separators=(",", ":")))
    if transparent:
        lines += transparent_sections(data, info)
        lines.append("[END]")
        text = "\n".join(lines) + "\n"
        Path(out_path).write_bytes(text.encode("utf-8"))
        return len(text.encode("utf-8")), info
    lines.append("[IR-JSON]")
    lines.append(json.dumps(
        {"page": 1, "width": info["pw"], "height": info["ph"],
         "unit": "1/100mm", "title": info["title"]},
        ensure_ascii=False, separators=(",", ":")))
    lines += [box_line(b) for b in info["boxes"]]
    lines.append("[/IR-JSON]")
    if full:
        nchunks = (len(data) + CHUNK - 1) // CHUNK
        lines.append("[REBUILD-BASE64]")
        lines.append(f"# original file, {nchunks} chunks x up to {CHUNK} raw "
                     f"bytes, base64 wrapped at {WRAP} cols, sha256 per chunk")
        for ci in range(nchunks):
            chunk = data[ci * CHUNK:(ci + 1) * CHUNK]
            lines.append(f"@chunk {ci} offset={ci * CHUNK} "
                         f"bytes={len(chunk)} sha256={sha256(chunk)}")
            b64 = base64.b64encode(chunk).decode()
            lines += [b64[k:k + WRAP] for k in range(0, len(b64), WRAP)]
        lines.append("[/REBUILD-BASE64]")
    lines.append("[END]")
    text = "\n".join(lines) + "\n"
    Path(out_path).write_bytes(text.encode("utf-8"))
    return len(text.encode("utf-8")), info


# ---------- parse / verify / rebuild (the zero-dep text parser) ----------
def parse(text):
    """Parse envelope text -> (header dict, boxes list, rebuilt bytes|None).

    Raises ValueError with a plain-language reason on any mismatch:
    bad magic line, box-count mismatch, chunk hash mismatch, or the
    rebuilt file not matching Source-SHA256.
    """
    lines = text.splitlines()
    if not lines or lines[0].strip() != "UOTX-TEXT/1.0":
        raise ValueError("first line is not UOTX-TEXT/1.0")
    header, boxes, page = {}, [], None
    section, chunks, cur = None, [], None
    extra = {"parts": {}, "resources": {}, "styles": [], "rules": [],
             "metadata": None, "forms": None}
    part_cur, res_cur, buf = None, None, []
    for ln in lines[1:]:
        if ln == "[IR-JSON]":
            section = "ir"; continue
        if ln == "[/IR-JSON]":
            section = None; continue
        if ln == "[REBUILD-BASE64]":
            section = "b64"; continue
        if ln == "[/REBUILD-BASE64]":
            section = None; continue
        if ln == "[END]":
            section = None; continue
        if ln in ("[METADATA-JSON]", "[PARTS-TSV]", "[STYLES-TSV]",
                  "[FORMS-JSON]", "[VALIDATION-RULES]", "[BINARY-RESOURCES]"):
            section = ln[1:-1].lower(); buf = []; continue
        if ln in ("[/METADATA-JSON]", "[/PARTS-TSV]", "[/STYLES-TSV]",
                  "[/FORMS-JSON]", "[/VALIDATION-RULES]",
                  "[/BINARY-RESOURCES]"):
            if section == "metadata-json":
                extra["metadata"] = json.loads("\n".join(buf))
            elif section == "forms-json":
                extra["forms"] = json.loads("\n".join(buf))
            elif section == "styles-tsv":
                for row in buf[1:]:
                    f = row.split("\t")
                    extra["styles"].append(
                        {"style_code": int(f[0]), "style": f[1],
                         "boxes": int(f[2]), "font_pt_used": f[3]})
            elif section == "validation-rules":
                extra["rules"] = [r for r in buf if r.strip()]
            section = None; continue
        if ln.startswith("[PART name="):
            m = re.match(r"\[PART name=(\S+) encoding=(\S+) bytes=(\d+) "
                         r"sha256=([0-9a-f]{64})\]", ln)
            if not m:
                raise ValueError(f"bad PART header: {ln}")
            part_cur = dict(name=m.group(1), encoding=m.group(2),
                            bytes=int(m.group(3)), sha256=m.group(4))
            section = "part"; buf = []; continue
        if ln == "[/PART]":
            body = "\n".join(buf).encode("utf-8")
            if len(body) != part_cur["bytes"] or sha256(body) != part_cur["sha256"]:
                raise ValueError(f"part {part_cur['name']}: bytes/sha256 mismatch")
            extra["parts"][part_cur["name"]] = body.decode("utf-8")
            part_cur = None; section = None; continue
        if section == "part":
            buf.append(ln); continue
        if section in ("metadata-json", "parts-tsv", "styles-tsv",
                       "forms-json", "validation-rules"):
            buf.append(ln); continue
        if section == "binary-resources":
            if ln.startswith("@resource "):
                m = re.match(r"@resource name=(\S+) bytes=(\d+) "
                             r"sha256=([0-9a-f]{64}) why=(.*)", ln)
                if not m:
                    raise ValueError(f"bad resource header: {ln}")
                res_cur = dict(name=m.group(1), bytes=int(m.group(2)),
                               sha256=m.group(3), why=m.group(4), chunks=[])
                extra["resources"][res_cur["name"]] = res_cur
                cur = None; continue
            if ln.startswith("@chunk "):
                m = re.match(r"@chunk (\d+) offset=(\d+) bytes=(\d+) "
                             r"sha256=([0-9a-f]{64})", ln)
                if not m or res_cur is None:
                    raise ValueError(f"bad chunk header: {ln}")
                cur = dict(index=int(m.group(1)), offset=int(m.group(2)),
                           bytes=int(m.group(3)), sha256=m.group(4), b64="")
                res_cur["chunks"].append(cur); continue
            if ln.strip():
                if cur is None:
                    raise ValueError("base64 line before any @chunk header")
                cur["b64"] += ln.strip()
            continue
        if section == "ir":
            if ln.strip():
                obj = json.loads(ln)
                if "page" in obj and "id" not in obj:
                    page = obj
                else:
                    boxes.append(obj)
        elif section == "b64":
            if ln.startswith("@chunk "):
                m = re.match(r"@chunk (\d+) offset=(\d+) bytes=(\d+) "
                             r"sha256=([0-9a-f]{64})", ln)
                if not m:
                    raise ValueError(f"bad chunk header: {ln}")
                cur = dict(index=int(m.group(1)), offset=int(m.group(2)),
                           bytes=int(m.group(3)), sha256=m.group(4), b64="")
                chunks.append(cur)
            elif ln.startswith("#") or not ln.strip():
                continue
            else:
                if cur is None:
                    raise ValueError("base64 line before any @chunk header")
                cur["b64"] += ln.strip()
        elif section is None and ": " in ln and not ln.startswith("#"):
            k, v = ln.split(": ", 1)
            header[k] = v
    if page is None:
        raise ValueError("no page line in [IR-JSON]")
    want = int(header.get("Boxes", -1))
    if want != len(boxes):
        raise ValueError(f"box count mismatch: header {want}, parsed {len(boxes)}")
    rebuilt = None
    if chunks:
        out = bytearray()
        for c in sorted(chunks, key=lambda c: c["index"]):
            raw = base64.b64decode(c["b64"], validate=True)
            if len(raw) != c["bytes"]:
                raise ValueError(f"chunk {c['index']}: {len(raw)} bytes, "
                                 f"header says {c['bytes']}")
            if sha256(raw) != c["sha256"]:
                raise ValueError(f"chunk {c['index']}: sha256 mismatch")
            if c["offset"] != len(out):
                raise ValueError(f"chunk {c['index']}: offset {c['offset']}, "
                                 f"expected {len(out)}")
            out += raw
        rebuilt = bytes(out)
        if sha256(rebuilt) != header.get("Source-SHA256"):
            raise ValueError("rebuilt file sha256 != Source-SHA256")
        if len(rebuilt) != int(header.get("Source-Bytes", -1)):
            raise ValueError("rebuilt file size != Source-Bytes")
    # transparent-flavour checks (validation rules R2-R4, R7)
    for b in boxes:
        if not (0 <= b["x"] and 0 <= b["y"] and b["w"] > 0 and b["h"] > 0
                and b["x"] + b["w"] <= page["width"]
                and b["y"] + b["h"] <= page["height"]):
            raise ValueError(f"box {b.get('id')} outside page or empty (R2/R3)")
    if extra["styles"] and sum(r["boxes"] for r in extra["styles"]) != len(boxes):
        raise ValueError("styles TSV box counts do not sum to boxes (R4)")
    for name, r in extra["resources"].items():
        out = bytearray()
        for c in sorted(r["chunks"], key=lambda c: c["index"]):
            raw = base64.b64decode(c["b64"], validate=True)
            if len(raw) != c["bytes"] or sha256(raw) != c["sha256"]:
                raise ValueError(f"resource {name} chunk {c['index']}: mismatch (R6)")
            if c["offset"] != len(out):
                raise ValueError(f"resource {name} chunk {c['index']}: offset (R6)")
            out += raw
        if len(out) != r["bytes"] or sha256(bytes(out)) != r["sha256"]:
            raise ValueError(f"resource {name}: reassembled mismatch (R7)")
        r["data"] = bytes(out)
    return header, page, boxes, rebuilt, extra


def main(argv):
    if len(argv) < 3:
        print(__doc__)
        return 2
    cmd = argv[1]
    if cmd == "build":
        full = "--full" in argv
        transparent = "--transparent" in argv
        size, info = build(argv[2], argv[3], full, transparent)
        print(f"built {argv[3]}: {size} bytes, {len(info['boxes'])} boxes, "
              f"flavour={'transparent' if transparent else 'full' if full else 'plain'}")
    elif cmd == "parse":
        text = Path(argv[2]).read_bytes().decode("utf-8")
        header, page, boxes, rebuilt, extra = parse(text)
        srcs = {}
        for b in boxes:
            srcs[b["source"]] = srcs.get(b["source"], 0) + 1
        print(f"OK {argv[2]}")
        print(f"  title={header.get('Title')} page={page['width']}x"
              f"{page['height']} (1/100mm) boxes={len(boxes)} sources={srcs}")
        print(f"  flavour={header.get('Flavour')}")
        print(f"  rebuild={'byte-exact, sha256 verified' if rebuilt is not None else 'not carried (plain/transparent flavour)'}")
        if extra["parts"] or extra["resources"]:
            print(f"  transparent: {len(extra['parts'])} plaintext parts "
                  f"{sorted(extra['parts'])}, styles={len(extra['styles'])}, "
                  f"rules={len(extra['rules'])}, binary resources="
                  f"{ {k: v['bytes'] for k, v in extra['resources'].items()} } "
                  f"(all sha256 verified)")
        if "--boxes" in argv:
            for b in boxes:
                print(f"  #{b['id']} ({b['x_mm']},{b['y_mm']}) "
                      f"{b['w_mm']}x{b['h_mm']}mm [{b['source']}/{b['style']}] "
                      f"{b['text']}")
    elif cmd == "rebuild":
        text = Path(argv[2]).read_bytes().decode("utf-8")
        header, page, boxes, rebuilt, extra = parse(text)
        if rebuilt is None:
            print("plain flavour carries no binary; cannot rebuild",
                  file=sys.stderr)
            return 1
        Path(argv[3]).write_bytes(rebuilt)
        print(f"rebuilt {argv[3]}: {len(rebuilt)} bytes "
              f"sha256={sha256(rebuilt)} (matches Source-SHA256)")
    else:
        print(f"unknown command {cmd}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv))
    except (ValueError, KeyError, json.JSONDecodeError) as e:
        print(f"REJECTED: {e}", file=sys.stderr)
        sys.exit(1)
