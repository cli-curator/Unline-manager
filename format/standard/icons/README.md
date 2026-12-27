# UOTX / WEIF 图标方案（待选，未定稿）

三方向 × 两版（蓝绿 Frutiger Aero 渐变版 / 黑白灰版），SVG 矢量源 + 512px PNG 预览。
拼图对比：`icon-concepts-collage.png`（含 64/32/16px 实际尺寸与 16px×8 放大）。

| 方向 | 文件 | 概念 |
|---|---|---|
| 一 双套并列 Parallel arrangement | `a-parallel-colour.svg` / `a-parallel-mono.svg` | 两片薄层（蓝=PDF 套、绿=UOTX 套）并列，中央三道绑定连接件加铆点，即 binding mechanism；左片文本行、右片 IR 盒子区分两套内容 |
| 二 魔数信标 Magic beacon | `b-beacon-colour.svg` / `b-beacon-mono.svg` | 文件页加折角，页眉带中央菱形信标标记（魔数信标），页身 UOTX 字标加正文行与 IR 盒子；最接近文件类型图标惯例 |
| 三 坐标盒子 Fixed-coordinate boxes | `c-coordinate-colour.svg` / `c-coordinate-mono.svg` | 固定坐标网格加原点坐标轴，三只盒子落在固定坐标、左上角锚点标记，即 XPS 固定坐标 IR boxes |

小尺寸：16px 下三方向分别靠蓝绿双色块、文件页轮廓加页眉带、网格框加双色盒辨认，拼图右侧有实测。
重建：`python3 build_icons.py`（SVG 生成后经 Typst 渲染 PNG 并拼图）。
等选定方向再定稿细化（字标转曲、尺寸档位、深色底版本等）。

## WEIF 组织标志方案（org- 前缀，2026-12-27）

标准组织 logo，非文件图标：粗壮 WEIF 字标 + 简洁几何符号，深蓝双色 / 黑白单色，白底横排锁定，下带全称 WebAssembly Engine Interface Framework 小字。只方案未定稿。

- 方案一 双套并列 `org-a-parallel-{colour,mono}.svg/.png`：深蓝/蓝绿两片并列，三道绑定连接件跨接缝。
- 方案二 绑定菱形 `org-b-diamond-{colour,mono}.svg/.png`：菱形框 + 纵脊 + 中央信标菱形。
- 方案三 坐标框架 `org-c-coordinate-{colour,mono}.svg/.png`：固定坐标网格框 + 定位盒子 + 原点锚点。
- 拼图 `org-logo-concepts-collage.png`；重建脚本 `build_org_logos.py`（SVG 生成，Typst 渲染 PNG）。
- 定稿待办：字标转曲、最小尺寸与留白规范、深色底反白版。

## org2 修订（2026-12-27 用户反馈）
- 绑定菱形弃用（太像 IEEE）、坐标框架弃用（太复杂）。
- 方案一双套并列去掉中间三道绑定连接件，只留两片并列 + WEIF 字标 + 全称小字。
- 变体一 `org2-a-equal-*` 两片等高齐平；变体二 `org2-b-offset-*` 两片错位；各双色/黑白单色，SVG+PNG。
- 拼图 `org2-logo-revision-collage.png`，重建脚本 `build_org2_logos.py`。待选定，未定稿。

## org3 用户原稿简单版（2026-12-27）
用户原稿三片方块斜向错位（深蓝实心/浅蓝实心/天蓝描边）+ WEIF 字标横贯切断。
简单版保留构图：变体一三片同尺寸等步距对齐网格，变体二收敛两片（深蓝实心+天蓝描边）。
双色+黑白单色，拼图 org3-logo-simplified-collage.png。只复刻简化，未定稿待选。

## org4 融合版 + 国际球（2026-12-27）
融合 org2 两片并列克制 + org3/原稿字标横贯切断。A 横贯锁定、B 居中徽记、C 轨道环绕两片、D 纬线弧半球（无经线，不模仿 ISO 经纬球）。每方案双色+黑白 SVG/PNG，拼图 org4-logo-fusion-globe-collage.png。未定稿待选。

## org5 轨道版修订（2026-12-27 用户反馈）
第三个轨道环绕方向保留：WEIF 字标移入轨道环内，去掉双片方块，全称小字在下。
变体一轨道倾斜 org5-a-orbit-tilted，变体二轨道水平 org5-b-orbit-horizontal，双色+黑白，拼图 org5-logo-orbit-collage.png。未定稿待选。

## org6 用户原稿经纬球徽记（2026-12-27）
用户原稿（椭圆经纬球+梯形白带 WEIF+全称小字）矢量复刻 org6-a-replica 与微调 org6-b-tuned：斜经线保留（与 ISO 竖经线区别）5→3 条加粗、纬线每侧 1 条、倾斜 -14°→-10°、梯形下底加宽、字距放开、全称锁定宽度；双色（深蓝+钢蓝经纬）/黑白。拼图 org6-logo-globe-collage.png。未定稿待选。

## org7 去晶圆感两版（2026-12-27 用户反馈）
org6 直线经纬像硅晶片划片线。构图不变（倾斜椭圆+梯形白带 WEIF+全称），只改线形：
版一 org7-a-curved 全弧线球面（经线共极点椭圆弧、纬线向赤道弯曲弧，无直经纬）；
版二 org7-b-latitude 只留纬线弧去经线（每侧两道）。双色（深蓝+钢蓝）/黑白，SVG+PNG，
拼图 org7-logo-dewafer-collage.png（含 org6 改前对照与 160/96/48/32px 小尺寸）。未定稿待选。

## org8 字标字体变体（2026-12-27，只方案）
用户评定稿字体不太像国际组织、粗体较常用。四变体全 Black 级：A Noto Serif Black 粗衬线、B Noto Sans Condensed Black 粗无衬线窄体、C Noto Sans Display Black 横向拉宽粗无衬线宽体、D Noto Sans Mono Black 等宽技术体；全称小字同族配套。拼图 org8-font-variants-collage.png，脚本 build_org8_fonts.py。

## 定稿字标 B+C 结合（2026-12-27 用户选定）
用户先选 B 后改口 C+B 结合：B 窄体粗字骨架（Noto Sans Condensed Black 225）+ C 横向展开 1.18 倍与宽字距（letter-spacing 22，字标宽 650/660 白带内）。final/ 全套（双色/黑白/反白/仅徽记）已按 B+C 重出，字标转曲无 `<text>`；标准封面换 B+C 标志，文档字体成体系（标题无衬线黑体、正文衬线、表头深蓝粗体）重排 22 页，veraPDF 3b PASS。
