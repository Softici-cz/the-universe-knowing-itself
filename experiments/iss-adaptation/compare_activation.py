"""Chronological calibration on Skylab followed by frozen-rule evaluations."""
import argparse
import csv
import json
from collections import Counter
from pathlib import Path

import numpy as np

from analyze import scores
from compare_responses import ISS_DAYS, SKY_DAYS, skylab
from delayed import MULTI, PENALTY, RULES, candidates
from source import load

HERE = Path(__file__).resolve().parent
BONE_DAYS = np.array([15., 30., 60., 120., 180.])
BONE_MARKERS = ("BSAP", "ALP", "OC", "1_25_OH2D", "25_OHD", "Ca")
CAL = (2, 3, 4, 5)
CONTROLS = ("immediate", "never", "mean2", "mean_all", "last", "preflight")


def bone_study():
    with (HERE / "activation" / "smith2012.csv").open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if [(r["marker"], r["group"]) for r in rows] != [
            (m, g) for m in BONE_MARKERS for g in ("iRED", "ARED")]:
        raise ValueError("Check markers and exercise group order")
    x = np.array([[float(r[k]) for k in ("pre", "d15", "d30", "d60", "d120", "d180")]
                  for r in rows])
    if not np.isfinite(x).all() or (x <= 0).any():
        raise ValueError("The study requires positive group means")
    return np.log2(x[:, 1:] / x[:, :1])


def roll(y, days, targets, **options):
    """Predictions precede outcome access, even when some targets are missing."""
    parts = []
    for i in targets:
        train = y[:, :i]
        ids = np.flatnonzero(np.isfinite(train).all(axis=1))
        pred, supported, active, full, fast = candidates(train[ids], days[:i], days[i], **options)
        target = y[ids, i]
        valid = np.isfinite(target)
        parts.append({"series": ids[valid], "day": np.full(valid.sum(), days[i]),
                      "fast": fast[valid],
                      "errors": {k: abs(v[valid]-target[valid]) for k, v in pred.items()},
                      "supported": {k: v[valid] for k, v in supported.items()},
                      "all_nonzero": {k: v[valid] for k, v in full.items()},
                      "active": {k: v[valid] for k, v in active.items()}})
    joined = {key: np.concatenate([p[key] for p in parts]) for key in ("series", "day", "fast")}
    for label in ("errors", "supported", "active", "all_nonzero"):
        joined[label] = {k: np.concatenate([p[label][k] for p in parts])
                         for k in parts[0][label]}
    return joined


def setting(v):
    if isinstance(v, tuple):
        return list(v)
    return v if np.isfinite(v) else "never"


def select(cal, multi=False):
    """Choose one setting across all calibration markers and forward splits."""
    chosen, info = {}, {}
    grids = {**RULES, **(MULTI if multi else {})}
    for rule, settings in grids.items():
        keys = [f"{rule}_{i}" for i in range(len(settings))]
        matrix = np.array([cal["errors"][k] for k in keys])
        loss = matrix.mean(axis=1)
        # Numerical ties within 1e-12 favor the first (lowest) grid setting.
        def first(v):
            return int(np.flatnonzero(v <= v.min()+1e-12)[0])
        idx = first(loss)
        chosen[rule] = keys[idx]
        info[rule] = {"selected": setting(settings[idx]), "index": idx,
                      "settings": [setting(v) for v in settings], "calibration_MAE": loss.tolist()}
        for name in ("series", "day"):
            groups = cal[name]
            picked = [first(matrix[:, groups != j].mean(axis=1)) for j in np.unique(groups)]
            info[rule][f"omit_one_{name}_selection_counts_by_index"] = dict(sorted(Counter(picked).items()))
    return chosen, info


def report(run, chosen, detail=False):
    keys = {k: k for k in CONTROLS}
    if "three" in chosen:
        keys.update(three_now="three_now", four_now="four_now")
    keys.update(chosen)
    errors = run["errors"]
    out = {"n": len(run["series"]), "MAE": {k: float(errors[col].mean()) for k, col in keys.items()}}
    if detail:
        out["fast_days_counts"] = {str(k): int((run["fast"] == k).sum()) for k in np.unique(run["fast"])}
        for name in ("supported", "active"):
            out[name] = {k: int(run[name][chosen[k]].sum()) for k in RULES}
        out["all_nonzero"] = {k: int(run["all_nonzero"][col].sum()) for k, col in chosen.items()}
        out["by_target"] = {str(day): {k: float(errors[col][run["day"] == day].mean())
                                      for k, col in keys.items()} for day in np.unique(run["day"])}
        # Descriptive profiles of the fixed grids. Never passed to select().
        out["profile_MAE"] = {rule: [float(errors[f"{rule}_{j}"].mean()) for j in range(len(grid))]
                              for rule, grid in RULES.items()}
    return out


def experiment(iss, variable=False, penalty=PENALTY, detail=True):
    multi = detail and not variable
    args = dict(variable=variable, penalty=penalty, multi=multi)
    sky = skylab()
    calibration = roll(sky, SKY_DAYS, CAL, **args)
    chosen, info = select(calibration, multi=multi)
    tests = {
        "later_skylab": (sky, SKY_DAYS, (6, 7)),
        "iss_rna": (iss, ISS_DAYS, (3,)),
        "iss_bone": (bone_study(), BONE_DAYS, (2, 3, 4)),
    }
    if detail:
        tests.update(late_1989=(sky, SKY_DAYS, (8, 9)), late_1974=(skylab("1974"), SKY_DAYS, (8, 9)))
    out = {"selection": info if detail else {k: v["selected"] for k, v in info.items()},
           "calibration": report(calibration, chosen, detail=detail)}
    for name, spec in tests.items():
        run = roll(*spec, **args)
        out[name] = report(run, chosen, detail=detail)
        if detail and name == "iss_bone":
            for j, group in enumerate(("iRED", "ARED")):
                mask = run["series"] % 2 == j
                out[name][group] = report({"series": run["series"][mask],
                                           "errors": {k: v[mask] for k, v in run["errors"].items()}},
                                          chosen)
    return out


def analysis(iss):
    return {name: {"primary": experiment(iss, variable),
                   "penalty_sensitivity": {str(lam): experiment(iss, variable, lam, detail=False)
                                           for lam in (.001, .1)}}
            for name, variable in (("fixed", False), ("variable", True))}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--download", action="store_true", help="retrieve missing pinned OSD-530 files")
    args = parser.parse_args()
    means, _, _ = load(args.download)
    print(json.dumps(analysis(scores(means)), indent=2, allow_nan=False))
