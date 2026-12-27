package typeset

import (
	"archive/zip"
	"bytes"
	"encoding/binary"
	"encoding/json"
	"fmt"
	"os"

	"github.com/qmuntal/opc"
)

// DualOptions carries the binary assets the dual assembly needs.
type DualOptions struct {
	ICCPath      string // sRGB ICC profile for the PDF/A output intent
	CoreWasmPath string // engine/core.wasm part for the UOTX set
}

// DualStats reports the assembled dual-set file.
type DualStats struct {
	TotalBytes    int
	PDFSetBytes   int
	UOTXSetBytes  int
	IRBytes       int
	IRSHA256      string
	BeaconOffset  int
	PayloadOffset int
	Parts         []string
}

// RenderDual assembles the dual parallel sets from one layout:
// [PDF set][UOTX set: magic + OPC package], shared tail in the ZIP
// end-of-central-directory comment. Neither set embeds the other.
// Binding mechanism: head beacon, IR SHA-256 parity between XMP and
// manifest, shared tail.
func (e *Engine) RenderDual(lay *Layout, opts DualOptions) ([]byte, *DualStats, error) {
	icc, err := os.ReadFile(opts.ICCPath)
	if err != nil {
		return nil, nil, fmt.Errorf("read ICC profile: %w", err)
	}
	wasm, err := os.ReadFile(opts.CoreWasmPath)
	if err != nil {
		return nil, nil, fmt.Errorf("read core.wasm: %w", err)
	}
	ir := BuildIR(lay)
	irSHA := sha256Hex(ir)
	pdf, xref, err := e.buildPDFSet(lay, irSHA, icc)
	if err != nil {
		return nil, nil, err
	}

	mimetype := []byte("application/vnd.uotx+zip; weif=10003-1(1.1)")
	parts := []struct {
		name, contentType string
		data              []byte
		compression       opc.CompressionOption
	}{
		{"/mimetype", "application/vnd.uotx+zip", mimetype, opc.CompressionNone},
		{"/uotx/document.fb", "application/vnd.uotx.document+flatbuffers", ir, opc.CompressionMaximum},
		{"/engine/core.wasm", "application/wasm", wasm, opc.CompressionMaximum},
	}
	// manifest hashes cover the payload parts; OPC-generated parts
	// ([Content_Types].xml, _rels/.rels, core properties) are
	// produced by the container writer at close.
	manifest := map[string]any{
		"format": "UOTX",
		"weif":   "10003-1(1.1)",
		"title":  lay.Title,
		"engine": "uotx-go-typeset (go-text/typesetting + tdewolff/canvas + qmuntal/opc)",
		"sha256": map[string]string{
			"mimetype":         sha256Hex(mimetype),
			"uotx/document.fb": irSHA,
			"engine/core.wasm": sha256Hex(wasm),
		},
	}
	manifestJSON, _ := json.Marshal(manifest)
	parts = append(parts, struct {
		name, contentType string
		data              []byte
		compression       opc.CompressionOption
	}{"/META-INF/manifest.json", "application/json", manifestJSON, opc.CompressionMaximum})

	var zipBuf bytes.Buffer
	wr := opc.NewWriter(&zipBuf)
	wr.Relationships = []*opc.Relationship{
		{ID: "rId1", Type: "urn:weif:10003-1:document", TargetURI: "uotx/document.fb"},
		{ID: "rId2", Type: "urn:weif:10003-1:engine", TargetURI: "engine/core.wasm"},
	}
	wr.Properties.Title = lay.Title
	wr.Properties.Creator = "UOTX Go typesetting engine (WEIF 10003-1(1.1))"
	var partNames []string
	for _, p := range parts {
		pw, err := wr.CreatePart(&opc.Part{Name: p.name, ContentType: p.contentType}, p.compression)
		if err != nil {
			return nil, nil, fmt.Errorf("create part %s: %w", p.name, err)
		}
		if _, err := pw.Write(p.data); err != nil {
			return nil, nil, err
		}
		partNames = append(partNames, p.name[1:])
	}
	if err := wr.Close(); err != nil {
		return nil, nil, fmt.Errorf("close OPC package: %w", err)
	}

	// The OPC writer always emits Deflate entries; the UOTX profile
	// requires the mimetype part first and stored for sniffing.
	// Re-pack: stored mimetype first, remaining OPC parts copied raw.
	repacked, err := repackStoredMimetype(zipBuf.Bytes(), mimetype)
	if err != nil {
		return nil, nil, err
	}
	zipBuf.Reset()
	zipBuf.Write(repacked)

	// read back through the OPC reader as a container self-check
	rd, err := opc.NewReader(bytes.NewReader(zipBuf.Bytes()), int64(zipBuf.Len()))
	if err != nil {
		return nil, nil, fmt.Errorf("OPC read-back: %w", err)
	}
	partNames = partNames[:0]
	for _, f := range rd.Files {
		partNames = append(partNames, f.Name)
	}

	uotxSet := append(append([]byte{}, Magic...), zipBuf.Bytes()...)
	// shared tail: PDF startxref/%%EOF inside the ZIP EOCD comment
	tail := []byte(fmt.Sprintf("\nstartxref\n%d\n%%%%EOF\n", xref))
	eocd := bytes.LastIndex(uotxSet, []byte("PK\x05\x06"))
	if eocd < 0 {
		return nil, nil, fmt.Errorf("EOCD not found in OPC package")
	}
	if binary.LittleEndian.Uint16(uotxSet[eocd+20:]) != 0 {
		return nil, nil, fmt.Errorf("OPC package already carries a ZIP comment")
	}
	binary.LittleEndian.PutUint16(uotxSet[eocd+20:], uint16(len(tail)))
	dual := append(append(append([]byte{}, pdf...), uotxSet...), tail...)

	stats := &DualStats{
		TotalBytes:    len(dual),
		PDFSetBytes:   len(pdf),
		UOTXSetBytes:  len(uotxSet) + len(tail),
		IRBytes:       len(ir),
		IRSHA256:      irSHA,
		BeaconOffset:  bytes.Index(dual, Magic),
		PayloadOffset: len(pdf),
		Parts:         partNames,
	}
	return dual, stats, nil
}

// repackStoredMimetype rebuilds the OPC zip with the mimetype part
// first and stored (method 0); all other parts are copied with their
// compressed data unchanged.
func repackStoredMimetype(opcZip, mimetype []byte) ([]byte, error) {
	zr, err := zip.NewReader(bytes.NewReader(opcZip), int64(len(opcZip)))
	if err != nil {
		return nil, err
	}
	var buf bytes.Buffer
	zw := zip.NewWriter(&buf)
	hdr := &zip.FileHeader{Name: "mimetype", Method: zip.Store}
	hdr.SetModTime(zr.File[0].Modified)
	mw, err := zw.CreateHeader(hdr)
	if err != nil {
		return nil, err
	}
	if _, err := mw.Write(mimetype); err != nil {
		return nil, err
	}
	for _, f := range zr.File {
		if f.Name == "mimetype" {
			continue
		}
		if err := zw.Copy(f); err != nil {
			return nil, err
		}
	}
	if err := zw.Close(); err != nil {
		return nil, err
	}
	return buf.Bytes(), nil
}
