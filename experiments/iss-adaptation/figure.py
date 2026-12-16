"""Render aggregate diagnostics from the local output of analyze.py."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
result = json.loads((HERE / "results.json").read_text())
s = result["shared"]
e = result["exploratory"]
curve = [(float(k), v-e["monotone_sse_floor"]) for k, v in s["training_sse"].items()]
gap = e["predicted_curve_separation"]
dates = [(int(k), v) for k, v in gap["by_day"].items()]
navy, teal, red, grey = "#112e44", "#007570", "#b3461f", "#476376"
svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="414" viewBox="0 0 1040 414">',
       '<title>OSD-530 model diagnostics</title>',
       '<rect width="1040" height="414" fill="#ffffff"/>']


def label(x, y, msg, size=15, color=grey, anchor="start", bold=400):
    svg.append(f'<text x="{x:.2f}" y="{y:.2f}" fill="{color}" font-family="DejaVu Sans, sans-serif" '
               f'font-size="{size}" text-anchor="{anchor}" font-weight="{bold}">{msg}</text>')


def line(x1, y1, x2, y2, color="#d4e1e6"):
    svg.append(f'<path d="M{x1:.2f} {y1:.2f} L{x2:.2f} {y2:.2f}" stroke="{color}" fill="none"/>')


def plot(left, data, xticks, yticks, selected, title, unit, axis, note, key):
    x = lambda v: left + (v - xticks[0]) * 406 / (xticks[-1] - xticks[0])
    y = lambda v: 312 - v * 193 / yticks[-1]
    label(left-47, 64, title, 21, navy, bold=700)
    label(left-47, 90, unit)
    for v in yticks:
        line(left, y(v), left+406, y(v))
        label(left-10, y(v)+5, f"{v:g}", 14, anchor="end")
    for v in xticks:
        label(x(v), 337, f"{v:g}", 14, anchor="middle")
    path = " ".join(f"{x(a):.2f},{y(b):.2f}" for a, b in data)
    svg.append(f'<polyline points="{path}" fill="none" stroke="{teal}" stroke-width="3.5"/>')
    h = y(min(data, key=lambda pair: abs(pair[0] - selected))[1])
    line(x(selected), h, x(selected), 312, red)
    svg.append(f'<circle cx="{x(selected):.2f}" cy="{h:.2f}" r="5" fill="{red}"/>')
    label(x(selected), h-25, key, 15, red, "middle", 700)
    label(left+203, 362, axis, 15, navy, "middle", 700)
    label(left-47, 395, note, 14)


label(31, 28, "OSD-530   /   GROUP FORECASTS   /   6 ASTRONAUTS", 14, teal, bold=700)
line(520, 48, 520, 398)
plot(78, curve, [.5, .75, 1, 1.25, 1.5, 1.75, 2], [0, .4, .8, 1.2, 1.6], s["beta"],
     "Many shapes fit almost equally well", "Training squared error above the monotone minimum",
     "Common shape (β)", "The shallow minimum limits precision.", f'β = {s["beta"]:.2f}')
plot(596, dates, [5, 10, 15, 20, 25, 30], [0, .05, .1, .15, .2, .25, .3], gap["day_between_first_two_visits"],
     "When do the fitted curves differ?", "RMS gap across panels (log₂ units)",
     "Nominal flight day", "Lines show model differences between the first two visits.",
     f'Day {gap["day_between_first_two_visits"]}')
svg.append("</svg>")
(HERE / "diagnostics.svg").write_text("\n".join(svg)+"\n")
