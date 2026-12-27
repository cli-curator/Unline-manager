# gitdroid-Author 1.7

[中文](#中文) · [English](#english)

## 中文

gitdroid-Author 升至 **1.7**。本版内置 **UOTX 工具**（涉及 UOTX / WEIF / UOTP），可在手机端完成 PDF 转换、校验、预览与样本生成。

### 1.7：内置 UOTX 工具

- **转换器（三模式）**：将 PDF 转换为 `.uotx` 文件，提供三种模式：
  - **自动推荐**：根据文件情况自动推荐合适的转换模式。
  - **原样保留**：PDF 套原字节不动，仅增加几 KB。
  - **光栅重建**：可选 246 / 257 / 273 ppi，默认 273 ppi、Q85、4:2:2；246 ppi 时色度无降采样或 4:4:0 可选。
  - 转换前提供**预估警告**，并支持 **keep-if-smaller**（仅在结果更小时保留转换结果）。
- **检测器**：对文件进行校验，检查其结构与一致性。
- **预览**：任意 `.uotx` 文件均可预览，支持高清缩放。
- **生成器**：生成样本，包含 `fusion-light` 与 `design-light` 两种样本。
- **单选持久高亮**：单选状态持久保存并持续高亮显示。

### 边界说明（如实）

- 光栅重建模式适合轻量处理与移动端使用，不等同于桌面端的完整矢量 / 文档级处理。
- 内置检测为**协议闸结构自检**，用于发现结构层面的问题，不构成完整合规认证。
- **完整合规结论以桌面端 veraPDF 的校验结果为准**；如需正式合规判断，请在桌面环境使用 veraPDF 复核。

### 安装

- 从本仓库 Release **author-v1.7**（gitdroid-Author 1.7）下载 `gitdroid-Author.apk`。
- APK 大小：4,949,174 字节
- SHA-256：`143c24ef1156591bec84dea64855d85327f6ded3d5999bc8c7bc4322a638b7b1`

---

## English

gitdroid-Author is updated to **1.7**. This release includes built-in **UOTX tools** (covering UOTX / WEIF / UOTP) for PDF conversion, checking, preview, and sample generation on your phone.

### 1.7: Built-in UOTX tools

- **Converter (three modes)**: Convert PDFs to `.uotx` files in one of three modes:
  - **Auto-recommend**: Automatically recommends a suitable conversion mode for the file.
  - **Keep original**: The original PDF bytes are kept unchanged, adding only a few KB.
  - **Raster rebuild**: Choose 246 / 257 / 273 ppi, defaulting to 273 ppi, Q85, 4:2:2; at 246 ppi, chroma can be kept without subsampling or set to 4:4:0.
  - Shows a **pre-conversion estimate warning** and supports **keep-if-smaller** (keep the converted result only when it is smaller).
- **Detector**: Checks files for structural validity and consistency.
- **Preview**: Preview any `.uotx` file with high-definition zoom.
- **Generator**: Generates samples, including `fusion-light` and `design-light`.
- **Persistent single-choice highlighting**: The single-choice selection is saved persistently and stays highlighted.

### Limitations (stated honestly)

- Raster rebuild is suited to lightweight, on-device processing and is not equivalent to full vector / document-level processing on desktop.
- The built-in detector is a **protocol-gate structural self-check** for finding structural issues; it is not a full compliance certification.
- **For a complete compliance verdict, rely on desktop veraPDF**; use veraPDF on desktop when a formal compliance judgement is needed.

### Install

- Download `gitdroid-Author.apk` from the **author-v1.7** release (gitdroid-Author 1.7) in this repository.
- APK size: 4,949,174 bytes
- SHA-256: `143c24ef1156591bec84dea64855d85327f6ded3d5999bc8c7bc4322a638b7b1`
