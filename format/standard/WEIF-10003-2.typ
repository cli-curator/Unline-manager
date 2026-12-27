
// Typography system (GB + ISO publication conventions, local substitutes declared):
//   EN headings/clause numbers (ISO 32000-2 actual: Cambria-class serif bold):
//     Noto Serif Bold (local sturdy-serif substitute; no Caladea/Cambria locally, declared)
//   EN body (ISO 32000-2 actual: Cambria-class serif): Noto Serif (same substitute, declared)
//   ZH headings/clause numbers (GB 黑体): Noto Sans CJK SC Bold (local 黑体 substitute)
//   ZH body (GB 宋体/仿宋): Noto Serif CJK SC (local 宋体 substitute; no FangSong locally, declared)
//   code: Liberation Mono (Courier metric-compatible)
#set document(title: "WEIF 10003-2:2026(E/ZH) WebAssembly Engine Interface Framework — Part 2: UOTX format",
  author: "WebAssembly Engine Interface Framework (WEIF)")
#set page(paper: "a4", margin: (top: 22mm, bottom: 20mm, left: 20mm, right: 20mm),
  header: context if counter(page).get().first() > 1 [
    #set text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 8pt, weight: "bold", fill: rgb("#123A6D"))
    WEIF 10003-2:2026(E/ZH) #h(1fr) #text(weight: "regular", fill: luma(90))[International Standard — First edition]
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
#show heading.where(level: 3): it => { v(9pt, weak: true)
  block(below: 4pt)[#text(size: 10.5pt, weight: "bold")[#it.body]] }
#show heading.where(level: 4): it => { v(7pt, weak: true)
  block(below: 3pt)[#text(size: 10pt, weight: "bold", style: "italic")[#it.body]] }
#show table: set text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 9pt)
#show raw: set text(font: ("Liberation Mono", "Noto Sans Mono CJK SC"), size: 9pt, weight: "bold")
#set list(marker: text(fill: rgb("#123A6D"), weight: "bold")[•])
#set enum(numbering: "a)")

// ---- Cover ----
#v(2mm)
#align(center)[#image("icons/final/weif-logo-colour.svg", width: 62mm)]
#v(5mm)
#align(center)[
  #text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 14pt, weight: "bold", stretch: 75%, tracking: 2pt, fill: rgb("#123A6D"))[WEIF 10003-2:2026(E/ZH)]
  #v(6mm) #line(length: 55%, stroke: 1.4pt + rgb("#123A6D"))
  #v(10mm)
  #text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 24pt, weight: "bold", stretch: 87.5%)[WebAssembly Engine\ Interface Framework]
  #v(5mm) #text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 16pt, weight: "bold")[Part 2: UOTX format]
  #v(10mm)
  #text(font: ("Noto Sans CJK SC", "Noto Serif"), size: 19pt, weight: "bold")[WebAssembly 引擎接口框架]
  #v(5mm) #text(font: ("Noto Sans CJK SC", "Noto Serif"), size: 14pt, weight: "bold")[第 2 部：UOTX 格式]
  #v(9mm)
  #box(stroke: 1pt + rgb("#123A6D"), inset: 10pt)[
    #text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 11pt, weight: "bold")[INTERNATIONAL STANDARD\ 国际标准]
    #v(3pt) #text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 10pt)[WEIF 1.5 修订版 · WEIF 10031-1 (1.5) 现行 · UOTX/X · 2026-12-27]]
  #v(6mm)
  #text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 9.5pt, fill: luma(70))[
    WEIF 10003 series, Part 2 of 4 — 10003-1 Framework · 10003-3 UOTP conversion protocol · 10003-4 Conformance testing\
    WEIF 10003 系列四部之第 2 部 — 10003-1 框架 · 10003-3 UOTP 转换协议 · 10003-4 一致性测试]
  #v(6mm)
  #text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 9.5pt, fill: luma(70))[
    English text is normative; Chinese text is an annotated translation （注译）.\
    英文文本为规范性文本；中文文本为注译，如有歧义以英文为准。\
    #text(weight: "bold")[shall / should / may = 应 / 宜 / 可]. Notes and examples are informative.]
]
#pagebreak()

// ---- Contents ----
#text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 15pt, weight: "bold", fill: rgb("#123A6D"))[Contents 目录]
#v(3pt) #line(length: 100%, stroke: 0.8pt + rgb("#1B6FA8")) #v(4mm)
#show outline.entry.where(level: 1): set text(font: ("Noto Serif", "Noto Sans CJK SC"), weight: "bold", size: 10.5pt)
#show outline.entry: set text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 10pt)
#outline(title: none, indent: 14pt, depth: 2)
#pagebreak()

= Foreword （资料性）

The WEIF 10003 series defines a document format family built on three established foundations: the Open Packaging Conventions container, the fixed-coordinate page model of XPS, and the PDF document ecosystem. The series is organized in four parts: WEIF 10003-1, Framework; WEIF 10003-2, UOTX format (this part); WEIF 10003-3, UOTP conversion protocol; WEIF 10003-4, Conformance testing. This part specifies the file format itself: the container, the dual-set parallel arrangement and its binding mechanism, the intermediate representation, the two branches of format 1.3 — UOTX 1.3 without an XML element layer and UOTX/X 1.3 with the XML element layer of 7.9 — extension parts, embedded fonts, the text transport envelope, and the structure of conformance levels for files. A format 1.3 file without the XML element layer is UOTX 1.3 and is conforming as such; files predating format 1.3 are unified as format 1.1 (WEIF 10003-1, 5.1).

WEIF 10003 系列定义一个文档格式家族，建立于三项既有基础 之上：开放打包约定容器、XPS 的固定坐标页面模型，以及 PDF 文档生态。本系列分四部：10003-1 框架、10003-2 UOTX 格式（本部）、10003-3 UOTP 转换协议、10003-4 一致性测试。 本部规定文件格式本身：容器、双套并列结构及其绑定机制、 中间表示、格式 1.3 两分支——无 XML 元素层的 UOTX 1.3 与带 7.9 XML 元素层的 UOTX/X 1.3——扩展部件、内嵌 字体、文本传输信封，以及文件一致性等级的结构。缺 XML 元素层的格式 1.3 文件为 UOTX 1.3，作为该分支 一致；格式 1.3 之前的文件统一为格式 1.1 （WEIF 10003-1，5.1）。

= Introduction （资料性）

== 0.1 General

A UOTX document exists in one of two physical forms. In the dual-set form, a complete PDF set and a complete UOTX set occupy disjoint, consecutive byte ranges of one file in parallel arrangement (WEIF 10003-1, 3.4); neither set embeds the other. In the single-set form, the file consists of the UOTX set alone, beginning with the payload magic at byte offset 0. The same container, intermediate representation and extension rules apply to the UOTX set in both forms; the dual-set form adds the binding mechanism of Clause 6.

UOTX 文档有两种物理形态。双套形态中，完整的 PDF 套与完整 的 UOTX 套以并列结构（WEIF 10003-1，3.4）占据同一文件内 互不重叠、彼此相接的字节区间，任一套均不内嵌另一套。 单套形态中，文件仅由 UOTX 套构成，自字节偏移 0 处的载荷 魔数开始。两种形态的 UOTX 套适用相同的容器、中间表示与 扩展规则；双套形态另加第 6 章的绑定机制。

== 0.2 Design basis

The container adopts the discipline of the Open Packaging Conventions (OPC): a ZIP package of named parts, a content-types part, and a relationship graph. The page model adopts fixed coordinates: every box carries an integer rectangle in units of 1/100 mm, with no floating-point values and no flow layout. The consequence is determinism: a conforming parser reading the same bytes derives the same pages, boxes and text, without a layout engine, without script execution, and without network access.

容器采用开放打包约定（OPC）的纪律：具名部件组成的 ZIP 包、内容类型部件与关系图。页面模型采用固定坐标：每个盒 携带以 1/100 mm 为单位的整数矩形，无浮点值、无流式排版。 其结果是确定性：一致性解析器读取相同字节，得出相同的 页面、盒与文本，无需排版引擎、无需脚本执行、无需网络 访问。

== 0.3 Relation to other parts

Framework, terminology, conformance roles and the extension principle are specified in WEIF 10003-1. Conversion modes, conformance-tier selection and the conformance gate are specified in WEIF 10003-3. Test methods and judgement rules are specified in WEIF 10003-4. This part specifies what a conforming file is; it does not specify how a converter shall produce one, beyond the file-level requirements that any producer shall satisfy.

框架、术语、一致性角色与扩展原则见 WEIF 10003-1。转换 模式、一致性等级选择与一致性判定见 WEIF 10003-3。测试 方法与判定规则见 WEIF 10003-4。本部规定何为一致性文件； 除任何生产者均应满足的文件级要求外，不规定转换器应如何 生成文件。

= 1 Scope

== 1.1 General

This part of WEIF 10003 specifies the UOTX file format: the OPC container (Clause 5), the dual-set parallel arrangement and binding mechanism (Clause 6), the intermediate representation (Clause 7), extension parts including embedded fonts (Clause 8), the text transport envelope (Clause 9), and the structure of conformance levels for files (Clause 10).

本部规定 UOTX 文件格式：OPC 容器（第 5 章）、双套并列 结构与绑定机制（第 6 章）、中间表示（第 7 章）、包括 内嵌字体在内的扩展部件（第 8 章）、文本传输信封 （第 9 章），以及文件一致性等级的结构（第 10 章）。

== 1.2 Applicability

This part applies to dual-set documents, single-set UOTX documents and text transport envelopes, and to producers, parsers and viewers in respect of the file structures they write or read.

本部适用于双套文档、单套 UOTX 文档与文本传输信封，以及 生产者、解析器与查看器所写或所读的文件结构。

== 1.3 Exclusions

This part does not specify: (a) the internal structure of the PDF set beyond the binding obligations of Clause 6, which is governed by ISO 32000 and the applicable subset specifications; (b) conversion modes, tier selection or gate procedure (WEIF 10003-3); (c) certificate-chain and timestamping policy for signatures; (d) printing; (e) flow layout, style cascading or script execution, none of which occur in this format.

本部不规定：(a) PDF 套除第 6 章绑定要求以外的内部结构， 其由 ISO 32000 及适用子集规范管辖；(b) 转换模式、等级 选择与一致性判定程序（WEIF 10003-3）；(c) 签章的证书链 与时间戳策略；(d) 打印；(e) 流式排版、样式层叠或脚本 执行——本格式均不含此类机制。

= 2 Normative references

The following documents are referred to in the text in such a way that some or all of their content constitutes requirements of this document. For dated references, only the edition cited applies. For undated references, the latest edition of the referenced document (including any amendments) applies.

下列文件在正文中被引用的方式使其部分或全部内容构成 本文件的要求。注日期的引用，仅所引版本适用；不注日期 的引用，其最新版本（包括修订）适用。

- WEIF 10003-1, _WebAssembly Engine Interface Framework — Part 1: Framework_ (including Clause 3, Terms and definitions).
- ISO 32000-2:2020, _Document management — Portable document format — Part 2: PDF 2.0_.
- ISO 19005-3, _Document management — Electronic document file format for long-term preservation — Part 3_ (PDF/A-3).
- ISO/IEC 29500-2, _Open Packaging Conventions_.
- ECMA-376, _Office Open XML_ (OPC relationships and content types).
- ISO/IEC 21320-1 (ZIP / Open Document container constraints, as applicable to the package layer).
- FIPS 180-4, _Secure Hash Standard_ (SHA-256).
- RFC 4648, _Base16, Base32, and Base64 Data Encodings_.
- RFC 8032, _Edwards-Curve Digital Signature Algorithm_ (Ed25519), for signature parts (8.7).
- The FlatBuffers serialization format, for the intermediate representation part (7.2); the schema in 7.3 to 7.5 is normative, the encoding library is not.
- WebAssembly Core Specification (W3C Recommendation), for the optional core engine part (8.9).
NOTE — Relationship type URIs under #raw("https://weif.example/") are first-edition identifiers. A future edition should register stable URIs; the structure of the relationships does not depend on the host name. 注：#raw("https://weif.example/") 之下的关系类型 URI 为第一版标识。后续版宜登记稳定 URI；关系结构不 依赖主机名。

= 3 Terms and definitions

For the purposes of this document, the terms and definitions given in WEIF 10003-1 Clause 3 apply. In particular: dual-set document (3.1), PDF set (3.2), UOTX set (3.3), parallel arrangement (3.4), binding mechanism (3.5), beacon magic (3.6), payload magic (3.7), shared tail (3.8), shared resource (3.9), intermediate representation (3.10), box (3.11), part (3.28), relationship (3.29), manifest (3.30) and extension part (3.48). A term used in a normative clause of this part and defined in neither WEIF 10003-1 Clause 3 nor this part constitutes a defect in this document.

本文件使用 WEIF 10003-1 第 3 章给出的术语和定义。特别地： 双套文档（3.1）、PDF 套（3.2）、UOTX 套（3.3）、并列 结构（3.4）、绑定机制（3.5）、信标魔数（3.6）、载荷 魔数（3.7）、共享尾部（3.8）、共享资源（3.9）、中间 表示（3.10）、盒（3.11）、部件（3.28）、关系（3.29）、 清单（3.30）与扩展部件（3.48）。本部规范性条款中使用 而未在 WEIF 10003-1 第 3 章或本部定义的术语，构成文件 缺陷。

= 4 Notation and general file model

== 4.1 Byte offsets and magic sequences

Byte offsets are zero-based counts of octets from the beginning of the file; "\@14" denotes byte offset 14. The UOTX magic is the 16-octet sequence #raw("55 4F 54 58 00 01 01 00 57 45 49 46 10 03 00 01") ("UOTX", version fields, "WEIF", framework fields). Occurrence of the character string "UOTX" in document content does not constitute a magic sequence. A magic sequence followed immediately by the ZIP local file header signature #raw("50 4B 03 04") is a payload magic; a magic sequence not so followed is a beacon magic. The magic sequences are identical in format 1.1 and in both branches of format 1.3; the format version is read from the manifest (5.6), never inferred from the magic version fields.

字节偏移为自文件起始的零基字节计数；“\@14”表示字节 偏移 14。UOTX 魔数为 16 字节序列 #raw("55 4F 54 58 00 01 01 00 57 45 49 46 10 03 00 01") （“UOTX”、版本字段、“WEIF”、框架字段）。文档内容中 出现字符串“UOTX”不构成魔数序列。紧随其后为 ZIP 本地 文件头签名 #raw("50 4B 03 04") 的魔数序列为载荷魔数；不如此 跟随者为信标魔数。魔数序列在格式 1.1 与格式 1.3 两分支中相同； 格式版本自清单读取（5.6），不得自魔数版本字段推定。

== 4.2 Coordinates, units and digests

Intermediate-representation coordinates are integers in units of 1/100 mm, origin at the top-left corner of the page, increasing rightward and downward. Font sizes are integers in units of 0.1 pt. Digests are SHA-256 values expressed as 64 lowercase hexadecimal digits; digest comparison is an equality test on the full value, and truncated digests shall not be used for conformance decisions.

中间表示坐标为以 1/100 mm 为单位的整数，原点位于页面 左上角，向右、向下递增。字号为以 0.1 pt 为单位的整数。 摘要为 SHA-256 值，以 64 位小写十六进制数字表示；摘要 比较为全值相等测试，一致性判定不得使用截断摘要。

== 4.3 File classes

A conforming file belongs to exactly one declared class: (a) dual-set document; (b) single-set UOTX document; (c) text transport envelope (Clause 9). The class shall be declared in the manifest where a manifest is present, and shall be determinable from content: file-name suffix is not determinative, and processors should determine class by content (WEIF 10003-1, 7.2).

一致性文件恰属一个声明类别：(a) 双套文档；(b) 单套 UOTX 文档；(c) 文本传输信封（第 9 章）。有清单时类别 应在清单中声明，并应可由内容判定：文件名后缀不具决定 性，处理器宜按内容判定类别（WEIF 10003-1，7.2）。

== 4.4 Identification

The media type of the UOTX set is #raw("application/vnd.weif.uotx"), declared by the mimetype part (5.3). A dual-set document may be named with either the #raw(".uotx") or the #raw(".pdf") suffix; the byte sequence is identical under both names. Processors shall not reject a document solely because its suffix does not match the set they interpret.

UOTX 套的媒体类型为 #raw("application/vnd.weif.uotx")，由媒体 类型部件（5.3）声明。双套文档可冠以 #raw(".uotx") 或 #raw(".pdf") 任一后缀；两种命名下字节序列相同。处理器不得仅因后缀 与其所解释之套不符而拒绝文档。

= 5 Container: the OPC package

== 5.1 General

The UOTX set consists of the payload magic followed by an OPC package: a ZIP archive whose entries are parts (WEIF 10003-1, 3.28), accompanied by a content-types part and a relationship graph. Ordinary ZIP tools can list and extract the package; such extraction is not a conformance claim, and a conforming parser shall additionally apply the checks of 5.7.

UOTX 套由载荷魔数及其后的 OPC 包构成：以部件 （WEIF 10003-1，3.28）为条目的 ZIP 归档，附内容类型 部件与关系图。普通 ZIP 工具可列出并提取该包；此类提取 不构成一致性声明，一致性解析器还应执行 5.7 的检查。

== 5.2 Package structure

A conforming package shall contain, at minimum, the parts in Table 1. Part names are case-sensitive, use #raw("/") as separator, and shall not contain #raw("..") segments, leading #raw("/"), or empty segments. A part not listed in Table 1 is either an extension part (Clause 8) or an unknown part; unknown parts shall be ignored by processors that do not recognize them, and shall not cause rejection of the document.

一致性包应至少包含表 1 的部件。部件名大小写敏感，以 #raw("/") 为分隔符，不得包含 #raw("..") 段、前导 #raw("/") 或空段。表 1 未列出的部件为扩展部件（第 8 章）或未知部件；不识别 未知部件的处理器应忽略之，且不得因此拒绝文档。

#table(columns: 3, inset: 5pt, stroke: 0.4pt + luma(160), fill: (x, y) => if y == 0 { rgb("#123A6D") } else if calc.odd(y) { rgb("#EEF3F8") },
  [#text(fill: white, weight: "bold")[Part]],
  [#text(fill: white, weight: "bold")[Required]],
  [#text(fill: white, weight: "bold")[Content]],
  [#raw("mimetype")],
  [shall],
  [media type declaration (5.3)],
  [#raw("[Content_Types].xml")],
  [shall],
  [content type of every part (5.4)],
  [#raw("_rels/.rels")],
  [shall],
  [package relationships (5.5)],
  [#raw("META-INF/manifest.json")],
  [shall],
  [manifest (5.6)],
  [#raw("uotx/document.fb")],
  [shall],
  [intermediate representation (Clause 7)],
  [#raw("uotx/document.json")],
  [may],
  [JSON transcription of the IR (7.7)],
  [#raw("uotx/document.xml")],
  [shall in UOTX/X 1.3; absent in UOTX 1.3 and in 1.1],
  [XML element layer, document elements (7.9)],
  [#raw("uotx/PublicRes.xml")],
  [shall in UOTX/X 1.3; absent in UOTX 1.3 and in 1.1],
  [XML element layer, public resources (7.9)],
  [#raw("uotx/_rels/document.fb.rels")],
  [should],
  [IR-part relationships, incl. fonts (8.4)],
)

Table 1 — Minimum package parts. 表 1 — 包的最小部件集。

== 5.3 Mimetype part

The first entry of the ZIP archive shall be #raw("mimetype"), stored without compression, whose content is exactly the media type string of 4.4 without trailing newline. A parser should verify position, storage method and content, and shall report deviation as a structural defect; deviation alone does not invalidate the intermediate representation.

ZIP 归档的第一个条目应为 #raw("mimetype")，以不压缩方式存储， 内容恰为 4.4 的媒体类型字符串且无尾随换行。解析器宜 核验其位置、存储方式与内容，偏差应报告为结构缺陷； 仅此偏差不使中间表示失效。

== 5.4 Content types

#raw("[Content_Types].xml") shall declare a content type for every part in the package, by extension default or by explicit override, in accordance with ISO/IEC 29500-2. The content types defined by this part are registered in Annex A. A part whose content type is undeclared constitutes a structural defect.

#raw("[Content_Types].xml") 应按 ISO/IEC 29500-2，以扩展名默认 或显式覆盖方式，为包内每个部件声明内容类型。本部定义 的内容类型登记于附录 A。内容类型未声明的部件构成结构 缺陷。

== 5.5 Relationships

Relationships are recorded in #raw(".rels") parts in accordance with ISO/IEC 29500-2: each relationship has an identifier unique within its #raw(".rels") part, a type URI, and a target part name relative to the source part. The package relationships #raw("_rels/.rels") shall contain exactly one relationship of type #raw("https://weif.example/ir") targeting #raw("uotx/document.fb"). Relationships to the XML element parts (7.9), font parts (8.4) and extension parts (Clause 8) shall be declared in the package relationships and, where the capability is bound to the document content, additionally in #raw("uotx/_rels/document.fb.rels"). A relationship whose target does not exist constitutes a structural defect. External targets (absolute URIs) shall not occur in a conforming package: the document is self-contained.

关系按 ISO/IEC 29500-2 记录于 #raw(".rels") 部件：每条关系有在 其 #raw(".rels") 部件内唯一的标识符、类型 URI，以及相对于源 部件的目标部件名。包关系 #raw("_rels/.rels") 应恰包含一条类型 为 #raw("https://weif.example/ir")、目标为 #raw("uotx/document.fb") 的关系。指向 XML 元素部件（7.9）、字体部件（8.4）与扩展部件 （第 8 章）的关系应在包关系中声明；能力与文档内容绑定时，还应在 #raw("uotx/_rels/document.fb.rels") 中声明。目标不存在的关系 构成结构缺陷。一致性包不得出现外部目标（绝对 URI）： 文档是自包含的。

== 5.6 Manifest

The manifest #raw("META-INF/manifest.json") is a UTF-8 JSON object. It shall declare: the format and its formal designation (#raw("weif"): #raw("\"10003-2 (1.3)\"") in both branches of format 1.3; #raw("\"10003-1(1.1)\"") on format 1.1 files); the format version (#raw("formatVersion"), #raw("\"1.3\"") for current files; absence designates format 1.1, WEIF 10003-1, 5.1) and, for format 1.3, its branch: #raw("branch: \"UOTX\"") with #raw("xmlElements: false") and no XML element parts, or #raw("branch: \"UOTX/X\"") with #raw("xmlElements: true") and #raw("xmlReference") and #raw("xmlPublicRes") naming the XML element parts (7.9), the declaration agreeing with the parts present (WEIF 10003-1, 5.2); the document class (4.3); the declared conformance tier and conversion mode where applicable; the digest of the intermediate representation part; and the inventory of parts with the digest of each part. It should declare shared-resource references (6.6), embedded-font registration (8.4.4), beacon presence or declared absence (6.3), and the profile claimed (10.3). The manifest field schema is specified in Annex B. Package integrity is verified against the manifest: a part whose digest does not match its manifest entry shall be reported as an error, not silently accepted.

清单 #raw("META-INF/manifest.json") 为 UTF-8 JSON 对象。应声明： 格式及其正式编号（#raw("weif")：格式 1.3 两分支均为 #raw("\"10003-2 (1.3)\"")，格式 1.1 文件为 #raw("\"10003-1(1.1)\"")）；格式版本（#raw("formatVersion")，现行文件为 #raw("\"1.3\"")；缺席即标识格式 1.1，见 WEIF 10003-1，5.1）， 格式 1.3 还应声明其分支：#raw("branch: \"UOTX\"") 配 #raw("xmlElements: false") 且无 XML 元素部件，或 #raw("branch: \"UOTX/X\"") 配 #raw("xmlElements: true") 及指名 XML 元素部件的 #raw("xmlReference") 与 #raw("xmlPublicRes")（7.9）， 声明与实际部件相符（WEIF 10003-1，5.2）；文档 类别（4.3）；适用时所声明的一致性 等级与转换模式；中间表示部件的摘要；以及部件清单与 每个部件的摘要。宜声明共享资源引用（6.6）、内嵌字体 登记（8.4.4）、信标存在或声明缺席（6.3），以及所声称 的类别（10.3）。清单字段结构见附录 B。包完整性按清单 核验：摘要与清单条目不符的部件应报告为错误，不得静默 接受。

== 5.7 Package checks and deterministic packaging

A conforming parser shall verify, and report distinctly: (a) payload magic present and followed by the ZIP signature; (b) mimetype part position, storage and content; (c) every part declared in #raw("[Content_Types].xml"); (d) every relationship target present; (e) part digests against the manifest; (f) the intermediate representation decodable under Clause 7; and, for a file declaring UOTX/X 1.3, (g) both XML element parts present, well-formed, digest-verified, and same-source with the intermediate representation under 7.9; and (h) the branch declaration (#raw("branch"), #raw("xmlElements")) agrees with the parts present under WEIF 10003-1, 5.2. A file declaring UOTX/X 1.3 without both XML element parts is non-conforming. A file declaring UOTX 1.3, and a format 1.1 file, shall not be rejected for the absence of the XML element parts: that absence is conforming in the UOTX branch and in format 1.1. A producer claiming the archive profile (10.3) shall additionally package deterministically: entries in a defined order with #raw("mimetype") first, fixed timestamps, and no archive comment other than the shared tail where present (6.5).

一致性解析器应核验并分别报告：(a) 载荷魔数存在且其后 为 ZIP 签名；(b) 媒体类型部件的位置、存储与内容； (c) 每个部件均在 #raw("[Content_Types].xml") 中声明；(d) 每条 关系的目标存在；(e) 部件摘要与清单相符；(f) 中间表示 可按第 7 章解码；声明 UOTX/X 1.3 的文件还应核验 (g) 两件 XML 元素部件均存在、格式良好、摘要核验通过，且 依 7.9 与中间表示同源；并核验 (h) 分支声明 （#raw("branch")、#raw("xmlElements")）与实际部件相符 （WEIF 10003-1，5.2）。声明 UOTX/X 1.3 而缺任一 XML 元素部件者为不一致。声明 UOTX 1.3 的文件与格式 1.1 文件，不得因 XML 元素部件缺席被拒绝：该缺席在 UOTX 分支与格式 1.1 中均为一致。声称档案类别（10.3）的生产者还应确定 性打包：条目按既定顺序且 #raw("mimetype") 居首、时间戳固定， 除共享尾部（6.5）外无归档注释。

== 5.8 Compression

Parts other than #raw("mimetype") may be stored or deflated. Compression choice does not affect conformance. A producer should deflate text and XML parts; already-compressed media and font parts may be stored. Encryption of the ZIP layer itself shall not be used; confidentiality, where required, is provided by sealed parts (8.8), so that package structure remains inspectable.

#raw("mimetype") 以外的部件可存储或压缩。压缩选择不影响 一致性。生产者宜压缩文本与 XML 部件；已压缩的媒体与 字体部件可存储。不得使用 ZIP 层本身的加密；需要保密 时由封存部件（8.8）提供，使包结构保持可检查。

= 6 Dual-set parallel arrangement and binding mechanism

== 6.1 General

In a dual-set document the byte sequence is, in order: the PDF set, complete from offset 0; the payload magic; the OPC package of the UOTX set; and the shared tail (6.5) terminating the file. The two sets occupy disjoint, consecutive byte ranges. Neither set is contained in, attached to, or referenced as an embedded file by the other: the PDF set shall not carry the UOTX set in #raw("/EmbeddedFiles") or #raw("/AF"), and the UOTX set shall not contain the PDF set as a part. Parallel arrangement is the defining structure; embedding in either direction produces a non-conforming file, even where the applicable PDF subset specification would permit embedded files.

双套文档的字节序列依次为：自偏移 0 起完整的 PDF 套； 载荷魔数；UOTX 套的 OPC 包；以及终止文件的共享尾部 （6.5）。两套占据互不重叠、彼此相接的字节区间。任一套 均不被另一套包含、附加或作为嵌入文件引用：PDF 套不得 在 #raw("/EmbeddedFiles") 或 #raw("/AF") 中携带 UOTX 套，UOTX 套 不得将 PDF 套作为部件包含。并列结构是定义性结构； 任一方向的内嵌均产生不一致文件，即使适用 PDF 子集规范 本会允许嵌入文件。

== 6.2 Trigger rule

A PDF processor interprets the PDF set from offset 0 and ignores the UOTX set. A WEIF processor scans the full byte sequence for the payload magic — magic immediately followed by #raw("50 4B 03 04") — and interprets the UOTX set beginning there. Scanning a fixed prefix only is non-conforming: the PDF set has no fixed length. Where more than one payload magic candidate occurs, the processor shall select the candidate whose package passes the checks of 5.7 and whose manifest digest alignment (6.7) holds; if none does, the document shall be reported as structurally defective, not guessed at.

PDF 处理器自偏移 0 解释 PDF 套并忽略 UOTX 套。WEIF 处理器扫描完整字节序列寻找载荷魔数——紧随其后为 #raw("50 4B 03 04") 的魔数——并解释自该处开始的 UOTX 套。 仅扫描固定前缀为不一致：PDF 套无固定长度。出现多个 载荷魔数候选时，处理器应选择其包通过 5.7 检查且摘要 对齐（6.7）成立的候选；无一成立时，文档应报告为结构 缺陷，不得猜测。

== 6.3 Beacon magic at offset 14

A dual-set document produced by regeneration of both sets shall carry the beacon magic in the PDF header comment line at byte offset 14: bytes 0 to 8 are the PDF header line, byte 9 is #raw("%"), bytes 10 to 13 are the binary marker required by the applicable PDF/A specification (four octets each greater than 127), bytes 14 to 29 are the 16-octet UOTX magic, and byte 30 is a line feed. The binary marker precedes the magic: measured behaviour shows that magic placed before the marker fails the PDF/A header-comment requirement, while the arrangement specified here passes it (Annex C). The beacon serves identification only: it is not followed by the ZIP signature and does not introduce the payload. A document produced in preservation mode, where the source PDF byte sequence is carried unchanged, may lack the beacon; absence shall then be declared in the manifest, and identification rests on the payload magic alone. A parser shall distinguish beacon from payload magic and shall not report a beacon as a second UOTX set.

由两套重新生成而产生的双套文档，应在 PDF 文件头注释行 的字节偏移 14 处携带信标魔数：字节 0 至 8 为 PDF 文件头 行，字节 9 为 #raw("%")，字节 10 至 13 为适用 PDF/A 规范要求 的二进制标记（四个均大于 127 的字节），字节 14 至 29 为 16 字节 UOTX 魔数，字节 30 为换行。二进制标记在魔数 之前：实测表明魔数置于标记之前不满足 PDF/A 文件头注释 要求，而本条规定的排列满足之（附录 C）。信标仅用于 识别：其后无 ZIP 签名，不引入载荷。以原字节保留模式 生成、源 PDF 字节序列原样携带的文档可无信标；此时缺席 应在清单中声明，识别仅依据载荷魔数。解析器应区分信标 与载荷魔数，不得将信标报告为第二个 UOTX 套。

== 6.4 Payload magic

Exactly one payload magic introduces the UOTX set of a dual-set document. In a single-set UOTX document the payload magic occurs at offset 0 and no PDF set is present; a single-set document shall not claim a PDF-set conformance tier. The payload magic is part of the UOTX set for size accounting: the UOTX set byte length includes its 16 magic octets.

恰一个载荷魔数引入双套文档的 UOTX 套。单套 UOTX 文档 中载荷魔数位于偏移 0 且无 PDF 套；单套文档不得声明 PDF 套一致性等级。载荷魔数计入 UOTX 套的体积核算： UOTX 套字节长度包含其 16 个魔数字节。

== 6.5 Shared tail

The file terminates with the ZIP end-of-central-directory record of the UOTX package, whose comment field carries the PDF cross-reference start offset and end-of-file marker, in the form of a #raw("startxref") line, the decimal offset, and #raw("%%EOF"). Thus a PDF processor scanning from the end of file finds a valid cross-reference trailer, and a ZIP reader finds a valid archive comment; both sets are complete within one byte sequence, and the file ends with #raw("%%EOF"). The offset in the shared tail shall equal the offset in the PDF set's own trailer. A producer shall not append any bytes after the end-of-central-directory record.

文件以 UOTX 包的 ZIP 中央目录结束记录终止，其注释字段 以 #raw("startxref") 行、十进制偏移与 #raw("%%EOF") 的形式携带 PDF 交叉引用起始偏移与文件结束标记。于是自文件末尾扫描的 PDF 处理器得到有效的交叉引用尾部，ZIP 读取器得到有效的 归档注释；两套在同一字节序列内各自完整，文件以 #raw("%%EOF") 结束。共享尾部中的偏移应等于 PDF 套自身尾部 中的偏移。生产者不得在中央目录结束记录之后附加任何 字节。

== 6.6 Shared resources

A resource needed by both sets, typically an image stream, should be stored once and referenced from the other set by byte offset, length and SHA-256 digest, recorded in the manifest under #raw("sharedResources"). The stored instance may reside in either set. A processor resolving a shared-resource reference shall verify length and digest before use; on mismatch it shall report an error and shall not substitute another resource. Shared resources are a size-reduction measure (WEIF 10003-1, 3.15); they do not create a dependency that breaks independent interpretability of the PDF set, which remains complete without the UOTX set.

两套共同需要的资源（通常为图像流）宜只存储一份，由 另一套以字节偏移、长度与 SHA-256 摘要引用，并记录于 清单的 #raw("sharedResources") 之下。存储实例可位于任一套。 解析共享资源引用的处理器应在用前核验长度与摘要；不符 时应报告错误，不得以其他资源替代。共享资源是体积缩减 手段（WEIF 10003-1，3.15）；它不产生破坏 PDF 套独立 可解释性的依赖——PDF 套无 UOTX 套仍完整。

== 6.7 Digest alignment of the intermediate representation

The manifest shall record the SHA-256 digest of #raw("uotx/document.fb"). The PDF set should declare the same digest in its metadata. Where both declarations are present, they shall agree; disagreement indicates that the two sets were not generated from one intermediate representation, and a parser shall report the document as branched rather than passing. Editing operates on the single intermediate representation; upon edit both sets shall be regenerated and alignment re-established (WEIF 10003-1, 7.3). Independent editing of one set without regeneration of the other produces a non-conforming file.

清单应记录 #raw("uotx/document.fb") 的 SHA-256 摘要。PDF 套宜 在其元数据中声明同一摘要。两处声明均存在时二者应一致； 不一致表明两套并非由同一中间表示生成，解析器应将文档 报告为分流而非通过。编辑作用于单一中间表示；编辑后 两套应重新生成并重新建立对齐（WEIF 10003-1，7.3）。 独立编辑一套而不重新生成另一套，产生不一致文件。

== 6.8 The binding mechanism as a whole

The binding mechanism (WEIF 10003-1, 3.5) consists of exactly the connections specified in this clause: (a) beacon magic identification (6.3); (b) shared resources stored once and referenced by offset, length and digest (6.6); (c) digest alignment of the intermediate representation (6.7); together with the shared tail (6.5) that makes both sets complete in one byte sequence. No further coupling between the sets is permitted: in particular, neither set shall require the other for its own interpretation, except for shared-resource resolution under 6.6 within the UOTX set.

绑定机制（WEIF 10003-1，3.5）恰由本章规定的连接构成： (a) 信标魔数识别（6.3）；(b) 只存储一份、以偏移、长度 与摘要引用的共享资源（6.6）；(c) 中间表示的摘要对齐 （6.7）；以及使两套在同一字节序列内各自完整的共享尾部 （6.5）。不允许两套之间有进一步耦合：特别地，任一套 的自身解释均不应需要另一套，UOTX 套内按 6.6 解析共享 资源除外。

= 7 Intermediate representation

== 7.1 General

The intermediate representation (IR) is the fixed-coordinate document model from which both sets are generated and against which their mutual consistency is verified by digest. It consists of an ordered sequence of pages; each page consists of an ordered sequence of boxes. Box order is reading and painting order: later boxes paint over earlier boxes. The IR contains no flow layout, no style cascade, no script and no floating-point values.

中间表示（IR）是固定坐标文档模型：两套均由其生成， 二者一致性以摘要核验。IR 由有序页面序列构成；每页由 有序盒序列构成。盒顺序即阅读与绘制顺序：后盒覆盖 前盒。IR 不含流式排版、样式层叠、脚本与浮点值。

== 7.2 Serialization

The IR is serialized as the part #raw("uotx/document.fb") in the FlatBuffers encoding, with file identifier #raw("UOTX"). The schema of 7.3 to 7.5 is normative. Additive fields may be introduced in later versions; a processor that does not recognize an additive field shall ignore it. Removal or redefinition of a defined field requires a new major version of this part (WEIF 10003-1, 5.3).

IR 以 FlatBuffers 编码序列化为部件 #raw("uotx/document.fb")， 文件标识符为 #raw("UOTX")。7.3 至 7.5 的结构为规范性。后续 版本可引入附加字段；不识别附加字段的处理器应忽略之。 删除或重定义既定字段，须本部发布新的主版本 （WEIF 10003-1，5.3）。

== 7.3 Document table

#table(columns: 5, inset: 5pt, stroke: 0.4pt + luma(160), fill: (x, y) => if y == 0 { rgb("#123A6D") } else if calc.odd(y) { rgb("#EEF3F8") },
  [#text(fill: white, weight: "bold")[Field]],
  [#text(fill: white, weight: "bold")[Type]],
  [#text(fill: white, weight: "bold")[Required]],
  [#text(fill: white, weight: "bold")[Default]],
  [#text(fill: white, weight: "bold")[Description]],
  [#raw("magic")],
  [string],
  [shall],
  [—],
  [the string #raw("UOTX")],
  [#raw("version_major")],
  [uint16],
  [shall],
  [1],
  [IR major version],
  [#raw("version_minor")],
  [uint16],
  [shall],
  [1],
  [IR minor version],
  [#raw("title")],
  [string],
  [should],
  [—],
  [document title, UTF-8],
  [#raw("pages")],
  [\[Page\]],
  [shall],
  [—],
  [ordered page sequence, at least one page],
)

Table 2 — Document fields. 表 2 — Document 字段。

== 7.4 Page table

#table(columns: 5, inset: 5pt, stroke: 0.4pt + luma(160), fill: (x, y) => if y == 0 { rgb("#123A6D") } else if calc.odd(y) { rgb("#EEF3F8") },
  [#text(fill: white, weight: "bold")[Field]],
  [#text(fill: white, weight: "bold")[Type]],
  [#text(fill: white, weight: "bold")[Required]],
  [#text(fill: white, weight: "bold")[Default]],
  [#text(fill: white, weight: "bold")[Description]],
  [#raw("width")],
  [int32],
  [shall],
  [—],
  [page width, 1/100 mm (A4: 21000)],
  [#raw("height")],
  [int32],
  [shall],
  [—],
  [page height, 1/100 mm (A4: 29700)],
  [#raw("boxes")],
  [\[Box\]],
  [shall],
  [—],
  [ordered box sequence; may be empty],
)

Table 3 — Page fields. 表 3 — Page 字段。

Page dimensions are declared per page; mixed page sizes within one document are permitted. A processor shall not assume A4 or any other standard size.

页面尺寸逐页声明；同一文档内可混排不同页面尺寸。 处理器不得假定 A4 或任何其他标准尺寸。

== 7.5 Box table

#table(columns: 5, inset: 5pt, stroke: 0.4pt + luma(160), fill: (x, y) => if y == 0 { rgb("#123A6D") } else if calc.odd(y) { rgb("#EEF3F8") },
  [#text(fill: white, weight: "bold")[Field]],
  [#text(fill: white, weight: "bold")[Type]],
  [#text(fill: white, weight: "bold")[Required]],
  [#text(fill: white, weight: "bold")[Default]],
  [#text(fill: white, weight: "bold")[Description]],
  [#raw("id")],
  [uint32],
  [shall],
  [—],
  [box identifier, unique within the document],
  [#raw("x"), #raw("y")],
  [int32],
  [shall],
  [—],
  [top-left corner, 1/100 mm],
  [#raw("w"), #raw("h")],
  [int32],
  [shall],
  [—],
  [width and height, 1/100 mm, both positive],
  [#raw("kind")],
  [uint8],
  [shall],
  [—],
  [0 text, 1 image, 2 vector, 3 table-cell],
  [#raw("text")],
  [string],
  [conditional],
  [—],
  [UTF-8 text; shall be present for kind 0 and 3 where text exists],
  [#raw("style")],
  [uint8],
  [may],
  [0],
  [style class (7.6)],
  [#raw("font_size")],
  [uint16],
  [may],
  [0],
  [font size, 0.1 pt; 0 means unspecified],
  [#raw("ref")],
  [string],
  [conditional],
  [—],
  [part name of the referenced resource; shall be present for kind 1],
)

Table 4 — Box fields. 表 4 — Box 字段。

Box identifiers shall be unique within the document, because form fields (8.5) and other extension parts bind to boxes by identifier. The #raw("ref") field names a part in the package, or a shared resource declared in the manifest (6.6); a #raw("ref") naming neither constitutes a structural defect.

盒标识符应在文档内唯一，因为表单字段（8.5）及其他 扩展部件以标识符绑定盒。#raw("ref") 字段命名包内部件，或 清单中声明的共享资源（6.6）；两者皆不命名的 #raw("ref") 构成结构缺陷。

== 7.6 Kinds and style classes

Box kinds are: 0 text, 1 image, 2 vector, 3 table-cell. A processor encountering an unknown kind value shall skip the box and report it, not reject the document. Style classes are: 0 body, 1 title, 2 kicker, 3 heading, 4 caption, 5 table-header, 6 table-cell, 7 quote, 8 footer, 9 bullet. Style class is a semantic hint for rendering and extraction; geometry and text remain authoritative. A processor shall not reflow text because of style class.

盒种类为：0 文本、1 图像、2 矢量、3 表格单元格。遇到 未知种类值的处理器应跳过该盒并报告，不得拒绝文档。 样式类别为：0 正文、1 标题、2 眉题、3 小标题、4 图注、 5 表头、6 表格单元格、7 引文、8 页脚、9 项目符号。 样式类别是呈现与提取的语义提示；几何与文本仍为权威。 处理器不得因样式类别而重排文本。

== 7.7 Geometry guard and text integrity

A conforming parser shall apply a geometry guard: a box whose rectangle protrudes beyond the page bounds by more than a declared tolerance shall be reported as a defect. The guard reports; it does not clip silently, because silent clipping hides producer error. Text in boxes is the document text: extraction shall return box text in box order, page by page, without inserting text that is not in the IR and without omitting text that is. Where #raw("uotx/document.json") is present, it is a transcription of the IR for inspection; on disagreement, #raw("uotx/document.fb") prevails and the disagreement shall be reported.

一致性解析器应执行几何守卫：矩形超出页面边界超过声明 容差的盒应报告为缺陷。守卫只报告、不静默裁剪，因为 静默裁剪掩盖生产者错误。盒中文本即文档文本：提取应 逐页按盒顺序返回盒文本，不插入 IR 中没有的文本，不 省略 IR 中有的文本。#raw("uotx/document.json") 存在时为供 检查的 IR 转录；不一致时以 #raw("uotx/document.fb") 为准， 且不一致应报告。

== 7.8 Provenance of boxes

Where the IR records the origin of a box (for example the source format of an imported element), the record shall be accurate. Provenance shall not be fabricated: content whose origin is not recorded shall be declared as not recorded (WEIF 10003-1, 3.47). A transcription is not provenance.

IR 记录盒的来源时（例如导入元素的源格式），记录应 准确。来源谱系不得虚构：来源未记录的内容应声明为未 记录（WEIF 10003-1，3.47）。转录不构成来源谱系。

== 7.9 XML element layer (UOTX/X 1.3)

The UOTX/X branch of format 1.3 carries an XML element layer inside the UOTX set, on the XPS fixed-coordinate base: the same pages and boxes that the intermediate representation (7.2) carries in binary form are additionally carried as XML elements, in the manner of the ZIP-plus-XML discipline of OFD, without adopting the OFD format as such and without any rasterization. The UOTX branch of format 1.3 carries no such layer and is conforming without it (WEIF 10003-1, 5.1); this subclause applies to UOTX/X 1.3 only. A UOTX/X 1.3 package shall contain both parts:

+ #raw("uotx/document.xml") — the document elements: a root #raw("Document") element declaring #raw("Format=\"UOTX\"") and #raw("FormatVersion=\"1.3\""), common data naming #raw("PublicRes.xml"), and one #raw("Page") element per page carrying its physical box and a content layer of #raw("TextObject") and #raw("ImageObject") elements. Each object carries a #raw("Boundary") attribute (x, y, width, height) in millimetres at the same fixed coordinates as its box (box units of 1/100 mm divided by 100). A #raw("TextObject") carries its font reference, size, and one #raw("TextCode") child per line holding the line text itself; an #raw("ImageObject") carries a #raw("ResourceID") resolving through the public resources. Table cells, borders and design boxes are carried as their constituent text and design elements at fixed coordinates, never as a rasterized table image.
+ #raw("uotx/PublicRes.xml") — the public resources: a root #raw("Res") element declaring #raw("Format=\"UOTX\"") and #raw("FormatVersion=\"1.3\""), the font resources, and one #raw("MultiMedia") entry per image resource, naming the media part that carries the image bytes. Image bytes themselves remain in their media parts, stored once; the XML layer references them and does not duplicate them.
The XML element layer and the intermediate representation shall be generated from the same source boxes in one act of production (same-source rule). Where the two disagree, the intermediate representation governs rendering and editing, the disagreement shall be reported as a defect, and a producer shall regenerate the XML layer on every save rather than carry a stale layer forward. Where the intermediate representation is absent or undecodable, a parser may recover pages, boxes and text from the XML element layer and shall declare that it has done so. Both XML parts shall be declared in #raw("[Content_Types].xml"), connected by package relationships of types #raw("https://weif.example/xml-document") and #raw("https://weif.example/xml-public-res"), and recorded with digests in the manifest like every other part. Editing a UOTX/X document shall keep the two layers synchronized: an edit that changes boxes changes both, or the producer shall remove the XML element layer completely and re-declare the file as UOTX 1.3 (#raw("branch: \"UOTX\""), #raw("xmlElements: false")); leaving a stale or partial layer under a UOTX/X declaration is non-conforming. Conversely, adding the layer to a UOTX 1.3 file re-declares it as UOTX/X 1.3 in the same act.

格式 1.3 的 UOTX/X 分支在 UOTX 套内、于 XPS 固定坐标 底之上携带 XML 元素层：中间表示（7.2）以二进制携带的 同一批页面与盒，另以 XML 元素携带，取 OFD 的 ZIP 加 XML 纪律之方式，但不采用 OFD 格式本身，且不作任何 光栅化。格式 1.3 的 UOTX 分支不带此层、无此层亦一致 （WEIF 10003-1，5.1）；本条仅适用于 UOTX/X 1.3。 UOTX/X 1.3 包应包含两件部件：(a) #raw("uotx/document.xml")——文档元素： 根元素 #raw("Document") 声明 #raw("Format=\"UOTX\"") 与 #raw("FormatVersion=\"1.3\"")，公共数据指名 #raw("PublicRes.xml")， 每页一个 #raw("Page") 元素，携带其物理框与由 #raw("TextObject") 和 #raw("ImageObject") 元素组成的内容层。每个对象携带 #raw("Boundary") 属性（x、y、宽、高，单位毫米），坐标与 其盒的固定坐标相同（盒单位 1/100 mm 除以 100）。 #raw("TextObject") 携带字体引用、字号，及每行一个持有该行 文本本身的 #raw("TextCode") 子元素；#raw("ImageObject") 携带经 公共资源解析的 #raw("ResourceID")。表格单元格、边框与设计 盒以其构成文本与设计元素按固定坐标携带，绝不作 光栅化表格图像。(b) #raw("uotx/PublicRes.xml")——公共资源： 根元素 #raw("Res") 声明 #raw("Format=\"UOTX\"") 与 #raw("FormatVersion=\"1.3\"")，含字体资源，及每个图像资源 一条 #raw("MultiMedia") 条目，指名携带图像字节的媒体部件。 图像字节本身仍在其媒体部件中、只存储一份；XML 层 引用之而不复制之。

XML 元素层与中间表示应由同一批源盒在一次生产中生成 （同源规则）。二者不一致时，呈现与编辑以中间表示 为准，不一致应报告为缺陷，生产者应在每次保存时重新 生成 XML 层，不得将陈旧层带往前。中间表示缺席或 不可解码时，解析器可自 XML 元素层恢复页面、盒与 文本，并应声明其已如此。两件 XML 部件均应在 #raw("[Content_Types].xml") 中声明，以类型 #raw("https://weif.example/xml-document") 与 #raw("https://weif.example/xml-public-res") 的包关系连接， 并如其他部件一样以摘要记入清单。编辑 UOTX/X 文档应 保持两层同步：改变盒的编辑同时改变两层，否则生产者 应完整移除 XML 元素层并将文件改声明为 UOTX 1.3 （#raw("branch: \"UOTX\"")、#raw("xmlElements: false")）；在 UOTX/X 声明下留下陈旧或部分层为不一致。反之，给 UOTX 1.3 文件加层，应在同一动作中改声明为 UOTX/X 1.3。

= 8 Extension parts

== 8.1 General

Capabilities beyond the base format are introduced as extension parts connected by relationships (WEIF 10003-1, 8.1). Extension shall not modify the intermediate representation: the digest of #raw("uotx/document.fb") is invariant under adding, filling or signing extension parts, except where 8.7.3 declares signature state change. A processor that does not implement an extension capability shall ignore its parts and continue to interpret the base document. Each extension capability below names its parts, its relationship type, and its limits; a limit declared here shall not be represented away by a producer or processor.

基础格式以外的能力以关系连接的扩展部件引入 （WEIF 10003-1，8.1）。扩展不得修改中间表示：除 8.7.3 声明的签章状态变化外，添加、填写或签章扩展部件时 #raw("uotx/document.fb") 的摘要不变。未实现某扩展能力的 处理器应忽略其部件并继续解释基础文档。以下每项扩展 能力指明其部件、关系类型与限度；此处声明的限度不得 被生产者或处理器表述消解。

== 8.2 Fallback rendition

A fallback rendition, typically #raw("fallback/page.svg"), is a pre-rendered rendition of document pages for processors that do not interpret the IR. It may be omitted in size-reduced documents, being regenerable from the IR; it shall be present in the archive profile (10.3). Where present, it shall correspond to the IR of the same document; a stale fallback is a defect.

备用呈现（通常为 #raw("fallback/page.svg")）是供不解释 IR 的 处理器使用的页面预渲染呈现。体积缩减文档可省略之， 因其可由 IR 再生；档案类别（10.3）中应存在。存在时 应与同一文档的 IR 对应；过期的备用呈现为缺陷。

== 8.3 Metadata parts

Document metadata beyond the manifest may be carried in #raw("uotx/metadata.xml") or an equivalent declared part. Metadata shall not contradict the manifest; on contradiction the manifest prevails for package integrity and the contradiction shall be reported. Metadata is not a substitute for the dropped-item declaration or conversion report of WEIF 10003-3.

清单以外的文档元数据可载于 #raw("uotx/metadata.xml") 或等效 声明部件。元数据不得与清单矛盾；矛盾时包完整性以清单 为准，且矛盾应报告。元数据不能替代 WEIF 10003-3 的 未保留项声明或转换报告。

== 8.4 Embedded fonts

=== 8.4.1 General

This subclause expands WEIF 10003-1, 8.4. Font parts under #raw("fonts/") carry subset fonts for the faces used by either set, so that rendering does not depend on system fonts or on downloading fonts. Font parts serve two roles: rendering of the UOTX set, and a font library for the PDF set (8.4.5). Only faces whose licence permits embedding and redistribution shall be embedded, and licence texts shall travel with the font parts.

本条展开 WEIF 10003-1 的 8.4。#raw("fonts/") 下的字体部件 携带任一套所用字体的子集，使呈现不依赖系统字体，亦 不依赖下载字体。字体部件承担双向角色：UOTX 套的呈现， 以及 PDF 套的字体库（8.4.5）。仅许可允许内嵌与再分发 的字体方可内嵌，许可文本应随字体部件同行。

=== 8.4.2 Which faces are embedded

A producer should embed a subset of every face used by either set, including heading, body, caption and code faces, and including condensed or otherwise stretch-selected faces used on covers or in tables where the typesetting system selects them as distinct faces. A producer claiming the archive profile shall embed every such face. Subsetting scope should be declared per face (8.4.4): full-document charset, heading charset, or Latin-only charset are defined scopes; a narrower scope than the characters actually rendered in that face is a defect.

生产者宜内嵌任一套所用每种字体的子集，包括标题、正文、 图注与代码字体，以及排版系统作为独立字体选用的封面或 表格窄体等拉伸选用字体。声称档案类别的生产者应内嵌 全部此类字体。子集范围宜逐字体声明（8.4.4）：全文档 字符集、标题字符集、仅拉丁字符集为既定范围；窄于该 字体实际呈现字符的范围为缺陷。

=== 8.4.3 Relationship declaration

Each font part shall be connected by a relationship of type #raw("https://weif.example/font"), declared in the package relationships #raw("_rels/.rels") and in the IR-part relationships #raw("uotx/_rels/document.fb.rels"). The content type of a font part shall declare its format (for example #raw("font/woff2")). A font part present without either relationship declaration is unreachable and shall be reported as a defect; a font relationship whose target is absent is a structural defect under 5.5.

每个字体部件应以类型为 #raw("https://weif.example/font") 的 关系连接，在包关系 #raw("_rels/.rels") 与 IR 部件关系 #raw("uotx/_rels/document.fb.rels") 中声明。字体部件的内容 类型应声明其格式（例如 #raw("font/woff2")）。无任一关系声明 而存在的字体部件不可达，应报告为缺陷；目标缺席的字体 关系为 5.5 之下的结构缺陷。

=== 8.4.4 Manifest registration

Each embedded face shall be registered in the manifest with: part name; family; style; PostScript name; format; subset scope; glyph count; character coverage as codepoint count and ranges; byte length; SHA-256 digest; licence identification; and the dual-role declaration of 8.4.1. Registration is the authority for coverage: coverage beyond the registered ranges shall not be assumed by any processor.

每种内嵌字体应在清单中登记：部件名；字族；样式； PostScript 名称；格式；子集范围；字形数；以码点数与 范围表示的字符覆盖；字节长度；SHA-256 摘要；许可标识； 以及 8.4.1 的双向角色声明。登记是覆盖的权威：登记范围 以外的覆盖，任何处理器均不得假定。

=== 8.4.5 Dual role: UOTX rendering and PDF font library

For UOTX-set rendering, a viewer or parser should resolve faces from the font parts through the relationships of 8.4.3 before consulting system fonts, and shall not download fonts as a condition of rendering. For the PDF set, the font parts are a font library: when a PDF processor lacks a face named by the PDF set, or an edit requires glyphs beyond the subsets embedded in the PDF set itself, the processor may resolve the face from the font parts by PostScript name, or by family and style, within the registered coverage. Resolution outside registered coverage shall be reported as unavailable, not approximated silently. The presence of font parts does not relieve the PDF set of its own font-embedding obligations under its declared tier.

UOTX 套呈现时，查看器或解析器宜先经 8.4.3 的关系自 字体部件解析字体，再考虑系统字体，且不得以下载字体 为呈现条件。对 PDF 套而言，字体部件是字体库：PDF 处理器缺少 PDF 套所命名的字体，或编辑需要超出 PDF 套 自身内嵌子集的字形时，处理器可在登记覆盖范围内，按 PostScript 名称或字族与样式自字体部件解析该字体。 登记覆盖以外的解析应报告为不可用，不得静默近似。 字体部件的存在不免除 PDF 套在其所声明等级之下的自身 字体内嵌义务。

=== 8.4.6 Typography declaration

Where a document is typeset to a declared typography system — for example English serif headings and body, Chinese sans-serif headings and serif body — the producer should declare the system and any local substitute faces in the manifest or metadata, so that a reader can distinguish the intended face from the substitute actually embedded. Substitution shall be declared, not concealed.

文档按声明的字体体系排版时——例如英文衬线标题与正文、 中文黑体标题与宋体正文——生产者宜在清单或元数据中声明 该体系及任何本地替代字体，使读者能区分意图字体与实际 内嵌的替代字体。替代应声明，不得隐瞒。

== 8.5 Declarative forms

A declarative form consists of a definition part #raw("uotx/forms.xml") and a values part #raw("uotx/form-values.json"), connected by relationships of type #raw("https://weif.example/form") and #raw("https://weif.example/form-values"). The definition declares fields — text, number, checkbox, select, date and signature field types — with constraints such as required, range and length. The definition shall not contain executable script. Each field binds to a box by box identifier; field position is the position of that box. Values are recorded only in the values part: filling a form shall not modify the IR, and the IR digest is invariant under filling. A validator shall enforce declared constraints and report violations distinctly from structural defects.

声明式表单由定义部件 #raw("uotx/forms.xml") 与值部件 #raw("uotx/form-values.json") 构成，以类型为 #raw("https://weif.example/form") 与 #raw("https://weif.example/form-values") 的关系连接。定义声明 字段——文本、数字、复选、选择、日期与签名字段类型—— 及必填、范围、长度等约束。定义不得包含可执行脚本。 每个字段以盒标识符绑定盒；字段位置即该盒位置。值仅 记录于值部件：填写表单不得修改 IR，IR 摘要在填写下 不变。验证器应执行声明约束，并将违规与结构缺陷分别 报告。

== 8.6 Media parts

An audio or video part under #raw("media/") shall be accompanied by a media declaration #raw("uotx/media.xml"), connected by a relationship of type #raw("https://weif.example/media"), specifying for each media part: codec, poster image part, and captions part. Automatic playback shall be prohibited by declaration (#raw("autoplay") false) and network access shall be prohibited by declaration. Codecs outside the declared whitelist shall be rejected or reported, not silently played. The production whitelist is AV1 or VP9 video with Opus audio in WebM; a processor without a decoder for a declared codec shall present the poster image and captions rather than a blank region. Decoding is the host's responsibility; the core engine (8.9) acquires no media capability.

#raw("media/") 下的音频或视频部件应附媒体声明 #raw("uotx/media.xml")，以类型为 #raw("https://weif.example/media") 的关系连接，逐媒体部件指定：编解码器、预览图部件与 字幕部件。声明应禁止自动播放（#raw("autoplay") 为 false）并 禁止网络访问。白名单外编解码器应拒绝或报告，不得静默 播放。生产白名单为 WebM 中的 AV1 或 VP9 视频加 Opus 音频；无声明编解码器解码器的处理器应呈现预览图与字幕， 而非空白区域。解码为宿主的责任；核心引擎（8.9）不 获得媒体能力。

== 8.7 Signature parts

=== 8.7.1 Structure

A signature part under #raw("_xmlsignatures/"), connected by a relationship of type #raw("https://weif.example/signature"), carries a digital signature over defined package content in the OPC signature structure. The signed content shall include the manifest, which in turn records the digest of every part; a signature over the manifest thereby covers the package. The signature algorithm in this edition is Ed25519 (RFC 8032). Slots for a certificate chain and a timestamp are reserved in the signature part structure; in this edition they may be absent, and absence shall be declared as absent, not simulated.

#raw("_xmlsignatures/") 下的签章部件以类型为 #raw("https://weif.example/signature") 的关系连接，载有 OPC 签章结构中对既定包内容的数字签名。被签内容应包括清单， 清单进而记录每个部件的摘要；对清单的签名由此覆盖 全包。本版签名算法为 Ed25519（RFC 8032）。签章部件 结构中预留证书链与时间戳槽位；本版可缺席，缺席应声明 为缺席，不得模拟。

=== 8.7.2 Verification

A verifying processor shall recompute part digests against the manifest and verify the signature over the manifest. Any byte change in a covered part shall be detected as a digest mismatch and reported as signature failure, not as a warning. Private keys shall not be carried in a conforming document or in a sample set, except a clearly labelled demonstration key in a non-conforming demonstration sample.

验证处理器应按清单重算部件摘要并验证对清单的签名。 被覆盖部件的任何字节变化应检出为摘要不符并报告为 签章失败，而非警告。私钥不得载于一致性文档或样本集， 明确标注的演示样品中的演示私钥除外，该样品为不一致 演示样品。

=== 8.7.3 Interaction with form filling

Filling a form after signature changes the values part and therefore the manifest coverage; the signature state becomes stale. A processor shall report such a signature as stale rather than valid (WEIF 10003-1, 8.2). Re-signing, or a countersignature chain, is required to restore a valid state; silent retention of the pre-fill signature as valid is prohibited.

签章后填写表单改变值部件，从而改变清单覆盖；签章状态 变为过期。处理器应将此类签章报告为过期而非有效 （WEIF 10003-1，8.2）。恢复有效状态须重新签章或会签 链；禁止将填写前签章静默保留为有效。

=== 8.7.4 Limits

Signature parts in this edition provide integrity and origin evidence within the package structure. Certificate-chain validation and trusted timestamping are not specified in this edition; a processor shall not represent a signature under this part as judicial-grade non-repudiation (WEIF 10003-1, 9.4).

本版签章部件在包结构内提供完整性与来源证据。证书链 验证与可信时间戳本版未规定；处理器不得将本部之下的 签章表述为司法级不可否认（WEIF 10003-1，9.4）。

== 8.8 Sealed parts and permission declarations

A sealed part is encrypted and integrity-protected, readable only upon presentation of a passphrase. The sealing construction, key derivation and parameters shall be declared in the manifest or in a declared part, so that a parser can distinguish "locked" from "corrupt". A parser without the passphrase shall report the part as locked and shall not simulate successful parsing; a wrong passphrase shall be rejected explicitly. Production sealing should use an authenticated-encryption construction with a key envelope; prototype constructions shall be declared as prototype. A permission declaration (#raw("uotx/permissions.xml")) states permitted operations — for example view, print, fill-form and sign permitted; edit-layout, extract-media and network prohibited. A permission declaration is not an enforcement mechanism and shall not be represented as one (WEIF 10003-1, 3.39 and 9.3); enforcement, where it exists, is the responsibility of the viewer and host.

封存部件经加密与完整性保护，须凭口令读取。封存构造、 密钥派生与参数应在清单或声明部件中声明，使解析器能 区分“锁定”与“损坏”。无口令的解析器应将该部件报告 为锁定，不得模拟解析成功；错误口令应显式拒绝。生产 封存宜采用带密钥信封的认证加密构造；原型构造应声明 为原型。权限声明（#raw("uotx/permissions.xml")）陈述许可 操作——例如允许查看、打印、填表与签章；禁止编辑版式、 提取媒体与网络。权限声明不是强制执行机制，不得表述 为强制机制（WEIF 10003-1，3.39 与 9.3）；强制执行如 存在，为查看器与宿主的责任。

== 8.9 Core engine part

The optional part #raw("engine/core.wasm"), connected by a relationship of type #raw("https://weif.example/engine"), is a WebAssembly module executing with zero imports and therefore zero ambient authority, under memory and execution limits set by the sandbox host (WEIF 10003-1, 3.50 and 3.51). The core engine is an accelerator; comprehension of the document shall not depend on it, and a processor shall be able to parse and render the document with the engine part removed. Shaping responsibility shall be assigned to exactly one component — host or engine — and declared; dual shaping paths that can diverge are prohibited.

可选部件 #raw("engine/core.wasm") 以类型为 #raw("https://weif.example/engine") 的关系连接，是以零导入 运行、因而无环境权限的 WebAssembly 模块，受沙盒宿主 设定的内存与执行限额约束（WEIF 10003-1，3.50 与 3.51）。核心引擎为加速器；文档的理解不得依赖于它， 处理器应在移除引擎部件后仍能解析与呈现文档。塑形 责任应恰指派给一个组件——宿主或引擎——并声明；禁止 可分叉的双塑形路径。

= 9 Text transport envelope

== 9.1 General

The text transport envelope is an optional pure-text (UTF-8, LF line endings, no byte-order mark) serialization of a UOTX document, intended for transport and as a parsing entry for processors and readers without a UOTX parser. It is not the primary format: where an envelope and a package disagree, the package prevails. Three flavours are defined: plain (9.2), transparent (9.3) and exact-reconstruction (9.4). The envelope header line is #raw("UOTX-TEXT/1.0"), followed by human-readable explanation lines and #raw("Key: value") header fields declaring at minimum format, version, document class, offsets, digests and counts.

文本传输信封是 UOTX 文档的可选纯文本（UTF-8、LF 换行、 无字节序标记）序列化，用于运输，并作为无 UOTX 解析器 的处理器与读者的解析入口。它不是主格式：信封与包不 一致时以包为准。既定三种形式：明文（9.2）、完全透明 （9.3）与精确重建（9.4）。信封首行为 #raw("UOTX-TEXT/1.0")， 其后为供人阅读的说明行与 #raw("Key: value") 头字段，至少声明 格式、版本、文类别别、偏移、摘要与计数。

== 9.2 Plain flavour

The plain flavour carries the header and the intermediate representation as JSON lines — one page object, then one box object per line — and no binary content. Coordinates in the envelope are the authoritative IR integers in 1/100 mm; derived millimetre values may accompany them as readable copies and are not authoritative. Kind and style carry both the numeric code and its name. The plain flavour is complete for reading and editing the IR; it cannot reconstruct fonts, images or the PDF set byte-exactly, and shall declare that limit in its header.

明文形式载有头与以 JSON 行表示的中间表示——一个页面 对象，其后每行一个盒对象——且无二进制内容。信封中的 坐标为以 1/100 mm 计的权威 IR 整数；派生毫米值可作为 可读副本同行，不具权威性。种类与样式同时携带数字代码 与其名称。明文形式对阅读与编辑 IR 是完整的；它不能逐 字节重建字体、图像或 PDF 套，且应在头中声明该限度。

== 9.3 Transparent flavour

The transparent flavour expresses metadata, part inventory, relationships, intermediate representation, styles, forms and validation rules in plain text, and encodes only inherently binary content in base64 (RFC 4648). A reader without a UOTX parser shall be able to determine, from the text alone, what parts exist, what they contain structurally, and what rules apply, without decoding the base64 sections.

完全透明形式将元数据、部件清单、关系、中间表示、样式、 表单与校验规则以明文表达，仅天然二进制内容以 base64 （RFC 4648）编码。无 UOTX 解析器的读者应能仅凭文本 判定存在哪些部件、其结构内容为何、适用何种规则，而 无需解码 base64 段。

== 9.4 Exact-reconstruction flavour

The exact-reconstruction flavour carries the plain-text IR together with the original byte sequence as chunked base64: each chunk declares its index, byte offset, byte length and SHA-256 digest, and base64 lines are wrapped at 76 columns. Reconstruction shall verify every chunk digest and the digest of the reconstructed whole before declaring success; a failed chunk shall be identified by index. Successful reconstruction is byte-identical to the original document, including both sets of a dual-set document.

精确重建形式载有明文 IR 及以分块 base64 表示的原字节 序列：每块声明其序号、字节偏移、字节长度与 SHA-256 摘要，base64 行以 76 列折行。重建应在声明成功前核验 每块摘要与重建整体的摘要；失败块应以序号指明。成功 重建与原文档逐字节相同，包括双套文档的两套。

== 9.5 Envelope parsing obligations

A parser for the envelope shall verify header fields against the body it carries — counts, offsets and digests — and report mismatch as an error. Provenance recorded in the envelope follows 7.8: unrecorded origin is declared as not recorded, not inferred. An envelope shall not be represented as the primary format, and a conformance claim for an envelope is a claim about the envelope class only (10.2).

信封解析器应将头字段与其所载正文核对——计数、偏移与 摘要——不符报告为错误。信封中记录的来源谱系遵循 7.8： 未记录的来源声明为未记录，不推定。信封不得表述为主 格式，对信封的一致性声明仅为信封类别的声明（10.2）。

= 10 Conformance levels: structure

== 10.1 General

Conformance levels in this series are structured on three independent axes: document class (10.2), profile (10.3), and — where a PDF set is present — conformance tier (10.4). A claim shall name all applicable axes. Satisfaction on one axis does not imply satisfaction on another, and a claim shall not extend beyond what was verified (WEIF 10003-1, 6.6). Processor roles (converter, parser, viewer) are specified in WEIF 10003-1 Clause 6; test methods are specified in WEIF 10003-4.

本系列的一致性等级按三个独立轴构成：文类别别（10.2）、 类别（profile，10.3），以及——有 PDF 套时——一致性 等级（tier，10.4）。声明应指明全部适用轴。满足一轴不 意味着满足另一轴，声明不得超出实际核验范围 （WEIF 10003-1，6.6）。处理器角色（转换器、解析器、 查看器）见 WEIF 10003-1 第 6 章；测试方法见 WEIF 10003-4。

== 10.2 Document class axis

The classes are dual-set, single-set UOTX, and text transport envelope (4.3), each with the shall-level requirements of Clauses 5 to 9 as applicable. A conforming dual-set file shall satisfy 6.1 to 6.8; a conforming single-set file shall begin with the payload magic at offset 0 and shall not claim a PDF-set tier; a conforming envelope shall satisfy Clause 9 for its declared flavour.

类别为双套、单套 UOTX 与文本传输信封（4.3），各适用 第 5 至 9 章的 shall 级要求。一致性双套文件应满足 6.1 至 6.8；一致性单套文件应自偏移 0 以载荷魔数开始且不得 声明 PDF 套等级；一致性信封应满足第 9 章对其声明形式 的要求。

== 10.3 Profile axis

Two profiles are defined. The archive profile UOTX/A-1 requires: self-containment with no external targets; embedded subset fonts with licence parts (8.4); embedded colour profile where colour is used; fallback rendition present (8.2); deterministic packaging (5.7); media whitelist with poster and captions (8.6); no script; and no sealed parts — archival qualification and encryption are mutually exclusive, and a document shall not claim both the archive profile and a sealed profile (WEIF 10003-1, 9.2). The sealed profile requires permission declaration and sealed-part declaration under 8.8, and makes no archival claim. A document claiming neither profile is a base document; base is a complete conformance level, not a defect.

既定两种类别。档案类别 UOTX/A-1 要求：自包含且无外部 目标；带许可部件的内嵌子集字体（8.4）；使用色彩时内嵌 色彩配置文件；备用呈现存在（8.2）；确定性打包（5.7）； 媒体白名单且带预览图与字幕（8.6）；无脚本；且无封存 部件——档案资格与加密互斥，文档不得同时声称档案类别 与封存类别（WEIF 10003-1，9.2）。封存类别要求 8.8 之 下的权限声明与封存部件声明，不作档案声明。两种类别 均不声称的文档为基础文档；基础是完整的一致性等级， 不是缺陷。

== 10.4 Tier axis

Where a PDF set is present, its declared conformance tier is one of the seven defined classes — PDF/A-3u, PDF/A-3b, PDF/UA-1, PDF/UA-2, PDF/R, PDF/E series and PDF/X (WEIF 10003-1, 3.16) — selected per document under WEIF 10003-3 and verified by the conformance gate of that part. This part specifies only the file-level obligations: the tier shall be declared in the manifest and in the PDF set identification; conflicting tier declarations between manifest and PDF set shall be reported as branched; legacy declarations shall be reported as legacy; neither shall be represented as passing. For tiers without an official validator, structural checks shall not be represented as official validation.

有 PDF 套时，其所声明一致性等级为七个既定类别之一—— PDF/A-3u、PDF/A-3b、PDF/UA-1、PDF/UA-2、PDF/R、PDF/E 系列与 PDF/X（WEIF 10003-1，3.16）——按 WEIF 10003-3 逐文档选择并由该部的一致性判定核验。本部仅规定文件级 义务：等级应在清单与 PDF 套标识中声明；清单与 PDF 套 之间冲突的等级声明应报告为分流；历史声明应报告为 历史；二者均不得表述为通过。无官方验证器的等级， 结构检查不得表述为官方验证。

== 10.5 Claims

A conformance claim for a file shall take the form: class, profile where claimed, tier where a PDF set is present, and the edition of this part. Example (informative): "dual-set, base, PDF/A-3b, WEIF 10003-2:2026 first edition". A passing gate result for the product document is not a claim about source compliance (WEIF 10003-1, 3.45 and 6.6).

文件的一致性声明应取以下形式：类别、所声称的类别 （profile）、有 PDF 套时的等级（tier），以及本部版本。 示例（资料性）：“双套、基础、PDF/A-3b、WEIF 10003-2 第一批”。产物文档一致性判定通过不是关于源文档合规性 的声明（WEIF 10003-1，3.45 与 6.6）。

= Annex A (normative) Part names, content types and relationship types

#table(columns: 3, inset: 5pt, stroke: 0.4pt + luma(160), fill: (x, y) => if y == 0 { rgb("#123A6D") } else if calc.odd(y) { rgb("#EEF3F8") },
  [#text(fill: white, weight: "bold")[Part pattern]],
  [#text(fill: white, weight: "bold")[Content type]],
  [#text(fill: white, weight: "bold")[Relationship type]],
  [#raw("mimetype")],
  [#raw("text/plain")],
  [—],
  [#raw("[Content_Types].xml")],
  [OPC content-types],
  [—],
  [#raw("_rels/.rels"), #raw("*/_rels/*.rels")],
  [OPC relationships],
  [—],
  [#raw("META-INF/manifest.json")],
  [#raw("application/json")],
  [—],
  [#raw("uotx/document.fb")],
  [#raw("application/vnd.uotx.document+flatbuffers")],
  [#raw("https://weif.example/ir")],
  [#raw("uotx/document.json")],
  [#raw("application/json")],
  [#raw("https://weif.example/ir-json")],
  [#raw("uotx/document.xml")],
  [#raw("application/xml")],
  [#raw("https://weif.example/xml-document")],
  [#raw("uotx/PublicRes.xml")],
  [#raw("application/xml")],
  [#raw("https://weif.example/xml-public-res")],
  [#raw("fonts/*")],
  [#raw("font/woff2") or declared font type],
  [#raw("https://weif.example/font")],
  [#raw("fallback/*")],
  [#raw("image/svg+xml")],
  [#raw("https://weif.example/fallback")],
  [#raw("uotx/forms.xml")],
  [#raw("application/xml")],
  [#raw("https://weif.example/form")],
  [#raw("uotx/form-values.json")],
  [#raw("application/json")],
  [#raw("https://weif.example/form-values")],
  [#raw("uotx/media.xml"), #raw("media/*")],
  [declared per codec],
  [#raw("https://weif.example/media")],
  [#raw("_xmlsignatures/*")],
  [#raw("application/xml")],
  [#raw("https://weif.example/signature")],
  [#raw("uotx/permissions.xml")],
  [#raw("application/xml")],
  [#raw("https://weif.example/permissions")],
  [#raw("uotx/archive.xml")],
  [#raw("application/xml")],
  [#raw("https://weif.example/archive")],
  [#raw("engine/core.wasm")],
  [#raw("application/wasm")],
  [#raw("https://weif.example/engine")],
)

表 A.1 — 部件名、内容类型与关系类型。New part patterns shall be added to this annex by amendment, not by private convention within a conforming claim. 新部件模式应以修订加入本附录， 不得在一致性声明内以私有约定引入。

= Annex B (normative) Manifest field schema

#table(columns: 4, inset: 5pt, stroke: 0.4pt + luma(160), fill: (x, y) => if y == 0 { rgb("#123A6D") } else if calc.odd(y) { rgb("#EEF3F8") },
  [#text(fill: white, weight: "bold")[Field]],
  [#text(fill: white, weight: "bold")[Type]],
  [#text(fill: white, weight: "bold")[Required]],
  [#text(fill: white, weight: "bold")[Description]],
  [#raw("format")],
  [string],
  [shall],
  [#raw("UOTX")],
  [#raw("weif")],
  [string],
  [shall],
  [formal format designation: #raw("10003-2 (1.3)") in both branches of format 1.3; #raw("10003-1(1.1)") on format 1.1 files],
  [#raw("branchDesignation")],
  [string],
  [shall in 1.3, both branches],
  [#raw("10003-2 (1.3)") for UOTX 1.3; #raw("10003-5") for UOTP/X (the UOTX/X 1.3 branch); numbering system in WEIF 10003-1, 5.1 (10003 document series; 12007 compression/encryption series: 12007-3 #raw(".part"), 12007-9 #raw(".micb"))],
  [#raw("formatVersion")],
  [string],
  [shall in 1.3, both branches],
  [#raw("\"1.3\""); absent designates format 1.1 (WEIF 10003-1, 5.1)],
  [#raw("branch")],
  [string],
  [shall in 1.3, both branches],
  [#raw("\"UOTX\"") (no XML element layer) or #raw("\"UOTX/X\"") (XML element layer, 7.9); absent only on pre-branching 1.3 files, read under WEIF 10003-1, 5.2],
  [#raw("xmlElements")],
  [boolean],
  [shall in 1.3, both branches],
  [#raw("false") in UOTX 1.3; #raw("true") in UOTX/X 1.3; shall agree with #raw("branch") and the parts present],
  [#raw("xmlReference"), #raw("xmlPublicRes")],
  [string],
  [shall in UOTX/X 1.3; absent in UOTX 1.3],
  [#raw("uotx/document.xml"), #raw("uotx/PublicRes.xml")],
  [#raw("producer")],
  [string],
  [should],
  [producing application; reference application name is #raw("UOTP Office") (WEIF 10003-1, 5.4)],
  [#raw("document")],
  [string],
  [should],
  [document title or designation],
  [#raw("class")],
  [string],
  [shall],
  [#raw("dual-set"), #raw("single-set") or #raw("envelope")],
  [#raw("mode")],
  [string],
  [conditional],
  [conversion mode, for product documents],
  [#raw("tier")],
  [string],
  [conditional],
  [declared tier, where a PDF set is present],
  [#raw("profile")],
  [string],
  [may],
  [#raw("UOTX/A-1"), sealed, or absent for base],
  [#raw("beacon")],
  [string],
  [should],
  [present at offset 14, or declared absent with reason],
  [#raw("pdfSetBytes"), #raw("pdfSetSha256")],
  [number, string],
  [should],
  [PDF set length and digest, dual-set only],
  [#raw("irPart")],
  [string],
  [shall],
  [#raw("uotx/document.fb")],
  [#raw("irFbSha256")],
  [string],
  [shall],
  [digest of the IR part (6.7)],
  [#raw("irBoxes")],
  [number],
  [may],
  [box count],
  [#raw("parts")],
  [array],
  [shall],
  [part inventory with per-part digest],
  [#raw("sharedResources")],
  [array],
  [conditional],
  [offset, length, digest per 6.6],
  [#raw("fonts")],
  [array],
  [conditional],
  [font registration per 8.4.4],
  [#raw("fontEmbedding"), #raw("fontLibrary")],
  [string],
  [may],
  [human-readable declaration of 8.4 roles],
)

表 B.1 — 清单字段。Unknown manifest fields shall be ignored by processors that do not recognize them. 不识别未知清单字段的 处理器应忽略之。

= Annex C (informative) Measured sample behaviour

The following measured results, from the reference samples of 2026-12-27, ground the normative choices above; they are informative and create no requirements. Beacon placement: magic at offset 8 or 10 opens in common PDF processors but fails the PDF/A header-comment requirement; magic at offset 14, behind the four-octet binary marker, passes veraPDF PDF/A-2b and PDF/A-3b. Dual-set samples pass veraPDF PDF/A-3b under both the #raw(".pdf") and #raw(".uotx") names, with the PDF set prefix byte-identical in preservation mode. Lightweight dual-set construction with shared resources (6.6) measured smaller than the original single PDF set on the design sample. Extension-part samples (forms, media, signature, archive and sealed profiles) verify with the IR digest invariant; filling a form leaves the IR unchanged and renders the prior signature stale; flipping one media byte is caught by manifest digest verification; a wrong passphrase is rejected. Older parsers verify extension-bearing samples without error, confirming ignorability (8.1).

以下实测结果来自 2026-12-27 的参考样本，为上述规范性 选择提供依据；其为资料性，不产生要求。信标位置：魔数 位于偏移 8 或 10 时常见 PDF 处理器可打开，但不满足 PDF/A 文件头注释要求；魔数位于偏移 14、四字节二进制 标记之后时，通过 veraPDF PDF/A-2b 与 PDF/A-3b。双套 样本在 #raw(".pdf") 与 #raw(".uotx") 两种命名下均通过 veraPDF PDF/A-3b，原字节保留模式下 PDF 套前缀逐字节不变。 采用共享资源（6.6）的轻量双套构造在设计样本上实测 小于原单一 PDF 套。扩展部件样本（表单、媒体、签章、 档案与封存类别）核验时 IR 摘要不变；填写表单不改变 IR 并使先前签章过期；翻转一个媒体字节被清单摘要核验 捕获；错误口令被拒绝。旧解析器核验带扩展的样本无 错误，证实可忽略性（8.1）。

= Annex D (informative) Relationship to XPS and PDF

The UOTX set adopts the container and fixed-coordinate discipline of XPS — ZIP package, relationship graph, absolute placement — without adopting its application ecosystem, and remedies, in its own part layer, the capabilities XPS lacked: declarative forms, native media, signatures and permissions, and an archive profile. The PDF set adopts the PDF ecosystem for compatibility and archival qualification, without requiring the UOTX set to inherit PDF internal complexity, and without embedding either set in the other. Neither adoption is a claim of conformance to the XPS specification.

UOTX 套采用 XPS 的容器与固定坐标纪律——ZIP 包、关系图、 绝对定位——而不采用其应用生态，并在自身部件层补足 XPS 所缺能力：声明式表单、原生媒体、签章与权限，以及档案 类别。PDF 套采用 PDF 生态以获得兼容与档案资格，而不 要求 UOTX 套继承 PDF 内部复杂性，亦不将任一套内嵌于 另一套。两种采用均不构成对 XPS 规范的一致性声明。

= 10 WEIF 1.5 格式修订（10031-1，现行）

== 10.1 清单字段

#raw("formatVersion") 应为 #raw("1.5")，#raw("weif") 应为 #raw("10031-1(1.5)")， #raw("branchDesignation") 应为 #raw("10031-1 (1.5)")。编号沿革： 10003-1 等于 1.1，10003-2 等于 1.3 主场，10003-5 等于 UOTX/X 独立协议，10031-1 等于 WEIF 1.5 现行。旧文件 打开兼容，保存升级。

== 10.2 混合固定式与图片坐标固定

图片坐标固定为刚体障碍物，不可拖拽；文字怎么排也不应 撞到图片。排斥模式文字绕开、变窄或下移；叠加模式文字 不动。全局障碍物占用图、流式容器边界隔离与单向依赖链 按框架部 9.2。

== 10.3 双套哈希校验锁字段

清单应含 #raw("integrity") 段：#raw("sealVersion")、#raw("irSha256")、 #raw("pdfSha256")、#raw("uotxPartsSha256")、#raw("payloadOffset")、 #raw("beaconOffset")。PDF 套 XMP 应双写 #raw("uotx:irSha256")、 #raw("uotx:pdfSha256")、#raw("uotx:uotxPartsSha256") 并在 pdfaExtension 中声明。#raw("pdfSha256") 为该字段置零后 PDF 套整段哈希；#raw("uotxPartsSha256") 为部件哈希表摘要。保存 覆盖改写原值，同长度覆盖不移偏移。

= Bibliography

- WEIF 10003-1:2026, _Framework_, first edition, 2026-12-27 (including Clause 3, Terms and definitions).
- UOTX short specification and reference parser package, 2026-12-27 (content carried into this part).
- UOTX structural extension design note and prototype samples, 2026-12-27 (content carried into Clause 8 and Annex C).
- Text transport envelope prototype and samples, 2026-12-27 (content carried into Clause 9).
_End of WEIF 10003-2:2026, first edition._ _WEIF 10003-2:2026 第一版完。_

#align(center)[— End of WEIF 10003-2:2026, first edition —]
