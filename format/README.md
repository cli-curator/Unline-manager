# UOTX / WEIF 10003-1(1.1) 立项原型

**UOTX** = Universal Open Typesetting eXtension / Xsolution (`.uotx`)
**WEIF** = WebAssembly Engine Interface Framework, 10003-1(1.1)

## 五层架构
1. **容器与物理底座层**：16B 魔数头 `UOTX + WEIF 10003-1(1.1)` + OPC/ZIP 载荷（普通 zip 工具仍可开）；`mimetype` 首条 stored、`[Content_Types].xml`、`_rels/.rels` 关系路由、XPS/PDF 外壳只作导入导出桥不进核心。
2. **沙盒运行时层**：Go 宿主 + wazero，`engine/core.wasm` 零 import = 零权限，内存/燃料上限由宿主定。
3. **核心排版与渲染机芯层**：Zig→wasm32-freestanding 机芯（塑形归属二选一：宿主 go-text 塑形喂 glyph run，或机芯自塑形；禁止双头塑形分叉）；宿主 canvas 只作隔离导出器。
4. **数据结构与几何守卫层**：FlatBuffers `document.fb`（file_identifier `UOTX`，定点 1/100mm 无浮点）；guard 突出一角就报错；rtree 宿主命中测试可选 vendor。
5. **外部历史资产吸收层**（不进运行时）：XPS+XLS+XSL-FO 三重融合导入器、xls/mscfb/poi/fop 只作导入与测试样张。

## 三重融合
XPS FixedPage Glyphs（1/96"→1/100mm）+ XLS BIFF 网格（extrame/xls）+ XSL-FO fo:block 流
→ 同一 FlatBuffers Document IR → 同一 guard → 同一 `.uotx` 容器。

## 用法 (Linux x64)
```sh
bin/uotx-linux-amd64 create samples/sample.uotx
bin/uotx-linux-amd64 fuse samples/fusion.uotx samples/sample.xps samples/sample.xls samples/sample.fo
bin/uotx-linux-amd64 verify samples/fusion.uotx
```
样品 `sample.xls` 源自 extrame/xls 仓库 Table.xls 测试文件，仅作导入实测。

## Dual parallel sets (not shell/core)
`tools/dual_build.py` builds one file with two complete independent sets side by side:
`[PDF set %PDF-1.7..%%EOF][UOTX set magic+OPC/ZIP]`, shared tail (PDF startxref/%%EOF
in ZIP EOCD comment). Neither embeds the other (no /AF /EmbeddedFiles, no PDF part in
UOTX). Same bytes as `samples/fusion-dual.pdf` and `samples/fusion-dual.uotx`;
triggered renderer decides: PDF software/pdf.js reads PDF set, WEIF viewer scans
magic and reads UOTX set. Verify: `tools/dual_verify.py`, `uotx verify`, veraPDF 2b.
Browser demo: `samples/dual-viewer.html`.

## Head beacon: UOTX magic behind PDF magic
`samples/fusion-head.uotx` (= `fusion-head.pdf`, same bytes) starts
`%PDF-1.7\n%<E2 E3 CF D3><UOTX MAGIC 16B>\n` — our magic sits in the PDF
binary comment line at offset 14, right behind the PDF magic; the payload
MAGIC+OPC/ZIP set follows the PDF set as before. The 4 binary bytes must
come first on that line or PDF/A-2b clause 6.1.2 fails (measured: magic at
offset 8/10 opens in qpdf/Poppler/Ghostscript but veraPDF 2b FAIL;
offset 14 PASS). WEIF scanners: beacon = first MAGIC, payload = MAGIC+PK.
Build/verify: `tools/head_magic_build.py`, `tools/head_magic_verify.py`.
Comparison variant `samples/fusion-head-literal.uotx`: MAGIC literally at
offset 8 after `%PDF-1.7`, PDF/A-2b FAIL.

## Design/typesetting trial (2026-12-27)
`tools/design_build.py` builds a complex A4 page from one shared XPS-coordinate
IR: masthead/title, two columns (body+quote | image+caption+panel), full-width
table (header+zebra), conclusion stat cards, footer — 58 boxes, Chinese subset
fonts, embedded image in both sets. Same dual parallel construction as above;
samples `samples/design-dual.pdf` = `samples/design-dual.uotx` (same bytes),
preview `samples/design-preview.png`. Box gained additive slots style/font_size/
ref (old readers ignore). Verify: `tools/design_verify.py`, `uotx verify`,
veraPDF 2b, pdfa check, qpdf, pdftotext/pdffonts/pdfimages.

## Native repair layer (XPS shortcomings, no PDF borrowing)
`tools/uotx_repair.py build|verify|fill|selftest` adds OPC parts only —
forms (`uotx/forms.xml` + separate values), media (`uotx/media.xml` + `media/*`,
poster/captions mandatory, no autoplay), signature (`_xmlsignatures/sig1.xml`,
Ed25519 over manifest), permissions, archive profile `UOTX/A-1`.
Profiles: A archive (signed, never encrypted) / S sealed (permissions + sealed part).
`document.fb` is never mutated. Samples: `samples/repaired-archive.uotx`,
`samples/repaired-sealed.uotx`. Design: `docs/repair-design.md`.

## PDF set upgraded to PDF/A-3b (2026-12-27)
User ruling: PDF set is the 3 series, not the old 2 series.
`samples/fusion-head-3b.pdf` = `samples/fusion-head-3b.uotx` (same bytes,
18108 B): same dual parallel sets and head beacon (MAGIC at offset 14),
PDF set identification now `pdfaid:part=3, conformance=B`.
PDF/A-3 allows embedded files; we do not use that (no /AF, no
/EmbeddedFiles, sets stay parallel). Build: `tools/pdfa3_head_build.py`
(`dual_build.build_pdf(pdfa_part=3)`; default remains 2 so the 2b
comparison samples rebuild unchanged). Verify:
`tools/pdfa3_head_verify.py` 16/16, veraPDF `-f 3b` PASS (also auto
flavour and `.uotx` name), pdfa check PASS 3b, qpdf zero warnings,
pdftotext 28/28 boxes, `uotx verify` PASS. Negative controls: old 2b
sample FAILs the 3b profile, new sample FAILs the 2b profile.
Note: `design-dual.*` PDF set is still 2b, not yet upgraded.

## Dual-set lightweighting (2026-12-27)
`tools/light_build.py`: each set cut, shared resources stored once.
PDF set: font subset hinting dropped (flate 9008->~3.5k), compact XMP,
design hero image FlateDecode+PNG-Up predictor (14864->8173; JPEG was
bigger on synthetic graphics). UOTX set: deflate-9 entries (mimetype
stored), fallback SVG dropped (regenerable from IR), design hero.png
dropped -> manifest `sharedResources` points at the PDF image stream
(offset/length/sha256). Result: fusion-light dual 11382B vs original
single PDF set 15406B (74%); design-light dual 84769B vs 87754B (97%),
also PDF/A-3b (design upgraded from 2b in passing). Floor: IR+wasm+
manifest ~2-4k, so light dual cannot equal the lightened PDF alone.
Verify: `tools/light_verify.py`, `uotx verify`, veraPDF 3b, pdfa check.
