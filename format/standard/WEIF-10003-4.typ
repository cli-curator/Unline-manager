
// Typography system (GB + ISO publication conventions, local substitutes declared):
//   EN headings/clause numbers (ISO 32000-2 actual: Cambria-class serif bold):
//     Noto Serif Bold (local sturdy-serif substitute; no Caladea/Cambria locally, declared)
//   EN body (ISO 32000-2 actual: Cambria-class serif): Noto Serif (same substitute, declared)
//   ZH headings/clause numbers (GB 黑体): Noto Sans CJK SC Bold (local 黑体 substitute)
//   ZH body (GB 宋体/仿宋): Noto Serif CJK SC (local 宋体 substitute; no FangSong locally, declared)
//   code: Liberation Mono (Courier metric-compatible)
#set document(title: "WEIF 10003-4:2026(E/ZH) WebAssembly Engine Interface Framework — Part 4: Conformance testing",
  author: "WebAssembly Engine Interface Framework (WEIF)")
#set page(paper: "a4", margin: (top: 22mm, bottom: 20mm, left: 20mm, right: 20mm),
  header: context if counter(page).get().first() > 1 [
    #set text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 8pt, weight: "bold", fill: rgb("#123A6D"))
    WEIF 10003-4:2026(E/ZH) #h(1fr) #text(weight: "regular", fill: luma(90))[International Standard — First edition]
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
  #text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 14pt, weight: "bold", stretch: 75%, tracking: 2pt, fill: rgb("#123A6D"))[WEIF 10003-4:2026(E/ZH)]
  #v(6mm) #line(length: 55%, stroke: 1.4pt + rgb("#123A6D"))
  #v(10mm)
  #text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 24pt, weight: "bold", stretch: 87.5%)[WebAssembly Engine\ Interface Framework]
  #v(5mm) #text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 16pt, weight: "bold")[Part 4: Conformance testing]
  #v(10mm)
  #text(font: ("Noto Sans CJK SC", "Noto Serif"), size: 19pt, weight: "bold")[WebAssembly 引擎接口框架]
  #v(5mm) #text(font: ("Noto Sans CJK SC", "Noto Serif"), size: 14pt, weight: "bold")[第 4 部：一致性测试]
  #v(9mm)
  #box(stroke: 1pt + rgb("#123A6D"), inset: 10pt)[
    #text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 11pt, weight: "bold")[INTERNATIONAL STANDARD\ 国际标准]
    #v(3pt) #text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 10pt)[WEIF 1.5 修订版 · WEIF 10031-1 (1.5) 现行 · UOTX/X · 2026-12-27]]
  #v(6mm)
  #text(font: ("Noto Serif", "Noto Sans CJK SC"), size: 9.5pt, fill: luma(70))[
    WEIF 10003 series, Part 4 of 4 — 10003-1 Framework · 10003-2 UOTX format · 10003-3 UOTP conversion protocol\
    WEIF 10003 系列四部之第 4 部 — 10003-1 框架 · 10003-2 UOTX 格式 · 10003-3 UOTP 转换协议]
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

- WEIF 10003-1, Framework;
- WEIF 10003-2, UOTX format;
- WEIF 10003-3, UOTP conversion protocol;
- WEIF 10003-4, Conformance testing (this part).
This part specifies how conformance to the other parts is tested and judged: who is tested, against which samples, by which procedure, with which check items, and how the result is reported. It does not redefine the format, the conversion rules, or the conformance tiers; it defines their verification.

WEIF 10003 系列定义一个文档格式家族，建立于三项既有基础 之上：开放打包约定容器、XPS 的固定坐标页面模型，以及 PDF 文档生态。本系列分四部：10003-1 框架、10003-2 UOTX 格式、10003-3 UOTP 转换协议、10003-4 一致性测试（本部）。 本部规定如何测试与判定对其他各部的一致性：测试对象是谁、 使用哪些样本、按何种程序、检查哪些项目、结果如何报告。 本部不重新定义格式、转换规则或一致性等级；本部定义其核验。

= Introduction （资料性）

== 0.1 General

A conformance claim that cannot be tested is a declaration, not a result. The WEIF 10003 series therefore treats testing as a normative part of the series rather than as an external activity: every shall-level requirement of WEIF 10003-1, WEIF 10003-2 and WEIF 10003-3 is required to be decidable by a defined check item, against a defined sample, producing a defined verdict. Where a requirement cannot be decided by the reference parser, this part names the designated validator that decides it, or declares the check to be structural only.

无法测试的一致性声明只是宣告，不是结果。因此 WEIF 10003 系列将测试作为系列的规范性组成部分，而非外部活动： WEIF 10003-1、10003-2、10003-3 的每一项 shall 级要求， 都应可由既定检查项、针对既定样本、产生既定判定而裁决。 参考解析器不能裁决的要求，本部指明裁决它的指定验证器， 或声明该检查仅为结构级。

== 0.2 Relation to the conformance gate

The conformance gate (WEIF 10003-1, 3.14) is the mandatory verification applied to each product document at conversion time. Conformance testing under this part is the independent assessment of a file, converter, parser or viewer against the series. The two share check items but differ in subject and consequence: gate failure makes a single conversion fail; test failure makes a conformance claim fail. A converter that applies the gate correctly is tested, among other things, by whether its gate verdicts agree with the verdicts produced under this part.

一致性判定（WEIF 10003-1，3.14）是转换时对每一产物文档 强制执行的核验。本部之下的一致性测试，是对文件、转换器、 解析器或查看器相对于本系列的独立评定。二者共享检查项， 但对象与后果不同：一致性判定未通过使单次转换失败；测试 未通过使一致性声明失败。转换器是否正确执行一致性判定， 其测试内容之一即其判定结论是否与本部之下的结论一致。

== 0.3 Honest labelling

Three labelling rules run through this part. First, a legacy declaration is labelled legacy and judged against the current calibre; it is never passed off as current. Second, conflicting tiers are split into branches; one file is never reported as satisfying mutually exclusive tiers. Third, a structural check is never represented as official validation where no official validator exists. These rules are normative in Clauses 8 and 9; they are stated here so that the reader recognizes them as design principles rather than as incidental wording.

三条标注规则贯穿本部。第一，历史声明标注为历史并按现行 口径判定，绝不冒充现行。第二，冲突等级分流为分支； 单个文件绝不报告为同时满足互斥等级。第三，无官方验证器 时，结构检查绝不表述为官方验证。这些规则在第 8、9 章 为规范性；此处先行陈述，使读者将其认作设计原则， 而非偶然措辞。

= 1 Scope

== 1.1 General

This part of WEIF 10003 specifies conformance testing for the series: test roles, sample set requirements, the judgement procedure, conformance gate check items, tier judgement, test report format, and negative controls. It specifies how a verdict is reached and recorded; the requirements being verified are specified in WEIF 10003-1, WEIF 10003-2 and WEIF 10003-3.

本部规定本系列的一致性测试：测试角色、样本集要求、判定 程序、一致性判定检查项、等级判定、测试报告格式与阴性 对照。本部规定判定如何得出与记录；被核验的要求规定于 WEIF 10003-1、10003-2 与 10003-3。

== 1.2 Applicability

This part applies to: (a) dual-set documents, single-set UOTX documents and text transport envelopes presented as conforming files; (b) converters, parsers and viewers claiming conformance to any part of the series; (c) sample sets and acceptance harnesses used to support such claims; and (d) test reports recording the outcome.

本部适用于：(a) 作为一致性文件提交的双套文档、单套 UOTX 文档与文本传输信封；(b) 声称符合本系列任一部的 转换器、解析器与查看器；(c) 支撑此类声明的样本集与验收 执行框架；(d) 记录结果的测试报告。

== 1.3 Exclusions

This part does not specify: (a) source compliance or its repair, which is the responsibility of the producing process (WEIF 10003-1, 3.45) and is not a test subject under this part; (b) certification, accreditation or mark licensing, which are organizational acts outside this series; (c) performance benchmarking, except where a size or time bound is itself a shall-level requirement of another part; (d) visual quality assessment, which is reported as measured data in informative annexes and shall not be converted into a pass or fail verdict unless another part defines the criterion.

本部不规定：(a) 源文档合规性及其修复，其责任归属为生产 过程（WEIF 10003-1，3.45），不是本部的测试对象； (b) 认证、认可或标志许可，其为本系列以外的组织行为； (c) 性能基准测试，除非体积或时间界限本身是其他部的 shall 级要求；(d) 视觉质量评定，其以实测数据报告于 资料性附录，除非其他部定义了判据，否则不得转换为 通过或未通过判定。

= 2 Normative references

The following documents are referred to in the text in such a way that some or all of their content constitutes requirements of this document. For dated references, only the edition cited applies. For undated references, the latest edition of the referenced document (including any amendments) applies.

下列文件在正文中被引用的方式使其部分或全部内容构成 本文件的要求。注日期的引用，仅所引版本适用；不注日期 的引用，其最新版本（包括修订）适用。

- WEIF 10003-1, _Framework_ (conformance roles, Clause 6; terms and definitions, Clause 3).
- WEIF 10003-2, _UOTX format_ (file structure, parts, intermediate representation, extension parts, archive profile, text envelope).
- WEIF 10003-3, _UOTP conversion protocol_ (modes, tier matrix, conformance gate, degradation, reporting).
- ISO 32000-2:2020, _Document management — Portable document format — Part 2: PDF 2.0_.
- ISO 19005-3, _Document management — Electronic document file format for long-term preservation — Part 3_ (PDF/A-3).
- ISO 14289-1 (PDF/UA-1); ISO 14289-2 (PDF/UA-2).
- ISO 24517-1 (PDF/E-1).
- ISO/IEC 29500-2, _Open Packaging Conventions_.
- FIPS 180-4, _Secure Hash Standard_ (SHA-256).
NOTE — The designated validator for PDF/A and PDF/UA tiers is veraPDF, in the flavour corresponding to the declared tier. No official validator exists for the PDF/E series or PDF/X at the time of writing; Clause 9 declares the consequence. 注：PDF/A 与 PDF/UA 等级的指定验证器为 veraPDF， 使用与所声明等级对应的 flavour。截至起草时，PDF/E 系列 与 PDF/X 无官方验证器；其后果见第 9 章。

= 3 Terms and definitions

For the purposes of this document, the terms and definitions given in WEIF 10003-1 Clause 3 (3.1 to 3.55) apply. The following additional terms apply to this part and continue that numbering. A term used in a normative clause and not defined in WEIF 10003-1 Clause 3 or in this clause constitutes a defect in this document.

本文件使用 WEIF 10003-1 第 3 章（3.1 至 3.55）给出的术语 和定义。下列附加术语适用于本部，并延续该编号。规范性 条款中使用而未在 WEIF 10003-1 第 3 章或本章定义的术语， 构成文件缺陷。

== 3.56 test subject — 测试对象

The file, converter, parser or viewer presented for assessment, identified by role, part and version, and, for a file, by its SHA-256 digest. 提交评定的文件、转换器、解析器或查看器，以角色、部与 版本标识；文件另以其 SHA-256 摘要标识。

== 3.57 test role — 测试角色

A defined part played in conformance testing, either as a subject role (conforming file, conforming converter, conforming parser, conforming viewer) or as a testing role (test operator, reference parser, designated validator, acceptance harness). 一致性测试中既定的参与方，或为对象角色（一致性文件、 一致性转换器、一致性解析器、一致性查看器），或为测试 角色（测试执行者、参考解析器、指定验证器、验收执行 框架）。

== 3.58 check item — 检查项

A single decidable verification, identified by a stable name, with a defined method, a severity class (3.59) and a defined outcome vocabulary. 单项可裁决的核验，以稳定名称标识，具有既定方法、严重 级别（3.59）与既定结果词汇。

== 3.59 severity class — 严重级别

The consequence class of a check item: gate, error, or warning. Failure of a gate or error item determines the verdict; a warning item records a declared or historical condition without by itself determining the verdict. 检查项的后果类别：一致性判定级、错误级或警告级。 一致性判定级或错误级未通过决定判定结论；警告级记录 已声明或历史状况，本身不决定判定结论。

== 3.60 test verdict — 测试判定结论

The aggregated outcome of a judgement procedure for one test subject: PASS, PASS-WITH-DECLARATIONS, FAIL, FAIL-LEGACY, N-A, NOT-CARRIED, CONFLICT-BRANCH or LOCKED, as defined in 4.3. 一个测试对象判定程序的汇总结果：PASS、 PASS-WITH-DECLARATIONS、FAIL、FAIL-LEGACY、N-A、 NOT-CARRIED、CONFLICT-BRANCH 或 LOCKED，定义见 4.3。

== 3.61 designated validator — 指定验证器

The external validator named by this part as authoritative for a conformance tier, whose result prevails over structural checks for that tier. 本部指明为某一致性等级权威的外部验证器；对该等级， 其结果优先于结构检查。

== 3.62 acceptance harness — 验收执行框架

A program that executes the judgement procedure over a whole sample set, compares each outcome with the expected verdict recorded for that sample, and reports the aggregate result. 对整个样本集执行判定程序、将每项结果与该样本记录的 预期判定结论比较、并报告汇总结果的程序。

== 3.63 expected verdict — 预期判定结论

The verdict recorded in the sample set manifest for a sample, against which the acceptance harness compares the observed verdict. An expected FAIL is a passing test when it is observed. 样本集清单中为某样本记录的判定结论，验收执行框架将 观察到的判定结论与之比较。预期为 FAIL 且被观察到， 即为测试通过。

== 3.64 negative control — 阴性对照

A sample or constructed input whose correct outcome is rejection, a FAIL verdict, a LOCKED report, or a defined non-zero exit status, included to prove that the test subject does not accept what it shall not accept. 正确结果为拒绝、FAIL 判定结论、LOCKED 报告或既定非零 退出状态的样本或构造输入，用以证明测试对象不接受 其不得接受之物。

== 3.65 structural check — 结构检查

A check item decidable from the byte structure of the subject alone, without a designated validator. A structural check shall not be represented as official validation. 仅凭测试对象的字节结构即可裁决、无需指定验证器的检查 项。结构检查不得表述为官方验证。

== 3.66 test report — 测试报告

The record of a judgement procedure: subject identification, sample set identification, check item outcomes, tier matrix, verdict, and the evidence from which the verdict was derived. 判定程序的记录：测试对象标识、样本集标识、检查项结果、 等级矩阵、判定结论，以及得出该结论的证据。

== 3.67 legacy declaration — 历史声明

A declaration conforming to a superseded calibre of the series or of a referenced specification, retained in a sample set for honest labelling and judged against the current calibre. 符合本系列或所引用规范之已被取代口径的声明，保留于 样本集中以供如实标注，并按现行口径判定。

== 3.68 branch — 分流分支

One of two or more mutually exclusive tier routes between which a document shall choose, recorded as CONFLICT-BRANCH for the route not chosen. 文档必须在其中作出选择的两个或多个互斥等级路线之一； 未选择的路线记录为 CONFLICT-BRANCH。

= 4 General principles

== 4.1 Requirement grading

Every check item in this part verifies requirements of graded force. A shall-level requirement shall be verified by a gate or error severity check item, and its failure shall determine a FAIL verdict. A should-level recommendation should be verified by a warning severity check item, and its non-satisfaction shall be recorded in the test report without by itself determining the verdict. A may-level permission shall not be tested for its exercise; it may be tested for the correctness of its exercise where exercised. A test report shall not upgrade a warning to a failure, nor downgrade a gate or error failure to a warning.

本部的每一检查项核验分级力度的要求。shall 级要求应由 一致性判定级或错误级检查项核验，其未通过应决定 FAIL 判定结论。should 级推荐宜由警告级检查项核验，其未满足 应记录于测试报告，本身不决定判定结论。may 级允许不得 测试其是否行使；行使时可测试其行使的正确性。测试报告 不得将警告升级为失败，亦不得将一致性判定级或错误级 失败降级为警告。

== 4.2 Determinism and evidence

The judgement procedure shall be deterministic: the same subject bytes, the same sample set version and the same designated validator version shall produce the same verdict. Every verdict shall be traceable to recorded evidence: subject digest, check item outcomes with details, and, where a designated validator was run, its identity, version, flavour and result. A verdict without recorded evidence shall not support a conformance claim.

判定程序应具确定性：相同的测试对象字节、相同的样本集 版本与相同的指定验证器版本，应产生相同的判定结论。 每一判定结论应可追溯至记录的证据：测试对象摘要、带 细节的检查项结果，以及运行了指定验证器时其标识、版本、 flavour 与结果。无记录证据的判定结论不得支撑一致性声明。

== 4.3 Verdict vocabulary

The verdict for one test subject shall be exactly one of the following, with the meanings given. PASS: all applicable gate and error items pass. PASS-WITH-DECLARATIONS: all applicable gate and error items pass, subject to declarations recorded in the subject itself, such as beacon absence declared in preservation mode; the declarations shall be reproduced in the test report. FAIL: at least one applicable gate or error item fails. FAIL-LEGACY: the subject carries a legacy declaration and fails the current calibre for that reason. N-A: the item or tier does not apply to the subject class, such as the conformance gate for a single-set document. NOT-CARRIED: the subject does not carry the material needed for judgement, such as a text transport envelope that does not carry the PDF set. CONFLICT-BRANCH: the tier conflicts with the branch the subject is on. LOCKED: sealed content is present and no correct passphrase was presented. No other verdict word shall be used in a test report under this part, and no verdict shall be qualified by size, effort or intent.

一个测试对象的判定结论应恰为下列之一，含义如下。PASS： 全部适用的一致性判定级与错误级项目通过。 PASS-WITH-DECLARATIONS：全部适用的一致性判定级与错误级 项目通过，但附测试对象自身记录的声明，如原字节保留模式 下声明的信标缺席；声明应在测试报告中复述。FAIL：至少 一项适用的一致性判定级或错误级项目未通过。FAIL-LEGACY： 测试对象携带历史声明，并因此未通过现行口径。N-A：该项目 或等级不适用于测试对象类别，如单套文档的一致性判定。 NOT-CARRIED：测试对象未携带判定所需材料，如未携带 PDF 套的文本传输信封。CONFLICT-BRANCH：该等级与测试对象 所在分支冲突。LOCKED：存在封存内容且未提交正确口令。 本部之下的测试报告不得使用其他判定词，判定结论不得以 体积、努力或意图加以限定。

== 4.4 No exemption by size

Size reduction shall not exempt a subject from any check item. A product document smaller than its source, and a dual-set document smaller than a single set alone, are judged by the same items as any other subject. Conversely, a subject larger than its source is not thereby non-conforming; keep-if-smaller disposition (WEIF 10003-1, 3.21) is a converter obligation tested under 5.3, not a file verdict.

体积缩减不得使测试对象免于任何检查项。小于源文件的产物 文档、小于单套本身的双套文档，与其他测试对象按相同项目 判定。反之，大于源文件的测试对象并不因此不一致； 保留较小文件处置（WEIF 10003-1，3.21）是 5.3 之下测试 的转换器义务，不是文件判定结论。

== 4.5 Authority hierarchy

Where both a structural check and a designated validator decide the same tier, the designated validator result shall prevail, and disagreement shall be recorded as a defect in the structural check, not resolved silently. Where no designated validator exists for a tier, the structural check result shall be reported as structural only, in the wording of Clause 9. Absence of a required designated validator at test time shall produce FAIL for any claim depending on it, never PASS by default.

结构检查与指定验证器裁决同一等级时，指定验证器结果应 优先，分歧应记录为结构检查的缺陷，不得静默消解。某等级 无指定验证器时，结构检查结果应按第 9 章措辞报告为仅 结构级。测试时缺少必需的指定验证器，依赖它的声明应 产生 FAIL，绝不默认 PASS。

== 4.6 Independence of the subject

A test subject shall not be its own judge. A converter's gate verdict for its product is evidence to be compared, not the test verdict. A parser under test shall be judged against the sample set expected verdicts, not against its own output. The reference parser may serve as the measuring instrument for other subjects; when the reference parser itself is the subject, the sample set and the designated validator are the instrument.

测试对象不得自任裁判。转换器对其产物的一致性判定结论 是待比较的证据，不是测试判定结论。受测解析器应按样本集 预期判定结论判定，而非按其自身输出。参考解析器可作为 其他测试对象的测量仪器；参考解析器本身为测试对象时， 样本集与指定验证器为仪器。

= 5 Test roles

== 5.1 Subject roles

Conformance is tested per role, as claimed under WEIF 10003-1 Clause 6. The subject roles are: conforming file (WEIF 10003-1, 6.2), conforming converter (6.3), conforming parser (6.4) and conforming viewer (6.5). A test report shall name exactly the role, part and version tested. Passing in one role shall not be reported as passing in another, and a combined product shall be tested and reported per role it claims.

一致性按角色测试，如 WEIF 10003-1 第 6 章所声明。对象 角色为：一致性文件（WEIF 10003-1，6.2）、一致性转换器 （6.3）、一致性解析器（6.4）与一致性查看器（6.5）。 测试报告应恰指明所测角色、部与版本。一种角色通过不得 报告为另一种角色通过；组合产品应按其所声明的每一角色 分别测试与报告。

== 5.2 Conforming file as subject

A file subject shall be judged by the structural check items of 8.2, the gate check items of 8.3 where a PDF set is present, and the tier judgement of Clause 9 for its declared tier. The file shall be identified by digest before testing, and the tested bytes shall be the bytes the claim is made for; renaming a file between suffixes shall not change the verdict, and both names of a dual-set document should be tested to prove it.

文件测试对象应按 8.2 的结构检查项、存在 PDF 套时 8.3 的 一致性判定检查项，以及其所声明等级的第 9 章等级判定 来判定。文件应在测试前以摘要标识，所测字节应为声明所 针对的字节；在后缀之间改名不得改变判定结论，双套文档 的两个名称宜都测试以证明之。

== 5.3 Conforming converter as subject

A converter subject shall be tested by conversion, not by inspection of its documentation. The test operator shall present source documents covering each conversion mode and each tier the converter claims, and shall judge each product document as a file subject under 5.2. The converter passes only if: (a) every product document passes for its declared tier, or is explicitly failed without a product where WEIF 10003-3 requires failure, such as an encrypted source without passphrase; (b) each product is accompanied by a conversion report and dropped-item declaration whose stated mode, tier, sizes and gate result agree with the observed product; (c) keep-if-smaller disposition is applied where the product is larger than the source, unless explicitly directed otherwise, and the disposition is recorded; (d) no product silently omits source content, every omission appearing in the dropped-item declaration with its reason class; and (e) the converter's own gate verdict agrees with the verdict under this part for every product. A converter shall not be judged on source compliance of the documents presented to it.

转换器测试对象应以转换测试，而非审查其文档。测试执行者 应提交覆盖转换器所声明每一转换模式与每一等级的源文档， 并将每一产物文档按 5.2 作为文件测试对象判定。转换器 仅在下列条件全部满足时通过：(a) 每一产物文档按其所声明 等级通过，或在 WEIF 10003-3 要求失败处（如无口令的加密 源）显式失败且无产物；(b) 每一产物附转换报告与未保留项 声明，其陈述的模式、等级、体积与一致性判定结果与观察到 的产物一致；(c) 产物大于源文件时执行保留较小文件处置， 除非明确另行指示，且处置被记录；(d) 无产物静默省略源 内容，每一省略均以其原因类别出现在未保留项声明中； (e) 转换器自身的一致性判定结论与本部之下的结论对每一 产物一致。转换器不得按提交给它的文档的源文档合规性判定。

== 5.4 Conforming parser as subject

A parser subject shall be tested over the whole sample set of Clause 6, including negative controls. For each sample the parser shall: (a) identify the document class and variant; (b) report structure, intermediate representation and text content consistent with the sample manifest, including box counts agreeing between its information and intermediate-representation outputs; (c) report gate status per tier, labelling legacy declarations legacy and conflicting tiers as branches; (d) report sealed parts as locked without a passphrase, reject a wrong passphrase, and unseal with the correct passphrase, without simulating success in any of the three cases; (e) reject garbage input with the defined exit status; and (f) where it exports a text transport envelope, produce an envelope that itself verifies. The parser passes only if every observed verdict equals the expected verdict, including expected FAIL verdicts observed as FAIL.

解析器测试对象应在第 6 章整个样本集上测试，包括阴性 对照。对每一样本，解析器应：(a) 识别文类别别与变体； (b) 报告与样本清单一致的结构、中间表示与文本内容， 包括其信息输出与中间表示输出之间盒计数一致； (c) 逐等级报告一致性判定状态，历史声明标为历史、冲突 等级标为分流；(d) 无口令时将封存部件报告为锁定、拒绝 错误口令、以正确口令解封，三种情形均不模拟成功； (e) 以既定退出状态拒绝垃圾输入；(f) 导出文本传输信封 时，产生自身可核验的信封。解析器仅在每一观察到的判定 结论等于预期判定结论时通过，包括预期 FAIL 被观察为 FAIL。

== 5.5 Conforming viewer as subject

A viewer subject shall be tested by rendering. It shall select the set to render by the trigger rule (WEIF 10003-1, 3.49) for each document class in the sample set, indicate the absence of the other set for single-set documents, render the PDF set at a resolution sufficient for reading and should render at not less than approximately 212 ppi equivalent with zoom, and parse locally without transmitting the document to a remote service as a condition of viewing. Rendering quality beyond these items is measured data, recorded informatively, and shall not determine the verdict unless another part defines the criterion.

查看器测试对象应以渲染测试。它应对样本集中每一文类别别 按触发规则（WEIF 10003-1，3.49）选择所渲染的套，对单套 文档指明另一套缺席，以足以阅读的分辨率渲染 PDF 套， 宜不低于约 212 ppi 等效并提供缩放，并本地解析，不以将 文档传输至远程服务作为查看条件。超出这些项目的渲染质量 为实测数据，资料性记录，除非其他部定义判据，否则不得 决定判定结论。

== 5.6 Testing roles

The test operator shall assemble the sample set version, subject identification and designated validator versions before testing, and shall not alter expected verdicts during a run. The reference parser, where used as instrument, shall be identified by version and digest. The designated validator shall be run in the flavour of the declared tier; running a different flavour and reporting its result for the declared tier is a test defect. The acceptance harness shall compare observed with expected verdicts mechanically and shall report every mismatch, including mismatches in the passing direction.

测试执行者应在测试前组装样本集版本、测试对象标识与 指定验证器版本，运行期间不得更改预期判定结论。参考 解析器用作仪器时，应以版本与摘要标识。指定验证器应以 所声明等级的 flavour 运行；运行不同 flavour 并将其结果 报告为所声明等级的结果，是测试缺陷。验收执行框架应 机械地比较观察结论与预期结论，并报告每一不符， 包括向通过方向的不符。

= 6 Sample set requirements

== 6.1 General

A sample set supporting a conformance claim shall cover every document class, tier, mode and disposition within the scope of the claim, and shall contain negative controls. Coverage is judged against the claim: a claim limited to one tier requires samples for that tier and negative controls for its boundary, and shall not be reported as covering other tiers.

支撑一致性声明的样本集应覆盖声明范围内每一文类别别、 等级、模式与处置，并应包含阴性对照。覆盖按声明判定： 限于一个等级的声明需要该等级样本及其边界阴性对照， 不得报告为覆盖其他等级。

== 6.2 Coverage dimensions

A full sample set for the series shall contain at least one sample for each of the following, with the expected verdict recorded for each:

#table(columns: 2, inset: 5pt, stroke: 0.4pt + luma(160), fill: (x, y) => if y == 0 { rgb("#123A6D") } else if calc.odd(y) { rgb("#EEF3F8") },
  [#text(fill: white, weight: "bold")[Dimension 维度]],
  [#text(fill: white, weight: "bold")[Required coverage 要求覆盖]],
  [Document class 文类别别],
  [dual-set; single-set UOTX; text envelope plain, transparent and exact-reconstruction],
  [Declared tier 声明等级],
  [each of the seven tiers of Clause 9, or a recorded NOT-DECLARED expectation where no sample declares it],
  [Conversion mode 转换模式],
  [preservation; raster reconstruction; layout reconstruction],
  [Size disposition 体积处置],
  [product smaller than source; keep-if-smaller applied],
  [Binding mechanism 绑定机制],
  [beacon present at offset 14; beacon absent declared in preservation mode; shared resources; digest alignment],
  [Profiles 类别],
  [archive profile UOTX/A-1; sealed profile with sealed parts],
  [Extension parts 扩展部件],
  [declarative form; media declaration; signature part; permission declaration],
  [Format branch 格式分支],
  [UOTX 1.3 without the XML element layer (expected pass in its branch); UOTX/X 1.3 with it; for converter subjects, both branch options from one source (WEIF 10003-3, 6.7)],
  [Legacy 历史],
  [at least one legacy declaration sample, expected FAIL-LEGACY],
  [Negative 阴性],
  [the negative controls of Clause 11],
)

本系列的完整样本集应为上表每一项至少包含一个样本， 并为每一样本记录预期判定结论。限于部分声明的样本集 按 6.1 缩减，但不得声称未覆盖维度的覆盖。

== 6.3 Sample manifest

Each sample shall be recorded in a sample set manifest with: file name, byte size, SHA-256 digest, document class, variant description, declared tier where applicable, expected verdict, expected exit status where applicable, and the check items the sample is intended to exercise. A sample whose bytes change without a manifest change invalidates every verdict derived from it. The manifest itself shall be digest-identified in the test report.

每一样本应在样本集清单中记录：文件名、字节体积、SHA-256 摘要、文类别别、变体说明、适用时的所声明等级、预期判定 结论、适用时的预期退出状态，以及该样本拟行使的检查项。 样本字节改变而清单未改变，使源自它的每一判定结论失效。 清单本身应在测试报告中以摘要标识。

== 6.4 Reference sample set

The reference sample set distributed with the reference parser contains 17 samples: 11 binary samples and 6 text transport envelopes. Its composition is the minimum illustration of 6.2, not a ceiling: dual-set samples at the current calibre expected PASS-3B; dual-set samples with legacy PDF/A-2B declarations expected FAIL-LEGACY-2B, including a literal-beacon variant; single-set samples, including archive-profile and sealed-profile samples, expected N-A for the gate; and text envelopes in the three flavours, the exact-reconstruction flavour expected to be gate-judged through its rebuilt bytes and the other flavours expected NOT-CARRIED. Annex B records a measured acceptance run over this set. A claim shall state whether it was tested against the reference set, an extended set, or a reduced set under 6.1.

随参考解析器分发的参考样本集包含 17 个样本：11 个二进制 样本与 6 个文本传输信封。其构成是 6.2 的最低示例，不是 上限：现行口径双套样本预期 PASS-3B；带历史 PDF/A-2B 声明的双套样本预期 FAIL-LEGACY-2B，包括字面信标变体； 单套样本，包括档案类别与封存类别样本，一致性判定预期 N-A；三种形式的文本信封，精确重建形式预期经其重建字节 判定一致性，其他形式预期 NOT-CARRIED。附录 B 记录对该 集合的一次实测验收运行。声明应陈述其按参考集、扩展集， 还是按 6.1 的缩减集测试。

== 6.5 Sample integrity and provenance

Samples shall not be repaired, regenerated or re-declared in order to obtain a passing run. Provenance of each sample shall be recorded as recorded, and not recorded where it is not recorded; provenance shall not be fabricated to complete the manifest. Legacy samples shall be retained as legacy: re-declaring a legacy sample to the current calibre destroys its function as a negative control and shall be treated as a sample set defect.

样本不得为取得通过运行而修复、再生或重新声明。每一样本 的来源谱系应如实记录，未记录处记为未记录；不得为补全 清单而虚构来源谱系。历史样本应保留为历史：将历史样本 重新声明为现行口径，摧毁其阴性对照功能，应视为样本集 缺陷。

== 6.6 Borrowing samples

Samples may be borrowed from another family or project where their class, tier and expected verdict are re-established under this part. Borrowing does not import the other family's verdicts, and the borrowed sample's manifest entry shall state its origin as recorded.

样本可借自其他家族或项目，前提是其类别、等级与预期判定 结论在本部之下重新确立。借用不引入其他家族的判定结论， 被借样本的清单条目应如实陈述其来源。

= 7 Judgement procedure

== 7.1 Stages

The judgement procedure for a file subject shall proceed in the following stages, in order, and shall record the outcome of each stage whether or not a later stage is reached: (a) intake and identification; (b) structural checks; (c) conformance gate checks, where a PDF set is present; (d) tier judgement; (e) verdict aggregation. A subject rejected at an earlier stage shall not be reported with outcomes for later stages it did not reach; the report shall state the stage of rejection.

文件测试对象的判定程序应按下列阶段顺序进行，并记录每一 阶段的结果，无论是否到达后续阶段：(a) 接收与识别； (b) 结构检查；(c) 存在 PDF 套时的一致性判定检查； (d) 等级判定；(e) 判定结论汇总。在较早阶段被拒绝的 测试对象，不得报告其未到达的后续阶段结果；报告应陈述 拒绝发生的阶段。

== 7.2 Intake and identification

The test operator shall record the subject digest and byte size, and shall determine document class by content, not by file-name suffix. Identification shall scan the full byte sequence for the payload magic, distinguishing beacon magic from payload magic; scanning a fixed prefix only is a test defect, because a dual-set document whose PDF set exceeds the prefix would be misjudged as single-set or as garbage. The character string "UOTX" in document content shall not be identified as a magic sequence. Input with no payload magic shall be rejected at this stage with the defined exit status for parse failure.

测试执行者应记录测试对象摘要与字节体积，并按内容而非 文件名后缀判定文类别别。识别应扫描完整字节序列寻找 载荷魔数，区分信标魔数与载荷魔数；只扫描固定前缀是 测试缺陷，因为 PDF 套超过前缀的双套文档会被误判为 单套或垃圾。文档内容中的字符串“UOTX”不得识别为魔数 序列。无载荷魔数的输入应在这一阶段以既定的解析失败 退出状态拒绝。

== 7.3 Structural and gate stages

Structural check items (8.2) shall be executed for every binary subject. Gate check items (8.3) shall be executed for every subject carrying a PDF set, and recorded N-A for single-set subjects and NOT-CARRIED for text envelopes that do not carry the PDF set, except that an exact-reconstruction envelope shall be gate-judged through its rebuilt bytes. Each item outcome shall be recorded with its name, severity, outcome and detail sufficient to reproduce the decision, such as offsets, declared values and digests compared.

结构检查项（8.2）应对每一二进制测试对象执行。一致性判定 检查项（8.3）应对每一携带 PDF 套的测试对象执行，单套 测试对象记录 N-A，未携带 PDF 套的文本信封记录 NOT-CARRIED，但精确重建信封应经其重建字节判定一致性。 每一项目结果应记录其名称、严重级别、结果与足以复现 决定的细节，如偏移、声明值与所比较的摘要。

== 7.4 Functional stage for processors

For a parser subject, the procedure shall additionally execute, per sample: information reporting, verification, text extraction, intermediate-representation reporting, and export of a transparent envelope followed by verification of the exported envelope, where the parser claims those functions. Box counts reported by different functions for the same sample shall agree. For a converter subject, the functional stage is the conversion testing of 5.3. For a viewer subject, it is the rendering testing of 5.5. A function not claimed shall be recorded as not claimed, not as passed.

对解析器测试对象，程序应另对每一样本执行：信息报告、 核验、文本提取、中间表示报告，以及导出完全透明信封并 核验所导出信封，前提是解析器声明这些功能。不同功能对 同一样本报告的盒计数应一致。对转换器测试对象，功能 阶段为 5.3 的转换测试。对查看器测试对象，为 5.5 的渲染 测试。未声明的功能应记录为未声明，而非通过。

== 7.5 Exit status

A parser or acceptance harness under this part shall exit with a defined status distinguishing the outcome classes. The reference mapping, which other implementations should follow and shall document where they differ, is:

#table(columns: 2, inset: 5pt, stroke: 0.4pt + luma(160), fill: (x, y) => if y == 0 { rgb("#123A6D") } else if calc.odd(y) { rgb("#EEF3F8") },
  [#text(fill: white, weight: "bold")[Exit status 退出状态]],
  [#text(fill: white, weight: "bold")[Meaning 含义]],
  [0],
  [success; verdict PASS, PASS-WITH-DECLARATIONS or N-A as applicable],
  [2],
  [usage error; no judgement was made],
  [3],
  [parse, integrity or gate failure; verdict FAIL or FAIL-LEGACY],
  [4],
  [sealed content present; correct passphrase required; verdict LOCKED],
  [5],
  [unsupported subject class or feature; no verdict claimed],
)

An acceptance harness shall exit 0 only if every observed verdict equals its expected verdict, including expected failures; a single mismatch, in either direction, shall produce a non-zero exit. Exit status shall not encode size, speed or partial credit.

本部之下的解析器或验收执行框架应以既定状态退出，区分 结果类别。参考映射如上表，其他实现宜遵循，不同处应 记录。验收执行框架仅在每一观察结论等于其预期结论时 以 0 退出，包括预期失败；任一方向的单个不符应产生 非零退出。退出状态不得编码体积、速度或部分得分。

== 7.6 Aggregation

The verdict shall be aggregated as follows. Any gate or error item failure produces FAIL, or FAIL-LEGACY where the failure is by reason of a legacy declaration. Otherwise, recorded declarations of the kind in 4.3 produce PASS-WITH-DECLARATIONS, and their absence produces PASS. N-A, NOT-CARRIED, CONFLICT-BRANCH and LOCKED are item and tier outcomes; they aggregate to the subject verdict only where they describe the subject as a whole, as for a single-set subject's gate or a sealed subject presented without passphrase. Warning items shall be listed in the report and shall not change the aggregated verdict. No aggregation rule shall average, weight or offset failures against passes.

判定结论应如下汇总。任一一致性判定级或错误级项目未通过 产生 FAIL，因历史声明未通过者产生 FAIL-LEGACY。否则， 4.3 所述声明产生 PASS-WITH-DECLARATIONS，无声明产生 PASS。N-A、NOT-CARRIED、CONFLICT-BRANCH 与 LOCKED 是 项目与等级结果；仅当其描述测试对象整体时才汇总为测试 对象判定结论，如单套测试对象的一致性判定，或无口令提交 的封存测试对象。警告级项目应在报告中列出，不得改变 汇总判定结论。任何汇总规则不得将失败与通过平均、加权 或抵消。

== 7.7 Retest and dispute

A failed subject may be corrected and retested as a new subject, identified by its new digest; the earlier report shall be retained and shall not be edited into a pass. Where a structural check and the designated validator disagree, 4.5 applies and the disagreement shall be reported as a defect to be resolved in the check item, the sample set, or this part, in that order of suspicion. Where an expected verdict is shown to be wrong, the sample set manifest shall be corrected under version change, and runs against the earlier manifest shall be identified as such.

未通过的测试对象可修正后作为新测试对象复测，以其新摘要 标识；先前报告应保留，不得编辑为通过。结构检查与指定 验证器分歧时，适用 4.5，分歧应报告为待在检查项、样本集 或本部中解决的缺陷，按此怀疑顺序。预期判定结论被证明 错误时，样本集清单应在版本变更下修正，针对先前清单的 运行应如此标识。

= 8 Conformance gate check items

== 8.1 General

This clause defines the check items of the structural stage and the gate stage. Item names are stable identifiers: a test report shall use these names, and an implementation using different names shall publish the mapping. Severity is assigned per 4.1. The gate items verify the PDF set against its declared tier at structural level; full tier conformance is decided under Clause 9 by the designated validator where one exists.

本章定义结构阶段与一致性判定阶段的检查项。项目名称为 稳定标识：测试报告应使用这些名称，使用不同名称的实现 应公布映射。严重级别按 4.1 指派。一致性判定项目在结构级 按所声明等级核验 PDF 套；完整等级一致性在第 9 章由 指定验证器（存在时）裁决。

== 8.2 Structural check items

#table(columns: 3, inset: 5pt, stroke: 0.4pt + luma(160), fill: (x, y) => if y == 0 { rgb("#123A6D") } else if calc.odd(y) { rgb("#EEF3F8") },
  [#text(fill: white, weight: "bold")[Item 项目]],
  [#text(fill: white, weight: "bold")[Severity 级别]],
  [#text(fill: white, weight: "bold")[Requirement 要求]],
  [payload-magic],
  [error],
  [exactly one payload magic, followed by the ZIP local file header signature, introducing the UOTX set; at offset 0 for single-set],
  [head-beacon],
  [warning],
  [beacon magic, where present, at offset 14; literal position at offset 8 recorded as warning and judged under gate item beacon-position],
  [zip-readable],
  [error],
  [the UOTX set package is a readable OPC/ZIP package],
  [mimetype-first-stored],
  [error],
  [first part is the mimetype part, stored without compression],
  [manifest-json],
  [error],
  [the manifest part, where present, is well-formed and records digests],
  [manifest-hashes],
  [error],
  [every digest recorded in the manifest matches the part bytes; missing parts and mismatches are failures],
  [shared-resource],
  [error],
  [each shared resource segment, read at its recorded offset and length, matches its recorded digest],
  [ir-decode],
  [error],
  [the intermediate representation part decodes; page and box counts are reported],
  [boxes-inside-page],
  [error],
  [every box lies within its page rectangle, with positive width and height],
  [pdf-set],
  [error],
  [for dual-set subjects, PDF set and UOTX set occupy disjoint consecutive ranges in parallel arrangement],
  [ir-sha256-alignment],
  [error],
  [where the PDF set metadata declares the intermediate representation digest, it equals the digest of the representation part],
  [sealed-parts],
  [warning],
  [sealed parts, where present, are reported as locked without passphrase and unsealed only with the correct passphrase],
  [text-envelope],
  [error],
  [for text envelopes, the flavour declaration is recognized and chunk digests verify; exact-reconstruction rebuilds byte-identically],
  [format-version],
  [error],
  [manifest #raw("formatVersion") is #raw("\"1.3\"") in either branch, or absent/#raw("\"1.1\"") designating a legacy format 1.1 file; any other value fails. Absence of the XML element layer in a 1.3 file is not a failure: it designates the UOTX branch where the declaration agrees (WEIF 10003-1, 5.1)],
  [format-branch],
  [error],
  [manifest #raw("branch") and #raw("xmlElements") agree with each other and with the parts present: #raw("\"UOTX\"")/#raw("false") with both XML element parts absent, or #raw("\"UOTX/X\"")/#raw("true") with both present; any disagreement fails and shall not be re-read as the other branch. A pre-branching 1.3 file lacking #raw("branch") is read from #raw("xmlElements") and the parts present and does not fail for that absence alone (WEIF 10003-1, 5.2)],
  [xml-element-layer],
  [error],
  [for UOTX/X 1.3, #raw("uotx/document.xml") and #raw("uotx/PublicRes.xml") are present, well-formed, digest-verified, declare #raw("FormatVersion=\"1.3\""), and are same-source with the IR: page count and text-object text agree with the IR boxes (WEIF 10003-2, 7.9); a UOTX/X declaration missing either part fails. Not applicable to UOTX 1.3 or to format 1.1, whose absence of the layer shall not fail them],
  [zero-rasterization],
  [error],
  [for a converter subject, a text/vector/table source converted by the subject yields extractable text and structural boxes, and no page is a whole-page raster image derived from non-raster source content; source-raster images carried or re-encoded pass (WEIF 10003-3, 6.4)],
)

结构检查项如上表。每一项目应记录结果与细节；错误级未通过 决定 FAIL，警告级记录已声明或历史状况。清单摘要核验应 覆盖清单记录的每一部件；只抽查子集的核验不得报告为 manifest-hashes 通过。共享资源核验应读取记录偏移与长度 处的实际字节；只核验记录本身不是核验。

== 8.3 Gate check items

The conformance gate for a subject carrying a PDF set comprises the following seven items, each of gate severity. Failure of any one item is failure of the gate, and therefore failure of the conversion that produced the subject and of any claim depending on it. There is no partial gate pass.

携带 PDF 套的测试对象的一致性判定由下列七项构成， 每一项为一致性判定级。任一项未通过即一致性判定未通过， 因而生成该测试对象的转换未通过，依赖它的声明亦未通过。 不存在部分通过的一致性判定。

#table(columns: 2, inset: 5pt, stroke: 0.4pt + luma(160), fill: (x, y) => if y == 0 { rgb("#123A6D") } else if calc.odd(y) { rgb("#EEF3F8") },
  [#text(fill: white, weight: "bold")[Item 项目]],
  [#text(fill: white, weight: "bold")[Requirement 要求]],
  [gate:pdfa-3b-declaration],
  [the PDF set metadata declares the current calibre tier; a legacy declaration such as PDF/A-2B is labelled legacy and fails this item],
  [gate:fonts-embedded],
  [font file streams are present and every base font carries a subset tag; unembedded fonts fail],
  [gate:output-intent],
  [an output intent is present in the PDF set],
  [gate:xmp-metadata],
  [an XMP packet is present carrying the tier declaration and, where the binding mechanism declares it, the intermediate representation digest aligned with the UOTX set],
  [gate:beacon-position],
  [the beacon magic is at offset 14; literal position at offset 8 fails; absence fails unless declared in the manifest for a preservation-mode product, in which case the outcome is recorded as a declaration under 4.3, not as a pass of this item],
  [gate:pdf-head-binary-marker],
  [the second line of the PDF header carries the binary marker required by the applicable PDF/A specification, before the beacon magic],
  [gate:no-encrypt-no-embedded-files],
  [the PDF set contains no encryption dictionary, no embedded-files name tree and no associated-file relationship embedding either set in the other],
)

一致性判定七项如上表。信标缺席的处置须特别说明： 原字节保留模式产物可在清单中声明信标缺席，此时该项目 结果记录为声明，汇总判定结论为 PASS-WITH-DECLARATIONS；未声明的缺席与字面位置均为 未通过。声明不是通过，报告不得将声明的缺席写作 gate:beacon-position 通过。

== 8.4 Gate verdict wording

The gate outcome shall be reported in one of the following forms, with failed items named: PASS-3B, where the declared tier is PDF/A-3b and all gate items pass; PASS-WITH-DECLARATIONS, with the declarations reproduced; FAIL, with failed items named; FAIL-LEGACY-2B or the corresponding legacy form, where the subject declares a legacy calibre; N-A-single-set, where no PDF set is present; NOT-CARRIED, where the envelope does not carry the PDF set; PASS-3B-rebuilt, where an exact-reconstruction envelope was judged through rebuilt bytes. The wording UNQUALIFIED should accompany a gate failure in human-readable output, stating that size is no exemption.

一致性判定结果应以下列形式之一报告，并指明未通过项目： PASS-3B，所声明等级为 PDF/A-3b 且全部一致性判定项目 通过；PASS-WITH-DECLARATIONS，复述声明；FAIL，指明 未通过项目；FAIL-LEGACY-2B 或相应历史形式，测试对象 声明历史口径时；N-A-single-set，无 PDF 套时； NOT-CARRIED，信封未携带 PDF 套时；PASS-3B-rebuilt， 精确重建信封经重建字节判定时。人类可读输出中， 一致性判定未通过宜附 UNQUALIFIED 措辞，陈述体积 不构成豁免。

== 8.5 Relationship to designated validation

Passing the seven gate items is necessary and not sufficient for tier conformance where a designated validator exists. A subject shall not be reported as conforming to PDF/A-3b on gate items alone; the report shall state the designated validator result, or state that it was not run, in which case the tier claim is undecided and shall be reported as such. Conversely, designated validator failure with all gate items passing shall be recorded under 4.5 as a structural-check defect candidate, and the tier verdict shall follow the validator.

存在指定验证器时，通过一致性判定七项是等级一致性的 必要而非充分条件。测试对象不得仅凭一致性判定项目报告为 符合 PDF/A-3b；报告应陈述指定验证器结果，或陈述未运行， 此时等级声明未裁决并应如此报告。反之，指定验证器未通过 而一致性判定项目全部通过，应按 4.5 记录为结构检查缺陷 候选，等级判定结论应遵循验证器。

== 8.6 Format 1.3 branches and zero-rasterization judgement

The items format-version, format-branch, xml-element-layer and zero-rasterization of 8.2 apply as follows. A legacy format 1.1 file shall be judged as 1.1: format-branch and xml-element-layer are not applicable and the absence of the layer shall not fail the file. A file declaring UOTX 1.3 shall pass format-branch with both XML element parts absent; xml-element-layer is not applicable to it, and the absence of the layer shall not be reported as a failure, a warning or an omission. A file declaring UOTX/X 1.3 (UOTP/X, WEIF 10003-5) shall pass format-branch and xml-element-layer in full, and its #raw("branchDesignation"), where present, shall read #raw("\"10003-5\"") (UOTX 1.3: #raw("\"10003-2 (1.3)\""); WEIF 10003-1, 5.1); missing or partial XML (neither part, one part only, stale text, page-count mismatch against the intermediate representation) fails. A declaration disagreeing with the parts present fails format-branch whichever branch the parts resemble. For a converter subject, the sample set shall exercise both branch options of WEIF 10003-3, 6.7: a UOTX 1.3 product and a UOTX/X 1.3 product from the same source, each judged in its own branch, and the conversion report branch record checked against the product manifest. For zero-rasterization, the sample set shall include at least one text source, one table-design source and one source-raster source; the verdict records, per sample, extractable-text presence in the product and whether any product page is a whole-page raster derived from non-raster content. Producer naming in reports follows WEIF 10003-1, 5.4: the reference application is reported as UOTP Office, with the former name UOTX Office marked historical where it appears in older evidence.

8.2 的 format-version、format-branch、 xml-element-layer 与 zero-rasterization 项目适用如下。 历史格式 1.1 文件应作为 1.1 判定：format-branch 与 xml-element-layer 不适用，XML 层缺席不得使文件未 通过。声明 UOTX 1.3 的文件应以两件 XML 元素部件均 缺席通过 format-branch；xml-element-layer 对其不 适用，该层缺席不得报告为未通过、警告或遗漏。声明 UOTX/X 1.3（UOTP/X，WEIF 10003-5）的文件应完整 通过 format-branch 与 xml-element-layer，其 #raw("branchDesignation") 存在时应为 #raw("\"10003-5\"")（UOTX 1.3 为 #raw("\"10003-2 (1.3)\"")；WEIF 10003-1，5.1）；XML 缺失或部分（两件均无、仅一件、 陈旧文本、与中间表示页数不符）为未通过。声明与实际 部件不符者，无论部件像哪一分支，均未通过 format-branch。转换器为测试对象时，样本集应行使 WEIF 10003-3，6.7 的两分支选项：同一源的 UOTX 1.3 产物与 UOTX/X 1.3 产物，各按其分支判定，并核对转换 报告的分支记录与产物清单相符。就 zero-rasterization， 样本集应至少包含一份文本源、一份表格设计源与一份 源光栅源；判定结论逐样本记录产物中可提取文本之有无， 及是否有产物页面为源自非光栅内容的整页光栅。报告中 的生产者命名依 WEIF 10003-1，5.4：参考应用报告为 UOTP Office，旧证据中的原名 UOTX Office 标明为历史。

= 9 Tier judgement

== 9.1 The seven tiers

The conformance tiers of the series are exactly seven: PDF/A-3u, PDF/A-3b, PDF/UA-1, PDF/UA-2, PDF/R, the PDF/E series and PDF/X. PDF/A-3a is not a tier of this series and shall not be declared, tested or reported as one. Plain PDF without a tier declaration is not a tier: a PDF set with no tier declaration is judged by the gate items and fails gate:pdfa-3b-declaration, and shall not be passed for being PDF. Tiers of the PDF/A-4 series may be declared only as an explicit option where WEIF 10003-3 permits it, never as a default, and shall be judged by the designated validator flavour for the declared tier.

本系列的一致性等级恰为七个：PDF/A-3u、PDF/A-3b、 PDF/UA-1、PDF/UA-2、PDF/R、PDF/E 系列与 PDF/X。 PDF/A-3a 不是本系列的等级，不得声明、测试或报告为等级。 无等级声明的普通 PDF 不是等级：无等级声明的 PDF 套按 一致性判定项目判定，未通过 gate:pdfa-3b-declaration， 不得因其为 PDF 而通过。PDF/A-4 系列等级仅可在 WEIF 10003-3 允许处作为显式选项声明，绝不作为默认， 并应按所声明等级的指定验证器 flavour 判定。

== 9.2 Tier matrix

Every judgement of a subject carrying a PDF set shall report the full tier matrix: for each of the seven tiers, the declaration found, the status, and the check basis. Status shall be one of PASS, FAIL, FAIL-LEGACY, DECLARED, NOT-DECLARED or CONFLICT-BRANCH. Reporting only the declared tier, and omitting the status of the others, is a report defect, because it conceals branch conflicts and legacy declarations.

携带 PDF 套的测试对象的每一判定应报告完整等级矩阵： 对七个等级中的每一个，报告所发现的声明、状态与检查 依据。状态应为 PASS、FAIL、FAIL-LEGACY、DECLARED、 NOT-DECLARED 或 CONFLICT-BRANCH 之一。只报告所声明等级 而省略其他等级状态，是报告缺陷，因为它掩盖分流冲突与 历史声明。

#table(columns: 4, inset: 5pt, stroke: 0.4pt + luma(160), fill: (x, y) => if y == 0 { rgb("#123A6D") } else if calc.odd(y) { rgb("#EEF3F8") },
  [#text(fill: white, weight: "bold")[Tier 等级]],
  [#text(fill: white, weight: "bold")[Declaration 声明]],
  [#text(fill: white, weight: "bold")[Authority 权威]],
  [#text(fill: white, weight: "bold")[Judgement 判定]],
  [PDF/A-3u],
  [pdfaid part 3, conformance U],
  [veraPDF flavour 3u],
  [designated validation; structural observation of ToUnicode and embedded fonts reported alongside],
  [PDF/A-3b],
  [pdfaid part 3, conformance B],
  [veraPDF flavour 3b],
  [gate items of 8.3 plus designated validation],
  [PDF/UA-1],
  [pdfuaid part 1],
  [veraPDF flavour ua1],
  [designated validation; structure tree, language and alternate text observed structurally],
  [PDF/UA-2],
  [pdfuaid part 2],
  [veraPDF flavour ua2],
  [as PDF/UA-1, for part 2],
  [PDF/R],
  [PDF/R declaration],
  [none at the time of writing],
  [branch judgement under 9.3; structural only],
  [PDF/E series],
  [pdfe version declaration],
  [none; veraPDF has no E flavour],
  [structural check only, declared as such under 9.4],
  [PDF/X],
  [pdfx version declaration],
  [none; veraPDF has no X flavour],
  [structural check only, declared as such under 9.4],
)

等级矩阵如上表。DECLARED 表示发现声明但本程序未运行其 指定验证；NOT-DECLARED 表示未发现声明；二者都不是通过。 只有 PASS 表示该等级经其权威判定通过。

== 9.3 Branch judgement: PDF/R against text tiers

PDF/R is a pure-raster tier without a text layer. It conflicts with the text-layer tiers PDF/A-3u and PDF/UA, and a single PDF set shall not be reported as satisfying both sides. Where the subject carries a font and text layer, the PDF/R row shall be reported CONFLICT-BRANCH, stating that the subject is on the text branch. Where the subject is pure raster, the text-layer rows shall be reported accordingly and the PDF/R row judged structurally: absence of text layer and of embedded-file text substitutes in the PDF set, with text carried, where carried, by the UOTX set. Until the compliance of that arrangement is decided in WEIF 10003-3, the PDF/R row shall be reported as branch and structural status only, and shall not be reported as compliant.

PDF/R 是无文本层的纯光栅等级。它与文本层等级 PDF/A-3u 及 PDF/UA 冲突，单个 PDF 套不得报告为同时满足两边。 测试对象携带字体与文本层时，PDF/R 行应报告 CONFLICT-BRANCH，陈述测试对象在文本分支。测试对象为 纯光栅时，文本层行应相应报告，PDF/R 行结构级判定： PDF 套无文本层、无嵌入文件文本替代，文本如有承载， 由 UOTX 套承载。该安排的合规性在 WEIF 10003-3 裁定前， PDF/R 行应只报告分流与结构状态，不得报告为合规。

== 9.4 Tiers without a designated validator

For the PDF/E series and PDF/X, and for PDF/R under 9.3, the check is structural only. The report shall state, in substance, that no official validator exists for the tier, that the result is a structural check, and that it is not official validation. For the PDF/E series the structural observations shall include output intent and its subtype, embedded fonts and XMP presence, and the report shall note that the published PDF/E standard at the time of writing is PDF/E-1 (ISO 24517-1), the E-3 series being a tier of this series ahead of a corresponding published standard. For PDF/X the structural observations shall include the print output intent subtype, trim and bleed boxes, trapping declaration, embedded fonts and absence of encryption. A structural PASS for these tiers shall be written so that it cannot be mistaken for official validation, in the matrix and in any summary derived from it.

对 PDF/E 系列与 PDF/X，以及 9.3 之下的 PDF/R，检查仅为 结构级。报告应实质陈述：该等级无官方验证器，结果为结构 检查，不是官方验证。对 PDF/E 系列，结构观察应包括输出 意图及其子类型、字体嵌入与 XMP 存在，报告应注明截至 起草时已发布的 PDF/E 标准为 PDF/E-1（ISO 24517-1）， E-3 系列是本系列先于相应已发布标准的等级。对 PDF/X， 结构观察应包括印刷输出意图子类型、裁切框与出血框、 陷印声明、字体嵌入与无加密。这些等级的结构 PASS 应 写得不致被误认为官方验证，在矩阵中及源自它的任何 汇总中均然。

== 9.5 Legacy and conflicting declarations

A subject declaring a superseded calibre, such as PDF/A-2B where the current calibre is PDF/A-3b, shall be judged FAIL-LEGACY for the current tier and labelled with its actual declaration. The same subject may additionally be validated in its legacy flavour for information, and that result shall be reported as legacy information, never as a current pass. Where declarations conflict, such as tier metadata disagreeing between the manifest and the PDF set, each declaration shall be reported, the conflict shall be named, and the verdict shall follow the less favourable declaration until the subject is corrected. Cross-flavour negative checks, validating a legacy sample in the current flavour and a current sample in the legacy flavour, should be included in the sample set to prove the flavours are actually distinguished.

声明已被取代口径的测试对象，如现行口径为 PDF/A-3b 时 声明 PDF/A-2B，应对现行等级判定 FAIL-LEGACY 并以其实际 声明标注。同一测试对象可另以其历史 flavour 验证供参考， 该结果应报告为历史信息，绝不作为现行通过。声明冲突时， 如清单与 PDF 套之间等级元数据不一致，每一声明都应报告， 冲突应指明，判定结论在测试对象修正前应遵循较不利的 声明。跨 flavour 阴性检查——以现行 flavour 验证历史 样本、以历史 flavour 验证现行样本——宜包含在样本集中， 以证明 flavour 确被区分。

== 9.6 Claims from tier judgement

A conformance claim derived from tier judgement shall not extend beyond the tier, role, part and version actually judged. A PASS for PDF/A-3b is not a claim for PDF/A-3u, PDF/UA, PDF/R, PDF/E or PDF/X. A structural result is not an official-validation claim. A product gate pass is not a source compliance claim. Summaries, badges and release notes derived from a test report shall preserve these limits; a summary that widens the claim is a defect in the summary, to be corrected against the report.

源自等级判定的一致性声明不得超出实际判定的等级、角色、 部与版本。PDF/A-3b 的 PASS 不是 PDF/A-3u、PDF/UA、 PDF/R、PDF/E 或 PDF/X 的声明。结构结果不是官方验证 声明。产物一致性判定通过不是源文档合规性声明。源自 测试报告的汇总、徽章与发布说明应保留这些限度； 扩大声明的汇总，是汇总的缺陷，应对照报告修正。

= 10 Test report format

== 10.1 General

Every judgement procedure shall produce a test report. The report is the evidence for the verdict; a verdict communicated without its report, or with a report that omits failures, warnings or declarations, shall not support a conformance claim. The report shall be produced in a machine-readable form and should also be produced in human-readable form; where both exist they shall agree, and the machine-readable form shall prevail in case of disagreement about recorded values.

每一判定程序应产生测试报告。报告是判定结论的证据； 无报告传达的判定结论，或省略失败、警告或声明的报告， 不得支撑一致性声明。报告应以机器可读形式产生，宜同时 以人类可读形式产生；二者并存时应一致，记录值有分歧时 以机器可读形式为准。

== 10.2 Report content

A test report shall contain at least the following fields:

#table(columns: 2, inset: 5pt, stroke: 0.4pt + luma(160), fill: (x, y) => if y == 0 { rgb("#123A6D") } else if calc.odd(y) { rgb("#EEF3F8") },
  [#text(fill: white, weight: "bold")[Field 字段]],
  [#text(fill: white, weight: "bold")[Content 内容]],
  [subject],
  [role, part and version claimed; for a file, name, byte size and SHA-256 digest],
  [sampleSet],
  [sample set identification, version and manifest digest; reference, extended or reduced under 6.4],
  [instrument],
  [reference parser or implementation under test, version and digest; designated validator identity, version and flavour where run, or not-run stated],
  [variant],
  [document class and variant as identified by content],
  [checks],
  [every check item executed: name, severity, outcome and detail],
  [protocolGate],
  [gate verdict wording of 8.4, failed items named, declarations reproduced],
  [tierMatrix],
  [the seven rows of 9.2: tier, declaration found, status and check basis],
  [verdict],
  [the aggregated verdict of 4.3 and the exit status of 7.5],
  [evidence],
  [offsets, digests compared, box and page counts, sizes and ratios relied upon],
  [date],
  [date of the run and identity of the test operator],
)

测试报告应至少包含上表字段。字段缺失应显式记录为缺失 或未运行，不得以省略表示。摘要应为完整 SHA-256 值； 截断摘要不得用于判定或报告标识。

== 10.3 Human-readable form

Human-readable output should list each check item on its own line with an outcome mark distinguishing pass, fail, warning and gate outcomes, followed by the tier matrix rows, the gate verdict wording, and a final verification line naming the subject, its variant and its box count. The reference form is:

- #raw("[PASS]"), #raw("[FAIL]"), #raw("[WARN]"), #raw("[GATE-PASS]"), #raw("[GATE-FAIL]") followed by item name and detail;
- #raw("[MATRIX]") followed by tier, declaration, status and check basis;
- #raw("PROTOCOL-GATE") followed by the gate verdict wording and failed items where any;
- #raw("VERIFY PASS") or #raw("VERIFY FAIL") followed by subject, variant and box count.
人类可读输出宜逐行列出每一检查项，以结果标记区分通过、 未通过、警告与一致性判定结果，其后为等级矩阵行、一致性 判定结论措辞，以及指明测试对象、变体与盒计数的最终核验 行。参考形式如上。人类可读形式中的标记不得比机器可读 形式更乐观。

== 10.4 Acceptance summary

An acceptance run over a sample set shall report one line per sample, naming the sample, its variant, its box count where applicable, its observed gate verdict, and PASS where the observed verdict equals the expected verdict or FAIL with the mismatches named. Sealed-behaviour and negative-control cases shall be reported as their own lines. The run shall conclude with a summary line of the form #raw("ACCEPT PASS: N samples, F failure(s)"), or #raw("ACCEPT FAIL") correspondingly, where a failure is a mismatch between observed and expected, in either direction. The summary shall not be reported without the per-sample lines from which it was derived.

对样本集的验收运行应每样本报告一行，指明样本、变体、 适用时的盒计数、观察到的一致性判定结论，以及观察结论 等于预期结论时的 PASS 或指明不符的 FAIL。封存行为与 阴性对照情形应作为各自的行报告。运行应以 #raw("ACCEPT PASS: N samples, F failure(s)") 形式的汇总行 结束，或相应为 #raw("ACCEPT FAIL")，其中失败是观察与预期 之间任一方向的不符。汇总不得在无其源自的逐样本行时报告。

== 10.5 Conversion report distinguished

The conversion report (WEIF 10003-1, 3.44) accompanies a product document and states source and product sizes and ratio, selected mode and tier, parameters, gate result and dropped-item declaration. The test report judges a subject. Where a converter is the subject, its conversion reports are evidence within the test report and shall be compared against observed products under 5.3; agreement is a test item, and disagreement is a converter failure even where the product itself passes.

转换报告（WEIF 10003-1，3.44）随产物文档，陈述源与产物 体积及比例、所选模式与等级、参数、一致性判定结果与 未保留项声明。测试报告判定测试对象。转换器为测试对象 时，其转换报告是测试报告内的证据，应按 5.3 与观察到的 产物比较；一致是测试项目，不一致是转换器失败，即使 产物本身通过。

== 10.6 Retention

Test reports, sample set manifests and subject digests shall be retained for as long as the claim they support is made. A claim whose report has been discarded shall be withdrawn or retested. Reports shall not be edited after the run; corrections are new reports referencing the earlier report and stating the correction.

测试报告、样本集清单与测试对象摘要应在其支撑的声明 存续期间保留。报告已被丢弃的声明应撤回或复测。报告 运行后不得编辑；修正是引用先前报告并陈述修正的新报告。

= 11 Negative controls

== 11.1 General

A sample set without negative controls proves only that the subject accepts; it does not prove that the subject distinguishes. Every sample set supporting a claim shall contain negative controls covering the boundaries of the claim, and every negative control shall have its expected rejection recorded in the manifest before the run. A negative control that is accepted is a test failure of the subject, however well the positive samples perform.

无阴性对照的样本集只证明测试对象接受；不证明测试对象 区分。支撑声明的每一样本集应包含覆盖声明边界的阴性 对照，每一阴性对照的预期拒绝应在运行前记录于清单。 被接受的阴性对照是测试对象的测试失败，无论正样本表现 多好。

== 11.2 Required negative controls

The following negative controls shall be included in a full sample set, constructed or retained as samples, each with the expected outcome stated:

#table(columns: 3, inset: 5pt, stroke: 0.4pt + luma(160), fill: (x, y) => if y == 0 { rgb("#123A6D") } else if calc.odd(y) { rgb("#EEF3F8") },
  [#text(fill: white, weight: "bold")[Control 对照]],
  [#text(fill: white, weight: "bold")[Construction 构造]],
  [#text(fill: white, weight: "bold")[Expected outcome 预期结果]],
  [garbage input],
  [bytes that are not a UOTX or dual-set document],
  [rejection at intake, exit status 3],
  [magic without payload],
  [beacon magic present, no payload magic],
  [rejection; beacon alone is not a document],
  [magic string in content],
  [document content containing the string UOTX, no magic sequence],
  [not identified as magic; judged on actual structure],
  [literal beacon],
  [beacon magic at offset 8],
  [head-beacon warning; gate:beacon-position FAIL],
  [legacy declaration],
  [PDF/A-2B declaration under current 3b calibre],
  [FAIL-LEGACY-2B; cross-flavour validation distinguishes],
  [undeclared tier],
  [PDF set with no tier declaration],
  [gate:pdfa-3b-declaration FAIL; not passed for being PDF],
  [embedded set],
  [either set embedded in the other by embedded-file or associated-file mechanism],
  [gate:no-encrypt-no-embedded-files FAIL],
  [encrypted PDF set],
  [encryption dictionary present in the PDF set],
  [gate:no-encrypt-no-embedded-files FAIL],
  [unembedded font],
  [base font without subset tag or font file stream],
  [gate:fonts-embedded FAIL],
  [digest tamper],
  [one part byte altered after manifest recording],
  [manifest-hashes FAIL naming the part],
  [shared-resource tamper],
  [shared segment bytes altered],
  [shared-resource FAIL for that resource],
  [box outside page],
  [box rectangle exceeding its page],
  [boxes-inside-page FAIL naming the box],
  [sealed without passphrase],
  [sealed parts presented with no passphrase],
  [LOCKED report, exit status 4; no simulated success],
  [sealed wrong passphrase],
  [sealed parts presented with a wrong passphrase],
  [rejection, exit status 4; indistinguishable in outcome from tamper],
  [archive with encryption],
  [archive profile claimed with sealed parts present],
  [FAIL; archive and sealed profiles are mutually exclusive],
  [conflicting tiers],
  [text layer present with PDF/R claimed as satisfied],
  [CONFLICT-BRANCH for PDF/R; not reported compliant],
  [UOTX/X without XML],
  [#raw("branch: \"UOTX/X\"") / #raw("xmlElements: true") declared, XML element parts absent or one only],
  [format-branch and xml-element-layer FAIL; not re-read as UOTX 1.3],
  [branch declaration conflict],
  [#raw("branch: \"UOTX\"") / #raw("xmlElements: false") declared, an XML element part present (or the reverse pairing)],
  [format-branch FAIL; not re-read as the other branch],
  [silent omission],
  [converter product omitting source content without declaration],
  [converter FAIL under 5.3, even if the product file passes],
  [truncated package],
  [UOTX set package truncated within a part],
  [zip-readable or manifest-hashes FAIL; no partial pass],
)

完整样本集应包含上表阴性对照，构造或保留为样本， 每一项陈述预期结果。限于部分声明的样本集应包含覆盖 该声明边界的对照子集，并在清单中陈述省略了哪些对照 及理由。

== 11.3 Sealed behaviour as negative control

Sealed behaviour shall be tested in three cases together: no passphrase, wrong passphrase, and correct passphrase. The first two shall produce the locked outcome and the third shall unseal, and the report shall record all three. Testing only the correct passphrase proves decryption; it does not prove that locked content is reported as locked. A demonstration passphrase for a sample shall be recorded in the sample manifest as a sample passphrase and shall not be used for production documents.

封存行为应三情形一并测试：无口令、错误口令与正确口令。 前两情形应产生锁定结果，第三情形应解封，报告应记录 三者。只测试正确口令证明解密；不证明锁定内容被报告为 锁定。样本的演示口令应作为样本口令记录于样本清单， 不得用于生产文档。

== 11.4 Construction discipline

Negative controls shall be constructed by the smallest change that crosses the boundary under test, from a positive sample where possible, so that the rejection is attributable to the boundary and not to unrelated damage. The construction shall be recorded in the manifest. A control constructed by wholesale corruption proves rejection of corruption; it does not prove the boundary check, and shall not substitute for the boundary control.

阴性对照应以跨越受测边界的最小改变构造，可能时源自 正样本，使拒绝可归因于边界而非无关损坏。构造应记录于 清单。以全面损坏构造的对照证明拒绝损坏；不证明边界 检查，不得替代边界对照。

= Annex A (normative) Test item index

The check items of this part, with subject role and severity, are indexed below. An implementation claiming conformance to this part shall implement every item applicable to its role, or record the item as not claimed where 7.4 permits.

#table(columns: 4, inset: 5pt, stroke: 0.4pt + luma(160), fill: (x, y) => if y == 0 { rgb("#123A6D") } else if calc.odd(y) { rgb("#EEF3F8") },
  [#text(fill: white, weight: "bold")[Item 项目]],
  [#text(fill: white, weight: "bold")[Role 角色]],
  [#text(fill: white, weight: "bold")[Severity 级别]],
  [#text(fill: white, weight: "bold")[Clause 条款]],
  [payload-magic],
  [file, parser],
  [error],
  [8.2],
  [head-beacon],
  [file, parser],
  [warning],
  [8.2],
  [zip-readable],
  [file, parser],
  [error],
  [8.2],
  [mimetype-first-stored],
  [file, parser],
  [error],
  [8.2],
  [manifest-json],
  [file, parser],
  [error],
  [8.2],
  [manifest-hashes],
  [file, parser],
  [error],
  [8.2],
  [shared-resource],
  [file, parser],
  [error],
  [8.2],
  [ir-decode],
  [file, parser],
  [error],
  [8.2],
  [boxes-inside-page],
  [file, parser],
  [error],
  [8.2],
  [pdf-set],
  [file, parser],
  [error],
  [8.2],
  [ir-sha256-alignment],
  [file, parser],
  [error],
  [8.2],
  [sealed-parts],
  [file, parser],
  [warning],
  [8.2],
  [text-envelope],
  [file, parser],
  [error],
  [8.2],
  [format-version],
  [file, parser, converter],
  [error],
  [8.2],
  [format-branch],
  [file, parser, converter],
  [error],
  [8.2, 8.6],
  [xml-element-layer],
  [file, parser, converter],
  [error],
  [8.2],
  [zero-rasterization],
  [converter],
  [error],
  [8.2],
  [gate:pdfa-3b-declaration],
  [file, converter],
  [gate],
  [8.3],
  [gate:fonts-embedded],
  [file, converter],
  [gate],
  [8.3],
  [gate:output-intent],
  [file, converter],
  [gate],
  [8.3],
  [gate:xmp-metadata],
  [file, converter],
  [gate],
  [8.3],
  [gate:beacon-position],
  [file, converter],
  [gate],
  [8.3],
  [gate:pdf-head-binary-marker],
  [file, converter],
  [gate],
  [8.3],
  [gate:no-encrypt-no-embedded-files],
  [file, converter],
  [gate],
  [8.3],
  [tier-matrix],
  [file, converter, parser],
  [error],
  [9.2],
  [branch-judgement],
  [file, parser],
  [error],
  [9.3],
  [conversion-report-agreement],
  [converter],
  [error],
  [5.3, 10.5],
  [dropped-item-completeness],
  [converter],
  [error],
  [5.3],
  [keep-if-smaller],
  [converter],
  [error],
  [5.3],
  [trigger-rule-selection],
  [viewer],
  [error],
  [5.5],
  [local-parsing],
  [viewer],
  [error],
  [5.5],
  [negative-controls],
  [parser, converter, viewer],
  [error],
  [11.2],
)

本部的检查项及其对象角色与严重级别索引如上。声称符合 本部的实现应实现适用于其角色的每一项目，或在 7.4 允许处 将该项目记录为未声明。

= Annex B (informative) Reference acceptance run

A measured acceptance run of the reference parser over the reference sample set of 6.4, executed 2026-12-27, produced the following per-sample outcomes. Expected FAIL-LEGACY-2B verdicts observed as such count as passing tests under 3.63. The run concluded #raw("ACCEPT PASS: 17 samples, 0 failure(s)") with exit status 0, including the sealed-behaviour case (locked without passphrase, wrong passphrase rejected, demonstration passphrase unseals) and the garbage negative control (rejected, exit status 3). This annex is informative: it records one run, and conformance is judged by the normative clauses, not by resemblance to this table.

参考解析器对 6.4 参考样本集的一次实测验收运行， 于 2026-12-27 执行，逐样本结果如下。预期 FAIL-LEGACY-2B 被如此观察到，按 3.63 计为测试通过。 运行以 #raw("ACCEPT PASS: 17 samples, 0 failure(s)") 结束， 退出状态 0，包括封存行为情形（无口令锁定、错误口令 拒绝、演示口令解封）与垃圾阴性对照（拒绝，退出状态 3）。 本附录为资料性：它记录一次运行，一致性按规范性条款 判定，不按与本表的相似程度判定。

#table(columns: 5, inset: 5pt, stroke: 0.4pt + luma(160), fill: (x, y) => if y == 0 { rgb("#123A6D") } else if calc.odd(y) { rgb("#EEF3F8") },
  [#text(fill: white, weight: "bold")[Sample 样本]],
  [#text(fill: white, weight: "bold")[Variant 变体]],
  [#text(fill: white, weight: "bold")[Boxes 盒]],
  [#text(fill: white, weight: "bold")[Gate verdict 一致性判定结论]],
  [#text(fill: white, weight: "bold")[Result 结果]],
  [design-dual.uotx],
  [dual-parallel, PDF/A-2B],
  [58],
  [FAIL-LEGACY-2B],
  [PASS],
  [design-light.uotx],
  [dual-parallel, beacon at 14, PDF/A-3B, shared resources],
  [58],
  [PASS-3B],
  [PASS],
  [fusion-dual.uotx],
  [dual-parallel, PDF/A-2B],
  [28],
  [FAIL-LEGACY-2B],
  [PASS],
  [fusion-head-3b.uotx],
  [dual-parallel, beacon at 14, PDF/A-3B],
  [28],
  [PASS-3B],
  [PASS],
  [fusion-head-literal.uotx],
  [dual-parallel, literal beacon at 8, PDF/A-2B],
  [28],
  [FAIL-LEGACY-2B],
  [PASS],
  [fusion-head.uotx],
  [dual-parallel, beacon at 14, PDF/A-2B],
  [28],
  [FAIL-LEGACY-2B],
  [PASS],
  [fusion-light.uotx],
  [dual-parallel, beacon at 14, PDF/A-3B, light],
  [28],
  [PASS-3B],
  [PASS],
  [fusion.uotx],
  [single-set],
  [28],
  [N-A-single-set],
  [PASS],
  [repaired-archive.uotx],
  [single-set, archive profile],
  [28],
  [N-A-single-set],
  [PASS],
  [repaired-sealed.uotx],
  [single-set, sealed profile],
  [28],
  [N-A-single-set],
  [PASS],
  [sample.uotx],
  [single-set],
  [3],
  [N-A-single-set],
  [PASS],
  [design-light.uotx.full.txt],
  [text exact-reconstruction],
  [58],
  [PASS-3B-rebuilt],
  [PASS],
  [design-light.uotx.transparent.txt],
  [text transparent],
  [58],
  [NOT-CARRIED],
  [PASS],
  [design-light.uotx.txt],
  [text plain],
  [58],
  [NOT-CARRIED],
  [PASS],
  [fusion-light.uotx.full.txt],
  [text exact-reconstruction],
  [28],
  [PASS-3B-rebuilt],
  [PASS],
  [fusion-light.uotx.transparent.txt],
  [text transparent],
  [28],
  [NOT-CARRIED],
  [PASS],
  [fusion-light.uotx.txt],
  [text plain],
  [28],
  [NOT-CARRIED],
  [PASS],
)

= 9 WEIF 1.5 一致性修订（10031-1，现行）

新增检查：format-version-1.5（清单三字段现行编号）、 hybrid-fixed（图片坐标固定、文字不撞图、容器不越界、 单向依赖）、integrity-seal（三摘要重算、XMP 双写、 旧哈希不残留、篡改一字节预警、IR 修复重生往返）、 offset-assertion（载荷偏移、信标位置、ZIP 中央目录、 startxref 精确）、legacy-open（1.3 与 1.1 打开保存升级 1.5）。独立协议 UOTX/X 10003-5、part 12007-3、micb 12007-9 各自一致性在各协议内定义，不串主场。

= Bibliography

- WEIF 10003-1, Framework, formal edition, 2026-12-27 (conformance roles and terms).
- WEIF 10003-2, UOTX format (file structure under test).
- WEIF 10003-3, UOTP conversion protocol (gate and tier matrix under test).
- Reference parser package with acceptance script and 17-sample reference set, 2026-12-27 (instrument and samples for Annex B).
- veraPDF validation profiles for PDF/A and PDF/UA flavours (designated validator).
_End of WEIF 10003-4 formal edition._ _WEIF 10003-4 正式版完。_

#align(center)[— End of WEIF 10003-4:2026, first edition —]
