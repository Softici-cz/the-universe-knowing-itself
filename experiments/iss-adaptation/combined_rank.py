"""Frozen ranking on further tables, with no refitting on either table."""
import csv
import json
from itertools import permutations

import numpy as np

from combined_model import TAUS, fit, matrix, samples, subset
from compare_activation import BONE_DAYS, CAL, HERE, SKY_DAYS, skylab

GABEL = ("CTX CTX_Cr NTX NTX_Cr BSAP OC P1NP sclerostin urine_Ca serum_Ca PTH "
         "1_25_OH2D 25_OHD phosphorus OPG RANKL RANKL_OPG volume urine_Cr serum_Cr").split()
URINE = "volume creatinine calcium HP HP_Cr DPD DPD_Cr NTX NTX_Cr PYD PYD_Cr CTX CTX_Cr".split()
TESTS = {"gabel2022": GABEL, "smith2012_urine": URINE}
INDEX = TAUS.index(5.)
WEIGHTS = np.array([2., 1., -1.])
REDUCED = ("M", "MV", "MH", "VH")


def measurements(name):
    with (HERE/"combined"/f"{name}.csv").open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    groups = ("iRED", "ARED") if name == "smith2012_urine" else (None,)
    if [(r["marker"], r.get("group")) for r in rows] != [
            (m, g) for m in TESTS[name] for g in groups]:
        raise ValueError("Check published marker and group order")
    cols = ("pre", "d15", "d30", "d60", "d120", "d180")
    a = np.array([[float(r[k]) for k in cols] for r in rows])
    if not np.isfinite(a).all() or (a <= 0).any():
        raise ValueError("Expected strictly positive numerical summaries")
    return np.log2(a[:, 1:]/a[:, :1]), np.array([r["marker"] for r in rows])


def rank_scores(d, scale, logistic):
    # The intercept and training means cancel in pairwise differences.
    a, b, c = (matrix(d, "MVH", INDEX)/scale*WEIGHTS).T
    return {"R": a+b+c, "M": a, "MV": a+b, "MH": a+c, "VH": b+c,
            "logistic": logistic.predict(d)}


def concordance(d, rank):
    event = d["return"].astype(bool)
    i, j = np.where((d["day"][:, None] == d["day"]) & event[:, None] & ~event)
    if not len(i):
        raise ValueError("No discordant pairs at the same target date")
    out = {}
    for k, v in rank.items():
        diff = v[i]-v[j]
        out[k] = float(((diff > 1e-12)+.5*(abs(diff) <= 1e-12)).mean())
    return {"n": len(event), "closer": int(event.sum()), "pairs": len(i), "concordance": out,
            "pass": out["R"] > max(.5, *(out[k] for k in REDUCED))+1e-12}


def score(d, scale, logistic):
    return concordance(d, rank_scores(d, scale, logistic))


def study(name, scale, logistic):
    y, labels = measurements(name)
    d = samples(y, BONE_DAYS, (2, 3, 4))
    report = score(d, scale, logistic)
    report["omit_marker"] = {m: score(subset(d, labels[d["series"]] != m), scale, logistic)
                             for m in TESTS[name]}
    report["by_target"] = {str(day): score(subset(d, d["day"] == day), scale, logistic)
                           for day in np.unique(d["day"])}
    gains = []
    for order in permutations(range(5)):
        shuffled = samples(y[:, order], BONE_DAYS, (2, 3, 4))
        s = score(shuffled, scale, logistic)["concordance"]
        gains.append(s["R"]-s["M"])
    report["order"] = {"orders": len(gains), "observed_gain": gains[0],
                       "mean_gain": float(np.mean(gains)),
                       "gain_at_least_observed": int((np.array(gains) >= gains[0]-1e-12).sum())}
    # Post-score checks, kept separate from the decision.
    ratios = ("CTX_Cr", "NTX_Cr", "HP_Cr", "DPD_Cr", "PYD_Cr", "RANKL_OPG")
    keep = ~np.isin(labels[d["series"]], ratios)
    extra = {"omit_ratios": score(subset(d, keep), scale, logistic)}
    if name == "gabel2022":
        alt = y.copy()
        # A PDF text rendering gives 76, compared with 86 in the PMC table.
        alt[labels == "25_OHD"] += np.log2(86/76)
        extra["alternate_25_OHD"] = score(samples(alt, BONE_DAYS, (2, 3, 4)), scale, logistic)
    else:
        for i, group in enumerate(("iRED", "ARED")):
            extra[group] = score(subset(d, d["series"] % 2 == i), scale, logistic)
    report["exploratory"] = extra
    return report


def analysis():
    cal = samples(skylab(), SKY_DAYS, CAL)
    x = matrix(cal, "MVH", INDEX)
    scale = x.std(axis=0)
    logistic = fit(cal, "MVH", "return")
    raw = WEIGHTS/scale
    tables = {name: study(name, scale, logistic) for name in TESTS}
    return {"standard_weights": WEIGHTS.tolist(), "mean": x.mean(axis=0).tolist(),
            "sd": scale.tolist(), "normalized_raw_weights": (raw/raw[0]).tolist(),
            "tables": tables, "pass": all(row["pass"] for row in tables.values())}


if __name__ == "__main__":
    print(json.dumps(analysis(), indent=2, allow_nan=False))
