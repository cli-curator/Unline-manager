# WEIF 10003 Standard Series — First Editions
# WEIF 10003 标准系列 — 第一版

User ruling, 2026-12-27: WEIF is to be written as an international
standard in ISO style — page count unlimited, all technical content,
no filler, English normative text with Chinese annotated
translation. All four parts were issued as first editions on
2026-12-27, each as a dual-set edition (identical bytes under
`.uotx` and `.pdf` names) plus its PDF set alone, and bound together
in a circulation PDF in tribute to PDF. The format 1.3 amendment
(2026-12-27) adds the XML element layer, unifies all pre-1.3 files
as format 1.1 (designation WEIF 10003-1(1.1)), withdraws raster
reconstruction under the zero-rasterization rule, and renames the
reference application UOTP Office (formerly UOTX Office). Format
1.3, formal designation **WEIF 10003-2 (1.3)**, then took its first
branching (2026-12-27): **UOTX 1.3**, the original branch without
an XML element layer (manifest `branch: "UOTX"`,
`xmlElements: false`; absence of `uotx/document.xml` /
`uotx/PublicRes.xml` is conforming, not a defect), and **UOTX/X
1.3**, the XML branch carrying both XML element parts same-source
with the IR (manifest `branch: "UOTX/X"`, `xmlElements: true`;
declaring UOTX/X without both parts is non-conforming). Export and
conversion offer both branches as co-equal options (WEIF 10003-3,
6.7). Numbering (WEIF 10003-1, 5.1): the 10003 series is the
document series (10003-1(1.1) format 1.1; 10003-2 (1.3) format
1.3; 10003-5 UOTP/X, the UOTX/X branch) and the 12007 series is
the compression/encryption series (12007-3 `.part` split volumes;
12007-9 `.micb` encrypted packages). The dual-set edition of each part below is itself a UOTX/X
1.3 file; the combined volume is issued in both branches.
用户裁定（2026-12-27）：WEIF 按 ISO 国际标准体例撰写——
页数不限、全技术无废话、英文规范性文本加中文注译。
四部已于 2026-12-27 全部发布第一版，每部为双套版
（`.uotx` 与 `.pdf` 两名同字节）加 PDF 套单独件，
并合订为致敬 PDF 的流通合订本。格式 1.3 修订
（2026-12-27）新增 XML 元素层，1.3 之前的文件统一
标识为格式 1.1（标识 WEIF 10003-1(1.1)），依零光栅化
规则撤销光栅重建，参考应用更名 UOTP Office
（原名 UOTX Office）。格式 1.3 正式编号
**WEIF 10003-2 (1.3)**，随后第一次分支（2026-12-27）：
**UOTX 1.3** 原版分支，无 XML 元素层（清单
`branch: "UOTX"`、`xmlElements: false`；缺
`uotx/document.xml` / `uotx/PublicRes.xml` 为一致，
不是缺陷）；**UOTX/X 1.3** XML 分支，带两件与 IR
同源的 XML 元素部件（清单 `branch: "UOTX/X"`、
`xmlElements: true`；声明 UOTX/X 而缺任一部件为
不一致）。导出与转换两分支并列可选（WEIF 10003-3，
6.7）。编号体系（WEIF 10003-1，5.1）：10003 系为文档系
（10003-1(1.1) 格式 1.1；10003-2 (1.3) 格式 1.3；
10003-5 UOTP/X 即 UOTX/X 分支），12007 系为压缩加密系
（12007-3 `.part` 分片；12007-9 `.micb` 加密包）。下表每部双套版自身为 UOTX/X 1.3 文件；
合订本双分支发行。

| Part 部 | Title 标题 | Pages 页 | PDF set PDF 套 | Dual-set edition 双套版 |
|---|---|---|---|---|
| WEIF 10003-1 | Framework 框架 | 29 | `WEIF-10003-1.pdf` | `WEIF-10003-1-dual.uotx` / `.pdf` |
| WEIF 10003-2 | UOTX format UOTX 格式 | 24 | `WEIF-10003-2.pdf` | `WEIF-10003-2-dual.uotx` / `.pdf` |
| WEIF 10003-3 | UOTP conversion protocol UOTP 转换协议 | 30 | `WEIF-10003-3.pdf` | `WEIF-10003-3-dual.uotx` / `.pdf` |
| WEIF 10003-4 | Conformance testing 一致性测试 | 25 | `WEIF-10003-4.pdf` | `WEIF-10003-4-dual.uotx` / `.pdf` |
| Circulation 流通合订本 | Parts 1–4 in one volume 四部合一 | 111 | `WEIF-10003-circulation.pdf` | — （普通 PDF，非双套文档，不属任一分支） |
| Combined dual-set 双套合订本 (UOTX/X 1.3, UOTP/X WEIF 10003-5) | Parts 1–4, one dual-set document 四部单一双套 | 111 | `WEIF-10003-combined.pdf` | `WEIF-10003-combined-UOTXX-dual.uotx` / `.pdf` (= retained name `WEIF-10003-combined-dual.uotx` / `.pdf`, identical bytes 同字节) |
| Combined dual-set 双套合订本 (UOTX 1.3, WEIF 10003-2 (1.3)) | Same volume, no XML element layer 同卷无 XML 元素层 | 111 | (same PDF set 同一 PDF 套） | `WEIF-10003-combined-UOTX-dual.uotx` / `.pdf` |

The dual-set edition of each part is its authoritative publication.
The circulation volume contains the PDF set of each part only (no
UOTX set), preceded by a 3-page front matter (cover, contents of the
volume, circulation note — tribute to PDF); printed page numbers are
retained per part and declared in the front matter and in the PDF
page labels. Every file above passes veraPDF PDF/A-3b; sizes,
SHA-256 digests and gate results are registered in
`PUBLICATION.md`.
每部的双套版为其权威出版物。流通合订本只含各部 PDF 套
（无 UOTX 套），前置 3 页（合订封面、本卷目录、流通说明
——致敬 PDF）；印刷页码按部保留，并在前置页与 PDF 页标签中
申报。上表每件均通过 veraPDF PDF/A-3b；体积、SHA-256 摘要
与闸结果登记于 `PUBLICATION.md`。

Sources 源稿： `terms.md` (Clause 3 terms, 66 terms, EN/ZH),
`WEIF-10003-1-framework.md`, `WEIF-10003-2-format.md`,
`WEIF-10003-3-uotp-conversion.md`, `WEIF-10003-4-conformance.md`;
Typst typesetting sources `WEIF-10003-N.typ` built by
`build_standard.py` / `build_standard2.py` / `build_standard3.py` /
`build_standard_4.py`; circulation front matter
`WEIF-10003-circulation-front.typ` bound by `build_circulation.py`
(`--check` re-runs the veraPDF PDF/A-3b gate).
源稿：`terms.md`（第 3 章术语 66 条，中英）、四部 MD 源稿；
Typst 排版源 `WEIF-10003-N.typ`，由各 `build_standard*.py`
构建；流通合订前置页 `WEIF-10003-circulation-front.typ`，
由 `build_circulation.py` 合订（`--check` 复跑 veraPDF
PDF/A-3b 闸）。

Conventions: English normative, Chinese annotated translation;
shall/should/may = 应/宜/可； notes and examples informative;
measured data in informative annexes only; colloquial family terms
（粘合剂/瘦身/协议闸/修复剂 etc.) appear only as informative
aliases in `terms.md`, never in normative clauses.
约定：英文规范、中文注译；shall/should/may 对应应/宜/可；
注释与示例为资料性；实测数据只进资料性附录；家族口语词
（粘合剂/瘦身/协议闸/修复剂等）只以资料性别名出现在
`terms.md`，不进规范性条款。
