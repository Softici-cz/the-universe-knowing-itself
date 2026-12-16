"""Exploratory order reconstruction beyond the seven-table discovery example."""
import argparse
import json
from itertools import islice, permutations

import numpy as np

from analyze import scores
from compare_reference import FOLDER, common, skylab
from reference_order import events
from reference_transfer import okada
from source import load, parse


def triplet_costs(matrix):
    """Integer costs for every possible ordered triple, including preflight."""
    a = np.asarray(matrix, float)
    if a.ndim != 2 or not a.shape[0] or a.shape[1] < 4 or not np.isfinite(a).all():
        raise ValueError("Provide preflight and at least three visits")
    n = a.shape[1]
    cost = np.zeros((n, n, n), dtype=int)
    for i, j, k in permutations(range(n), 3):
        cost[i, j, k] = events(a[:, i], a[:, j], a[:, k])["centered3"].sum()
    return cost


def reconstruct(a, block=32768):
    """Rank the known order among all n! permutations with and without a baseline."""
    cost = triplet_costs(a)
    k = len(cost)
    order = permutations(range(1, k))
    counts = {key: {} for key in ("free", "anchored")}

    def score(p):
        core = cost[p[:, :-2], p[:, 1:-1], p[:, 2:]].sum(axis=1)
        return {"free": core, "anchored": core+cost[0, p[:, 0], p[:, 1]]}

    actual = score(np.stack([np.arange(1, k), np.arange(k-1, 0, -1)]))
    while batch := list(islice(order, block)):
        for key, values in score(np.asarray(batch)).items():
            labels, n = np.unique(values, return_counts=True)
            freq = counts[key]
            for label, amount in zip(labels.tolist(), n.tolist()):
                freq[label] = freq.get(label, 0)+amount
    out = {}
    for key, freq in counts.items():
        forward, backward = actual[key]
        out[key] = {"orders": sum(freq.values()), "strictly_better": sum(n for v, n in freq.items()
                                                                         if v < forward),
                    "equal": freq[forward], "best_count": freq[min(freq)],
                    "chronological": float(forward/3), "reverse": float(backward/3),
                    "best": min(freq)/3}
    return out


def zero_anchor(y):
    return np.column_stack((np.zeros(len(y)), y))


def analysis(iss, other):
    d = common()
    combined = np.vstack([v[0] for v in d.values()])
    a, table, _, groups = okada()
    tests = {"pooled": zero_anchor(combined), "okada": a[table <= 3],
             "okada_RSS": a[table == 4], "RNA_panels": zero_anchor(iss)}
    for g in np.unique(groups):
        tests["okada_"+g] = a[(table <= 3) & (groups == g)]
    for key, spec in d.items():
        tests[key] = zero_anchor(spec[0])
        tests["omit_"+key] = zero_anchor(np.vstack([s[0] for k, s in d.items() if k != key]))
    pre = other[:, :3].mean(axis=1)
    for floor in (1, 10, 100):
        keep = pre >= floor
        tests[f"RNA_floor_{floor}"] = np.column_stack((pre[keep], other[keep, 3:]))
    for edition in ("1989", "1974"):
        v = skylab(edition)
        tests["Skylab_"+edition] = zero_anchor(v[np.isfinite(v).all(axis=1)])
    tests["Skylab_first_eight"] = zero_anchor(skylab()[:, :8])
    return {k: reconstruct(v) for k, v in tests.items()}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--download", action="store_true", help="retrieve missing pinned group summaries")
    args = parser.parse_args()
    means, _, _ = load(args.download)
    print(json.dumps(analysis(scores(means), parse(11, args.download, background=True)),
                     indent=2, allow_nan=False))
