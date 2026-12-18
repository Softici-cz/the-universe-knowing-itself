"""Plot measured detection rates and the exact boundary example as plain SVG."""
import json
from html import escape
from pathlib import Path

from coupling_bounds import credit, cue, forward

HERE = Path(__file__).resolve().parent/"coupling"
INK, MUTED, GRID = "#112c3e", "#425d6c", "#dce6ed"
BLUE, GREEN, RUST = "#2357b7", "#007570", "#b94720"


def draw():
    trials = json.loads((HERE/"trials.json").read_text())
    rows = trials["pairs"]
    items = ['<svg xmlns="http://www.w3.org/2000/svg" width="1180" height="574" '
             'viewBox="0 0 1180 574" role="img" aria-labelledby="title desc">',
             '<title id="title">Which way was the film played?</title>',
             '<desc id="desc">The optimal Gaussian rule drops to chance at retention 0.6 when '
             'roles are hidden. Two clues with equal role accuracy can differ by 12.5 percentage '
             'points in optimal playback accuracy.</desc>', '<rect width="1180" height="574" fill="white"/>']
    add = items.append

    def text(x, y, s, size=16, color=INK, bold=False, align="start"):
        add(f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{align}" font-size="{size}" '
            f'fill="{color}" font-family="DejaVu Sans,sans-serif" '
            f'font-weight="{700 if bold else 400}">{escape(s)}</text>')

    def line(x1, y1, x2, y2, c=GRID, width=1., dash="none"):
        add(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="{c}" '
            f'stroke-width="{width}" stroke-dasharray="{dash}"/>')

    def path(points, c, width=3., dash="none", fill="none"):
        pts = " ".join(f"{x:.2f},{y:.2f}" for x, y in points)
        add(f'<polyline points="{pts}" stroke="{c}" stroke-width="{width}" stroke-linejoin="round" '
            f'stroke-dasharray="{dash}" fill="{fill}"/>')

    def dot(x, y, c):
        add(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="4.3" stroke="{c}" fill="white" stroke-width="2.5"/>')

    def legend(x, s, c, dash="none"):
        line(x, 109, x+28, 109, c, 3, dash)
        text(x+36, 114, s, 15, c, True)

    text(32, 38, "A   Hidden roles can erase the arrow", 23, INK, True)
    text(621, 38, "B   Two ways to learn the roles", 23, INK, True)
    text(32, 74, "Playback accuracy for a known two-channel model", 17, MUTED)
    text(621, 74, "Optimal playback accuracy for a pair of pulse trains", 17, MUTED)
    line(590, 18, 590, 551)
    legend(38, "Known, 16", INK, "5 4")
    legend(206, "Hidden, 16", BLUE)
    legend(374, "Hidden, 256", GREEN)
    legend(634, "Sometimes certain", BLUE)
    legend(902, "Fixed error rate", RUST)
    left, right, w = 88, 680, 451

    def y(p):
        return 410-510*(p-.5)

    def gx(a):
        return left+w*a

    def cx(q):
        return right+w*2*(q-.5)

    for i in range(6):
        p = .5+.1*i
        for x in (left, right):
            line(x, y(p), x+w, y(p), GRID if i else MUTED)
            text(x-12, y(p)+5, f"{p:.0%}", 15, MUTED, align="end")
        text(gx(i/5), 437, f"{i/5:g}", 15, RUST if i == 3 else MUTED, i == 3, "middle")
        text(cx(p), 437, f"{p:.0%}", 15, MUTED, align="middle")
    line(gx(.6), y(.99), gx(.6), y(.5), RUST, 1.5, "3 5")
    for label, n, color, dash in (("known", 16, INK, "5 4"), ("hidden", 256, GREEN, "none"),
                                  ("hidden", 16, BLUE, "none")):
        dots = [(gx(r["a"]), y(r["trials_by_stride"]["1"][str(n)][label]["accuracy"])) for r in rows]
        path(dots, color, 2.8, dash)
        for x0, y0 in dots:
            dot(x0, y0, color)
    text(left+w/2, 470, "Driver retention per step", 17, INK, True, "middle")
    law = forward(2, 1, 2)
    curves = {}
    for kind in ("flip", "erase"):
        curves[kind] = [(cx(.5+.5*r/100), y(.5+.5*float(credit(law, cue(kind, r, 100)))))
                        for r in range(101)]
    points = " ".join(f"{x:.2f},{v:.2f}" for x, v in
                      (curves["erase"][0], curves["erase"][-1], curves["flip"][50]))
    add(f'<polygon points="{points}" fill="#e4effc"/>')
    path(curves["erase"], BLUE)
    path(curves["flip"], RUST)
    line(cx(.75), y(.5), cx(.75), y(.75), MUTED, 1.5, "3 4")
    line(cx(.75), y(.75), cx(.75), y(.875), INK, 2)
    dot(cx(.75), y(.75), RUST)
    dot(cx(.75), y(.875), BLUE)
    text(cx(.75)-10, y(.875)-12, "87.5%", 16, BLUE, True, "end")
    text(cx(.75)-10, y(.75)+23, "75%", 16, RUST, True, "end")
    text(cx(.75)-12, y(.8125)+5, "12.5 pp", 16, INK, True, "end")
    text(right+w/2, 470, "Accuracy of the role clue", 17, INK, True, "middle")
    text(32, 511, "Each point uses 6,000 clips of 16 or 256 frames.", 16, MUTED)
    text(32, 538, "At 0.6, even unlimited frames give 50% with hidden roles.", 16, MUTED)
    text(621, 511, "At 75%, revealing the role on half the trials beats a clue", 16, MUTED)
    text(621, 538, "that is wrong one time in four. The gap is the exact limit.", 16, MUTED)
    return "\n".join(items+["</svg>", ""])


if __name__ == "__main__":
    (HERE/"orientation.svg").write_text(draw(), encoding="utf-8")
