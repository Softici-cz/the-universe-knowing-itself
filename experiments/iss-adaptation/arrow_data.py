"""Build clips from group summaries. No preflight column supplies a predictor."""
import csv
from pathlib import Path

import numpy as np
from openpyxl import load_workbook

from source import GENES, workbook

HERE = Path(__file__).resolve().parent
ISS_FILES = {
    "smith_blood": ("activation/smith2012.csv", 12),
    "crucian": ("cumulative/crucian2014.csv", 10),
    "zwart_iron": ("combined/zwart2013.csv", 22),
    "gabel": ("combined/gabel2022.csv", 20),
    "smith_urine": ("combined/smith2012_urine.csv", 26),
    "zwart_serum": ("reference/zwart2022.csv", 39),
    "zwart_k": ("reference/zwart2011.csv", 3),
    "okada": ("reference/okada2022.csv", 20),
}
DAYS = ("d15", "d30", "d60", "d120", "d180")


def rows(path):
    with (HERE/path).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def clips(records):
    a = np.array([[float(r[k]) for k in DAYS] for r in records])
    if not len(a) or not np.isfinite(a).all() or a.min() <= 0:
        raise ValueError("Check numerical flight measurements")
    return a, np.array([r["marker"] for r in records])


def iss():
    data = {}
    for key, (path, count) in ISS_FILES.items():
        records = rows(path)
        if key == "okada":
            records = [r for r in records if r["table"] != "4" and r["marker"] != "pH"]
        if len(records) != count:
            raise ValueError(f"Check number of series in {key}")
        data[key] = clips(records)
    return data


def skylab():
    old = rows("skylab/measurements.csv")
    extra = {r["measure"]: r for r in rows("responses/additional_means.csv")}
    earlier = {r["measure"]: r for r in rows("responses/edition_1974.csv")}
    times = "d3_4 d5_6 d13_14 d20_21 d27_30 d38 d45_48 d58_59 d73 d82".split()
    out = {}
    for year in ("1989", "1974"):
        series = [{**r, **extra[r["measure"]],
                   **(earlier.get(r["measure"], {}) if year == "1974" else {})} for r in old]
        a = np.array([[float(r[t] or "nan") for t in times] for r in series])
        if year == "1989":
            out["first_eight"] = a[:, :8]
        out[year] = a[np.isfinite(a).all(axis=1)]
        if out[year].shape != (14, 10) or (out[year] <= 0).any():
            raise ValueError("Check complete ten-visit series")
    return out


def phase_rows(n, download=False):
    """Select the eight flight and postflight means by name, ignoring other columns."""
    book = load_workbook(workbook(n, download), data_only=True, read_only=True)
    try:
        table = book.active.values
        names = list(next(table))
        required = [f"{phase}{i} - Normalized means"
                    for phase in ("Flight", "Post") for i in range(1, 5)]
        if names[0] != "Feature ID" or any(names.count(x) != 1 for x in required):
            raise ValueError("Unexpected group summary labels")
        indices = [names.index(x) for x in required]
        data = {}
        for row in table:
            if not row[0] or row[0] in data:
                raise ValueError("Missing or repeated feature ID")
            data[row[0]] = [row[i] for i in indices]
        return data
    finally:
        book.close()


def nasa(download=False):
    a, b = phase_rows(11, download), phase_rows(9, download)
    if set(a) != set(b) or not set(GENES).issubset(a) or len(a) != 26845:
        raise ValueError("Unexpected RNA feature membership")
    order = GENES+[k for k in a if k not in GENES]
    x, y = [np.array([d[k] for k in order], float) for d in (a, b)]
    if not np.isfinite(x).all() or x.min() < 0 or not np.allclose(x, y, rtol=1e-8, atol=1e-8):
        raise ValueError("Missing, negative or inconsistent group means")
    return {"flight": x[:, :4], "postflight": x[:, 4:]}
