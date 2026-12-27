// design-ir: layout JSON (stdin) -> uotx/document.fb (stdout).
// Same hand-built FlatBuffers contract as cmd/uotx, plus the additive
// design-sample slots on Box: 7=style, 8=font_size (0.1pt), 9=ref.
// Old readers ignore unknown slots (FlatBuffers vtable), so existing
// verify/dual tooling keeps working on design documents.
package main

import (
	"encoding/json"
	"fmt"
	"io"
	"os"

	flatbuffers "github.com/google/flatbuffers/go"
)

type Box struct {
	ID    uint32 `json:"id"`
	X     int32  `json:"x"`
	Y     int32  `json:"y"`
	W     int32  `json:"w"`
	H     int32  `json:"h"`
	Kind  uint8  `json:"kind"`  // 0=text 1=image 2=vector 3=table-cell
	Text  string `json:"text"`
	Style uint8  `json:"style"` // 0 body 1 title 2 kicker 3 heading 4 caption 5 th 6 td 7 quote 8 footer 9 bullet
	Size  uint16 `json:"size"`  // font size, 0.1pt
	Ref   string `json:"ref"`   // e.g. media/hero.png for image boxes
}
type Layout struct {
	Title  string `json:"title"`
	Width  int32  `json:"width"`
	Height int32  `json:"height"`
	Boxes  []Box  `json:"boxes"`
}

func main() {
	raw, err := io.ReadAll(os.Stdin)
	if err != nil {
		panic(err)
	}
	var in Layout
	if err := json.Unmarshal(raw, &in); err != nil {
		panic(err)
	}
	b := flatbuffers.NewBuilder(4096)
	magicStr := b.CreateString("UOTX")
	titleStr := b.CreateString(in.Title)
	boxOffs := make([]flatbuffers.UOffsetT, len(in.Boxes))
	for i, bx := range in.Boxes {
		txt := b.CreateString(bx.Text)
		var ref flatbuffers.UOffsetT
		if bx.Ref != "" {
			ref = b.CreateString(bx.Ref)
		}
		b.StartObject(10)
		b.PrependUint32Slot(0, bx.ID, 0)
		b.PrependInt32Slot(1, bx.X, 0)
		b.PrependInt32Slot(2, bx.Y, 0)
		b.PrependInt32Slot(3, bx.W, 0)
		b.PrependInt32Slot(4, bx.H, 0)
		b.PrependUint8Slot(5, bx.Kind, 0)
		b.PrependUOffsetTSlot(6, txt, 0)
		b.PrependUint8Slot(7, bx.Style, 0)
		b.PrependUint16Slot(8, bx.Size, 0)
		if bx.Ref != "" {
			b.PrependUOffsetTSlot(9, ref, 0)
		}
		boxOffs[i] = b.EndObject()
	}
	boxesVec := b.CreateVectorOfTables(boxOffs)
	b.StartObject(3) // Page
	b.PrependInt32Slot(0, in.Width, 0)
	b.PrependInt32Slot(1, in.Height, 0)
	b.PrependUOffsetTSlot(2, boxesVec, 0)
	page := b.EndObject()
	pagesVec := b.CreateVectorOfTables([]flatbuffers.UOffsetT{page})
	b.StartObject(5) // Document
	b.PrependUOffsetTSlot(0, magicStr, 0)
	b.PrependUint16Slot(1, 1, 1)
	b.PrependUint16Slot(2, 1, 1)
	b.PrependUOffsetTSlot(3, titleStr, 0)
	b.PrependUOffsetTSlot(4, pagesVec, 0)
	doc := b.EndObject()
	b.FinishWithFileIdentifier(doc, []byte("UOTX"))
	if _, err := os.Stdout.Write(b.FinishedBytes()); err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
}
