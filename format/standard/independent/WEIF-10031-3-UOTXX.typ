#set document(title: "WEIF 10031-3 UOTX/X 独立协议")

#set page(paper:"a4",margin:22mm,header:[#text(size:9pt,fill:rgb("#123A6D"))[WEIF 10031-3 UOTX/X 独立协议]],footer: context align(center)[#counter(page).display()])

#set text(font:("Noto Serif","Noto Serif CJK SC"),size:11pt,lang:"zh")

#set par(justify:true,leading:0.9em)

#show heading: set text(font:("Noto Serif","Noto Sans CJK SC"),fill:rgb("#123A6D"))

#align(center)[#v(38mm)#text(size:22pt,weight:"bold",fill:rgb("#123A6D"))[WEIF 10031-3 UOTX/X 独立协议]

#v(6mm)#text(size:12pt)[WEIF 1.5 体系 · 独立协议 · 官方正式]

#v(4mm)#text(size:11pt)[2026-12-27]#pagebreak()]

XML 元素层 · 官方正式 · WEIF 1.5 体系

= 1 范围

本协议只定义 UOTX/X 的 XML 元素层。主场格式见 WEIF 10031-1 (1.5)。旧编号 10003-5，现行 10031-3。

= 2 规范性引用

WEIF 10031-1 (1.5)；ISO 32000-2；ISO 19005-3。

= 3 术语

XML 元素层是与 IR 同源的人类可读结构说明层。document.xml 描述页与盒子，PublicRes.xml 描述公共资源。

= 4 一致性

声明 UOTX/X 应含 document.xml 与 PublicRes.xml，rels 与 content-types 应登记，xmlElements 应为 true，branchDesignation 应为 10031-3。缺 XML 层不应声明本协议。

= 5 XML 元素层

根元素 Format 应为 UOTX/X，FormatVersion 应为 1.5。页、层、文本对象坐标应与 IR 同源固定坐标，不应流式重排。图片坐标固定不可拖拽，文字不应撞图。

= 6 双套与哈希

交付双套并列，保存覆盖改写原 SHA-256，三摘要双写校验，篡改预警，IR 修复重生。

= 附录 A 沿革

10003-5 为旧编号，10031-3 为现行。主场 10031-1 不变。