// demo: typeset one Chinese page with the unified Go engine and
// emit a UOTX dual-set file (same bytes as .uotx and .pdf).
package main

import (
	"fmt"
	"os"
	"path/filepath"

	typeset "uotx.example/go-typeset"
)

func must(err error) {
	if err != nil {
		fmt.Fprintln(os.Stderr, "demo:", err)
		os.Exit(1)
	}
}

func main() {
	home, _ := os.UserHomeDir()
	fontDir := filepath.Join(home, "workspace/m200/rebuild/fonts")
	outDir := filepath.Join(home, "workspace/uotx-weif-10003/tools/uotx-go-typeset/samples")
	must(os.MkdirAll(outDir, 0o755))

	eng := typeset.NewEngine()
	must(eng.LoadFont("serif", filepath.Join(fontDir, "NotoSerifSC-Medium.ttf")))
	must(eng.LoadFont("sans-bold", filepath.Join(fontDir, "NotoSerifSC-Black.ttf"))) // true bold outlines
	must(eng.LoadFont("sans", filepath.Join(fontDir, "NotoSerifSC-Medium.ttf")))

	ink := [3]float64{0.07, 0.16, 0.28}
	teal := [3]float64{0.02, 0.45, 0.48}
	grey := [3]float64{0.35, 0.42, 0.48}

	doc := typeset.Document{
		Title:    "UOTX Go 排版引擎整合演示",
		MarginMM: 22,
		Footer:   "WEIF 10003-1(1.1) · UOTX Go 排版引擎 · 第 %d 页",
		FooterStyle: typeset.Style{
			Font: "sans", SizePt: 8, Color: grey, IRStyle: 8,
		},
		Blocks: []typeset.Block{
			{Kind: typeset.BlockHeading, Text: "UOTX Go 排版引擎整合演示",
				Style: typeset.Style{Font: "sans-bold", SizePt: 22, LineHeight: 1.3,
					Color: ink, Align: typeset.AlignCenter, SpaceAfterMM: 3, IRStyle: 1}},
			{Kind: typeset.BlockParagraph, Text: "WebAssembly Engine Interface Framework · WEIF 10003-1(1.1)",
				Style: typeset.Style{Font: "sans", SizePt: 10, LineHeight: 1.4,
					Color: teal, Align: typeset.AlignCenter, SpaceAfterMM: 4, IRStyle: 2}},
			{Kind: typeset.BlockRule, HeightMM: 5,
				Style: typeset.Style{Color: teal}},
			{Kind: typeset.BlockHeading, Text: "一、整合构成",
				Style: typeset.Style{Font: "sans-bold", SizePt: 14, LineHeight: 1.4,
					Color: ink, SpaceBeforeMM: 2, SpaceAfterMM: 2, IRStyle: 3}},
			{Kind: typeset.BlockParagraph,
				Text: "本页由统一的 Go 排版引擎生成。塑形与断行采用 go-text/typesetting 的 HarfBuzz 塑形器与行包装器，矢量路径采用 tdewolff/canvas，字体子集采用 tdewolff/font，容器采用 qmuntal/opc，中间表示采用 FlatBuffers。散落的 Go 碎片由此粘合为一套统一接口：文档、段落、盒子、页面。",
				Style: typeset.Style{Font: "serif", SizePt: 11.5, LineHeight: 1.75,
					Color: ink, Align: typeset.AlignJustify, FirstLineIndentMM: 8.1,
					SpaceAfterMM: 3, IRStyle: 0}},
			{Kind: typeset.BlockHeading, Text: "二、排版模型",
				Style: typeset.Style{Font: "sans-bold", SizePt: 14, LineHeight: 1.4,
					Color: ink, SpaceBeforeMM: 2, SpaceAfterMM: 2, IRStyle: 3}},
			{Kind: typeset.BlockParagraph,
				Text: "排版模型采用 XPS 固定坐标：每一块先塑形、断行，再落为固定坐标的盒子，坐标以百分之一毫米定点表示。样式是盒子的属性，不是层叠规则；本引擎不采用 CSS 的盒模型、流式布局与层叠样式。同一份版面同时生成 PDF 套与 UOTX 套，两套并列、互不内嵌，靠绑定机制对齐：文件头信标、中间表示摘要一致、共享尾巴。",
				Style: typeset.Style{Font: "serif", SizePt: 11.5, LineHeight: 1.75,
					Color: ink, Align: typeset.AlignJustify, FirstLineIndentMM: 8.1,
					SpaceAfterMM: 3, IRStyle: 0}},
			{Kind: typeset.BlockHeading, Text: "三、交付形态",
				Style: typeset.Style{Font: "sans-bold", SizePt: 14, LineHeight: 1.4,
					Color: ink, SpaceBeforeMM: 2, SpaceAfterMM: 2, IRStyle: 3}},
			{Kind: typeset.BlockParagraph,
				Text: "产物为双套并列文件：PDF 软件打开前一套，WEIF 查看器扫描魔数打开后一套。PDF 套符合 PDF/A-3b，字体子集内嵌，正文可提取；UOTX 套为 OPC 容器，内含中间表示与引擎部件。转换只须判定成功与否，源文档合规性责任归属生产过程。",
				Style: typeset.Style{Font: "serif", SizePt: 11.5, LineHeight: 1.75,
					Color: ink, Align: typeset.AlignJustify, FirstLineIndentMM: 8.1,
					SpaceAfterMM: 3, IRStyle: 0}},
		},
	}

	lay, err := eng.Layout(doc)
	must(err)
	dual, stats, err := eng.RenderDual(lay, typeset.DualOptions{
		ICCPath:      filepath.Join(home, ".local/pdfa-kit/pdfa/srgb.icc"),
		CoreWasmPath: filepath.Join(home, "workspace/uotx-weif-10003/engine/core.wasm"),
	})
	must(err)
	for _, name := range []string{"go-typeset-demo.uotx", "go-typeset-demo.pdf"} {
		must(os.WriteFile(filepath.Join(outDir, name), dual, 0o644))
	}
	fmt.Printf("pages=%d paragraphs=%d lines=%d glyphs=%d boxes=%d\n",
		len(lay.Pages), lay.Stats.Paragraphs, lay.Stats.Lines, lay.Stats.Glyphs, typeset.BoxCount(lay))
	fmt.Printf("total=%d pdf_set=%d uotx_set=%d ir=%d beacon@%d payload@%d\n",
		stats.TotalBytes, stats.PDFSetBytes, stats.UOTXSetBytes, stats.IRBytes,
		stats.BeaconOffset, stats.PayloadOffset)
	fmt.Printf("ir_sha256=%s\nparts=%v\n", stats.IRSHA256, stats.Parts)
}
