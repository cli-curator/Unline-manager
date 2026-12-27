
// Typography system (GB + ISO publication conventions, local substitutes declared):
//   EN headings/clause numbers (ISO 32000-2 actual: Cambria-class serif bold):
//     Noto Serif Bold (local sturdy-serif substitute; no Caladea/Cambria locally, declared)
//   EN body (ISO 32000-2 actual: Cambria-class serif): Noto Serif (same substitute, declared)
//   ZH headings/clause numbers (GB 黑体): Noto Sans CJK SC Bold (local 黑体 substitute)
//   ZH body (GB 宋体/仿宋): Noto Serif CJK SC (local 宋体 substitute; no FangSong locally, declared)
//   code: Liberation Mono (Courier metric-compatible)
#set document(title: "WEIF 10003-1:2026(E/ZH) WebAssembly Engine Interface Framework — Part 1: Framework",
  author: "WebAssembly Engine Interface Framework (WEIF)")
#set page(paper: "a4", margin: (top: 22mm, bottom: 20mm, left: 20mm, right: 20mm),
  header: context if counter(page).get().first() > 1 [
    #set text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 8pt, weight: "bold", fill: rgb("#123A6D"))
    WEIF 10003-1:2026(E/ZH) #h(1fr) #text(weight: "regular", fill: luma(90))[International Standard — First edition]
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
  #text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 14pt, weight: "bold", stretch: 75%, tracking: 2pt, fill: rgb("#123A6D"))[WEIF 10003-1:2026(E/ZH)]
  #v(6mm) #line(length: 55%, stroke: 1.4pt + rgb("#123A6D"))
  #v(10mm)
  #text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 24pt, weight: "bold", stretch: 87.5%)[WebAssembly Engine\ Interface Framework]
  #v(5mm) #text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 16pt, weight: "bold")[Part 1: Framework]
  #v(10mm)
  #text(font: ("Noto Sans CJK SC", "Noto Serif"), size: 19pt, weight: "bold")[WebAssembly 引擎接口框架]
  #v(5mm) #text(font: ("Noto Sans CJK SC", "Noto Serif"), size: 14pt, weight: "bold")[第 1 部：框架]
  #v(9mm)
  #box(stroke: 1pt + rgb("#123A6D"), inset: 10pt)[
    #text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 11pt, weight: "bold")[INTERNATIONAL STANDARD\ 国际标准]
    #v(3pt) #text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 10pt)[WEIF 1.5 修订版 · WEIF 10031-1 (1.5) 现行 · UOTX/X · 2026-12-27]]
  #v(6mm)
  #text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 9.5pt, fill: luma(70))[
    WEIF 10003 series, Part 1 of 4 — 10003-2 UOTX format · 10003-3 UOTP conversion protocol · 10003-4 Conformance testing\
    WEIF 10003 系列四部之第 1 部 — 10003-2 UOTX 格式 · 10003-3 UOTP 转换协议 · 10003-4 一致性测试]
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

The WEIF 10003 series defines a document format family built on three established foundations: the Open Packaging Conventions container, the fixed-coordinate page model of XPS, and the PDF document ecosystem. The series is organized in four parts:

- WEIF 10003-1, Framework (this part);
- WEIF 10003-2, UOTX format;
- WEIF 10003-3, UOTP conversion protocol;
- WEIF 10003-4, Conformance testing.
WEIF 10003 系列定义一个文档格式家族，建立于三项既有基础 之上：开放打包约定容器、XPS 的固定坐标页面模型，以及 PDF 文档生态。本系列分四部：10003-1 框架（本部）、 10003-2 UOTX 格式、10003-3 UOTP 转换协议、 10003-4 一致性测试。

#table(columns: 3, inset: 5pt, stroke: 0.4pt + luma(160), fill: (x, y) => if y == 0 { rgb("#123A6D") } else if calc.odd(y) { rgb("#EEF3F8") },
  [#text(fill: white, weight: "bold")[Part]],
  [#text(fill: white, weight: "bold")[Title]],
  [#text(fill: white, weight: "bold")[Subject]],
  [WEIF 10003-1],
  [Framework],
  [Dual-set model, binding mechanism, notation, version designation, conformance roles, extension mechanism, security and permission declarations (this part)],
  [WEIF 10003-2],
  [UOTX format],
  [File structure, OPC parts, intermediate-representation schema, XML element layer (UOTX/X 1.3), the two format 1.3 branches, shared resources, metadata, extension parts, archive profile, text transport envelope],
  [WEIF 10003-3],
  [UOTP conversion protocol],
  [Conversion modes, zero-rasterization rule, conformance-tier matrix, conformance gate, existing-raster image parameters, degradation, size reporting, batch conversion],
  [WEIF 10003-4],
  [Conformance testing],
  [Sample set, tests for each shall-level requirement, judgement rules and test reports],
)

#table(columns: 3, inset: 5pt, stroke: 0.4pt + luma(160), fill: (x, y) => if y == 0 { rgb("#123A6D") } else if calc.odd(y) { rgb("#EEF3F8") },
  [#text(fill: white, weight: "bold")[部]],
  [#text(fill: white, weight: "bold")[标题]],
  [#text(fill: white, weight: "bold")[主题]],
  [WEIF 10003-1],
  [框架],
  [双套模型、绑定机制、记法、版本标识、一致性角色、扩展机制、安全与权限声明（本部）],
  [WEIF 10003-2],
  [UOTX 格式],
  [文件结构、OPC 部件、中间表示模式、XML 元素层（UOTX/X 1.3）、格式 1.3 两分支、共享资源、元数据、扩展部件、档案类别、文本传输信封],
  [WEIF 10003-3],
  [UOTP 转换协议],
  [转换模式、零光栅化规则、一致性等级矩阵、一致性判定、既有光栅图像参数、降级、体积报告、批量转换],
  [WEIF 10003-4],
  [一致性测试],
  [样本集、逐条 shall 级要求测试、判定规则与测试报告],
)

This first edition of WEIF 10003-1 is published together with the first editions of WEIF 10003-2, WEIF 10003-3 and WEIF 10003-4, all dated 2026. A reference in this part to another part of the series is a reference to that part's 2026 edition unless otherwise stated. Clause 3 of this part gives the terms and definitions for the whole series; the other parts apply those terms without redefinition, and any term specific to one part is defined in that part and numbered within it. WEIF 10003-1 第一版与 WEIF 10003-2、10003-3、10003-4 第一版同于 2026 年发布。本部对本系列其他部的引用， 除另有说明外，指该部 2026 年版。本部第 3 章给出全系列 的术语和定义；其他部应用这些术语而不重新定义， 某一部特有的术语在该部内定义并编号。

= Introduction （资料性）

== 0.1 General

Every document format requires a parser. Formats differ not in whether a parser is needed, but in the installed base of parsers. The dual-set document defined by this series does not attempt to replace the PDF parser base; it places a complete PDF set first, interpretable by existing processors, and a complete UOTX set in parallel arrangement, interpretable by WEIF processors, the two connected by a defined binding mechanism.

一切文档格式都需要解析器。格式之间的差别不在是否需要 解析器，而在解析器的预装基数。本系列定义的双套文档不 试图取代 PDF 解析器基数：它将完整的 PDF 套置于前部， 可由既有处理器解释；将完整的 UOTX 套以并列结构置于 其后，可由 WEIF 处理器解释；二者由既定的绑定机制连接。

== 0.2 Design lineage

The WEIF family is a distinct family. It is not a member of the synss family or of the whif family, and no part of this series incorporates the normative text of those families. Its lineage is nevertheless a fusion of two disciplines:

+ from the synss family, conformance discipline: a mandatory conformance gate, declared degradation, non-fabrication of provenance, and a defined conformance-tier matrix;
+ from the whif family, size-reduction and raster routes: measured size reduction with keep-if-smaller disposition, the pure-raster tier route, and sample-based acceptance.
Fusion denotes inheritance of discipline and route. It does not denote shared normative text, cross-family invocation, or joint versioning. Version, publication and rule text of the WEIF family are independent.

WEIF 家族为独立家族，不是 synss 家族或 whif 家族的成员， 本系列任何一部均不并入该两家族的规范性文本。其来源谱系 仍为两种纪律的融合：(a) 源自 synss 家族的一致性纪律： 强制一致性判定、声明式降级、来源谱系不得虚构、既定一致性 等级矩阵；(b) 源自 whif 家族的体积缩减与光栅重建路线： 实测体积缩减与保留较小文件处置、纯光栅等级路线、样本 验收。融合指纪律与路线的继承，不指规范性文本共享、 跨家族调用或联合版本。WEIF 家族的版本、发布与规则 文本均独立。

== 0.3 Responsibility boundary

Conversion success is the responsibility of WEIF 10003-3. Source compliance (3.45) is the responsibility of the producing process. A converter conforming to this series shall determine and declare the gate result for its own product document; it shall not repair source compliance in order to obtain a passing result, and it shall not be held responsible for source non-compliance.

转换成功为 WEIF 10003-3 的责任。源文档合规性（术语表 3.45） 为生产过程的责任。符合本系列的转换器应判定并声明其 自身产物文档的一致性判定结果；不得为取得通过结果而修复源文档 合规性，亦不对源文档不合规负责。

= 1 Scope

== 1.1 General

This part of WEIF 10003 specifies the framework common to the series: the dual-set model, the binding mechanism, notation, version designation, conformance roles, the extension mechanism, and security and permission declarations. The file format is specified in WEIF 10003-2; conversion is specified in WEIF 10003-3; conformance testing is specified in WEIF 10003-4.

本部规定本系列共同的框架：双套模型、绑定机制、记法、 版本标识、一致性角色、扩展机制，以及安全与权限声明。 文件格式见 WEIF 10003-2；转换见 WEIF 10003-3； 一致性测试见 WEIF 10003-4。

== 1.2 Applicability

This part applies to dual-set documents, single-set UOTX documents, text transport envelopes, and to converters, parsers and viewers claiming conformance to the WEIF 10003 series.

本部适用于双套文档、单套 UOTX 文档、文本传输信封， 以及声称符合 WEIF 10003 系列的转换器、解析器与查看器。

== 1.3 Exclusions

This part does not specify: (a) the internal structure of the PDF set beyond its declaration and gate obligations, which is governed by ISO 32000 and the applicable subset specifications; (b) source compliance or its repair; (c) certificate-chain and timestamping policy for signatures, which is reserved for a future part; (d) printing.

本部不规定：(a) PDF 套除声明与一致性判定义务以外的内部结构， 其由 ISO 32000 及适用子集规范管辖；(b) 源文档合规性及其 修复；(c) 签章的证书链与时间戳策略，留待后续部； (d) 打印。

= 2 Normative references

The following documents are referred to in the text in such a way that some or all of their content constitutes requirements of this document. For dated references, only the edition cited applies. For undated references, the latest edition of the referenced document (including any amendments) applies.

下列文件在正文中被引用的方式使其部分或全部内容构成 本文件的要求。注日期的引用，仅所引版本适用；不注日期 的引用，其最新版本（包括修订）适用。

- WEIF 10003-2:2026, _WebAssembly Engine Interface Framework — Part 2: UOTX format_.
- WEIF 10003-3:2026, _WebAssembly Engine Interface Framework — Part 3: UOTP conversion protocol_.
- WEIF 10003-4:2026, _WebAssembly Engine Interface Framework — Part 4: Conformance testing_.
- ISO 32000-2:2020, _Document management — Portable document format — Part 2: PDF 2.0_.
- ISO 19005-3, _Document management — Electronic document file format for long-term preservation — Part 3_ (PDF/A-3).
- ISO 14289-1 (PDF/UA-1); ISO 14289-2 (PDF/UA-2).
- ISO 24517-1 (PDF/E-1).
- ISO/IEC 29500-2, _Open Packaging Conventions_.
- ECMA-376, _Office Open XML_ (OPC relationships and content types).
- ISO/IEC 21320-1 (ZIP / Open Document container constraints, as applicable to the package layer).
- FIPS 180-4, _Secure Hash Standard_ (SHA-256).
- RFC 8032, _Edwards-Curve Digital Signature Algorithm_ (Ed25519).
- RFC 4648, _Base16, Base32, and Base64 Data Encodings_.
- WebAssembly Core Specification (W3C Recommendation), for the core engine module format.
- W3C Recommendation, _WOFF File Format 2.0_, for the embedded font part format (8.4).
- ISO/IEC 14496-22, _Open Font Format_, for font face identification by family, style and PostScript name (8.4).
NOTE — Subset specifications for PDF/X and PDF/R are referenced in WEIF 10003-3 with their verification status declared; no official validator exists for those tiers at the time of writing, and this series shall not represent structural checks as official validation. 注：PDF/X 与 PDF/R 子集规范在 WEIF 10003-3 中 引用并声明其核验状态；截至起草时该两等级无官方验证器， 本系列不得将结构检查表述为官方验证。

= 3 Terms and definitions

For the purposes of this document, the following terms and definitions apply. 本文件使用下列术语和定义。A term used in a normative clause and not defined in Clause 3 constitutes a defect in this document. 规范性条款中使用而未在第 3 章定义的术语，构成文件缺陷。

#table(columns: (auto, 1fr, 1fr), inset: 4pt, stroke: 0.4pt + luma(170), fill: (x, y) => if y == 0 { rgb("#123A6D") } else if calc.odd(y) { rgb("#EEF3F8") },
  [#text(fill: white, weight: "bold")[Clause]], [#text(fill: white, weight: "bold")[Term (EN)]], [#text(fill: white, weight: "bold")[术语（中文）]],
  [3.1], [dual-set document], [双套文档],
  [3.2], [PDF set], [PDF 套],
  [3.3], [UOTX set], [UOTX 套],
  [3.4], [parallel arrangement], [并列结构],
  [3.5], [binding mechanism], [绑定机制],
  [3.6], [beacon magic], [信标魔数],
  [3.7], [payload magic], [载荷魔数],
  [3.8], [shared tail], [共享尾部],
  [3.9], [shared resource], [共享资源],
  [3.10], [intermediate representation (IR)], [中间表示],
  [3.11], [box], [盒],
  [3.12], [page model], [页面模型],
  [3.13], [fixed coordinate], [固定坐标],
  [3.14], [conformance gate], [一致性判定],
  [3.15], [size reduction], [体积缩减],
  [3.16], [conformance tier], [一致性等级],
  [3.17], [dropped-item declaration], [未保留项声明],
  [3.18], [preservation mode], [原字节保留模式],
  [3.19], [raster reconstruction], [光栅重建],
  [3.20], [layout reconstruction], [版式重建],
  [3.21], [keep-if-smaller disposition], [保留较小文件处置],
  [3.22], [converter], [转换器],
  [3.23], [parser], [解析器],
  [3.24], [viewer], [查看器],
  [3.25], [conforming file], [一致性文件],
  [3.26], [conforming processor], [一致性处理器],
  [3.27], [source document], [源文档],
  [3.28], [part], [部件],
  [3.29], [relationship], [关系],
  [3.30], [manifest], [清单],
  [3.31], [content types part], [内容类型部件],
  [3.32], [mimetype part], [媒体类型部件],
  [3.33], [fallback rendition], [备用呈现],
  [3.34], [archive profile], [档案类别],
  [3.35], [sealed part], [封存部件],
  [3.36], [declarative form], [声明式表单],
  [3.37], [media part], [媒体部件],
  [3.38], [signature part], [签章部件],
  [3.39], [permission declaration], [权限声明],
  [3.40], [text transport envelope], [文本传输信封],
  [3.41], [transparent flavour], [完全透明形式],
  [3.42], [exact-reconstruction flavour], [精确重建形式],
  [3.43], [product document], [产物文档],
  [3.44], [conversion report], [转换报告],
  [3.45], [source compliance], [源文档合规性],
  [3.46], [degradation], [降级],
  [3.47], [provenance], [来源谱系],
  [3.48], [extension part], [扩展部件],
  [3.49], [trigger rule], [触发规则],
  [3.50], [core engine], [核心引擎],
  [3.51], [sandbox host], [沙盒宿主],
  [3.52], [reference parser], [参考解析器],
  [3.53], [sample set], [样本集],
  [3.54], [normative], [规范性],
  [3.55], [informative], [资料性],
  [3.56], [conversion mode], [转换模式],
  [3.57], [document class], [文档类别],
  [3.58], [embedded font], [内嵌字体],
  [3.59], [font part], [字体部件],
  [3.60], [font subset], [字体子集],
  [3.61], [character coverage], [字符覆盖],
  [3.62], [font library], [字体库],
  [3.63], [conformance test], [一致性测试],
  [3.64], [verdict], [判定结论],
  [3.65], [test report], [测试报告],
  [3.66], [test case], [测试用例],
)

= 3.1 dual-set document — 双套文档

A single byte sequence containing two complete, independently interpretable document sets in parallel arrangement (3.4): a PDF set (3.2) and a UOTX set (3.3), neither of which embeds the other. 同一字节序列内以并列结构（3.4）包含两套完整、可独立解释的 文档集：PDF 套（3.2）与 UOTX 套（3.3），二者互不内嵌。

= 3.2 PDF set — PDF 套

The portion of a dual-set document, beginning at byte offset 0 with the PDF header, that conforms to ISO 32000 and to the declared conformance tier (3.16), and that is interpretable by a conforming PDF processor without reference to the UOTX set. 双套文档中自字节偏移 0 处 PDF 文件头开始的部分，符合 ISO 32000 及所声明的一致性等级（3.16），可由一致性 PDF 处理器独立解释，无需引用 UOTX 套。

= 3.3 UOTX set — UOTX 套

The portion of a dual-set document, beginning with the payload magic (3.7), that consists of an Open Packaging Conventions package containing the intermediate representation (3.10), a manifest (3.30) and associated parts (3.28). 双套文档中自载荷魔数（3.7）开始的部分，由开放打包约定 （OPC）包构成，包含中间表示（3.10）、清单（3.30）及 相关部件（3.28）。

= 3.4 parallel arrangement — 并列结构

The structural relationship in which the PDF set and the UOTX set occupy disjoint, consecutive byte ranges of one file, connected only by the binding mechanism (3.5) and the shared tail (3.8); neither set is contained in, attached to, or referenced as an embedded file by the other. PDF 套与 UOTX 套占据同一文件内互不重叠、彼此相接的字节 区间的结构关系，二者仅由绑定机制（3.5）与共享尾部（3.8） 连接；任一套均不被另一套包含、附加或作为嵌入文件引用。

NOTE — Informative alias: “两片薄薄的东西贴在一起” （two thin sheets stuck together). 资料性别名：“薄薄两层”。

= 3.5 binding mechanism — 绑定机制

The set of three defined connections between the two sets of a dual-set document: (a) the beacon magic (3.6), (b) shared resources (3.9) stored once and referenced by offset, length and digest, and (c) digest alignment of the intermediate representation between the manifest and the PDF set metadata. 双套文档两套之间的三项既定连接：(a) 信标魔数（3.6）； (b) 只存储一份、以偏移、长度与摘要引用的共享资源（3.9）； (c) 中间表示摘要在清单与 PDF 套元数据之间的对齐。

NOTE — Informative alias: “粘合剂” (glue); “粘合剂三件” (the three glue items). 资料性别名：“粘合剂”。

= 3.6 beacon magic — 信标魔数

The 16-octet UOTX magic sequence occurring in the PDF header comment line of a dual-set document, at byte offset 14, immediately following the binary marker required by the applicable PDF/A specification. The beacon magic serves identification only and does not introduce the UOTX set payload. 双套文档 PDF 文件头注释行中的 16 字节 UOTX 魔数序列， 位于字节偏移 14，紧随适用 PDF/A 规范要求的二进制标记之后。 信标魔数仅用于识别，不引入 UOTX 套载荷。

= 3.7 payload magic — 载荷魔数

The 16-octet UOTX magic sequence immediately followed by the ZIP local file header signature #raw("PK\\x03\\x04"), marking the beginning of the UOTX set. In a single-set UOTX document, the payload magic occurs at byte offset 0. 紧随其后为 ZIP 本地文件头签名 #raw("PK\\x03\\x04") 的 16 字节 UOTX 魔数序列，标志 UOTX 套的起始。在单套 UOTX 文档中， 载荷魔数位于字节偏移 0。

= 3.8 shared tail — 共享尾部

The termination structure of a dual-set document in which the PDF cross-reference start offset and end-of-file marker are carried in the comment field of the ZIP end-of-central-directory record, so that both sets are complete within one byte sequence. 双套文档的终止结构：PDF 交叉引用起始偏移与文件结束标记 置于 ZIP 中央目录结束记录的注释字段内，使两套在同一 字节序列内各自完整。

= 3.9 shared resource — 共享资源

A resource, typically an image stream, stored once in one set and referenced from the other set by byte offset, length and SHA-256 digest, without duplication of its byte content. 只在一套中存储一份、由另一套以字节偏移、长度与 SHA-256 摘要引用的资源（通常为图像流），其字节内容不重复存储。

= 3.10 intermediate representation (IR) — 中间表示

The fixed-coordinate document model, serialized as #raw("uotx/document.fb"), consisting of pages (3.12) and boxes (3.11), from which both sets of a dual-set document are generated and against which their mutual consistency is verified by digest. 以 #raw("uotx/document.fb") 序列化的固定坐标文档模型，由页面 （3.12）与盒（3.11）构成；双套文档的两套均由其生成， 二者的一致性以摘要核验。

= 3.11 box — 盒

The atomic layout unit of the intermediate representation, defined by an identifier, a fixed-coordinate rectangle, a kind (text, image, vector or table-cell), and optional text, style, font-size and resource-reference attributes. 中间表示的原子排版单位，由标识符、固定坐标矩形、种类 （文本、图像、矢量或表格单元格）及可选的文本、样式、 字号与资源引用属性定义。

= 3.12 page model — 页面模型

The representation of one page in the intermediate representation, defined by page width and height in fixed-point units (3.13) and an ordered sequence of boxes. 中间表示中一页的表示，由以定点单位（3.13）计的页面 宽度、高度及有序盒序列定义。

= 3.13 fixed coordinate — 固定坐标

A coordinate expressed as an integer number of 1/100 mm units, with origin at the top-left corner of the page, increasing rightward and downward. Floating-point coordinates do not occur in the intermediate representation. 以 1/100 mm 为单位的整数坐标，原点位于页面左上角， 向右、向下递增。中间表示中不出现浮点坐标。

= 3.14 conformance gate — 一致性判定

The mandatory verification procedure applied to each product document, comprising validation of the PDF set against its declared conformance tier by a designated validator and the structural checks defined in WEIF 10003-3. Failure of the gate constitutes failure of the conversion. 对每一产物文档强制执行的核验程序，包括由指定验证器按 所声明等级验证 PDF 套，以及 WEIF 10003-3 定义的结构检查。 一致性判定未通过即转换未通过。

NOTE — Informative alias: “协议闸” (protocol gate). 资料性别名：“协议闸”“闸”。

= 3.15 size reduction — 体积缩减

The reduction of document byte size by defined means, including font subsetting, image re-encoding, resource sharing and metadata compaction, each subject to the conformance gate (3.14). 以既定手段减小文档字节体积，包括字体子集化、图像 重编码、资源共享与元数据紧凑化；每一手段均受 一致性判定（3.14）约束。

NOTE — Informative alias: “瘦身” (slimming). 资料性别名：“瘦身”。

= 3.16 conformance tier — 一致性等级

One of the seven defined declaration classes for the PDF set: PDF/A-3u, PDF/A-3b, PDF/UA-1, PDF/UA-2, PDF/R, PDF/E series and PDF/X, each with its own declaration mechanism and verification method, between which a converter selects per document. PDF 套的七个既定声明类别之一：PDF/A-3u、PDF/A-3b、 PDF/UA-1、PDF/UA-2、PDF/R、PDF/E 系列与 PDF/X； 每一等级有其声明机制与核验方法，转换器逐文档选择等级。

NOTE — Informative alias: “档” (tier). 资料性别名：“档”。

= 3.17 dropped-item declaration — 未保留项声明

The explicit, itemized record of source-document features that are not carried into the product document, including the reason class for each item. Silent omission of content is prohibited. 对未带入产物文档的源文档特性的显式逐项记录，包括每项 的原因类别。禁止静默省略内容。

NOTE — Informative alias: “dropped 申报”. 资料性别名：“dropped”。

= 3.18 preservation mode — 原字节保留模式

A conversion mode in which the source PDF byte sequence is carried unchanged as the PDF set and a UOTX set is appended in parallel arrangement, so that product size exceeds source size only by the size of the appended set. 一种转换模式：源 PDF 字节序列原样作为 PDF 套，UOTX 套 以并列结构附加，产物体积仅比源文件多出附加套的体积。

= 3.19 raster reconstruction — 光栅重建

A conversion mode in which each source page is rendered to a raster image at a declared resolution and re-encoded, without retention of the source text layer or vector content. 一种转换模式：将源文件每页按声明分辨率渲染为光栅图像 并重编码，不保留源文本层与矢量内容。

NOTE — Informative alias: “整页拍照片” (photographing the page). 资料性别名：“光栅路线”。

= 3.20 layout reconstruction — 版式重建

A conversion mode in which the product document is regenerated from extracted text and image content placed at fixed coordinates, approximating the source layout without pixel-level fidelity. 一种转换模式：由提取的文本与图像内容按固定坐标重新 生成产物文档，近似源版式，不保证像素级保真。

= 3.21 keep-if-smaller disposition — 保留较小文件处置

The disposition in which, when a product document is larger than its source document, the source document is retained, the product is discarded, and the disposition is recorded in the conversion report. 当产物文档大于源文档时，保留源文档、舍弃产物，并将该 处置记录于转换报告的处置方式。

= 3.22 converter — 转换器

A processor that accepts a source document and produces a product document in accordance with WEIF 10003-3, including mode selection, tier selection, gate verification and reporting. 接受源文档并按 WEIF 10003-3 生成产物文档的处理器， 包括模式选择、等级选择、一致性判定核验与报告。

= 3.23 parser — 解析器

A processor that reads a UOTX or dual-set document and reports its structure, intermediate representation, text content and conformance status, without modifying the document. 读取 UOTX 或双套文档并报告其结构、中间表示、文本内容 与一致性状态、不修改文档的处理器。

= 3.24 viewer — 查看器

A processor that renders a dual-set or UOTX document for human reading, selecting the set to render according to the trigger rule (3.49). 将双套或 UOTX 文档渲染供人阅读的处理器，按触发规则 （3.49）选择所渲染的套。

= 3.25 conforming file — 一致性文件

A file that satisfies all applicable shall-level requirements for its declared class (dual-set, single-set UOTX, or text transport envelope) in the relevant part of WEIF 10003. 满足 WEIF 10003 相关部中其所声明类别（双套、单套 UOTX 或文本传输信封）全部适用 shall 级要求的文件。

= 3.26 conforming processor — 一致性处理器

A converter, parser or viewer that satisfies all applicable shall-level requirements for its role in WEIF 10003-1 Clause 6. 满足 WEIF 10003-1 第 6 章中其角色全部适用 shall 级要求 的转换器、解析器或查看器。

= 3.27 source document — 源文档

The input document presented to a converter. The compliance of the source document with external specifications is outside the scope of WEIF 10003-3 (see 3.45). 提交给转换器的输入文档。源文档对外部规范的合规性不在 WEIF 10003-3 范围内（见 3.45）。

= 3.28 part — 部件

A named byte stream within an Open Packaging Conventions package, identified by a part name and a content type. 开放打包约定包内具名的字节流，由部件名与内容类型标识。

= 3.29 relationship — 关系

A typed, directed connection from a source part, or from the package, to a target part, recorded in a relationships part (#raw(".rels")) in accordance with the Open Packaging Conventions. 自源部件或包本身指向目标部件的具类型有向连接，按开放 打包约定记录于关系部件（#raw(".rels")）。

= 3.30 manifest — 清单

The part #raw("META-INF/manifest.json"), recording the digest of each part, shared-resource references, the declared profile and the conversion mode, against which package integrity is verified. 部件 #raw("META-INF/manifest.json")，记录各部件摘要、共享资源 引用、所声明的类别与转换模式，包完整性据此核验。

= 3.31 content types part — 内容类型部件

The part #raw("[Content_Types].xml"), declaring the content type of each part in the package in accordance with the Open Packaging Conventions. 部件 #raw("[Content_Types].xml")，按开放打包约定声明包内 各部件的内容类型。

= 3.32 mimetype part — 媒体类型部件

The first part in the UOTX set package, stored without compression, whose content declares the media type of the document. UOTX 套包内的第一个部件，以不压缩方式存储，其内容 声明文档的媒体类型。

= 3.33 fallback rendition — 备用呈现

A pre-rendered rendition of document pages, typically #raw("fallback/page.svg"), carried in the UOTX set for processors that do not interpret the intermediate representation. It may be omitted in size-reduced documents and regenerated from the intermediate representation; it is required in the archive profile (3.34). 文档页面的预渲染呈现（通常为 #raw("fallback/page.svg")）， 载于 UOTX 套内供不解释中间表示的处理器使用。体积缩减 文档可省略并由中间表示再生；档案类别（3.34）中为必备。

= 3.34 archive profile — 档案类别

The profile UOTX/A-1: a set of requirements for long-term preservation of UOTX documents, including self-containment, embedded fonts and colour profiles, deterministic packaging, and prohibition of encryption. 类别 UOTX/A-1：UOTX 文档长期保存的要求集，包括 自包含、字体与色彩配置文件内嵌、确定性打包及禁止加密。

= 3.35 sealed part — 封存部件

A part whose content is encrypted and integrity-protected, readable only upon presentation of a passphrase. A parser without the passphrase shall report the part as locked and shall not simulate successful parsing. 内容经加密与完整性保护、须凭口令读取的部件。无口令的 解析器应将该部件报告为锁定，不得模拟解析成功。

= 3.36 declarative form — 声明式表单

A form definition part (#raw("uotx/forms.xml")) describing fields and constraints without executable script, with field values recorded in a separate part so that filling a form does not modify the intermediate representation. 描述字段与约束、不含可执行脚本的表单定义部件 （#raw("uotx/forms.xml")）；字段值记录于独立部件，填写表单 不修改中间表示。

= 3.37 media part — 媒体部件

An audio or video part accompanied by a media declaration (#raw("uotx/media.xml")) specifying codec, poster image and captions; automatic playback and network access are prohibited by declaration. 附有媒体声明（#raw("uotx/media.xml")）的音频或视频部件， 声明指定编解码器、预览图与字幕；声明禁止自动播放与 网络访问。

= 3.38 signature part — 签章部件

A part (#raw("_xmlsignatures/")) carrying a digital signature over defined package content, in the Open Packaging Conventions signature structure. 载有对既定包内容之数字签名的部件（#raw("_xmlsignatures/")）， 采用开放打包约定的签章结构。

= 3.39 permission declaration — 权限声明

A declarative statement of permitted operations on a document. A permission declaration is not, by itself, an enforcement mechanism, and shall not be represented as one. 关于文档许可操作的声明式陈述。权限声明本身不是强制 执行机制，不得表述为强制机制。

= 3.40 text transport envelope — 文本传输信封

An optional pure-text (UTF-8) serialization of a UOTX document in one of three flavours — plain, transparent (3.41) and exact-reconstruction (3.42) — intended for transport and parsing entry, not as the primary format. UOTX 文档的可选纯文本（UTF-8）序列化，分明文、完全透明 （3.41）与精确重建（3.42）三种形式，用于运输与解析入口， 不作主格式。

NOTE — Informative alias: “纯文本外包装” (plain-text wrapping). 资料性别名：“外包装”。

= 3.41 transparent flavour — 完全透明形式

The text transport flavour in which metadata, part inventory, relationships, intermediate representation, styles, forms and validation rules are expressed in plain text, and only inherently binary content is encoded in base64. 文本传输形式之一：元数据、部件清单、关系、中间表示、 样式、表单与校验规则均以明文表达，仅天然二进制内容 以 base64 编码。

= 3.42 exact-reconstruction flavour — 精确重建形式

The text transport flavour carrying plain-text intermediate representation together with chunked base64 of the original byte sequence, each chunk protected by its digest, permitting byte-identical reconstruction. 文本传输形式之一：载有明文中间表示及原字节序列的分块 base64，每块以摘要保护，可逐字节重建。

= 3.43 product document — 产物文档

The output document produced by a converter, together with its conversion report. 转换器生成的输出文档，及其转换报告。

= 3.44 conversion report — 转换报告

The record accompanying a product document, stating source and product sizes and their ratio, selected mode and tier, parameters, gate result and dropped-item declaration. 随产物文档的记录，陈述源与产物体积及其比例、所选模式 与等级、参数、一致性判定结果与未保留项声明。

= 3.45 source compliance — 源文档合规性

The conformity of a source document with specifications external to WEIF 10003, including PDF/A. Source compliance is the responsibility of the producing process, not of the converter. 源文档对 WEIF 10003 以外规范（包括 PDF/A）的符合性。 源文档合规性的责任归属为生产过程，非转换器。

NOTE — Informative expression: “合规出问题找 syn 家族” （compliance problems belong to the syn family). 资料性表述：“找 syn 家族理论”。

= 3.46 degradation — 降级

The defined, declared reduction of a document feature to a lower fidelity class during conversion. Degradation proceeds only toward lower classes and is recorded in the dropped-item declaration. 转换中将文档特性按既定方式、经声明地降至较低保真 类别。降级只向较低类别进行，并记录于未保留项声明。

= 3.47 provenance — 来源谱系

The verifiable origin and derivation history of document content. Provenance shall not be fabricated: content whose origin is not recorded is declared as not recorded. 文档内容可核验的来源与派生历史。来源谱系不得虚构： 来源未记录的内容应声明为未记录。

= 3.48 extension part — 扩展部件

A part introducing a capability beyond the base format, connected by a relationship (3.29) and ignorable by processors that do not implement the capability, without modification of the intermediate representation. 引入基础格式以外能力的部件，以关系（3.29）连接， 未实现该能力的处理器可忽略之，且不修改中间表示。

NOTE — Informative alias: “结构修复剂” (structural repair agent); “沾点修复剂” (with a little repair agent applied). 资料性别名：“修复剂”。

= 3.49 trigger rule — 触发规则

The rule by which a processor selects the set to interpret: a PDF processor interprets the PDF set from offset 0; a WEIF processor scans for the payload magic and interprets the UOTX set. 处理器选择所解释之套的规则：PDF 处理器自偏移 0 解释 PDF 套；WEIF 处理器扫描载荷魔数并解释 UOTX 套。

NOTE — Informative expression: “触发哪个渲染器哪个就用哪套”. 资料性表述同前。

= 3.50 core engine — 核心引擎

The optional WebAssembly module #raw("engine/core.wasm") carried in the UOTX set, executing with zero imports and therefore zero ambient authority. The core engine is an accelerator; comprehension of the document shall not depend on it. 载于 UOTX 套内的可选 WebAssembly 模块 #raw("engine/core.wasm")，以零导入运行，因而无环境权限。 核心引擎为加速器；文档的理解不得依赖于它。

= 3.51 sandbox host — 沙盒宿主

The host process that instantiates the core engine under defined memory and execution limits and mediates all interaction between the core engine and the document. 在既定内存与执行限额下实例化核心引擎、并中介核心引擎 与文档之间全部交互的宿主进程。

= 3.52 reference parser — 参考解析器

The parser distributed with the specification, samples and acceptance script as the parsing entry point for implementers. 随规范、样本与验收脚本分发、作为实现者解析入口的 解析器。

= 3.53 sample set — 样本集

The defined collection of sample documents covering each document class, tier and disposition, against which acceptance is executed. 覆盖每一文档类别、等级与处置的既定样本文档集合， 验收据此执行。

= 3.54 normative — 规范性

Describing content that forms part of the requirements of a specification and against which conformance is assessed. 描述构成规范要求一部分、一致性据此评定的内容。

= 3.55 informative — 资料性

Describing content provided for comprehension only, containing no requirements and not assessed for conformance. 描述仅供理解、不含要求、不作一致性评定的内容。

= 3.56 conversion mode — 转换模式

One of the defined routes by which a converter (3.22) produces a product document (3.43) from a source document (3.27), including preservation mode (3.18), raster reconstruction (3.19) and layout reconstruction (3.20), selected and declared per document in accordance with WEIF 10003-3. 转换器（3.22）由源文档（3.27）生成产物文档（3.43）的既定 路线之一，包括原字节保留模式（3.18）、光栅重建（3.19）与 版式重建（3.20），按 WEIF 10003-3 逐文档选择并声明。

= 3.57 document class — 文档类别

One of the defined classes of document in the series — dual-set document (3.1), single-set UOTX document, or text transport envelope (3.40) — as declared in the manifest (3.30) and determined by content in accordance with WEIF 10003-2. 本系列既定文档类别之一——双套文档（3.1）、单套 UOTX 文档 或文本传输信封（3.40）——在清单（3.30）中声明，并按 WEIF 10003-2 以内容判定。

= 3.58 embedded font — 内嵌字体

A font face carried within the document itself, as a font part (3.59), so that rendering does not depend on system fonts or on downloading fonts (WEIF 10003-1 8.4). 载于文档自身之内、以字体部件（3.59）承载的字体，使呈现 不依赖系统字体，亦不依赖下载字体（WEIF 10003-1 8.4）。

= 3.59 font part — 字体部件

A part (3.28) under #raw("fonts/") carrying an embedded font (3.58) in WOFF2 format, connected by a relationship (3.29) of type #raw("https://weif.example/font") and registered in the manifest (3.30) by family, style, PostScript name, subset scope, character coverage (3.61), digest and licence. #raw("fonts/") 下以 WOFF2 格式承载内嵌字体（3.58）的部件（3.28）， 以类型为 #raw("https://weif.example/font") 的关系（3.29）连接， 并在清单（3.30）中按字族、样式、PostScript 名称、子集范围、 字符覆盖（3.61）、摘要与许可登记。

= 3.60 font subset — 字体子集

An embedded font (3.58) reduced to the glyphs and layout features required by the characters the face renders in the document, within its registered character coverage (3.61). 内嵌字体（3.58）缩减至该字体在文档中呈现之字符所需的 字形与版式特性，范围限于其登记的字符覆盖（3.61）。

= 3.61 character coverage — 字符覆盖

The set of Unicode code points for which a font part (3.59) actually contains glyphs, registered in the manifest (3.30) as Unicode ranges. Coverage beyond the registered ranges shall not be assumed. 字体部件（3.59）实际含有字形的 Unicode 码位集合，在清单 （3.30）中以 Unicode 区间登记。登记范围以外的覆盖不得假定。

= 3.62 font library — 字体库

The font parts (3.59) of a document in their dual role: rendering of the UOTX set, and resolution of faces named by the PDF set when a PDF processor lacks the face or an edit requires glyphs beyond the subsets embedded in the PDF set (WEIF 10003-1 8.4.4). 文档字体部件（3.59）的双向角色：UOTX 套的呈现，以及当 PDF 处理器缺少 PDF 套所命名字体、或编辑需要超出 PDF 套内嵌 子集的字形时，对该字体的解析（WEIF 10003-1 8.4.4）。

= 3.63 conformance test — 一致性测试

A defined procedure in WEIF 10003-4 that verifies one or more shall-level requirements for a stated role, part, version and, where applicable, conformance tier (3.16), producing a verdict (3.64). WEIF 10003-4 中既定的程序，核验所声明角色、部、版本及 适用时一致性等级（3.16）的一项或多项 shall 级要求，并 产生判定结论（3.64）。

= 3.64 verdict — 判定结论

The outcome of a conformance test (3.63) or test case (3.66): pass, fail, or not applicable, with the reason recorded where the outcome is not pass. A verdict of pass shall not be recorded for a requirement that was not actually verified. 一致性测试（3.63）或测试用例（3.66）的结果：通过、未通过 或不适用；结果非通过时应记录原因。未实际核验的要求不得 记录为通过。

= 3.65 test report — 测试报告

The record evidencing verification under WEIF 10003-4, stating the role, part, version and, where applicable, tier verified, the sample set (3.53) used, and the verdict (3.64) for each test case (3.66). 证明 WEIF 10003-4 之下核验的记录，陈述所核验的角色、部、 版本及适用时的等级、所用样本集（3.53），以及每条测试用例 （3.66）的判定结论（3.64）。

= 3.66 test case — 测试用例

A single executable instance of a conformance test (3.63), with defined input, procedure and expected outcome, traceable to the shall-level requirement it verifies. 一致性测试（3.63）的单个可执行实例，具有既定的输入、程序 与预期结果，可追溯至其所核验的 shall 级要求。

_End of Clause 3 of WEIF 10003-1:2026, first edition. 66 terms._ _WEIF 10003-1:2026 第一版第 3 章完。共 66 条。_

= 4 Notation

== 4.1 Byte offsets

Byte offsets are zero-based counts of octets from the beginning of the file. The notation "\@14" denotes byte offset 14.

字节偏移为自文件起始的零基字节计数。记法“\@14”表示 字节偏移 14。

== 4.2 Coordinates and units

Intermediate-representation coordinates are integers in units of 1/100 mm (3.13). Font sizes are integers in units of 0.1 pt. Resolution is expressed in pixels per inch (ppi). Chroma subsampling is expressed in the conventional ratio notation (e.g. 4:2:2, 4:2:0, 4:4:0).

中间表示坐标为以 1/100 mm 为单位的整数（术语表 3.13）。 字号为以 0.1 pt 为单位的整数。分辨率以每英寸像素 （ppi）表示。色度降采样以常规比例记法表示 （如 4:2:2、4:2:0、4:4:0）。

== 4.3 Digests

Digests are SHA-256 values expressed as 64 lowercase hexadecimal digits. A digest comparison is an equality test on the full value; truncated digests shall not be used for conformance decisions.

摘要为 SHA-256 值，以 64 位小写十六进制数字表示。 摘要比较为全值相等测试；一致性判定不得使用截断摘要。

== 4.4 Magic sequences

The UOTX magic is the 16-octet sequence #raw("55 4F 54 58 00 01 01 00 57 45 49 46 10 03 00 01") ("UOTX", version fields, "WEIF", framework fields). Occurrence of the character string "UOTX" in document content does not constitute a magic sequence.

UOTX 魔数为 16 字节序列 #raw("55 4F 54 58 00 01 01 00 57 45 49 46 10 03 00 01") （“UOTX”、版本字段、“WEIF”、框架字段）。文档内容中 出现字符串“UOTX”不构成魔数序列。

== 4.5 Tables

Dictionary and field structures are specified in tables with the columns: name, type, required, default, description. Tables and figures are numbered consecutively within each part.

字典与字段结构以表规定，列为：名称、类型、必填、 默认值、说明。表与图在每部内连续编号。

= 5 Version designation

== 5.1 Series and part versions

Each part of WEIF 10003 carries an independent version. The edition designation "WEIF 10003-1:2026" denotes the first edition of this part; the corresponding designations of the other parts are WEIF 10003-2:2026, WEIF 10003-3:2026 and WEIF 10003-4:2026. The format designation is registered separately from the part designations: format 1.1 carries the designation "WEIF 10003-1(1.1)", and format 1.3 — in both of its branches — carries the formal designation *"WEIF 10003-2 (1.3)"*. Family version, part version and protocol version (e.g. UOTP) are registered separately and shall not be inferred from one another.

The UOTX format version is designated separately again. Two format versions are designated in this series. Format *1.1* is the unified retrospective designation for every UOTX file produced before format 1.3: such files carry no XML element parts, and their manifests may lack #raw("formatVersion") and #raw("branch") fields; absence of #raw("formatVersion") shall be read as format 1.1. Format *1.3* is the current format version and has, from its first branching, two co-equal branches, neither of which supersedes the other:

+ *UOTX 1.3* — the original branch, without an XML element layer. A UOTX 1.3 file carries no #raw("uotx/document.xml") and no #raw("uotx/PublicRes.xml"); the absence of those parts is the defining property of the branch and is not a defect, an omission or a non-conformance. A format 1.3 file without the XML element layer is therefore conforming as UOTX 1.3, provided its manifest declaration agrees (5.2).
+ *UOTX/X 1.3*, also designated *UOTP/X* — the XML branch, with the XML element layer specified in WEIF 10003-2, 7.9 (#raw("uotx/document.xml") and #raw("uotx/PublicRes.xml"), same-source with the intermediate representation). A file declaring UOTX/X 1.3 without both XML element parts, or with only one of them, is non-conforming. The manifest #raw("branch") value remains #raw("\"UOTX/X\""); UOTP/X is the branch's designation name and carries the formal number 10003-5 in the numbering system below.
The two branches share the container, the intermediate representation, the binding mechanism and every other requirement of this series; they differ only in the presence of the XML element layer and in the manifest declaration of 5.2. The formal designation of a format 1.3 file of either branch is "WEIF 10003-2 (1.3)", distinct from the format 1.1 designation "WEIF 10003-1(1.1)"; the branch is declared separately and shall not be inferred from the designation. No format version 1.2 is designated in this series. The 16-octet magic sequences are unchanged between format 1.1, UOTX 1.3 and UOTX/X 1.3; format version and branch are determined from the manifest and the parts present, not from the magic.

Designations in this family follow a two-series numbering system. The *10003 series* is the document series (series prefix 10, documents); the *12007 series* is the compression-and-encryption series (series prefix 12, compression and encryption). A number, once assigned in either series, shall not be reassigned to a different subject, and the two series shall not be interchanged in declarations:

#table(columns: 3, inset: 5pt, stroke: 0.4pt + luma(160), fill: (x, y) => if y == 0 { rgb("#123A6D") } else if calc.odd(y) { rgb("#EEF3F8") },
  [#text(fill: white, weight: "bold")[Number]],
  [#text(fill: white, weight: "bold")[Series]],
  [#text(fill: white, weight: "bold")[Subject]],
  [WEIF 10003-1(1.1)],
  [10003 document],
  [format 1.1, the unified designation of all pre-1.3 files],
  [WEIF 10003-2 (1.3)],
  [10003 document],
  [format 1.3, both branches; the UOTX 1.3 branch carries this designation],
  [WEIF 10003-5],
  [10003 document],
  [UOTP/X, the UOTX/X 1.3 branch (XML element layer)],
  [12007-3],
  [12007 compression/encryption],
  [#raw(".part") split-volume parts],
  [12007-9],
  [12007 compression/encryption],
  [#raw(".micb") encrypted packages],
)

The parts of this standard (WEIF 10003-1 to 10003-4:2026) are documents of the 10003 series. The #raw(".part") and #raw(".micb") subjects are specified in their own documents under the 12007 series; this part registers their numbers so that a declaration citing them is unambiguous, and does not redefine them.

WEIF 10003 每部携带独立版本。版次标识 “WEIF 10003-1:2026”表示本部第一版；其他部的对应标识为 WEIF 10003-2:2026、10003-3:2026 与 10003-4:2026。格式 标识与部标识分别登记：格式 1.1 的标识为 “WEIF 10003-1(1.1)”，格式 1.3——两分支均然——的正式 编号为 *“WEIF 10003-2 (1.3)”*。家族版本、 部版本与协议版本（如 UOTP）分别登记，不得互相推定。

UOTX 格式版本另行标识。本系列标识两个格式版本。格式 *1.1* 为格式 1.3 之前所产生的一切 UOTX 文件的统一 追溯标识：此类文件不带 XML 元素部件，其清单可缺 #raw("formatVersion") 与 #raw("branch") 字段；#raw("formatVersion") 缺席 应读作格式 1.1。格式 *1.3* 为现行格式版本，自第一次 分支起有两条并列分支，互不取代：(a) *UOTX 1.3*—— 原版分支，无 XML 元素层；不带 #raw("uotx/document.xml") 与 #raw("uotx/PublicRes.xml")，该两部件的缺席是本分支的定义 属性，不是缺陷、遗漏或不一致；故缺 XML 元素层的 格式 1.3 文件，只要清单声明相符（5.2），即作为 UOTX 1.3 一致。(b) *UOTX/X 1.3*，亦称 *UOTP/X*——XML 分支，带 WEIF 10003-2 第 7.9 条规定的 XML 元素层 （#raw("uotx/document.xml") 与 #raw("uotx/PublicRes.xml")，与中间 表示同源）；声明 UOTX/X 1.3 而缺任一 XML 元素部件 （或只带一件）者为不一致。清单 #raw("branch") 值仍为 #raw("\"UOTX/X\"")；UOTP/X 为该分支的编号名称，在下述编号 体系中正式编号 10003-5。两分支共用容器、中间表示、 绑定机制与本系列其余一切要求，仅 XML 元素层之有无与 5.2 清单声明不同。任一分支格式 1.3 文件的正式编号 均为“WEIF 10003-2 (1.3)”，与格式 1.1 的标识 “WEIF 10003-1(1.1)”相区分；分支另行声明，不得由编号 推定。本系列不标识格式版本 1.2。16 字节魔数序列 在格式 1.1、UOTX 1.3 与 UOTX/X 1.3 之间不变；格式 版本与分支由清单及实际部件确定，不由魔数确定。

本家族编号采用双系列编号体系：*10003 系*为文档系 （系列前缀 10，文档），*12007 系*为压缩加密系 （系列前缀 12，压缩与加密）。任一系列编号一经指派， 不得改派他题，两系在声明中不得互换：10003-1(1.1) 为 格式 1.1（1.3 之前一切文件的统一标识）；10003-2 (1.3) 为格式 1.3 两分支，UOTX 1.3 分支携带此编号；10003-5 为 UOTP/X，即 UOTX/X 1.3 分支（XML 元素层）；12007-3 为 #raw(".part") 分片；12007-9 为 #raw(".micb") 加密包。本标准 四部（WEIF 10003-1 至 10003-4:2026）为 10003 系文档。 #raw(".part") 与 #raw(".micb") 在 12007 系各自文件中规定；本部登记 其编号使引用声明无歧义，不重新定义之。

== 5.2 In-file declaration

A conforming file shall declare, in its manifest, the format designation (#raw("weif"): #raw("\"10003-2 (1.3)\"") for format 1.3 of either branch; #raw("\"10003-1(1.1)\"") on format 1.1 files) and, in format 1.3, the branch designation (#raw("branchDesignation"): #raw("\"10003-2 (1.3)\"") for UOTX 1.3, #raw("\"10003-5\"") for UOTP/X, the UOTX/X 1.3 branch), the format version (#raw("formatVersion"): #raw("\"1.3\"") for current files; a file without the field is format 1.1 under 5.1), the document class, the declared conformance tier (where a PDF set is present) and the conversion mode (where the file is a product document). A format 1.3 file shall additionally declare its branch, and the declaration and the parts present shall agree exactly:

#table(columns: 4, inset: 5pt, stroke: 0.4pt + luma(160), fill: (x, y) => if y == 0 { rgb("#123A6D") } else if calc.odd(y) { rgb("#EEF3F8") },
  [#text(fill: white, weight: "bold")[Branch]],
  [#text(fill: white, weight: "bold")[#raw("branch")]],
  [#text(fill: white, weight: "bold")[#raw("xmlElements")]],
  [#text(fill: white, weight: "bold")[XML element parts]],
  [UOTX 1.3],
  [#raw("\"UOTX\"")],
  [#raw("false")],
  [both absent; #raw("xmlReference") and #raw("xmlPublicRes") absent],
  [UOTX/X 1.3],
  [#raw("\"UOTX/X\"")],
  [#raw("true")],
  [both present, named by #raw("xmlReference") and #raw("xmlPublicRes") (WEIF 10003-2, 7.9)],
)

A declaration that disagrees with the parts present — for example #raw("branch: \"UOTX/X\"") or #raw("xmlElements: true") without both parts, or #raw("branch: \"UOTX\"") or #raw("xmlElements: false") with either part present — is non-conforming, and shall not be silently re-read as the other branch. For a format 1.3 file produced before the branching, whose manifest lacks #raw("branch"), the branch shall be read from #raw("xmlElements") and the parts present under the same table: both parts present with #raw("xmlElements: true") reads as UOTX/X 1.3, and both absent reads as UOTX 1.3; such a file is not non-conforming for the missing #raw("branch") field alone, but a producer re-issuing it shall add the declaration. A dual-set document should declare the intermediate-representation digest in both the manifest and the PDF set metadata; where both declarations are present, they shall agree.

一致性文件应在清单中声明格式编号（#raw("weif")：任一分支 格式 1.3 为 #raw("\"10003-2 (1.3)\"")，格式 1.1 文件为 #raw("\"10003-1(1.1)\"")），格式 1.3 并声明分支编号 （#raw("branchDesignation")：UOTX 1.3 为 #raw("\"10003-2 (1.3)\"")， UOTP/X 即 UOTX/X 1.3 分支为 #raw("\"10003-5\"")）、格式版本 （#raw("formatVersion")：现行文件为 #raw("\"1.3\"")；无此字段的文件 依 5.1 为格式 1.1）、文档类别、所声明一致性等级 （有 PDF 套时）与转换模式（文件为产物文档时）。格式 1.3 文件还应声明其分支，声明与实际部件应完全相符： UOTX 1.3 为 #raw("branch: \"UOTX\"")、#raw("xmlElements: false")、 两件 XML 元素部件均缺席且无 #raw("xmlReference")/ #raw("xmlPublicRes")；UOTX/X 1.3 为 #raw("branch: \"UOTX/X\"")、 #raw("xmlElements: true")、两件部件均存在并由 #raw("xmlReference")/#raw("xmlPublicRes") 指名（WEIF 10003-2， 7.9）。声明与实际部件不符者——如声明 #raw("\"UOTX/X\"") 或 #raw("xmlElements: true") 而缺部件，或声明 #raw("\"UOTX\"") 或 #raw("xmlElements: false") 而带任一部件——为不一致，不得 静默改读为另一分支。分支之前产生、清单缺 #raw("branch") 的格式 1.3 文件，分支按上表由 #raw("xmlElements") 与实际 部件读出：两件齐备且 #raw("xmlElements: true") 读作 UOTX/X 1.3，两件均缺席读作 UOTX 1.3；此类文件不因 仅缺 #raw("branch") 字段而不一致，但再发布时生产者应补上 声明。双套文档宜在清单与 PDF 套元数据两处声明中间 表示摘要；两处声明均存在时，二者应一致。

== 5.3 Version evolution

Additive fields may be introduced in the intermediate representation and in extension parts; processors that do not recognize an additive field shall ignore it. Removal or redefinition of a defined field requires a new major version of the affected part.

中间表示与扩展部件可引入附加字段；不识别附加字段的 处理器应忽略之。删除或重定义既定字段，须该部发布 新的主版本。

== 5.4 Reference application naming

The reference on-device authoring application for this series is *UOTP Office* (formerly named UOTX Office; the rename took effect 2026-12-27). The rename changes no format, protocol or conformance requirement: files produced under the former name remain conforming or non-conforming exactly as before, and are designated format 1.1, UOTX 1.3 or UOTX/X 1.3 by 5.1 and 5.2 alone. Producer and reference-application strings in manifests, conversion reports and test reports shall use the current name "UOTP Office"; the former name may appear only in historical records, marked as former.

本系列的参考移动端创作应用为 *UOTP Office*（原名 UOTX Office；更名于 2026-12-27 生效）。更名不改变任何 格式、协议或一致性要求：以原名产生的文件，其一致性 与更名前完全相同，格式标识仅依 5.1 与 5.2 定为 1.1、UOTX 1.3 或 UOTX/X 1.3。 清单、转换报告与测试报告中的生产者与参考应用字符串 应使用现行名称“UOTP Office”；原名仅可出现于历史 记录，并标明为原名。

= 6 Conformance

== 6.1 General

Conformance is claimed per role. A claim shall name the role, the part and its version. The roles are: conforming file (6.2), conforming converter (6.3), conforming parser (6.4) and conforming viewer (6.5). Satisfaction of one role does not imply satisfaction of another.

一致性按角色声明。声明应指明角色、部及其版本。角色为： 一致性文件（6.2）、一致性转换器（6.3）、一致性解析器 （6.4）与一致性查看器（6.5）。满足一种角色不意味着 满足另一种角色。

== 6.2 Conforming file

A conforming dual-set file shall: (a) begin with the PDF header at offset 0; (b) carry the beacon magic at offset 14, unless produced in preservation mode, in which case beacon absence shall be declared in the manifest; (c) carry exactly one payload magic introducing the UOTX set; (d) terminate with the shared tail; (e) contain no embedded-file attachment of either set within the other; (f) satisfy the gate requirements of WEIF 10003-3 for its declared tier. A conforming single-set UOTX file shall begin with the payload magic at offset 0 and shall not claim a PDF-set tier.

一致性双套文件应：(a) 自偏移 0 以 PDF 文件头开始； (b) 在偏移 14 携带信标魔数，除非以原字节保留模式生成， 此时应在清单中声明信标缺席；(c) 恰携带一个引入 UOTX 套的载荷魔数；(d) 以共享尾部终止；(e) 任一套均不作为 嵌入文件附件包含于另一套；(f) 满足 WEIF 10003-3 对其 所声明等级的一致性判定要求。一致性单套 UOTX 文件应自偏移 0 以载荷魔数开始，且不得声明 PDF 套等级。

== 6.3 Conforming converter

A conforming converter shall: (a) select mode and tier per document by the rules of WEIF 10003-3, with manual override available; (b) apply the conformance gate to each product document and declare the result; (c) produce a conversion report and dropped-item declaration for each product document; (d) apply keep-if-smaller disposition when the product is larger than the source, unless the user explicitly directs otherwise; (e) fail explicitly, without producing a product document, for encrypted source documents requiring a passphrase it does not hold. A converter shall not represent structural checks as official validation for tiers without an official validator.

一致性转换器应：(a) 按 WEIF 10003-3 规则逐文档选择模式 与等级，并提供手动覆盖；(b) 对每一产物文档执行 一致性判定并声明结果；(c) 为每一产物文档生成转换报告与未保留 项声明；(d) 产物大于源文件时执行保留较小文件处置，除非 用户明确另行指示；(e) 对需要其未持有之口令的加密源 文档显式失败且不生成产物文档。转换器不得将无官方 验证器等级的结构检查表述为官方验证。

== 6.4 Conforming parser

A conforming parser shall: (a) locate the payload magic by scanning the full byte sequence, not a fixed prefix; (b) distinguish beacon magic from payload magic; (c) verify part digests against the manifest and report mismatch as an error; (d) report gate status per tier, marking legacy declarations as legacy and conflicting tiers as branched, without representing either as passing; (e) report sealed parts as locked in the absence of a passphrase, and shall not simulate successful parsing; (f) exit with a defined status code distinguishing success, structural failure, gate failure and locked content.

一致性解析器应：(a) 扫描完整字节序列定位载荷魔数， 而非固定前缀；(b) 区分信标魔数与载荷魔数；(c) 按清单 核验部件摘要，不符报告为错误；(d) 逐等级报告一致性判定状态， 历史声明标为历史、冲突等级标为分流，均不得表述为 通过；(e) 无口令时将封存部件报告为锁定，不得模拟 解析成功；(f) 以既定状态码退出，区分成功、结构失败、 一致性判定失败与锁定内容。

== 6.5 Conforming viewer

A conforming viewer shall: (a) select the set to render by the trigger rule; (b) render the PDF set at a resolution sufficient for reading, and should render at not less than approximately 212 ppi equivalent with zoom; (c) indicate, for single-set documents, the absence of the other set explicitly; (d) perform parsing locally and shall not transmit the document to a remote service as a condition of viewing, unless the user explicitly directs otherwise.

一致性查看器应：(a) 按触发规则选择所渲染的套； (b) 以足以阅读的分辨率渲染 PDF 套，宜不低于约 212 ppi 等效并提供缩放；(c) 对单套文档显式指明另一套缺席； (d) 本地解析，不得以将文档传输至远程服务作为查看 条件，除非用户明确另行指示。

== 6.6 Claims

A conformance claim shall not extend beyond the role, part, version and tier actually verified. In particular, a passing gate result for the product document is not a claim about source compliance, and structural checks for PDF/E series and PDF/X are not claims of official validation.

一致性声明不得超出实际核验的角色、部、版本与等级。 特别地，产物文档一致性判定通过不是关于源文档合规性的声明； PDF/E 系列与 PDF/X 的结构检查不是官方验证的声明。

== 6.7 Verification

Conformance of a file, converter, parser or viewer to this part is verified by the conformance tests (3.63) of WEIF 10003-4, executed against the sample set (3.53) where applicable, and is evidenced by a test report (3.65) stating the role, part, version and, where applicable, tier verified, together with the verdict (3.64) for each test case. A claim unsupported by such a report shall be presented as unverified.

文件、转换器、解析器或查看器对本部的一致性，由 WEIF 10003-4 的一致性测试（3.63）核验，适用时对样本集 （3.53）执行，并以测试报告（3.65）为据，报告应陈述所 核验的角色、部、版本及适用时的等级，以及每条测试用例 的判定结论（3.64）。无此报告支持的声明应表述为未经核验。

= 7 Dual-set model

== 7.1 General

The dual-set model places two complete document sets in parallel arrangement. The PDF set carries ecosystem compatibility and archival qualification through its declared tier; the UOTX set carries the fixed-coordinate intermediate representation, the package structure and extension parts. Long-term preservation qualification obtained by the PDF set under ISO 19005 extends, by physical co-location in one file, to the preservation of the UOTX set bytes; this clause makes no claim that the UOTX set thereby conforms to ISO 19005.

双套模型将两套完整文档集以并列结构放置。PDF 套以其 所声明等级承载生态兼容与档案资格；UOTX 套承载固定 坐标中间表示、包结构与扩展部件。PDF 套依 ISO 19005 取得的长期保存资格，凭借同处一文件的物理共置，延伸 至 UOTX 套字节的保存；本条不声称 UOTX 套因此符合 ISO 19005。

== 7.2 Trigger rule

A PDF processor interprets the PDF set from offset 0 and ignores the UOTX set. A WEIF processor scans for the payload magic and interprets the UOTX set; the beacon magic, where present, identifies the document as dual-set before the payload is reached. File-name suffix is not determinative: the same byte sequence may be named with either suffix, and processors should determine class by content.

PDF 处理器自偏移 0 解释 PDF 套并忽略 UOTX 套。WEIF 处理器扫描载荷魔数并解释 UOTX 套；信标魔数存在时， 在到达载荷之前即标识文档为双套。文件名后缀不具决定 性：同一字节序列可冠以任一后缀，处理器宜按内容判定 类别。

== 7.3 Editing and synchronization

Editing operates on the single intermediate representation shared by both sets. Upon edit, both sets shall be regenerated from the edited representation, and digest alignment (3.5(c)) shall be re-established. Independent editing of one set without regeneration of the other produces a non-conforming file.

编辑作用于两套共享的单一中间表示。编辑后，两套应由 编辑后的表示重新生成，并重新建立摘要对齐（3.5(c)）。 独立编辑一套而不重新生成另一套，产生不一致文件。

== 7.4 Size relationship

No fixed size ratio between source and product is guaranteed by this part. Size outcomes are measured per document and declared in the conversion report. Measured data are informative and are recorded in annexes of WEIF 10003-3, not in normative clauses.

本部不保证源与产物之间的固定体积比例。体积结果逐 文档实测并声明于转换报告。实测数据为资料性，记录于 WEIF 10003-3 附录，不进入规范性条款。

== 7.5 Zero-rasterization principle

Conversion and editing under this series change container and structure, not the nature of the content. Text that is text in the source shall remain text, vector artwork and table design shall remain vector and structural, and content that is raster in the source shall remain raster: no conforming process shall rasterize a page, a text run, a table or a design element that was not raster in the source. The detailed rule, its tier consequences and its declarations are specified in WEIF 10003-3, Clause 6. Display rendering at any resolution, including a 300 ppi display slice, is presentation only and does not alter the file.

本系列之下的转换与编辑改变容器与结构，不改变内容的 性质。源中为文字者应仍为文字，矢量图稿与表格设计应 仍为矢量与结构，源中为光栅者应仍为光栅：一致性过程 不得将源中非光栅的页面、文本串、表格或设计元素 光栅化。详细规则、其等级后果与声明见 WEIF 10003-3 第 6 章。任意分辨率的显示渲染，包括 300 ppi 显示切片， 仅为呈现，不改变文件。

= 8 Extension mechanism

== 8.1 General

Capabilities beyond the base format — declarative forms, media, signatures, permissions, archive profile — are introduced as extension parts connected by relationships. Extension shall not modify the intermediate representation. A processor that does not implement an extension capability shall ignore its parts and shall continue to interpret the base document.

基础格式以外的能力——声明式表单、媒体、签章、权限、 档案类别——以关系连接的扩展部件引入。扩展不得修改 中间表示。未实现某扩展能力的处理器应忽略其部件， 并继续解释基础文档。

== 8.2 Form values and signature validity

Form field values are recorded in a part separate from the form definition. Filling a form after signature invalidates the signature state; a processor shall report such a signature as stale rather than valid.

表单字段值记录于与表单定义分离的部件。签章后填写 表单使签章状态失效；处理器应将此类签章报告为过期， 而非有效。

== 8.3 Media constraints

Media parts shall declare codec, poster image and captions. Automatic playback and network access shall be prohibited by declaration. Codecs outside the declared whitelist shall be rejected or reported, not silently played.

媒体部件应声明编解码器、预览图与字幕。声明应禁止 自动播放与网络访问。白名单外编解码器应拒绝或报告， 不得静默播放。

== 8.4 Embedded fonts

=== 8.4.1 General

An embedded font (3.58) is carried as a font part (3.59) under #raw("fonts/"), connected by relationships of type #raw("https://weif.example/font") and registered in the manifest. The font part format is WOFF2 (Clause 2); its content type is #raw("font/woff2"). A producer should embed a subset (3.60) of every face used by either set, so that rendering does not depend on system fonts or on downloading fonts. A document claiming the archive profile (3.34) shall embed every face it uses. The detailed part naming and package placement are specified in WEIF 10003-2; this clause specifies the framework obligations common to all parts.

内嵌字体（3.58）以 #raw("fonts/") 下的字体部件（3.59）承载， 以类型为 #raw("https://weif.example/font") 的关系连接，并在清单 中登记。字体部件格式为 WOFF2（第 2 章），内容类型为 #raw("font/woff2")。生产者宜内嵌任一套所用每种字体的子集 （3.60），使呈现不依赖系统字体，亦不依赖下载字体。 声称档案类别（3.34）的文档应内嵌其所用的每种字体。 部件命名与包内位置的细节见 WEIF 10003-2；本条规定 全系列共同的框架义务。

=== 8.4.2 Relationships and manifest registration

Each font part shall be declared by a relationship of type #raw("https://weif.example/font") in the package relationships and in the relationships of the intermediate representation part, and shall be registered in the manifest with at least the following fields:

#table(columns: 5, inset: 5pt, stroke: 0.4pt + luma(160), fill: (x, y) => if y == 0 { rgb("#123A6D") } else if calc.odd(y) { rgb("#EEF3F8") },
  [#text(fill: white, weight: "bold")[Field]],
  [#text(fill: white, weight: "bold")[Type]],
  [#text(fill: white, weight: "bold")[Required]],
  [#text(fill: white, weight: "bold")[Default]],
  [#text(fill: white, weight: "bold")[Description]],
  [part],
  [string],
  [yes],
  [—],
  [Font part name under #raw("fonts/")],
  [family],
  [string],
  [yes],
  [—],
  [Font family name],
  [style],
  [string],
  [yes],
  [—],
  [Style within the family (e.g. Bold, Italic)],
  [postScriptName],
  [string],
  [yes],
  [—],
  [PostScript name of the face],
  [format],
  [string],
  [yes],
  [—],
  [Font part format (#raw("woff2"))],
  [subsetScope],
  [string],
  [yes],
  [—],
  [Subset scope declared by the producer],
  [coverageRanges],
  [array of string],
  [yes],
  [—],
  [Character coverage (3.61) as Unicode ranges],
  [sha256],
  [string],
  [yes],
  [—],
  [SHA-256 digest of the font part (4.3)],
  [license],
  [string],
  [yes],
  [—],
  [Licence under which the face is embedded],
)

每一字体部件应在包关系与中间表示部件的关系中以类型为 #raw("https://weif.example/font") 的关系声明，并应在清单中登记， 至少包含上表字段：部件名、字族、样式、PostScript 名称、 格式、子集范围、字符覆盖（3.61，Unicode 区间）、部件 SHA-256 摘要（4.3）与内嵌所依据的许可。

=== 8.4.3 Subsetting and coverage

A font subset shall contain the glyphs for every character of the document that the face renders in either set, together with the layout features those characters require. The registered coverage ranges shall state the coverage actually present in the subset; coverage beyond the registered ranges shall not be assumed by any processor. A producer shall not register coverage it has not embedded.

字体子集应包含该字体在任一套中呈现的文档全部字符的 字形，以及这些字符所需的版式特性。登记的覆盖区间应 陈述子集中实际存在的覆盖；任何处理器不得假定登记范围 以外的覆盖。生产者不得登记其未内嵌的覆盖。

=== 8.4.4 Dual role: UOTX rendering and PDF font library

Font parts serve two roles, forming the font library (3.62) of the document: (a) rendering of the UOTX set, for which a viewer or parser should resolve each face from the font parts before any system font; and (b) a font library for the PDF set — when a PDF processor lacks a face named by the PDF set, or an edit requires glyphs beyond the subsets embedded in the PDF set, the processor may resolve the face from the font parts by PostScript name, or failing that by family and style, within the registered coverage. Resolution from the font library shall not modify the PDF set bytes of a dual-set document except by regeneration under 7.3.

字体部件承担双向角色，构成文档的字体库（3.62）： (a) UOTX 套的呈现，查看器或解析器宜先自字体部件解析 每种字体，再考虑系统字体；(b) PDF 套的字体库——当 PDF 处理器缺少 PDF 套所命名的字体，或编辑需要超出 PDF 套 内嵌子集的字形时，处理器可在登记覆盖范围内，按 PostScript 名称、或在其缺失时按字族与样式，自字体部件 解析该字体。自字体库解析不得修改双套文档的 PDF 套 字节，除非按 7.3 重新生成。

=== 8.4.5 Licence

Licence texts for embedded faces shall travel with the font parts, as parts under #raw("fonts/"). Only faces whose licence permits embedding and redistribution shall be embedded. Where a face used by the document may not be embedded, the producer shall declare the omission and the affected face in the manifest, and shall not substitute a different face silently; any substitute face shall be declared as a substitute.

内嵌字体的许可文本应作为 #raw("fonts/") 下的部件随字体部件 同行。仅许可允许内嵌与再分发的字体方可内嵌。文档所用 字体不得内嵌时，生产者应在清单中声明该省略及所涉字体， 且不得静默替换为其他字体；任何替代字体应声明为替代。

=== 8.4.6 Missing glyphs and fallback

Where a character required for rendering lies outside the registered coverage of every embedded face of the required family and style, a viewer should fall back to a system font and should indicate the fallback; it shall not download fonts as a condition of viewing unless the user explicitly directs otherwise, and shall not render a missing glyph as if it were the required character. Conversion-time handling of faces that cannot be embedded is specified in WEIF 10003-3, and verification of this clause in WEIF 10003-4.

呈现所需字符位于所需字族与样式全部内嵌字体的登记覆盖 之外时，查看器宜回退至系统字体并宜指明该回退；不得以 下载字体作为查看条件，除非用户明确另行指示；不得将 缺失字形呈现为所需字符。不得内嵌字体的转换期处理见 WEIF 10003-3，本条的核验见 WEIF 10003-4。

= 9 Security and permission declarations

== 9.1 General

Security mechanisms in this series are: sealed parts (encryption with integrity protection), signature parts, and permission declarations. Each mechanism's limits shall be declared where it is specified.

本系列的安全机制为：封存部件（加密加完整性保护）、 签章部件与权限声明。每一机制的限度应在规定处声明。

== 9.2 Archive profile and encryption

A document claiming the archive profile UOTX/A-1 shall not contain sealed parts. Archival qualification and encryption are mutually exclusive in this series: the archive profile (signed, never encrypted) and the sealed profile are distinct declarations, and a document shall not claim both.

声称档案类别 UOTX/A-1 的文档不得包含封存部件。档案 资格与加密在本系列中互斥：档案类别（可签、永不加密） 与封存类别为不同声明，文档不得同时声称二者。

== 9.3 Permission declarations

A permission declaration states permitted operations. It is not an enforcement mechanism (3.39). Processors should honour permission declarations; a processor shall not represent a permission declaration as cryptographic protection.

权限声明陈述许可操作。它不是强制执行机制 （术语表 3.39）。处理器宜遵守权限声明；处理器不得将 权限声明表述为密码学保护。

== 9.4 Signature limits

Signature parts in this edition provide integrity and origin evidence within the package structure. Certificate-chain validation and trusted timestamping are not specified in this edition (see 1.3(c)); a processor shall not represent a signature under this part as judicial-grade non-repudiation.

本版签章部件在包结构内提供完整性与来源证据。证书链 验证与可信时间戳本版未规定（见 1.3(c)）；处理器不得 将本部之下的签章表述为司法级不可否认。

= Annex A (informative) Family membership and division of labour

#table(columns: 4, inset: 5pt, stroke: 0.4pt + luma(160), fill: (x, y) => if y == 0 { rgb("#123A6D") } else if calc.odd(y) { rgb("#EEF3F8") },
  [#text(fill: white, weight: "bold")[Matter]],
  [#text(fill: white, weight: "bold")[WEIF / UOTP]],
  [#text(fill: white, weight: "bold")[synss family]],
  [#text(fill: white, weight: "bold")[whif family]],
  [Dual-set conversion],
  [responsible],
  [—],
  [—],
  [Product gate declaration],
  [responsible],
  [—],
  [—],
  [Source compliance and repair],
  [—],
  [responsible],
  [—],
  [Raster and size-reduction routes],
  [adopted, restated],
  [—],
  [origin],
  [Sample acceptance],
  [may borrow samples],
  [—],
  [origin],
)

#table(columns: 4, inset: 5pt, stroke: 0.4pt + luma(160), fill: (x, y) => if y == 0 { rgb("#123A6D") } else if calc.odd(y) { rgb("#EEF3F8") },
  [#text(fill: white, weight: "bold")[事项]],
  [#text(fill: white, weight: "bold")[WEIF / UOTP]],
  [#text(fill: white, weight: "bold")[synss 家族]],
  [#text(fill: white, weight: "bold")[whif 家族]],
  [双套转换],
  [负责],
  [—],
  [—],
  [产物一致性判定声明],
  [负责],
  [—],
  [—],
  [源文档合规性与修复],
  [—],
  [负责],
  [—],
  [光栅与体积缩减路线],
  [采用并重述],
  [—],
  [源头],
  [样本验收],
  [可借样本],
  [—],
  [源头],
)

= Annex B (informative) Relationship to XPS and PDF

The UOTX set adopts the container and fixed-coordinate discipline of XPS — ZIP package, relationship graph, absolute placement — without adopting its application ecosystem. The PDF set adopts the PDF ecosystem without requiring the UOTX set to inherit PDF internal complexity. Neither adoption is a claim of conformance to the XPS specification.

UOTX 套采用 XPS 的容器与固定坐标纪律——ZIP 包、关系图、 绝对定位——而不采用其应用生态。PDF 套采用 PDF 生态， 而不要求 UOTX 套继承 PDF 内部复杂性。两种采用均不构成 对 XPS 规范的一致性声明。

= 9 WEIF 1.5 修订（10031-1，现行）

== 9.1 编号沿革与现行编号

编号沿革：10003-1 为格式 1.1；10003-2 为格式 1.3 主场； 10003-5 为 UOTX/X 旧编号，现行迭代为 10031-3 独立协议；*10031-1 为 WEIF 1.5 现行主场*。清单 #raw("formatVersion") 应为 #raw("1.5")，#raw("weif") 应为 #raw("10031-1(1.5)")，#raw("branchDesignation") 应为 #raw("10031-1 (1.5)")，分支由 #raw("branch") 字段区分（UOTX 或 UOTX/X）。旧 1.3 与 1.1 文件应仍可打开，保存时升级 1.5。

== 9.2 混合固定式

图片应以坐标固定为刚体障碍物，不可拖拽，位置只由坐标 数值设定；文字流式绕排让路，裁决权在固定层。全局障碍物 占用图两阶段通行：固定层先冻结注册，流式层扫描线区间 减法。流式内容应包入明确边界的流式容器，页面永远固定 坐标。单向依赖链为固定、浮动排斥体、流式容器、随流 锚定，后层只避让，不应改前层坐标。排斥与叠加双模式 互斥。

== 9.3 双套哈希校验锁

写完或编辑完保存落盘时，应重算并覆盖改写原 SHA-256， 不留旧哈希。PDF 套 XMP 与 UOTX 套清单应双写 IR 摘要、 PDF 套摘要、UOTX 部件摘要三方对齐。打开时校验不一致 应第一时间预警；IR 完好时应可一键从无损 IR 修复重生 PDF 套并重新封印。偏移量、魔数信标与 ZIP 中央目录相对 偏移每次应精确重算。

== 9.4 参考应用架构

参考应用界面按钮应相互独立，只发命令不改数据，核心为 唯一真相。排版核心接口为 Rust 与 WebAssembly，Typst 作 排版芯；未真嵌入时应如实申报，不应冒充。

== 9.5 独立协议

UOTX/X（10031-3，旧10003-5）、part 分卷（12007-3）、micb 加密封装 （12007-9）为独立协议，单独成文，只写各自格式，不串 主场正文；引用同样的国际标准体例、标志、字体与双套 交付。

= Bibliography

- ECMA-388, _Open XML Paper Specification_ (XPS), for the fixed-coordinate page model adopted in Annex B.
- ISO 19005-1, ISO 19005-2 and ISO 19005-4, _Document management — Electronic document file format for long-term preservation_ (PDF/A-1, PDF/A-2 and PDF/A-4), for the archive-profile context of 9.2.
- SIL Open Font License 1.1, as an example of a font licence permitting embedding and redistribution (8.4.5).
_End of WEIF 10003-1:2026, first edition._ _WEIF 10003-1:2026 第一版完。_

#align(center)[— End of WEIF 10003-1:2026, first edition —]
