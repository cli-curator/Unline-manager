package typeset

import (
	flatbuffers "github.com/google/flatbuffers/go"
)

// BuildIR serialises the layout as uotx/document.fb, the shared
// intermediate representation (schema/document.fbs, WEIF 10003-1(1.1)).
// Coordinates are fixed-point 1/100 mm integers; no floats enter the
// contract. Box slots: 0 id, 1 x, 2 y, 3 w, 4 h, 5 kind, 6 text,
// 7 style, 8 font_size (0.1 pt), 9 ref.
func BuildIR(lay *Layout) []byte {
	b := flatbuffers.NewBuilder(8192)
	magicStr := b.CreateString("UOTX")
	titleStr := b.CreateString(lay.Title)
	pageOffs := make([]flatbuffers.UOffsetT, 0, len(lay.Pages))
	id := uint32(0)
	for _, pg := range lay.Pages {
		var boxOffs []flatbuffers.UOffsetT
		addBox := func(x, y, w, h float64, kind, style uint8, sizePt float64, text string) {
			id++
			txt := b.CreateString(text)
			b.StartObject(10)
			b.PrependUint32Slot(0, id, 0)
			b.PrependInt32Slot(1, int32(x*100), 0)
			b.PrependInt32Slot(2, int32(y*100), 0)
			b.PrependInt32Slot(3, int32(w*100), 0)
			b.PrependInt32Slot(4, int32(h*100), 0)
			b.PrependUint8Slot(5, kind, 0)
			b.PrependUOffsetTSlot(6, txt, 0)
			b.PrependUint8Slot(7, style, 0)
			b.PrependUint16Slot(8, uint16(sizePt*10), 0)
			boxOffs = append(boxOffs, b.EndObject())
		}
		for _, v := range pg.Vectors {
			addBox(v.XMM, v.YMM, v.WMM, v.HMM, 2, 0, 0, v.Text)
		}
		for _, ln := range pg.Lines {
			addBox(ln.XMM, ln.YMM, ln.WMM, ln.HMM, 0, ln.IRStyle, ln.SizePt, ln.Text)
		}
		boxesVec := b.CreateVectorOfTables(boxOffs)
		b.StartObject(3)
		b.PrependInt32Slot(0, int32(pg.WidthMM*100), 0)
		b.PrependInt32Slot(1, int32(pg.HeightMM*100), 0)
		b.PrependUOffsetTSlot(2, boxesVec, 0)
		pageOffs = append(pageOffs, b.EndObject())
	}
	pagesVec := b.CreateVectorOfTables(pageOffs)
	b.StartObject(5)
	b.PrependUOffsetTSlot(0, magicStr, 0)
	b.PrependUint16Slot(1, 1, 1)
	b.PrependUint16Slot(2, 1, 1)
	b.PrependUOffsetTSlot(3, titleStr, 0)
	b.PrependUOffsetTSlot(4, pagesVec, 0)
	doc := b.EndObject()
	b.FinishWithFileIdentifier(doc, []byte("UOTX"))
	return b.FinishedBytes()
}

// BoxCount returns the total IR box count of a layout.
func BoxCount(lay *Layout) int {
	n := 0
	for _, pg := range lay.Pages {
		n += len(pg.Lines) + len(pg.Vectors)
	}
	return n
}
