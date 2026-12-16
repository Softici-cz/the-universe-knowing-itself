"""Frozen prediction on Okada et al. plus table omission checks."""
import argparse
import csv
import json

import numpy as np

from compare_reference import FOLDER, SAME_DAYS, common, schedule
from moving_reference import batches, outputs, triples
from reference_bounds import problem, solve

GROUPS = ("ARED+ALN", "ARED")
ROWS = {2: "volume pH creatinine NTX_Cr HP_Cr",
        3: "calcium phosphorus magnesium uric_acid oxalate citrate",
        4: "RSS_calcium_oxalate RSS_calcium_phosphate RSS_sodium_urate RSS_struvite RSS_uric_acid"}


def okada():
    with (FOLDER/"okada2022.csv").open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    names = [(k, m, g) for k, s in ROWS.items() for m in s.split() for g in GROUPS]
    if [(int(r["table"]), r["marker"], r["group"]) for r in rows] != names:
        raise ValueError("Check tables, markers and groups")
    cols = ("pre", "d15", "d30", "d60", "d120", "d180")
    a = np.array([[float(r[k]) for k in cols] for r in rows])
    if not np.isfinite(a).all() or (a <= 0).any():
        raise ValueError("Require strictly positive finite group summaries")
    table, marker, group = [np.array(x) for x in zip(*names)]
    return a, table, marker, group


def frozen():
    doc = json.loads((FOLDER/"bounds.json").read_text(encoding="utf-8"))
    return doc["tables"]["all"]["weights_from_launch"]


def rounded(w):
    rows = []
    for row in w:
        a = np.round(row[:-1], 2)
        rows.append([*a, 1-a.sum()])
    return rows


def apply(spec, weights):
    pred = []
    for (x, _, _, _), row in zip(batches(*spec), weights, strict=True):
        w = np.asarray(row, float)
        if (w.shape != (x.shape[1]+1,) or not np.isfinite(w).all() or w.min() < -1e-12
                or abs(w.sum()-1.) > 1e-12):
            raise ValueError("Check convex weights for each date")
        pred.append(x @ w[1:])
    return np.concatenate(pred)


def compare(spec, w, model):
    last, previous, actual = triples(spec)
    pred = {"last": last, "mean2": .5*(last+previous), "calendar": apply(spec, w),
            "rounded": apply(spec, rounded(w)), "joint": outputs(spec, model)["joint"]}
    return {k: abs(v-actual) for k, v in pred.items()}


def summary(err, keep=None):
    if keep is None:
        keep = np.ones(len(err["last"]), bool)
    loss = {k: float(v[keep].mean()) for k, v in err.items()}
    better = min(loss["last"], loss["mean2"])
    return {"n": int(keep.sum()), "MAE": loss, "ratio": loss["calendar"]/better,
            "pass": loss["calendar"] < better-1e-12}


def transfer(model):
    a, table, marker, group = okada()
    keep = (table != 4) & (marker != "pH")
    b = a[keep]
    spec = schedule(np.log2(b[:, 1:]/b[:, :1]))
    w = frozen()
    err = compare(spec, w, model)
    out = {"all": summary(err), "rounded_weights": rounded(w)}
    for label, field in (("table", table), ("group", group)):
        out[label] = {str(k): summary(err, np.tile(field[keep] == k, 3)) for k in np.unique(field[keep])}
    out["day"] = {str(int(day)): summary(err, np.repeat(spec[1][2:] == day, len(b)))
                  for day in spec[1][2:]}
    out["other_five"] = summary(err, np.tile((table[keep] == 3) & (marker[keep] != "calcium"), 3))
    return out


def leave_out(model):
    d = common()
    out = {}
    for omit in [(k,) for k in SAME_DAYS]+[("iss_bone", "smith2012_urine")]:
        training = {k: v for k, v in d.items() if k not in omit}
        opt = solve(problem(training))
        w = opt["weights_from_launch"]
        out["+".join(omit)] = {"training_ratio": opt["upper"], "weights_from_launch": w,
                               "held_out": {k: summary(compare(d[k], w, model)) for k in omit}}
    return out


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--omissions", action="store_true", help="also fit six-table models with SciPy")
    args = parser.parse_args()
    m = json.loads((FOLDER/"results.json").read_text(encoding="utf-8"))["model"]
    result = {"okada": transfer(m)}
    if args.omissions:
        result["omissions"] = leave_out(m)
    print(json.dumps(result, indent=2, allow_nan=False))
