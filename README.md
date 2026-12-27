# UOTP Office 10.3 · UOTX/WEIF 格式源码

分支 `uotp-office-10.3`：UOTP Office 10.3（按钮精简版）应用源码、构建脚本与 UOTX/WEIF 格式源码快照。

## 内容

- `office/src/` — UOTP Office Android 源码（Java，包名 `com.uotx.office`，10.3/versionCode 76）
- `office/build-office-apk.sh` — APK 构建脚本（旧构建链；签名密钥与口令文件不在仓内，构建者自备）
- `office/assets/webui/` — WebView 独立按钮界面层
- `office/assets/third-party/NOTICE.txt` — 开源参考许可登记
- `format/` — UOTX/WEIF 格式源码（Go/Python/Zig 工具、schema、标准源稿文本）
- `docs/` — 10.3 按钮精简报告

## 说明

- UOTX：Universal Open Typesetting eXtension/Xsolution（.uotx），WEIF 1.5 / 10031-1，UOTX/X 10031-3。
- 快照只含 UTF-8 文本源码；字体、图标、样品二进制与协议 PDF 未入仓，本地工程保留。
- 未发布 Release；APK 本地构建。

## English

Branch `uotp-office-10.3`: UOTP Office 10.3 app source, build script, and UOTX/WEIF format source snapshot. Text sources only; signing keys, fonts, icons, samples and protocol PDFs are not in this branch. No release published.
