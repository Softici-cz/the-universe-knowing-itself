"""Reproduce the comparisons in responses/PLAN.md. Prints aggregate JSON."""
import argparse
import csv
import json
from pathlib import Path

import numpy as np

from analyze import scores
from opposing import PENALTY, basis, pair_turns, predict
from skylab_transfer import read_table
from source import load
from turns import summarize_turns

FOLDER = Path(__file__).resolve().parent / "responses"
SKY_DAYS = np.array([3.5, 5.5, 13.5, 20.5, 28.5, 38., 46.5, 58.5, 73., 82.])
ISS_DAYS = np.array([5., 30., 60., 120.])
PRIMARY = (3, 5, 6)
MATCHED = (3, 5, 6, 7)
PARAMETERS = {"half_time": (.5, PENALTY), "double_time": (2., PENALTY),
              "no_penalty": (1., 0.), "weak_penalty": (1., .001), "strong_penalty": (1., .1)}


def extended_table(edition="1989"):
    names, previous, prev_se = read_table()
    columns = ("d20_21", "d38", "d45_48", "d73", "d82")

    def read_more(field, old):
        with (FOLDER / f"additional_{field}.csv").open(newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        if [r["measure"] for r in rows] != names:
            raise ValueError("Check marker order against the original Skylab table")
        extra = np.array([[float(r[k] or "nan") for k in columns] for r in rows])
        x = np.empty((len(names), 1+len(SKY_DAYS)))
        x[:, [0, 1, 2, 3, 5, 8]] = old
        x[:, [4, 6, 7, 9, 10]] = extra
        return x

    mu, sem = read_more("means", previous), read_more("se", prev_se)
    if edition == "1974":
        with (FOLDER / "edition_1974.csv").open(newline="", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                i = names.index(row["measure"])
                sem[i, 7] = float(row["d45_48_se"])
                for j, k in enumerate(columns[-2:], start=9):
                    mu[i, j] = float(row[k] or "nan")
                    sem[i, j] = float(row[k+"_se"] or "nan")
    elif edition != "1989":
        raise ValueError("Unknown edition")
    missing = np.zeros_like(mu, dtype=bool)
    missing[names.index("ACTH" if edition == "1989" else "Insulin"), -2:] = True
    for v in (mu, sem):
        if not np.array_equal(np.isnan(v), missing) or np.any(v[~missing] <= 0):
            raise ValueError("Unexpected missing or nonpositive entry")
    return names, mu, sem


def log_change(mu):
    return np.log2(mu[:, 1:] / mu[:, :1])


def skylab(edition="1989"):
    return log_change(extended_table(edition)[1])


def forecast(y, days, index, history=None, **options):
    """Fit on the selected time prefix alone. Target values are used only for scoring."""
    h = np.arange(index) if history is None else np.asarray(history, dtype=int)
    if np.any(h < 0) or np.any(h >= index) or len(h) < 2:
        raise ValueError("Need at least two strictly earlier visits")
    train = y[:, h]
    keep = np.isfinite(train).all(axis=1)
    training_days, target = days[h], days[index]
    pred, details = predict(train[keep], training_days, target, **options)
    valid = np.isfinite(y[keep, index])
    ids = np.flatnonzero(keep)[valid]
    return dict(day=float(target), ids=ids, times=training_days, series=train[ids],
                actual=y[ids, index], predictions={k: p[valid] for k, p in pred.items()},
                details={k: (b[valid], tau) for k, (b, tau) in details.items()})


def errors(runs):
    return {name: np.concatenate([abs(r["predictions"][name] - r["actual"]) for r in runs])
            for name in runs[0]["predictions"]}


def average(runs):
    return {k: float(v.mean()) for k, v in errors(runs).items()}


def summarize(runs):
    e = errors(runs)
    step = np.concatenate([r["actual"] - r["series"][:, -1] for r in runs])
    previous = np.concatenate([r["series"][:, -1] - r["series"][:, -2] for r in runs])
    turns = step * previous < 0
    nonzero = step != 0
    correct, turn_hits = {}, {}
    for name in e:
        change = np.concatenate([r["predictions"][name] - r["series"][:, -1] for r in runs])
        hits = (change * step > 0) & (abs(change) > 1e-12)
        correct[name], turn_hits[name] = int(hits.sum()), int((hits & turns).sum())
    diagnostics = {}
    for name in runs[0]["details"]:
        train, active = [], []
        for r in runs:
            b, tau = r["details"][name]
            train.extend(abs(b @ basis(r["times"], tau).T - r["series"]).mean(axis=1))
            active.extend((abs(b) > 1e-9).sum(axis=1))
        diagnostics[name] = {"training_MAE": float(np.mean(train)),
                             "active_counts_from_zero": np.bincount(active, minlength=len(tau)+1).tolist()}
    extrema = [pair_turns(*r["details"]["k2"]) for r in runs]
    return {
        "n": int(len(step)), "dates": [r["day"] for r in runs],
        "MAE": average(runs), "median_AE": {k: float(np.median(v)) for k, v in e.items()},
        "direction": {"nonzero_steps": int(nonzero.sum()), "correct": correct,
                      "observed_reversals": int(turns.sum()), "correct_on_reversals": turn_hits},
        "fits": diagnostics,
        "pair_turn_by_target": sum(int((times <= r["day"]).sum()) for r, times in zip(runs, extrema)),
        "pair_turn_in_forecast_interval": sum(int(((times > r["times"][-1]) &
                                                 (times <= r["day"])).sum())
                                              for r, times in zip(runs, extrema)),
    }


def delete_checks(runs):
    e = errors(runs)
    ids = np.concatenate([r["ids"] for r in runs])
    day = np.concatenate([np.full(len(r["ids"]), r["day"]) for r in runs])
    result = {}
    for key, group in (("series", ids), ("visit", day)):
        if len(np.unique(group)) < 2:
            continue
        tests = {}
        for method in ("k1", "k2", "k3", "k4"):
            tests[method] = {}
            for ref in ("k1", "mean2", "mean_all", "parallel2"):
                if method != ref:
                    diffs = [(e[method]-e[ref])[group != x].mean() for x in np.unique(group)]
                    tests[method][ref] = [float(min(diffs)), float(max(diffs))]
        result[key] = tests
    return result


def compare(sky, iss):
    all_runs = {j: forecast(sky, SKY_DAYS, j) for j in range(2, len(SKY_DAYS))}
    primary = [all_runs[j] for j in PRIMARY]
    same = [forecast(sky, SKY_DAYS, j, MATCHED[:i]) for i, j in enumerate(MATCHED) if i >= 2]
    single = [forecast(iss, ISS_DAYS, 3)]
    result = {
        "Skylab_main": summarize(primary), "ISS": summarize(single),
        "Skylab_late_n3": summarize([all_runs[j] for j in (8, 9)]),
        "Skylab_same_missions": summarize(same),
        "Skylab_all": summarize(list(all_runs.values())),
        "Skylab_by_day": {str(r["day"]): {"n": len(r["ids"]), "MAE": average([r])}
                          for r in all_runs.values()},
        "ISS_panel_errors_mt_mucin_VDR": {k: v.tolist() for k, v in errors(single).items()},
        "Skylab_main_tables": {k: {m: float(e.reshape(3, -1)[:, columns].mean())
                                    for m, e in errors(primary).items()}
                               for k, columns in (("V", slice(0, 8)), ("VI", slice(8, None)))},
        "deletion_delta_MAE": {"Skylab_main": delete_checks(primary), "ISS": delete_checks(single)},
    }
    settings = {}
    for name, (scale, penalty) in PARAMETERS.items():
        opts = dict(scale=scale, penalty=penalty, extras=False)
        settings[name] = {
            "Skylab_main": average([forecast(sky, SKY_DAYS, j, **opts) for j in PRIMARY]),
            "ISS": average([forecast(iss, ISS_DAYS, 3, **opts)])}
    result["sensitivity"] = settings
    return result


def exploratory():
    checks = {}
    for year in ("1974", "1989"):
        names, mu, sem = extended_table(year)
        y = log_change(mu)
        late = [forecast(y, SKY_DAYS, j) for j in (8, 9)]
        checks[year] = {
            "late_MAE": average(late),
            "turns": {str(w): summarize_turns(mu, sem, w) for w in (0, 1, 2)},
        }
    common = y[[n not in ("ACTH", "Insulin") for n in names]]
    checks["common_13_late_MAE"] = average([forecast(common, SKY_DAYS, j) for j in (8, 9)])
    checks["through_day_59_turns"] = {str(w): summarize_turns(mu[:, :9], sem[:, :9], w)
                                      for w in (0, 1, 2)}
    subset = 1 + np.array(MATCHED)
    checks["same_missions_in_flight_only"] = {
        str(w): summarize_turns(mu[:, subset], sem[:, subset], w) for w in (0, 1, 2)}
    return checks


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--download", action="store_true", help="retrieve missing pinned OSD-530 files")
    args = parser.parse_args()
    means, _, _ = load(args.download)
    report = compare(skylab(), scores(means))
    report["exploratory"] = exploratory()
    print(json.dumps(report, indent=2, allow_nan=False))
