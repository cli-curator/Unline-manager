package typeset

import (
	"os"
	"path/filepath"
	"testing"
)

func TestLayoutAndDual(t *testing.T) {
	home, _ := os.UserHomeDir()
	font := filepath.Join(home, "workspace/m200/rebuild/fonts/NotoSerifSC-Medium.ttf")
	if _, err := os.Stat(font); err != nil {
		t.Skip("demo font not present")
	}
	eng := NewEngine()
	if err := eng.LoadFont("serif", font); err != nil {
		t.Fatal(err)
	}
	doc := Document{
		Title: "测试文档",
		Blocks: []Block{
			{Kind: BlockHeading, Text: "标题",
				Style: Style{Font: "serif", SizePt: 18, IRStyle: 1}},
			{Kind: BlockParagraph,
				Text:  "这是一段用于验证塑形与断行的中文段落，长度应当足以在页面量度内折行，并落为固定坐标的盒子。",
				Style: Style{Font: "serif", SizePt: 11, Align: AlignJustify}},
		},
	}
	lay, err := eng.Layout(doc)
	if err != nil {
		t.Fatal(err)
	}
	if len(lay.Pages) != 1 || lay.Stats.Lines < 3 || BoxCount(lay) != lay.Stats.Lines {
		t.Fatalf("unexpected layout: pages=%d lines=%d boxes=%d",
			len(lay.Pages), lay.Stats.Lines, BoxCount(lay))
	}
	ir := BuildIR(lay)
	if len(ir) < 100 || string(ir[4:8]) != "UOTX" {
		t.Fatalf("IR missing file identifier, %d bytes", len(ir))
	}
	dual, stats, err := eng.RenderDual(lay, DualOptions{
		ICCPath:      filepath.Join(home, ".local/pdfa-kit/pdfa/srgb.icc"),
		CoreWasmPath: filepath.Join(home, "workspace/uotx-weif-10003/engine/core.wasm"),
	})
	if err != nil {
		t.Fatal(err)
	}
	if stats.BeaconOffset != 14 || stats.PayloadOffset != stats.PDFSetBytes {
		t.Fatalf("binding offsets wrong: %+v", stats)
	}
	if len(dual) != stats.TotalBytes {
		t.Fatalf("size mismatch %d != %d", len(dual), stats.TotalBytes)
	}
}
