# WEIF 10003-1 标准出版物交付说明

MD 为源稿，交付物为标准自身格式双套文件（同字节两名）：

- `WEIF-10003-1-dual.uotx` / `WEIF-10003-1-dual.pdf` — 574,988 B，
  sha256 `27d4f249e95c7b047a2048e46e9434565340943fa1b82487a6a1e83f99bddb93`
- `WEIF-10003-1.pdf` — PDF 套单独件，544,093 B，21 页 A4
- `WEIF-10003-1.typ` — Typst 排版源（由 `build_standard.py` 自 MD 生成）
- 源稿：`terms.md`、`WEIF-10003-1-framework.md`（降为源稿，不作交付）

排版：Typst 0.15.1（不走 CSS），A4，封面中英标题+工作草案标识、
目录、条款编号层级、页眉页脚页码、术语索引表（55 条）+术语条目、
附录 A/B 资料性标识，中英注译（英文规范、中文注译）。

闸结果：veraPDF PDF/A-3b 对 PDF 套与双套件均 PASS
（isCompliant=true）；双套同字节 cmp 一致；PDF 套前缀逐字节
不变（原字节保留贴 UOTX 套，增 30,895 B，含 768 个 IR 行盒子，
pdftotext -bbox 粗粒度生成已在 manifest 申报）；信标缺席
（原字节保留模式）已在 manifest 申报，只载荷魔数识别；
共享尾巴 startxref 位于 ZIP EOCD comment。

## 字体体系（2026-12-27 GB/ISO 惯例调整，标志 B+C 定稿未动）

| 用途 | GB/ISO 惯例 | 本地实际字体（替代申报） |
|---|---|---|
| 英文标题/条款编号 | ISO 32000-2 实际为 Cambria 类衬线粗体 | Noto Serif Bold（本地粗壮衬线替代；本地无 Caladea/Cambria，申报） |
| 英文正文 | ISO 32000-2 实际为 Cambria 类衬线 | Noto Serif（同上替代，申报） |
| 中文标题/条款编号 | GB 黑体 | Noto Sans CJK SC Bold（本地黑体替代） |
| 中文正文 | GB 宋体/仿宋 | Noto Serif CJK SC（本地宋体替代；本地无仿宋，未下载非官方字体） |
| 代码/标识符 | Courier 类等宽 | Liberation Mono Bold（Courier 度量兼容） |

## 字体内嵌与双向字体库（2026-12-27）

UOTX 套新增 `fonts/` 部件：PDF 套所用字体全部子集化为
woff2 随文件走（Noto Serif 六款含封面窄体、Liberation Mono、
Noto Sans/Serif CJK SC），许可文本同行。关系类型
`https://weif.example/font` 在 `_rels/.rels` 与
`uotx/_rels/document.fb.rels` 双处声明；manifest 登记字族、
样式、PostScript 名称、子集范围（latin / zh-headings /
full）、覆盖字符数与覆盖范围、哈希。双向角色：UOTX 套预览
呈现 + PDF 套字体库（PDF 处理器缺字体或编辑需子集外字形时，
按 PostScript 名称或字族+样式自 rels 字体部件补齐，不下载
字体；登记覆盖以外不假定）。仿宋等字体同法内嵌。条款草案
见框架部 8.4。字体许可：Liberation 与 Noto（含 CJK）均为 SIL
Open Font License 1.1，可内嵌与再分发。

本批重出：双套 998,271 B（sha256
`f13c8175b93b3a96618aee0dd31f477bac9260c896febd0dc5c811ad0e0e18f9`），
PDF 套 653,605 B 前缀逐字节不变，UOTX 套 344,666 B（含
document.fb 902 盒子/21 页与字体子集约 232 KB 压缩后）。
veraPDF PDF/A-3b PDF 套与双套均 PASS；解析器结构项全 PASS
（载荷魔数、18 部件、IR 解码、双套并列），协议闸三项
FAIL 为原字节保留模式既有申报（信标缺席、XMP irSha 对齐、
文件头二进制标记），非字体内嵌引入。

## 英文衬线调整（2026-12-27，据 ISO 32000-2 正文截图）

英文标题/条款编号/封面/目录/表格/页眉页脚全部改衬线粗体、
正文衬线，贴近 ISO 实际 Cambria 类；本地无 Caladea/Cambria，
以 Noto Serif 替代并申报。中文保持 GB 黑体标题、宋体正文，
图标未动。重排 22 页，PDF 套 648,910 B，双套同字节
1,013,944 B，sha256
`16f282a2933179ea2c55671332cca18196fae526da298534278a3e1dcae1a9b8`，
cmp 一致；veraPDF PDF/A-3b PDF 套与双套均 PASS；字体部件
同步更新为 Noto Serif 六款子集（manifest/rels 登记一致）。

## 国际标准正式版（第一版，2026-12-27）

正式化收尾完成，取代上文工作草案各批记录（历史保留）：
封面 B+C 定稿标志 + INTERNATIONAL STANDARD / 国际标准 +
First edition 第一版标识，页眉、元数据、清单 document/edition/
series 字段同步正式版，四部系列（-1 框架 / -2 UOTX 格式 /
-3 UOTP 转换协议 / -4 一致性测试）在前言表、第 2 章规范性
引用、5.1 版次标识、封面与清单中完整引用；术语 55→66 条
（3.56–3.66 新增转换模式、文档类别、内嵌字体、字体部件、
字体子集、字符覆盖、字体库、一致性测试、判定结论、测试报告、
测试用例，不重编号，与 -2/-3/-4 及 8.4 对齐）；8.4 字体内嵌
扩为 8.4.1–8.4.6（总则、关系与清单登记字段表、子集与覆盖、
双向字体库、许可、缺字回退）；新增 6.7 核验（引 -4 测试报告）。
全文及 PDF 文本层无草案/未发布字样。

本版产物：26 页 A4，PDF 套 746,531 B（sha256
`4d075994dc294118076b4594c96cfe8cfd4508faba0dbe7736851be9a8102c36`），
双套同字节 1,121,521 B（sha256
`1dc20d0d9d42ef3e08b3428d7ea4103098397ad146d543b1b58b11750e25b67f`，
cmp 一致，PDF 前缀逐字节不变，UOTX 套增 374,990 B，20 部件，
IR 1,223 盒子，字体子集 10 款 woff2 + 许可 3 件随行）。
veraPDF PDF/A-3b：PDF 套与双套均 PASS（isCompliant=true）。
信标缺席（原字节保留模式）仍在清单申报。

## 四部正式版登记（第一版，2026-12-27）

四部同日发布第一版。每部双套版（`.uotx`/`.pdf` 两名同字节，
cmp 一致）为权威出版物，PDF 套单独件并行；下表体积与摘要为
发布字节实测，veraPDF PDF/A-3b 九件（含流通合订本）于
2026-12-27 合订时复测全 PASS（isCompliant=true）。

| 部 | 页 | PDF 套 | 双套版（同字节两名） |
|---|---|---|---|
| WEIF 10003-1 框架 | 26 | `WEIF-10003-1.pdf` 746,531 B，sha256 `4d075994dc294118076b4594c96cfe8cfd4508faba0dbe7736851be9a8102c36` | 1,121,521 B，sha256 `1dc20d0d9d42ef3e08b3428d7ea4103098397ad146d543b1b58b11750e25b67f` |
| WEIF 10003-2 UOTX 格式 | 22 | `WEIF-10003-2.pdf` 614,142 B，sha256 `5b96ff2055fa5813001434c808faf51061ddcf99c5821c4beba65cf6aad68389` | 990,740 B，sha256 `6e78565879e37a97dffbac87c5b0237d249b5e42b01be6f2def62ef8b916c4ea` |
| WEIF 10003-3 UOTP 转换协议 | 28 | `WEIF-10003-3.pdf` 743,734 B，sha256 `a01803bef17091c2ac7d055b9a314c0186155a855c6207a367049a0d951bf53c` | 1,170,936 B，sha256 `7ee248ff6fcce84dca8dc3edcc152924c6b6ccfcce4628b1649112ef12b9b489` |
| WEIF 10003-4 一致性测试 | 24 | `WEIF-10003-4.pdf` 647,216 B，sha256 `04e9a49e51a0fbfaa8f66ea08ef9fd01b03d9a8d6eaf4f67e4e1dc0e3de7717a` | 984,846 B，sha256 `d19add1c244e9a53bca3418ecc99f96f111ef74189a280d3c934ef1a9152f031` |

## 流通合订本（致敬 PDF，2026-12-27）

`WEIF-10003-circulation.pdf` — 四部合一流通 PDF，103 页 A4
（前置 3 页 + 26 + 22 + 28 + 24），2,143,242 B，sha256
`16d49966e414c6a65a7ebda6750b6423e32dcca2ba97a94528865ec7bc1c0848`。
前置页（`WEIF-10003-circulation-front.typ`，Typst PDF/A-3b）：
合订封面（B+C 定稿标志 + 四部题名 + 致敬 PDF 语）、本卷目录
（四部卷内页 4–29 / 30–51 / 52–79 / 80–103 与页码申报）、
流通说明——致敬 PDF（本文件性质、权威版关系、PDF/A-3b 与
ISO 32000-2/ISO 19005-3 根基、非 ISO 发布声明、检验登记
指向本文件）。合订只收各部 PDF 套原页，无 UOTX 套、无载荷、
无嵌入文件，为普通 PDF 文档、非双套文档，不得以双套名义
呈现；规范性文本零改动，出入以各部双套版为准。

书签：前置页 + 四部共 5 条顶层（默认收起），每部原条款大纲
嵌套其下（119 / 80 / 94 / 81 条，全卷 381 条），落点按卷内页
重映射实测无误；各部目录页内链 360 条全部解析到卷内目标页。
页码：印刷页码按部保留（每部封面、目录、页序原样，页脚随部
重起），前置页明文申报，PDF 页标签同申报（前置罗马数字、
各部 `1-`/`2-`/`3-`/`4-` 前缀）；引用以部与条款号为准。
元数据：Info 与 XMP 同步（题名中英、作者、主题、关键词、
Creator/Producer、日期、页数 103、dc:language en/zh），
pdfaid part 3 / conformance B，DisplayDocTitle +
PageMode=UseOutlines。

闸结果：veraPDF PDF/A-3b PASS（与四部八件同批复测 9/9 PASS）；
qpdf --check 无语法/流错误；字体全内嵌（fonts_not_embedded
为空）；输出意图与 XMP 齐全。合并破坏点与修复申报：qpdf
默认重写使 stream/endstream 换行不合 ISO 19005-3 6.1.7.1、
veraPDF 全流 FAIL，加 `--newline-before-endstream` 后 PASS
（构建脚本 `build_circulation.py` 固化此开关，`--check` 复跑
闸）。标记结构申报：四部标记结构无法以页拷贝合并，合订本
移除 StructTreeRoot/MarkInfo 及页面/注释 StructParent 键，
为未标记 PDF/A-3b（非 PDF/UA），各部双套版保留标记。
体积闸：合订本 2,143,242 B，小于四部 PDF 套合计
2,751,623 B（约 78%），qpdf 对象去重（四部共享字体子集等）
抵消前置 3 页增量，未做降画质或重压缩处理。

## 双套重贴完整（2026-12-27，用户定「全都齐」）

四部双套由原字节保留模式重贴为完整双套（`reattach_complete.py`，
IR/字体/部件字节未动）：头部信标 @14（PDF 魔数+二进制标记后）、
XMP 注入 `uotx:irSha256`（= document.fb 的 SHA-256，pdfaExtension
模式合并进既有 schemas Bag）、manifest `irSha256` 与 XMP、实测
三方对齐，manifest 新增 `sha256` 部件哈希表（19 件全核，唯
manifest 自身自引用除外，已在 hashNote 申报），mode 改
`dual-complete`。PDF 套单独件同步为新前缀。重跑各部 build 脚本
后须再跑 `reattach_complete.py` 才完整。

| 部 | PDF 套 | 双套（同字节两名） | irSha256 |
|---|---|---|---|
| -1 框架 | 747,275 B | 1,122,875 B，sha256 `71873a76c7b96f8341fd21a3ba24aba5cd4708415f79374041feaae805d5500c` | `520ea2ad…8d19` |
| -2 格式 | 614,886 B | 992,094 B，sha256 `1c14bf39f087cc88f8cc07ea7edbf628858a67cff2aa0a7a0e15d67e2756cc4d` | `a3ce2337…0e6` |
| -3 转换 | 744,478 B | 1,172,289 B，sha256 `13cc961caab225467dfa1517cf4a2de1faecb0263be5ca59a73be3fba7b03cf5` | `112a8449…edd2` |
| -4 测试 | 647,960 B | 986,203 B，sha256 `a720e2a3c226ff534ecdd87c2f28b2d422e163baea4d2994256cfc31f2c610f4` | `0b71bc81…4c04` |

验证（2026-12-27 实测）：解析器 verify 四部全 PASS
（PROTOCOL-GATE PASS-3B，信标 @14、manifest 19 件哈希、
IR 哈希对齐）；veraPDF（pdfa check）PDF 套+双套八件
PDF/A-3b 全 PASS；qpdf --check 四部零警告；双套 cmp 一致。
流通合订本未重贴（普通 PDF，非双套，申报不变）。

## 格式 1.3 修订（2026-12-27，用户定）

四部纳入格式 1.3 修订并重建、双套重贴完整
（`build_standard*.py` 后跑 `reattach_complete.py`，构建脚本
已固化 XML 元素层生成与 1.3 清单声明）：

- **格式版本**：旧版统一称 **1.1**（XML 元素层出现前的一切
  文件，清单无 `formatVersion` 即 1.1）；现行 **1.3** 新增
  XML 元素层，不标识 1.2；魔数不变（-1 部 5.1）。
- **XML 元素**：`uotx/document.xml` + `uotx/PublicRes.xml`
  （OFD 式 ZIP+XML 元素、XPS 固定坐标底、TextObject/
  ImageObject、Boundary 毫米、与 IR 同源、rels 与内容类型
  登记、清单 `formatVersion:"1.3"`/`xmlElements`/
  `xmlReference`/`xmlPublicRes`，-2 部 7.9）。四部双套自身
  即 1.3 文件：22 部件，XML 页数与 TextObject 数与 IR
  页数/盒数逐部相等（27/1289、24/1253、29/1410、24/1141）。
- **零光栅**：光栅重建模式与光栅路线撤销，转换只改容器
  结构、源性质不变（文字仍文字、表格设计仍结构、源光栅
  仍光栅）；R 等级仅源已纯光栅可生成；光栅类别只管既有
  光栅图像重编码；300 ppi 仅显示切片（-1 部 7.5、-3 部
  第 6/7 章、8.6）。附录 A 光栅实测标历史数据。
- **更名**：参考应用 UOTX Office 更名 **UOTP Office**
  （-1 部 5.4），清单 `referenceApplication` 同步。
- **一致性**：-4 部新增 format-version / xml-element-layer /
  zero-rasterization 检查项（8.2、8.6、附录 A）。

| 部 | 页 | PDF 套 | 双套（同字节两名，格式 1.3） |
|---|---|---|---|
| -1 框架 | 27 | 775,379 B | 1,212,221 B，sha256 `04200933debda8cd6ef5ba9b78f63328f9acaf09849856ad7b0f1ba358b5f943` |
| -2 格式 | 24 | 652,486 B | 1,093,791 B，sha256 `e0f4469e92cc6244c5841a5335df5ec40be0839a67d1e7f56303064810d9f8a9` |
| -3 转换 | 29 | 756,913 B | 1,255,461 B，sha256 `b2094dc0648f391d0e5b172d7ae161a16aa699e850dd10d98b5b78fe709d0058` |
| -4 测试 | 24 | 662,222 B | 1,052,708 B，sha256 `b3cfcdf4793ecfe1516bedf3cc898c18377d741f0a8d4cd413439895981e35da` |

四部合计 104 页。流通合订本同步重建：107 页（前置 3 +
27 + 24 + 29 + 24，卷内页段已更新），2,198,840 B，sha256
`4ae15bd89e6d01fb23ed40b457a179bc6b0dad720935f064f609de629182d80c`，
普通 PDF 非双套申报不变。

验证（2026-12-27 实测）：双套 cmp 同字节、信标 @14、
清单 formatVersion 1.3 与 XML 部件哈希全核、XML 格式良好
且页/盒同源；veraPDF（pdfa check -f 3b）PDF 套四件 +
双套四件（以 .pdf 名）+ 流通合订本 9/9 PASS；qpdf
--check 四部双套零警告。申报：-3 部附录 A 历史光栅实测
保留并标历史；术语 66 条未增（新词在各部条款内定义/
引用）；真机以 UOTP Office 打开四部双套复检待用户。

## 双套合订本（2026-12-27，用户定「四部合并一个」）

`WEIF-10003-combined-dual.uotx` / `WEIF-10003-combined-dual.pdf`
两名同字节：3,387,288 B，sha256
`5ad5c7e12ea7c205a41c53f682a8e3379240af124992fd81cbe20daeca448877`。
107 页（合订前置 3 + 27 + 24 + 29 + 24，卷内页段 4–30 /
31–54 / 55–83 / 84–107），格式 1.3 单一双套文档：PDF 套
2,212,798 B（`WEIF-10003-combined.pdf` 单独件并行，sha256
`e5879db7531414578ce3bb59e39ebb8660080081fc9ebc0896d56dfcf5a700ec`）
在前，UOTX 套并列其旁（22 部件：同源 IR 107 页 / 5,216 盒
——前置 123 + 四部 1289/1253/1410/1141 与各部双套盒数逐部
相等——、XML 元素层 document.xml/PublicRes.xml、内嵌字体
子集覆盖全卷字符集、rels 与清单 formatVersion 1.3 及 21 件
部件哈希）。前置页为双套合订版（`WEIF-10003-combined-front.typ`，
明文申报本文件为双套文档、各部权威版仍为其双套版、规范性
文本零改动）；流通合订本 `WEIF-10003-circulation.pdf` 仍为
普通 PDF 非双套，申报不变。构建 `build_combined_dual.py`
（流通合订管线 + 无损 flate 重压缩——第 3 部压缩流含随机
`/AF` 字节序列会被字节扫描闸误读为 /AF 键，已发布第 3 部
双套同中此误报，重压缩不改内容——+ 信标 @14 与 XMP
irSha256 注入 + IR/XML/字体同源生成）。

验证（2026-12-27 实测）：双套 cmp 同字节、信标 @14、清单
1.3 与 21 件哈希全核、XML 107 页 / 5,216 TextObject 与 IR
同源、解析器 verify PROTOCOL-GATE PASS-3B、veraPDF
PDF/A-3b 双套与 PDF 套单独件均 PASS、qpdf --check 零警告。
申报：合订本未标记（非 PDF/UA，同流通本）；真机以 UOTP
Office 打开复检待用户；未发布未开源。

## UOTX/X 第一次分支（2026-12-27，用户定）

格式 1.3 正式编号 **WEIF 10003-2 (1.3)**，第一次分支为两条
并列分支：**UOTX 1.3**（原版，无 XML 元素层；清单
`branch: "UOTX"`、`xmlElements: false`，缺
`uotx/document.xml`/`uotx/PublicRes.xml` 为一致、不是缺陷）
与 **UOTX/X 1.3**（XML 版，带两件同源 XML 元素部件；清单
`branch: "UOTX/X"`、`xmlElements: true`，声明 UOTX/X 而缺
任一部件为不一致）。旧版统一格式 1.1，标识
WEIF 10003-1(1.1)。声明与实际部件不符不得改读另一分支；
分支前产生的 1.3 文件缺 `branch` 时按 `xmlElements` 与实际
部件读出归支。条款落点：-1 部 5.1/5.2（分支定义与清单
声明表）、-2 部 5.2 表 1/5.6/5.7/7.9/附录 B、-3 部 6.1/6.4/
新增 6.7（导出/转换两分支并列可选、逐文档逐批量、报告
记录所选与实际、互转规则）/12.2 报告分支字段、-4 部
8.2（format-version 改判 + 新增 format-branch 检查项）/8.6/
6.2 样本覆盖/11.2 阴性对照两条/附录 A。封面与清单
`weif: "10003-2 (1.3)"` 同步标注，流通/合订说明同步。

四部双套自身为 UOTX/X 1.3（22 部件，XML 页数/TextObject
数与 IR 页数/盒数逐部相等），重建后页数 28/24/29/25
（合计 106 页）；流通合订本 109 页（前置 3 + 28 + 24 + 29
+ 25，卷内页段 4–31/32–55/56–84/85–109），普通 PDF
非双套、不属任一分支，申报不变。

| 部 | 页 | PDF 套 | 双套（同字节两名，UOTX/X 1.3） |
|---|---|---|---|
| -1 框架 | 28 | 797,553 B，sha256 `925fb016c94161c256c76a3e0b57ba394f858d3b46bb38ad04f163462681cddb` | 1,243,889 B，sha256 `ed3a90d24f4426d99d5a2109b27dad58af3d3eb9ec945eed9a8aa42d6b606d45` |
| -2 格式 | 24 | 664,989 B，sha256 `0b7e17bd9ead8e29820d9519b220d0f55611390f0c29a5b63dbb8bc352903b41` | 1,112,035 B，sha256 `3aa907711c9ad24c1201743265868ad7d081f3b26702b70893a657303d1a9f6a` |
| -3 转换 | 29 | 783,528 B，sha256 `f0a1d7423e5afd3813e9f89d7ee46aa20e484db70d3b58948ba597a98043f809` | 1,291,873 B，sha256 `4a322966989f654f3f7913db72911c20cfabdb65a393cd3f664650f809d7026b` |
| -4 测试 | 25 | 672,850 B，sha256 `95999bb45bc1e5c8e7ba8a1069bb734d4d43ff104eaa6806fd048fcfcff1dd3c` | 1,069,517 B，sha256 `2949073229588092051c7358f0d8b8ce78dc4fbb4a210607e297c1fb93155443` |
| 流通合订本 | 109 | 2,244,829 B，sha256 `653e6359e8401810220a9c7b594495d1977d56c5564628e6544b2aca68cbad2e` | — |

双套合订本同源双分支发行（109 页，IR 5,440 盒，PDF 套
2,259,248 B、sha256
`fc52fab8b61d5ad828cacbcacb4a4f8f75c9ddec3c158feec486819b35aaba47`，
两分支逐字节相同；IR/字体部件亦相同，差异仅 XML 元素层
两件、其 rels 条目与清单分支声明）：

- UOTX/X 1.3：`WEIF-10003-combined-UOTXX-dual.uotx`/`.pdf`
  （与保留名 `WEIF-10003-combined-dual.uotx`/`.pdf` 同字节），
  22 部件，3,461,276 B，sha256
  `f2bbd4237fdca3759f67308a9a141e3ae9a7f5f50084ed10dfb885e257248a05`。
- UOTX 1.3：`WEIF-10003-combined-UOTX-dual.uotx`/`.pdf`，
  20 部件（无 XML 层），3,240,124 B，sha256
  `7ad91d359883bd687ab6e452fb1deafe5fb87f1508ca882e17f5560774dea62b`。
- PDF 套单独件 `WEIF-10003-combined.pdf` 并行（同上 PDF 套
  字节），供内置阅读、无需下载。

验证（2026-12-27 实测）：双套同字节名对 cmp 一致；信标
@14；清单 `weif`/`formatVersion`/`branch`/`xmlElements`
与实际部件逐件相符，部件哈希表全核（manifest 自身自引用
除外，hashNote 申报）；UOTX/X 件 XML 格式良好、页数与
TextObject 数与 IR 同源（四部 28/1351、24/1309、29/1467、
25/1186，合订 109/5440），UOTX 合订件确认无 XML 部件；
两分支合订差异范围实测仅 document.xml/PublicRes.xml、
`_rels/.rels` 与清单（branch/edition/sha256/xmlElements/
xmlReference/xmlPublicRes）；veraPDF（pdfa check -f 3b）
13 件全 PASS（四部 PDF 套+双套、流通合订、合订 PDF 套+
两分支双套）；qpdf --check 13 件零警告。解析器
（bin/uotx-linux-amd64 verify）六件双套结构解析通过
（信标、双套区间、部件清单、document.fb 标题），随后因
标准双套不带 `engine/core.wasm` 部件在 wazero 实例化处
退出 1——既有行为、两分支相同，非本次分支引入，如实
申报；其魔数标签仍写 WEIF 10003-1(1.1)（魔数不变，
分支由清单定）。申报：真机以 UOTP Office 打开两分支
合订本与四部双套复检待用户；未发布未开源；Office 内置
两版本协议与 PDF 由 Office 侧取本目录文件，本次未动
Office APK。

## 编号体系统一（2026-12-27，用户定；取代上节体积/摘要数字）

双系列编号：**10003 系 = 文档系**（前缀 10），**12007 系 =
压缩加密系**（前缀 12）。10003-1(1.1) 旧格式 1.1；
10003-2 (1.3) 格式 1.3 两分支（UOTX 1.3 分支携带此编号）；
**10003-5 = UOTP/X**（即 UOTX/X 1.3 分支，清单 `branch`
值仍 `"UOTX/X"`，新增 `branchDesignation: "10003-5"`，
UOTX 分支为 `"10003-2 (1.3)"`）；**12007-3 = `.part` 分片**；
**12007-9 = `.micb` 加密包**。编号体系表入 -1 部 5.1
（中英），-2 部附录 B、-3 部 6.7、-4 部 8.6 同步引用；
四部封面标注 WEIF 10003-5 (UOTP/X)，流通/合订封面与
说明标注 10003-2 (1.3)/10003-5 及双系列。`.part`/`.micb`
仅登记编号、不在本系列重新定义。

因此全部文件重建，页数 29/24/30/25（合计 108），流通与
双套合订 111 页（前置 3 + 29 + 24 + 30 + 25，卷内页段
4–32/33–56/57–86/87–111）。**Office 内置的协议两版本与
PDF 须以本节新字节再同步内置**（上节字节已被取代）。

| 件 | 页 | 字节 | sha256 |
|---|---|---|---|
| -1 双套 UOTX/X（PDF 套 814,873 B） | 29 | 1,266,352 | `189e7d73e16accbf5d329d9a3444f32b7412fa59887096daefea191c1b5e0cd1` |
| -2 双套 UOTX/X（PDF 套 666,580 B） | 24 | 1,114,499 | `1492b9ad1da692057a91079dc036686a4d8003b44df413f2e2262586204f6037` |
| -3 双套 UOTX/X（PDF 套 786,992 B） | 30 | 1,295,527 | `f574514aa24a17575a830e35acd2bc5d44353b77a6309f9a86ad2420e8851413` |
| -4 双套 UOTX/X（PDF 套 675,325 B） | 25 | 1,072,835 | `57ca963899aa1579c065cfebe6b8534fc1669d37cbdda840e92412855436f55f` |
| 流通合订本（普通 PDF） | 111 | 2,259,802 | `24d774ed44fd455d85f7f1ec34a422617220a0403d3ba5c5cf94cd1ea565fda5` |
| 合订双套 UOTX/X=UOTP/X 10003-5（`combined-UOTXX-dual` = 保留名 `combined-dual`，22 部件） | 111 | 3,482,572 | `234c0da1d1e44cb9da901373f5de70060febac872efd8cc848abe679b8f1e621` |
| 合订双套 UOTX 10003-2 (1.3)（`combined-UOTX-dual`，20 部件无 XML） | 111 | 3,259,014 | `a6a0dc4c1a0d5fba05df572872543c19a8d67de9a60c59ba91d133b31fe95c78` |
| 合订 PDF 套单独件 `combined.pdf`（两分支同字节） | 111 | 2,273,188 | `6c84e434d00520925d7a9403bb171715a9d64763ccd60467923051e2847c2ece` |

验证（2026-12-27 实测）：清单 `weif`/`branch`/
`branchDesignation`/`xmlElements` 与实际部件相符，部件
哈希全核；XML 同源（四部 29/1396、24/1321、30/1467、
25/1191，合订 111/5504）；两分支合订差异仅 XML 两件、
`_rels/.rels` 与清单分支字段，PDF 套逐字节相同；
veraPDF PDF/A-3b 13 件全 PASS；qpdf --check 13 件零警告；
解析器结构解析通过、wazero 引擎部件缺席退出 1（既有，
同上节申报）。真机待验，未发布。

## WEIF 1.5 修订（10031-1，现行，2026-12-27）

编号沿革：10003-1=1.1、10003-2=1.3 主场、10003-5=UOTX/X
旧编号、10031-3=UOTX/X 现行、10031-1=WEIF 1.5 现行主场；
part=12007-3、micb=12007-9 不变。四部页数 29/25/31/25，
合订/流通 113 页。混合固定式、图片坐标固定不可拖拽、双套
哈希覆盖改写、WebView 独立按钮命令、Rust/Wasm Typst 芯
接口入标准。独立协议三份在 independent/：UOTX/X 10031-3、
part 12007-3、micb 12007-9，各双套+流通 PDF，veraPDF 3b PASS。
