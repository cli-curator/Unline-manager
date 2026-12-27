package typeset

import (
	"bytes"
	"compress/zlib"
	"crypto/md5"
	"crypto/sha256"
	"encoding/hex"
	"fmt"
	"sort"
	"strings"

	"github.com/go-text/typesetting/font"
	tdfont "github.com/tdewolff/font"
)

// Magic is the 16-byte UOTX payload magic. In the PDF set it also
// appears as a head beacon at offset 14, immediately behind the PDF
// binary comment marker; the beacon is identification only and is
// not followed by a ZIP signature.
var Magic = []byte{'U', 'O', 'T', 'X', 0, 1, 1, 0, 'W', 'E', 'I', 'F', 0x10, 3, 0, 1}

type subsetFont struct {
	resource string // /F1, /F2 ...
	baseName string
	bytes    []byte
	cidOf    map[uint32]uint16 // original GID -> CID
	widths   map[uint16]int
	toUni    map[uint16]rune
	bbox     [4]int
}

// subset builds an embedded subset for one registered font covering
// the glyphs used in the layout, via tdewolff/font.
func (e *Engine) subset(name string, lay *Layout) (*subsetFont, error) {
	ff := e.fonts[name]
	used := map[uint32]rune{0: 0}
	for _, pg := range lay.Pages {
		for _, ln := range pg.Lines {
			if ln.Font != name {
				continue
			}
			for _, g := range ln.Glyphs {
				if _, ok := used[g.GID]; !ok {
					used[g.GID] = g.Rune
				}
			}
		}
	}
	gids := make([]uint16, 0, len(used))
	for gid := range used {
		gids = append(gids, uint16(gid))
	}
	sort.Slice(gids, func(i, j int) bool { return gids[i] < gids[j] })
	sfnt, err := tdfont.ParseSFNT(ff.raw, ff.index)
	if err != nil {
		return nil, fmt.Errorf("parse font for subset %s: %w", name, err)
	}
	sub, err := sfnt.Subset(gids, tdfont.SubsetOptions{Tables: tdfont.KeepPDFTables})
	if err != nil {
		return nil, fmt.Errorf("subset font %s: %w", name, err)
	}
	sf := &subsetFont{
		baseName: "ABCDEE+" + strings.ReplaceAll(name, " ", ""),
		bytes:    sub.Write(),
		cidOf:    map[uint32]uint16{},
		widths:   map[uint16]int{},
		toUni:    map[uint16]rune{},
	}
	for i, gid := range gids {
		cid := uint16(i)
		sf.cidOf[uint32(gid)] = cid
		adv := ff.face.HorizontalAdvance(font.GID(gid))
		sf.widths[cid] = int(float64(adv) * 1000 / ff.upem)
		if r := used[uint32(gid)]; r != 0 {
			sf.toUni[cid] = r
		}
	}
	ext, _ := ff.face.FontHExtents()
	_ = ext
	sf.bbox = [4]int{-200, -300, 1200, 1200}
	return sf, nil
}

func flate(b []byte) []byte {
	var buf bytes.Buffer
	zw, _ := zlib.NewWriterLevel(&buf, zlib.BestCompression)
	zw.Write(b)
	zw.Close()
	return buf.Bytes()
}

func xmlEscape(s string) string {
	r := strings.NewReplacer("&", "&amp;", "<", "&lt;", ">", "&gt;")
	return r.Replace(s)
}

// buildPDFSet renders the PDF set: PDF/A-3b, embedded subset fonts,
// ICC output intent, compact XMP carrying the IR SHA-256 binding,
// head beacon at offset 14. Returns bytes and the xref offset.
func (e *Engine) buildPDFSet(lay *Layout, irSHA string, icc []byte) ([]byte, int, error) {
	// collect fonts in deterministic order
	fontNames := []string{}
	seen := map[string]bool{}
	for _, pg := range lay.Pages {
		for _, ln := range pg.Lines {
			if !seen[ln.Font] {
				seen[ln.Font] = true
				fontNames = append(fontNames, ln.Font)
			}
		}
	}
	sort.Strings(fontNames)
	subs := map[string]*subsetFont{}
	for i, name := range fontNames {
		sf, err := e.subset(name, lay)
		if err != nil {
			return nil, 0, err
		}
		sf.resource = fmt.Sprintf("F%d", i+1)
		subs[name] = sf
	}

	// content streams
	pageContents := make([][]byte, len(lay.Pages))
	for pi, pg := range lay.Pages {
		var ops []string
		for _, v := range pg.Vectors {
			ops = append(ops, v.PDFOps)
		}
		for _, ln := range pg.Lines {
			sf := subs[ln.Font]
			baselinePt := (pg.HeightMM - ln.BaselineMM) * mmPt
			ops = append(ops, fmt.Sprintf("/CS1 cs %.3f %.3f %.3f sc BT /%s %.2f Tf",
				ln.Color[0], ln.Color[1], ln.Color[2], sf.resource, ln.SizePt))
			for _, g := range ln.Glyphs {
				if g.Rune == ' ' {
					continue
				}
				cid := sf.cidOf[g.GID]
				ops = append(ops, fmt.Sprintf("1 0 0 1 %.2f %.2f Tm <%04X> Tj",
					g.XMM*mmPt, baselinePt, cid))
			}
			ops = append(ops, "ET")
		}
		pageContents[pi] = flate([]byte(strings.Join(ops, "\n")))
	}

	xmp := fmt.Sprintf(`<?xpacket begin="\ufeff" id="W5M0MpCehiHzreSzNTczkc9d"?>
<x:xmpmeta xmlns:x="adobe:ns:meta/"><rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">
<rdf:Description rdf:about="" xmlns:pdfaid="http://www.aiim.org/pdfa/ns/id/"><pdfaid:part>3</pdfaid:part><pdfaid:conformance>B</pdfaid:conformance></rdf:Description>
<rdf:Description rdf:about="" xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:title><rdf:Alt><rdf:li xml:lang="x-default">%s</rdf:li></rdf:Alt></dc:title></rdf:Description>
<rdf:Description rdf:about="" xmlns:pdf="http://ns.adobe.com/pdf/1.3/"><pdf:Producer>UOTX Go typesetting engine (WEIF 10003-1(1.1))</pdf:Producer></rdf:Description>
<rdf:Description rdf:about="" xmlns:uotx="urn:weif:10003-1:uotx"><uotx:irSha256>%s</uotx:irSha256></rdf:Description>
<rdf:Description rdf:about="" xmlns:pdfaExtension="http://www.aiim.org/pdfa/ns/extension/" xmlns:pdfaSchema="http://www.aiim.org/pdfa/ns/schema#" xmlns:pdfaProperty="http://www.aiim.org/pdfa/ns/property#"><pdfaExtension:schemas><rdf:Bag><rdf:li rdf:parseType="Resource"><pdfaSchema:schema>UOTX</pdfaSchema:schema><pdfaSchema:namespaceURI>urn:weif:10003-1:uotx</pdfaSchema:namespaceURI><pdfaSchema:prefix>uotx</pdfaSchema:prefix><pdfaSchema:property><rdf:Seq><rdf:li rdf:parseType="Resource"><pdfaProperty:name>irSha256</pdfaProperty:name><pdfaProperty:valueType>Text</pdfaProperty:valueType><pdfaProperty:category>internal</pdfaProperty:category><pdfaProperty:description>SHA-256 of shared IR</pdfaProperty:description></rdf:li></rdf:Seq></pdfaSchema:property></rdf:li></rdf:Bag></pdfaExtension:schemas></rdf:Description>
</rdf:RDF></x:xmpmeta>
<?xpacket end="w"?>`, xmlEscape(lay.Title), irSHA)

	// object allocation
	type obj struct{ body []byte }
	var objs []*obj
	add := func(body []byte) int {
		objs = append(objs, &obj{body})
		return len(objs)
	}
	catalogID := add(nil)
	pagesID := add(nil)
	pageIDs := make([]int, len(lay.Pages))
	contentIDs := make([]int, len(lay.Pages))
	for i := range lay.Pages {
		pageIDs[i] = add(nil)
		contentIDs[i] = add(nil)
	}
	fontObjIDs := map[string][4]int{} // fontfile, descriptor, cidfont, type0 + touni in second pass
	toUniIDs := map[string]int{}
	for _, name := range fontNames {
		fontObjIDs[name] = [4]int{add(nil), add(nil), add(nil), add(nil)}
		toUniIDs[name] = add(nil)
	}
	iccID := add(nil)
	csID := add(nil)
	xmpID := add(nil)
	infoID := add(nil)

	kids := make([]string, len(pageIDs))
	for i, id := range pageIDs {
		kids[i] = fmt.Sprintf("%d 0 R", id)
	}
	objs[catalogID-1].body = []byte(fmt.Sprintf(
		"<< /Type /Catalog /Pages %d 0 R /Metadata %d 0 R /OutputIntents [<< /Type /OutputIntent /S /GTS_PDFA1 /OutputConditionIdentifier (sRGB IEC61966-2.1) /Info (sRGB IEC61966-2.1) /DestOutputProfile %d 0 R >>] >>",
		pagesID, xmpID, iccID))
	objs[pagesID-1].body = []byte(fmt.Sprintf("<< /Type /Pages /Kids [%s] /Count %d >>",
		strings.Join(kids, " "), len(pageIDs)))

	fontRes := make([]string, 0, len(fontNames))
	for _, name := range fontNames {
		fontRes = append(fontRes, fmt.Sprintf("/%s %d 0 R", subs[name].resource, fontObjIDs[name][3]))
	}
	for i, pg := range lay.Pages {
		objs[pageIDs[i]-1].body = []byte(fmt.Sprintf(
			"<< /Type /Page /Parent %d 0 R /MediaBox [0 0 %.2f %.2f] /Resources << /Font << %s >> /ColorSpace << /CS1 %d 0 R >> >> /Contents %d 0 R >>",
			pagesID, pg.WidthMM*mmPt, pg.HeightMM*mmPt, strings.Join(fontRes, " "), csID, contentIDs[i]))
		c := pageContents[i]
		objs[contentIDs[i]-1].body = append(
			[]byte(fmt.Sprintf("<< /Length %d /Filter /FlateDecode >>\nstream\n", len(c))),
			append(c, []byte("\nendstream")...)...)
	}
	for _, name := range fontNames {
		sf := subs[name]
		ids := fontObjIDs[name]
		fc := flate(sf.bytes)
		objs[ids[0]-1].body = append(
			[]byte(fmt.Sprintf("<< /Length %d /Filter /FlateDecode /Length1 %d >>\nstream\n", len(fc), len(sf.bytes))),
			append(fc, []byte("\nendstream")...)...)
		objs[ids[1]-1].body = []byte(fmt.Sprintf(
			"<< /Type /FontDescriptor /FontName /%s /Flags 4 /FontBBox [%d %d %d %d] /ItalicAngle 0 /Ascent 880 /Descent -120 /CapHeight 700 /StemV 80 /FontFile2 %d 0 R >>",
			sf.baseName, sf.bbox[0], sf.bbox[1], sf.bbox[2], sf.bbox[3], ids[0]))
		var wparts []string
		cids := make([]int, 0, len(sf.widths))
		for cid := range sf.widths {
			cids = append(cids, int(cid))
		}
		sort.Ints(cids)
		for _, cid := range cids {
			wparts = append(wparts, fmt.Sprintf("%d [%d]", cid, sf.widths[uint16(cid)]))
		}
		objs[ids[2]-1].body = []byte(fmt.Sprintf(
			"<< /Type /Font /Subtype /CIDFontType2 /BaseFont /%s /CIDSystemInfo << /Registry (Adobe) /Ordering (Identity) /Supplement 0 >> /FontDescriptor %d 0 R /DW 1000 /W [%s] /CIDToGIDMap /Identity >>",
			sf.baseName, ids[1], strings.Join(wparts, " ")))
		objs[ids[3]-1].body = []byte(fmt.Sprintf(
			"<< /Type /Font /Subtype /Type0 /BaseFont /%s /Encoding /Identity-H /DescendantFonts [%d 0 R] /ToUnicode %d 0 R >>",
			sf.baseName, ids[2], toUniIDs[name]))
		// ToUnicode CMap
		pairs := make([]int, 0, len(sf.toUni))
		for cid := range sf.toUni {
			pairs = append(pairs, int(cid))
		}
		sort.Ints(pairs)
		var cmap strings.Builder
		cmap.WriteString("/CIDInit /ProcSet findresource begin\n12 dict begin\nbegincmap\n" +
			"/CIDSystemInfo << /Registry (Adobe) /Ordering (UCS) /Supplement 0 >> def\n" +
			"/CMapName /Adobe-Identity-UCS def\n/CMapType 2 def\n" +
			"1 begincodespacerange\n<0000> <FFFF>\nendcodespacerange\n")
		for s := 0; s < len(pairs); s += 100 {
			end := s + 100
			if end > len(pairs) {
				end = len(pairs)
			}
			fmt.Fprintf(&cmap, "%d beginbfchar\n", end-s)
			for _, cid := range pairs[s:end] {
				fmt.Fprintf(&cmap, "<%04X> <%04X>\n", cid, sf.toUni[uint16(cid)])
			}
			cmap.WriteString("endbfchar\n")
		}
		cmap.WriteString("endcmap\nCMapName currentdict /CMap defineresource pop\nend\nend\n")
		tc := flate([]byte(cmap.String()))
		objs[toUniIDs[name]-1].body = append(
			[]byte(fmt.Sprintf("<< /Length %d /Filter /FlateDecode >>\nstream\n", len(tc))),
			append(tc, []byte("\nendstream")...)...)
	}
	ic := flate(icc)
	objs[iccID-1].body = append(
		[]byte(fmt.Sprintf("<< /Length %d /Filter /FlateDecode /N 3 >>\nstream\n", len(ic))),
		append(ic, []byte("\nendstream")...)...)
	objs[csID-1].body = []byte(fmt.Sprintf("[/ICCBased %d 0 R]", iccID))
	objs[xmpID-1].body = append(
		[]byte(fmt.Sprintf("<< /Type /Metadata /Subtype /XML /Length %d >>\nstream\n", len(xmp))),
		append([]byte(xmp), []byte("\nendstream")...)...)
	titleEsc := strings.NewReplacer("\\", "\\\\", "(", "\\(", ")", "\\)").Replace(lay.Title)
	// Info title with non-ASCII: use UTF-16BE hex string
	var tb bytes.Buffer
	tb.Write([]byte{0xFE, 0xFF})
	for _, r := range lay.Title {
		tb.WriteByte(byte(r >> 8))
		tb.WriteByte(byte(r))
	}
	_ = titleEsc
	objs[infoID-1].body = []byte(fmt.Sprintf(
		"<< /Title <%s> /Producer (UOTX Go typesetting engine \\(WEIF 10003-1\\(1.1\\)\\)) >>",
		hex.EncodeToString(tb.Bytes())))

	var out bytes.Buffer
	out.WriteString("%PDF-1.7\n%\xe2\xe3\xcf\xd3")
	out.Write(Magic) // head beacon at offset 14
	out.WriteString("\n")
	offsets := make([]int, len(objs))
	for i, o := range objs {
		offsets[i] = out.Len()
		fmt.Fprintf(&out, "%d 0 obj\n", i+1)
		out.Write(o.body)
		out.WriteString("\nendobj\n")
	}
	xref := out.Len()
	fmt.Fprintf(&out, "xref\n0 %d\n0000000000 65535 f \n", len(objs)+1)
	for _, off := range offsets {
		fmt.Fprintf(&out, "%010d 00000 n \n", off)
	}
	docid := md5.Sum([]byte(irSHA))
	fmt.Fprintf(&out, "trailer\n<< /Size %d /Root %d 0 R /Info %d 0 R /ID [<%s><%s>] >>\nstartxref\n%d\n%%%%EOF\n",
		len(objs)+1, catalogID, infoID, hex.EncodeToString(docid[:]), hex.EncodeToString(docid[:]), xref)
	return out.Bytes(), xref, nil
}

func sha256Hex(b []byte) string {
	h := sha256.Sum256(b)
	return hex.EncodeToString(h[:])
}
