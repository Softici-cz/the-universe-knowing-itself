"""Generate the design-only figure. No outcome values enter the calculation."""
from html import escape
from pathlib import Path

import numpy as np

from activation_bounds import leverage_peak
from delayed import PENALTY, SCALES

NAVY, GRID, GREY = "#122e45", "#d9e4e8", "#456175"
COLORS = ("#00766d", "#b4411f", "#53489e")


def correction(t, d, tau):
    """Multiplier of the last residual when only the last visit follows onset."""
    x = -np.expm1(-t/tau)
    r = (len(t)-1)*PENALTY
    a = r+x[:-1] @ x[:-1]
    w, z = -np.expm1(-(t[-2:, None]-d)/SCALES[1])
    return w*(z-x[-1]*x[-2]*w/a)/(r+(1-x[-2]**2/a)*w**2)


def figure():
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1060" height="510" viewBox="0 0 1060 510">',
           '<title>How the last training visit moves the apparent trigger</title>',
           '<desc>The largest possible correction for this two-term fit occurs at delays of '
           '38.7, 52.6 and 66.5 days when the last training visit is on day 46, 60 or 74.</desc>',
           '<rect width="1060" height="510" fill="#ffffff"/>']

    def label(x, y, msg, size=15, color=GREY, anchor="start", bold=400):
        svg.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" font-family="DejaVu Sans, sans-serif" '
                   f'font-size="{size}" text-anchor="{anchor}" font-weight="{bold}">{escape(msg)}</text>')

    def line(x1, y1, x2, y2, color=GRID, width=1):
        svg.append(f'<path d="M{x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f}" '
                   f'stroke="{color}" stroke-width="{width}"/>')

    def px(day):
        return 75+21*(day-30)

    def py(factor):
        return 400-69*factor

    label(32, 39, "The apparent trigger moves with the sampling date", 25, NAVY, bold=700)
    label(32, 68, "How much the second term changes a day-120 forecast per unit of residual at the last visit", 16)
    label(32, 107, "Last training visit", 15, NAVY, bold=700)
    for j in range(4):
        line(75, py(j), px(74), py(j))
        label(60, py(j)+5, str(j), 14, anchor="end")
    for day in (*range(30, 75, 5), 74):
        line(px(day), 400, px(day), 406, GREY)
        label(px(day), 425, str(day), 14, anchor="middle")

    for i, (last, color) in enumerate(zip((46, 60, 74), COLORS)):
        x = 225+163*i
        line(x, 101, x+32, 101, color, 3.5)
        label(x+41, 106, f"Day {last}", 15, color, bold=700)
        t = np.array([5., 30., last, 120.])
        peak = leverage_peak(t, 10., PENALTY)
        days = np.sort(np.r_[np.linspace(30., last, 211), peak])
        values = correction(t, days, 10.)
        points = " ".join(f"{px(d):.1f},{py(v):.1f}" for d, v in zip(days, values))
        svg.append(f'<polyline points="{points}" stroke="{color}" stroke-width="3.2" '
                   'stroke-linecap="round" fill="none"/>')
        cx, cy = px(peak), py(values.max())
        svg.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="5.6" fill="{color}" '
                   'stroke="#fff" stroke-width="1.6"/>')
        label(cx, cy-15, f"Day {peak:.1f}", 16, color, anchor="middle", bold=700)
    label(535, 454, "Assumed start of the second response (flight day)", 16, NAVY, "middle", 700)
    label(535, 490, "Design only  ·  First visits on days 5 and 30  ·  Time scales of 10 and 30 days  ·  Penalty 0.01",
          15, GREY, "middle")
    return "\n".join(svg+["</svg>", ""])


if __name__ == "__main__":
    path = Path(__file__).resolve().parent / "activation" / "timing.svg"
    path.write_text(figure(), encoding="utf-8")
