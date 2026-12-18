"""Plot measured performance separately from the worst-case memory guarantee."""
import json
from html import escape
from math import log2, pi, sqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent/"calibration"
INK, MUTED, GRID = "#142e40", "#425d6c", "#d9e3ea"
BLUE, GREEN, RUST = "#2357b7", "#007570", "#b94720"


def draw():
    trials = json.loads((HERE/"trials.json").read_text())["data"]["walk"]
    rows = json.loads((HERE/"scaling.json").read_text())
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1180" height="578" '
           'viewBox="0 0 1180 578" role="img" aria-labelledby="title description">',
           '<title id="title">Two limits on the arrow of time</title>',
           '<desc id="description">More samples can identify time direction with a fixed role bit '
           'in driven rings. In the worst case the fraction of advantage retained by a small '
           'calibration message falls like the inverse square root of the number of assignments.</desc>',
           '<rect width="1180" height="578" fill="#ffffff"/>']
    add = svg.append

    def text(x, y, label, size=16, color=INK, bold=False, align="start"):
        add(f'<text x="{x:.2f}" y="{y:.2f}" font-family="DejaVu Sans,sans-serif" fill="{color}" '
            f'font-size="{size}" font-weight="{700 if bold else 400}" text-anchor="{align}">'
            f'{escape(label)}</text>')

    def line(x1, y1, x2, y2, color=GRID, width=1.):
        add(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" '
            f'stroke="{color}" stroke-width="{width}"/>')

    def poly(points, color, width=3.):
        coords = " ".join(f"{x:.2f},{y:.2f}" for x, y in points)
        add(f'<polyline points="{coords}" fill="none" stroke="{color}" '
            f'stroke-width="{width}" stroke-linejoin="round"/>')

    def legend(x, label, color):
        line(x, 109, x+27, 109, color, 3.)
        text(x+36, 114, label, 15, color, True)

    text(32, 38, "A   More time with one role bit", 23, INK, True)
    text(621, 38, "B   The worst case for a fixed budget", 23, INK, True)
    text(32, 74, "Playback accuracy when one ring has a drive", 17, MUTED)
    text(621, 74, "Fraction of the labeled advantage that can be retained", 17, MUTED)
    line(590, 21, 590, 552)
    left, right, width = 87, 678, 452

    def y1(p):
        return 410-510*(p-.5)

    def y2(v):
        return 410-425*v

    def x1(n):
        return left+width*n/100

    def x2(n):
        return right+width*(log2(n)-4)/6

    for j in range(6):
        y = y1(.5+j/10)
        line(left, y, left+width, y, GRID if j else MUTED)
        text(left-12, y+5, f"{50+10*j}%", 15, MUTED, align="end")
        text(x1(20*j), 437, str(20*j), 15, MUTED, align="middle")
    for j in range(7):
        y = y2(j/10)
        line(right, y, right+width, y, GRID if j else MUTED)
        text(right-12, y+5, f"{10*j}%", 15, MUTED, align="end")
        text(x2(16*2**j), 437, str(16*2**j), 15, MUTED, align="middle")
    for j, (m, color) in enumerate(((4, GREEN), (64, BLUE), (4096, RUST))):
        legend(48+160*j, f"{m:,} rings", color)
        dots = [(int(n), data["results"][str(m)]["posterior"]) for n, data in trials.items()]
        poly([(x1(n), y1(p)) for n, p in dots], color)
        for n, p in dots:
            add(f'<circle cx="{x1(n):.2f}" cy="{y1(p):.2f}" r="4.3" stroke="{color}" '
                f'stroke-width="2.4" fill="white"><title>{m} rings, {n} steps, {p:.2%}</title></circle>')
    for i, (k, color) in enumerate(((2, RUST), (4, BLUE), (8, GREEN))):
        legend(655+157*i, ["1 bit", "2 bits", "3 bits"][i], color)
        poly([(x2(16*2**(j/32)), y2(sqrt(2*(k-1)/(pi*16*2**(j/32))))) for j in range(193)], color, 2.7)
        for r in rows:
            if r["messages"] != k:
                continue
            n = r["roles"]
            lo, hi = r["balanced_code_lower"], r["balanced_process_upper"]
            x = x2(n)
            add(f'<g><title>{n} roles, {k} messages, {lo:.3%} to {hi:.3%}</title>')
            line(x, y2(lo), x, y2(hi), color, 2)
            for y in (y2(lo), y2(hi)):
                line(x-4, y, x+4, y, color, 2)
            add("</g>")
    text(left+width/2, 470, "Observed transitions", 17, INK, True, "middle")
    text(right+width/2, 470, "Possible role assignments", 17, INK, True, "middle")
    text(32, 511, "Each point averages 5,000 simulated records. The bit", 16, MUTED)
    text(32, 537, "stores the drive sign. The observer must find its effect.", 16, MUTED)
    text(621, 511, "The lines show the large-system prediction. Bars bound", 16, MUTED)
    text(621, 537, "the finite optimum when hidden roles erase the arrow.", 16, MUTED)
    return "\n".join(svg+["</svg>", ""])


if __name__ == "__main__":
    (HERE/"memory.svg").write_text(draw(), encoding="utf-8")
