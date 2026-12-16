"""Exploratory diagnostics motivated by the observed transfer results."""
import argparse
import json
from itertools import product

import numpy as np

from analyze import scores
from combined_model import PENALTY, TAUS, estimate, matrix, samples, sigmoid, subset
from compare_combined import MARKERS, TESTS, beats_subsets, losses, studies, train
from source import load


def duplicate(cal, test, speed=False):
    """Use a second copy of magnitude in place of the fading term."""
    def x(data):
        m = data["M"]
        return np.column_stack([m, data["V"], m] if speed else [m, m])
    center, sd, w = estimate(x(cal), cal["return"], "return", PENALTY)
    return sigmoid(w[0]+((x(test)-center)/sd) @ w[1:])


def redundancy(cal, test, models):
    full = models["MVH"]
    tau = TAUS[full.index]
    if not np.isfinite(tau):
        raise ValueError("The short-memory approximation needs finite decay time")
    a, b, c = full.summary()["raw_slopes"]
    simplified = sigmoid(full.summary()["raw_intercept"]+(a+tau*c)*test["M"]+b*test["V"])
    predictions = {"duplicate_M": duplicate(cal, test), "duplicate_M_with_V": duplicate(cal, test, True),
                   "replace_H_by_tau_M": simplified}
    target = test["return"]
    return {"Brier": {k: float(((p-target)**2).mean()) for k, p in predictions.items()},
            "max_probability_change_tau_M": float(abs(simplified-full.predict(test)).max()),
            "probability_change_bound": float(abs(c)*test["O"][:, full.index].max()/4),
            "latest_gap_decay": float(np.exp(-test["gap"].min()/tau))}


def iron_sensitivity(data, models, rule):
    def evaluate(mask):
        loss = losses(subset(data, mask), "return", models, rule)
        return {"n": int(mask.sum()), "gain_over_M": loss["M"]-loss["MVH"],
                "gain_over_split": loss["split"]-loss["MVH"],
                "beats_subsets": beats_subsets(loss, "return")}

    ids = data["series"]
    return {"group": {g: evaluate(ids % 2 == i) for i, g in enumerate(("women", "men"))},
            "day": {str(t): evaluate(data["day"] == t) for t in np.unique(data["day"])},
            "omit_marker": {k: evaluate(ids//2 != i) for i, k in enumerate(MARKERS)},
            "omit_calculated": evaluate(~np.isin(ids//2, [MARKERS.index(m) for m in
                                                          ("body_iron", "Tf_index")]))}


def path_dominance(u, v, t):
    """Compare |u| and |v| pointwise and for all trailing integrals.

    Include launch at zero. Inside each interval insert all zeroes of u, v,
    u-v and u+v. The difference of magnitudes is then linear and has fixed
    sign on each subinterval. Its trailing integral is monotone there.
    """
    t = np.r_[0., t]
    u, v = np.r_[0., u], np.r_[0., v]
    if u.shape != t.shape or v.shape != t.shape or np.any(np.diff(t) <= 0):
        raise ValueError("Check increasing times and matched trajectories")
    grid = list(t)
    for z in (u, v, u-v, u+v):
        for j in np.flatnonzero(z[1:]*z[:-1] < 0):
            grid.append(t[j]+(t[j+1]-t[j])*z[j]/(z[j]-z[j+1]))
    grid = np.unique(grid)
    diff = abs(np.interp(grid, t, u))-abs(np.interp(grid, t, v))
    area = np.diff(grid)*(diff[1:]+diff[:-1])*.5
    tail = np.cumsum(area[::-1])[::-1]
    return {"pointwise": bool(diff.min() >= -1e-12),
            "trailing": bool(tail.min() >= -1e-12),
            "current_strict": bool(diff[-1] > 1e-12),
            "speed_strict": bool(abs(u[-1]-u[-2]) > abs(v[-1]-v[-2])+1e-12)}


def rna_dominance(iss, t):
    event = abs(iss[:, -1]) < abs(iss[:, -2])
    if event.sum() != 2 or len(event) != 3:
        raise ValueError("This diagnostic is specific to the three RNA outcomes")
    other = iss[~event, :-1][0]
    return [path_dominance(other, v, t) for v in iss[event, :-1]]


def rank_grid(cal, tests, limit=5):
    """Search for a common ordering, then repeat with each test left out.

    An exploratory search using the scored data. Rank only within target day
    and study. Fix the scale of each coordinate on early Skylab.
    """
    w = np.array(list(product(range(-limit, limit+1), repeat=3)))
    w = w[np.gcd.reduce(abs(w), axis=1) == 1]
    w = w[np.argsort(abs(w).sum(axis=1), kind="stable")]
    data = {"early": cal, **tests}
    pairs = {}
    for key, d in data.items():
        event = d["return"].astype(bool)
        pairs[key] = np.where((d["day"][:, None] == d["day"]) & event[:, None] & ~event)
        if not len(pairs[key][0]):
            raise ValueError("No comparable outcomes at the same target date")
    values = []
    for index in range(len(TAUS)):
        scales = matrix(cal, "MVH", index).std(axis=0)
        rows = []
        for key, d in data.items():
            yes, no = pairs[key]
            x = matrix(d, "MVH", index)/scales
            diff = (x[yes]-x[no]) @ w.T
            rows.append(((diff > 1e-12)+.5*(abs(diff) <= 1e-12)).mean(axis=0))
        values.append(np.stack(rows, axis=1))
    scores = np.concatenate(values)

    def pick(mask):
        # Best minimum concordance, then best mean, shortest decay and
        # smallest sum of absolute integer weights, then lexicographic.
        eligible = scores[:, mask]
        worst = eligible.min(axis=1)
        ids = np.flatnonzero(worst >= worst.max()-1e-12)
        means = eligible[ids].mean(axis=1)
        j = int(ids[np.flatnonzero(means >= means.max()-1e-12)[0]])
        tau = TAUS[j//len(w)]
        return {"tau_days": "infinite" if np.isinf(tau) else tau,
                "weights": w[j % len(w)].tolist(),
                "concordance": dict(zip(data, scores[j].tolist()))}

    names = np.array(list(data))
    return {"candidates": len(scores),
            "above_half_everywhere": int((scores.min(axis=1) > .5+1e-12).sum()),
            "all_seen": pick(names != ""),
            "excluded": {key: pick(names != key) for key in tests}}


def diagnostics(iss):
    spec = studies(iss)
    cal = samples(*spec["calibration"])
    models, rule = train(cal, "return")
    tests = {k: samples(*spec[k]) for k in TESTS}
    scenarios = [rna_dominance(iss, t) for t in product((4, 5, 6), (23, 30, 37), (46, 60, 74))]
    return {"calibration_M_H_correlation": float(np.corrcoef(
                cal["M"], cal["H"][:, models["MVH"].index])[0, 1]),
            "rank_grid": rank_grid(cal, tests),
            "redundancy": {k: redundancy(cal, test, models) for k, test in tests.items()},
            "iron_sensitivity": iron_sensitivity(tests["iss_iron"], models, rule),
            "RNA_dominance": rna_dominance(iss, spec["iss_rna"][1][:-1]),
            "RNA_both_pairs_by_calendar": {k: sum(all(row[k] for row in pair) for pair in scenarios)
                                           for k in scenarios[0][0]}}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--download", action="store_true", help="retrieve missing pinned OSD-530 files")
    args = parser.parse_args()
    means, _, _ = load(args.download)
    print(json.dumps(diagnostics(scores(means)), indent=2, allow_nan=False))
