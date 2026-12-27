package main

// XPS + XLS + XSL-FO triple fusion: three legacy fixed-layout sources
// converge on ONE FlatBuffers Document IR, one geometry guard, one container.
//   XPS  (OPC zip, FixedPage Glyphs, 1/96 inch)  -> boxes
//   XLS  (OLE2/BIFF via extrame/xls, grid)       -> table-cell boxes
//   XSL-FO (fo:block flow, apache/fop semantics) -> text boxes (flow laid out)
// Importers live host-side only; they never enter the WEIF sandbox core.

import (
	"archive/zip"
	"encoding/xml"
	"fmt"
	"io"
	"os"
	"strconv"
	"strings"

	"github.com/extrame/xls"
)

// XPS: FixedPage Width/Height + Glyphs OriginX/OriginY/UnicodeString (1/96")
func importXPS(path string) ([]Box, error) {
	zr, err := zip.OpenReader(path)
	if err != nil {
		return nil, err
	}
	defer zr.Close()
	var boxes []Box
	id := uint32(1000)
	for _, f := range zr.File {
		if !strings.HasSuffix(strings.ToLower(f.Name), ".fpage") &&
			!strings.Contains(strings.ToLower(f.Name), "fixedpage") {
			continue
		}
		rc, _ := f.Open()
		data, _ := io.ReadAll(rc)
		rc.Close()
		dec := xml.NewDecoder(strings.NewReader(string(data)))
		for {
			tok, err := dec.Token()
			if err != nil {
				break
			}
			se, ok := tok.(xml.StartElement)
			if !ok || se.Name.Local != "Glyphs" {
				continue
			}
			attr := map[string]string{}
			for _, a := range se.Attr {
				attr[a.Name.Local] = a.Value
			}
			ox, _ := strconv.ParseFloat(attr["OriginX"], 64)
			oy, _ := strconv.ParseFloat(attr["OriginY"], 64)
			fs, _ := strconv.ParseFloat(attr["FontRenderingEmSize"], 64)
			if fs == 0 {
				fs = 12
			}
			text := attr["UnicodeString"]
			// 1/96 inch -> 1/100 mm : *2540/96
			conv := func(v float64) int32 { return int32(v * 2540.0 / 96.0) }
			boxes = append(boxes, Box{id, conv(ox), conv(oy), conv(float64(len([]rune(text))) * fs * 0.6), conv(fs), 0, "[XPS] " + text})
			id++
		}
	}
	if len(boxes) == 0 {
		return nil, fmt.Errorf("xps: no Glyphs found")
	}
	return boxes, nil
}

// XLS: first sheet, first 8 rows x 4 cols -> grid of table-cell boxes
func importXLS(path string) ([]Box, error) {
	wb, err := xls.Open(path, "utf-8")
	if err != nil {
		return nil, err
	}
	defer wb.Close()
	sheet := wb.GetSheet(0)
	if sheet == nil {
		return nil, fmt.Errorf("xls: no sheet")
	}
	var boxes []Box
	id := uint32(2000)
	rows := int(sheet.MaxRow) + 1
	if rows > 8 {
		rows = 8
	}
	for r := 0; r < rows; r++ {
		row := sheet.Row(r)
		for c := 0; c < 4; c++ {
			v := strings.TrimSpace(row.Col(c))
			if v == "" {
				continue
			}
			boxes = append(boxes, Box{id, int32(1500 + c*4500), int32(r * 700), 4400, 650, 3, "[XLS] " + v})
			id++
		}
	}
	if len(boxes) == 0 {
		return nil, fmt.Errorf("xls: sheet empty")
	}
	return boxes, nil
}

// XSL-FO: fo:block text flow -> stacked text boxes (fop is reference, not runtime)
func importXSL(path string) ([]Box, error) {
	data, err := os.ReadFile(path)
	if err != nil {
		return nil, err
	}
	dec := xml.NewDecoder(strings.NewReader(string(data)))
	var boxes []Box
	id := uint32(3000)
	y := int32(0)
	inBlock := false
	var cur strings.Builder
	for {
		tok, err := dec.Token()
		if err != nil {
			break
		}
		switch t := tok.(type) {
		case xml.StartElement:
			if t.Name.Local == "block" {
				inBlock = true
				cur.Reset()
			}
		case xml.CharData:
			if inBlock {
				cur.Write([]byte(t))
			}
		case xml.EndElement:
			if t.Name.Local == "block" && inBlock {
				text := strings.TrimSpace(cur.String())
				if text != "" {
					boxes = append(boxes, Box{id, 1500, y, 18000, 650, 0, "[XSL-FO] " + text})
					id++
					y += 700
				}
				inBlock = false
			}
		}
	}
	if len(boxes) == 0 {
		return nil, fmt.Errorf("xsl-fo: no fo:block text")
	}
	return boxes, nil
}

// fuse: stack XPS / XLS / XSL sections vertically on one A4 page, clamp to page
func fuse(out, xpsPath, xlsPath, xslPath string) error {
	sections := []struct {
		name string
		fn   func(string) ([]Box, error)
		path string
	}{
		{"XPS", importXPS, xpsPath},
		{"XLS", importXLS, xlsPath},
		{"XSL-FO", importXSL, xslPath},
	}
	var all []Box
	yOff := int32(1200)
	for _, s := range sections {
		boxes, err := s.fn(s.path)
		if err != nil {
			return fmt.Errorf("%s import: %w", s.name, err)
		}
		maxY := int32(0)
		for _, b := range boxes {
			b.Y += yOff
			if b.X+b.W > 19500 {
				b.W = 19500 - b.X
			}
			if b.Y+b.H > 28200 {
				continue // geometry guard territory: drop, never overflow silently in report
			}
			if b.Y+b.H > maxY {
				maxY = b.Y + b.H
			}
			all = append(all, b)
		}
		fmt.Printf("fuse %-6s %d boxes\n", s.name, len(boxes))
		yOff = maxY + 600
	}
	if err := createWith(out, "UOTX XPS+XLS+XSL Fusion", all); err != nil {
		return err
	}
	fmt.Printf("fused %d boxes -> %s\n", len(all), out)
	return verify(out)
}
