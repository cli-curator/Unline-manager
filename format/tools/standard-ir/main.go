// standard-ir: multi-page layout JSON (stdin) -> uotx/document.fb (stdout).
// Same hand-built FlatBuffers contract as cmd/uotx (schema/document.fbs).
package main

import (
	"encoding/json"
	"fmt"
	"io"
	"os"
	"sort"

	flatbuffers "github.com/google/flatbuffers/go"
)

type Box struct {
	Page int    `json:"page"`
	X    int32  `json:"x"`
	Y    int32  `json:"y"`
	W    int32  `json:"w"`
	H    int32  `json:"h"`
	Text string `json:"text"`
}
type Layout struct {
	Title string `json:"title"`
	Pages int    `json:"pages"`
	Boxes []Box  `json:"boxes"`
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
	byPage := map[int][]Box{}
	for _, bx := range in.Boxes {
		byPage[bx.Page] = append(byPage[bx.Page], bx)
	}
	pageNums := make([]int, 0, len(byPage))
	for p := range byPage {
		pageNums = append(pageNums, p)
	}
	sort.Ints(pageNums)

	b := flatbuffers.NewBuilder(8192)
	magicStr := b.CreateString("UOTX")
	titleStr := b.CreateString(in.Title)
	pageOffs := make([]flatbuffers.UOffsetT, 0, in.Pages)
	id := uint32(0)
	for p := 1; p <= in.Pages; p++ {
		boxes := byPage[p]
		boxOffs := make([]flatbuffers.UOffsetT, len(boxes))
		for i, bx := range boxes {
			id++
			txt := b.CreateString(bx.Text)
			b.StartObject(7)
			b.PrependUint32Slot(0, id, 0)
			b.PrependInt32Slot(1, bx.X, 0)
			b.PrependInt32Slot(2, bx.Y, 0)
			b.PrependInt32Slot(3, bx.W, 0)
			b.PrependInt32Slot(4, bx.H, 0)
			b.PrependUint8Slot(5, 0, 0)
			b.PrependUOffsetTSlot(6, txt, 0)
			boxOffs[i] = b.EndObject()
		}
		boxesVec := b.CreateVectorOfTables(boxOffs)
		b.StartObject(3) // Page, A4 21000x29700 in 1/100mm
		b.PrependInt32Slot(0, 21000, 0)
		b.PrependInt32Slot(1, 29700, 0)
		b.PrependUOffsetTSlot(2, boxesVec, 0)
		pageOffs = append(pageOffs, b.EndObject())
	}
	pagesVec := b.CreateVectorOfTables(pageOffs)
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
