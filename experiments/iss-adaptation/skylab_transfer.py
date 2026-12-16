"""External response-shape check in pooled Skylab plasma chemistry.

Run beside model.py. No network access or individual measurements required.
"""
import csv
from itertools import product
import json
from pathlib import Path

import numpy as np

from model import TAUS, step

HERE = Path(__file__).resolve().parent
DATA = HERE / "skylab" / "measurements.csv"
VISITS = ("d3_4", "d5_6", "d13_14", "d27_30", "d58_59")
WINDOWS = ((3., 4.), (5., 6.), (13., 14.), (27., 30.), (58., 59.))
DAYS = np.mean(WINDOWS, axis=1)
# Fixed by the OSD-530 run in commit 1a5a3ef. Never optimized on Skylab.
BETA = 1.70
SEED = 20261216
REPEATS = 2000
TASKS = {
    "forecast_13_14": ((0, 1), 2),
    "reconstruct_13_14": ((1, 3, 4), 2),
    "forecast_58_59_with_midpoint": ((1, 2, 3), 4),
    "forecast_58_59_without_midpoint": ((1, 3), 4),
}


def read_table(path=DATA):
    with path.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    names = [r["measure"] for r in rows]
    if len(set(names)) != 15 or [r["table"] for r in rows] != ["V"]*8 + ["VI"]*7:
        raise ValueError("Expected distinct markers from both complete tables")
    fields = ("pre", *VISITS)
    values = np.array([[float(r[k]) for k in fields] for r in rows])
    errors = np.array([[float(r[k+"_se"]) for k in fields] for r in rows])
    if not np.isfinite(values+errors).all() or (values <= 0).any() or (errors < 0).any():
        raise ValueError("Check missing, nonpositive or invalid table entries")
    return names, values, errors


def changes(values):
    # All chemistry measurements are positive. Adding a count pseudocount
    # here would make predictions depend on a laboratory's choice of units.
    return np.log2(values[..., 1:] / values[..., :1])


def curve(x, times, target, beta, taus=TAUS):
    """Fit signed amplitude and grid tau using only the supplied training arrays."""
    x = np.asarray(x, dtype=float)
    t = np.asarray(times, dtype=float)
    taus = np.asarray(taus, dtype=float)
    if taus.ndim != 1 or not taus.size or not np.isfinite(taus).all() or np.any(taus <= 0):
        raise ValueError("Time scales must be positive and finite")
    if (t.ndim != 1 or len(t) < 2 or x.ndim < 1 or x.shape[-1] != len(t)
            or np.any(np.diff(t) <= 0) or not np.isfinite(t).all() or t[0] <= 0
            or not np.isfinite(x).all() or not np.isfinite(target) or target <= 0
            or target in t or not np.isfinite(beta) or beta <= 0):
        raise ValueError("Use distinct finite times with the target excluded")
    basis = step(t, taus[:, None], beta)
    den = (basis**2).sum(axis=1)
    dot = x @ basis.T
    idx = np.argmax(dot**2 / den, axis=-1)
    amplitude = np.take_along_axis(dot, idx[..., None], axis=-1)[..., 0] / den[idx]
    return amplitude * step(target, taus[idx], beta), taus[idx]


def predict(x, times, target, taus=TAUS):
    """Use a strict past-only baseline for forecasts and bracketing points for gaps."""
    t = np.asarray(times)
    shared, tau = curve(x, t, target, BETA, taus)
    ordinary, _ = curve(x, t, target, 1., taus)
    prev = np.searchsorted(t, target) - 1
    if prev < 0:
        raise ValueError("At least one past observation required")
    result = {"beta_1.70": shared, "beta_1": ordinary, "pre": np.zeros_like(shared),
              "last": x[..., prev]}
    if target > t[-1]:
        result["mean_last_two"] = x[..., -2:].mean(axis=-1)
    else:
        left, right = x[..., prev], x[..., prev+1]
        result["bracket_mean"] = (left + right) / 2
        w = (target - t[prev]) / (t[prev+1] - t[prev])
        result["linear"] = left + w * (right - left)
    return result, tau


def run(y, task, days=DAYS, taus=TAUS):
    train, target = TASKS[task]
    if target in train or (task.startswith("forecast") and max(train) >= target):
        raise ValueError("Invalid training visit")
    preds, tau = predict(y[..., list(train)], days[list(train)], days[target], taus)
    errors = {method: abs(p - y[..., target]) for method, p in preds.items()}
    return preds, errors, tau


def mae(errors):
    return {key: float(e.mean()) for key, e in errors.items()}


def calendar(y, task):
    train, target = TASKS[task]
    indices = [*train, target]
    combinations = product(*[(WINDOWS[i][0], DAYS[i], WINDOWS[i][1]) for i in indices])
    records = []
    for dates in combinations:
        days = DAYS.copy()
        days[indices] = dates
        records.append(mae(run(y, task, days)[1]))
    return {"scenarios": len(records),
            "beats": {k: sum(r["beta_1.70"] < r[k] for r in records)
                      for k in records[0] if k != "beta_1.70"},
            "MAE_min_max": [min(r["beta_1.70"] for r in records),
                            max(r["beta_1.70"] for r in records)]}


def stress(values, sem, task, rho):
    """Assume positive, moment-matched draws, not a resampling of people.

    rho is the latent-normal correlation between two entries that share
    a marker or a visit. Retain the same random numbers across scenarios.
    """
    g = np.random.default_rng(SEED)
    sigma = np.sqrt(np.log1p((sem / values)**2))
    deltas = []
    baseline = "bracket_mean" if task == "reconstruct_13_14" else "mean_last_two"
    for start in range(0, REPEATS, 50):
        size = min(50, REPEATS - start)
        z = (np.sqrt(1 - 2*rho)*g.normal(size=(size, *values.shape))
             + np.sqrt(rho)*g.normal(size=(size, len(values), 1))
             + np.sqrt(rho)*g.normal(size=(size, 1, values.shape[1])))
        simulated = values * np.exp(sigma*z - 0.5*sigma**2)
        errors = run(changes(simulated), task)[1]
        deltas.extend((errors["beta_1.70"] - errors[baseline]).mean(axis=1))
    return {"vs": baseline, "runs": REPEATS, "seed": SEED, "rho": rho,
            "lower_MAE": int((np.array(deltas) < 0).sum()),
            "MAE_difference_p05_p50_p95": np.quantile(deltas, [.05, .5, .95]).tolist()}


def omissions(names, errors):
    first = errors["beta_1.70"]
    i = int(first.argmax())
    leave_out = {k: (e.sum()-e)/(len(e)-1) for k, e in errors.items()}
    return {"largest_error": names[i], "share_of_total": float(first[i]/first.sum()),
            "MAE_without_largest": {k: float(v[i]) for k, v in leave_out.items()},
            "strict_wins_in_15_deletions": {
                k: int((leave_out["beta_1.70"] < v).sum()) for k, v in leave_out.items()
                if k != "beta_1.70"}}


def case(names, values, sem, task):
    y = changes(values)
    pred, errors, tau = run(y, task)
    first, target = TASKS[task]
    prior = max(i for i in first if i < target)
    true_change = np.sign(y[:, target] - y[:, prior])
    changed = true_change != 0
    fixed = errors["beta_1.70"]
    return {
        "train": [VISITS[i] for i in first], "target": VISITS[target],
        "MAE": mae(errors),
        "median_AE": {k: float(np.median(v)) for k, v in errors.items()},
        "MAE_table_V": mae({k: v[:8] for k, v in errors.items()}),
        "MAE_table_VI": mae({k: v[8:] for k, v in errors.items()}),
        "beta_1.70_strict_wins": {k: int((fixed < v).sum()) for k, v in errors.items()
                                  if k != "beta_1.70"},
        "direction_vs_last": {
            "nonzero_observed_changes": int(changed.sum()),
            "correct": {k: int(((np.sign(v-y[:, prior]) == true_change) & changed).sum())
                        for k, v in pred.items()}},
        "tau_lower_upper_counts": [int((tau == t).sum()) for t in (TAUS[0], TAUS[-1])],
        "timing": calendar(y, task),
        "exploratory_ISS_time_scales": fixed_time_check(y, task),
        "leave_one_marker_out": omissions(names, errors),
        "measurement_stress": [stress(values, sem, task, rho) for rho in (0., .25)],
        "MAE_denser_tau_grid": mae(run(y, task, taus=np.geomspace(2., 240., 1201))[1]),
        "per_marker": {name: {"tau": float(tau[i]), "observed": float(y[i, target]),
                              "estimate": {k: float(p[i]) for k, p in pred.items()}}
                       for i, name in enumerate(names)},
    }


def fixed_time_check(y, task):
    """Reuse each ISS panel time scale in turn. Only amplitude is fitted."""
    previous = json.loads((HERE / "results.json").read_text())["shared"]
    if not np.isclose(previous["beta"], BETA, rtol=0, atol=1e-12):
        raise ValueError("Check upstream OSD-530 version and frozen shape")
    result = {}
    for panel, t in previous["tau_days"].items():
        _, errors, _ = run(y, task, taus=np.array([t]))
        result[panel] = {"tau_days": t, "MAE": float(errors["beta_1.70"].mean())}
    return result


def main():
    labels, values, sem = read_table()
    return {key: case(labels, values, sem, key) for key in TASKS}


if __name__ == "__main__":
    print(json.dumps(main(), indent=2, allow_nan=False))
