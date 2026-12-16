"""Draw the insulin interval example directly from the published group summaries."""
from html import escape

from compare_responses import FOLDER, MATCHED, extended_table

names, means, sem = extended_table("1989")
row = names.index("Insulin")
navy, teal, ochre, grey = "#112e44", "#007570", "#b3461f", "#476376"
svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1060" height="473" viewBox="0 0 1060 473">',
       '<title>Skylab insulin group means and two-standard-error bands</title>',
       '<rect width="1060" height="473" fill="#ffffff"/>']


def label(x, y, msg, size=15, color=grey, anchor="start", bold=400):
    svg.append(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" font-family="DejaVu Sans, sans-serif" '
               f'font-size="{size}" text-anchor="{anchor}" font-weight="{bold}">{escape(msg)}</text>')


def line(x1, y1, x2, y2, color="#dae4ea", width=1):
    svg.append(f'<path d="M{x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f}" stroke="{color}" stroke-width="{width}"/>')


def pos(value):
    return 345 - value*7.8


def panel(x, title, columns, visits, crews):
    label(x, 109, title, 19, navy, bold=700)
    for value in (0, 5, 10, 15, 20, 25):
        line(x+31, pos(value), x+458, pos(value))
        label(x+20, pos(value)+5, str(value), 14, anchor="end")
    for j, (i, visit, crew) in enumerate(zip(columns, visits, crews)):
        c = teal if crew == "3 + 4" else ochre
        mean, radius = means[row, i], 2*sem[row, i]
        center = x+81+j*108
        high, low = pos(mean+radius), pos(mean-radius)
        line(center, high, center, low, c, 2.8)
        for end in (low, high):
            line(center-9, end, center+9, end, c, 2.8)
        svg.append(f'<circle cx="{center}" cy="{pos(mean):.1f}" r="5.6" fill="{c}"/>')
        label(center+13, pos(mean)+5, f"{mean:g}", 15, c, bold=700)
        label(center, 370, visit, 15, navy, "middle", 700)
        label(center, 394, crew, 14, c, "middle")


label(31, 30, "SKYLAB   /   INSULIN   /   GROUP MEANS", 14, teal, bold=700)
label(31, 64, "How many turns do the measurements require?", 25, navy, bold=700)
line(530, 90, 530, 400)
panel(32, "Changing crews · at least two turns", [0, 4, 5, 6],
      ["Preflight", "20–21", "27–30", "38"], ["2 + 3 + 4", "3 + 4", "2 + 3", "3 + 4"])
panel(565, "Same crews · a flat line is possible", [i+1 for i in MATCHED],
      ["20–21", "38", "45–48", "58–59"], ["3 + 4"]*4)
line(32, 412, 1026, 412)
label(32, 436, "Insulin (µU/ml). Whiskers extend two reported standard errors above and below each mean.", 15)
label(32, 458, "Bold labels mark flight days. Colored labels identify the contributing Skylab missions. Visits are equally spaced here.", 14)
svg.append("</svg>")
(FOLDER / "insulin.svg").write_text("\n".join(svg)+"\n", encoding="utf-8")
