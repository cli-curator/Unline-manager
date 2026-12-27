# gitdroid-Author 1.1

[中文](#中文) · [English](#english)

## 中文

gitdroid-Author 升至 **1.1**。本版新增内置 **UOTX 工具**（涉及 UOTX / WEIF / UOTP），可在手机端完成 PDF 的轻量双套转换、校验与样本生成。

### 1.1 新增：内置 UOTX 工具

- **转换器**：将 PDF 转换为轻量双套 `.uotx` 文件。
- **检测器**：对双套文件进行校验，检查其结构与一致性。
- **生成器**：生成样本，包含 `fusion-light` 与 `design-light` 两种样本。

### 边界说明（如实）

- 手机端转换采用**光栅重建**方式，适合轻量处理与移动端使用，不等同于桌面端的完整矢量 / 文档级处理。
- 内置检测为**协议闸结构自检**，用于发现结构层面的问题，不构成完整合规认证。
- **完整合规结论以桌面端 veraPDF 的校验结果为准**；如需正式合规判断，请在桌面环境使用 veraPDF 复核。

### 安装

- 从本仓库 Release **author-v1.1**（gitdroid-Author 1.1）下载 `gitdroid-Author.apk`。
- 与 1.0 使用相同签名，可直接覆盖安装 1.0。
- APK 大小：4,936,886 字节
- SHA-256：`d564f294fe08674459e516637db99257fa1639b008071a73709fe2bd074e3780`

---

## English

gitdroid-Author is updated to **1.1**. This release adds built-in **UOTX tools** (covering UOTX / WEIF / UOTP) for lightweight dual-set PDF conversion, validation, and sample generation on the phone.

### New in 1.1: Built-in UOTX Tools

- **Converter**: converts a PDF into a lightweight dual-set `.uotx` file.
- **Detector**: validates the dual set, checking its structure and consistency.
- **Generator**: generates samples, including the `fusion-light` and `design-light` samples.

### Limitations (stated plainly)

- Conversion on the phone uses **raster reconstruction**, suited to lightweight, on-device processing; it is not equivalent to full vector / document-level processing on a desktop.
- The built-in detector performs a **protocol-gate structural self-check** to surface structural issues; it is not a full compliance certification.
- **Full compliance conclusions are based on desktop veraPDF validation.** For a formal compliance determination, re-check the file with veraPDF in a desktop environment.

### Install

- Download `gitdroid-Author.apk` from the **author-v1.1** release (gitdroid-Author 1.1) in this repository.
- Signed with the same signature as 1.0, so it can be installed directly over 1.0.
- APK size: 4,936,886 bytes
- SHA-256: `d564f294fe08674459e516637db99257fa1639b008071a73709fe2bd074e3780`
