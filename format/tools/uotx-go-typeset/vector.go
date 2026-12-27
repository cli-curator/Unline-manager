package typeset

import (
	"fmt"
	"strings"

	"github.com/tdewolff/canvas"
)

// Vector paths are built with tdewolff/canvas and converted to PDF
// painting operators. Coordinates enter in millimetres with a
// top-left origin (XPS fixed coordinates) and leave in PDF points
// with a bottom-left origin.

// ruleOps builds a horizontal rule as a canvas path.
func ruleOps(xMM, yMM, wMM, pageHMM float64, color [3]float64) string {
	p := &canvas.Path{}
	p.MoveTo(xMM*mmPt, (pageHMM-yMM)*mmPt)
	p.LineTo((xMM+wMM)*mmPt, (pageHMM-yMM)*mmPt)
	return fmt.Sprintf("/CS1 CS %.3f %.3f %.3f SC 0.7 w %s",
		color[0], color[1], color[2], pathToPDF(p, false))
}

// RectOps builds a filled rectangle ornament as a canvas path.
func RectOps(xMM, yMM, wMM, hMM, pageHMM float64, color [3]float64) string {
	p := &canvas.Path{}
	p.MoveTo(xMM*mmPt, (pageHMM-yMM)*mmPt)
	p.LineTo((xMM+wMM)*mmPt, (pageHMM-yMM)*mmPt)
	p.LineTo((xMM+wMM)*mmPt, (pageHMM-yMM-hMM)*mmPt)
	p.LineTo(xMM*mmPt, (pageHMM-yMM-hMM)*mmPt)
	p.Close()
	return fmt.Sprintf("/CS1 cs %.3f %.3f %.3f sc %s",
		color[0], color[1], color[2], pathToPDF(p, true))
}

// pathToPDF converts canvas path data to PDF path operators,
// lowering quadratic segments to cubic form.
func pathToPDF(p *canvas.Path, fill bool) string {
	d := p.Data()
	var sb strings.Builder
	i := 0
	for i < len(d) {
		switch d[i] {
		case canvas.MoveToCmd:
			fmt.Fprintf(&sb, "%.2f %.2f m ", d[i+1], d[i+2])
			i += 4
		case canvas.LineToCmd:
			fmt.Fprintf(&sb, "%.2f %.2f l ", d[i+1], d[i+2])
			i += 4
		case canvas.QuadToCmd:
			sx, sy := d[i-3], d[i-2]
			fmt.Fprintf(&sb, "%.2f %.2f %.2f %.2f %.2f %.2f c ",
				sx+2.0/3*(d[i+1]-sx), sy+2.0/3*(d[i+2]-sy),
				d[i+3]+2.0/3*(d[i+1]-d[i+3]), d[i+4]+2.0/3*(d[i+2]-d[i+4]),
				d[i+3], d[i+4])
			i += 6
		case canvas.CubeToCmd:
			fmt.Fprintf(&sb, "%.2f %.2f %.2f %.2f %.2f %.2f c ",
				d[i+1], d[i+2], d[i+3], d[i+4], d[i+5], d[i+6])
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
