
// Typography system (GB + ISO publication conventions, local substitutes declared):
//   EN headings/clause numbers (ISO 32000-2 actual: Cambria-class serif bold):
//     Noto Serif Bold (local sturdy-serif substitute; no Caladea/Cambria locally, declared)
//   EN body (ISO 32000-2 actual: Cambria-class serif): Noto Serif (same substitute, declared)
//   ZH headings/clause numbers (GB 黑体): Noto Sans CJK SC Bold (local 黑体 substitute)
//   ZH body (GB 宋体/仿宋): Noto Serif CJK SC (local 宋体 substitute; no FangSong locally, declared)
//   code: Liberation Mono (Courier metric-compatible)
#set document(title: "WEIF 10003-3:2026(E/ZH) WebAssembly Engine Interface Framework — Part 3: UOTP conversion protocol",
  author: "WebAssembly Engine Interface Framework (WEIF)")
#set page(paper: "a4", margin: (top: 22mm, bottom: 20mm, left: 20mm, right: 20mm),
  header: context if counter(page).get().first() > 1 [
    #set text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 8pt, weight: "bold", fill: rgb("#123A6D"))
    WEIF 10003-3:2026(E/ZH) #h(1fr) #text(weight: "regular", fill: luma(90))[International Standard — First edition]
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
  #text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 14pt, weight: "bold", stretch: 75%, tracking: 2pt, fill: rgb("#123A6D"))[WEIF 10003-3:2026(E/ZH)]
  #v(6mm) #line(length: 55%, stroke: 1.4pt + rgb("#123A6D"))
  #v(10mm)
  #text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 24pt, weight: "bold", stretch: 87.5%)[WebAssembly Engine\ Interface Framework]
  #v(5mm) #text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 16pt, weight: "bold")[Part 3: UOTP conversion protocol]
  #v(10mm)
  #text(font: ("Noto Sans CJK SC", "Noto Serif"), size: 19pt, weight: "bold")[WebAssembly 引擎接口框架]
  #v(5mm) #text(font: ("Noto Sans CJK SC", "Noto Serif"), size: 14pt, weight: "bold")[第 3 部：UOTP 转换协议]
  #v(9mm)
  #box(stroke: 1pt + rgb("#123A6D"), inset: 10pt)[
    #text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 11pt, weight: "bold")[INTERNATIONAL STANDARD\ 国际标准]
    #v(3pt) #text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 10pt)[WEIF 1.5 修订版 · WEIF 10031-1 (1.5) 现行 · UOTX/X · 2026-12-27]]
  #v(6mm)
  #text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 9.5pt, fill: luma(70))[
    WEIF 10003 series, Part 3 of 4 — 10003-1 Framework · 10003-2 UOTX format · 10003-4 Conformance testing\
    WEIF 10003 系列四部之第 3 部 — 10003-1 框架 · 10003-2 UOTX 格式 · 10003-4 一致性测试]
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

The WEIF 10003 series defines a document format family built on three established foundations: the Open Packaging Conventions container, the fixed-coordinate page model of XPS, and the PDF document ecosystem. The series is organized in four parts: WEIF 10003-1, Framework; WEIF 10003-2, UOTX format; WEIF 10003-3, UOTP conversion protocol (this part); WEIF 10003-4, Conformance testing. This part carries the conversion content of the UOTP draft protocol of 2026-12-27 into standard form; where this part and that draft differ, this part prevails for conformance purposes.

WEIF 10003 系列定义一个文档格式家族，建立于三项既有基础 之上：开放打包约定容器、XPS 的固定坐标页面模型，以及 PDF 文档生态。本系列分四部：10003-1 框架、10003-2 UOTX 格式、10003-3 UOTP 转换协议（本部）、10003-4 一致性测试。 本部将 2026-12-27 UOTP 协议草案的转换内容转为标准形式； 本部与该草案不一致时，一致性判定以本部为准。

This first edition of WEIF 10003-3 is published together with the first editions of WEIF 10003-1, WEIF 10003-2 and WEIF 10003-4, all dated 2026. A reference in this part to another part of the series is a reference to that part's 2026 edition unless otherwise stated. Clause 3 of WEIF 10003-1 gives the terms and definitions for the whole series; this part applies those terms without redefinition, and the terms specific to this part are defined in Clause 3 of this part continuing the series numbering. WEIF 10003-3 第一版与 WEIF 10003-1、10003-2、10003-4 第一版同于 2026 年发布。本部对本系列其他部的引用， 除另有说明外，指该部 2026 年版。WEIF 10003-1 第 3 章 给出全系列的术语和定义；本部应用这些术语而不重新 定义，本部特有的术语在本部第 3 章中续系列编号定义。

UOTP is the first protocol member of the WEIF family. Its full name is Universal Open Typesetting Protocol. Earlier candidate names for the protocol are withdrawn and shall not be used in conformance claims. The WEIF family is a distinct family: it is neither a member of the synss family nor of the whif family, and this part incorporates no normative text of those families (see WEIF 10003-1, 0.2).

UOTP 为 WEIF 家族首个协议成员，全称 Universal Open Typesetting Protocol。此前协议候选名均已作废，不得用于 一致性声明。WEIF 家族为独立家族：既不是 synss 家族成员， 也不是 whif 家族成员，本部不并入该两家族的规范性文本 （见 WEIF 10003-1，0.2）。

= Introduction （资料性）

== 0.1 Purpose of conversion

Conversion under this part takes a source PDF document and produces a dual-set product document (WEIF 10003-1, Clause 3): a PDF set first, interpretable by existing PDF processors, and a UOTX set in parallel arrangement, interpretable by WEIF processors. Conversion pursues three outcomes jointly: a product smaller than the source where measurement so shows, a product openable by PDF processors, and a product that passes the conformance gate (Clause 10) for its declared tier so that it qualifies for long-term preservation. No one of the three outcomes substitutes for another: in particular, size reduction obtained by violating the declared tier is not a successful conversion.

本部之下的转换接受源 PDF 文档，生成双套产物文档 （WEIF 10003-1 第 3 章）：PDF 套在前，可由既有 PDF 处理器解释；UOTX 套以并列结构随后，可由 WEIF 处理器 解释。转换共同追求三项结果：实测显示产物小于源文件、 产物可由 PDF 处理器打开、产物通过其所声明等级的 一致性判定（第 10 章）从而具备长期保存资格。三项结果 互不替代：特别地，以违背所声明等级换取的体积缩减 不构成成功转换。

== 0.2 Discipline and route

The conversion discipline of this part — mandatory gate, declared degradation, non-fabrication of provenance and of text, and a defined tier matrix — follows the conformance discipline originating in the synss family. The conversion routes of this part — measured size reduction with keep-if-smaller disposition, the pure-raster route, and sample-based acceptance — follow the size-reduction and raster routes originating in the whif family. Both are restated in this part in its own terms; neither is invoked by reference to the originating family's text, and a converter conforming to this part does not call members of either family to complete a conversion.

本部的转换纪律——强制一致性判定、声明式降级、来源 谱系与文本不得虚构、既定等级矩阵——遵循源自 synss 家族的一致性纪律。本部的转换路线——实测体积缩减与 保留较小文件处置、纯光栅路线、样本验收——遵循源自 whif 家族的体积缩减与光栅重建路线。二者均在本部以 自身条文重述；均不以引用源家族文本的方式援引，符合 本部的转换器不调用任一家族的成员完成转换。

== 0.3 Measured basis

The requirements of this part were exercised before drafting by a batch converter converting PDF documents to dual-set products across all seven tiers, and by an on-device authoring application UOTP Office (formerly UOTX Office) implementing the conversion modes and the three raster classes of Clause 7. Measured outcomes, including cases in which the product was larger than the source, are recorded in Annex A. Measured data are informative: they neither relax a shall-level requirement nor guarantee a size ratio for any other document (WEIF 10003-1, 7.4).

本部要求在起草前已经实测：批量转换器将 PDF 文档跨 全部七个等级转换为双套产物；设备端创作应用实现了 三种转换模式与第 7 章的三个光栅类别。实测结果， 包括产物大于源文件的个案，记录于附录 A。实测数据 为资料性：既不放宽 shall 级要求，也不保证任何其他 文档的体积比例（WEIF 10003-1，7.4）。

= 1 Scope

== 1.1 General

This part of WEIF 10003 specifies the UOTP conversion protocol: acceptance and preflight classification of source documents, conversion modes, the zero-rasterization rule, existing-raster image parameters, the conformance-tier matrix, product construction obligations, the conformance gate, the dropped-item declaration, size measurement and reporting, keep-if-smaller disposition, and batch conversion. The dual-set model and conformance roles are specified in WEIF 10003-1; the file format of the product document is specified in WEIF 10003-2; conformance testing is specified in WEIF 10003-4.

本部规定 UOTP 转换协议：源文档的接受与预检分类、 转换模式、零光栅化规则、既有光栅图像参数、 一致性等级矩阵、产物构建义务、 一致性判定、未保留项声明、体积实测与报告、保留较小 文件处置，以及批量转换。双套模型与一致性角色见 WEIF 10003-1；产物文档的文件格式见 WEIF 10003-2； 一致性测试见 WEIF 10003-4。

== 1.2 Applicability

This part applies to converters that accept a PDF source document — text-based, mixed text and image, scanned raster, or complex vector — and produce a single-file dual-set product document, singly or in batch. It applies to desktop, server and on-device converters alike; a converter unable to execute a requirement of this part in its environment shall declare that limitation and shall not claim the corresponding conformance (see 14.2).

本部适用于接受 PDF 源文档——文本型、图文混排、扫描 光栅或复杂矢量——并生成单文件双套产物文档的转换器， 单件或批量均可。本部同等适用于桌面、服务器与设备端 转换器；转换器在其环境中无法执行本部某项要求时， 应声明该限度，且不得声称相应一致性（见 14.2）。

== 1.3 Exclusions

This part does not specify: (a) source compliance or its repair (see 4.3); (b) the internal structure of the UOTX set beyond the construction obligations of Clause 9, which is governed by WEIF 10003-2; (c) conversion from source formats other than PDF; (d) printing; (e) certificate-chain and timestamping policy for signatures carried in extension parts, which is reserved for a future part.

本部不规定：(a) 源文档合规性及其修复（见 4.3）； (b) UOTX 套除第 9 章构建义务以外的内部结构，其由 WEIF 10003-2 管辖；(c) PDF 以外源格式的转换； (d) 打印；(e) 扩展部件所载签章的证书链与时间戳策略， 留待后续部。

= 2 Normative references

The following documents are referred to in the text in such a way that some or all of their content constitutes requirements of this document. For dated references, only the edition cited applies. For undated references, the latest edition of the referenced document (including any amendments) applies.

下列文件在正文中被引用的方式使其部分或全部内容构成 本文件的要求。注日期的引用，仅所引版本适用；不注日期 的引用，其最新版本（包括修订）适用。

- WEIF 10003-1, _WebAssembly Engine Interface Framework — Part 1: Framework_ (terms, dual-set model, conformance roles).
- WEIF 10003-2, _Part 2: UOTX format_ (package, intermediate representation, manifest, extension parts).
- ISO 32000-2:2020, _Document management — Portable document format — Part 2: PDF 2.0_.
- ISO 19005-3, _Document management — Electronic document file format for long-term preservation — Part 3_ (PDF/A-3, including levels 3b and 3u).
- ISO 14289-1 (PDF/UA-1); ISO 14289-2 (PDF/UA-2).
- ISO 24517-1 (PDF/E-1), for the PDF/E series tier declaration basis (see 8.7).
- ISO/IEC 29500-2, _Open Packaging Conventions_.
- FIPS 180-4, _Secure Hash Standard_ (SHA-256).
NOTE — PDF/R and PDF/X subset specifications are referenced in 8.6 and 8.8 with their verification status declared. At the time of writing no official validator exists for the PDF/R, PDF/E series or PDF/X tiers, and this part shall not represent structural checks for those tiers as official validation. 注：PDF/R 与 PDF/X 子集规范在 8.6 与 8.8 中 引用并声明其核验状态。截至起草时，PDF/R、PDF/E 系列 与 PDF/X 等级无官方验证器，本部不得将该三等级的 结构检查表述为官方验证。

= 3 Terms and definitions

For the purposes of this document, the terms and definitions given in WEIF 10003-1, Clause 3, apply. This part does not redefine them. The terms principally used in this part are listed in Table 1 with their defining clause; a term used in a normative clause of this part and defined neither in WEIF 10003-1, Clause 3, nor in this clause constitutes a defect in this document.

本文件使用 WEIF 10003-1 第 3 章给出的术语和定义， 本部不重新定义。本部主要使用的术语列于表 1 并注明 其定义条款；本部规范性条款中使用而未在 WEIF 10003-1 第 3 章或本章定义的术语，构成文件缺陷。

#table(columns: 2, inset: 5pt, stroke: 0.4pt + luma(160), fill: (x, y) => if y == 0 { rgb("#123A6D") } else if calc.odd(y) { rgb("#EEF3F8") },
  [#text(fill: white, weight: "bold")[Term 术语]],
  [#text(fill: white, weight: "bold")[Defined in 定义于]],
  [dual-set document 双套文档],
  [WEIF 10003-1, 3.1],
  [PDF set / UOTX set PDF 套 / UOTX 套],
  [WEIF 10003-1, 3.2 / 3.3],
  [binding mechanism 绑定机制],
  [WEIF 10003-1, 3.5],
  [beacon magic / payload magic 信标魔数 / 载荷魔数],
  [WEIF 10003-1, 3.6 / 3.7],
  [shared tail / shared resource 共享尾部 / 共享资源],
  [WEIF 10003-1, 3.8 / 3.9],
  [intermediate representation (IR) 中间表示],
  [WEIF 10003-1, 3.10],
  [conformance gate 一致性判定],
  [WEIF 10003-1, 3.14],
  [size reduction 体积缩减],
  [WEIF 10003-1, 3.15],
  [conformance tier 一致性等级],
  [WEIF 10003-1, 3.16],
  [dropped-item declaration 未保留项声明],
  [WEIF 10003-1, 3.17],
  [preservation mode 原字节保留模式],
  [WEIF 10003-1, 3.18],
  [raster reconstruction 光栅重建],
  [WEIF 10003-1, 3.19],
  [layout reconstruction 版式重建],
  [WEIF 10003-1, 3.20],
  [keep-if-smaller disposition 保留较小文件处置],
  [WEIF 10003-1, 3.21],
  [converter / source / product document 转换器 / 源 / 产物文档],
  [WEIF 10003-1, 3.22 / 3.27 / 3.43],
  [conversion report 转换报告],
  [WEIF 10003-1, 3.44],
  [source compliance 源文档合规性],
  [WEIF 10003-1, 3.45],
  [degradation / provenance 降级 / 来源谱系],
  [WEIF 10003-1, 3.46 / 3.47],
  [conversion mode 转换模式],
  [WEIF 10003-1, 3.56],
  [embedded font / font part / font library 内嵌字体 / 字体部件 / 字体库],
  [WEIF 10003-1, 3.58 / 3.59 / 3.62],
  [automatic mode / raster class / route 自动模式 / 光栅类别 / 路线],
  [3.67 / 3.68 / 3.69 of this part 本部 3.67 / 3.68 / 3.69],
  [XML element layer XML 元素层],
  [WEIF 10003-2, 7.9 (UOTX/X 1.3)],
  [format branch 格式分支 (UOTX 1.3 / UOTX/X 1.3)],
  [WEIF 10003-1, 5.1 and 5.2],
  [UOTP Office (reference application) UOTP Office（参考应用）],
  [WEIF 10003-1, 5.4],
)

== 3.67 automatic mode — 自动模式

The conversion mode in which the converter selects, per document and by the rules of 6.2, between the text route and the text-and-image route of layout reconstruction, and recommends preservation mode where its conditions are met, subject to manual override. Automatic mode never rasterizes (6.4).

转换器按 6.2 规则逐文档在版式重建的文本路线与图文 路线之间选择、并在条件满足时推荐原字节保留模式的 转换模式，可手动覆盖。自动模式绝不光栅化（6.4）。

== 3.68 raster class — 光栅类别

One of the three defined parameter sets of Clause 7 for re-encoding raster images that already exist in the source, identified by nominal resolution: class 246, class 257 and class 273. A raster class never licenses rasterizing text, vector artwork or a page (6.4).

第 7 章为重编码源中已存在的光栅图像而定的三个参数集 之一，以标称分辨率标识：246 类、257 类与 273 类。 光栅类别绝不许可将文字、矢量图稿或页面光栅化（6.4）。

== 3.69 route — 路线

The construction path executed within a mode: text route or text-and-image route (see 6.5). The former raster route is withdrawn (6.4). The route executed shall be recorded in the conversion report.

模式内执行的构建路径：文本路线或图文路线（见 6.5）。 原光栅路线已撤销（6.4）。所执行路线应记录于转换报告。

= 4 Conversion model and responsibility boundary

== 4.1 Conversion success

A conversion is successful only where all of the following hold for the product document:

+ the product document is a conforming dual-set file (WEIF 10003-1, 6.2) openable by a conforming PDF processor through its PDF set;
+ the conformance gate (Clause 10) passes for the declared tier, or, for tiers without an official validator, the base gate and structural checks of 10.2 pass and are declared as such;
+ the conversion report (12.2) and dropped-item declaration (Clause 11) are complete;
+ size outcome is measured and, where the product is larger than the source, keep-if-smaller disposition (12.3) has been applied or explicitly overridden.
Failure of any one condition is failure of the conversion. A product document that fails the gate shall not be delivered as a successful conversion regardless of its size.

仅当下列各项对产物文档全部成立时，转换方为成功： (a) 产物文档为一致性双套文件（WEIF 10003-1，6.2）， 可由一致性 PDF 处理器经其 PDF 套打开；(b) 一致性判定 （第 10 章）对其所声明等级通过，或对无官方验证器的 等级，10.2 的底闸与结构检查通过并如此声明； (c) 转换报告（12.2）与未保留项声明（第 11 章）完整； (d) 体积结果已经实测，且产物大于源文件时已执行保留 较小文件处置（12.3）或已显式覆盖。任一条件不成立 即转换失败。一致性判定未通过的产物文档，无论体积 多小，不得作为成功转换交付。

== 4.2 Responsibility boundary

Table 2 states the division of responsibility between a converter conforming to this part and the producing process responsible for source compliance. The converter is responsible for whether conversion succeeds. It is not responsible for whether the source document, before conversion, complied with any external specification.

表 2 陈述符合本部的转换器与负责源文档合规性的生产 过程之间的责任划分。转换器负责转换是否成功；不对 源文档在转换前是否符合任何外部规范负责。

#table(columns: 3, inset: 5pt, stroke: 0.4pt + luma(160), fill: (x, y) => if y == 0 { rgb("#123A6D") } else if calc.odd(y) { rgb("#EEF3F8") },
  [#text(fill: white, weight: "bold")[Matter 事项]],
  [#text(fill: white, weight: "bold")[Converter 转换器]],
  [#text(fill: white, weight: "bold")[Producing process 生产过程]],
  [Dual-set generation, binding mechanism 双套生成、绑定机制],
  [responsible 负责],
  [—],
  [IR digest alignment, shared-resource references IR 摘要对齐、共享资源引用],
  [responsible 负责],
  [—],
  [Gate determination and declaration for the product 产物一致性判定与声明],
  [responsible 负责],
  [—],
  [Size measurement, report, keep-if-smaller 体积实测、报告、保留较小文件],
  [responsible 负责],
  [—],
  [Dropped-item declaration 未保留项声明],
  [responsible 负责],
  [—],
  [Product parseability by the reference parser 产物可由参考解析器解析],
  [responsible 负责],
  [—],
  [Source compliance determination 源文档合规性判定],
  [—],
  [responsible 负责],
  [Source compliance repair, provenance reconstruction 源合规修复、来源谱系重建],
  [—],
  [responsible 负责],
)

== 4.3 Source compliance belongs to the producing process

Source compliance (WEIF 10003-1, 3.45) — for example unembedded source fonts, a missing output intent, or a source declaration inconsistent with source content — is the responsibility of the producing process; in the family division of labour this is the synss family. A converter shall not repair source compliance in order to obtain a passing gate result, shall not reconstruct provenance that the source does not record, and shall not be held responsible for source non-compliance. The converter's obligation where the gate fails is exhausted by determination, declaration and disposition under 10.4: the conversion is judged unsuccessful, the reason is stated, and the source document is retained.

源文档合规性（WEIF 10003-1，3.45）——例如源字体 未嵌入、缺输出意图、源声明与源内容不符——为生产 过程的责任；在家族分工中即 synss 家族。转换器不得 为取得一致性判定通过结果而修复源文档合规性，不得 重建源文档未记录的来源谱系，亦不对源文档不合规 负责。一致性判定未通过时，转换器的义务以 10.4 的 判定、声明与处置为限：转换判为不成功、陈述原因、 保留源文档。

NOTE — In family usage this boundary is expressed as "compliance problems belong to the syn family; a document is first made correct by the syn family, then made smaller by UOTP". The expression is informative. 注：家族用法将此边界表述为“合规出问题找 syn 家族； 文件先由 syn 家族做对，再由 UOTP 转小”。该表述为 资料性。

== 4.4 Non-fabrication

A converter shall not fabricate content to satisfy a tier, a route or a size target. In particular it shall not: (a) invent a text layer for raster content that has none; (b) synthesize provenance, metadata values or structure that the source does not record, beyond declarations this part expressly requires of the product itself; (c) represent a structural check as official validation; (d) represent an unexecuted gate as passed. Content whose origin is not recorded shall be declared as not recorded.

转换器不得为满足某等级、路线或体积目标而虚构内容。 特别地，不得：(a) 为无文本层的光栅内容发明文本层； (b) 合成源文档未记录的来源谱系、元数据值或结构， 本部对产物本身明确要求的声明除外；(c) 将结构检查 表述为官方验证；(d) 将未执行的一致性判定表述为 通过。来源未记录的内容应声明为未记录。

= 5 Source acceptance and preflight classification

== 5.1 Acceptance

A converter shall accept a source document for conversion only where it is a readable PDF document. The following shall fail explicitly, without production of a product document, and with the reason recorded:

+ an encrypted source document requiring a passphrase the converter does not hold (reported as locked or incorrect passphrase, as applicable);
+ a damaged source document that no conforming PDF processor can open;
+ a source document whose page geometry cannot be determined.
Explicit failure of one document in a batch shall not interrupt conversion of the remaining documents (Clause 13).

转换器仅应在源文档为可读 PDF 文档时接受其转换。 下列情形应显式失败、不生成产物文档，并记录原因： (a) 需要转换器未持有之口令的加密源文档（按情形报告 为锁定或口令不正确）；(b) 一致性 PDF 处理器无法打开 的损坏源文档；(c) 页面几何无法确定的源文档。批量中 一件文档显式失败不得中断其余文档的转换（第 13 章）。

== 5.2 Preflight feature scan

Before mode and tier selection, the converter shall scan the source document and record at least: page count and page geometry; encryption state; extractable text character count; embedded image count; vector-operator count or an equivalent complexity measure; and presence of interactive form fields, XFA, signatures, JavaScript, embedded files and annotations. The scan method should be declared where it affects classification confidence. Feature presence does not by itself cause rejection, except as provided in 5.1; features not carried into the product are governed by Clause 11.

模式与等级选择之前，转换器应扫描源文档并至少记录： 页数与页面几何；加密状态；可提取文本字符数；内嵌 图像数；矢量算子数或等效复杂度度量；以及交互表单 字段、XFA、签章、JavaScript、嵌入文件与批注的存在。 扫描方法影响分类置信度时宜声明。特性存在本身不构成 拒绝理由，5.1 规定者除外；未带入产物的特性由第 11 章 管辖。

== 5.3 Classification

From the preflight scan the converter shall classify the source document into exactly one primary class:

+ text class: extractable text is present and no embedded image requires carriage;
+ mixed class: extractable text and embedded images are both present;
+ raster class: extractable text is absent or negligible (scanned or image-only source);
+ complex-vector class: vector content dominates and extractable text is absent or negligible, so that layout reconstruction would silently discard artwork.
The classification, the measurements it rests on, and the thresholds applied shall be recorded in the conversion report. Thresholds are converter parameters: they shall be declared, shall be applied uniformly within a batch unless overridden per document, and shall not be represented as requirements of this part. A reference threshold set exercised in Annex A classifies a source with fewer than 20 extractable text characters as raster class, and a source with more than 4 000 vector operators and negligible text as complex-vector class.

转换器应据预检扫描将源文档归入恰一种主要类别： (a) 文本类：有可提取文本且无须携带的内嵌图像； (b) 混排类：可提取文本与内嵌图像均存在； (c) 光栅类：可提取文本缺席或可忽略（扫描或纯图源）； (d) 复杂矢量类：矢量内容占主导且可提取文本缺席或 可忽略，版式重建将静默丢弃图稿。分类、其所依据的 测量与所用阈值应记录于转换报告。阈值为转换器参数： 应声明、应在同一批量内统一适用（逐文档覆盖除外）， 且不得表述为本部要求。附录 A 实测的参考阈值集将 可提取文本少于 20 字符的源归为光栅类，将矢量算子 多于 4 000 且文本可忽略的源归为复杂矢量类。

== 5.4 Manual override

Mode, tier, raster class and keep-if-smaller disposition shall each be manually overridable per document and per batch. An override shall be recorded in the conversion report as an override, with the value the automatic rules would have selected. An override does not suspend the conformance gate, the dropped-item declaration, or size reporting.

模式、等级、光栅类别与保留较小文件处置均应可逐 文档、逐批量手动覆盖。覆盖应作为覆盖记录于转换报告， 并记录自动规则本会选择的值。覆盖不中止一致性判定、 未保留项声明或体积报告。

= 6 Conversion modes

== 6.1 Modes overview

A converter shall provide the two modes of Table 3. Automatic mode is the default; preservation mode shall be selectable explicitly. Within automatic mode the converter executes the text or text-and-image route of 6.5. The former raster reconstruction mode is withdrawn: under the zero-rasterization rule (6.4) no mode rasterizes content that was not raster in the source. Conversion is a change of container and structure only — what is text in the source remains text, what is vector or table design remains vector and structural, and what is raster in the source remains raster, carried or re-encoded under Clause 7. Products declare format 1.3 in one of its two branches, selected under 6.7: UOTX 1.3 without an XML element layer, or UOTX/X 1.3 carrying the XML element layer (WEIF 10003-2, 7.9). Neither branch is legacy; format 1.1 products are legacy and shall not be newly produced.

转换器应提供表 3 的两种模式。自动模式为默认； 原字节保留模式应可显式选择。自动模式内，转换器执行 6.5 的文本或图文路线。原光栅重建模式已撤销：依零 光栅化规则（6.4），任何模式均不将源中非光栅的内容 光栅化。转换只是容器与结构的转换——源中为文字者仍 为文字，为矢量或表格设计者仍为矢量与结构，为光栅者 仍为光栅，依第 7 章携带或重编码。产物声明格式 1.3 两分支之一，依 6.7 选择：无 XML 元素层的 UOTX 1.3， 或携带 XML 元素层的 UOTX/X 1.3（WEIF 10003-2，7.9）。 两分支均非历史产物；格式 1.1 产物为历史产物，不得 新生产。

#table(columns: 4, inset: 5pt, stroke: 0.4pt + luma(160), fill: (x, y) => if y == 0 { rgb("#123A6D") } else if calc.odd(y) { rgb("#EEF3F8") },
  [#text(fill: white, weight: "bold")[Mode 模式]],
  [#text(fill: white, weight: "bold")[PDF set construction PDF 套构建]],
  [#text(fill: white, weight: "bold")[Text layer 文本层]],
  [#text(fill: white, weight: "bold")[Size expectation 体积预期]],
  [automatic 自动],
  [layout reconstruction by 6.2, zero rasterization 按 6.2 版式重建、零光栅化],
  [retained where source has text 源有文本则保留],
  [measured; may be larger 实测；可能变大],
  [preservation 原字节保留],
  [source bytes unchanged 源字节原样],
  [as in source 同源文件],
  [larger by appended set 多出附加套],
  [raster reconstruction 光栅重建],
  [withdrawn (6.4) 已撤销（6.4）],
  [—],
  [shall not be produced 不得生成],
)

== 6.2 Automatic mode decision rules

In automatic mode the converter shall select the route by applying the following rules in order; the first rule that applies determines the route, and the rule applied shall be recorded:

+ where the declared tier is PDF/R, the conversion shall proceed only where the source is already pure raster, by preservation of its raster pages; where the source carries text or vector content, the converter shall refuse the tier explicitly rather than rasterize (see 8.6);
+ where the source is raster class, its existing raster images shall be carried, or re-encoded under Clause 7, on the text-and-image route, and no text layer shall be invented for them; where the source is complex-vector class, layout reconstruction shall be executed and every vector element not carried shall be declared in the dropped-item declaration;
+ where the source is mixed class, the text-and-image route shall be executed;
+ otherwise the text route shall be executed.
Where the source already passes the gate for the declared tier and its size is such that reconstruction is not expected to reduce it, the converter should recommend preservation mode and shall state the estimated size consequence before executing either mode. An estimate is informative; the measured outcome of Clause 12 governs disposition.

自动模式下，转换器应按下列顺序适用规则选择路线； 首条适用规则决定路线，所适用规则应记录： (a) 所声明等级为 PDF/R 时，仅当源已为纯光栅才可继续， 以保留其光栅页面行之；源携带文本或矢量内容时， 转换器应显式拒绝该等级，而非光栅化（见 8.6）； (b) 源为光栅类时，其既有光栅图像应在图文路线上携带， 或依第 7 章重编码，且不得为其发明文本层；源为复杂 矢量类时，应执行版式重建，未携带的每个矢量元素应 声明于未保留项声明； (c) 源为混排类时，应执行图文路线； (d) 其余情形应执行文本路线。源已通过所声明等级的 一致性判定、且其体积使重建预期不能缩小时，转换器 宜推荐原字节保留模式，并应在执行任一模式前陈述 预估体积后果。预估为资料性；处置由第 12 章实测 结果管辖。

== 6.3 Preservation mode

In preservation mode the source PDF byte sequence shall be carried unchanged as the PDF set: the product document shall begin with the complete source byte sequence, byte for byte, followed by the payload magic and the UOTX set in parallel arrangement. The converter shall not modify, recompress, subset or re-declare any part of the preserved bytes. Consequences that shall be declared in the manifest and the conversion report are:

+ the beacon magic is absent, because inserting it would modify the preserved bytes; identification rests on the payload magic alone (WEIF 10003-1, 6.2(b));
+ the product is larger than the source by the size of the appended UOTX set and payload magic, and keep-if-smaller disposition does not apply, preservation being an explicit direction within the meaning of 12.3;
+ the gate result is whatever the preserved bytes obtain for the declared tier: preservation neither improves nor worsens source compliance, and a preserved source that fails the gate yields a failed conversion under 10.4, not a repaired product.
The UOTX set appended in preservation mode shall carry an intermediate representation derived from the source, with its derivation method and granularity declared; a coarse-grained derivation, for example line-grouped text boxes, shall be declared as coarse-grained and shall not be represented as layout reconstruction.

原字节保留模式下，源 PDF 字节序列应原样作为 PDF 套： 产物文档应以完整源字节序列逐字节开始，其后为载荷 魔数与并列结构的 UOTX 套。转换器不得修改、重压缩、 子集化或重新声明保留字节的任何部分。下列后果应在 清单与转换报告中声明：(a) 信标魔数缺席，因插入信标 将修改保留字节；识别仅靠载荷魔数（WEIF 10003-1， 6.2(b)）；(b) 产物比源文件多出附加 UOTX 套与载荷 魔数的体积，且保留较小文件处置不适用，原字节保留 构成 12.3 意义上的显式指示；(c) 一致性判定结果即 保留字节对其所声明等级所得结果：原字节保留既不 改善也不恶化源文档合规性，保留的源未通过一致性 判定时，依 10.4 转换失败，而非生成修复产物。 原字节保留模式附加的 UOTX 套应载有源自源文件的 中间表示，并声明其派生方法与粒度；粗粒度派生， 例如行分组文本盒，应声明为粗粒度，不得表述为 版式重建。

== 6.4 Zero rasterization; raster reconstruction withdrawn

No converter conforming to this part shall rasterize a page, a text run, a table, a design element or any other content that was not raster in the source, in any mode, route or tier, whether for size reduction, pixel fidelity or convenience of construction. The former raster reconstruction mode and raster route are withdrawn and shall not be offered, selected or produced; a product whose pages are whole-page raster images derived from a text or vector source is non-conforming, however small. Content that is raster in the source remains raster: its images are carried byte-preserved or re-encoded under Clause 7, placed at their source coordinates, and no text layer, hidden or otherwise, shall be invented for them. Text, vector artwork and table design are carried as text, vector and structure on the XPS fixed-coordinate base, in the intermediate representation and, for UOTX/X 1.3 products, in the XML element layer (WEIF 10003-2, 7.9); a UOTX 1.3 product carries them in the intermediate representation alone, which is conforming and is not an omission. Display rendering — including a 300 ppi display slice on magnification — is presentation only and is not rasterization of the file.

符合本部的转换器不得在任何模式、路线或等级下，将源中 非光栅的页面、文本串、表格、设计元素或任何其他内容 光栅化，无论为体积缩减、像素保真或构建便利。原光栅 重建模式与光栅路线已撤销，不得提供、选择或生成； 页面为源自文本或矢量源的整页光栅图像的产物为 不一致，无论体积多小。源中为光栅的内容仍为光栅： 其图像以原字节保留或依第 7 章重编码携带，按源坐标 放置，且不得为其发明文本层，无论隐藏与否。文字、 矢量图稿与表格设计以文字、矢量与结构在 XPS 固定坐标 底上携带，载于中间表示，UOTX/X 1.3 产物并载于 XML 元素层（WEIF 10003-2，7.9）；UOTX 1.3 产物仅载于 中间表示，此为一致，不是遗漏。显示渲染——包括放大时的 300 ppi 显示切片——仅为呈现，不是文件光栅化。

== 6.5 Routes within automatic mode

The text route shall extract text boxes with coordinates, font sizes and colours, and shall regenerate a lightweight PDF set and a same-source intermediate representation at fixed coordinates. Font family, weight and style may be flattened to a single embedded subset face where the converter does not carry the source faces; flattening shall be declared under Clause 11, and character identity, size, colour and position shall be retained.

文本路线应提取带坐标、字号与颜色的文本盒，并按 固定坐标重新生成轻量 PDF 套与同源中间表示。转换器 不携带源字体时，可将字族、字重与样式压平为单一 内嵌子集字体；压平应依第 11 章声明，字符身份、 字号、颜色与位置应保留。

The text-and-image route shall additionally carry embedded images, re-encoded under 7.5, stored once as shared resources (9.3). Image placement shall follow the source placement as extracted; placement that cannot be reproduced, including clipping, masking and transparency compositing that the route does not carry, shall be declared under Clause 11 and shall not be silently misplaced without declaration.

图文路线还应携带内嵌图像，依 7.5 重编码、只存储 一份为共享资源（9.3）。图像放置应遵循提取所得源 放置；无法复现的放置，包括该路线不携带的裁剪、 遮罩与透明合成，应依第 11 章声明，不得无声明地 静默错位。

There is no raster route (6.4). Layout reconstruction under the text and text-and-image routes approximates the source layout and is not pixel-level reproduction; where pixel fidelity is required, preservation mode shall be selected so that the source bytes themselves are carried. Vector artwork, backgrounds, colour blocks and table design not reconstructed by the text routes shall be counted and declared under Clause 11, never silently rasterized.

不存在光栅路线（6.4）。文本与图文路线下的版式重建 近似源版式，不是像素级复刻；需要像素保真时，应选择 原字节保留模式，使源字节本身被携带。文本路线未重建 的矢量图稿、背景、色块与表格设计应计数并依第 11 章 声明，绝不静默光栅化。

== 6.6 Mode and tier compatibility

Table 4 states mode and tier compatibility. A combination marked prohibited shall not be produced; the converter shall refuse it explicitly and state the compatible alternatives. A combination marked declared is permitted only with the stated declaration.

表 4 陈述模式与等级的相容性。标为禁止的组合不得 生成；转换器应显式拒绝并陈述相容替代。标为声明的 组合仅可在作出所述声明时允许。

#table(columns: 8, inset: 5pt, stroke: 0.4pt + luma(160), fill: (x, y) => if y == 0 { rgb("#123A6D") } else if calc.odd(y) { rgb("#EEF3F8") },
  [#text(fill: white, weight: "bold")[Mode 模式]],
  [#text(fill: white, weight: "bold")[3b]],
  [#text(fill: white, weight: "bold")[3u]],
  [#text(fill: white, weight: "bold")[UA1]],
  [#text(fill: white, weight: "bold")[UA2]],
  [#text(fill: white, weight: "bold")[R]],
  [#text(fill: white, weight: "bold")[E-3]],
  [#text(fill: white, weight: "bold")[X]],
  [automatic 自动],
  [permitted 允许],
  [permitted 允许],
  [permitted 允许],
  [permitted 允许],
  [declared: source-raster only 声明：仅源光栅],
  [permitted 允许],
  [permitted 允许],
  [preservation 原字节保留],
  [declared 声明],
  [declared 声明],
  [declared 声明],
  [declared 声明],
  [declared 声明],
  [declared 声明],
  [declared 声明],
  [raster 光栅重建 (withdrawn 已撤销)],
  [prohibited 禁止],
  [prohibited 禁止],
  [prohibited 禁止],
  [prohibited 禁止],
  [prohibited 禁止],
  [prohibited 禁止],
  [prohibited 禁止],
)

Preservation mode is declared for every tier because the gate outcome is inherited from the source bytes (6.3(c)). Raster reconstruction is prohibited for every tier (6.4): it destroys the text, vector and table structure the source carried, and producing text tiers by inventing a text layer over raster would violate 4.4. Tier R under automatic mode is declared because it is available only for a source that is already pure raster (6.2(a), 8.6).

原字节保留模式对每一等级均为声明，因一致性判定 结果继承自源字节（6.3(c)）。光栅重建对每一等级均为禁止（6.4）：它摧毁源所携带的 文本、矢量与表格结构，在光栅之上发明文本层生成文本 等级将违背 4.4。自动模式下 R 等级为声明，因其仅对 已为纯光栅的源可用（6.2(a)、8.6）。

== 6.7 Branch selection on export and conversion

Export and conversion shall offer the branch of the product as an explicit, co-equal option with two values, in every mode and for every tier: *UOTX 1.3* (no XML element layer; manifest #raw("branch: \"UOTX\""), #raw("xmlElements: false")) and *UOTX/X 1.3*, designated UOTP/X, formal number WEIF 10003-5 (XML element layer carried same-source with the intermediate representation; manifest #raw("branch: \"UOTX/X\""), #raw("branchDesignation: \"10003-5\""), #raw("xmlElements: true"), with #raw("xmlReference") and #raw("xmlPublicRes"), WEIF 10003-2, 7.9; numbering system in WEIF 10003-1, 5.1). The option shall be presented wherever mode and tier are presented, shall be selectable per document and per batch, and the branch selected and the branch actually produced shall both be recorded in the conversion report (12.2); a product whose branch differs from the selection is a failed conversion, not a silent substitution.

Neither branch is the legacy or the degraded form of the other: selecting UOTX 1.3 shall not be reported as an omission in the dropped-item declaration (Clause 11), and selecting UOTX/X 1.3 shall not be represented as a higher conformance tier. The default branch is a converter declaration, stated before execution; where the user has not selected, the converter shall apply its declared default and record that it did so. Converting a document from one branch to the other — adding the XML element layer generated from the same source boxes, or removing it completely and re-declaring the manifest — is a conversion under this part, shall preserve the intermediate representation and the PDF set byte-for-byte where they are not themselves converted, and shall re-verify the manifest declaration against the parts present before delivery. A converter that implements only one branch shall declare that limitation under 14.2 and shall refuse the other branch explicitly rather than produce it mis-declared.

导出与转换应将产物分支作为显式、并列的可选项提供， 在每一模式与每一等级下均有两值：*UOTX 1.3*（无 XML 元素层；清单 #raw("branch: \"UOTX\"")、 #raw("xmlElements: false")）与 *UOTX/X 1.3*（编号名称 UOTP/X，正式编号 WEIF 10003-5；携带与中间表示同源的 XML 元素层；清单 #raw("branch: \"UOTX/X\"")、 #raw("branchDesignation: \"10003-5\"")、#raw("xmlElements: true")， 并有 #raw("xmlReference") 与 #raw("xmlPublicRes")，WEIF 10003-2， 7.9；编号体系见 WEIF 10003-1，5.1）。该选项应在 呈现模式与等级之处一并呈现，应可逐文档、逐批量选择， 所选分支与实际生产分支均应记录于转换报告（12.2）； 产物分支与所选不同者为转换失败，不是静默替代。

两分支互非对方的历史形式或降级形式：选择 UOTX 1.3 不得在未保留项声明（第 11 章）中报告为遗漏，选择 UOTX/X 1.3 不得表述为更高一致性等级。默认分支为 转换器声明，应在执行前陈述；用户未选择时，转换器应 适用其声明的默认并记录其已如此。两分支互转——由同一 批源盒生成并加入 XML 元素层，或完整移除该层并改 声明清单——为本部之下的转换；在中间表示与 PDF 套 本身不被转换时应逐字节保留之，交付前应复核清单声明 与实际部件相符。只实现一分支的转换器应依 14.2 声明 该限制，并显式拒绝另一分支，不得错误声明地生产。

= 7 Existing-raster image parameters

== 7.1 Raster classes

Re-encoding of raster images that already exist in the source, under 7.5, shall use one of the three raster classes of Table 5 as a resolution ceiling. Resolution is nominal pixels per inch at the placed image size. No raster class authorizes creating a raster image from text, vector or page content (6.4). Quality is the JPEG quality factor on the conventional 0 to 100 scale where JPEG encoding is selected under 7.4. Chroma subsampling is expressed in ratio notation (WEIF 10003-1, 4.2).

依 7.5 重编码源中已存在的光栅图像时，应以表 5 三个 光栅类别之一为分辨率上限。分辨率为图像放置尺寸下的 标称每英寸 像素。质量为 7.4 选择 JPEG 编码时的 JPEG 质量因子， 常规 0 至 100 标度。色度降采样以比例记法表示 （WEIF 10003-1，4.2）。

#table(columns: 5, inset: 5pt, stroke: 0.4pt + luma(160), fill: (x, y) => if y == 0 { rgb("#123A6D") } else if calc.odd(y) { rgb("#EEF3F8") },
  [#text(fill: white, weight: "bold")[Class 类别]],
  [#text(fill: white, weight: "bold")[Resolution 分辨率]],
  [#text(fill: white, weight: "bold")[JPEG quality 质量]],
  [#text(fill: white, weight: "bold")[Chroma subsampling 色度降采样]],
  [#text(fill: white, weight: "bold")[Intended use 用途]],
  [246],
  [246 ppi],
  [Q80],
  [none (4:4:4) by default; 4:4:0 optional 默认无降采样（4:4:4）；4:4:0 可选],
  [size-directed 体积优先],
  [257],
  [257 ppi],
  [Q83],
  [4:2:0],
  [balanced 均衡],
  [273],
  [273 ppi],
  [Q85],
  [4:2:2],
  [detail-directed; default 细节优先；默认],
)

Class 273 is the default raster class. Class 257 and class 246 shall be selectable explicitly and may be recommended by automatic mode where size outcome so indicates, with the recommendation and its basis declared. No other nominal resolution shall be represented as a raster class of this part; a converter offering additional resolutions shall declare them as converter parameters outside Table 5 and shall record the actual resolution used per page.

273 类为默认光栅类别。257 类与 246 类应可显式 选择，自动模式可在体积结果如此指示时推荐之， 并声明推荐及其依据。其他标称分辨率不得表述为 本部光栅类别；转换器提供额外分辨率时，应将其 声明为表 5 以外的转换器参数，并逐页记录实际 所用分辨率。

== 7.2 The 246 class chroma option

For class 246, two chroma treatments are defined and are co-equal options: no chroma subsampling (4:4:4), which is the default and the treatment exercised in Annex A, and 4:4:0 subsampling, which is optional. A converter shall declare which treatment it executes for class 246, shall record the treatment actually applied per page, and shall not declare 4:4:0 while executing no subsampling, or the reverse. Where the encoder available to the converter cannot express 4:4:0 sampling, the converter shall execute the default treatment and declare the option as not implemented; it shall not approximate the declaration.

246 类定义两种色度处理且为并列可选：无色度降采样 （4:4:4），为默认且为附录 A 实测处理；4:4:0 降采样， 为可选。转换器应声明其对 246 类执行何种处理，应 逐页记录实际所用处理，且不得声明 4:4:0 而执行无 降采样，或反之。转换器可用编码器无法表达 4:4:0 采样时，转换器应执行默认处理并声明该选项未实现； 不得近似声明。

== 7.3 Class selection guidance

Class selection is a fidelity and size trade-off and shall be presented to the user as such, with all three classes available and none concealed. The following guidance is recommended: class 273 where fine detail, small text rendered as raster, or facial detail is material; class 257 for general scanned or mixed content; class 246 where size is the directing constraint and the resulting fidelity is accepted. A converter should warn, before execution, where the selected class is estimated to produce a product larger than the source (see 12.3).

类别选择为保真与体积的取舍，应如此向用户呈现， 三个类别全部可用、无一隐藏。推荐下列指引：细部、 光栅化小字或面部细节重要时用 273 类；一般扫描或 混排内容用 257 类；体积为决定约束且接受所得保真 时用 246 类。所选类别预估将生成大于源文件的产物 时，转换器宜在执行前警告（见 12.3）。

== 7.4 Encoding

Each raster page image shall be encoded as JPEG (DCTDecode) at the class quality and chroma treatment, or as lossless Flate where Flate encoding of the same rendered page is smaller; the codec actually used shall be recorded per page. Colour shall be declared through an ICC-based sRGB colour space with an output intent, as required by the declared tier. Rendering shall not upscale a source whose native raster resolution is below the class resolution in order to claim the class resolution; the actual rendered resolution shall be recorded, and a page rendered below class resolution shall be declared as such.

每页光栅图像应以类别质量与色度处理编码为 JPEG （DCTDecode），或在同一渲染页的无损 Flate 编码更小 时编码为 Flate；实际所用编解码器应逐页记录。颜色 应经 ICC 型 sRGB 色彩空间与输出意图声明，如所声明 等级所要求。源原生光栅分辨率低于类别分辨率时， 渲染不得上采样以声称类别分辨率；实际渲染分辨率 应记录，低于类别分辨率渲染的页面应如此声明。

== 7.5 Embedded image re-encoding

In the text-and-image route, embedded images shall be re-encoded under the selected raster class as a resolution cap: an image whose effective resolution exceeds the class resolution may be downsampled to the cap; an image at or below the cap shall not be upsampled. For each image the conversion report shall record source and product pixel dimensions, the cap applied, quality, chroma treatment, codec and byte sizes. Re-encoding parameters are a fidelity trade-off declared per image; they are not a tier violation where the codec and colour declaration are valid for the declared tier, and the gate (Clause 10) remains the arbiter.

图文路线中，内嵌图像应以所选光栅类别为分辨率上限 重编码：有效分辨率超过类别分辨率的图像可降采样至 上限；处于或低于上限的图像不得上采样。转换报告 应逐图记录源与产物像素尺寸、所用上限、质量、色度 处理、编解码器与字节数。重编码参数为逐图声明的 保真取舍；编解码器与颜色声明对所声明等级有效时， 其不构成等级违背，一致性判定（第 10 章）仍为裁定者。

== 7.6 Raster declaration

For every raster-reconstructed page the conversion report and, where the manifest records conversion parameters, the manifest shall declare: raster class, nominal and actual resolution, quality, chroma treatment, codec, rendered pixel dimensions and encoded byte size. A product whose raster parameters are not declared is non-conforming regardless of gate outcome.

对每一光栅重建页面，转换报告以及清单记录转换 参数时的清单应声明：光栅类别、标称与实际分辨率、 质量、色度处理、编解码器、渲染像素尺寸与编码 字节数。光栅参数未声明的产物，无论一致性判定 结果如何，均为不一致。

= 8 Conformance-tier matrix

== 8.1 The seven tiers

The PDF set of a product document shall declare exactly one primary conformance tier from the seven tiers of Table 6, selected per document. PDF/A-3b is the default tier. Conflicting tier requirements shall be resolved by branching to one tier; a converter shall not represent a single product as satisfying mutually conflicting tiers, and shall not average, merge or partially claim tiers.

产物文档的 PDF 套应逐文档自表 6 七个等级中恰声明 一个主要一致性等级。PDF/A-3b 为默认等级。冲突的 等级要求应以分流至一个等级解决；转换器不得将单一 产物表述为满足互相冲突的等级，不得平均、合并或 部分声称等级。

#table(columns: 4, inset: 5pt, stroke: 0.4pt + luma(160), fill: (x, y) => if y == 0 { rgb("#123A6D") } else if calc.odd(y) { rgb("#EEF3F8") },
  [#text(fill: white, weight: "bold")[Tier 等级]],
  [#text(fill: white, weight: "bold")[Declaration 声明]],
  [#text(fill: white, weight: "bold")[Verification 核验]],
  [#text(fill: white, weight: "bold")[Route constraint 路线约束]],
  [PDF/A-3b (3b)],
  [ISO 19005-3 level B],
  [designated validator, flavour 3b 指定验证器 3b],
  [none 无],
  [PDF/A-3u (3u)],
  [ISO 19005-3 level U, ToUnicode complete ToUnicode 全覆盖],
  [designated validator, flavour 3u 指定验证器 3u],
  [text route required 须文本路线],
  [PDF/UA-1 (UA1)],
  [ISO 14289-1],
  [designated validator, flavour ua1 指定验证器 ua1],
  [structure required 须结构],
  [PDF/UA-2 (UA2)],
  [ISO 14289-2, PDF 2.0 header, structure namespace PDF 2.0 头、结构命名空间],
  [designated validator, flavour ua2 指定验证器 ua2],
  [structure required 须结构],
  [PDF/R (R)],
  [pure raster, no text layer 纯光栅、无文本层],
  [3b base gate + R structural checks 3b 底闸 + R 结构检查],
  [raster route required 须光栅路线],
  [PDF/E series (E-3)],
  [engineering tier; see 8.7 工程等级；见 8.7],
  [3b base gate + structural checks 3b 底闸 + 结构检查],
  [none 无],
  [PDF/X (X)],
  [print tier 印刷等级],
  [3b base gate + X structural checks 3b 底闸 + X 结构检查],
  [none 无],
)

== 8.2 PDF/A-3b

Tier 3b declares conformance to ISO 19005-3 level B. It is the default tier and the base gate for tiers R, E-3 and X. Fonts shall be fully embedded, an output intent shall be present, and metadata declarations shall be complete, as the designated validator determines. A product passing the 3b gate may be represented as PDF/A-3b; no stronger claim follows from that result alone.

3b 等级声明符合 ISO 19005-3 B 级。其为默认等级， 亦为 R、E-3 与 X 等级的底闸。字体应全嵌入、应有 输出意图、元数据声明应完整，如指定验证器所判定。 通过 3b 一致性判定的产物可表述为 PDF/A-3b；仅凭该 结果不产生更强声称。

== 8.3 PDF/A-3u

Tier 3u declares conformance to ISO 19005-3 level U, requiring complete ToUnicode mapping for text. The text or text-and-image route shall be executed; raster reconstruction is prohibited (6.6). Where a glyph required by the source text is absent from the embedded subset and renders as not-defined, the converter shall declare the absence; if the gate consequently fails, the conversion fails under 10.4 and shall not be downgraded silently to 3b. Downgrading a declared tier is permitted only as an explicit, recorded re-selection before delivery, never as a silent substitution after a failed gate.

3u 等级声明符合 ISO 19005-3 U 级，要求文本 ToUnicode 映射完整。应执行文本或图文路线；光栅重建禁止 （6.6）。源文本所需字形缺席于内嵌子集并呈现为 未定义时，转换器应声明该缺席；一致性判定因此 未通过时，转换依 10.4 失败，不得静默降至 3b。 降低所声明等级仅可作为交付前显式、记录的重新 选择，绝不可作为一致性判定失败后的静默替代。

== 8.4 PDF/UA-1

Tier UA1 declares conformance to ISO 14289-1. The product shall carry a structure tree, alternative text where the tier requires it, document language and title, as the designated validator determines. Structure elements may be merged at paragraph granularity to contain size, provided the merged structure remains valid marked content and the gate passes; merging shall be declared where it affects reading order granularity. The size cost of the structure tree shall be measured and reported like any other size outcome (Clause 12); it does not suspend keep-if-smaller disposition.

UA1 等级声明符合 ISO 14289-1。产物应载有结构树、 该等级要求处的替代文本、文档语言与标题，如指定 验证器所判定。结构元素可按段落粒度合并以控制 体积，前提是合并后结构仍为有效标记内容且一致性 判定通过；合并影响阅读顺序粒度时应声明。结构树 的体积代价应如其他体积结果一样实测并报告 （第 12 章）；其不中止保留较小文件处置。

== 8.5 PDF/UA-2

Tier UA2 declares conformance to ISO 14289-2. The PDF set shall carry a PDF 2.0 header and the structure namespace the tier requires, in addition to the structure obligations of 8.4. UA2 is the only tier of Table 6 whose PDF set is based on PDF 2.0; that basis shall be declared in the conversion report, because downstream processors limited to PDF 1.7 may not interpret the product as declared.

UA2 等级声明符合 ISO 14289-2。PDF 套除 8.4 的结构 义务外，应载有 PDF 2.0 文件头与该等级要求的结构 命名空间。UA2 为表 6 中唯一 PDF 套基于 PDF 2.0 的 等级；该基础应在转换报告中声明，因限于 PDF 1.7 的下游处理器可能无法按声明解释产物。

== 8.6 PDF/R

Tier R declares a pure-raster PDF set: every page is a whole-page raster image, and the PDF set contains no text layer and no font resources. Under the zero-rasterization rule (6.4) a converter shall produce tier R only from a source that is already pure raster, carrying or re-encoding its existing page images under Clause 7; it shall not create tier R by rasterizing a text or vector source, and shall refuse that combination explicitly (6.2(a)). Verification is the 3b base gate plus the R structural checks of 10.3, including positive confirmation of absent text and absent fonts. No official PDF/R validator exists at the time of writing; the converter shall declare verification as base gate plus structural checks and shall not represent the product as officially validated for PDF/R. Text carried in the UOTX set alongside an R declaration is governed by 6.4 and Annex C.

R 等级声明纯光栅 PDF 套：每页为整页光栅图像，PDF 套 不包含文本层与字体资源。依零光栅化规则（6.4）， 转换器仅可自已为纯光栅的源生成 R 等级，依第 7 章 携带或重编码其既有页面图像；不得以光栅化文本或矢量 源生成 R 等级，并应显式拒绝该组合（6.2(a)）。核验为 3b 底闸加 10.3 的 R 结构检查，包括对文本缺席与 字体缺席的肯定确认。截至起草时无官方 PDF/R 验证器；转换器应将核验声明为底闸加结构检查， 不得将产物表述为经 PDF/R 官方验证。R 声明旁 UOTX 套所载文本由 6.4 与附录 C 管辖。

== 8.7 PDF/E series

Tier E-3 declares the engineering tier of this matrix. At the time of writing the published PDF/E standard is PDF/E-1 (ISO 24517-1); no PDF/E-3 standard and no official validator for this tier exists. The converter shall therefore verify by the 3b base gate plus structural checks including trim and bleed boxes, shall declare the verification basis exactly as such, and shall not represent the product as conforming to a published PDF/E-3 standard or as officially validated. The tier name records the series intent of the matrix; it is not a claim about an external publication.

E-3 等级声明本矩阵的工程等级。截至起草时，已发布 的 PDF/E 标准为 PDF/E-1（ISO 24517-1）；无 PDF/E-3 标准，亦无本等级的官方验证器。因此转换器应以 3b 底闸加包括裁切框与出血框的结构检查核验，应 如实声明核验基础，且不得将产物表述为符合已发布 的 PDF/E-3 标准或经官方验证。等级名记录矩阵的 系列意图；其不是关于外部出版物的声称。

== 8.8 PDF/X

Tier X declares the print tier. Verification is the 3b base gate plus structural checks including the print output intent declaration, trim box, trapped declaration and print-tier version declaration. No official validator flavour for PDF/X is available to the designated validator at the time of writing; the converter shall declare verification as base gate plus structural checks and shall not represent the product as officially validated for PDF/X. Transparency not carried by the executed route shall be declared under Clause 11; a product requiring transparency for print correctness shall not be declared tier X on the basis of checks that ignore that loss.

X 等级声明印刷等级。核验为 3b 底闸加结构检查， 包括印刷输出意图声明、裁切框、陷印声明与印刷 等级版本声明。截至起草时指定验证器无 PDF/X 官方 核验形式可用；转换器应将核验声明为底闸加结构 检查，不得将产物表述为经 PDF/X 官方验证。所执行 路线未携带的透明度应依第 11 章声明；印刷正确性 需要透明度的产物，不得凭忽略该丢失的检查声明 为 X 等级。

== 8.9 Exclusion of PDF/A-3a and status of the 4 series

PDF/A-3a is not a tier of this matrix and shall not be selected, declared or claimed under this part. Accessibility is served by tiers UA1 and UA2; archival qualification is served by tiers 3b and 3u. The PDF/A-4 series, based on PDF 2.0, is likewise not a tier of this matrix: it may be offered only as an explicitly declared converter extension outside Table 6, shall never be the default, and shall not be represented as a matrix tier. Tier 3b and tier 3u are archival tiers under ISO 19005 in their own right; the absence of the 4 series from the matrix is not a statement that they are interim formats.

PDF/A-3a 不是本矩阵的等级，不得在本部之下选择、 声明或声称。无障碍由 UA1 与 UA2 等级承担；档案 资格由 3b 与 3u 等级承担。基于 PDF 2.0 的 PDF/A-4 系列同样不是本矩阵的等级：其仅可作为表 6 以外 显式声明的转换器扩展提供，绝不得为默认，且不得 表述为矩阵等级。3b 与 3u 等级本身即 ISO 19005 之下的档案等级；4 系列不在矩阵中，不表示二者 为过渡格式。

== 8.10 Tier conflicts

The following conflicts are defined and shall be resolved by branching, with the branch taken recorded:

+ tier R prohibits the text layer that tiers 3u, UA1 and UA2 require;
+ tier UA2 requires a PDF 2.0 basis that tiers 3b and 3u do not declare;
+ print-tier and engineering-tier box and output-intent declarations do not substitute for archival or accessibility declarations.
A converter that detects a user request combining conflicting tiers shall refuse the combination explicitly and offer the branch alternatives; it shall not produce a product claiming all of them.

下列冲突为既定冲突，应以分流解决并记录所取分支： (a) R 等级禁止 3u、UA1 与 UA2 等级要求的文本层； (b) UA2 等级要求 3b 与 3u 等级不声明的 PDF 2.0 基础；(c) 印刷与工程等级的框与输出意图声明不替代 档案或无障碍声明。转换器检测到用户请求组合冲突 等级时，应显式拒绝该组合并提供分支替代；不得 生成声称全部等级的产物。

= 9 Product construction obligations

== 9.1 General

The product document shall be constructed as a dual-set document under WEIF 10003-1, Clause 7, with file structure under WEIF 10003-2. This clause states the construction obligations a converter shall discharge; it does not redefine the format. The two sets shall be in parallel arrangement: neither set shall be embedded in, attached to, or referenced as an embedded file by the other, and the product shall contain no embedded-file attachment of either set within the other.

产物文档应按 WEIF 10003-1 第 7 章构建为双套文档， 文件结构按 WEIF 10003-2。本章陈述转换器应履行的 构建义务；其不重新定义格式。两套应为并列结构： 任一套不得内嵌于、附加于另一套或被另一套作为 嵌入文件引用，产物不得包含任一套在另一套内的 嵌入文件附件。

== 9.2 Binding mechanism

Except in preservation mode, where 6.3(a) applies, the converter shall establish all three elements of the binding mechanism (WEIF 10003-1, 3.5):

+ beacon magic at byte offset 14, in the PDF header comment line, immediately following the binary marker required by the applicable PDF/A specification. The beacon shall not be placed literally adjacent to the PDF magic in a position that displaces or precedes the binary marker; that placement fails the gate and is prohibited;
+ shared resources stored once under 9.3;
+ intermediate-representation digest alignment: the SHA-256 digest of the intermediate representation declared in the manifest and the digest declared in the PDF set metadata shall be present and shall agree. Metadata extension declarations required for the product's own declarations shall be complete and valid for the declared tier.
原字节保留模式（6.3(a) 适用）除外，转换器应建立 绑定机制（WEIF 10003-1，3.5）的全部三项： (a) 信标魔数位于字节偏移 14、PDF 文件头注释行内、 紧随适用 PDF/A 规范要求的二进制标记之后。信标不得 置于字面紧贴 PDF 魔数而挤占或先于二进制标记的 位置；该放置一致性判定不通过且为禁止； (b) 依 9.3 只存储一份的共享资源； (c) 中间表示摘要对齐：清单中声明的中间表示 SHA-256 摘要与 PDF 套元数据中声明的摘要应存在 且一致。产物自身声明所需的元数据扩展声明应完整 且对所声明等级有效。

== 9.3 Shared resources

An image stream carried in both sets' rendering shall be stored once, in the PDF set, and referenced from the UOTX set manifest by byte offset, length and SHA-256 digest. The PDF set shall be self-contained and valid without the UOTX set: extracted alone, it shall remain a conforming document of its declared tier. A shared-resource reference whose digest does not match the referenced bytes is a structural failure under 10.3.

两套呈现均携带的图像流应只存储一份于 PDF 套， 并由 UOTX 套清单以字节偏移、长度与 SHA-256 摘要 引用。PDF 套应自包含且不依赖 UOTX 套而有效： 单独抽出时，其应仍为所声明等级的一致性文档。 摘要与所引用字节不符的共享资源引用为 10.3 之下 的结构失败。

== 9.4 Fonts

Every font used by the PDF set shall be fully embedded. Subsetting is permitted; removal of hinting bytecode is permitted, the declared tiers requiring full embedding and not hinting. Glyph outlines, widths and, where the tier requires it, ToUnicode mapping shall be retained in the subset. A glyph absent from the subset shall be declared under 8.3 and Clause 11. Where the UOTX set carries font parts under WEIF 10003-1, 8.4, the converter should embed a subset of every face used by either set, with licence texts travelling with the font parts, and shall register family, style, PostScript name, subset scope and coverage in the manifest. Only faces whose licence permits embedding and redistribution shall be embedded.

PDF 套所用每种字体应全嵌入。子集化允许；去除 hinting 字节码允许，所声明等级要求全嵌入而不要求 hinting。字形轮廓、宽度及该等级要求处的 ToUnicode 映射应在子集中保留。子集中缺席的字形应依 8.3 与 第 11 章声明。UOTX 套依 WEIF 10003-1，8.4 载有字体 部件时，转换器宜内嵌任一套所用每种字体的子集、 许可文本随字体部件同行，并应在清单中登记字族、 样式、PostScript 名称、子集范围与覆盖。仅许可允许 内嵌与再分发的字体方可内嵌。

== 9.5 Size-reduction means

Size reduction shall be achieved only by means that remain subject to the gate, including: font subsetting and hinting removal under 9.4; image re-encoding under 7.5; shared resources under 9.3; omission of the fallback rendition where WEIF 10003-2 permits omission outside the archive profile, with regeneration from the intermediate representation remaining possible; and metadata compaction that retains every declaration the tier and this part require. A means that the gate rejects for the declared tier shall not be retained for the sake of size: the converter shall withdraw the means, re-convert, and re-apply the gate, or fail under 10.4.

体积缩减应仅以仍受一致性判定约束的手段实现， 包括：9.4 之下的字体子集化与 hinting 去除；7.5 之下的图像重编码；9.3 之下的共享资源；在 WEIF 10003-2 允许档案类别以外省略备用呈现处 省略之、且仍可由中间表示再生；以及保留该等级 与本部所要求全部声明的元数据紧凑化。一致性判定 对所声明等级拒绝的手段，不得为体积而保留： 转换器应撤回该手段、重新转换并重新执行一致性 判定，或依 10.4 失败。

== 9.6 Same-source intermediate representation

Both sets shall be generated from, or in preservation mode declared against, a single intermediate representation. The intermediate representation shall be parseable by the reference parser, and its page count shall agree with the PDF set page count. Editing the product regenerates both sets from the edited representation (WEIF 10003-1, 7.3); a converter shall not deliver sets known to diverge.

两套应由单一中间表示生成，或在原字节保留模式下 对单一中间表示声明。中间表示应可由参考解析器 解析，其页数应与 PDF 套页数一致。编辑产物时 两套由编辑后的表示重新生成（WEIF 10003-1，7.3）； 转换器不得交付已知不一致的两套。

= 10 Conformance gate

== 10.1 Supremacy of the gate

The conformance gate is the highest-priority rule of this part. Size reduction shall not be obtained by violating the declared tier, this part, or WEIF 10003-1 or WEIF 10003-2. A product that fails the gate is an unsuccessful conversion however small it is, and a product that passes the gate but is larger than its source is governed by keep-if-smaller disposition, not by gate failure. No user override, batch setting or size target suspends this clause.

一致性判定为本部最高优先规则。体积缩减不得以 违背所声明等级、本部或 WEIF 10003-1、 WEIF 10003-2 取得。一致性判定未通过的产物无论 多小均为不成功转换；一致性判定通过但大于源文件 的产物由保留较小文件处置管辖，而非判定失败。 任何用户覆盖、批量设置或体积目标均不中止本章。

== 10.2 Gate composition by tier

The gate shall be applied to each product document individually. Its composition by tier is:

+ tiers 3b, 3u, UA1 and UA2: validation of the PDF set by the designated validator at the flavour of Table 6, plus the structural checks of 10.3;
+ tiers R, E-3 and X: validation by the designated validator at flavour 3b as base gate, plus the tier structural checks of 10.3, declared as base gate plus structural checks and not as official validation.
The designated validator is the validator named in the conversion report with its version. Where the product file name suffix is not a PDF suffix, the converter shall invoke the validator in a mode that validates the byte sequence rather than rejecting the suffix, and shall record that mode; a suffix rejection is not a gate result.

一致性判定应对每一产物文档逐个执行。其按等级的 构成如下：(a) 3b、3u、UA1 与 UA2 等级：由指定 验证器按表 6 形式验证 PDF 套，加 10.3 的结构检查； (b) R、E-3 与 X 等级：由指定验证器以 3b 形式验证 为底闸，加 10.3 的等级结构检查，声明为底闸加结构 检查而非官方验证。指定验证器为转换报告中具名并 注明版本的验证器。产物文件名后缀不是 PDF 后缀时， 转换器应以验证字节序列而非拒绝后缀的模式调用 验证器，并记录该模式；后缀拒绝不是一致性判定 结果。

== 10.3 Structural checks

The structural checks shall verify at least:

+ PDF header at offset 0 and, except in preservation mode with declared absence, beacon magic at offset 14 following the binary marker;
+ exactly one payload magic immediately followed by the ZIP local file header signature, located by scanning the full byte sequence;
+ shared tail: file termination by the end-of-file marker carried in the ZIP end-of-central-directory comment;
+ intermediate representation parseable, page count in agreement with the PDF set, and digest alignment between manifest and PDF set metadata;
+ every shared-resource reference digest matching the referenced bytes;
+ fonts fully embedded and output intent present, where the declared tier requires them;
+ metadata declarations complete for the declared tier and for this part's own declarations;
+ the PDF set openable by a conforming PDF processor, text extractable where the executed route carries text, and, for tier R, text and fonts positively confirmed absent;
+ tier-specific declarations: for tier E-3, trim and bleed boxes; for tier X, print output intent, trim box, trapped and print-tier version declarations.
Each check shall be recorded individually as pass, fail or not applicable with reason. A single aggregate pass without per-check records does not satisfy this clause.

结构检查应至少核验：(a) PDF 文件头位于偏移 0，且 除声明缺席的原字节保留模式外，信标魔数位于偏移 14 并在二进制标记之后；(b) 恰一个载荷魔数紧随其后 为 ZIP 本地文件头签名，以扫描完整字节序列定位； (c) 共享尾部：文件以 ZIP 中央目录结束记录注释 字段所载文件结束标记终止；(d) 中间表示可解析、 页数与 PDF 套一致、摘要在清单与 PDF 套元数据间 对齐；(e) 每一共享资源引用摘要与所引用字节相符； (f) 所声明等级要求处，字体全嵌入且输出意图存在； (g) 元数据声明对所声明等级与本部自身声明完整； (h) PDF 套可由一致性 PDF 处理器打开，所执行路线 携带文本时文本可提取，R 等级时文本与字体肯定 确认缺席；(i) 等级特定声明：E-3 等级的裁切框与 出血框；X 等级的印刷输出意图、裁切框、陷印与 印刷等级版本声明。每项检查应逐项记录为通过、 失败或不适用并注明原因。无逐项记录的单一汇总 通过不满足本章。

== 10.4 Failure disposition

Where any gate element fails, the conversion shall be judged unsuccessful for that document. The converter shall either withdraw the offending means and re-convert under 9.5, or deliver no product as successful, state the failing elements and reasons in the report, and retain the source document. It shall not deliver the failing product as successful, shall not silently change the declared tier to one the product passes, and shall not repair source compliance to obtain a pass (4.3). Repair under this clause means repair of the converter's own product construction only.

任一一致性判定要素失败时，该文档的转换应判为 不成功。转换器应撤回致败手段并依 9.5 重新转换， 或不交付任何产物为成功、在报告中陈述失败要素 与原因、并保留源文档。不得将失败产物作为成功 交付，不得静默将所声明等级改为产物能通过的 等级，不得修复源文档合规性以取得通过（4.3）。 本章之下的修复仅指修复转换器自身的产物构建。

== 10.5 Validator unavailable

Where the designated validator is unavailable in the converter's environment, the gate cannot pass. Every affected product shall be reported as gate not executed and conversion unsuccessful for conformance purposes, however the structural checks turn out. A converter in an environment without the designated validator, for example an on-device converter executing structural checks only, shall declare that limitation in every report it produces and shall not claim full conformance to this part for those products (see 14.2). Structural-check results may be reported for information, labelled as such.

指定验证器在转换器环境中不可用时，一致性判定 无法通过。每一受影响产物应报告为一致性判定未 执行、就一致性而言转换不成功，无论结构检查结果 如何。处于无指定验证器环境中的转换器，例如仅 执行结构检查的设备端转换器，应在其生成的每一 报告中声明该限度，且不得为该等产物声称完全符合 本部（见 14.2）。结构检查结果可为资料而报告， 并如此标注。

== 10.6 Gate claims

A gate claim shall name the tier, the validator and its version or the base-gate-plus-structural-checks basis, and the document to which it applies. A passing gate result for the product is not a claim about source compliance (WEIF 10003-1, 6.6). Legacy declarations found in a source or product shall be marked legacy, and conflicting tier declarations shall be marked branched; neither shall be represented as passing.

一致性判定声称应指明等级、验证器及其版本或底闸 加结构检查的基础，以及所适用的文档。产物一致性 判定通过不是关于源文档合规性的声称 （WEIF 10003-1，6.6）。源或产物中发现的历史声明 应标为历史，冲突的等级声明应标为分流；二者均 不得表述为通过。

= 11 Dropped-item declaration and degradation

== 11.1 General rule

Content and features of the source document that are not carried into the product document shall be declared item by item. Silent omission is prohibited. The declaration is part of the conversion report and shall be present even where it is empty, an empty declaration being an explicit statement that nothing was dropped.

未带入产物文档的源文档内容与特性应逐项声明。 禁止静默省略。声明为转换报告的一部分，即使为空 亦应存在，空声明为未丢弃任何内容的显式陈述。

== 11.2 Reason classes

Each dropped item shall carry one reason class from Table 7 and, where countable, a count or extent.

每一未保留项应携带表 7 的一种原因类别，并在可 计数时携带数量或范围。

#table(columns: 2, inset: 5pt, stroke: 0.4pt + luma(160), fill: (x, y) => if y == 0 { rgb("#123A6D") } else if calc.odd(y) { rgb("#EEF3F8") },
  [#text(fill: white, weight: "bold")[Reason class 原因类别]],
  [#text(fill: white, weight: "bold")[Meaning 含义]],
  [not-carried-by-route 路线不携带],
  [executed route does not carry the feature 所执行路线不携带该特性],
  [flattened 压平],
  [feature reduced to a simpler form, identity retained 特性降为较简形式，身份保留],
  [prohibited-by-tier 等级禁止],
  [declared tier prohibits the feature 所声明等级禁止该特性],
  [unreproducible 无法复现],
  [placement or compositing cannot be reproduced 放置或合成无法复现],
  [absent-from-subset 子集缺席],
  [glyph or resource absent from embedded subset 字形或资源缺席于内嵌子集],
  [source-not-recorded 源未记录],
  [origin or value not recorded in source 源中未记录来源或值],
)

== 11.3 Items that shall be declared when not carried

Where present in the source and not carried into the product, at least the following shall be declared: interactive form fields and XFA; signatures; JavaScript; embedded files; annotations; font family, weight and style flattening; vector artwork, backgrounds and colour blocks not reconstructed, with operator or object count; image placement, clipping, masking and transparency not reproduced; text layer lost by raster route, including complex-vector flattening; glyphs absent from the subset; and metadata values not carried. Carriage of any of these as an extension part under WEIF 10003-2, where defined, removes the item from the declaration only where the extension part is actually present and declared in the manifest.

下列各项存在于源中而未带入产物时，至少应声明： 交互表单字段与 XFA；签章；JavaScript；嵌入文件； 批注；字族、字重与样式压平；未重建的矢量图稿、 背景与色块，附算子或对象计数；未复现的图像放置、 裁剪、遮罩与透明度；光栅路线丢失的文本层，包括 复杂矢量拍平；子集中缺席的字形；以及未带入的 元数据值。以 WEIF 10003-2 之下的扩展部件携带 其中任一项（有定义时），仅在扩展部件实际存在并 在清单中声明时，方将该项自声明中移除。

== 11.4 Degradation discipline

Degradation shall proceed only toward lower fidelity classes, shall be declared, and shall leave a record from which the degradation can be audited. A converter shall not degrade a declared tier, a raster class or a fidelity class silently, shall not upgrade a declaration beyond what was executed and verified, and shall not use degradation to conceal a gate failure. Where the gate has not been executed, no degradation decision shall be represented as gate-approved.

降级应仅向较低保真类别进行，应声明，并应留下可 审计降级的记录。转换器不得静默降低所声明等级、 光栅类别或保真类别，不得将声明提升至超出所执行 与所核验者，不得以降级掩盖一致性判定失败。 一致性判定未执行时，任何降级决定不得表述为经 一致性判定批准。

= 12 Size measurement, reporting and keep-if-smaller

== 12.1 Size measurement

Source size and product size are byte counts of the complete files. The size ratio is product size divided by source size, expressed as a percentage to one decimal place in human-readable reports and as a decimal fraction in machine-readable reports. Sizes shall be measured on the final byte sequences as delivered or, where keep-if-smaller disposition discards the product, as produced before discard. No fixed ratio is guaranteed (WEIF 10003-1, 7.4); a ratio shall not be quoted for a document that was not measured, and an estimate shall be labelled an estimate wherever it appears.

源体积与产物体积为完整文件的字节数。体积比例为 产物体积除以源体积，人读报告以一位小数百分比 表示，机读报告以小数表示。体积应在最终交付字节 序列上实测，或在保留较小文件处置舍弃产物时于 舍弃前所生成字节上实测。不保证固定比例 （WEIF 10003-1，7.4）；未实测的文档不得引用比例， 预估在任何出现处应标注为预估。

== 12.2 Conversion report

For each document the converter shall produce a conversion report recording at least the fields of Table 8. The report shall be available in a machine-readable form; a human-readable rendering may accompany it. A batch report shall contain one record per document plus a batch summary (Clause 13).

转换器应为每一文档生成转换报告，至少记录表 8 的 字段。报告应以机读形式提供；可附人读呈现。批量 报告应包含逐文档一条记录加批量汇总（第 13 章）。

#table(columns: 2, inset: 5pt, stroke: 0.4pt + luma(160), fill: (x, y) => if y == 0 { rgb("#123A6D") } else if calc.odd(y) { rgb("#EEF3F8") },
  [#text(fill: white, weight: "bold")[Field 字段]],
  [#text(fill: white, weight: "bold")[Content 内容]],
  [source / product 源 / 产物],
  [identification and byte sizes 标识与字节数],
  [ratio 比例],
  [per 12.1 依 12.1],
  [status 状态],
  [pass, fail, kept-original or locked 通过、失败、保留原文件或锁定],
  [classification 分类],
  [class, measurements, thresholds 类别、测量、阈值],
  [mode / route 模式 / 路线],
  [selected, executed, rule applied, overrides 所选、所执行、所适用规则、覆盖],
  [branch 分支],
  [UOTX 1.3 or UOTX/X 1.3: selected (or declared default applied), produced, manifest declaration (6.7) 所选（或所适用的声明默认）、实际生产、清单声明（6.7）],
  [tier 等级],
  [declared tier and verification basis 所声明等级与核验基础],
  [parameters 参数],
  [raster class, resolution, quality, chroma, codec 光栅类别、分辨率、质量、色度、编解码器],
  [gate 一致性判定],
  [validator and version, per-check records 验证器与版本、逐项检查记录],
  [dropped items 未保留项],
  [declaration of Clause 11 第 11 章声明],
  [disposition 处置],
  [delivered, discarded or retained, with reason 交付、舍弃或保留，附原因],
  [pages 页数],
  [source and product page counts 源与产物页数],
)

== 12.3 Keep-if-smaller disposition

Where the measured product is larger than the source, the converter shall apply keep-if-smaller disposition by default: the source document is retained, the product is discarded, and the report records the disposition as kept-original with both measured sizes and the ratio. Disposition does not apply where the user has explicitly directed delivery of the product regardless of size, where preservation mode was explicitly selected (6.3(b)), or where the declared tier itself was the directing requirement and the user has accepted its size cost; each such exception shall be recorded as an explicit direction. Before execution, a converter should estimate the size outcome where estimation is feasible and warn where the product is estimated larger, so that the disposition is not a surprise after the fact. A discarded product shall not be left in place under a name that presents it as the conversion result.

实测产物大于源文件时，转换器应默认执行保留较小 文件处置：保留源文档、舍弃产物，报告将处置记录 为保留原文件，附两实测体积与比例。下列情形处置 不适用：用户已显式指示无论体积均交付产物； 已显式选择原字节保留模式（6.3(b)）；或所声明等级 本身为决定要求且用户已接受其体积代价；每一此类 例外应记录为显式指示。执行前，转换器宜在可预估 时预估体积结果，并在预估产物更大时警告，使处置 不成为事后意外。舍弃的产物不得以将其呈现为转换 结果的名称留在原处。

== 12.4 Size claims

A size claim shall state the documents measured, their source composition where it affects the ratio, the mode, route, tier and parameters, and the gate outcome. Ratios measured on bloated sources, for example uncompressed raster embedded without re-encoding, shall not be represented as expected ratios for efficiently produced sources, and conversely. Annex A illustrates compliant claim form.

体积声称应陈述所测文档、影响比例的源构成、模式、 路线、等级与参数，以及一致性判定结果。在臃肿源 上实测的比例，例如未经重编码内嵌的未压缩光栅， 不得表述为高效生产源的预期比例，反之亦然。 附录 A 示范合规的声称形式。

= 13 Batch conversion

== 13.1 Inputs

A batch converter shall accept multiple files and directories as inputs, shall offer recursive directory traversal as an explicit option, and shall apply mode, tier, raster class and disposition selections uniformly across the batch except where overridden per document. Parallel execution may be offered; parallelism shall not change per-document outcomes, report content or exit status.

批量转换器应接受多个文件与目录为输入，应提供 递归目录遍历为显式选项，并应在批量内统一适用 模式、等级、光栅类别与处置选择，逐文档覆盖除外。 可提供并行执行；并行不得改变逐文档结果、报告 内容或退出状态。

== 13.2 Per-document isolation and exit status

Failure of one document, including locked, damaged and gate-failed documents, shall not interrupt conversion of the remaining documents. Each document shall receive its own report record and disposition. The batch exit status shall reflect the number of failed documents, capped at a declared maximum not exceeding the platform's defined range; a reference implementation caps the count at 125. Kept-original disposition under 12.3 is not a failure. A batch in which the gate could not be executed for want of the validator shall report every affected document under 10.5, not as passed.

一件文档失败，包括锁定、损坏与一致性判定失败的 文档，不得中断其余文档的转换。每一文档应有其 自身报告记录与处置。批量退出状态应反映失败文档 数，上限为声明的最大值且不超过平台既定范围； 参考实现将计数封顶于 125。12.3 之下的保留原文件 处置不是失败。因缺验证器而无法执行一致性判定 的批量，应将每一受影响文档依 10.5 报告，而非 报告为通过。

== 13.3 Batch report

The batch report shall be producible in a machine-readable form suitable for audit, for example JSON records or a CSV table with one row per document, and shall include the batch summary: documents attempted, passed, failed, kept-original and locked, with total source and product bytes for delivered products. Summary ratios shall be computed from summed bytes, not averaged from per-document ratios.

批量报告应可生成适于审计的机读形式，例如 JSON 记录或逐文档一行的 CSV 表，并应包括批量汇总： 尝试、通过、失败、保留原文件与锁定的文档数， 以及已交付产物的源与产物总字节数。汇总比例应 由字节总和计算，不得由逐文档比例平均。

= 14 Converter conformance

== 14.1 Claims

A converter conforming to this part satisfies WEIF 10003-1, 6.3, and the shall-level requirements of Clauses 4 to 13 of this part for the modes and tiers it claims. A claim shall name this part, its version, the modes and tiers claimed, the designated validator, and any environment limitation. Satisfaction for one mode or tier does not imply satisfaction for another.

符合本部的转换器满足 WEIF 10003-1，6.3，以及本部 第 4 至 13 章对其所声称模式与等级的 shall 级要求。 声称应指明本部、其版本、所声称模式与等级、指定 验证器，以及任何环境限度。一种模式或等级的满足 不意味着另一种的满足。

== 14.2 Declared limitations

A converter shall declare, in its claim and in every affected report, each limitation that prevents full execution of this part in its environment, including: absence of the designated validator (10.5); raster classes or chroma treatments not implemented (7.2); resolutions offered outside Table 5 (7.1); and classification thresholds differing from a reference set (5.3). A converter with a declared limitation may claim partial conformance naming the limitation; it shall not claim full conformance for products affected by the limitation.

转换器应在其声称与每一受影响报告中，声明阻止 其环境完全执行本部的每一限度，包括：指定验证器 缺席（10.5）；未实现的光栅类别或色度处理（7.2）； 表 5 以外提供的分辨率（7.1）；以及与参考集不同 的分类阈值（5.3）。有声明限度的转换器可声称 指明限度的部分一致性；不得为受限度影响的产物 声称完全一致性。

== 14.3 Acceptance

Converter acceptance shall be executed against the sample set of WEIF 10003-4, covering each document class, mode, tier and disposition claimed, in a clean environment, with the gate executed by the designated validator. Acceptance records shall include the conversion reports of the acceptance run. A converter that has not passed acceptance for a claimed mode or tier shall not claim it.

转换器验收应以 WEIF 10003-4 的样本集执行，覆盖 所声称的每一文类别别、模式、等级与处置，在干净 环境中进行，一致性判定由指定验证器执行。验收 记录应包括验收运行的转换报告。未通过某所声称 模式或等级验收的转换器，不得声称之。

= Annex A (informative) Measured conversion data

NOTE — Measurements in this annex that involve raster reconstruction were taken before the zero-rasterization rule (6.4) withdrew that mode. They are retained as historical measured data and do not describe a currently conforming mode. 附录中涉及光栅重建的测量取于零光栅化规则（6.4） 撤销该模式之前，保留为历史实测数据，不描述现行一致 模式。

== A.1 Basis and caveats

The data of this annex were measured on 2026-12-27 with a batch converter and the on-device authoring application UOTP Office (formerly UOTX Office), before this part was drafted. Input composition is stated because it governs the ratios: image and scanned samples were bloated sources with uncompressed raster embedded directly, so their ratios are favourable; the text sample was efficiently produced, so its ratio is conservative. Ratios are product bytes divided by source bytes. Gate results are designated-validator results at the stated flavour unless the basis column says otherwise.

本附录数据于 2026-12-27 在本部起草前以批量转换器 与设备端创作应用实测。陈述输入构成因其管辖比例： 图片与扫描样本为直接内嵌未压缩光栅的臃肿源， 比例好看；文本样本为高效生产，比例保守。比例为 产物字节除以源字节。一致性判定结果为指定验证器 在所述形式下的结果，基础列另有说明者除外。

== A.2 Size outcomes at tier 3b

#table(columns: 6, inset: 5pt, stroke: 0.4pt + luma(160), fill: (x, y) => if y == 0 { rgb("#123A6D") } else if calc.odd(y) { rgb("#EEF3F8") },
  [#text(fill: white, weight: "bold")[Sample 样本]],
  [#text(fill: white, weight: "bold")[Source 源 (B)]],
  [#text(fill: white, weight: "bold")[Product 产物 (B)]],
  [#text(fill: white, weight: "bold")[Ratio 比例]],
  [#text(fill: white, weight: "bold")[Route 路线]],
  [#text(fill: white, weight: "bold")[Gate 判定]],
  [text-heavy, 10 pages 文本型 10 页],
  [47808],
  [25866],
  [54.1%],
  [text 文本],
  [3b pass 通过],
  [image-photo 图片型],
  [5249164],
  [350865],
  [6.7%],
  [raster 光栅],
  [3b pass 通过],
  [scan-simulated 扫描模拟],
  [5490969],
  [388879],
  [7.1%],
  [raster 光栅],
  [3b pass 通过],
  [mixed text and image 图文混排],
  [2203969],
  [101259],
  [4.6%],
  [text-and-image 图文],
  [3b pass 通过],
  [design sample 设计样本],
  [84769],
  [76335],
  [90.0%],
  [text-and-image 图文],
  [3b pass 通过],
  [fusion sample 融合样本],
  [11382],
  [11558],
  [101.6%],
  [text 文本],
  [3b pass 通过],
)

The fusion sample product was larger than its source: an already minimal document carries a fixed dual-set overhead of the order of 2 kB. With keep-if-smaller disposition enabled, the source was retained, the product discarded, and the disposition recorded as kept-original, as 12.3 requires. Earlier lightweight dual-set samples measured 11382 B against a 15406 B single-set source (74%) and 84769 B against 87754 B (97%).

融合样本产物大于其源：已极小化的文档携带约 2 kB 量级的双套固定开销。启用保留较小文件处置后， 源被保留、产物被舍弃、处置记录为保留原文件， 如 12.3 所要求。更早的轻量双套样本实测为 11382 B 对 15406 B 单套源（74%）、84769 B 对 87754 B（97%）。

== A.3 Tier outcomes on one source

#table(columns: 4, inset: 5pt, stroke: 0.4pt + luma(160), fill: (x, y) => if y == 0 { rgb("#123A6D") } else if calc.odd(y) { rgb("#EEF3F8") },
  [#text(fill: white, weight: "bold")[Tier 等级]],
  [#text(fill: white, weight: "bold")[Product 产物 (B)]],
  [#text(fill: white, weight: "bold")[Ratio 比例]],
  [#text(fill: white, weight: "bold")[Verification basis 核验基础]],
  [3b],
  [25866],
  [54.1%],
  [validator 3b pass 验证器 3b 通过],
  [3u],
  [25866],
  [54.1%],
  [validator 3u pass 验证器 3u 通过],
  [UA1],
  [48560],
  [101.6%],
  [validator ua1 pass 验证器 ua1 通过],
  [UA2],
  [48822],
  [102.1%],
  [validator ua2 pass 验证器 ua2 通过],
  [R (scanned sample 扫描样本）],
  [388877],
  [7.1%],
  [3b base gate + R checks pass 底闸 + R 检查通过],
  [E-3],
  [26455],
  [55.3%],
  [3b base gate + checks pass 底闸 + 检查通过],
  [X],
  [26638],
  [55.7%],
  [3b base gate + checks pass 底闸 + 检查通过],
)

The UA1 and UA2 products on the efficiently produced text source were larger than the source: the structure tree has a size cost, and paragraph-granularity merging of structure elements (8.4) reduced that cost from roughly double size to the figures shown. Mixed-content sources at UA1 and UA2 measured 4.7% in the same run, the source composition dominating the ratio.

UA1 与 UA2 产物在高效生产的文本源上大于源文件： 结构树有体积代价，结构元素的段落粒度合并（8.4） 将该代价自约两倍体积降至所示数字。同一运行中 混排源在 UA1 与 UA2 实测为 4.7%，源构成主导比例。

== A.4 Modes and raster classes on device

The on-device authoring application UOTP Office (formerly UOTX Office) exercised the then-current modes of Clause 6: automatic mode with recommendation, preservation mode carrying source bytes unchanged with an appended set of about 2 kB and declared beacon absence, and raster reconstruction at the three classes of Clause 7 — class 246 at Q80, class 257 at Q83 with 4:2:0, class 273 at Q85 with 4:2:2 as default — with a purpose-built JPEG encoder controlling chroma sampling directly. For class 246 the exercised treatment was no subsampling; 4:4:0 was subsequently defined as a co-equal optional treatment with no subsampling remaining the default (7.2). The on-device gate executed structural checks only and declared that limitation; desktop-assembled samples from the same routes passed the designated validator at flavour 3b. Under 10.5 and 14.2 the on-device products are partial-conformance products until the gate is executed with the designated validator.

设备端创作应用实测了第 6 章的三种模式：带推荐的 自动模式；原字节保留模式，源字节原样、附加套约 2 kB、声明信标缺席；以及第 7 章三类别的光栅重建 ——246 类 Q80、257 类 Q83 配 4:2:0、273 类 Q85 配 4:2:2 为默认——以自写 JPEG 编码器直接控制色度 采样。246 类实测处理为无降采样；4:4:0 随后被定义 为并列可选处理，无降采样仍为默认（7.2）。设备端 一致性判定仅执行结构检查并声明该限度；同路线的 桌面组装样本通过指定验证器 3b 形式。依 10.5 与 14.2，设备端产物在以指定验证器执行一致性判定 之前为部分一致性产物。

== A.5 Gate liveness

In the batch-converter run the gate rejected every product in one round when the validator refused the product file name suffix; invoking the validator in byte-sequence mode (10.2) restored passing results for conforming products. An encrypted sample in the same batch failed explicitly with incorrect passphrase while a sibling document passed, and the batch exit status reflected the single failure, as 13.2 requires.

批量转换器运行中，验证器拒绝产物文件名后缀时， 一致性判定在一轮中拒绝了每一产物；以字节序列 模式调用验证器（10.2）后，一致性产物的通过结果 恢复。同批一件加密样本以口令不正确显式失败， 同批另一文档通过，批量退出状态反映该单一失败， 如 13.2 所要求。

= Annex B (informative) Worked dispositions

== B.1 Larger product, gate passed

Source 11382 B, product 11558 B, ratio 101.6%, gate 3b pass, no explicit direction: keep-if-smaller disposition applies; source retained, product discarded, status kept-original. The gate pass is recorded; it does not compel delivery of the larger product.

源 11382 B、产物 11558 B、比例 101.6%、一致性判定 3b 通过、无显式指示：保留较小文件处置适用；保留 源、舍弃产物、状态为保留原文件。一致性判定通过 予以记录；其不强制交付较大的产物。

== B.2 Tier-directed larger product

Source 47808 B, tier UA1 product 48560 B, ratio 101.6%, gate ua1 pass, user directed tier UA1 and accepted its size cost: product delivered under the explicit-direction exception of 12.3, exception recorded. Without that direction, B.1 would apply.

源 47808 B、UA1 等级产物 48560 B、比例 101.6%、 一致性判定 ua1 通过、用户指示 UA1 等级并接受其 体积代价：产物依 12.3 显式指示例外交付，例外 予以记录。无该指示时，适用 B.1。

== B.3 Preservation of a non-conforming source

Preservation mode selected for a source that fails the declared tier: product bytes are the source bytes plus the appended set, gate fails on the preserved bytes, conversion judged unsuccessful under 10.4, source retained, reason stated. The converter does not repair the source; source compliance is referred to the producing process (4.3).

对未通过所声明等级的源选择原字节保留模式： 产物字节为源字节加附加套，一致性判定在保留 字节上失败，转换依 10.4 判为不成功，保留源、 陈述原因。转换器不修复源；源文档合规性转交 生产过程（4.3）。

== B.4 Conflicting tier request

A request for tier R with a searchable text layer in the PDF set combines conflicting requirements (8.10(a)). The converter refuses the combination and offers the branches: tier R pure raster, with any text carriage in the UOTX set declared under 6.4; or a text-carrying tier such as 3u. It does not invent a hidden text layer to satisfy both.

请求 R 等级且 PDF 套带可检索文本层，组合了冲突 要求（8.10(a)）。转换器拒绝该组合并提供分支： R 等级纯光栅，UOTX 套的任何文本携带依 6.4 声明； 或 3u 等带文本等级。其不发明隐藏文本层以同时 满足二者。

= Annex C (informative) Open items

The following items are open at the time of writing and are recorded so that no clause of this part is read as settling them:

+ the compliance status, under a PDF/R declaration, of carrying text in the UOTX set that the PDF set prohibits (6.4, 8.6);
+ official validation for tiers R, E-3 and X, and the delivery wording for those tiers if a validator becomes available (8.6 to 8.8);
+ whether tier 3u should become the default tier in a future edition; tier 3b is the default in this edition (8.1);
+ encoder support for the optional 4:4:0 treatment of class 246 across converter environments (7.2);
+ admission of the PDF/A-4 series to the matrix in a future edition (8.9);
+ the protocol version designation of UOTP itself, registered separately from family and part versions (WEIF 10003-1, 5.1).
下列事项在起草时开放，记录于此，以免本部任何 条款被读作已定论：(a) PDF/R 声明下，在 UOTX 套 携带 PDF 套所禁止文本的合规状态（6.4、8.6）； (b) R、E-3 与 X 等级的官方验证，以及验证器可用时 该三等级的交付措辞（8.6 至 8.8）；(c) 3u 等级在 未来版本是否应成为默认等级；本版默认等级为 3b （8.1）；(d) 各转换器环境对 246 类可选 4:4:0 处理 的编码器支持（7.2）；(e) PDF/A-4 系列在未来版本 进入矩阵（8.9）；(f) UOTP 自身的协议版本标识， 与家族及部版本分别登记（WEIF 10003-1，5.1）。

= 8 WEIF 1.5 转换修订（10031-1，现行）

转换产物清单 #raw("formatVersion") 应为 #raw("1.5")，#raw("weif") 应为 #raw("10031-1(1.5)")。编号沿革同框架部 9.1。转换应零光栅化， 只改容器结构不改源性质。落盘时应重算双套三摘要并覆盖 改写原 SHA-256，偏移与中央目录精确重算。源文档合规性 责任归属不变：UOTP 只管转换成功与产物一致性申报。 图片坐标固定不可拖拽，文字绕排不撞图。参考应用按钮 独立、命令单向，Rust 与 WebAssembly Typst 排版芯接口 未嵌入应申报。

= Bibliography

- WEIF 10003-1:2026, Framework, first edition (terms, dual-set model, conformance roles).
- WEIF 10003-2:2026, UOTX format, first edition.
- WEIF 10003-4:2026, Conformance testing, first edition.
- UOTP draft protocol: lightweight dual-set conversion protocol, 2026-12-27 (content carried into this part).
- Batch converter measured report: PDF to lightweight dual-set conversion, 2026-12-27 (Annex A data).
- Lightweight dual-set measured report: shared-resource size reduction, 2026-12-27 (Annex A data).
- UOTP Office (formerly UOTX Office) on-device authoring application reports, versions 1.1 to 1.7, 2026-12-27 (modes and raster classes, Annex A).
_End of WEIF 10003-3:2026, first edition._ _WEIF 10003-3:2026 第一版完。_

#align(center)[— End of WEIF 10003-3:2026, first edition —]
