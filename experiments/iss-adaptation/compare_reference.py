"""Frozen predictions from early Skylab, with separate summaries for each table."""
import argparse
import csv
import json
from itertools import product

import numpy as np

from analyze import scores
from combined_rank import TESTS as FURTHER, measurements
from compare_activation import BONE_DAYS, HERE, SKY_DAYS, CAL, skylab
from compare_combined import TESTS, studies
from moving_reference import (batches, calibrate, design, lag_limits, outputs,
                              reversals, triples, weights)
from source import load, parse

FOLDER = HERE/"reference"
SERUM = ("total_protein transthyretin iron ferritin cholesterol triglyceride "
         "HDL LDL copper ceruloplasmin cortisol hsCRP homocysteine").split()
SHARED = ("transthyretin", "iron", "ferritin", "ceruloplasmin", "hsCRP")
VITK = ["phylloquinone", "GLA", "ucOC"]
ADDED = ("serum2022", "vitaminK2011")
SAME_DAYS = (*TESTS[2:], *FURTHER, *ADDED)
MAIN = (*TESTS[:2], *SAME_DAYS)
BASIC = ("last", "mean2", "mean_all", "fixed", "lag")


def read_new(serum=True, alternative=False):
    name = "zwart2022" if serum else "zwart2011"
    with (FOLDER/f"{name}.csv").open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    groups = ("non_cOC", "cOC", "men") if serum else (None,)
    names = [(k, g) for k in (SERUM if serum else VITK) for g in groups]
    if [(r["marker"], r.get("group")) for r in rows] != names:
        raise ValueError("Check published marker and group membership")
    cols = ("pre", "d15", "d30", "d60", "d120", "d180")
    a = np.array([[float(r[k]) for k in cols] for r in rows])
    if not np.isfinite(a).all() or (a <= 0).any():
        raise ValueError("Require strictly positive finite summary values")
    if alternative:
        if serum:
            a = a[[m not in SHARED for m, g in names]]
        else:
            a[0, 3] = .9  # Alternative mean with one outlying measurement excluded.
    return np.log2(a[:, 1:]/a[:, :1])


def schedule(y):
    return y, BONE_DAYS, (2, 3, 4)


def tables(iss):
    original = studies(iss)
    other = {k: schedule(measurements(k)[0]) for k in FURTHER}
    added = {k: schedule(read_new(k == ADDED[0])) for k in ADDED}
    return {**{k: original[k] for k in TESTS}, **other, **added}


def common():
    # Build just the tables on the common schedule without opening RNA workbooks.
    return {k: v for k, v in tables(None).items() if k in SAME_DAYS}


def losses(spec, model):
    actual = triples(spec)[-1]
    return {k: float(abs(p-actual).mean()) for k, p in outputs(spec, model).items()}


def passes(loss):
    return loss["joint"] < min(loss[k] for k in BASIC)-1e-12


def report(spec, model, detailed=True):
    last, previous, actual = triples(spec)
    p = outputs(spec, model)
    e = {k: abs(v-actual) for k, v in p.items()}
    avg = {k: float(v.mean()) for k, v in e.items()}
    observed = abs(actual) < abs(last)
    shift = abs(p["joint"]-p["reset"])
    out = {"n": len(actual), "MAE": avg, "pass": passes(avg),
           "magnitude_MAE": {k: float(abs(abs(v)-abs(actual)).mean()) for k, v in p.items()},
           "return_accuracy": {k: float(((abs(v) < abs(last)-1e-12) == observed).mean())
                               for k, v in p.items()},
           "observed_returns": int(observed.sum()),
           "wins_vs": {k: int((e["joint"] < e[k]-1e-12).sum()) for k in BASIC},
           "ties_vs": {k: int((abs(e["joint"]-e[k]) <= 1e-12).sum()) for k in BASIC},
           "reset_mean_abs_shift": float(shift.mean()), "reset_max_abs_shift": float(shift.max()),
           "reversal": reversals(last, previous, actual),
           "lag": lag_limits(last, previous, actual)}
    if detailed:
        out["dates"] = {str(day): {
            "MAE": {k: float(v[j].mean()) for k, v in e.items()},
            "weights_from_launch": weights(t, day, *model["joint"]).tolist()}
            for i, (y, t, day, _) in enumerate(batches(*spec))
            for j in [slice(i*len(y), (i+1)*len(y))]}
    return out


def agreement(reports, keys):
    out = {"joint_pass": all(reports[k]["pass"] for k in keys)}
    for criterion in ("beat_last", "beat_both"):
        ranges = [reports[k]["lag"][criterion] for k in keys]
        lo = max((x["lo"] for x in ranges if x), default=0.)
        hi = min((x["hi"] for x in ranges if x), default=1.)
        out[criterion] = [lo, hi] if all(ranges) and hi > lo+1e-12 else None
    return out


def omissions(d, tests, key):
    result = {}
    for value in np.unique(d[key]):
        model = calibrate(d, d[key] != value)
        errors = {k: losses(v, model) for k, v in tests.items()}
        result[str(value)] = {"model": model, "passes": [k for k, v in errors.items() if passes(v)],
                              "beats_last": [k for k, v in errors.items() if v["joint"] < v["last"]-1e-12],
                              "beats_mean": [k for k, v in errors.items() if v["joint"] < v["mean2"]-1e-12]}
    return result


def calendars(iss, model):
    grid = product((4, 5, 6), (23, 30, 37), (46, 60, 74), range(106, 135))
    errors = [losses((iss, np.array(days), (3,)), model) for days in grid]
    v = [e["joint"] for e in errors]
    return {"runs": len(v), "MAE_range": [min(v), max(v)],
            "passes": sum(passes(e) for e in errors),
            "beats": {k: sum(e["joint"] < e[k]-1e-12 for e in errors) for k in BASIC}}


def analysis(iss, other):
    cal = (skylab(), SKY_DAYS, CAL)
    d = design(cal)
    model = calibrate(d)
    tests = tables(iss)
    rows = {k: report(v, model) for k, v in tests.items()}
    alternative = {k: report(schedule(read_new(k == ADDED[0], True)), model, False) for k in ADDED}
    pre = other[:, :3].mean(axis=1)
    background = {}
    for limit in (1, 10, 100):
        keep = pre >= limit
        y = np.log2((other[keep, 3:]+1)/(pre[keep, None]+1))
        background[str(limit)] = report((y, tests["iss_rna"][1], (3,)), model, False)
    return {"model": model, "calibration": report(cal, model), "tests": rows,
            "decision": {"all": agreement(rows, MAIN),
                         "without_small": agreement(rows, [k for k in MAIN if rows[k]["n"] > 9]),
                         "shared_schedule": agreement(rows, SAME_DAYS),
                         "new": agreement(rows, ADDED)},
            "additional_checks": alternative,
            "background_RNA": background, "RNA_calendars": calendars(iss, model),
            "omit_calibration": {k: omissions(d, tests, k) for k in ("day", "series")}}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--download", action="store_true", help="retrieve missing pinned group summaries")
    args = parser.parse_args()
    means, _, _ = load(args.download)
    print(json.dumps(analysis(scores(means), parse(11, args.download, background=True)),
                     indent=2, allow_nan=False))
