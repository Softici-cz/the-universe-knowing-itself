"""Reproduce the two cumulative-deviation tests. Only group summaries are scored."""
import argparse
import csv
import json
from collections import Counter

import numpy as np

from activation_bounds import error_bounds
from analyze import scores
from compare_activation import (BONE_DAYS, CAL, HERE, ISS_DAYS, SKY_DAYS,
                                bone_study, setting, skylab)
from delayed import PENALTY, fast_scale, predict
from exposure import EVENT_GRIDS, GRIDS, Path, features, forecasts, smoothed, split_rule
from source import load

MAIN = ("later_skylab", "iss_rna", "iss_bone", "iss_cytokines")
VALUE_CONTROLS = ("immediate", "never", "mean2", "mean_all", "clock", "level", "fraction")
EVENT_CONTROLS = ("pooled", "day", "magnitude", "rectangle", "average")


def cytokines(three_pre=False):
    with (HERE/"cumulative"/"crucian2014.csv").open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if [r["marker"] for r in rows] != "IL-1ra G-CSF FGFb Tpo VEGF CCL2 CCL3 CCL4 CCL5 CXCL5".split():
        raise ValueError("Check cytokine order and membership")
    cols = ("pre180", "pre45", "pre10", "d15", "d30", "d60", "d120", "d180")
    a = np.array([[float(r[k]) for k in cols] for r in rows])
    if not np.isfinite(a).all() or (a <= 0).any():
        raise ValueError("Expected positive, uncensored means")
    baseline = a[:, :3].mean(axis=1) if three_pre else a[:, 0]
    return np.log2(a[:, 3:]/baseline[:, None])


def splits(iss):
    return {"calibration": (skylab(), SKY_DAYS, CAL),
            "later_skylab": (skylab(), SKY_DAYS, (6, 7)),
            "iss_rna": (iss, ISS_DAYS, (3,)),
            "iss_bone": (bone_study(), BONE_DAYS, (2, 3, 4)),
            "iss_cytokines": (cytokines(), BONE_DAYS, (2, 3, 4)),
            "cytokines_alt": (cytokines(True), BONE_DAYS, (2, 3, 4))}


def roll(y, days, targets, **options):
    """Keep visits ordered. Earlier scored observations can enter later fits."""
    batches = []
    for i in targets:
        train, t = y[:, :i], days[:i]
        pred, state = forecasts(train, t, days[i], **options)
        signals = features(train, t)
        actual = y[:, i]
        if not np.isfinite(actual).all():
            raise ValueError("The chosen windows require complete numeric means")
        batches.append(dict(series=np.arange(len(y)), day=np.full(len(y), days[i]),
                            event=abs(actual) < signals["magnitude"],
                            features=signals, counts=state,
                            errors={k: abs(v-actual) for k, v in pred.items()}))

    def join(parts):
        if isinstance(parts[0], dict):
            return {k: join([b[k] for b in parts]) for k in parts[0]}
        return np.concatenate(parts, axis=-1)
    return join(batches)


def deletions(cal, fit):
    """Remove a series or a target day from selection loss. Prefixes stay intact."""
    out = {}
    for key in ("series", "day"):
        group = cal[key]
        selected = [fit(group != i) for i in np.unique(group)]
        out[key] = dict(Counter("pooled" if s is None else str(s) for s in selected))
    return out


def first_min(loss):
    return int(np.flatnonzero(loss <= loss.min()+1e-12)[0])


def value_fit(cal, detail=True):
    choices, info = {}, {}
    for name, grid in GRIDS.items():
        errors = cal["errors"][name]
        loss = errors.mean(axis=1)
        j = first_min(loss)
        choices[name] = j
        row = {"threshold": setting(grid[j]), "index": j}
        if detail:
            row["calibration_MAE"] = loss.tolist()
            row["omissions"] = deletions(cal, lambda keep: setting(grid[
                first_min(errors[:, keep].mean(axis=1))]))
        info[name] = row
    return choices, info


def value_report(run, choices, detail=True):
    errors = {k: v[choices.get(k, 0)] for k, v in run["errors"].items()}
    report = {"n": len(run["series"]), "MAE": {k: float(v.mean()) for k, v in errors.items()}}
    if detail:
        report["counts"] = {k: {s: int(v[choices[k]].sum()) for s, v in d.items()}
                            for k, d in run["counts"].items()}
        report["by_target"] = {str(day): {k: float(v[run["day"] == day].mean())
                                         for k, v in errors.items()}
                               for day in np.unique(run["day"])}
        report["area_profile_MAE"] = run["errors"]["area"].mean(axis=1).tolist()
    return report


def event_fit(cal):
    event = cal["event"]
    p = smoothed(event)
    fitted = {"pooled": {"threshold": None, "low": p, "high": p,
                         "brier": float(np.mean((event-p)**2))}}
    for name, grid in EVENT_GRIDS.items():
        signal = cal["features"][name]
        row = split_rule(signal, event, grid)
        row["omissions"] = deletions(cal, lambda keep: split_rule(
            signal[keep], event[keep], grid)["threshold"])
        fitted[name] = row
    return fitted


def event_report(run, fitted):
    event = run["event"]
    out = {"n": len(event), "closer": int(event.sum()), "Brier": {}, "counts": {}}
    for name, rule in fitted.items():
        high = np.zeros(len(event), dtype=bool)
        if rule["threshold"] is not None:
            high = run["features"][name] >= rule["threshold"]
        p = np.where(high, rule["high"], rule["low"])
        out["Brier"][name] = float(np.mean((event-p)**2))
        out["counts"][name] = {"high": int(high.sum()), "high_closer": int(event[high].sum()),
                               "low": int((~high).sum()), "low_closer": int(event[~high].sum())}
    return out


def rna_bound(y, variable, bins=24000, tol=5e-5):
    """Bracket error over every common threshold, including zero and no crossing."""
    t = ISS_DAYS[:-1]
    train = y[:, :-1]
    tau = fast_scale(train, t, variable)
    path = Path(train, t)
    grid = np.unique(np.r_[np.linspace(0, path.total.max(), bins+1),
                           path.cumulative.ravel()])
    # Delay increases monotonically with the threshold, including across flat
    # regions. After the last training day the slow coefficient must be zero.
    for iteration in range(21):
        # Above the largest observed area every slow column is zero. Give that
        # case its own point interval, even if the last segment is flat.
        d = np.minimum(path.starts(np.r_[grid, np.inf]), t[-1])
        if np.any(np.diff(d, axis=0) < -1e-10):
            raise ValueError("Cumulative onset must be nondecreasing")
        lo = np.vstack((d[:-2], d[-1:]))
        hi = d[1:]
        left = np.maximum(0., np.minimum(lo, hi)-1e-9)
        right = np.maximum(lo, hi)+1e-9
        bound = error_bounds(y, ISS_DAYS, tau, left, right)
        f, _ = predict(np.tile(train, (len(d), 1)), t, ISS_DAYS[-1],
                       np.tile(tau, len(d)), [d.ravel()])
        err = abs(f.reshape(d.shape)-y[:, -1])
        if np.any(bound > np.minimum(np.vstack((err[:-2], err[-1:])), err[1:])+1e-10):
            raise ValueError("The numerical floor must cover all endpoints")
        floor = bound.mean(axis=1)
        best = err.mean(axis=1).min()
        refine = floor[:-1] < best-tol
        if not refine.any() or iteration == 20:
            break
        grid = np.unique(np.r_[grid, ((grid[1:]+grid[:-1])/2)[refine]])
    return {"intervals": len(left), "refinements": iteration, "lower_MAE": float(floor.min()),
            "attained_MAE": float(best)}


def stable(rule):
    h = rule["threshold"]
    if h in (None, "never", 0):
        return False
    return all(rule["omissions"][key].get(str(h), 0) >= minimum
               for key, minimum in (("series", 12), ("day", 3)))


def decision(results, probability=False):
    controls = EVENT_CONTROLS if probability else VALUE_CONTROLS
    score = "Brier" if probability else "MAE"
    wins, both = [], []
    for k in MAIN:
        row = results[k]
        if row[score]["area"] < min(row[score][c] for c in controls)-1e-12:
            wins.append(k)
        if probability and min(row["counts"]["area"][s] for s in ("low", "high")) > 0:
            both.append(k)
    ok = stable(results["selection"]["area"])
    return {"stable_interior": ok, "beats_controls": wins,
            **({"both_groups_present": both} if probability else {}),
            "pass": ok and len(wins) == len(MAIN) and (not probability or len(both) == len(MAIN))}


def experiment(iss, variable=True, penalty=PENALTY):
    samples = splits(iss)
    detail = penalty == PENALTY
    options = dict(variable=variable, penalty=penalty)
    cal = roll(*samples.pop("calibration"), **options)
    choices, info = value_fit(cal, detail=detail)
    values = {"selection": info, "calibration": value_report(cal, choices, detail)}
    events = None
    if detail and variable:
        rates = event_fit(cal)
        events = {"selection": rates, "calibration": event_report(cal, rates)}
    for name, spec in samples.items():
        run = roll(*spec, **options)
        values[name] = value_report(run, choices, detail)
        if events:
            events[name] = event_report(run, rates)
    if detail:
        values["RNA_common_threshold"] = rna_bound(iss, variable)
        values["decision"] = decision(values)
    if events:
        events["decision"] = decision(events, probability=True)
    return values, events


def analysis(iss):
    primary, events = experiment(iss)
    out = {"grids": {k: [setting(s) for s in v] for k, v in GRIDS.items()},
           "primary": primary, "return": events, "fixed": experiment(iss, False)[0]}
    out["penalties"] = {name: {str(lam): experiment(iss, variable, lam)[0] for lam in (.001, .1)}
                        for name, variable in (("variable", True), ("fixed", False))}
    return out


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--download", action="store_true", help="retrieve missing pinned OSD-530 files")
    args = parser.parse_args()
    means, _, _ = load(args.download)
    print(json.dumps(analysis(scores(means)), indent=2, allow_nan=False))
