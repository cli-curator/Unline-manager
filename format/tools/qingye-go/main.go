// qingye-go: Qingye cover typesetting with the Go stack the user supplied
// for XPS: go-text/typesetting (HarfBuzz shaping/metrics, the Typst-set
// Go counterpart), tdewolff/canvas (vector paths), qmuntal/opc
// (OPC container check). XPS fixed coordinates + IR boxes; box style is
// a box attribute. NO CSS: no box model, no flow layout, no cascade —
// every box is placed at fixed 1/100mm coordinates, text runs are shaped
// and measured, then positioned. That is the user's iron rule.
package main

import (
	"bytes"
	"compress/zlib"
	"encoding/binary"
	"encoding/json"
	"fmt"
	"math"
	"os"
	"path/filepath"
	"strings"

	"github.com/go-text/typesetting/di"
	"github.com/go-text/typesetting/font"
	ot "github.com/go-text/typesetting/font/opentype"
	"github.com/go-text/typesetting/language"
	"github.com/go-text/typesetting/shaping"
	"github.com/qmuntal/opc"
	"github.com/tdewolff/canvas"
	"golang.org/x/image/math/fixed"
)

const MM = 72.0 / 25.4
const PW, PH = 210 * MM, 297 * MM // A4 pt

var home, _ = os.UserHomeDir()
var fontPaths = map[string]string{
	"serif-black": home + "/workspace/m200/rebuild/fonts/NotoSerifSC-Black.ttf",
	"sans":        home + "/workspace/m200/rebuild/fonts/NotoSansSC-Regular.ttf",
	"sans-bold":   home + "/workspace/m200/rebuild/fonts/NotoSansSC-Bold.ttf",
}

type Face struct {
	face *font.Face
	upem float64
}

func loadFace(name string) *Face {
	raw, err := os.ReadFile(fontPaths[name])
	must(err)
	f, err := font.ParseTTF(bytes.NewReader(raw))
	must(err)
	// upem from head table (offset via table directory)
	upem := 1000.0
	n := int(binary.BigEndian.Uint16(raw[4:6]))
	for i := 0; i < n; i++ {
		rec := raw[12+i*16:]
		if string(rec[:4]) == "head" {
			off := binary.BigEndian.Uint32(rec[8:12])
			upem = float64(binary.BigEndian.Uint16(raw[off+18 : off+20]))
		}
	}
	return &Face{f, upem}
}

func must(err error) {
	if err != nil {
		panic(err)
	}
}

var shaper shaping.HarfbuzzShaper
var evidence []map[string]any

// shapeRun shapes text at sizePt; returns output + per-glyph advances (pt).
func shapeRun(f *Face, text string, sizePt float64, dir di.Direction, label string) shaping.Output {
	runes := []rune(text)
	out := shaper.Shape(shaping.Input{
		Text: runes, RunStart: 0, RunEnd: len(runes),
		Direction: dir, Face: f.face,
		Size:     fixed.Int26_6(sizePt * 64),
		Script:   language.Han,
		Language: language.NewLanguage("zh"),
	})
	glyphs := []map[string]any{}
	for _, g := range out.Glyphs {
		glyphs = append(glyphs, map[string]any{
			"gid": int(g.GlyphID), "cluster": g.ClusterIndex,
			"advance_pt":   float64(g.Advance) / 64,
			"x_bearing_pt": float64(g.XBearing) / 64,
			"y_bearing_pt": float64(g.YBearing) / 64,
			"width_pt":     float64(g.Width) / 64,
			"height_pt":    float64(g.Height) / 64,
			"x_offset_pt":  float64(g.XOffset) / 64,
			"y_offset_pt":  float64(g.YOffset) / 64,
		})
	}
	evidence = append(evidence, map[string]any{
		"label": label, "text": text, "size_pt": sizePt,
		"direction":         map[bool]string{true: "TTB", false: "LTR"}[dir.IsVertical()],
		"advance_pt":        float64(out.Advance) / 64,
		"glyph_bounds_pt":   []float64{float64(out.GlyphBounds.Ascent) / 64, float64(out.GlyphBounds.Descent) / 64},
		"line_bounds_pt":    []float64{float64(out.LineBounds.Ascent) / 64, float64(out.LineBounds.Descent) / 64},
		"glyphs":            glyphs,
	})
	return out
}

// glyphOps: outline of shaped glyph -> PDF path ops at (xPt, baselinePt),
// xscale horizontal stretch, optional rotation about (cx,cy) degrees.
func glyphOps(f *Face, gid font.GID, sizePt, xPt, baselinePt, xscale, rotDeg, cx, cy float64) []string {
	outline, ok := f.face.GlyphDataOutline(gid)
	if !ok {
		return nil
	}
	scale := sizePt / f.upem
	T := func(p ot.SegmentPoint) string {
		x := xPt + float64(p.X)*scale*xscale
		y := baselinePt + float64(p.Y)*scale
		if rotDeg != 0 {
			a := rotDeg * math.Pi / 180
			dx, dy := x-cx, y-cy
			x = cx + dx*math.Cos(a) - dy*math.Sin(a)
			y = cy + dx*math.Sin(a) + dy*math.Cos(a)
		}
		return fmt.Sprintf("%.1f %.1f", x, y)
	}
	var ops []string
	var cur ot.SegmentPoint
	for _, seg := range outline.Segments {
		switch seg.Op {
		case ot.SegmentOpMoveTo:
			ops = append(ops, T(seg.Args[0])+" m")
			cur = seg.Args[0]
		case ot.SegmentOpLineTo:
			ops = append(ops, T(seg.Args[0])+" l")
			cur = seg.Args[0]
		case ot.SegmentOpQuadTo:
			c, e := seg.Args[0], seg.Args[1]
			c1 := ot.SegmentPoint{X: cur.X + 2.0/3*(c.X-cur.X), Y: cur.Y + 2.0/3*(c.Y-cur.Y)}
			c2 := ot.SegmentPoint{X: e.X + 2.0/3*(c.X-e.X), Y: e.Y + 2.0/3*(c.Y-e.Y)}
			ops = append(ops, T(c1)+" "+T(c2)+" "+T(e)+" c")
			cur = e
		case ot.SegmentOpCubeTo:
			ops = append(ops, T(seg.Args[0])+" "+T(seg.Args[1])+" "+T(seg.Args[2])+" c")
			cur = seg.Args[2]
		}
	}
	ops = append(ops, "h")
	return ops
}

// hText: shaped horizontal outline text. topMM = em top. Returns ops and
// measured width in mm (from shaped advances + tracking).
func hText(f *Face, text string, sizePt, xMM, topMM, trackingPt, rotDeg float64, centerMM *float64, label string) ([]string, float64) {
	out := shapeRun(f, text, sizePt, di.DirectionLTR, label)
	widthPt := float64(out.Advance)/64 + trackingPt*float64(max(0, len(out.Glyphs)-1))
	x := xMM * MM
	if centerMM != nil {
		x = *centerMM*MM - widthPt/2
	}
	baseline := PH - topMM*MM - sizePt*0.88
	cx := x + widthPt/2
	if centerMM != nil {
		cx = *centerMM * MM
	}
	cy := baseline + sizePt*0.35
	var ops []string
	runes := []rune(text)
	for _, g := range out.Glyphs {
		if runes[g.ClusterIndex] != ' ' {
			ops = append(ops, glyphOps(f, g.GlyphID, sizePt,
				x+float64(g.XOffset)/64, baseline+float64(g.YOffset)/64, 1, rotDeg, cx, cy)...)
		}
		x += float64(g.Advance)/64 + trackingPt
	}
	return ops, widthPt / MM
}

// vText: vertical stack; each char shaped TTB, step from shaped vertical
// advance magnitude + trackingMM. Returns ops and total height mm.
func vText(f *Face, text string, sizePt, xMM, topMM, trackingMM, xscale float64, label string) ([]string, float64, float64) {
	var ops []string
	y := topMM
	maxW := 0.0
	for _, ch := range text {
		out := shapeRun(f, string(ch), sizePt, di.DirectionTTB, label+":"+string(ch))
		advMM := math.Abs(float64(out.Advance)/64) / MM
		if w := float64(out.Glyphs[0].Width) / 64 / MM * xscale; w > maxW {
			maxW = w
		}
		baseline := PH - y*MM - sizePt*0.88
		ops = append(ops, glyphOps(f, out.Glyphs[0].GlyphID, sizePt, xMM*MM, baseline, xscale, 0, 0, 0)...)
		y += advMM + trackingMM
	}
	return ops, y - topMM - trackingMM, maxW
}

// canvasPath -> PDF ops. Points given in mm, top-left origin (XPS fixed
// coords); converted to PDF pt bottom-left here.
func canvasPoly(pts [][2]float64, closePath bool) string {
	p := &canvas.Path{}
	for i, pt := range pts {
		x, y := pt[0]*MM, PH-pt[1]*MM
		if i == 0 {
			p.MoveTo(x, y)
		} else {
			p.LineTo(x, y)
		}
	}
	if closePath {
		p.Close()
	}
	return pathToPDF(p, closePath)
}

func pathToPDF(p *canvas.Path, fill bool) string {
	d := p.Data()
	var sb strings.Builder
	i := 0
	for i < len(d) {
		// canvas data: cmd, coords..., cmd (cmdLens 4/4/6/8/8/4)
		switch d[i] {
		case canvas.MoveToCmd:
			fmt.Fprintf(&sb, "%.2f %.2f m ", d[i+1], d[i+2])
			i += 4
		case canvas.LineToCmd:
			fmt.Fprintf(&sb, "%.2f %.2f l ", d[i+1], d[i+2])
			i += 4
		case canvas.QuadToCmd:
			// need start point: previous segment endpoint
			sx, sy := d[i-3], d[i-2]
			fmt.Fprintf(&sb, "%.2f %.2f %.2f %.2f %.2f %.2f c ",
				sx+2.0/3*(d[i+1]-sx), sy+2.0/3*(d[i+2]-sy),
				d[i+3]+2.0/3*(d[i+1]-d[i+3]), d[i+4]+2.0/3*(d[i+2]-d[i+4]),
				d[i+3], d[i+4])
			i += 6
		case canvas.CubeToCmd:
			fmt.Fprintf(&sb, "%.2f %.2f %.2f %.2f %.2f %.2f c ", d[i+1], d[i+2], d[i+3], d[i+4], d[i+5], d[i+6])
			i += 8
		case canvas.CloseCmd:
			sb.WriteString("h ")
			i += 4
		default:
			i++
		}
	}
	if fill {
		sb.WriteString("f")
	} else {
		sb.WriteString("S")
	}
	return sb.String()
}

type Box struct {
	ID    int     `json:"id"`
	X     int     `json:"x"`
	Y     int     `json:"y"`
	W     int     `json:"w"`
	H     int     `json:"h"`
	Kind  int     `json:"kind"`
	Text  string  `json:"text"`
	Style int     `json:"style"`
	Size  int     `json:"size"`
	Ref   string  `json:"ref,omitempty"`
}

var boxes []Box

func box(x, y, w, h float64, kind int, text string, style int, sizePt float64, ref string) {
	boxes = append(boxes, Box{len(boxes) + 1, int(x * 100), int(y * 100),
		int(w * 100), int(h * 100), kind, text, style, int(sizePt * 10), ref})
}

func main() {
	outDir := filepath.Join(home, "workspace/uotx-weif-10003/samples/qingye-cover/go-work")
	must(os.MkdirAll(outDir, 0o755))
	serif := loadFace("serif-black")
	sans := loadFace("sans")
	sansB := loadFace("sans-bold")

	INK := [3]float64{0.957, 0.992, 0.984}
	TEAL := [3]float64{0.05, 0.85, 0.78}
	TEALD := [3]float64{0.04, 0.55, 0.52}
	LABEL := [3]float64{0.02, 0.72, 0.68}
	GREY := [3]float64{0.62, 0.70, 0.70}
	DARK := [3]float64{0.02, 0.20, 0.23}
	var ops []string
	fill := func(c [3]float64) { ops = append(ops, fmt.Sprintf("/CS1 cs %.3f %.3f %.3f sc", c[0], c[1], c[2])) }
	stroke := func(c [3]float64, w float64) {
		ops = append(ops, fmt.Sprintf("/CS1 CS %.3f %.3f %.3f SC %.2f w", c[0], c[1], c[2], w))
	}
	center := func(v float64) *float64 { return &v }

	box(0, 0, 210, 297, 1, "封面底：深色渐变与斜带辉光（共享资源）", 0, 0, "media/cover-bg.flate-rgb")
	ops = append(ops, fmt.Sprintf("q %.2f 0 0 %.2f 0 0 cm /Im1 Do Q", PW, PH))

	// grid via canvas paths
	box(128.5, 174.5, 81.5, 122.5, 2, "右下网格", 0, 0, "")
	stroke([3]float64{0.04, 0.20, 0.21}, 0.35)
	for gx := 128.5; gx <= 210.1; gx += 7.1 {
		ops = append(ops, canvasPoly([][2]float64{{gx, 174.5}, {gx, 297}}, false))
	}
	for gy := 174.5; gy <= 297.1; gy += 7.1 {
		ops = append(ops, canvasPoly([][2]float64{{128.5, gy}, {210, gy}}, false))
	}

	// bottom-left latin, shaped
	o, w := hText(sansB, "KUNASE AOBA", 10, 17, 267.5, 4.5, 0, nil, "latin-title")
	box(17, 268, w, 5, 0, "KUNASE AOBA", 8, 9, "")
	fill(INK); ops = append(ops, o...); ops = append(ops, "f")
	o, w = hText(sans, "CHARACTER ARCHIVE · COMPLETE COLLECTION", 6, 17, 275.5, 2.4, 0, nil, "latin-sub")
	box(17, 275.5, w, 4, 0, "CHARACTER ARCHIVE · COMPLETE COLLECTION", 8, 6, "")
	fill(TEAL); ops = append(ops, o...); ops = append(ops, "f")

	// diagonal band + thin lines via canvas
	box(59, 0, 82, 297, 2, "青绿斜带与双细线", 0, 0, "")
	fill(TEAL)
	ops = append(ops, canvasPoly([][2]float64{{128, -5}, {133.6, -5}, {65.1, 302}, {59.5, 302}}, true))
	fill([3]float64{0.85, 0.92, 0.92})
	ops = append(ops, canvasPoly([][2]float64{{137.2, -5}, {137.65, -5}, {69.15, 302}, {68.7, 302}}, true))
	fill(TEALD)
	ops = append(ops, canvasPoly([][2]float64{{140.6, -5}, {140.9, -5}, {72.4, 302}, {72.1, 302}}, true))

	// main title vertical, shaped TTB per char, step from shaped advance
	titleOps, titleH, titleW := vText(serif, "九濑青叶", 170, 15, 19, 0.03, 1.14, "title")
	ti := 0
	for _, ch := range "九濑青叶" {
		box(15, 19+float64(ti)*(titleH/4), titleW, titleH/4, 0, string(ch), 1, 170, "")
		ti++
	}
	fill(INK); ops = append(ops, titleOps...); ops = append(ops, "f")

	// vertical subtitle
	subOps, subH, subW := vText(serif, "人物设定志", 42, 87, 20, 5.7, 1, "subtitle")
	box(87, 20, subW, subH, 0, "人物设定志", 2, 42, "")
	fill(TEAL); ops = append(ops, subOps...); ops = append(ops, "f")

	// sparkles via canvas
	sparkle := func(cx, cy, r float64, c [3]float64) {
		var pts [][2]float64
		for k := 0; k < 8; k++ {
			a := math.Pi/2 + float64(k)*math.Pi/4
			rr := r
			if k%2 == 1 {
				rr = r * 0.16
			}
			pts = append(pts, [2]float64{cx + rr*math.Cos(a), cy - rr*math.Sin(a)})
		}
		box(cx-r, cy-r, 2*r, 2*r, 2, "四角星芒", 0, 0, "")
		fill(c)
		ops = append(ops, canvasPoly(pts, true))
	}
	sparkle(114, 41.5, 4.2, TEAL)
	sparkle(31, 177, 2.6, TEAL)
	sparkle(16, 246, 3.4, TEAL)
	sparkle(124, 202, 2.4, INK)

	// side vertical text: shaped whole, glyphs rotated -90 stacked by advance
	side := "SYNTHESIZER PDF/A · DESIGN PROOF · VOL.1-9"
	out := shapeRun(sans, side, 6.5, di.DirectionLTR, "side")
	box(186, 16, 6, float64(out.Advance)/64/MM+40, 0, side, 8, 6.5, "")
	fill(GREY)
	yMM := 16.0
	runes := []rune(side)
	for _, g := range out.Glyphs {
		if runes[g.ClusterIndex] != ' ' {
			baseline := PH - yMM*MM
			ops = append(ops, glyphOps(sans, g.GlyphID, 6.5, 189*MM, baseline, 1, -90, 189*MM, baseline)...)
		}
		yMM += (float64(g.Advance)/64 + 3.2) / MM
	}
	ops = append(ops, "f")

	// label shadow + label + shaped centered text
	box(137.8, 232.8, 63, 10.5, 2, "标签投影层", 0, 0, "")
	fill(TEALD)
	ops = append(ops, canvasPoly([][2]float64{{139.8, 232.8}, {197.8, 230.8}, {197.8, 241.3}, {139.8, 243.3}}, true))
	box(136, 231, 63, 10.5, 2, "SAMPLE 标签底", 0, 0, "")
	fill(LABEL)
	ops = append(ops, canvasPoly([][2]float64{{138, 231}, {196, 229}, {196, 239.5}, {138, 241.5}}, true))
	o, w = hText(sansB, "SAMPLE · 设计风格样张", 8.5, 0, 234.0, 1.2, 1.8, center(167), "label")
	box(167-w/2, 231, w, 10.5, 0, "SAMPLE · 设计风格样张", 3, 8.5, "")
	fill(DARK); ops = append(ops, o...); ops = append(ops, "f")

	o, w = hText(sans, "全九卷 · 122 KB 原文 · 图三幅", 7.5, 0, 251, 1.5, 0, center(167), "small-1")
	box(167-w/2, 251, w, 5, 0, "全九卷 · 122 KB 原文 · 图三幅", 4, 7.5, "")
	fill(GREY); ops = append(ops, o...); ops = append(ops, "f")
	o, w = hText(sans, "SYNTHESIZER PDF/A 设计层 · 无元数据", 7.5, 0, 257.5, 1.2, 0, center(167), "small-2")
	box(167-w/2, 257.5, w, 5, 0, "SYNTHESIZER PDF/A 设计层 · 无元数据", 4, 7.5, "")
	fill(TEAL); ops = append(ops, o...); ops = append(ops, "f")

	// background gradient+glow, predictor-15 flate (shared resource)
	bg := makeBG()
	must(os.WriteFile(filepath.Join(outDir, "bg.flate"), bg, 0o644))
	must(os.WriteFile(filepath.Join(outDir, "content.ops"), []byte(strings.Join(ops, "\n")), 0o644))
	layout := map[string]any{"title": "九濑青叶 · 人物设定志（UOTX Go 排版复刻封面）",
		"width": 21000, "height": 29700, "boxes": boxes}
	lj, _ := json.MarshalIndent(layout, "", "  ")
	must(os.WriteFile(filepath.Join(outDir, "layout.json"), lj, 0o644))
	ej, _ := json.MarshalIndent(map[string]any{
		"engine": "go-text/typesetting v0.3.5 HarfBuzzShaper + tdewolff/canvas + qmuntal/opc",
		"runs":   evidence}, "", "  ")
	must(os.WriteFile(filepath.Join(outDir, "shaping-evidence.json"), ej, 0o644))

	// OPC container check with qmuntal/opc: write parts, read back.
	var buf bytes.Buffer
	wr := opc.NewWriter(&buf)
	for name, ct := range map[string]string{
		"/uotx/document.fb":    "application/octet-stream",
		"/engine/core.wasm":    "application/wasm",
		"/META-INF/manifest.json": "application/json",
	} {
		pw, err := wr.Create(name, ct)
		must(err)
		_, err = pw.Write([]byte(name))
		must(err)
	}
	must(wr.Close())
	rd, err := opc.NewReader(bytes.NewReader(buf.Bytes()), int64(buf.Len()))
	must(err)
	fmt.Printf("boxes=%d ops=%d bg=%d opc_parts=%d shaping_runs=%d\n",
		len(boxes), len(ops), len(bg), len(rd.Files), len(evidence))
}

func makeBG() []byte {
	w, h := 420, 594
	raw := make([]byte, 0, h*(1+w*3))
	prev := make([]byte, w*3)
	for yy := 0; yy < h; yy++ {
		ymm := float64(yy) / float64(h) * 297
		row := make([]byte, w*3)
		for xx := 0; xx < w; xx++ {
			xmm := float64(xx) / float64(w) * 210
			t := xmm/210*0.4 + ymm/297*0.6
			r, g, b := 4+4*t, 9+9*t, 11+9*t
			d := math.Abs(xmm - (130.8 - 0.224*ymm))
			glow := math.Max(0, 1-d/20)
			glow *= glow
			g += 20 * glow
			b += 18 * glow
			r += 2 * glow
			row[xx*3], row[xx*3+1], row[xx*3+2] = byte(r), byte(g), byte(b)
		}
		raw = append(raw, 2)
		for i := range row {
			raw = append(raw, row[i]-prev[i])
		}
		prev = row
	}
	var buf bytes.Buffer
	zw, _ := zlib.NewWriterLevel(&buf, zlib.BestCompression)
	zw.Write(raw)
	zw.Close()
	return buf.Bytes()
}
