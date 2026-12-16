"""Draw the day-60 obstruction and frozen comparison using the stored numbers."""
import json
from html import escape

import numpy as np

from compare_reference import FOLDER, common


def figure():
    fit = json.loads((FOLDER/"checks.json").read_text())["two_tables"]
    extra = json.loads((FOLDER/"transfer.json").read_text())["okada"]
    series = common()
    navy, gray, blue, red, green = "#122e48", "#49647c", "#145c9e", "#b54323", "#007667"
    grid = "#dbe6ed"
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1160" height="570" viewBox="0 0 1160 570">',
           '<title>What the common weights can achieve</title>',
           '<desc>The two day-60 losses cross at 1.399 times their separate benchmarks. '
           'In a further study the combined loss ratio is just below one, '
           'while the separate dates all exceed one.</desc>',
           '<rect width="1160" height="570" fill="white"/>']

    def label(x, y, msg, size=15, color=navy, align="start", bold=400):
        svg.append(f'<text x="{x:.2f}" y="{y}" text-anchor="{align}" font-size="{size}" '
                   f'font-family="DejaVu Sans, sans-serif" font-weight="{bold}" '
                   f'fill="{color}">{escape(msg)}</text>')

    def line(x, y, x1, y1, color=grid, width=1, dash="none"):
        svg.append(f'<path d="M{x:.2f} {y:.2f}L{x1:.2f} {y1:.2f}" stroke="{color}" '
                   f'stroke-width="{width}" stroke-dasharray="{dash}"/>')

    def dot(x, y, color):
        svg.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="6.5" '
                   f'stroke="white" stroke-width="1.5" fill="{color}"/>')

    label(30, 43, "When do common weights improve the forecast?", 28, bold=700)
    label(30, 77, "Error ratio = mean absolute error divided by the lower error of two simple forecasts.", 18, gray)
    line(30, 97, 1130, 97)
    line(579, 117, 579, 476)
    label(30, 137, "Day 60 in two earlier tables", 20, bold=700)
    label(30, 165, "The remaining weight goes to day 30.", 15, gray)
    label(610, 137, "Frozen weights in a further study", 20, bold=700)
    label(610, 165, "Okada et al. · 20 series at each target date", 15, gray)
    def x(v):
        return 81+v*890

    def y(v):
        return 410-(v-1)*102

    for value in (1., 1.5, 2., 2.5, 3.):
        line(81, y(value), 526, y(value), gray if value == 1 else grid)
        label(68, y(value)+5, f"{value:.1f}", 14, gray, "end")
    for value in np.linspace(0, .5, 6):
        label(x(value), 436, f"{value:.0%}", 14, gray, "middle")
    label(304, 469, "Weight on the day-15 measurement", 15, gray, "middle")
    for key, color in (("iss_cytokines", blue), ("vitaminK2011", red)):
        a, b, c = series[key][0][:, :3].T
        base = min(abs(b-c).sum(), abs(.5*(a+b)-c).sum())
        w = np.linspace(0, .5, 301)
        relative = abs(b+w[:, None]*(a-b)-c).sum(axis=1)/base
        points = " ".join(f"{x(u):.2f},{y(v):.2f}" for u, v in zip(w, relative))
        svg.append(f'<polyline points="{points}" fill="none" stroke="{color}" stroke-width="3"/>')
    label(345, 252, "Vitamin K", 15, red, "middle", 700)
    label(433, 373, "Cytokines", 15, blue, "middle", 700)
    u, r = fit["day15_weight"], fit["combination"][0]
    line(x(u), y(r), x(u), 410, navy, 1, "4 3")
    dot(x(u), y(r), navy)
    label(x(u)-46, 283, f"{r:.3f} at {u:.1%}", 15, navy, "start", 700)
    line(x(u)+1, y(r)-9, x(u)+12, 290, navy)
    scale = lambda v: 745+1000*(v-.95)
    for v in (1., 1.1, 1.2):
        line(scale(v), 210, scale(v), 414, gray if v == 1 else grid, 1.5)
        label(scale(v), 436, f"{v:.1f}", 14, gray, "middle")
    for j, (name, entry) in enumerate([("Combined", extra["all"])]
                                      +[(f"Day {d}", v) for d, v in extra["day"].items()]):
        v = entry["ratio"]
        y1 = 224+j*58
        color = green if v < 1 else red
        label(610, y1+5, name, 16, navy, bold=700 if not j else 400)
        line(scale(1), y1, scale(v), y1, color, 3)
        dot(scale(v), y1, color)
        label(1125, y1+5, f"{v:.4f}", 16, color, "end", 700)
    label(872, 469, "Lower than 1 favors common weights", 15, gray, "middle")
    line(30, 489, 1130, 489)
    label(30, 519, "The benchmark uses the latest value or the average of the last two. The better choice can vary by day.", 16)
    label(30, 547, "The combined comparison chooses one benchmark for all dates. Each separate comparison chooses its own.", 15, gray)
    return "\n".join(svg+["</svg>", ""])


if __name__ == "__main__":
    (FOLDER/"weights.svg").write_text(figure(), encoding="utf-8")
