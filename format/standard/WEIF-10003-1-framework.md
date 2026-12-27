# WEIF 10003-1 — WebAssembly Engine Interface Framework
# Part 1: Framework

# WEIF 10003-1 — WebAssembly 引擎接口框架
# 第 1 部：框架

**Document status / 文件状态:** International Standard, first
edition, 2026-12-27, incorporating the format 1.3 amendment
and the first branching of format 1.3 (UOTX 1.3 without an XML
element layer; UOTX/X 1.3 with the XML element layer; all
earlier files unified as format 1.1; zero-rasterization
conversion; reference application renamed UOTP Office),
2026-12-27. 国际标准，第一版，2026-12-27，纳入格式 1.3
修订及格式 1.3 第一次分支（UOTX 1.3 无 XML 元素层；
UOTX/X 1.3 有 XML 元素层；旧版统一为格式 1.1；
零光栅化转换；参考应用更名 UOTP Office），2026-12-27。

**Language convention / 语言约定:** The English text is normative.
The Chinese text is an annotated translation （注译）; in case of
divergence, the English text prevails. 英文文本为规范性文本；
中文文本为注译；如有歧义，以英文文本为准。

**Verbal forms / 助动词形式:** In this document, "shall" indicates
a requirement, "should" a recommendation, and "may" a permission.
The corresponding Chinese forms are 应 (shall), 宜 (should) and
可 (may). Notes and examples are informative and contain no
requirements.
本文件中，shall 表示要求，should 表示推荐，may 表示允许；
中文对应形式为“应”“宜”“可”。注释与示例为资料性，
不含要求。

---

## Foreword （资料性）

The WEIF 10003 series defines a document format family built on
three established foundations: the Open Packaging Conventions
container, the fixed-coordinate page model of XPS, and the PDF
document ecosystem. The series is organized in four parts:

- WEIF 10003-1, Framework (this part);
- WEIF 10003-2, UOTX format;
- WEIF 10003-3, UOTP conversion protocol;
- WEIF 10003-4, Conformance testing.

WEIF 10003 系列定义一个文档格式家族，建立于三项既有基础
之上：开放打包约定容器、XPS 的固定坐标页面模型，以及
PDF 文档生态。本系列分四部：10003-1 框架（本部）、
10003-2 UOTX 格式、10003-3 UOTP 转换协议、
10003-4 一致性测试。

| Part | Title | Subject |
|---|---|---|
| WEIF 10003-1 | Framework | Dual-set model, binding mechanism, notation, version designation, conformance roles, extension mechanism, security and permission declarations (this part) |
| WEIF 10003-2 | UOTX format | File structure, OPC parts, intermediate-representation schema, XML element layer (UOTX/X 1.3), the two format 1.3 branches, shared resources, metadata, extension parts, archive profile, text transport envelope |
| WEIF 10003-3 | UOTP conversion protocol | Conversion modes, zero-rasterization rule, conformance-tier matrix, conformance gate, existing-raster image parameters, degradation, size reporting, batch conversion |
| WEIF 10003-4 | Conformance testing | Sample set, tests for each shall-level requirement, judgement rules and test reports |

| 部 | 标题 | 主题 |
|---|---|---|
| WEIF 10003-1 | 框架 | 双套模型、绑定机制、记法、版本标识、一致性角色、扩展机制、安全与权限声明（本部） |
| WEIF 10003-2 | UOTX 格式 | 文件结构、OPC 部件、中间表示模式、XML 元素层（UOTX/X 1.3）、格式 1.3 两分支、共享资源、元数据、扩展部件、档案类别、文本传输信封 |
| WEIF 10003-3 | UOTP 转换协议 | 转换模式、零光栅化规则、一致性等级矩阵、一致性判定、既有光栅图像参数、降级、体积报告、批量转换 |
| WEIF 10003-4 | 一致性测试 | 样本集、逐条 shall 级要求测试、判定规则与测试报告 |

This first edition of WEIF 10003-1 is published together with
the first editions of WEIF 10003-2, WEIF 10003-3 and
WEIF 10003-4, all dated 2026. A reference in this part to
another part of the series is a reference to that part's 2026
edition unless otherwise stated. Clause 3 of this part gives
the terms and definitions for the whole series; the other
parts apply those terms without redefinition, and any term
specific to one part is defined in that part and numbered
within it.
WEIF 10003-1 第一版与 WEIF 10003-2、10003-3、10003-4
第一版同于 2026 年发布。本部对本系列其他部的引用，
除另有说明外，指该部 2026 年版。本部第 3 章给出全系列
的术语和定义；其他部应用这些术语而不重新定义，
某一部特有的术语在该部内定义并编号。

## Introduction （资料性）

### 0.1 General

Every document format requires a parser. Formats differ not in
whether a parser is needed, but in the installed base of parsers.
The dual-set document defined by this series does not attempt to
replace the PDF parser base; it places a complete PDF set first,
interpretable by existing processors, and a complete UOTX set in
parallel arrangement, interpretable by WEIF processors, the two
connected by a defined binding mechanism.

一切文档格式都需要解析器。格式之间的差别不在是否需要
解析器，而在解析器的预装基数。本系列定义的双套文档不
试图取代 PDF 解析器基数：它将完整的 PDF 套置于前部，
可由既有处理器解释；将完整的 UOTX 套以并列结构置于
其后，可由 WEIF 处理器解释；二者由既定的绑定机制连接。

### 0.2 Design lineage

The WEIF family is a distinct family. It is not a member of the
synss family or of the whif family, and no part of this series
incorporates the normative text of those families. Its lineage is
nevertheless a fusion of two disciplines:

a) from the synss family, conformance discipline: a mandatory
conformance gate, declared degradation, non-fabrication of
provenance, and a defined conformance-tier matrix;

b) from the whif family, size-reduction and raster routes:
measured size reduction with keep-if-smaller disposition, the
pure-raster tier route, and sample-based acceptance.

Fusion denotes inheritance of discipline and route. It does not
denote shared normative text, cross-family invocation, or joint
versioning. Version, publication and rule text of the WEIF family
are independent.

WEIF 家族为独立家族，不是 synss 家族或 whif 家族的成员，
本系列任何一部均不并入该两家族的规范性文本。其来源谱系
仍为两种纪律的融合：(a) 源自 synss 家族的一致性纪律：
强制一致性判定、声明式降级、来源谱系不得虚构、既定一致性
等级矩阵；(b) 源自 whif 家族的体积缩减与光栅重建路线：
实测体积缩减与保留较小文件处置、纯光栅等级路线、样本
验收。融合指纪律与路线的继承，不指规范性文本共享、
跨家族调用或联合版本。WEIF 家族的版本、发布与规则
文本均独立。

### 0.3 Responsibility boundary

Conversion success is the responsibility of WEIF 10003-3. Source
compliance (3.45) is the responsibility of the producing
process. A converter conforming to this series shall determine
and declare the gate result for its own product document; it
shall not repair source compliance in order to obtain a passing
result, and it shall not be held responsible for source
non-compliance.

转换成功为 WEIF 10003-3 的责任。源文档合规性（术语表 3.45）
为生产过程的责任。符合本系列的转换器应判定并声明其
自身产物文档的一致性判定结果；不得为取得通过结果而修复源文档
合规性，亦不对源文档不合规负责。

---

## 1 Scope

### 1.1 General

This part of WEIF 10003 specifies the framework common to the
series: the dual-set model, the binding mechanism, notation,
version designation, conformance roles, the extension mechanism,
and security and permission declarations. The file format is
specified in WEIF 10003-2; conversion is specified in
WEIF 10003-3; conformance testing is specified in WEIF 10003-4.

本部规定本系列共同的框架：双套模型、绑定机制、记法、
版本标识、一致性角色、扩展机制，以及安全与权限声明。
文件格式见 WEIF 10003-2；转换见 WEIF 10003-3；
一致性测试见 WEIF 10003-4。

### 1.2 Applicability

This part applies to dual-set documents, single-set UOTX
documents, text transport envelopes, and to converters, parsers
and viewers claiming conformance to the WEIF 10003 series.

本部适用于双套文档、单套 UOTX 文档、文本传输信封，
以及声称符合 WEIF 10003 系列的转换器、解析器与查看器。

### 1.3 Exclusions

This part does not specify: (a) the internal structure of the PDF
set beyond its declaration and gate obligations, which is governed
by ISO 32000 and the applicable subset specifications;
(b) source compliance or its repair; (c) certificate-chain and
timestamping policy for signatures, which is reserved for a future
part; (d) printing.

本部不规定：(a) PDF 套除声明与一致性判定义务以外的内部结构，
其由 ISO 32000 及适用子集规范管辖；(b) 源文档合规性及其
修复；(c) 签章的证书链与时间戳策略，留待后续部；
(d) 打印。

## 2 Normative references

The following documents are referred to in the text in such a way
that some or all of their content constitutes requirements of this
document. For dated references, only the edition cited applies.
For undated references, the latest edition of the referenced
document (including any amendments) applies.

下列文件在正文中被引用的方式使其部分或全部内容构成
本文件的要求。注日期的引用，仅所引版本适用；不注日期
的引用，其最新版本（包括修订）适用。

- WEIF 10003-2:2026, *WebAssembly Engine Interface Framework —
  Part 2: UOTX format*.
- WEIF 10003-3:2026, *WebAssembly Engine Interface Framework —
  Part 3: UOTP conversion protocol*.
- WEIF 10003-4:2026, *WebAssembly Engine Interface Framework —
  Part 4: Conformance testing*.
- ISO 32000-2:2020, *Document management — Portable document
  format — Part 2: PDF 2.0*.
- ISO 19005-3, *Document management — Electronic document file
  format for long-term preservation — Part 3* (PDF/A-3).
- ISO 14289-1 (PDF/UA-1); ISO 14289-2 (PDF/UA-2).
- ISO 24517-1 (PDF/E-1).
- ISO/IEC 29500-2, *Open Packaging Conventions*.
- ECMA-376, *Office Open XML* (OPC relationships and content
  types).
- ISO/IEC 21320-1 (ZIP / Open Document container constraints,
  as applicable to the package layer).
- FIPS 180-4, *Secure Hash Standard* (SHA-256).
- RFC 8032, *Edwards-Curve Digital Signature Algorithm*
  (Ed25519).
- RFC 4648, *Base16, Base32, and Base64 Data Encodings*.
- WebAssembly Core Specification (W3C Recommendation), for the
  core engine module format.
- W3C Recommendation, *WOFF File Format 2.0*, for the embedded
  font part format (8.4).
- ISO/IEC 14496-22, *Open Font Format*, for font face
  identification by family, style and PostScript name (8.4).

NOTE — Subset specifications for PDF/X and PDF/R are referenced
in WEIF 10003-3 with their verification status declared; no
official validator exists for those tiers at the time of writing,
and this series shall not represent structural checks as official
validation. 注：PDF/X 与 PDF/R 子集规范在 WEIF 10003-3 中
引用并声明其核验状态；截至起草时该两等级无官方验证器，
本系列不得将结构检查表述为官方验证。

## 3 Terms and definitions

For the purposes of this document, the following terms and
definitions apply. They apply to the whole WEIF 10003 series:
WEIF 10003-2, WEIF 10003-3 and WEIF 10003-4 use these terms
without redefinition. A term used in a normative clause of
any part and defined neither in this clause nor in that part
constitutes a defect in the series.

本文件使用下列术语和定义。其适用于 WEIF 10003 全系列：
WEIF 10003-2、10003-3、10003-4 使用这些术语而不重新
定义。任一部规范性条款中使用、而既未在本章定义亦未在
该部定义的术语，构成系列缺陷。

## 4 Notation

### 4.1 Byte offsets

Byte offsets are zero-based counts of octets from the beginning of
the file. The notation "@14" denotes byte offset 14.

字节偏移为自文件起始的零基字节计数。记法“@14”表示
字节偏移 14。

### 4.2 Coordinates and units

Intermediate-representation coordinates are integers in units of
1/100 mm (3.13). Font sizes are integers in units of
0.1 pt. Resolution is expressed in pixels per inch (ppi).
Chroma subsampling is expressed in the conventional ratio notation
(e.g. 4:2:2, 4:2:0, 4:4:0).

中间表示坐标为以 1/100 mm 为单位的整数（术语表 3.13）。
字号为以 0.1 pt 为单位的整数。分辨率以每英寸像素
（ppi）表示。色度降采样以常规比例记法表示
（如 4:2:2、4:2:0、4:4:0）。

### 4.3 Digests

Digests are SHA-256 values expressed as 64 lowercase hexadecimal
digits. A digest comparison is an equality test on the full value;
truncated digests shall not be used for conformance decisions.

摘要为 SHA-256 值，以 64 位小写十六进制数字表示。
摘要比较为全值相等测试；一致性判定不得使用截断摘要。

### 4.4 Magic sequences

The UOTX magic is the 16-octet sequence
`55 4F 54 58 00 01 01 00 57 45 49 46 10 03 00 01`
("UOTX", version fields, "WEIF", framework fields). Occurrence of
the character string "UOTX" in document content does not
constitute a magic sequence.

UOTX 魔数为 16 字节序列
`55 4F 54 58 00 01 01 00 57 45 49 46 10 03 00 01`
（“UOTX”、版本字段、“WEIF”、框架字段）。文档内容中
出现字符串“UOTX”不构成魔数序列。

### 4.5 Tables

Dictionary and field structures are specified in tables with the
columns: name, type, required, default, description. Tables and
figures are numbered consecutively within each part.

字典与字段结构以表规定，列为：名称、类型、必填、
默认值、说明。表与图在每部内连续编号。

## 5 Version designation

### 5.1 Series and part versions

Each part of WEIF 10003 carries an independent version. The
edition designation "WEIF 10003-1:2026" denotes the first
edition of this part; the corresponding designations of the
other parts are WEIF 10003-2:2026, WEIF 10003-3:2026 and
WEIF 10003-4:2026. The format designation is registered
separately from the part designations: format 1.1 carries
the designation "WEIF 10003-1(1.1)", and format 1.3 — in
both of its branches — carries the formal designation
**"WEIF 10003-2 (1.3)"**. Family version, part version and protocol
version (e.g. UOTP) are registered separately and shall not be
inferred from one another.

The UOTX format version is designated separately again. Two
format versions are designated in this series. Format **1.1**
is the unified retrospective designation for every UOTX file
produced before format 1.3: such files carry no XML element
parts, and their manifests may lack `formatVersion` and
`branch` fields; absence of `formatVersion` shall be read as
format 1.1. Format **1.3** is the current format version and
has, from its first branching, two co-equal branches, neither
of which supersedes the other:

a) **UOTX 1.3** — the original branch, without an XML element
layer. A UOTX 1.3 file carries no `uotx/document.xml` and no
`uotx/PublicRes.xml`; the absence of those parts is the
defining property of the branch and is not a defect, an
omission or a non-conformance. A format 1.3 file without the
XML element layer is therefore conforming as UOTX 1.3,
provided its manifest declaration agrees (5.2).

b) **UOTX/X 1.3**, also designated **UOTP/X** — the XML
branch, with the XML element layer specified in
WEIF 10003-2, 7.9 (`uotx/document.xml` and
`uotx/PublicRes.xml`, same-source with the intermediate
representation). A file declaring UOTX/X 1.3 without both XML
element parts, or with only one of them, is non-conforming.
The manifest `branch` value remains `"UOTX/X"`; UOTP/X is the
branch's designation name and carries the formal number
10003-5 in the numbering system below.

The two branches share the container, the intermediate
representation, the binding mechanism and every other
requirement of this series; they differ only in the presence
of the XML element layer and in the manifest declaration of
5.2. The formal designation of a format 1.3 file of either
branch is "WEIF 10003-2 (1.3)", distinct from the format 1.1
designation "WEIF 10003-1(1.1)"; the branch is declared
separately and shall not be inferred from the designation. No format version 1.2 is designated in this
series. The 16-octet magic sequences are unchanged between
format 1.1, UOTX 1.3 and UOTX/X 1.3; format version and
branch are determined from the manifest and the parts
present, not from the magic.

Designations in this family follow a two-series numbering
system. The **10003 series** is the document series (series
prefix 10, documents); the **12007 series** is the
compression-and-encryption series (series prefix 12,
compression and encryption). A number, once assigned in
either series, shall not be reassigned to a different
subject, and the two series shall not be interchanged in
declarations:

| Number | Series | Subject |
|---|---|---|
| WEIF 10003-1(1.1) | 10003 document | format 1.1, the unified designation of all pre-1.3 files |
| WEIF 10003-2 (1.3) | 10003 document | format 1.3, both branches; the UOTX 1.3 branch carries this designation |
| WEIF 10003-5 | 10003 document | UOTP/X, the UOTX/X 1.3 branch (XML element layer) |
| 12007-3 | 12007 compression/encryption | `.part` split-volume parts |
| 12007-9 | 12007 compression/encryption | `.micb` encrypted packages |

The parts of this standard (WEIF 10003-1 to 10003-4:2026)
are documents of the 10003 series. The `.part` and `.micb`
subjects are specified in their own documents under the
12007 series; this part registers their numbers so that a
declaration citing them is unambiguous, and does not
redefine them.

WEIF 10003 每部携带独立版本。版次标识
“WEIF 10003-1:2026”表示本部第一版；其他部的对应标识为
WEIF 10003-2:2026、10003-3:2026 与 10003-4:2026。格式
标识与部标识分别登记：格式 1.1 的标识为
“WEIF 10003-1(1.1)”，格式 1.3——两分支均然——的正式
编号为 **“WEIF 10003-2 (1.3)”**。家族版本、
部版本与协议版本（如 UOTP）分别登记，不得互相推定。

UOTX 格式版本另行标识。本系列标识两个格式版本。格式
**1.1** 为格式 1.3 之前所产生的一切 UOTX 文件的统一
追溯标识：此类文件不带 XML 元素部件，其清单可缺
`formatVersion` 与 `branch` 字段；`formatVersion` 缺席
应读作格式 1.1。格式 **1.3** 为现行格式版本，自第一次
分支起有两条并列分支，互不取代：(a) **UOTX 1.3**——
原版分支，无 XML 元素层；不带 `uotx/document.xml` 与
`uotx/PublicRes.xml`，该两部件的缺席是本分支的定义
属性，不是缺陷、遗漏或不一致；故缺 XML 元素层的
格式 1.3 文件，只要清单声明相符（5.2），即作为
UOTX 1.3 一致。(b) **UOTX/X 1.3**，亦称 **UOTP/X**——XML 分支，带
WEIF 10003-2 第 7.9 条规定的 XML 元素层
（`uotx/document.xml` 与 `uotx/PublicRes.xml`，与中间
表示同源）；声明 UOTX/X 1.3 而缺任一 XML 元素部件
（或只带一件）者为不一致。清单 `branch` 值仍为
`"UOTX/X"`；UOTP/X 为该分支的编号名称，在下述编号
体系中正式编号 10003-5。两分支共用容器、中间表示、
绑定机制与本系列其余一切要求，仅 XML 元素层之有无与
5.2 清单声明不同。任一分支格式 1.3 文件的正式编号
均为“WEIF 10003-2 (1.3)”，与格式 1.1 的标识
“WEIF 10003-1(1.1)”相区分；分支另行声明，不得由编号
推定。本系列不标识格式版本 1.2。16 字节魔数序列
在格式 1.1、UOTX 1.3 与 UOTX/X 1.3 之间不变；格式
版本与分支由清单及实际部件确定，不由魔数确定。

本家族编号采用双系列编号体系：**10003 系**为文档系
（系列前缀 10，文档），**12007 系**为压缩加密系
（系列前缀 12，压缩与加密）。任一系列编号一经指派，
不得改派他题，两系在声明中不得互换：10003-1(1.1) 为
格式 1.1（1.3 之前一切文件的统一标识）；10003-2 (1.3)
为格式 1.3 两分支，UOTX 1.3 分支携带此编号；10003-5
为 UOTP/X，即 UOTX/X 1.3 分支（XML 元素层）；12007-3
为 `.part` 分片；12007-9 为 `.micb` 加密包。本标准
四部（WEIF 10003-1 至 10003-4:2026）为 10003 系文档。
`.part` 与 `.micb` 在 12007 系各自文件中规定；本部登记
其编号使引用声明无歧义，不重新定义之。

### 5.2 In-file declaration

A conforming file shall declare, in its manifest, the format
designation (`weif`: `"10003-2 (1.3)"` for format 1.3 of
either branch; `"10003-1(1.1)"` on format 1.1 files) and,
in format 1.3, the branch designation (`branchDesignation`:
`"10003-2 (1.3)"` for UOTX 1.3, `"10003-5"` for UOTP/X,
the UOTX/X 1.3 branch), the
format version (`formatVersion`: `"1.3"` for
current files; a file without the field is format 1.1 under
5.1), the document class, the declared conformance tier
(where a PDF set is present) and the conversion mode (where the
file is a product document). A format 1.3 file shall
additionally declare its branch, and the declaration and the
parts present shall agree exactly:

| Branch | `branch` | `xmlElements` | XML element parts |
|---|---|---|---|
| UOTX 1.3 | `"UOTX"` | `false` | both absent; `xmlReference` and `xmlPublicRes` absent |
| UOTX/X 1.3 | `"UOTX/X"` | `true` | both present, named by `xmlReference` and `xmlPublicRes` (WEIF 10003-2, 7.9) |

A declaration that disagrees with the parts present — for
example `branch: "UOTX/X"` or `xmlElements: true` without
both parts, or `branch: "UOTX"` or `xmlElements: false`
with either part present — is non-conforming, and shall not
be silently re-read as the other branch. For a format 1.3
file produced before the branching, whose manifest lacks
`branch`, the branch shall be read from `xmlElements` and
the parts present under the same table: both parts present
with `xmlElements: true` reads as UOTX/X 1.3, and both
absent reads as UOTX 1.3; such a file is not non-conforming
for the missing `branch` field alone, but a producer
re-issuing it shall add the declaration. A dual-set document should declare
the intermediate-representation digest in both the manifest and
the PDF set metadata; where both declarations are present, they
shall agree.

一致性文件应在清单中声明格式编号（`weif`：任一分支
格式 1.3 为 `"10003-2 (1.3)"`，格式 1.1 文件为
`"10003-1(1.1)"`），格式 1.3 并声明分支编号
（`branchDesignation`：UOTX 1.3 为 `"10003-2 (1.3)"`，
UOTP/X 即 UOTX/X 1.3 分支为 `"10003-5"`）、格式版本
（`formatVersion`：现行文件为 `"1.3"`；无此字段的文件
依 5.1 为格式 1.1）、文档类别、所声明一致性等级
（有 PDF 套时）与转换模式（文件为产物文档时）。格式
1.3 文件还应声明其分支，声明与实际部件应完全相符：
UOTX 1.3 为 `branch: "UOTX"`、`xmlElements: false`、
两件 XML 元素部件均缺席且无 `xmlReference`/
`xmlPublicRes`；UOTX/X 1.3 为 `branch: "UOTX/X"`、
`xmlElements: true`、两件部件均存在并由
`xmlReference`/`xmlPublicRes` 指名（WEIF 10003-2，
7.9）。声明与实际部件不符者——如声明 `"UOTX/X"` 或
`xmlElements: true` 而缺部件，或声明 `"UOTX"` 或
`xmlElements: false` 而带任一部件——为不一致，不得
静默改读为另一分支。分支之前产生、清单缺 `branch`
的格式 1.3 文件，分支按上表由 `xmlElements` 与实际
部件读出：两件齐备且 `xmlElements: true` 读作
UOTX/X 1.3，两件均缺席读作 UOTX 1.3；此类文件不因
仅缺 `branch` 字段而不一致，但再发布时生产者应补上
声明。双套文档宜在清单与 PDF 套元数据两处声明中间
表示摘要；两处声明均存在时，二者应一致。

### 5.3 Version evolution

Additive fields may be introduced in the intermediate
representation and in extension parts; processors that do not
recognize an additive field shall ignore it. Removal or
redefinition of a defined field requires a new major version of
the affected part.

中间表示与扩展部件可引入附加字段；不识别附加字段的
处理器应忽略之。删除或重定义既定字段，须该部发布
新的主版本。

### 5.4 Reference application naming

The reference on-device authoring application for this series
is **UOTP Office** (formerly named UOTX Office; the rename
took effect 2026-12-27). The rename changes no format,
protocol or conformance requirement: files produced under the
former name remain conforming or non-conforming exactly as
before, and are designated format 1.1, UOTX 1.3 or UOTX/X 1.3 by 5.1 and 5.2 alone.
Producer and reference-application strings in manifests,
conversion reports and test reports shall use the current
name "UOTP Office"; the former name may appear only in
historical records, marked as former.

本系列的参考移动端创作应用为 **UOTP Office**（原名
UOTX Office；更名于 2026-12-27 生效）。更名不改变任何
格式、协议或一致性要求：以原名产生的文件，其一致性
与更名前完全相同，格式标识仅依 5.1 与 5.2 定为 1.1、UOTX 1.3 或 UOTX/X 1.3。
清单、转换报告与测试报告中的生产者与参考应用字符串
应使用现行名称“UOTP Office”；原名仅可出现于历史
记录，并标明为原名。

## 6 Conformance

### 6.1 General

Conformance is claimed per role. A claim shall name the role, the
part and its version. The roles are: conforming file (6.2),
conforming converter (6.3), conforming parser (6.4) and conforming
viewer (6.5). Satisfaction of one role does not imply satisfaction
of another.

一致性按角色声明。声明应指明角色、部及其版本。角色为：
一致性文件（6.2）、一致性转换器（6.3）、一致性解析器
（6.4）与一致性查看器（6.5）。满足一种角色不意味着
满足另一种角色。

### 6.2 Conforming file

A conforming dual-set file shall: (a) begin with the PDF header at
offset 0; (b) carry the beacon magic at offset 14, unless produced
in preservation mode, in which case beacon absence shall be
declared in the manifest; (c) carry exactly one payload magic
introducing the UOTX set; (d) terminate with the shared tail;
(e) contain no embedded-file attachment of either set within the
other; (f) satisfy the gate requirements of WEIF 10003-3 for its
declared tier. A conforming single-set UOTX file shall begin with
the payload magic at offset 0 and shall not claim a PDF-set tier.

一致性双套文件应：(a) 自偏移 0 以 PDF 文件头开始；
(b) 在偏移 14 携带信标魔数，除非以原字节保留模式生成，
此时应在清单中声明信标缺席；(c) 恰携带一个引入 UOTX
套的载荷魔数；(d) 以共享尾部终止；(e) 任一套均不作为
嵌入文件附件包含于另一套；(f) 满足 WEIF 10003-3 对其
所声明等级的一致性判定要求。一致性单套 UOTX 文件应自偏移 0
以载荷魔数开始，且不得声明 PDF 套等级。

### 6.3 Conforming converter

A conforming converter shall: (a) select mode and tier per
document by the rules of WEIF 10003-3, with manual override
available; (b) apply the conformance gate to each product
document and declare the result; (c) produce a conversion report
and dropped-item declaration for each product document;
(d) apply keep-if-smaller disposition when the product is larger
than the source, unless the user explicitly directs otherwise;
(e) fail explicitly, without producing a product document, for
encrypted source documents requiring a passphrase it does not hold.
A converter shall not represent structural checks as official
validation for tiers without an official validator.

一致性转换器应：(a) 按 WEIF 10003-3 规则逐文档选择模式
与等级，并提供手动覆盖；(b) 对每一产物文档执行
一致性判定并声明结果；(c) 为每一产物文档生成转换报告与未保留
项声明；(d) 产物大于源文件时执行保留较小文件处置，除非
用户明确另行指示；(e) 对需要其未持有之口令的加密源
文档显式失败且不生成产物文档。转换器不得将无官方
验证器等级的结构检查表述为官方验证。

### 6.4 Conforming parser

A conforming parser shall: (a) locate the payload magic by
scanning the full byte sequence, not a fixed prefix; (b) distinguish
beacon magic from payload magic; (c) verify part digests against
the manifest and report mismatch as an error; (d) report gate
status per tier, marking legacy declarations as legacy and
conflicting tiers as branched, without representing either as
passing; (e) report sealed parts as locked in the absence of a
passphrase, and shall not simulate successful parsing;
(f) exit with a defined status code distinguishing success,
structural failure, gate failure and locked content.

一致性解析器应：(a) 扫描完整字节序列定位载荷魔数，
而非固定前缀；(b) 区分信标魔数与载荷魔数；(c) 按清单
核验部件摘要，不符报告为错误；(d) 逐等级报告一致性判定状态，
历史声明标为历史、冲突等级标为分流，均不得表述为
通过；(e) 无口令时将封存部件报告为锁定，不得模拟
解析成功；(f) 以既定状态码退出，区分成功、结构失败、
一致性判定失败与锁定内容。

### 6.5 Conforming viewer

A conforming viewer shall: (a) select the set to render by the
trigger rule; (b) render the PDF set at a resolution sufficient
for reading, and should render at not less than approximately
212 ppi equivalent with zoom; (c) indicate, for single-set
documents, the absence of the other set explicitly; (d) perform
parsing locally and shall not transmit the document to a remote
service as a condition of viewing, unless the user explicitly
directs otherwise.

一致性查看器应：(a) 按触发规则选择所渲染的套；
(b) 以足以阅读的分辨率渲染 PDF 套，宜不低于约 212 ppi
等效并提供缩放；(c) 对单套文档显式指明另一套缺席；
(d) 本地解析，不得以将文档传输至远程服务作为查看
条件，除非用户明确另行指示。

### 6.6 Claims

A conformance claim shall not extend beyond the role, part,
version and tier actually verified. In particular, a passing gate
result for the product document is not a claim about source
compliance, and structural checks for PDF/E series and PDF/X are
not claims of official validation.

一致性声明不得超出实际核验的角色、部、版本与等级。
特别地，产物文档一致性判定通过不是关于源文档合规性的声明；
PDF/E 系列与 PDF/X 的结构检查不是官方验证的声明。

### 6.7 Verification

Conformance of a file, converter, parser or viewer to this
part is verified by the conformance tests (3.63) of
WEIF 10003-4, executed against the sample set (3.53) where
applicable, and is evidenced by a test report (3.65) stating
the role, part, version and, where applicable, tier verified,
together with the verdict (3.64) for each test case. A claim
unsupported by such a report shall be presented as unverified.

文件、转换器、解析器或查看器对本部的一致性，由
WEIF 10003-4 的一致性测试（3.63）核验，适用时对样本集
（3.53）执行，并以测试报告（3.65）为据，报告应陈述所
核验的角色、部、版本及适用时的等级，以及每条测试用例
的判定结论（3.64）。无此报告支持的声明应表述为未经核验。

## 7 Dual-set model

### 7.1 General

The dual-set model places two complete document sets in parallel
arrangement. The PDF set carries ecosystem compatibility and
archival qualification through its declared tier; the UOTX set
carries the fixed-coordinate intermediate representation, the
package structure and extension parts. Long-term preservation
qualification obtained by the PDF set under ISO 19005 extends, by
physical co-location in one file, to the preservation of the UOTX
set bytes; this clause makes no claim that the UOTX set thereby
conforms to ISO 19005.

双套模型将两套完整文档集以并列结构放置。PDF 套以其
所声明等级承载生态兼容与档案资格；UOTX 套承载固定
坐标中间表示、包结构与扩展部件。PDF 套依 ISO 19005
取得的长期保存资格，凭借同处一文件的物理共置，延伸
至 UOTX 套字节的保存；本条不声称 UOTX 套因此符合
ISO 19005。

### 7.2 Trigger rule

A PDF processor interprets the PDF set from offset 0 and ignores
the UOTX set. A WEIF processor scans for the payload magic and
interprets the UOTX set; the beacon magic, where present,
identifies the document as dual-set before the payload is reached.
File-name suffix is not determinative: the same byte sequence may
be named with either suffix, and processors should determine class
by content.

PDF 处理器自偏移 0 解释 PDF 套并忽略 UOTX 套。WEIF
处理器扫描载荷魔数并解释 UOTX 套；信标魔数存在时，
在到达载荷之前即标识文档为双套。文件名后缀不具决定
性：同一字节序列可冠以任一后缀，处理器宜按内容判定
类别。

### 7.3 Editing and synchronization

Editing operates on the single intermediate representation shared
by both sets. Upon edit, both sets shall be regenerated from the
edited representation, and digest alignment (3.5(c)) shall be
re-established. Independent editing of one set without regeneration
of the other produces a non-conforming file.

编辑作用于两套共享的单一中间表示。编辑后，两套应由
编辑后的表示重新生成，并重新建立摘要对齐（3.5(c)）。
独立编辑一套而不重新生成另一套，产生不一致文件。

### 7.4 Size relationship

No fixed size ratio between source and product is guaranteed by
this part. Size outcomes are measured per document and declared
in the conversion report. Measured data are informative and are
recorded in annexes of WEIF 10003-3, not in normative clauses.

本部不保证源与产物之间的固定体积比例。体积结果逐
文档实测并声明于转换报告。实测数据为资料性，记录于
WEIF 10003-3 附录，不进入规范性条款。

### 7.5 Zero-rasterization principle

Conversion and editing under this series change container and
structure, not the nature of the content. Text that is text
in the source shall remain text, vector artwork and table
design shall remain vector and structural, and content that
is raster in the source shall remain raster: no conforming
process shall rasterize a page, a text run, a table or a
design element that was not raster in the source. The
detailed rule, its tier consequences and its declarations are
specified in WEIF 10003-3, Clause 6. Display rendering at any
resolution, including a 300 ppi display slice, is presentation
only and does not alter the file.

本系列之下的转换与编辑改变容器与结构，不改变内容的
性质。源中为文字者应仍为文字，矢量图稿与表格设计应
仍为矢量与结构，源中为光栅者应仍为光栅：一致性过程
不得将源中非光栅的页面、文本串、表格或设计元素
光栅化。详细规则、其等级后果与声明见 WEIF 10003-3
第 6 章。任意分辨率的显示渲染，包括 300 ppi 显示切片，
仅为呈现，不改变文件。

## 8 Extension mechanism

### 8.1 General

Capabilities beyond the base format — declarative forms, media,
signatures, permissions, archive profile — are introduced as
extension parts connected by relationships. Extension shall not
modify the intermediate representation. A processor that does not
implement an extension capability shall ignore its parts and
shall continue to interpret the base document.

基础格式以外的能力——声明式表单、媒体、签章、权限、
档案类别——以关系连接的扩展部件引入。扩展不得修改
中间表示。未实现某扩展能力的处理器应忽略其部件，
并继续解释基础文档。

### 8.2 Form values and signature validity

Form field values are recorded in a part separate from the form
definition. Filling a form after signature invalidates the
signature state; a processor shall report such a signature as
stale rather than valid.

表单字段值记录于与表单定义分离的部件。签章后填写
表单使签章状态失效；处理器应将此类签章报告为过期，
而非有效。

### 8.3 Media constraints

Media parts shall declare codec, poster image and captions.
Automatic playback and network access shall be prohibited by
declaration. Codecs outside the declared whitelist shall be
rejected or reported, not silently played.

媒体部件应声明编解码器、预览图与字幕。声明应禁止
自动播放与网络访问。白名单外编解码器应拒绝或报告，
不得静默播放。

### 8.4 Embedded fonts

#### 8.4.1 General

An embedded font (3.58) is carried as a font part (3.59) under
`fonts/`, connected by relationships of type
`https://weif.example/font` and registered in the manifest.
The font part format is WOFF2 (Clause 2); its content type is
`font/woff2`. A producer should embed a subset (3.60) of every
face used by either set, so that rendering does not depend on
system fonts or on downloading fonts. A document claiming the
archive profile (3.34) shall embed every face it uses. The
detailed part naming and package placement are specified in
WEIF 10003-2; this clause specifies the framework obligations
common to all parts.

内嵌字体（3.58）以 `fonts/` 下的字体部件（3.59）承载，
以类型为 `https://weif.example/font` 的关系连接，并在清单
中登记。字体部件格式为 WOFF2（第 2 章），内容类型为
`font/woff2`。生产者宜内嵌任一套所用每种字体的子集
（3.60），使呈现不依赖系统字体，亦不依赖下载字体。
声称档案类别（3.34）的文档应内嵌其所用的每种字体。
部件命名与包内位置的细节见 WEIF 10003-2；本条规定
全系列共同的框架义务。

#### 8.4.2 Relationships and manifest registration

Each font part shall be declared by a relationship of type
`https://weif.example/font` in the package relationships and
in the relationships of the intermediate representation part,
and shall be registered in the manifest with at least the
following fields:

| Field | Type | Required | Default | Description |
|---|---|---|---|---|
| part | string | yes | — | Font part name under `fonts/` |
| family | string | yes | — | Font family name |
| style | string | yes | — | Style within the family (e.g. Bold, Italic) |
| postScriptName | string | yes | — | PostScript name of the face |
| format | string | yes | — | Font part format (`woff2`) |
| subsetScope | string | yes | — | Subset scope declared by the producer |
| coverageRanges | array of string | yes | — | Character coverage (3.61) as Unicode ranges |
| sha256 | string | yes | — | SHA-256 digest of the font part (4.3) |
| license | string | yes | — | Licence under which the face is embedded |

每一字体部件应在包关系与中间表示部件的关系中以类型为
`https://weif.example/font` 的关系声明，并应在清单中登记，
至少包含上表字段：部件名、字族、样式、PostScript 名称、
格式、子集范围、字符覆盖（3.61，Unicode 区间）、部件
SHA-256 摘要（4.3）与内嵌所依据的许可。

#### 8.4.3 Subsetting and coverage

A font subset shall contain the glyphs for every character of
the document that the face renders in either set, together
with the layout features those characters require. The
registered coverage ranges shall state the coverage actually
present in the subset; coverage beyond the registered ranges
shall not be assumed by any processor. A producer shall not
register coverage it has not embedded.

字体子集应包含该字体在任一套中呈现的文档全部字符的
字形，以及这些字符所需的版式特性。登记的覆盖区间应
陈述子集中实际存在的覆盖；任何处理器不得假定登记范围
以外的覆盖。生产者不得登记其未内嵌的覆盖。

#### 8.4.4 Dual role: UOTX rendering and PDF font library

Font parts serve two roles, forming the font library (3.62) of
the document: (a) rendering of the UOTX set, for which a
viewer or parser should resolve each face from the font parts
before any system font; and (b) a font library for the PDF
set — when a PDF processor lacks a face named by the PDF set,
or an edit requires glyphs beyond the subsets embedded in the
PDF set, the processor may resolve the face from the font
parts by PostScript name, or failing that by family and style,
within the registered coverage. Resolution from the font
library shall not modify the PDF set bytes of a dual-set
document except by regeneration under 7.3.

字体部件承担双向角色，构成文档的字体库（3.62）：
(a) UOTX 套的呈现，查看器或解析器宜先自字体部件解析
每种字体，再考虑系统字体；(b) PDF 套的字体库——当 PDF
处理器缺少 PDF 套所命名的字体，或编辑需要超出 PDF 套
内嵌子集的字形时，处理器可在登记覆盖范围内，按
PostScript 名称、或在其缺失时按字族与样式，自字体部件
解析该字体。自字体库解析不得修改双套文档的 PDF 套
字节，除非按 7.3 重新生成。

#### 8.4.5 Licence

Licence texts for embedded faces shall travel with the font
parts, as parts under `fonts/`. Only faces whose licence
permits embedding and redistribution shall be embedded. Where
a face used by the document may not be embedded, the producer
shall declare the omission and the affected face in the
manifest, and shall not substitute a different face silently;
any substitute face shall be declared as a substitute.

内嵌字体的许可文本应作为 `fonts/` 下的部件随字体部件
同行。仅许可允许内嵌与再分发的字体方可内嵌。文档所用
字体不得内嵌时，生产者应在清单中声明该省略及所涉字体，
且不得静默替换为其他字体；任何替代字体应声明为替代。

#### 8.4.6 Missing glyphs and fallback

Where a character required for rendering lies outside the
registered coverage of every embedded face of the required
family and style, a viewer should fall back to a system font
and should indicate the fallback; it shall not download fonts
as a condition of viewing unless the user explicitly directs
otherwise, and shall not render a missing glyph as if it were
the required character. Conversion-time handling of faces
that cannot be embedded is specified in WEIF 10003-3, and
verification of this clause in WEIF 10003-4.

呈现所需字符位于所需字族与样式全部内嵌字体的登记覆盖
之外时，查看器宜回退至系统字体并宜指明该回退；不得以
下载字体作为查看条件，除非用户明确另行指示；不得将
缺失字形呈现为所需字符。不得内嵌字体的转换期处理见
WEIF 10003-3，本条的核验见 WEIF 10003-4。

## 9 Security and permission declarations

### 9.1 General

Security mechanisms in this series are: sealed parts (encryption
with integrity protection), signature parts, and permission
declarations. Each mechanism's limits shall be declared where it
is specified.

本系列的安全机制为：封存部件（加密加完整性保护）、
签章部件与权限声明。每一机制的限度应在规定处声明。

### 9.2 Archive profile and encryption

A document claiming the archive profile UOTX/A-1 shall not contain
sealed parts. Archival qualification and encryption are mutually
exclusive in this series: the archive profile (signed, never
encrypted) and the sealed profile are distinct declarations, and a
document shall not claim both.

声称档案类别 UOTX/A-1 的文档不得包含封存部件。档案
资格与加密在本系列中互斥：档案类别（可签、永不加密）
与封存类别为不同声明，文档不得同时声称二者。

### 9.3 Permission declarations

A permission declaration states permitted operations. It is not an
enforcement mechanism (3.39). Processors should honour
permission declarations; a processor shall not represent a
permission declaration as cryptographic protection.

权限声明陈述许可操作。它不是强制执行机制
（术语表 3.39）。处理器宜遵守权限声明；处理器不得将
权限声明表述为密码学保护。

### 9.4 Signature limits

Signature parts in this edition provide integrity and origin
evidence within the package structure. Certificate-chain
validation and trusted timestamping are not specified in this
edition (see 1.3(c)); a processor shall not represent a signature
under this part as judicial-grade non-repudiation.

本版签章部件在包结构内提供完整性与来源证据。证书链
验证与可信时间戳本版未规定（见 1.3(c)）；处理器不得
将本部之下的签章表述为司法级不可否认。

## Annex A (informative) Family membership and division of labour

| Matter | WEIF / UOTP | synss family | whif family |
|---|---|---|---|
| Dual-set conversion | responsible | — | — |
| Product gate declaration | responsible | — | — |
| Source compliance and repair | — | responsible | — |
| Raster and size-reduction routes | adopted, restated | — | origin |
| Sample acceptance | may borrow samples | — | origin |

| 事项 | WEIF / UOTP | synss 家族 | whif 家族 |
|---|---|---|---|
| 双套转换 | 负责 | — | — |
| 产物一致性判定声明 | 负责 | — | — |
| 源文档合规性与修复 | — | 负责 | — |
| 光栅与体积缩减路线 | 采用并重述 | — | 源头 |
| 样本验收 | 可借样本 | — | 源头 |

## Annex B (informative) Relationship to XPS and PDF

The UOTX set adopts the container and fixed-coordinate discipline
of XPS — ZIP package, relationship graph, absolute placement —
without adopting its application ecosystem. The PDF set adopts the
PDF ecosystem without requiring the UOTX set to inherit PDF
internal complexity. Neither adoption is a claim of conformance to
the XPS specification.

UOTX 套采用 XPS 的容器与固定坐标纪律——ZIP 包、关系图、
绝对定位——而不采用其应用生态。PDF 套采用 PDF 生态，
而不要求 UOTX 套继承 PDF 内部复杂性。两种采用均不构成
对 XPS 规范的一致性声明。

## 9 WEIF 1.5 修订（10031-1，现行）

### 9.1 编号沿革与现行编号

编号沿革：10003-1 为格式 1.1；10003-2 为格式 1.3 主场；
10003-5 为 UOTX/X 旧编号，现行迭代为 10031-3 独立协议；**10031-1 为 WEIF
1.5 现行主场**。清单 `formatVersion` 应为 `1.5`，`weif`
应为 `10031-1(1.5)`，`branchDesignation` 应为
`10031-1 (1.5)`，分支由 `branch` 字段区分（UOTX 或
UOTX/X）。旧 1.3 与 1.1 文件应仍可打开，保存时升级 1.5。

### 9.2 混合固定式

图片应以坐标固定为刚体障碍物，不可拖拽，位置只由坐标
数值设定；文字流式绕排让路，裁决权在固定层。全局障碍物
占用图两阶段通行：固定层先冻结注册，流式层扫描线区间
减法。流式内容应包入明确边界的流式容器，页面永远固定
坐标。单向依赖链为固定、浮动排斥体、流式容器、随流
锚定，后层只避让，不应改前层坐标。排斥与叠加双模式
互斥。

### 9.3 双套哈希校验锁

写完或编辑完保存落盘时，应重算并覆盖改写原 SHA-256，
不留旧哈希。PDF 套 XMP 与 UOTX 套清单应双写 IR 摘要、
PDF 套摘要、UOTX 部件摘要三方对齐。打开时校验不一致
应第一时间预警；IR 完好时应可一键从无损 IR 修复重生
PDF 套并重新封印。偏移量、魔数信标与 ZIP 中央目录相对
偏移每次应精确重算。

### 9.4 参考应用架构

参考应用界面按钮应相互独立，只发命令不改数据，核心为
唯一真相。排版核心接口为 Rust 与 WebAssembly，Typst 作
排版芯；未真嵌入时应如实申报，不应冒充。

### 9.5 独立协议

UOTX/X（10031-3，旧10003-5）、part 分卷（12007-3）、micb 加密封装
（12007-9）为独立协议，单独成文，只写各自格式，不串
主场正文；引用同样的国际标准体例、标志、字体与双套
交付。

## Bibliography

- ECMA-388, *Open XML Paper Specification* (XPS), for the
  fixed-coordinate page model adopted in Annex B.
- ISO 19005-1, ISO 19005-2 and ISO 19005-4, *Document
  management — Electronic document file format for long-term
  preservation* (PDF/A-1, PDF/A-2 and PDF/A-4), for the
  archive-profile context of 9.2.
- SIL Open Font License 1.1, as an example of a font licence
  permitting embedding and redistribution (8.4.5).

---

*End of WEIF 10003-1:2026, first edition.*
*WEIF 10003-1:2026 第一版完。*
