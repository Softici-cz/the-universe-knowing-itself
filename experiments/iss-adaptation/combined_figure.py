"""Show the paired comparisons separately for searched and held-out tables."""
from html import escape
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent/"combined"
BLUE, GREEN, GREY, INK = "#395b91", "#007570", "#435e72", "#102f46"
EARLY = (("later_skylab", "Later Skylab"), ("iss_rna", "ISS plasma RNA"),
         ("iss_bone", "ISS blood chemistry"), ("iss_cytokines", "ISS cytokines"),
         ("iss_iron", "ISS iron markers"))
FURTHER = (("gabel2022", "Gabel · bone metabolism"), ("smith2012_urine", "Smith · urine"))


def figure(results, diagnostics, rank):
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1090" height="643" viewBox="0 0 1090 643">',
           '<title>Ordering returns toward baseline within the same visit</title>',
           '<desc>The five search sets are separated from two new tests. The score improved '
           'on magnitude for the Gabel table and lost for the Smith urine table.</desc>',
           '<rect width="1090" height="643" fill="white"/>']

    def label(x, y, msg, size=15, color=GREY, anchor="start", bold=400):
        svg.append(f'<text x="{x:.1f}" y="{y}" text-anchor="{anchor}" font-weight="{bold}" '
                   f'font-size="{size}" fill="{color}" font-family="DejaVu Sans, sans-serif">'
                   f'{escape(msg)}</text>')

    def line(x1, y1, x2, y2, color="#dce6eb", width=1):
        svg.append(f'<path d="M{x1:.2f} {y1} L{x2:.2f} {y2}" stroke="{color}" '
                   f'stroke-width="{width}"/>')

    def pos(f):
        return 279+429*f

    def row(y, title, m, r, count):
        label(31, y+5, title, 16, INK)
        line(pos(0), y, pos(1), y, "#e7edf1")
        line(pos(m), y-5, pos(r), y+5, "#a9bacc", 2)
        svg.append(f'<rect x="{pos(m)-5:.2f}" y="{y-10}" width="10" height="10" fill="{BLUE}"/>')
        svg.append(f'<circle cx="{pos(r):.2f}" cy="{y+5}" r="5.6" fill="{GREEN}"/>')
        label(831, y+5, f"{100*m:.1f}%", 16, BLUE, "end", 700)
        label(968, y+5, f"{100*r:.1f}%", 16, GREEN, "end", 700)
        label(1057, y+5, str(count), 16, INK, "end")

    label(30, 40, "Which marker moves closer to preflight?", 26, INK, bold=700)
    label(30, 70, "Share of correctly ordered pairs within a target day. Higher is better. A tie receives half credit.", 16)
    svg.append('<rect x="16" y="426" width="1056" height="139" rx="8" fill="#f1f6f7"/>')
    for f in (0., .25, .5, .75, 1.):
        x = pos(f)
        line(x, 144, x, 409, "#a4b7c1" if f == .5 else "#e2eaef")
        line(x, 461, x, 554, "#a4b7c1" if f == .5 else "#d7e3e7")
        label(x, 119, f"{100*f:.0f}%", 14, anchor="middle")
    label(31, 119, "Used in the search", 16, INK, bold=700)
    label(831, 119, "Magnitude", 15, BLUE, "end", 700)
    label(968, 119, "Three terms", 15, GREEN, "end", 700)
    label(1057, 119, "Pairs", 15, INK, "end", 700)
    for j, (key, title) in enumerate(EARLY):
        m = results["return"]["evaluation"][key]["within_target"]["M"]
        r = diagnostics["rank_grid"]["all_seen"]["concordance"][key]
        row(166+55*j, title, m["concordance"], r, m["pairs"])
    label(31, 452, "Scored after freezing the ranking", 16, INK, bold=700)
    for j, (key, title) in enumerate(FURTHER):
        data = rank["tables"][key]
        row(485+51*j, title, data["concordance"]["M"], data["concordance"]["R"], data["pairs"])
    label(30, 598, "Each pair contains one return and one other outcome. Multiple pairs reuse the same measurements.", 15)
    label(30, 623, "Only two pairs inform the RNA row. The three-term ranking was selected from 11,540 candidates.", 15)
    return "\n".join(svg+["</svg>", ""])


if __name__ == "__main__":
    data = [json.loads((HERE/f"{k}.json").read_text(encoding="utf-8"))
            for k in ("results", "diagnostics", "rank")]
    (HERE/"ranking.svg").write_text(figure(*data), encoding="utf-8")
