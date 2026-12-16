"""Post-score diagnostics for the two OSD-530 phases. No rule is refitted."""
import argparse
import json
from itertools import permutations

import numpy as np

from arrow_data import nasa
from arrow_flight import direction, pair, panels, vote
from source import GENES

DAYS = {"flight": [5., 30., 60., 120.], "postflight": [3., 30., 60., 120.]}
N = len(GENES)


def measures(y):
    return {"selected": pair(y[:N]), "panels": pair(panels(y[:N])), "other": pair(y[N:])}


def matched_rows(raw, y, neighbors=100):
    """Match within phase by the order-independent mean. Allow reuse of comparison rows."""
    mean = np.log1p(raw.mean(axis=1))
    other = mean[N:]
    closest = np.stack([np.argsort(abs(other-x), kind="stable")[:neighbors] for x in mean[:N]])
    votes = vote(direction(y[N:]))[closest]
    per_row = .5+.5*votes.mean(axis=1)
    ratios = np.exp(abs(other[closest]-mean[:N, None]))
    eligible = ratios[:, -1] <= 2.
    selected = vote(direction(y[:N]))
    return {"neighbors": neighbors, "unique_background_rows": int(len(np.unique(closest))),
            "mean_accuracy": float(per_row.mean()),
            "range_of_accuracy": [float(per_row.min()), float(per_row.max())],
            "worst_ratio_one_plus_mean": float(ratios.max()),
            "all_neighbors_within_factor_two": {
                "rows": int(eligible.sum()),
                "selected": float(.5+.5*selected[eligible].mean()) if eligible.any() else None,
                "matched": float(per_row[eligible].mean()) if eligible.any() else None}}


def column_orders(y):
    """A four-frame score compares the first and last gaps, ignoring the middle gap."""
    all_orders = list(permutations(range(4)))
    candidates = [vote(direction(y[:, p])) for p in all_orders]
    votes = np.array(candidates)
    out = {}
    for key, block in (("selected", votes[:, :N]), ("other", votes[:, N:])):
        score = block.sum(axis=1)
        out[key] = {"orders": len(all_orders), "at_least_as_high": int((score >= score[0]).sum()),
                    "at_least_as_low": int((score <= score[0]).sum()),
                    "unique_scores": int(len(np.unique(score)))}
    return out


def controls(name, a):
    y = np.log2(a+1)
    bg = y[N:]
    centered = bg-bg.mean(axis=1, keepdims=True)
    shift = np.median(centered, axis=0)
    # This diagnostic is deliberately given the calendar. Do not treat it as blind accuracy.
    gaps = np.diff(DAYS[name])
    rates = np.diff(y, axis=1)/gaps
    adjusted = np.column_stack((np.zeros(len(y)), np.cumsum(rates, axis=1)))
    positive = (a[N:] > 0).all(axis=1)
    nonconstant = np.ptp(bg, axis=1) > 0

    def end_changes(b):
        d = abs(np.diff(b, axis=1))
        return {"median": np.median(d, axis=0).tolist(), "mean": d.mean(axis=0).tolist()}

    return {"median_shift": shift.tolist(), "subtract_shift": measures(y-shift),
            "nonconstant": {"original": pair(bg[nonconstant]),
                            "subtract_shift": pair(bg[nonconstant]-shift)},
            "positive_other": pair(bg[positive]), "zero_fraction": (a[N:] == 0).mean(axis=0).tolist(),
            "abs_changes": {"selected": end_changes(y[:N]), "other": end_changes(bg)},
            "nominal_days": DAYS[name], "calendar_assisted": measures(adjusted),
            "pseudocount": {str(c): measures(np.log2(a+c)) for c in (.1, 1., 10.)},
            "orders": column_orders(y), "matched": matched_rows(a, y)}


def analysis(phases):
    signs = {k: vote(direction(np.log2(v+1))) for k, v in phases.items()}

    def transition(section):
        x, y = [signs[k][section] for k in ("flight", "postflight")]
        return [[int(((x == i) & (y == j)).sum()) for j in (1, 0, -1)] for i in (1, 0, -1)]

    return {"phases": {k: controls(k, v) for k, v in phases.items()},
            "rows_flight_columns_postflight": {"order": ["correct", "tie", "wrong"],
                                                "selected": transition(slice(N)),
                                                "other": transition(slice(N, None))}}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--download", action="store_true", help="retrieve missing pinned group summaries")
    args = parser.parse_args()
    print(json.dumps(analysis(nasa(args.download)), indent=2, allow_nan=False))
