// WEIF 10003 combined dual-set volume — front matter (cover, contents of the
// volume, circulation note / tribute to PDF). Merged ahead of the PDF sets
// of Parts 1-4 by build_circulation.py. Typography follows the four parts:
// EN serif (Noto Serif, declared Cambria-class substitute), ZH headings
// Noto Sans CJK SC bold, ZH body Noto Serif CJK SC.
#set document(title: "WEIF 10003:2026(E/ZH) WebAssembly Engine Interface Framework — Parts 1–4, Combined dual-set edition",
  author: "WebAssembly Engine Interface Framework (WEIF)")
#set page(paper: "a4", margin: (top: 22mm, bottom: 20mm, left: 20mm, right: 20mm),
  header: context if counter(page).get().first() > 1 [
    #set text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 8pt, weight: "bold", fill: rgb("#123A6D"))
    WEIF 10003:2026(E/ZH) — Combined dual-set edition #h(1fr) #text(weight: "regular", fill: luma(90))[Parts 1–4 in one volume]
    #v(2pt) #line(length: 100%, stroke: 0.6pt + rgb("#123A6D"))],
  footer: context if counter(page).get().first() > 1 {
    set text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 8.5pt, weight: "bold", fill: luma(90))
    align(center)[— #counter(page).display() —] })
#set text(font: ("Noto Serif", "Noto Serif CJK SC"), size: 10.5pt, lang: "en")
#set par(justify: true, leading: 0.75em, spacing: 0.95em, first-line-indent: 0pt)
#show strong: set text(weight: "bold")
#show heading: set text(font: ("Noto Serif", "Noto Sans CJK SC"), fill: rgb("#123A6D"))
#show heading.where(level: 1): it => { v(16pt, weak: true)
  block(below: 8pt)[#text(size: 15pt, weight: "bold")[#it.body]
  #v(3pt) #line(length: 100%, stroke: 0.8pt + rgb("#1B6FA8"))] }
#show heading.where(level: 2): it => { v(12pt, weak: true)
  block(below: 5pt)[#text(size: 12pt, weight: "bold")[#it.body]] }
#show table: set text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 9.5pt)
#show raw: set text(font: ("Liberation Mono", "Noto Sans Mono CJK SC"), size: 9pt, weight: "bold")

// ---- Cover ----
#v(2mm)
#align(center)[#image("icons/final/weif-logo-colour.svg", width: 62mm)]
#v(5mm)
#align(center)[
  #text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 14pt, weight: "bold", stretch: 75%, tracking: 2pt, fill: rgb("#123A6D"))[WEIF 10003:2026(E/ZH)]
  #v(6mm) #line(length: 55%, stroke: 1.4pt + rgb("#123A6D"))
  #v(7mm)
  #text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 24pt, weight: "bold", stretch: 87.5%)[WebAssembly Engine\ Interface Framework]
  #v(5mm) #text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 16pt, weight: "bold")[Parts 1–4 · Combined dual-set edition]
  #v(7mm)
  #text(font: ("Noto Sans CJK SC", "Noto Serif"), size: 19pt, weight: "bold")[WebAssembly 引擎接口框架]
  #v(5mm) #text(font: ("Noto Sans CJK SC", "Noto Serif"), size: 14pt, weight: "bold")[四部合一 · 双套合订本]
  #v(7mm)
  #box(stroke: 1pt + rgb("#123A6D"), inset: 10pt)[
    #text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 11pt, weight: "bold")[INTERNATIONAL STANDARD\ 国际标准]
    #v(3pt) #text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 10pt)[First edition 第一版 · WEIF 10031-1 (1.5) 现行 / 10031-3 (UOTX/X，旧10003-5) · 2026-12-27]]
  #v(6mm)
  #text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 10.5pt, weight: "bold", fill: rgb("#123A6D"))[
    A combined dual-set volume (format 1.5, both branches), in tribute to PDF —\
    the format that carries this standard to every reader.\
    #text(size: 10pt)[致敬 PDF——承载本标准抵达每一位读者的格式。]]
  #v(5mm)
  #text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 9.5pt, fill: luma(70))[
    Part 1 Framework · Part 2 UOTX format · Part 3 UOTP conversion protocol · Part 4 Conformance testing\
    第 1 部 框架 · 第 2 部 UOTX 格式 · 第 3 部 UOTP 转换协议 · 第 4 部 一致性测试]
  #v(6mm)
  #text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 9.5pt, fill: luma(70))[
    English text is normative; Chinese text is an annotated translation （注译）.\
    英文文本为规范性文本；中文文本为注译，如有歧义以英文为准。]
]
#pagebreak()

// ---- Contents of this volume ----
#text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 15pt, weight: "bold", fill: rgb("#123A6D"))[Contents of this volume 本卷目录]
#v(3pt) #line(length: 100%, stroke: 0.8pt + rgb("#1B6FA8")) #v(4mm)

#table(columns: (27mm, 28mm, 1fr, 22mm), inset: 5pt, stroke: 0.4pt + luma(160),
  fill: (x, y) => if y == 0 { rgb("#123A6D") } else if calc.odd(y) { rgb("#EEF3F8") },
  [#text(fill: white, weight: "bold")[Volume page 卷内页]],
  [#text(fill: white, weight: "bold")[Part 部]],
  [#text(fill: white, weight: "bold")[Title 标题]],
  [#text(fill: white, weight: "bold")[Pages 页数]],
  [1], [—], [Cover of this volume 合订封面], [1],
  [2], [—], [Contents of this volume 本卷目录], [1],
  [3], [—], [Combined dual-set note — tribute to PDF 双套合订说明——致敬 PDF], [1],
  [4–32], [WEIF 10003-1], [Part 1: Framework 第 1 部：框架], [29],
  [33–57], [WEIF 10003-2], [Part 2: UOTX format 第 2 部：UOTX 格式], [25],
  [58–88], [WEIF 10003-3], [Part 3: UOTP conversion protocol 第 3 部：UOTP 转换协议], [31],
  [89–113], [WEIF 10003-4], [Part 4: Conformance testing 第 4 部：一致性测试], [25],
)
#v(3mm)
#align(right)[#text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 10pt, weight: "bold")[113 pages in total 全卷共 113 页]]

= Page numbering （申报）

The printed page numbers of the four parts are *retained unchanged*: each
part keeps its own cover, contents and page sequence, and its footer page
number restarts with that part. The three front-matter pages of this volume
precede Part 1. Volume pages in the table above count every page of this
file from the cover, for navigation only; they are not printed on the pages
of the parts. The PDF page labels carry the same declaration: front matter
is labelled with roman numerals and each part with its part number as
prefix (for example `3-12` is page 12 of Part 3). Cite a provision by part
and clause — for example “WEIF 10003-2, 5.3” — not by volume page.
四部的印刷页码*原样保留*：每部保留自己的封面、目录与页序，页脚页码随该部
重新起算。本卷三页前置页位于第 1 部之前。上表卷内页自封面起计全文件每一页，
仅供导航，不印在各部页面上。PDF 页标签作同一申报：前置页用罗马数字，各部以
部号为前缀（例如 `3-12` 即第 3 部第 12 页）。引用条文以部与条款号为准——
例如“WEIF 10003-2, 5.3”——不以卷内页为准。

Bookmarks （书签） mirror the same structure: one entry for the front matter
and one for each part, with the clause outline of each part nested beneath
its part entry. Each part also retains its own contents page.
书签与此结构一致：前置页一条、各部一条，每部的条款大纲嵌套在其部条目之下；
每部亦保留自己的目录页。
#pagebreak()

#set text(size: 9.5pt)
#set par(leading: 0.64em, spacing: 0.75em)
= Combined dual-set note — tribute to PDF 双套合订说明——致敬 PDF

== What this file is

This volume binds WEIF 10003-1, -2, -3 and -4 (2026, format 1.3,
formal designation WEIF 10003-2 (1.3), UOTP/X branch
WEIF 10003-5; format 1.1 is WEIF 10003-1(1.1); 10003 document
series, 12007 compression/encryption series) into one dual-set document (WEIF 10003-1, 3.1):
complete PDF set first (111 pages), complete UOTX set in parallel
beside it, with same-source IR and embedded fonts. It is issued
same-source in both branches (WEIF 10003-1, 5.1): UOTX/X 1.3
(`WEIF-10003-combined-UOTXX-dual.uotx` = retained name
`WEIF-10003-combined-dual.uotx`), carrying the XML element layer,
and UOTX 1.3 (`WEIF-10003-combined-UOTX-dual.uotx`), without it.
PDF set, IR and fonts are identical in both; only the XML layer and
the manifest branch declaration differ — the copy in hand is the
branch its manifest declares. No download is needed to read it.
本卷将 WEIF 10003-1、-2、-3、-4（2026 年版，格式 1.3，正式
编号 WEIF 10003-2 (1.3)，UOTP/X 分支 WEIF 10003-5；
格式 1.1 为 WEIF 10003-1(1.1)；10003 文档系、12007 压缩
加密系）合订为
单一双套文档（WEIF 10003-1，3.1）：完整 PDF 套在前（111 页），
完整 UOTX 套并列其旁，带同源 IR 与内嵌字体。同源双分支发行
（WEIF 10003-1，5.1）：UOTX/X 1.3
（`WEIF-10003-combined-UOTXX-dual.uotx`，同保留名
`WEIF-10003-combined-dual.uotx`）带 XML 元素层，UOTX 1.3
（`WEIF-10003-combined-UOTX-dual.uotx`）不带。两分支 PDF 套、
IR 与字体相同，仅 XML 层与清单分支声明不同，手上这份以其
清单声明为准。阅读本卷无需下载。

The authoritative publication of each part remains its dual-set edition
(`WEIF-10003-N-dual.uotx` / `WEIF-10003-N-dual.pdf`, identical bytes under
both names), in which the PDF set and the UOTX set stand in parallel
arrangement. This combined volume changes no normative text: the pages
of the four parts are reproduced as issued, and in case of any discrepancy
the dual-set edition of the part concerned prevails.
各部的权威出版物仍是其双套版（`WEIF-10003-N-dual.uotx` /
`WEIF-10003-N-dual.pdf`，两名同字节），其中 PDF 套与 UOTX 套并列。本
双套合订本不改变任何规范性文本：四部页面按发布原样收录，如有任何出入，
以该部双套版为准。

== Tribute to PDF

Every document format requires a parser; formats differ not in whether a
parser is needed, but in the installed base of parsers. That sentence, from
the Introduction to Part 1, is the reason this volume exists in this form.
The WEIF dual-set model does not attempt to replace the PDF parser base —
it places a complete PDF set first, interpretable by existing processors,
and a complete UOTX set in parallel arrangement beside it. A standard that
asks to be read owes its readers the format their tools already open.
一切文档格式都需要解析器；格式之间的差别不在是否需要解析器，而在解析器
的预装基数。这句话出自第 1 部引言，也正是本卷以此形态存在的理由。WEIF
双套模型不试图取代 PDF 解析器基数——它将完整的 PDF 套置于前部，可由
既有处理器解释，再将完整的 UOTX 套并列其旁。一部希望被阅读的标准，
欠它的读者一个其工具已经能打开的格式。

This volume is accordingly issued as PDF/A-3b (ISO 19005-3), the archival
subset of PDF 1.7, in the lineage of ISO 32000-2:2020 (PDF 2.0): fonts
embedded, colour characterised by an output intent, metadata carried in
XMP, text extractable, and no dependence on external resources — so that
the file opened today is the file that can still be opened, searched and
quoted decades from now. The WEIF 10003 series is not published by ISO and
claims no affiliation with ISO; ISO 32000 and ISO 19005 are cited here as
the honoured foundations they are.
因此本卷以 PDF/A-3b（ISO 19005-3）发布——PDF 1.7 的档案子集，承
ISO 32000-2:2020（PDF 2.0）一脉：字体内嵌、色彩由输出意图表征、元数据
载于 XMP、文本可提取、不依赖外部资源——使今日打开的文件，数十年后仍能
打开、检索与引用。WEIF 10003 系列并非由 ISO 发布，亦不声称与 ISO 有
任何隶属关系；此处引用 ISO 32000 与 ISO 19005，是向其作为根基致敬。

== Verification

Each part was verified as PDF/A-3b in both its PDF set and its dual-set
edition before binding. This bound volume (PDF set and dual-set bytes) was likewise checked with
veraPDF against the PDF/A-3b profile after binding; the result for the
issued bytes, together with the byte size and SHA-256 digest of this file,
is recorded in `PUBLICATION.md` beside this volume. If the digest of a copy
does not match that record, the copy is not the issued combined dual-set volume.
合订前，每部均已以 PDF/A-3b 检验其 PDF 套与双套版。本合订卷（PDF 套与双套字节）在合订后
亦以 veraPDF 按 PDF/A-3b 档检验；所发布字节的检验结果，连同本文件的
字节数与 SHA-256 摘要，登记于本卷旁的 `PUBLICATION.md`。副本摘要与该
登记不符者，不是所发布的双套合订本。
