"""Exploratory diagnostics after the planned cumulative tests. No settings feed back."""
import argparse
import json
from itertools import permutations, product

import numpy as np

from analyze import scores
from compare_activation import BONE_MARKERS
from compare_exposure import MAIN, event_fit, event_report, roll, splits, value_fit
from exposure import DOSE, Path, split_rule
from source import load

MEMORY = (.25, .5, 1., 2., 5., 10., 20., 40., 80., 160.)


def fading(path, tau):
    """Integral of |D(u)| exp(-(L-u)/tau) du with exact linear-piece updates."""
    if tau <= 0 or np.isnan(tau):
        raise ValueError("Positive decay time required")
    if np.isinf(tau):
        return path.total.copy()
    z = path.width/tau
    carry = np.exp(-z)
    avg = np.divide(-np.expm1(-z), z, out=np.ones_like(z), where=z > 0)
    add = tau*((avg-carry)*path.low+(1.-avg)*path.high)
    total = np.zeros(len(path.total))
    for j in range(z.shape[1]):
        total = carry[:, j]*total+add[:, j]
    return total


def cut_check(runs, keys, feature):
    """Every distinct common binary partition, without restricting the cut grid."""
    x = [runs[k]["features"][feature] for k in keys]
    edges = np.unique(np.concatenate(x))
    # A cut at the upper endpoint generates the same high group throughout
    # (lower, upper]. Outside this range all examples land on one side.
    cuts = edges[1:]
    both = np.ones(len(cuts), dtype=bool)
    positive = both.copy()
    for k, values in zip(keys, x):
        high = values[None, :] >= cuts[:, None]
        count = high.sum(axis=1)
        event = runs[k]["event"]
        both &= (count > 0) & (count < len(event))
        # Cross multiplication compares the observed fractions exactly.
        positive &= (high & event).sum(axis=1)*len(event) > event.sum()*count
    return {"partitions": len(cuts), "both_groups_everywhere": int(both.sum()),
            "higher_rate_everywhere": int((both & positive).sum())}


def within_visit(run, signal):
    """Concordance for closer vs other pairs with identical forecast dates."""
    wins, pairs = 0., 0
    for d in np.unique(run["day"]):
        here = run["day"] == d
        diff = signal[here & run["event"]][:, None]-signal[here & ~run["event"]]
        wins += (diff > 0).sum()+.5*(diff == 0).sum()
        pairs += diff.size
    return {"pairs": pairs, "concordance": float(wins/pairs) if pairs else None}


def order_diagnostic(y, targets, rate, pooled):
    """Expected Brier gain from current magnitude under arbitrary time order.

    Permute all flight columns through the last target together, keeping each
    marker's values and the simultaneous cross-marker patterns. Each ordered
    pair of distinct columns occurs equally often at any transition.
    """
    x = abs(y[:, :max(targets)+1])
    i, j = np.where(~np.eye(x.shape[1], dtype=bool))
    event = x[:, j] < x[:, i]
    p = np.where(x[:, i] >= rate["threshold"], rate["high"], rate["low"])
    return float(np.mean((pooled-event)**2-(p-event)**2))


def permute_history(y, t, targets, rule):
    """Reorder just the history before the last observation, never the outcome.

    Apply each permutation of earlier columns to all series together. Average
    the scores within each target first, then weight targets equally.
    """
    flipped, loss, orders = [], [], []
    for i in targets:
        idx = np.array([(*p, i-1) for p in permutations(range(i-1))])
        prefix = y[:, idx].transpose(1, 0, 2).reshape(-1, i)
        areas = Path(prefix, t[:i]).total.reshape(len(idx), len(y))
        flags = areas >= rule["threshold"]
        event = abs(y[:, i]) < abs(y[:, i-1])
        scores = np.where(flags, rule["high"], rule["low"])
        flipped.append(float((flags != flags[:1]).mean()))
        loss.append(float(np.mean((scores-event)**2)))
        orders.append(len(idx))
    return {"orders_per_target": orders, "mean_flip_fraction": float(np.mean(flipped)),
            "mean_Brier": float(np.mean(loss))}


def calendar(runs, iss, h):
    """Revisit the original timing grid, holding all measured values fixed."""
    scenarios = []
    for days in product((4, 5, 6), (23, 30, 37), (46, 60, 74)):
        area = Path(iss[:, :-1], days).total
        alternative = {"event": runs["iss_rna"]["event"], "features": {"area": area}}
        check = cut_check({**runs, "iss_rna": alternative}, MAIN, "area")
        scenarios.append((float(area.min()), bool((area >= h).all()),
                          bool(check["both_groups_everywhere"]),
                          bool(check["higher_rate_everywhere"])))
    return {"scenarios": len(scenarios), "range_of_minima": [min(v[0] for v in scenarios),
                                                            max(v[0] for v in scenarios)],
            "all_RNA_above_calibrated_cut": sum(v[1] for v in scenarios),
            "possible_to_split_all_tests": sum(v[2] for v in scenarios),
            "possible_to_increase_everywhere": sum(v[3] for v in scenarios)}


def chemistry_check(cal, run):
    """Keep the hold rule frozen when checking the isolated chemistry gain."""
    index = value_fit(cal, detail=False)[0]["hold"]
    errors = run["errors"]
    cols = {"hold": errors["hold"][index], "mean2": errors["mean2"][0],
            "last": errors["last"][0]}

    def summary(mask):
        return {k: float(v[mask].mean()) for k, v in cols.items()}

    ids = run["series"]
    return {"by_group": {k: summary(ids % 2 == i) for i, k in enumerate(("iRED", "ARED"))},
            "omit_marker": {k: summary(ids//2 != i) for i, k in enumerate(BONE_MARKERS)},
            "omit_day": {str(d): summary(run["day"] != d) for d in np.unique(run["day"])}}


def diagnostics(iss):
    data = splits(iss)
    runs = {k: roll(*spec) for k, spec in data.items()}
    cal = runs["calibration"]
    fit = event_fit(cal)
    h = fit["area"]["threshold"]
    a = cal["features"]["area"]
    out = {"equivalent_calibration_cut": {"open": float(a[a < h].max()),
                                         "closed": float(a[a >= h].min())},
           "RNA_calendar": calendar(runs, iss, h),
           "chemistry_hold": chemistry_check(cal, runs["iss_bone"])}
    for name, keys in [("all_tests", MAIN),
                       ("excluding_three_RNA_panels", tuple(k for k in MAIN if k != "iss_rna"))]:
        out[name] = {f: cut_check(runs, keys, f) for f in ("area", "magnitude")}
    profiles = []
    for tau in MEMORY:
        for name, (y, t, ix) in data.items():
            runs[name]["features"][tau] = np.concatenate([
                fading(Path(y[:, :i], t[:i]), tau) for i in ix])
        rule = split_rule(cal["features"][tau], cal["event"], DOSE)
        profile = {"tau_days": tau, **rule}
        profile["scores"] = {name: event_report(run, {tau: rule})["Brier"][tau]
                             for name, run in runs.items()}
        profiles.append(profile)
    # Select from finite memories only using the same calibration split.
    best = min(r["brier"] for r in profiles)
    chosen = next(r for r in profiles if r["brier"] <= best+1e-12)
    tau = chosen["tau_days"]
    out["memory_profiles"] = profiles
    out["selected_tau_days"] = tau
    for name, run in runs.items():
        y, t, ix = data[name]
        score = event_report(run, fit)["Brier"]
        area = run["features"]["area"]
        current = run["features"]["magnitude"] >= fit["magnitude"]["threshold"]
        recent = run["features"][tau] >= chosen["threshold"]
        out[name] = {
            "area_range": [float(area.min()), float(area.max())],
            "fading_differs_from_magnitude": int((current != recent).sum()),
            "permuted_area": permute_history(y, t, ix, fit["area"]),
            "within_visit": {label: within_visit(run, run["features"][key])
                             for label, key in [("area", "area"), ("magnitude", "magnitude"),
                                                ("fading", tau)]},
            "fading_counts": event_report(run, {tau: chosen})["counts"][tau],
            "magnitude_gain_over_pooled": score["pooled"]-score["magnitude"],
            "mean_gain_after_reordering": order_diagnostic(
                y, ix, fit["magnitude"], fit["pooled"]["low"])}
    return out


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--download", action="store_true", help="retrieve missing pinned OSD-530 files")
    args = parser.parse_args()
    means, _, _ = load(args.download)
    print(json.dumps(diagnostics(scores(means)), indent=2, allow_nan=False))
