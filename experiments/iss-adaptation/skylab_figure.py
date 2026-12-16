"""Generate the figure from the recorded results and the historical data."""
import json
from html import escape

import numpy as np

from model import step
from skylab_transfer import BETA, DAYS, HERE, changes, read_table

folder = HERE / "skylab"
result = json.loads((folder / "results.json").read_text())
early = result["forecast_13_14"]
gap = result["reconstruct_13_14"]
navy, teal, red, grey, rule = "#112e44", "#007570", "#b3461f", "#476376", "#dae4ea"
svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1090" height="447" viewBox="0 0 1090 447">',
       '<title>Skylab plasma marker prediction errors and angiotensin I example</title>',
       '<rect width="1090" height="447" fill="white"/>']


def label(x, y, msg, size=15, color=grey, anchor="start", bold=400):
    svg.append(f'<text x="{x:.2f}" y="{y:.2f}" fill="{color}" font-family="DejaVu Sans, sans-serif" '
               f'font-size="{size}" text-anchor="{anchor}" font-weight="{bold}">{escape(msg)}</text>')


def line(x1, y1, x2, y2, color=rule, width=1):
    svg.append(f'<path d="M{x1:.2f} {y1:.2f} L{x2:.2f} {y2:.2f}" stroke="{color}" stroke-width="{width}"/>')


def point(x, y, color, radius=5):
    svg.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{radius}" fill="{color}" stroke="white" stroke-width="1.5"/>')


label(30, 30, "SKYLAB   /   PLASMA CHEMISTRY   /   DAYS 13–14", 14, teal, bold=700)
line(557, 52, 557, 419)
label(30, 67, "Error across 15 markers", 22, navy, bold=700)
label(30, 93, "Mean absolute error in log₂ units. Lower is better.")
for y, task, heading, control in [(137, early, "Forecast from earlier visits", "mean_last_two"),
                                  (282, gap, "Reconstruction using later visits", "bracket_mean")]:
    label(30, y, heading, 16, navy, bold=700)
    for i, (method, name, color) in enumerate([("beta_1.70", "β = 1.70", red),
                                              ("beta_1", "β = 1", grey),
                                              (control, "Two-visit mean", teal)]):
        err = task["MAE"][method]
        end, yy = 160 + err*526, y + 29 + i*31
        label(30, yy+5, name)
        line(160, yy, end, yy, color, 12)
        label(end+10, yy+5, f"{err:.3f}", 15, navy, bold=700)
label(30, 425, "Means use days 3–4 and 5–6 above, 5–6 and 27–30 below.", 14)
label(592, 67, "Why the forecast missed", 22, navy, bold=700)
label(592, 93, "Angiotensin I, log₂ change from preflight")
names, values, _ = read_table()
obs = changes(values)[names.index("Angiotensin I")]
case = early["per_marker"]["Angiotensin I"]
tau = case["tau"]
basis = step(DAYS[:2], tau, BETA)
a = (obs[:2] @ basis) / (basis @ basis)


def xy(day, value):
    return 622 + 29*day, 354 - 40*value


for val in (0, 2, 4, 6):
    x, y = xy(0, val)
    line(x, y, 1014, y)
    label(x-10, y+5, str(val), 14, anchor="end")
for t, caption in [(0, "0"), (3.5, "3–4"), (5.5, "5–6"), (13.5, "13–14")]:
    label(xy(t, 0)[0], 377, caption, 14, anchor="middle")
label(817, 399, "Flight day", 14, navy, "middle", 700)
path = " ".join("%.2f,%.2f" % xy(t, a*step(t, tau, BETA)) for t in np.linspace(0, DAYS[2], 100))
svg.append(f'<polyline points="{path}" fill="none" stroke="{red}" stroke-width="3"/>')
for t, value in zip(DAYS[:3], obs[:3]):
    point(*xy(t, value), teal)
point(*xy(DAYS[2], case["estimate"]["beta_1.70"]), red)
label(973, 137, f'Forecast {case["estimate"]["beta_1.70"]:.2f}', 15, red, "end", 700)
label(1008, 327, f'Observed {obs[2]:.2f}', 15, teal, "end", 700)
label(592, 425, "Teal dots show log₂ ratios of published group means.", 14)
svg.append("</svg>")
(folder / "skylab.svg").write_text("\n".join(svg)+"\n", encoding="utf-8")
