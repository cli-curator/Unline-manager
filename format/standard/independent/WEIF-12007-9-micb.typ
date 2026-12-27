#set document(title: "WEIF 12007-9 micb 加密封装独立协议")

#set page(paper:"a4",margin:22mm,header:[#text(size:9pt,fill:rgb("#123A6D"))[WEIF 12007-9 micb 加密封装独立协议]],footer: context align(center)[#counter(page).display()])

#set text(font:("Noto Serif","Noto Serif CJK SC"),size:11pt,lang:"zh")

#set par(justify:true,leading:0.9em)

#show heading: set text(font:("Noto Serif","Noto Sans CJK SC"),fill:rgb("#123A6D"))

#align(center)[#v(38mm)#text(size:22pt,weight:"bold",fill:rgb("#123A6D"))[WEIF 12007-9 micb 加密封装独立协议]

#v(6mm)#text(size:12pt)[WEIF 1.5 体系 · 独立协议 · 官方正式]

#v(4mm)#text(size:11pt)[2026-12-27]#pagebreak()]

加密封装与口令下限 · 官方正式 · WEIF 1.5 体系

= 1 范围

本协议只定义 .micb 加密封装。主场见 WEIF 10031-1 (1.5)，本协议编号 12007-9 不变。

= 2 规范性引用

WEIF 10031-1 (1.5)；NIST SP 800-38D。

= 3 术语

micb 是真加密封装，界面只留导出与导入两入口。口令即身份，不建账户系统。

= 4 一致性

口令少于 12 位应硬拒绝，不应绕过。解密校验失败应拒绝并明示，不应产出半成品。

= 5 加密封装

密钥派生应使用 PBKDF2，加密应使用 AES-256-GCM，包头与条目名作附加认证数据，内层元数据含 SHA-256。导出导入两入口，不拆多功能。

= 6 校验

解密后应核内层 SHA-256，不符拒绝。

= 附录 A 沿革

12007 系为压缩加密系，12007-9 为 micb。