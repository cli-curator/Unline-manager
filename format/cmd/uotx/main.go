// UOTX prototype — WEIF 10003-1(1.1)
// Container: 16-byte magic header + OPC/ZIP payload (zip readers still open it,
// EOCD scan tolerates prepended stub). Inside: mimetype first stored,
// [Content_Types].xml, _rels/.rels, document.fb (FlatBuffers, file-id UOTX),
// engine/core.wasm (WEIF sandbox core), fallback/page.svg, META-INF/manifest.json
package main

import (
	"archive/zip"
	"bytes"
	"context"
	"crypto/sha256"
	"encoding/binary"
	"encoding/hex"
	"encoding/json"
	"fmt"
	"hash/crc32"
	"io"
	"os"
	"sort"

	flatbuffers "github.com/google/flatbuffers/go"
	"github.com/tetratelabs/wazero"
)

var magic = []byte{'U', 'O', 'T', 'X', 0x00, 0x01, 0x01, 0x00, // name + WEIF 1.1
	'W', 'E', 'I', 'F', 0x10, 0x03, 0x00, 0x01} // WEIF 10003-1

type Box struct {
	ID   uint32
	X, Y int32
	W, H int32
	Kind uint8
	Text string
}

// ---- FlatBuffers document (schema/document.fbs, hand-built, no flatc needed) ----
func buildDocument(title string, boxes []Box) []byte {
	b := flatbuffers.NewBuilder(1024)
	magicStr := b.CreateString("UOTX")
	titleStr := b.CreateString(title)
	boxOffs := make([]flatbuffers.UOffsetT, len(boxes))
	for i, bx := range boxes {
		txt := b.CreateString(bx.Text)
		b.StartObject(7)
		b.PrependUint32Slot(0, bx.ID, 0)
		b.PrependInt32Slot(1, bx.X, 0)
		b.PrependInt32Slot(2, bx.Y, 0)
		b.PrependInt32Slot(3, bx.W, 0)
		b.PrependInt32Slot(4, bx.H, 0)
		b.PrependUint8Slot(5, bx.Kind, 0)
		b.PrependUOffsetTSlot(6, txt, 0)
		boxOffs[i] = b.EndObject()
	}
	boxesVec := b.CreateVectorOfTables(boxOffs)
	b.StartObject(3) // Page
	b.PrependInt32Slot(0, 21000, 0) // A4 210.00mm in 1/100mm
	b.PrependInt32Slot(1, 29700, 0)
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
	return append([]byte(nil), b.FinishedBytes()...)
}

// minimal zero-copy reader: root table -> title string, pages[0].boxes count
func readDocument(buf []byte) (title string, nBoxes int, err error) {
	if len(buf) < 8 || string(buf[4:8]) != "UOTX" {
		return "", 0, fmt.Errorf("flatbuffers file_identifier != UOTX")
	}
	rd32 := func(off int) uint32 { return binary.LittleEndian.Uint32(buf[off:]) }
	field := func(table, slot int) int { // returns absolute offset of field or 0
		vt := table - int(int32(rd32(table)))
		vtLen := int(binary.LittleEndian.Uint16(buf[vt:]))
		if 4+slot*2+2 > vtLen {
			return 0
		}
		fo := int(binary.LittleEndian.Uint16(buf[vt+4+slot*2:]))
		if fo == 0 {
			return 0
		}
		return table + fo
	}
	str := func(table, slot int) string {
		fo := field(table, slot)
		if fo == 0 {
			return ""
		}
		sp := fo + int(rd32(fo))
		n := int(rd32(sp))
		return string(buf[sp+4 : sp+4+n])
	}
	vecLen := func(table, slot int) (int, int) {
		fo := field(table, slot)
		if fo == 0 {
			return 0, 0
		}
		vp := fo + int(rd32(fo))
		return vp, int(rd32(vp))
	}
	root := int(rd32(0))
	title = str(root, 3)
	pagesPos, nPages := vecLen(root, 4)
	if nPages < 1 {
		return title, 0, fmt.Errorf("no pages")
	}
	pageElem := pagesPos + 4
	pageTable := pageElem + int(rd32(pageElem))
	_, nBoxes = vecLen(pageTable, 2)
	return title, nBoxes, nil
}

// ---- WEIF core.wasm: hand-encoded guard(x,y,w,h,pageW,pageH)->i32 ----
// returns 1 iff box fully inside page and w,h>0 ("突出一角就报错" geometry guard)
func buildWasm() []byte {
	if data, err := os.ReadFile("engine/core.wasm"); err == nil && len(data) > 8 {
		return data // Zig-built WEIF core (engine/core.zig)
	}
	leb := func(n uint32) []byte {
		var out []byte
		for {
			c := byte(n & 0x7f)
			n >>= 7
			if n != 0 {
				out = append(out, c|0x80)
			} else {
				return append(out, c)
			}
		}
	}
	sec := func(id byte, payload []byte) []byte {
		return append(append([]byte{id}, leb(uint32(len(payload)))...), payload...)
	}
	// body
	var body []byte
	get := func(i byte) { body = append(body, 0x20, i) }
	c0 := func() { body = append(body, 0x41, 0x00) }
	get(0); c0(); body = append(body, 0x4e) // x>=0
	get(1); c0(); body = append(body, 0x4e) // y>=0
	body = append(body, 0x71)
	get(0); get(2); body = append(body, 0x6a); get(4); body = append(body, 0x4c, 0x71) // x+w<=pw
	get(1); get(3); body = append(body, 0x6a); get(5); body = append(body, 0x4c, 0x71) // y+h<=ph
	get(2); c0(); body = append(body, 0x4a, 0x71) // w>0
	get(3); c0(); body = append(body, 0x4a, 0x71) // h>0
	body = append(body, 0x0b)
	fnBody := append(leb(uint32(len(body)+1)), 0x00) // size + 0 locals
	fnBody = append(fnBody, body...)

	mod := []byte{0x00, 'a', 's', 'm', 0x01, 0x00, 0x00, 0x00}
	mod = append(mod, sec(1, []byte{0x01, 0x60, 0x06, 0x7f, 0x7f, 0x7f, 0x7f, 0x7f, 0x7f, 0x01, 0x7f})...) // type
	mod = append(mod, sec(3, []byte{0x01, 0x00})...)                                                     // func
	mod = append(mod, sec(7, append([]byte{0x01, 0x05}, append([]byte("guard"), 0x00, 0x00)...))...)     // export
	mod = append(mod, sec(10, append([]byte{0x01}, fnBody...))...)                                       // code
	return mod
}

// ---- container ----
func create(path string) error {
	return createWith(path, "UOTX Sample", []Box{
		{1, 1500, 1500, 18000, 1200, 0, "UOTX / WEIF 10003-1(1.1) 样品"},
		{2, 1500, 3000, 18000, 800, 0, "Universal Open Typesetting eXtension"},
		{3, 1500, 4500, 9000, 6000, 1, "[image placeholder]"},
	})
}
func createWith(path, title string, boxes []Box) error {
	files := map[string][]byte{
		"mimetype":            []byte("application/vnd.uotx+zip; weif=10003-1(1.1)"),
		"[Content_Types].xml": []byte(`<?xml version="1.0"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="fb" ContentType="application/vnd.uotx.document+flatbuffers"/><Default Extension="wasm" ContentType="application/wasm"/><Default Extension="svg" ContentType="image/svg+xml"/><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/></Types>`),
		"_rels/.rels":         []byte(`<?xml version="1.0"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="urn:weif:10003-1:document" Target="uotx/document.fb"/><Relationship Id="rId2" Type="urn:weif:10003-1:engine" Target="engine/core.wasm"/><Relationship Id="rId3" Type="urn:weif:10003-1:fallback" Target="fallback/page.svg"/></Relationships>`),
		"uotx/document.fb":    buildDocument(title, boxes),
		"engine/core.wasm":    buildWasm(),
		"fallback/page.svg":   []byte(`<svg xmlns="http://www.w3.org/2000/svg" width="210mm" height="297mm"><text x="15mm" y="20mm">UOTX fallback (no-engine reader)</text></svg>`),
	}
	manifest := map[string]string{}
	for name, data := range files {
		h := sha256.Sum256(data)
		manifest[name] = hex.EncodeToString(h[:])
	}
	mj, _ := json.MarshalIndent(map[string]any{"format": "UOTX", "weif": "10003-1(1.1)", "sha256": manifest}, "", "  ")
	files["META-INF/manifest.json"] = mj

	var buf bytes.Buffer
	buf.Write(magic)
	zw := zip.NewWriter(&buf)
	names := make([]string, 0, len(files))
	for n := range files {
		names = append(names, n)
	}
	sort.Strings(names)
	// mimetype first, stored (OPC/EPUB convention: sniffable without inflate)
	ordered := append([]string{"mimetype"}, func() []string {
		var r []string
		for _, n := range names {
			if n != "mimetype" {
				r = append(r, n)
			}
		}
		return r
	}()...)
	for _, n := range ordered {
		method := uint16(zip.Deflate)
		if n == "mimetype" {
			method = zip.Store
		}
		hdr := &zip.FileHeader{Name: n, Method: method}
		hdr.CRC32 = crc32.ChecksumIEEE(files[n])
		w, err := zw.CreateHeader(hdr)
		if err != nil {
			return err
		}
		if _, err := w.Write(files[n]); err != nil {
			return err
		}
	}
	if err := zw.Close(); err != nil {
		return err
	}
	return os.WriteFile(path, buf.Bytes(), 0o644)
}

func verify(path string) error {
	raw, err := os.ReadFile(path)
	if err != nil {
		return err
	}
	// Dual parallel sets (not shell/core): a complete PDF set may precede
	// the complete UOTX set in the same file. Whichever renderer is
	// triggered reads its own set; WEIF scans for its magic instead of
	// assuming offset 0, PDF readers start at %PDF- and stop at %%EOF.
	// A head beacon MAGIC may sit right behind the PDF magic in the PDF
	// binary comment line (identification only); the payload MAGIC is
	// the one followed by the OPC/ZIP local-file signature PK\x03\x04.
	off := bytes.Index(raw, append(append([]byte{}, magic...), 'P', 'K', 0x03, 0x04))
	if off < 0 {
		return fmt.Errorf("bad UOTX magic header (no MAGIC+PK payload found)")
	}
	if beacon := bytes.Index(raw, magic); beacon >= 0 && beacon < off {
		fmt.Printf("head beacon: UOTX magic at offset %d (behind PDF magic)\n", beacon)
	}
	if off > 0 {
		fmt.Printf("dual file: parallel PDF set at [0,%d), UOTX set at offset %d (neither embeds the other)\n", off, off)
	}
	fmt.Printf("magic OK: %q WEIF 10003-1(1.1), size=%d\n", raw[off:off+4], len(raw))
	zr, err := zip.NewReader(bytes.NewReader(raw[off+16:]), int64(len(raw)-off-16))
	if err != nil {
		return err
	}
	parts := map[string][]byte{}
	for _, f := range zr.File {
		rc, _ := f.Open()
		data, _ := io.ReadAll(rc)
		rc.Close()
		parts[f.Name] = data
		fmt.Printf("  part %-24s %6d B\n", f.Name, len(data))
	}
	title, nBoxes, err := readDocument(parts["uotx/document.fb"])
	if err != nil {
		return err
	}
	fmt.Printf("document.fb: title=%q boxes=%d (FlatBuffers file-id UOTX)\n", title, nBoxes)

	// WEIF sandbox: run engine/core.wasm in wazero, zero imports = zero permission
	ctx := context.Background()
	rt := wazero.NewRuntime(ctx)
	defer rt.Close(ctx)
	mod, err := rt.Instantiate(ctx, parts["engine/core.wasm"])
	if err != nil {
		return fmt.Errorf("wazero instantiate: %w", err)
	}
	guard := mod.ExportedFunction("guard")
	cases := []struct {
		name string
		args []uint64
		want uint64
	}{
		{"inside A4", []uint64{1500, 1500, 18000, 1200, 21000, 29700}, 1},
		{"overflow right by 1 (0.01mm)", []uint64{1500, 1500, 19501, 1200, 21000, 29700}, 0},
		{"zero width", []uint64{0, 0, 0, 100, 21000, 29700}, 0},
	}
	for _, c := range cases {
		res, err := guard.Call(ctx, c.args...)
		if err != nil {
			return err
		}
		status := "PASS"
		if res[0] != c.want {
			status = "FAIL"
		}
		fmt.Printf("  guard %-32s -> %d want %d %s\n", c.name, res[0], c.want, status)
		if res[0] != c.want {
			return fmt.Errorf("guard case %s failed", c.name)
		}
	}
	fmt.Println("VERIFY PASS")
	return nil
}

func main() {
	if len(os.Args) < 3 {
		fmt.Println("usage: uotx create|verify <file.uotx>")
		os.Exit(2)
	}
	var err error
	switch os.Args[1] {
	case "create":
		err = create(os.Args[2])
		if err == nil {
			fmt.Println("created", os.Args[2])
		}
	case "fuse":
		if len(os.Args) < 6 {
			err = fmt.Errorf("usage: uotx fuse <out.uotx> <in.xps> <in.xls> <in.fo>")
			break
		}
		err = fuse(os.Args[2], os.Args[3], os.Args[4], os.Args[5])
	case "verify":
		err = verify(os.Args[2])
	default:
		err = fmt.Errorf("unknown command %s", os.Args[1])
	}
	if err != nil {
		fmt.Fprintln(os.Stderr, "ERROR:", err)
		os.Exit(1)
	}
}
