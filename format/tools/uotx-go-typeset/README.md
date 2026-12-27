# UOTX Go 排版引擎整合包

WEIF 10003-1(1.1) 参考排版引擎，纯 Go。把散落的 Go 碎片粘合为一套统一接口：文档、段落、盒子、页面。

## 构成

| 职责 | 部件 |
|---|---|
| 塑形与断行 | `github.com/go-text/typesetting`（HarfBuzz 塑形器、行包装器） |
| 矢量路径 | `github.com/tdewolff/canvas` |
| 字体子集 | `github.com/tdewolff/font` |
| OPC 容器 | `github.com/qmuntal/opc` |
| 中间表示 | `github.com/google/flatbuffers`（`uotx/document.fb`） |

排版模型为 XPS 固定坐标：每一块先塑形、断行，再落为固定坐标的盒子（百分之一毫米定点）。样式是盒子的属性，不是层叠规则；不采用 CSS 的盒模型、流式布局与层叠样式。

## 接口

```go
eng := typeset.NewEngine()
eng.LoadFont("serif", "NotoSerifSC-Medium.ttf")        // 或 LoadFontIndex 选 TTC 面
doc := typeset.Document{
    Title: "标题", MarginMM: 22,
    Footer: "第 %d 页",
    FooterStyle: typeset.Style{Font: "serif", SizePt: 8},
    Blocks: []typeset.Block{
        {Kind: typeset.BlockHeading, Text: "标题",
         Style: typeset.Style{Font: "serif", SizePt: 22, Align: typeset.AlignCenter, IRStyle: 1}},
        {Kind: typeset.BlockParagraph, Text: "正文……",
         Style: typeset.Style{Font: "serif", SizePt: 11.5, LineHeight: 1.75,
             Align: typeset.AlignJustify, FirstLineIndentMM: 8.1}},
        {Kind: typeset.BlockRule, HeightMM: 5, Style: typeset.Style{Color: teal}},
    },
}
lay, _ := eng.Layout(doc)                              // 固定坐标版面
dual, stats, _ := eng.RenderDual(lay, typeset.DualOptions{
    ICCPath: "srgb.icc", CoreWasmPath: "core.wasm"})   // 双套并列字节
```

同一份版面同时生成 PDF 套与 UOTX 套：PDF 套符合 PDF/A-3b、字体子集内嵌、正文可提取；UOTX 套为 OPC 容器（mimetype 首条 stored、rels 关系、manifest 摘要）。绑定机制三件：文件头信标位于偏移 14、中间表示 SHA-256 在 XMP 与 manifest 一致、共享尾巴位于 ZIP 中央目录结束记录注释。

## 运行演示

```sh
~/.local/bin/go run ./cmd/demo
~/.local/bin/go test ./...
```

产物 `samples/go-typeset-demo.uotx` 与同字节 `.pdf`，预览 `samples/preview-1.png`。

## 已知限制

- 字体子集走 TrueType glyf 路径；CFF 轮廓字体（如 Noto Sans CJK TTC）子集化尚不支持，塑形可读、嵌入会报错，不假装。
- 段落为单一样式整段塑形；段内混排多样式未实现。
- 两端对齐为字距均布，正文提取时拉丁词内可能带空格。
- 表格、图片块未实现；矢量块当前为横线与矩形接口。
