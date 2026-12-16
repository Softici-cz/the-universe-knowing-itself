"""Show the spread of accumulated deviation before each set of forecasts."""
from html import escape
import json
from math import log1p
from pathlib import Path

FOLDER = Path(__file__).resolve().parent/"cumulative"
INK, MUTED, TEAL, ORANGE = "#102f46", "#466073", "#007570", "#aa411f"
ROWS = (("calibration", "Early Skylab"), ("later_skylab", "Later Skylab"),
        ("iss_rna", "ISS plasma RNA"), ("iss_bone", "ISS chemistry"),
        ("iss_cytokines", "ISS cytokines"))


def figure(results, checks):
    event = results["return"]
    h = event["selection"]["area"]["threshold"]
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1090" height="501" viewBox="0 0 1090 501">',
           '<title>Every RNA and cytokine forecast was above the cumulative cutoff</title>',
           '<desc>The calibration threshold gives no low group in two of four tests. '
           'At nominal times the later Skylab maximum is below the plasma RNA minimum.</desc>',
           '<rect width="1090" height="501" fill="white"/>']

    def label(x, y, msg, size=15, color=MUTED, anchor="start", bold=400):
        svg.append(f'<text x="{x:.2f}" y="{y}" text-anchor="{anchor}" font-weight="{bold}" '
                   f'font-size="{size}" fill="{color}" font-family="DejaVu Sans, sans-serif">'
                   f'{escape(msg)}</text>')

    def line(x1, y1, x2, y2, color="#dce6eb", width=1):
        svg.append(f'<path d="M{x1:.2f} {y1} L{x2:.2f} {y2}" stroke="{color}" '
                   f'stroke-width="{width}"/>')

    def pos(a):
        return 226+453*log1p(a)/log1p(380)

    label(30, 40, "Every RNA and cytokine forecast was above the cutoff", 26, INK, bold=700)
    label(30, 70, "Accumulated absolute deviation through the last known visit, in log₂ units × days. Each line spans one set of forecasts.", 15)
    label(30, 121, "Series", 15, INK, bold=700)
    label(pos(h), 121, f"Cutoff {h:.3f}", 15, ORANGE, "middle", 700)
    label(810, 121, "Range", 15, INK, "end", 700)
    label(908, 121, "Below", 15, INK, "end", 700)
    label(1059, 121, "At or above", 15, INK, "end", 700)
    svg.append('<rect x="17" y="136" width="1056" height="49" rx="6" fill="#eff5f8"/>')
    for tick in (0, 1, 3, 10, 30, 100, 300):
        line(pos(tick), 136, pos(tick), 408)
        label(pos(tick), 431, str(tick), 14, anchor="middle")
    for j, (name, title) in enumerate(ROWS):
        y = 161+54*j
        lo, hi = checks[name]["area_range"]
        count = event[name]["counts"]["area"]
        label(30, y+5, title, 16, INK)
        line(pos(lo), y, pos(hi), y, TEAL, 5)
        for edge in (lo, hi):
            svg.append(f'<circle cx="{pos(edge):.2f}" cy="{y}" r="5" fill="{TEAL}"/>')
        label(810, y+5, f"{lo:.2f}–{hi:.2f}", 15, INK, "end")
        label(908, y+5, str(count["low"]), 16, ORANGE if count["low"] == 0 else INK, "end", 700)
        label(1059, y+5, str(count["high"]), 16, INK, "end", 700)
    line(pos(h), 132, pos(h), 408, ORANGE, 2)
    label(30, 476, "Nominal flight dates  ·  Axis scaled by log(1 + exposure)  ·  Early Skylab selected the cutoff  ·  Counts refer to forecasts", 15)
    return "\n".join(svg+["</svg>", ""])


if __name__ == "__main__":
    data = [json.loads((FOLDER/name).read_text(encoding="utf-8")) for name in ("results.json", "checks.json")]
    (FOLDER/"coverage.svg").write_text(figure(*data), encoding="utf-8")
