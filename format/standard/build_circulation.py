#!/usr/bin/env python3
"""Build WEIF-10003-circulation.pdf: Parts 1-4 bound in one circulation PDF.

Pipeline (all local tools, no network):
  1. Typst (PDF/A-3b) renders the front matter
     (WEIF-10003-circulation-front.typ: cover, contents of the volume,
     circulation note / tribute to PDF) — 3 pages.
  2. qpdf binds front matter + the PDF set of each part
     (WEIF-10003-N.pdf, as issued; normative pages unchanged).
     --newline-before-endstream is required: without it qpdf's rewrite
     breaks ISO 19005-3 clause 6.1.7.1 (stream/endstream EOL) and
     veraPDF PDF/A-3b fails on every stream.
  3. qpdf JSON update installs: a four-part bookmark tree (each part's
     own clause outline nested under its part entry, destinations
     remapped), PDF page labels declaring the retained per-part printed
     page numbers (front matter roman, parts prefixed "N-"), circulation
     metadata (Info dictionary + XMP, pdfaid part 3 / conformance B),
     PageMode=UseOutlines and DisplayDocTitle.
     The structure tree is removed (StructTreeRoot/MarkInfo): the four
     parts' tagged structures cannot be merged by page copying, and a
     partial structure tree would misdescribe the volume. The bound
     volume is therefore untagged PDF/A-3b (not PDF/UA); each part's
     dual-set edition retains its tagging. Declared in PUBLICATION.md.

Usage: python3 build_circulation.py [--check]
  --check additionally runs `pdfa check -f 3b` (veraPDF) on the result.
"""
import base64
import hashlib
import json
import subprocess
import sys
import tempfile
import uuid
from datetime import datetime, timezone
from pathlib import Path
from xml.sax.saxutils import escape

STD = Path(__file__).resolve().parent
HOME = Path.home()
TYPST = HOME / ".local/bin/typst"
QPDF = HOME / ".local/bin/qpdf"
PDFA = HOME / ".local/bin/pdfa"
OUT = STD / "WEIF-10003-circulation.pdf"
FRONT_TYP = STD / "WEIF-10003-circulation-front.typ"

PARTS = [
    (1, "Part 1: Framework", "第 1 部：框架"),
    (2, "Part 2: UOTX format", "第 2 部：UOTX 格式"),
    (3, "Part 3: UOTP conversion protocol", "第 3 部：UOTP 转换协议"),
    (4, "Part 4: Conformance testing", "第 4 部：一致性测试"),
]
TITLE = ("WEIF 10031-1 (1.5):2026(E/ZH) WebAssembly Engine Interface Framework "
         "— Parts 1–4, Circulation edition")
TITLE_ZH = "WEIF 10031-1 (1.5):2026(E/ZH) WebAssembly 引擎接口框架——四部合一·流通合订本"
AUTHOR = "WebAssembly Engine Interface Framework (WEIF)"
SUBJECT = ("Circulation edition binding WEIF 1.5 (10031-1) editions of WEIF 10003-1 "
           "Framework, WEIF 10003-2 UOTX format, WEIF 10003-3 UOTP "
           "conversion protocol and WEIF 10003-4 Conformance testing in "
           "one PDF/A-3b volume, in tribute to PDF. The authoritative "
           "publication of each part remains its dual-set edition.")
KEYWORDS = ("WEIF 10003, UOTX, UOTP, dual-set document, circulation edition, "
            "PDF/A-3b, ISO 32000, ISO 19005-3")
CREATOR = "Typst 0.15.1; qpdf 12.4.3 (binding)"
OUTLINE_FRONT = "Circulation front matter 合订前置页"
OUTLINE_NOTE = "Circulation note — tribute to PDF 流通说明——致敬 PDF"


def run(cmd, **kw):
    r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True, **kw)
    if r.returncode != 0:
        sys.exit(f"FAILED: {' '.join(map(str, cmd))}\n{r.stdout}\n{r.stderr}")
    return r


def qpdf_json(path, keys):
    args = [QPDF, "--json"] + [f"--json-key={k}" for k in keys] + [path]
    return json.loads(run(args).stdout)


def page_count(path):
    return len(qpdf_json(path, ["pages"])["pages"])


class OutlineBuilder:
    """Allocate outline item objects and emit qpdf-JSON object entries."""

    def __init__(self, first_id, page_objects):
        self.next_id = first_id
        self.objects = {}
        self.page_objects = page_objects  # merged page object refs, 0-based

    def alloc(self):
        ref = f"{self.next_id} 0 R"
        self.next_id += 1
        return ref

    def dest(self, volume_page_index, xyz=None):
        if xyz and len(xyz) >= 5:
            return [self.page_objects[volume_page_index], xyz[1], xyz[2], xyz[3], xyz[4]]
        return [self.page_objects[volume_page_index], "/XYZ", 56.69, 841.89, None]

    def build(self, node, parent_ref):
        """node: {title, dest(list), open(bool), kids[list]} -> (ref, visible, total)"""
        ref = self.alloc()
        kids = node.get("kids", [])
        kid_refs, visible, total = [], 0, 0
        for kid in kids:
            kref, kvis, ktot = self.build(kid, ref)
            kid_refs.append(kref)
            visible += kvis
            total += ktot
        value = {"/Title": "u:" + node["title"], "/Parent": parent_ref,
                 "/Dest": node["dest"]}
        if kid_refs:
            value["/First"] = kid_refs[0]
            value["/Last"] = kid_refs[-1]
            value["/Count"] = visible if node.get("open") else -total
        self.objects[ref] = value
        for i, kref in enumerate(kid_refs):
            if i > 0:
                self.objects[kref]["/Prev"] = kid_refs[i - 1]
            if i < len(kid_refs) - 1:
                self.objects[kref]["/Next"] = kid_refs[i + 1]
        own_visible = 1 + (visible if node.get("open") else 0)
        return ref, own_visible, 1 + total


def source_outline(part_path, offset, builder):
    """Convert a part's qpdf outline JSON to builder nodes at page offset."""
    def conv(entry):
        pos = entry.get("destpageposfrom1")
        idx = offset + (pos - 1 if pos else 0)
        return {"title": entry["title"],
                "dest": builder.dest(idx, entry.get("dest")),
                "open": bool(entry.get("open")),
                "kids": [conv(k) for k in entry.get("kids", [])]}
    return [conv(e) for e in qpdf_json(part_path, ["outlines"])["outlines"]]


# PDF/A extension-schema declarations for the xmpMM and pdf properties used
# below (same declarations Typst writes into each part's XMP packet).
EXT_SCHEMAS = (
    '<pdfaExtension:schemas><rdf:Bag>'
    '<rdf:li rdf:parseType="Resource"><pdfaSchema:schema>XMP Media Management schema</pdfaSchema:schema>'
    '<pdfaSchema:namespaceURI>http://ns.adobe.com/xap/1.0/mm/</pdfaSchema:namespaceURI>'
    '<pdfaSchema:prefix>xmpMM</pdfaSchema:prefix><pdfaSchema:property><rdf:Seq>'
    '<rdf:li rdf:parseType="Resource"><pdfaProperty:category>internal</pdfaProperty:category>'
    '<pdfaProperty:description>UUID based identifier for specific incarnation of a document</pdfaProperty:description>'
    '<pdfaProperty:name>InstanceID</pdfaProperty:name><pdfaProperty:valueType>Text</pdfaProperty:valueType></rdf:li>'
    '<rdf:li rdf:parseType="Resource"><pdfaProperty:category>internal</pdfaProperty:category>'
    '<pdfaProperty:description>UUID based identifier for a document</pdfaProperty:description>'
    '<pdfaProperty:name>DocumentID</pdfaProperty:name><pdfaProperty:valueType>Text</pdfaProperty:valueType></rdf:li>'
    '</rdf:Seq></pdfaSchema:property></rdf:li>'
    '<rdf:li rdf:parseType="Resource"><pdfaSchema:schema>Adobe PDF schema</pdfaSchema:schema>'
    '<pdfaSchema:namespaceURI>http://ns.adobe.com/pdf/1.3/</pdfaSchema:namespaceURI>'
    '<pdfaSchema:prefix>pdf</pdfaSchema:prefix><pdfaSchema:property><rdf:Seq>'
    '<rdf:li rdf:parseType="Resource"><pdfaProperty:category>external</pdfaProperty:category>'
    '<pdfaProperty:description>Keywords associated with the document</pdfaProperty:description>'
    '<pdfaProperty:name>Keywords</pdfaProperty:name><pdfaProperty:valueType>Text</pdfaProperty:valueType></rdf:li>'
    '<rdf:li rdf:parseType="Resource"><pdfaProperty:category>internal</pdfaProperty:category>'
    '<pdfaProperty:description>Version of the PDF specification to which the document conforms</pdfaProperty:description>'
    '<pdfaProperty:name>PDFVersion</pdfaProperty:name><pdfaProperty:valueType>Text</pdfaProperty:valueType></rdf:li>'
    '<rdf:li rdf:parseType="Resource"><pdfaProperty:category>internal</pdfaProperty:category>'
    '<pdfaProperty:description>Name of the application that created the PDF document</pdfaProperty:description>'
    '<pdfaProperty:name>Producer</pdfaProperty:name><pdfaProperty:valueType>Text</pdfaProperty:valueType></rdf:li>'
    '</rdf:Seq></pdfaSchema:property></rdf:li>'
    '</rdf:Bag></pdfaExtension:schemas>'
)


def xmp_packet(now_iso, npages, doc_id, inst_id):
    e = escape
    return (
        '<?xpacket begin="\ufeff" id="W5M0MpCehiHzreSzNTczkc9d"?>'
        '<x:xmpmeta xmlns:x="adobe:ns:meta/" x:xmptk="xmp-writer">'
        '<rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">'
        '<rdf:Description rdf:about=""'
        ' xmlns:dc="http://purl.org/dc/elements/1.1/"'
        ' xmlns:xmp="http://ns.adobe.com/xap/1.0/"'
        ' xmlns:xmpMM="http://ns.adobe.com/xap/1.0/mm/"'
        ' xmlns:xmpTPg="http://ns.adobe.com/xap/1.0/t/pg/"'
        ' xmlns:pdf="http://ns.adobe.com/pdf/1.3/"'
        ' xmlns:pdfaid="http://www.aiim.org/pdfa/ns/id/"'
        ' xmlns:pdfaExtension="http://www.aiim.org/pdfa/ns/extension/"'
        ' xmlns:pdfaSchema="http://www.aiim.org/pdfa/ns/schema#"'
        ' xmlns:pdfaProperty="http://www.aiim.org/pdfa/ns/property#">'
        f'<dc:title><rdf:Alt><rdf:li xml:lang="x-default">{e(TITLE)}</rdf:li>'
        f'<rdf:li xml:lang="zh">{e(TITLE_ZH)}</rdf:li></rdf:Alt></dc:title>'
        f'<dc:creator><rdf:Seq><rdf:li>{e(AUTHOR)}</rdf:li></rdf:Seq></dc:creator>'
        f'<dc:description><rdf:Alt><rdf:li xml:lang="x-default">{e(SUBJECT)}</rdf:li></rdf:Alt></dc:description>'
        '<dc:language><rdf:Bag><rdf:li>en</rdf:li><rdf:li>zh</rdf:li></rdf:Bag></dc:language>'
        '<dc:format>application/pdf</dc:format>'
        f'<xmp:CreatorTool>{e(CREATOR)}</xmp:CreatorTool>'
        f'<xmp:CreateDate>{now_iso}</xmp:CreateDate>'
        f'<xmp:ModifyDate>{now_iso}</xmp:ModifyDate>'
        f'<xmp:MetadataDate>{now_iso}</xmp:MetadataDate>'
        f'<pdf:Keywords>{e(KEYWORDS)}</pdf:Keywords>'
        f'<pdf:Producer>{e(CREATOR)}</pdf:Producer>'
        '<pdf:PDFVersion>1.7</pdf:PDFVersion>'
        f'<xmpMM:DocumentID>{doc_id}</xmpMM:DocumentID>'
        f'<xmpMM:InstanceID>{inst_id}</xmpMM:InstanceID>'
        '<xmpMM:RenditionClass>proof</xmpMM:RenditionClass>'
        f'<xmpTPg:NPages>{npages}</xmpTPg:NPages>'
        + EXT_SCHEMAS +
        '<pdfaid:part>3</pdfaid:part><pdfaid:conformance>B</pdfaid:conformance>'
        '</rdf:Description></rdf:RDF></x:xmpmeta><?xpacket end="r"?>'
    ).encode("utf-8")


def main():
    check = "--check" in sys.argv
    part_paths = [STD / f"WEIF-10003-{n}.pdf" for n, _, _ in PARTS]
    for p in part_paths + [FRONT_TYP]:
        if not p.exists():
            sys.exit(f"missing input: {p}")
    counts = [page_count(p) for p in part_paths]

    with tempfile.TemporaryDirectory(dir=STD, prefix=".circ-build-") as td:
        td = Path(td)
        front = td / "front.pdf"
        run([TYPST, "compile", "--pdf-standard", "a-3b", FRONT_TYP, front])
        front_pages = page_count(front)
        if front_pages != 3:
            sys.exit(f"front matter must be 3 pages, got {front_pages} "
                     "(contents table page ranges assume 3)")
        offsets, acc = [], front_pages
        for c in counts:
            offsets.append(acc)
            acc += c
        total = acc

        merged = td / "merged.pdf"
        pages_args = [".", f"1-{front_pages}"]
        for p, c in zip(part_paths, counts):
            pages_args += [str(p), f"1-{c}"]
        run([QPDF, "--newline-before-endstream", "--deterministic-id",
             front, "--pages", *pages_args, "--", merged])

        merged_pages = qpdf_json(merged, ["pages"])["pages"]
        assert len(merged_pages) == total, (len(merged_pages), total)
        page_objects = [p["object"] for p in merged_pages]
        objs = qpdf_json(merged, ["qpdf"])["qpdf"]
        max_id = objs[0]["maxobjectid"]
        trailer = objs[1]["trailer"]["value"]
        root_ref, info_ref = trailer["/Root"], trailer["/Info"]
        catalog = dict(objs[1][f"obj:{root_ref}"]["value"])
        metadata_ref = catalog["/Metadata"]

        builder = OutlineBuilder(max_id + 100, page_objects)
        root_outline_ref = builder.alloc()
        top = [{
            "title": OUTLINE_FRONT,
            "dest": builder.dest(0), "open": False,
            "kids": [
                {"title": "Contents of this volume 本卷目录",
                 "dest": builder.dest(1), "open": False, "kids": []},
                {"title": OUTLINE_NOTE,
                 "dest": builder.dest(2), "open": False, "kids": []},
            ],
        }]
        for (n, en, zh), p, off in zip(PARTS, part_paths, offsets):
            top.append({
                "title": f"WEIF 10003-{n} — {en} {zh}",
                "dest": builder.dest(off), "open": False,
                "kids": source_outline(p, off, builder),
            })
        top_refs, visible = [], 0
        for node in top:
            ref, vis, _ = builder.build(node, root_outline_ref)
            top_refs.append(ref)
            visible += vis
        for i, ref in enumerate(top_refs):
            if i > 0:
                builder.objects[ref]["/Prev"] = top_refs[i - 1]
            if i < len(top_refs) - 1:
                builder.objects[ref]["/Next"] = top_refs[i + 1]

        now = datetime.now(timezone.utc)
        now_iso = now.strftime("%Y-%m-%dT%H:%M:%S+00:00")
        now_pdf = now.strftime("D:%Y%m%d%H%M%SZ")
        xmp = xmp_packet(now_iso, total,
                         f"urn:uuid:{uuid.uuid4()}", f"urn:uuid:{uuid.uuid4()}")

        catalog.pop("/StructTreeRoot", None)
        catalog.pop("/MarkInfo", None)
        catalog["/Outlines"] = root_outline_ref
        catalog["/PageMode"] = "/UseOutlines"
        catalog["/ViewerPreferences"] = {"/Direction": "/L2R",
                                         "/DisplayDocTitle": True}
        nums = [0, {"/S": "/r", "/St": 1}]
        for (n, _, _), off in zip(PARTS, offsets):
            nums += [off, {"/S": "/D", "/P": f"u:{n}-", "/St": 1}]
        catalog["/PageLabels"] = {"/Nums": nums}

        update_objects = {
            f"obj:{root_ref}": {"value": catalog},
            f"obj:{info_ref}": {"value": {
                "/Title": "u:" + TITLE, "/Author": "u:" + AUTHOR,
                "/Subject": "u:" + SUBJECT, "/Keywords": "u:" + KEYWORDS,
                "/Creator": "u:" + CREATOR, "/Producer": "u:" + CREATOR,
                "/CreationDate": "u:" + now_pdf, "/ModDate": "u:" + now_pdf,
            }},
            f"obj:{metadata_ref}": {"stream": {
                "dict": {"/Type": "/Metadata", "/Subtype": "/XML"},
                "data": base64.b64encode(xmp).decode(),
            }},
            f"obj:{root_outline_ref}": {"value": {
                "/Type": "/Outlines", "/First": top_refs[0],
                "/Last": top_refs[-1], "/Count": visible,
            }},
        }
        for ref, value in builder.objects.items():
            update_objects[f"obj:{ref}"] = {"value": value}
        # Strip structure-parent keys left on pages/annotations now that
        # the structure tree is removed (see module docstring).
        for key, obj in objs[1].items():
            if not key.startswith("obj:") or key in update_objects:
                continue
            val = obj.get("value")
            if isinstance(val, dict) and ("/StructParent" in val
                                          or "/StructParents" in val):
                cleaned = {k: v for k, v in val.items()
                           if k not in ("/StructParent", "/StructParents")}
                update_objects[key] = {"value": cleaned}
        upd = td / "update.json"
        upd.write_text(json.dumps(
            {"version": 2, "qpdf": [{"jsonversion": 2}, update_objects]},
            ensure_ascii=False))
        run([QPDF, "--newline-before-endstream", "--deterministic-id",
             f"--update-from-json={upd}", merged, OUT])

    data = OUT.read_bytes()
    print(f"{OUT.name}: {total} pages "
          f"(front {front_pages} + " + " + ".join(map(str, counts)) + "), "
          f"{len(data)} bytes, sha256 {hashlib.sha256(data).hexdigest()}")
    if check:
        r = subprocess.run([str(PDFA), "check", str(OUT), "-f", "3b"],
                           capture_output=True, text=True, timeout=600)
        print(r.stdout.strip() or r.stderr.strip())
        if "PASS" not in r.stdout:
            sys.exit("veraPDF PDF/A-3b check did not PASS")


if __name__ == "__main__":
    main()
