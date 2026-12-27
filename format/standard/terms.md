# WEIF 10003 — Terms and Definitions / 术语和定义

**Document status / 文件状态:** International Standard, first
edition, 2026-12-27. This is Clause 3 of WEIF 10003-1:2026 and
applies to the whole series: WEIF 10003-2:2026 (UOTX format),
WEIF 10003-3:2026 (UOTP conversion protocol) and
WEIF 10003-4:2026 (conformance testing) use these terms without
redefinition. Term numbering is stable within the edition;
terms 3.56 to 3.66 align the clause with the format, conversion
and testing parts and with the embedded-font provisions of
WEIF 10003-1 8.4.
国际标准，第一版，2026-12-27。本文件为 WEIF 10003-1:2026
第 3 章，适用于全系列：WEIF 10003-2:2026（UOTX 格式）、
10003-3:2026（UOTP 转换协议）与 10003-4:2026（一致性
测试）使用这些术语而不重新定义。术语编号在本版内稳定；
3.56 至 3.66 使本章与格式、转换、测试各部及
WEIF 10003-1 8.4 字体内嵌条款对齐。

**Language convention / 语言约定:** The English text is normative.
The Chinese text is an annotated translation （注译） provided for
comprehension; in case of divergence, the English text prevails.
英文文本为规范性文本。中文文本为注译，供理解之用；
如有歧义，以英文文本为准。

**Colloquial aliases / 口语别名:** Terms marked
"informative alias" are family-internal colloquial expressions.
They shall not be used in normative clauses of the WEIF 10003 series.
标注“资料性别名”者为家族内部口语表达，不得用于
WEIF 10003 系列的规范性条款。

---

## 3.1 dual-set document — 双套文档

A single byte sequence containing two complete, independently
interpretable document sets in parallel arrangement (3.4): a PDF set
(3.2) and a UOTX set (3.3), neither of which embeds the other.
同一字节序列内以并列结构（3.4）包含两套完整、可独立解释的
文档集：PDF 套（3.2）与 UOTX 套（3.3），二者互不内嵌。

## 3.2 PDF set — PDF 套

The portion of a dual-set document, beginning at byte offset 0 with
the PDF header, that conforms to ISO 32000 and to the declared
conformance tier (3.16), and that is interpretable by a conforming
PDF processor without reference to the UOTX set.
双套文档中自字节偏移 0 处 PDF 文件头开始的部分，符合
ISO 32000 及所声明的一致性等级（3.16），可由一致性 PDF
处理器独立解释，无需引用 UOTX 套。

## 3.3 UOTX set — UOTX 套

The portion of a dual-set document, beginning with the payload magic
(3.7), that consists of an Open Packaging Conventions package
containing the intermediate representation (3.10), a manifest (3.30)
and associated parts (3.28).
双套文档中自载荷魔数（3.7）开始的部分，由开放打包约定
（OPC）包构成，包含中间表示（3.10）、清单（3.30）及
相关部件（3.28）。

## 3.4 parallel arrangement — 并列结构

The structural relationship in which the PDF set and the UOTX set
occupy disjoint, consecutive byte ranges of one file, connected only
by the binding mechanism (3.5) and the shared tail (3.8); neither set
is contained in, attached to, or referenced as an embedded file by
the other.
PDF 套与 UOTX 套占据同一文件内互不重叠、彼此相接的字节
区间的结构关系，二者仅由绑定机制（3.5）与共享尾部（3.8）
连接；任一套均不被另一套包含、附加或作为嵌入文件引用。

NOTE — Informative alias: “两片薄薄的东西贴在一起”
（two thin sheets stuck together). 资料性别名：“薄薄两层”。

## 3.5 binding mechanism — 绑定机制

The set of three defined connections between the two sets of a
dual-set document: (a) the beacon magic (3.6), (b) shared resources
(3.9) stored once and referenced by offset, length and digest, and
(c) digest alignment of the intermediate representation between the
manifest and the PDF set metadata.
双套文档两套之间的三项既定连接：(a) 信标魔数（3.6）；
(b) 只存储一份、以偏移、长度与摘要引用的共享资源（3.9）；
(c) 中间表示摘要在清单与 PDF 套元数据之间的对齐。

NOTE — Informative alias: “粘合剂” (glue); “粘合剂三件”
(the three glue items). 资料性别名：“粘合剂”。

## 3.6 beacon magic — 信标魔数

The 16-octet UOTX magic sequence occurring in the PDF header comment
line of a dual-set document, at byte offset 14, immediately following
the binary marker required by the applicable PDF/A specification.
The beacon magic serves identification only and does not introduce
the UOTX set payload.
双套文档 PDF 文件头注释行中的 16 字节 UOTX 魔数序列，
位于字节偏移 14，紧随适用 PDF/A 规范要求的二进制标记之后。
信标魔数仅用于识别，不引入 UOTX 套载荷。

## 3.7 payload magic — 载荷魔数

The 16-octet UOTX magic sequence immediately followed by the ZIP
local file header signature `PK\x03\x04`, marking the beginning of
the UOTX set. In a single-set UOTX document, the payload magic
occurs at byte offset 0.
紧随其后为 ZIP 本地文件头签名 `PK\x03\x04` 的 16 字节
UOTX 魔数序列，标志 UOTX 套的起始。在单套 UOTX 文档中，
载荷魔数位于字节偏移 0。

## 3.8 shared tail — 共享尾部

The termination structure of a dual-set document in which the PDF
cross-reference start offset and end-of-file marker are carried in
the comment field of the ZIP end-of-central-directory record, so
that both sets are complete within one byte sequence.
双套文档的终止结构：PDF 交叉引用起始偏移与文件结束标记
置于 ZIP 中央目录结束记录的注释字段内，使两套在同一
字节序列内各自完整。

## 3.9 shared resource — 共享资源

A resource, typically an image stream, stored once in one set and
referenced from the other set by byte offset, length and SHA-256
digest, without duplication of its byte content.
只在一套中存储一份、由另一套以字节偏移、长度与 SHA-256
摘要引用的资源（通常为图像流），其字节内容不重复存储。

## 3.10 intermediate representation (IR) — 中间表示

The fixed-coordinate document model, serialized as
`uotx/document.fb`, consisting of pages (3.12) and boxes (3.11),
from which both sets of a dual-set document are generated and
against which their mutual consistency is verified by digest.
以 `uotx/document.fb` 序列化的固定坐标文档模型，由页面
（3.12）与盒（3.11）构成；双套文档的两套均由其生成，
二者的一致性以摘要核验。

## 3.11 box — 盒

The atomic layout unit of the intermediate representation, defined
by an identifier, a fixed-coordinate rectangle, a kind
(text, image, vector or table-cell), and optional text, style,
font-size and resource-reference attributes.
中间表示的原子排版单位，由标识符、固定坐标矩形、种类
（文本、图像、矢量或表格单元格）及可选的文本、样式、
字号与资源引用属性定义。

## 3.12 page model — 页面模型

The representation of one page in the intermediate representation,
defined by page width and height in fixed-point units (3.13) and
an ordered sequence of boxes.
中间表示中一页的表示，由以定点单位（3.13）计的页面
宽度、高度及有序盒序列定义。

## 3.13 fixed coordinate — 固定坐标

A coordinate expressed as an integer number of 1/100 mm units,
with origin at the top-left corner of the page, increasing rightward
and downward. Floating-point coordinates do not occur in the
intermediate representation.
以 1/100 mm 为单位的整数坐标，原点位于页面左上角，
向右、向下递增。中间表示中不出现浮点坐标。

## 3.14 conformance gate — 一致性判定

The mandatory verification procedure applied to each product
document, comprising validation of the PDF set against its declared
conformance tier by a designated validator and the structural checks
defined in WEIF 10003-3. Failure of the gate constitutes failure of
the conversion.
对每一产物文档强制执行的核验程序，包括由指定验证器按
所声明等级验证 PDF 套，以及 WEIF 10003-3 定义的结构检查。
一致性判定未通过即转换未通过。

NOTE — Informative alias: “协议闸” (protocol gate).
资料性别名：“协议闸”“闸”。

## 3.15 size reduction — 体积缩减

The reduction of document byte size by defined means, including
font subsetting, image re-encoding, resource sharing and metadata
compaction, each subject to the conformance gate (3.14).
以既定手段减小文档字节体积，包括字体子集化、图像
重编码、资源共享与元数据紧凑化；每一手段均受
一致性判定（3.14）约束。

NOTE — Informative alias: “瘦身” (slimming).
资料性别名：“瘦身”。

## 3.16 conformance tier — 一致性等级

One of the seven defined declaration classes for the PDF set:
PDF/A-3u, PDF/A-3b, PDF/UA-1, PDF/UA-2, PDF/R, PDF/E series and
PDF/X, each with its own declaration mechanism and verification
method, between which a converter selects per document.
PDF 套的七个既定声明类别之一：PDF/A-3u、PDF/A-3b、
PDF/UA-1、PDF/UA-2、PDF/R、PDF/E 系列与 PDF/X；
每一等级有其声明机制与核验方法，转换器逐文档选择等级。

NOTE — Informative alias: “档” (tier). 资料性别名：“档”。

## 3.17 dropped-item declaration — 未保留项声明

The explicit, itemized record of source-document features that are
not carried into the product document, including the reason class
for each item. Silent omission of content is prohibited.
对未带入产物文档的源文档特性的显式逐项记录，包括每项
的原因类别。禁止静默省略内容。

NOTE — Informative alias: “dropped 申报”.
资料性别名：“dropped”。

## 3.18 preservation mode — 原字节保留模式

A conversion mode in which the source PDF byte sequence is carried
unchanged as the PDF set and a UOTX set is appended in parallel
arrangement, so that product size exceeds source size only by the
size of the appended set.
一种转换模式：源 PDF 字节序列原样作为 PDF 套，UOTX 套
以并列结构附加，产物体积仅比源文件多出附加套的体积。

## 3.19 raster reconstruction — 光栅重建

A conversion mode in which each source page is rendered to a raster
image at a declared resolution and re-encoded, without retention of
the source text layer or vector content.
一种转换模式：将源文件每页按声明分辨率渲染为光栅图像
并重编码，不保留源文本层与矢量内容。

NOTE — Informative alias: “整页拍照片” (photographing the page).
资料性别名：“光栅路线”。

## 3.20 layout reconstruction — 版式重建

A conversion mode in which the product document is regenerated from
extracted text and image content placed at fixed coordinates,
approximating the source layout without pixel-level fidelity.
一种转换模式：由提取的文本与图像内容按固定坐标重新
生成产物文档，近似源版式，不保证像素级保真。

## 3.21 keep-if-smaller disposition — 保留较小文件处置

The disposition in which, when a product document is larger than
its source document, the source document is retained, the product
is discarded, and the disposition is recorded in the conversion
report.
当产物文档大于源文档时，保留源文档、舍弃产物，并将该
处置记录于转换报告的处置方式。

## 3.22 converter — 转换器

A processor that accepts a source document and produces a product
document in accordance with WEIF 10003-3, including mode selection,
tier selection, gate verification and reporting.
接受源文档并按 WEIF 10003-3 生成产物文档的处理器，
包括模式选择、等级选择、一致性判定核验与报告。

## 3.23 parser — 解析器

A processor that reads a UOTX or dual-set document and reports its
structure, intermediate representation, text content and conformance
status, without modifying the document.
读取 UOTX 或双套文档并报告其结构、中间表示、文本内容
与一致性状态、不修改文档的处理器。

## 3.24 viewer — 查看器

A processor that renders a dual-set or UOTX document for human
reading, selecting the set to render according to the trigger rule
(3.49).
将双套或 UOTX 文档渲染供人阅读的处理器，按触发规则
（3.49）选择所渲染的套。

## 3.25 conforming file — 一致性文件

A file that satisfies all applicable shall-level requirements for
its declared class (dual-set, single-set UOTX, or text transport
envelope) in the relevant part of WEIF 10003.
满足 WEIF 10003 相关部中其所声明类别（双套、单套 UOTX
或文本传输信封）全部适用 shall 级要求的文件。

## 3.26 conforming processor — 一致性处理器

A converter, parser or viewer that satisfies all applicable
shall-level requirements for its role in WEIF 10003-1 Clause 6.
满足 WEIF 10003-1 第 6 章中其角色全部适用 shall 级要求
的转换器、解析器或查看器。

## 3.27 source document — 源文档

The input document presented to a converter. The compliance of the
source document with external specifications is outside the scope
of WEIF 10003-3 (see 3.45).
提交给转换器的输入文档。源文档对外部规范的合规性不在
WEIF 10003-3 范围内（见 3.45）。

## 3.28 part — 部件

A named byte stream within an Open Packaging Conventions package,
identified by a part name and a content type.
开放打包约定包内具名的字节流，由部件名与内容类型标识。

## 3.29 relationship — 关系

A typed, directed connection from a source part, or from the
package, to a target part, recorded in a relationships part
(`.rels`) in accordance with the Open Packaging Conventions.
自源部件或包本身指向目标部件的具类型有向连接，按开放
打包约定记录于关系部件（`.rels`）。

## 3.30 manifest — 清单

The part `META-INF/manifest.json`, recording the digest of each
part, shared-resource references, the declared profile and the
conversion mode, against which package integrity is verified.
部件 `META-INF/manifest.json`，记录各部件摘要、共享资源
引用、所声明的类别与转换模式，包完整性据此核验。

## 3.31 content types part — 内容类型部件

The part `[Content_Types].xml`, declaring the content type of each
part in the package in accordance with the Open Packaging
Conventions.
部件 `[Content_Types].xml`，按开放打包约定声明包内
各部件的内容类型。

## 3.32 mimetype part — 媒体类型部件

The first part in the UOTX set package, stored without compression,
whose content declares the media type of the document.
UOTX 套包内的第一个部件，以不压缩方式存储，其内容
声明文档的媒体类型。

## 3.33 fallback rendition — 备用呈现

A pre-rendered rendition of document pages, typically
`fallback/page.svg`, carried in the UOTX set for processors that do
not interpret the intermediate representation. It may be omitted in
size-reduced documents and regenerated from the intermediate
representation; it is required in the archive profile (3.34).
文档页面的预渲染呈现（通常为 `fallback/page.svg`），
载于 UOTX 套内供不解释中间表示的处理器使用。体积缩减
文档可省略并由中间表示再生；档案类别（3.34）中为必备。

## 3.34 archive profile — 档案类别

The profile UOTX/A-1: a set of requirements for long-term
preservation of UOTX documents, including self-containment,
embedded fonts and colour profiles, deterministic packaging, and
prohibition of encryption.
类别 UOTX/A-1：UOTX 文档长期保存的要求集，包括
自包含、字体与色彩配置文件内嵌、确定性打包及禁止加密。

## 3.35 sealed part — 封存部件

A part whose content is encrypted and integrity-protected, readable
only upon presentation of a passphrase. A parser without the
passphrase shall report the part as locked and shall not simulate
successful parsing.
内容经加密与完整性保护、须凭口令读取的部件。无口令的
解析器应将该部件报告为锁定，不得模拟解析成功。

## 3.36 declarative form — 声明式表单

A form definition part (`uotx/forms.xml`) describing fields and
constraints without executable script, with field values recorded in
a separate part so that filling a form does not modify the
intermediate representation.
描述字段与约束、不含可执行脚本的表单定义部件
（`uotx/forms.xml`）；字段值记录于独立部件，填写表单
不修改中间表示。

## 3.37 media part — 媒体部件

An audio or video part accompanied by a media declaration
(`uotx/media.xml`) specifying codec, poster image and captions;
automatic playback and network access are prohibited by declaration.
附有媒体声明（`uotx/media.xml`）的音频或视频部件，
声明指定编解码器、预览图与字幕；声明禁止自动播放与
网络访问。

## 3.38 signature part — 签章部件

A part (`_xmlsignatures/`) carrying a digital signature over defined
package content, in the Open Packaging Conventions signature
structure.
载有对既定包内容之数字签名的部件（`_xmlsignatures/`），
采用开放打包约定的签章结构。

## 3.39 permission declaration — 权限声明

A declarative statement of permitted operations on a document.
A permission declaration is not, by itself, an enforcement
mechanism, and shall not be represented as one.
关于文档许可操作的声明式陈述。权限声明本身不是强制
执行机制，不得表述为强制机制。

## 3.40 text transport envelope — 文本传输信封

An optional pure-text (UTF-8) serialization of a UOTX document in
one of three flavours — plain, transparent (3.41) and
exact-reconstruction (3.42) — intended for transport and parsing
entry, not as the primary format.
UOTX 文档的可选纯文本（UTF-8）序列化，分明文、完全透明
（3.41）与精确重建（3.42）三种形式，用于运输与解析入口，
不作主格式。

NOTE — Informative alias: “纯文本外包装” (plain-text wrapping).
资料性别名：“外包装”。

## 3.41 transparent flavour — 完全透明形式

The text transport flavour in which metadata, part inventory,
relationships, intermediate representation, styles, forms and
validation rules are expressed in plain text, and only inherently
binary content is encoded in base64.
文本传输形式之一：元数据、部件清单、关系、中间表示、
样式、表单与校验规则均以明文表达，仅天然二进制内容
以 base64 编码。

## 3.42 exact-reconstruction flavour — 精确重建形式

The text transport flavour carrying plain-text intermediate
representation together with chunked base64 of the original byte
sequence, each chunk protected by its digest, permitting
byte-identical reconstruction.
文本传输形式之一：载有明文中间表示及原字节序列的分块
base64，每块以摘要保护，可逐字节重建。

## 3.43 product document — 产物文档

The output document produced by a converter, together with its
conversion report.
转换器生成的输出文档，及其转换报告。

## 3.44 conversion report — 转换报告

The record accompanying a product document, stating source and
product sizes and their ratio, selected mode and tier, parameters,
gate result and dropped-item declaration.
随产物文档的记录，陈述源与产物体积及其比例、所选模式
与等级、参数、一致性判定结果与未保留项声明。

## 3.45 source compliance — 源文档合规性

The conformity of a source document with specifications external to
WEIF 10003, including PDF/A. Source compliance is the
responsibility of the producing process, not of the converter.
源文档对 WEIF 10003 以外规范（包括 PDF/A）的符合性。
源文档合规性的责任归属为生产过程，非转换器。

NOTE — Informative expression: “合规出问题找 syn 家族”
（compliance problems belong to the syn family).
资料性表述：“找 syn 家族理论”。

## 3.46 degradation — 降级

The defined, declared reduction of a document feature to a lower
fidelity class during conversion. Degradation proceeds only toward
lower classes and is recorded in the dropped-item declaration.
转换中将文档特性按既定方式、经声明地降至较低保真
类别。降级只向较低类别进行，并记录于未保留项声明。

## 3.47 provenance — 来源谱系

The verifiable origin and derivation history of document content.
Provenance shall not be fabricated: content whose origin is not
recorded is declared as not recorded.
文档内容可核验的来源与派生历史。来源谱系不得虚构：
来源未记录的内容应声明为未记录。

## 3.48 extension part — 扩展部件

A part introducing a capability beyond the base format, connected
by a relationship (3.29) and ignorable by processors that do not
implement the capability, without modification of the intermediate
representation.
引入基础格式以外能力的部件，以关系（3.29）连接，
未实现该能力的处理器可忽略之，且不修改中间表示。

NOTE — Informative alias: “结构修复剂” (structural repair agent);
“沾点修复剂” (with a little repair agent applied).
资料性别名：“修复剂”。

## 3.49 trigger rule — 触发规则

The rule by which a processor selects the set to interpret:
a PDF processor interprets the PDF set from offset 0; a WEIF
processor scans for the payload magic and interprets the UOTX set.
处理器选择所解释之套的规则：PDF 处理器自偏移 0 解释
PDF 套；WEIF 处理器扫描载荷魔数并解释 UOTX 套。

NOTE — Informative expression: “触发哪个渲染器哪个就用哪套”.
资料性表述同前。

## 3.50 core engine — 核心引擎

The optional WebAssembly module `engine/core.wasm` carried in the
UOTX set, executing with zero imports and therefore zero ambient
authority. The core engine is an accelerator; comprehension of the
document shall not depend on it.
载于 UOTX 套内的可选 WebAssembly 模块
`engine/core.wasm`，以零导入运行，因而无环境权限。
核心引擎为加速器；文档的理解不得依赖于它。

## 3.51 sandbox host — 沙盒宿主

The host process that instantiates the core engine under defined
memory and execution limits and mediates all interaction between
the core engine and the document.
在既定内存与执行限额下实例化核心引擎、并中介核心引擎
与文档之间全部交互的宿主进程。

## 3.52 reference parser — 参考解析器

The parser distributed with the specification, samples and
acceptance script as the parsing entry point for implementers.
随规范、样本与验收脚本分发、作为实现者解析入口的
解析器。

## 3.53 sample set — 样本集

The defined collection of sample documents covering each document
class, tier and disposition, against which acceptance is executed.
覆盖每一文档类别、等级与处置的既定样本文档集合，
验收据此执行。

## 3.54 normative — 规范性

Describing content that forms part of the requirements of a
specification and against which conformance is assessed.
描述构成规范要求一部分、一致性据此评定的内容。

## 3.55 informative — 资料性

Describing content provided for comprehension only, containing no
requirements and not assessed for conformance.
描述仅供理解、不含要求、不作一致性评定的内容。

## 3.56 conversion mode — 转换模式

One of the defined routes by which a converter (3.22) produces a
product document (3.43) from a source document (3.27), including
preservation mode (3.18), raster reconstruction (3.19) and layout
reconstruction (3.20), selected and declared per document in
accordance with WEIF 10003-3.
转换器（3.22）由源文档（3.27）生成产物文档（3.43）的既定
路线之一，包括原字节保留模式（3.18）、光栅重建（3.19）与
版式重建（3.20），按 WEIF 10003-3 逐文档选择并声明。

## 3.57 document class — 文档类别

One of the defined classes of document in the series — dual-set
document (3.1), single-set UOTX document, or text transport
envelope (3.40) — as declared in the manifest (3.30) and
determined by content in accordance with WEIF 10003-2.
本系列既定文档类别之一——双套文档（3.1）、单套 UOTX 文档
或文本传输信封（3.40）——在清单（3.30）中声明，并按
WEIF 10003-2 以内容判定。

## 3.58 embedded font — 内嵌字体

A font face carried within the document itself, as a font part
(3.59), so that rendering does not depend on system fonts or on
downloading fonts (WEIF 10003-1 8.4).
载于文档自身之内、以字体部件（3.59）承载的字体，使呈现
不依赖系统字体，亦不依赖下载字体（WEIF 10003-1 8.4）。

## 3.59 font part — 字体部件

A part (3.28) under `fonts/` carrying an embedded font (3.58) in
WOFF2 format, connected by a relationship (3.29) of type
`https://weif.example/font` and registered in the manifest
(3.30) by family, style, PostScript name, subset scope, character
coverage (3.61), digest and licence.
`fonts/` 下以 WOFF2 格式承载内嵌字体（3.58）的部件（3.28），
以类型为 `https://weif.example/font` 的关系（3.29）连接，
并在清单（3.30）中按字族、样式、PostScript 名称、子集范围、
字符覆盖（3.61）、摘要与许可登记。

## 3.60 font subset — 字体子集

An embedded font (3.58) reduced to the glyphs and layout features
required by the characters the face renders in the document,
within its registered character coverage (3.61).
内嵌字体（3.58）缩减至该字体在文档中呈现之字符所需的
字形与版式特性，范围限于其登记的字符覆盖（3.61）。

## 3.61 character coverage — 字符覆盖

The set of Unicode code points for which a font part (3.59)
actually contains glyphs, registered in the manifest (3.30) as
Unicode ranges. Coverage beyond the registered ranges shall not
be assumed.
字体部件（3.59）实际含有字形的 Unicode 码位集合，在清单
（3.30）中以 Unicode 区间登记。登记范围以外的覆盖不得假定。

## 3.62 font library — 字体库

The font parts (3.59) of a document in their dual role: rendering
of the UOTX set, and resolution of faces named by the PDF set
when a PDF processor lacks the face or an edit requires glyphs
beyond the subsets embedded in the PDF set (WEIF 10003-1 8.4.4).
文档字体部件（3.59）的双向角色：UOTX 套的呈现，以及当 PDF
处理器缺少 PDF 套所命名字体、或编辑需要超出 PDF 套内嵌
子集的字形时，对该字体的解析（WEIF 10003-1 8.4.4）。

## 3.63 conformance test — 一致性测试

A defined procedure in WEIF 10003-4 that verifies one or more
shall-level requirements for a stated role, part, version and,
where applicable, conformance tier (3.16), producing a verdict
(3.64).
WEIF 10003-4 中既定的程序，核验所声明角色、部、版本及
适用时一致性等级（3.16）的一项或多项 shall 级要求，并
产生判定结论（3.64）。

## 3.64 verdict — 判定结论

The outcome of a conformance test (3.63) or test case (3.66):
pass, fail, or not applicable, with the reason recorded where the
outcome is not pass. A verdict of pass shall not be recorded for
a requirement that was not actually verified.
一致性测试（3.63）或测试用例（3.66）的结果：通过、未通过
或不适用；结果非通过时应记录原因。未实际核验的要求不得
记录为通过。

## 3.65 test report — 测试报告

The record evidencing verification under WEIF 10003-4, stating
the role, part, version and, where applicable, tier verified, the
sample set (3.53) used, and the verdict (3.64) for each test case
(3.66).
证明 WEIF 10003-4 之下核验的记录，陈述所核验的角色、部、
版本及适用时的等级、所用样本集（3.53），以及每条测试用例
（3.66）的判定结论（3.64）。

## 3.66 test case — 测试用例

A single executable instance of a conformance test (3.63), with
defined input, procedure and expected outcome, traceable to the
shall-level requirement it verifies.
一致性测试（3.63）的单个可执行实例，具有既定的输入、程序
与预期结果，可追溯至其所核验的 shall 级要求。

---

*End of Clause 3 of WEIF 10003-1:2026, first edition. 66 terms.*
*WEIF 10003-1:2026 第一版第 3 章完。共 66 条。*
