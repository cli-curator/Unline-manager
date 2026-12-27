# UOTX 结构修复剂：XPS 缺点原生补，不用 PDF 暴力补

日期 2026-12-27。承接：双套并列里「PDF 套补 XPS 缺点」被指出太暴力、磨损结构。本次改法：四处缺点全部长在 UOTX 自己的 OPC 部件层，固定版式本体 `uotx/document.fb` 一字节不动（构建时断言 hash 不变）。PDF 套从此只剩兼容触发的职责，不再是功能来源。

## 原则：修复剂不是补丁堆

XPS 干净在 ZIP + `.rels` 关系图 + 固定坐标。修复就顺着这个形状长：每个新能力是一个新部件 + 一条 rel 关系 + 一行 Content_Types，旧阅读器不认识的部件按 OPC 规矩忽略，不崩、不误读。没有脚本、没有宏、没有增量更新垃圾——填表、签名都不往版式里塞东西。

## 四处缺点怎么补

### 1. 表单填写 → `uotx/forms.xml` + `uotx/form-values.json`
- 字段声明式定义（text/number/checkbox/select/date/signature），带 required、范围、长度等校验规则，**无脚本**（XFA 的脚本后门不学）。
- 字段用 box id 绑定固定版式里的真实盒子，位置仍由 XPS 坐标说了算。
- **值与版式分离**：填写只改 `form-values.json`，版式 hash 不变。实测填表后 document.fb 未变、校验规则拦得住必填与越界。
- 填完签名自动变 stale 并被验证器检出——这是故意的：填表是一次新修订，要么重新签、要么会签链，不许悄悄改完还顶着旧签章。

### 2. 原生音视频 → `uotx/media.xml` + `media/*`
- 媒体是包内部件，不外链；清单声明 codec 白名单（生产：AV1/VP9 + Opus / WebM；样品实带 PCM WAV 一条）。
- 海报图（poster）与字幕（WebVTT）强制配套，`autoplay=false`、`network=forbidden` 写进清单——没引擎、没解码器的阅读器看海报，不白屏。
- 解码归宿主，Wasm 机芯零权限不变；媒体不进沙盒执行面。

### 3. 司法级签章与加密权限 → `_xmlsignatures/sig1.xml` + `uotx/permissions.xml` + sealed 部件
- 签章走 OPC 自己的血统（ECMA-376 的 `_xmlsignatures/` 部件位），不是借 PDF 的签名字典。签的是 manifest（manifest 哈希了每个部件），Ed25519 真签真验（openssl），改一个媒体字节 fixity 立刻抓。
- 生产形态预留 X.509 证书链与 RFC 3161 时间戳槽位（原型里是 absent 占位，如实标）。
- 权限声明式：view/print/fill-form/sign 允许，edit-layout/extract-media/network 禁止。**申报：声明不是强制**，强制靠阅读器与宿主执行，格式层只负责把意图钉死、签章防篡改。
- 加密：sealed 部件（原型 ChaCha20 + HMAC-SHA256 encrypt-then-MAC，口令 PBKDF2；生产换 AES-256-GCM/ChaCha20-Poly1305 + 密钥信封）。错口令实测被拒。

### 4. 百年档案 → 档位 `UOTX/A-1`（`uotx/archive.xml` 十条规则）
- 自包含无外链、字体子集内嵌带许可部件、ICC 输出意图内嵌、元数据部件、每页 fallback 渲染、确定性容器（部件排序、固定时间戳）、媒体白名单+字幕海报、无脚本。
- **关键取舍：档案档禁止加密。** PDF/A 也是这么定的——加密与百年可读天生打架。所以分两档：**A 档**档案（可签、不可加密、自包含）、**S 档** sealed（权限+加密部件）。同一格式两档，不在一份文件里既要百年又要锁死。

## 原型实测

工具 `tools/uotx_repair.py`（build / verify / fill / selftest），在 fusion 样品（28 boxes）上加修复层：

- `samples/repaired-archive.uotx`（A 档，20 部件，18466 B）verify 13 项全 PASS
- `samples/repaired-sealed.uotx`（S 档，20 部件，18586 B）verify 10 项全 PASS，sealed 值可解、错口令被拒
- selftest：填表版式不动+签章 stale 被检出、翻一个媒体字节 fixity 抓获、错口令拒绝，SELFTEST PASS
- 旧 Go 验证器对修复后样品仍 VERIFY PASS（guard 三例过）——新部件对旧阅读器无害，实证

## 如实申报（原型边界）

- 签章无证书链、无时间戳服务，司法级还差这两件与长期验证（LTV）设计。
- 权限是声明不是强制；sealing 是原型密码构造，口令是演示口令，演示私钥在 samples 里（标注 demo only，生产绝不随样品发私钥）。
- 媒体样品只有音频；视频白名单已声明，未带真视频轨实测。
- 表单外观渲染（阅读器里画输入框）还没接进临时浏览器；字段绑定与校验已通。
- 档案验证器是十条规则的子集实现，不是完整一致性套件。

## 与双套并列的关系

双套并列保留，但分工变干净：UOTX 套功能自足（表单/媒体/签章/档案全原生），PDF 套只负责「所有 PDF 软件能打开」这一件兼容事。哪天 PDF 套退役，UOTX 套不缺任何功能——这才叫修复剂，沾上是长肉，不是贴膏药。
