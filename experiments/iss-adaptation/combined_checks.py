"""Sensitivity to training examples, regularization, timing and visit order."""
import argparse
import json
from collections import Counter
from itertools import islice, permutations, product

import numpy as np

from analyze import scores
from combined_model import ENDPOINTS, PENALTY, TAUS, samples, signals, subset
from compare_combined import TESTS, beats_subsets, losses, studies, train
from source import load


def gain(models, data, single_tau=False):
    """Positive when adding speed and history improves Brier over magnitude."""
    y = data["return"]
    m = models["M"].predict(data, single_tau=single_tau)
    full = models["MVH"].predict(data, single_tau=single_tau)
    return (m-y)**2-(full-y)**2


def order_check(models, y, days, targets, block=512):
    """Enumerate all flight column orders, preserving simultaneous group values."""
    tau = TAUS[models["MVH"].index]
    orders = permutations(range(max(targets)+1))
    values = []
    while True:
        batch = list(islice(orders, block))
        if not batch:
            break
        indices = np.array(batch)
        x = y[:, indices].transpose(1, 0, 2).reshape(len(batch)*len(y), -1)
        batch_gain = []
        for i in targets:
            d = signals(x[:, :i], days[:i], taus=(tau,))
            d["return"] = (abs(x[:, i]) < d["M"]).astype(float)
            batch_gain.append(gain(models, d, single_tau=True).reshape(len(batch), len(y)))
        values.extend(np.concatenate(batch_gain, axis=1).mean(axis=1))
    a = np.array(values)
    # permutations(range(n)) begins with the chronological order.
    return {"orders": len(a), "observed_gain": float(a[0]), "mean_gain": float(a.mean()),
            "median_gain": float(np.median(a)), "gain_at_least_observed": int((a >= a[0]-1e-12).sum())}


def calendar(models, iss):
    out = []
    for dates in product((4, 5, 6), (23, 30, 37), (46, 60, 74)):
        d = samples(iss, [*dates, 120], (3,))
        out.append(float(gain(models, d).mean()))
    return {"runs": len(out), "improved": int((np.array(out) > 1e-12).sum()),
            "range_of_gain": [min(out), max(out)]}


def repeat(cal, tests, endpoint, penalty=PENALTY):
    models, rule = train(cal, endpoint, penalty)
    full = models["MVH"].summary()
    results = {k: losses(data, endpoint, models, rule) for k, data in tests.items()}
    return {"tau_days": full["tau_days"], "raw_slopes": full["raw_slopes"],
            "gain_over_M": {k: r["M"]-r["MVH"] for k, r in results.items()},
            "beats_subsets": [k for k, r in results.items() if beats_subsets(r, endpoint)],
            "beats_two_visit_mean": [k for k, r in results.items()
                                     if endpoint == "size" and r["MVH"] < r["mean2"]-1e-12]}


def omissions(cal, tests, endpoint, field):
    cases = {}
    for value in np.unique(cal[field]):
        reduced = subset(cal, cal[field] != value)
        cases[str(value)] = repeat(reduced, tests, endpoint)
    rows = list(cases.values())
    b = np.array([s["raw_slopes"] for s in rows])
    return {"cases": cases, "positive_slopes": (b > 0).sum(axis=0).tolist(),
            "tau_counts": dict(Counter(str(s["tau_days"]) for s in rows)),
            "wins_over_subsets": {k: sum(k in s["beats_subsets"] for s in rows) for k in tests},
            "wins_over_M": {k: sum(s["gain_over_M"][k] > 1e-12 for s in rows) for k in tests}}


def checks(iss):
    spec = studies(iss)
    cal = samples(*spec["calibration"])
    tests = {k: samples(*spec[k]) for k in TESTS}
    models, _ = train(cal, "return")
    result = {"order": {k: order_check(models, *spec[k]) for k in TESTS},
              "RNA_calendar": calendar(models, iss)}
    for ep in ENDPOINTS:
        result[ep] = {field: omissions(cal, tests, ep, field) for field in ("series", "day")}
        result[ep]["penalty"] = {str(r): repeat(cal, tests, ep, r) for r in (.005, .5)}
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--download", action="store_true", help="retrieve missing pinned OSD-530 files")
    args = parser.parse_args()
    means, _, _ = load(args.download)
    print(json.dumps(checks(scores(means)), indent=2, allow_nan=False))
