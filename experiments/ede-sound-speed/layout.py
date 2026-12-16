from pathlib import Path
import math, io, re, json, os
import numpy as np, pandas as pd
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.mathtext import math_to_image
from matplotlib.font_manager import FontProperties
from matplotlib.ticker import FixedLocator
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import ImageReader
from reportlab.lib.pagesizes import A4
from PIL import Image

root = Path(matplotlib.get_data_path()) / "fonts" / "ttf"
dej = Path("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
pdfmetrics.registerFont(
    TTFont("dej", str(dej if dej.is_file() else root / "DejaVuSans.ttf"))
)
for style, leaf in [("reg", "400Regular"), ("bold", "700Bold")]:
    font = Path(
        f"/usr/share/fonts/truetype/artifacts/ibm-plex-sans/IBMPlexSans_{leaf}.ttf"
    )
    fallback = root / ("DejaVuSans.ttf" if style == "reg" else "DejaVuSans-Bold.ttf")
    pdfmetrics.registerFont(TTFont(style, str(font if font.is_file() else fallback)))
W, H = A4
X = 44
R = W - X
CW = R - X
navy = "#102F44"
green = "#006C68"
slate = "#486071"
red = "#A04118"
gray = "#D4E1E3"
dark = "#233C4D"
light = "#E8F4F1"
white = "#FFFFFF"
plt.rcParams.update(
    {
        "mathtext.fontset": "stix",
        "font.family": "DejaVu Sans",
        "axes.labelcolor": navy,
        "xtick.color": slate,
        "ytick.color": slate,
        "text.color": navy,
    }
)


def fmt(x, n=1):
    return f"{x:.{n}f}".replace(".", ",")


def line(a, y, b, y2, col=gray, width=0.65):
    cv.setStrokeColor(HexColor(col))
    cv.setLineWidth(width)
    cv.line(a, H - y, b, H - y2)


def rect(x, y, w, h, col):
    cv.setFillColor(HexColor(col))
    cv.rect(x, H - y - h, w, h, stroke=0, fill=1)


def tx(x, y, text, sz=11, font="reg", col=dark, align="l"):
    if "⁻" in str(text):
        font = "dej"
        sz = sz * 0.92
    cv.setFont(font, sz)
    cv.setFillColor(HexColor(col))
    s = str(text)
    width = pdfmetrics.stringWidth(s, font, sz)
    if align == "c":
        x -= width / 2
    if align == "r":
        x -= width
    if x < 12 or x + width > W - 12:
        print("BOUND", s, width, x)
    for chunk in re.split(r"(_[a-z])", s):
        sb = chunk.startswith("_")
        z = sz * 0.72 if sb else sz
        ch = chunk[1:] if sb else chunk
        cv.setFont(font, z)
        cv.drawString(x, H - y - (sz * 0.2 if sb else 0), ch)
        x += pdfmetrics.stringWidth(ch, font, z)


def wrap(s, width, sz, font):
    words = (
        re.sub(r"(?<!\S)([aAiIkKoOsSuUvVzZ]) ", r"\1~", s).replace(" %", "~%").split()
    )
    out = [""]
    for w in words:
        line = (out[-1] + " " + w).strip()
        if pdfmetrics.stringWidth(line.replace("~", " "), font, sz) > width:
            out.append(w)
        else:
            out[-1] = line
    return [l.replace("~", " ") for l in out]


def para(y, s, x=X, width=CW, sz=11.2, dy=15.3, col=dark, font="reg"):
    for row in wrap(s, width, sz, font):
        tx(x, y, row, sz, font, col)
        y += dy
    return y


def heading(num, lab, title, sz=24):
    tx(X, 41, "KOSMOLOGIE     /     TEST MODELU", 9.1, "bold", green)
    tx(R, 41, lab, 9.1, "bold", slate, "r")
    line(X, 54, R, 54)
    tx(X, 92, title, sz, "bold", navy)
    line(X, 796, R, 796)
    tx(X, 815, "Raná temná energie   /   Proměnná rychlost zvuku", 9, "reg", slate)
    tx(R, 815, f"16. 12. 2026       •      {num} / 5", 9, "bold", slate, "r")


def sub(y, t):
    tx(X, y, t, 14.4, "bold", navy)


def equation(eq, y, sz=18, x=W / 2, maxw=CW - 15):
    buf = io.BytesIO()
    fig = plt.figure(figsize=(1, 1))
    fig.text(
        0.5, 0.5, "$" + eq + "$", fontsize=sz, color=navy, ha="center", va="center"
    )
    fig.savefig(
        buf,
        format="png",
        dpi=360,
        transparent=True,
        bbox_inches="tight",
        pad_inches=0.05,
    )
    plt.close(fig)
    buf.seek(0)
    im = Image.open(buf)
    w, h = im.size
    scale = min(72 / 360, maxw / w)
    cv.drawImage(
        ImageReader(im),
        x - w * scale / 2,
        H - y - h * scale / 2,
        width=w * scale,
        height=h * scale,
        mask="auto",
    )


def table(y, heads, rows, coords, dy=24, high=(), size=10.4):
    rect(X, y, CW, dy, navy)
    for i, head in enumerate(heads):
        tx(
            X + coords[i],
            y + dy * 0.66,
            head,
            size - 0.6,
            "bold",
            white,
            "l" if i == 0 else "r",
        )
    for j, row in enumerate(rows):
        yy = y + (j + 1) * dy
        if j in high:
            rect(X, yy, CW, dy, light)
        for i, v in enumerate(row):
            tx(
                X + coords[i],
                yy + dy * 0.66,
                v,
                size,
                "bold" if j in high else "reg",
                green if j in high else dark,
                "l" if i == 0 else "r",
            )
        line(X, yy + dy, R, yy + dy)
    return y + (len(rows) + 1) * dy


def src(y, lab, title, url):
    tx(X, y, lab, 9.3, "bold", slate)
    tx(X + 26, y, title, 9.5, "reg", green)
    cv.linkURL(
        url,
        (
            X + 25,
            H - y - 3,
            X + 28 + pdfmetrics.stringWidth(title, "reg", 9.5),
            H - y + 9,
        ),
        relative=0,
        thickness=0,
    )
