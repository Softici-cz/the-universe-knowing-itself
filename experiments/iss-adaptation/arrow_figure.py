"""Static vector figure from the recorded random trials and analytic curves."""
import json
from html import escape
from pathlib import Path

import numpy as np

from arrow_models import relaxation
from arrow_scale import leading

BASE = Path(__file__).resolve().parent / "arrow"
INK, GRAY, LINE = "#102f45", "#495f73", "#d9e3ea"
BLUE, GREEN, RUST = "#225bba", "#007669", "#ba481f"


def figure():
    trials = json.loads((BASE/"trials.json").read_text())["transient"]
    shapes = json.loads((BASE/"scale.json").read_text())["shapes"]
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="1160" height="552" '
             'viewBox="0 0 1160 552" role="img" aria-labelledby="title desc">',
             '<title id="title">When does a short recording reveal its direction?</title>',
             '<desc id="desc">For three noisy exponential measurements, delay reduces accuracy. '
             'The optimal short-window scale ratio depends on the curve shape. '
             'The normalized heights in the second panel do not represent accuracy.</desc>',
             '<rect width="1160" height="552" fill="#ffffff"/>']
    add = parts.append

    def text(x, y, s, size=16, color=INK, bold=False, anchor="start"):
        add(f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" font-family="DejaVu Sans, sans-serif" '
            f'font-size="{size}" font-weight="{700 if bold else 400}" fill="{color}">{escape(s)}</text>')

    def line(x, y, u, v, color=LINE, width=1., dash="none"):
        add(f'<line x1="{x:.2f}" y1="{y:.2f}" x2="{u:.2f}" y2="{v:.2f}" stroke="{color}" '
            f'stroke-width="{width}" stroke-dasharray="{dash}"/>')

    def point(x, y, color, radius=4.8):
        add(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{radius}" stroke="{color}" '
            'stroke-width="2.3" fill="white"/>')

    def curve(x, y, color, dash="none"):
        pts = " ".join(f"{a:.2f},{b:.2f}" for a, b in zip(x, y))
        add(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="3" '
            f'stroke-linejoin="round" stroke-dasharray="{dash}"/>')

    def legend(x, name, color, dash="none"):
        line(x, 109, x+27, 109, color, 3, dash)
        text(x+36, 114, name, 15, color, True)

    text(32, 38, "A   Waiting erases part of the signal", 23, INK, True)
    text(608, 38, "B   The peak depends on the response", 23, INK, True)
    text(32, 72, "Accuracy from three measurements, initial signal / noise = 4", 16, GRAY)
    text(608, 72, "Leading gain divided by each curve’s own maximum", 16, GRAY)
    line(580, 22, 580, 525)
    for x, name, c in ((50, "No wait", BLUE), (201, "1 interval", GREEN), (372, "3 intervals", RUST)):
        legend(x, name, c)
    legend(622, "Exponential", BLUE)
    legend(796, "Power, p = 1", GREEN, "7 4")
    legend(973, "Two rates", RUST)
    a, b, w, top, height = 87, 662, 448, 160, 247
    bottom = top+height
    for tick in range(6):
        y = bottom-height*tick/5
        for x in (a, b):
            line(x, y, x+w, y, GRAY if tick == 0 else LINE)
        text(a-14, y+5, f"{50+10*tick}%", 15, GRAY, anchor="end")
        text(b-14, y+5, f"{tick/5:.1f}", 15, GRAY, anchor="end")
        for x, label in ((a, f"{tick/5:g}"), (b, f"{tick/2:g}")):
            text(x+w*tick/5, bottom+27, label, 15, GRAY, anchor="middle")
    r = np.linspace(0., 1., 251)
    for k, color in ((0, BLUE), (1, GREEN), (3, RUST)):
        p = np.array([relaxation(x, 4., k) for x in r])
        curve(a+w*r, bottom-height*2*(p-.5), color)
        for t in trials:
            if t["delay"] == k and t["signal"] == 4:
                point(a+w*t["r"], bottom-height*2*(t["estimate"]-.5), color, 3.9)
    text(a+w/2, bottom+59, "Retention per interval  r", 17, INK, True, "middle")
    x = np.linspace(.001, 2.5, 401)
    for key, color, style in (("power1", GREEN, "7 4"), ("exp", BLUE, "none"),
                              ("mixture", RUST, "none")):
        peak = shapes[key]["leading_peak"]
        normalized = leading(1/x, key)/peak["value"]
        curve(b+w*x/2.5, bottom-height*normalized, color, style)
        if key != "power1":
            xp = b+w*peak["tau_over_wait"]/2.5
            line(xp, top, xp, bottom, color, 1.3, "4 4")
            point(xp, top, color)
            text(xp, top-13, "2/3" if key == "exp" else "0.973", 15, color, True, "middle")
    text(b+w/2, bottom+59, "Initial slope time / wait", 17, INK, True, "middle")
    text(32, 502, "Lines give exact probabilities for exponential relaxation.", 16, GRAY)
    text(32, 527, "Each circle represents 100,000 clips. Chance is 50%.", 16, GRAY)
    text(608, 502, "For very short intervals the absolute gain tends to zero.", 16, GRAY)
    text(608, 527, "Both single curves peak at 2/3. The mixture peaks later.", 16, GRAY)
    return "\n".join(parts+["</svg>", ""])


if __name__ == "__main__":
    (BASE/"orientation.svg").write_text(figure(), encoding="utf-8")
