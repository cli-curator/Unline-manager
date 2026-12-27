#set document(title: "WEIF 12007-3 part 分卷独立协议")

#set page(paper:"a4",margin:22mm,header:[#text(size:9pt,fill:rgb("#123A6D"))[WEIF 12007-3 part 分卷独立协议]],footer: context align(center)[#counter(page).display()])

#set text(font:("Noto Serif","Noto Serif CJK SC"),size:11pt,lang:"zh")

#set par(justify:true,leading:0.9em)

#show heading: set text(font:("Noto Serif","Noto Sans CJK SC"),fill:rgb("#123A6D"))

#align(center)[#v(38mm)#text(size:22pt,weight:"bold",fill:rgb("#123A6D"))[WEIF 12007-3 part 分卷独立协议]

#v(6mm)#text(size:12pt)[WEIF 1.5 体系 · 独立协议 · 官方正式]

#v(4mm)#text(size:11pt)[2026-12-27]#pagebreak()]

分卷合并校验 · 官方正式 · WEIF 1.5 体系

= 1 范围

本协议只定义 .part 分卷文件。主场见 WEIF 10031-1 (1.5)，本协议编号 12007-3 不变。

= 2 规范性引用

WEIF 10031-1 (1.5)；ISO 32000-2。

= 3 术语

分卷是把整包按序切分的片。清单记录每片大小、CRC32 与整包 SHA-256。

= 4 一致性

合并前应逐片核大小与 CRC32，合并后应核整包 SHA-256 与中央目录。任一不符应拒绝合并并明示，不应静默产出损毁包。

= 5 分卷与合并

分片应顺序编号，清单名可改，导入认任意清单名并兼容旧名。落盘应防短写，合并后校验通过才交付。超过上限应明示拒绝。

= 6 校验

整包摘要覆盖改写以清单为准，旧摘要不残留。

= 附录 A 沿革

12007 系为压缩加密系，12007-3 为 part。