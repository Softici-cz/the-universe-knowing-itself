"""Time direction using only the values in a film and an orientation convention."""
import argparse
import json
from itertools import permutations

import numpy as np

from arrow_data import iss, nasa, skylab
from source import GROUPS, GENES, INDICES

TOL = 1e-12


def increments(y):
    a = np.asarray(y, float)
    if a.ndim != 2 or not a.shape[0] or a.shape[1] < 3 or not np.isfinite(a).all():
        raise ValueError("Supply finite clips with at least three frames")
    return np.diff(a, axis=1)


def direction(y):
    """Weighted decline in change magnitude. The score changes sign on reversal."""
    d = abs(increments(y))
    n = d.shape[1]+1
    w = (n-2*np.arange(1, n))/(n-2)
    total = d.sum(axis=1)
    return np.divide(d @ w, total, out=np.zeros(len(d)), where=total > 0)


def feature(y):
    d = increments(y)
    norm = np.linalg.norm(d, axis=1, keepdims=True)
    d = np.divide(d, norm, out=np.zeros_like(d), where=norm > 0)
    a = d[:, :, None]*d[:, None, :]
    return (a-a[:, ::-1, ::-1]).reshape(len(a), -1)


def vote(scores):
    return (scores > TOL).astype(int)-(scores < -TOL).astype(int)


def summary(scores):
    v = vote(scores)
    return {"n": len(v), "correct": int((v > 0).sum()), "wrong": int((v < 0).sum()),
            "tie": int((v == 0).sum()), "accuracy": float(.5+.5*v.mean()),
            "majority": int(np.sign(v.sum()))}


def pair(y, fn=direction):
    a, b = fn(y), fn(y[:, ::-1])
    if not np.array_equal(vote(a), -vote(b)):
        raise ArithmeticError("Forward and reverse decisions disagree after reorientation")
    return summary(a)


def describe(y, markers=None):
    out = {"whole": pair(y), "triples": [pair(y[:, j:j+3]) for j in range(y.shape[1]-2)]}
    if markers is not None:
        for key, clip in (("primary", y[:, -3:]), ("whole", y)):
            v = vote(direction(clip))
            left = [v[markers != m].mean() for m in np.unique(markers)]
            out[key+"_omissions"] = {"cases": len(left), "above_half": int((np.array(left) > 0).sum()),
                                     "range": [.5+.5*float(min(left)), .5+.5*float(max(left))]}
    return out


def combine(table_results):
    """Rows can be correlated. Give each table one vote in the mean."""
    counts = {k: sum(d[k] for d in table_results.values()) for k in ("n", "correct", "wrong", "tie")}
    a = np.array([row["accuracy"] for row in table_results.values()])
    return {**counts, "pooled": (counts["correct"]+.5*counts["tie"])/counts["n"],
            "equal_tables": float(a.mean()), "tables_above_half": int((a > .5).sum()),
            "tables_tied": int((a == .5).sum()), "everywhere": bool((a > .5).all())}


def folds(keys, target, grouped):
    if target.startswith("smith") or (grouped and target.startswith("zwart")):
        return [k for k in keys if k.split("_")[0] != target.split("_")[0]]
    return [k for k in keys if k != target]


def learned(data, grouped=False):
    means = {k: feature(y).mean(axis=0) for k, y in data.items()}
    out = {}
    for k, y in data.items():
        keys = folds(list(data), k, grouped)
        weights = np.mean([means[j] for j in keys], axis=0)
        out[k] = pair(y, lambda clip: feature(clip) @ weights)
    return {"tables": out, "overall": combine(out)}


def shuffled(data):
    all_orders = list(permutations(range(5)))
    result = {}
    for name, window in (("primary", slice(-3, None)), ("whole", slice(None))):
        values = [np.mean([summary(direction(y[:, p][:, window]))["accuracy"]
                           for y in data.values()]) for p in all_orders]
        result[name] = {"orders": len(values), "chronological": float(values[0]),
                        "at_least_as_high": int((np.array(values) >= values[0]-TOL).sum()),
                        "at_least_as_low": int((np.array(values) <= values[0]+TOL).sum()),
                        "mean": float(np.mean(values))}
    return result


def clinical():
    raw = iss()
    data = {k: np.log2(v[0]) for k, v in raw.items()}
    out = {k: describe(y, raw[k][1]) for k, y in data.items()}
    unit = {k: describe(v[0]) for k, v in raw.items()}

    def aggregate(rows):
        return {"primary": combine({k: d["triples"][-1] for k, d in rows.items()}),
                "whole": combine({k: d["whole"] for k, d in rows.items()}),
                "all_triples": [combine({k: d["triples"][i] for k, d in rows.items()})
                                for i in range(3)]}

    return {"tables": out, "overall": aggregate(out), "original_units": aggregate(unit),
            "shuffled": shuffled(data), "learned": learned(data), "grouped": learned(data, True)}


def panels(y):
    """A panel is reconstructed from median within-flight increments only."""
    return np.stack([np.r_[0., np.cumsum(np.median(increments(y[ix]), axis=0))] for ix in INDICES])


def rna(a):
    y = np.log2(a+1.)
    n = len(GENES)
    p = panels(y[:n])
    other = y[n:]
    means = a[n:].mean(axis=1)
    bands = np.searchsorted([1., 10., 100.], means, side="right")
    return {"panels": describe(p), "panel_scores": dict(zip(GROUPS, direction(p).tolist())),
            "selected": describe(y[:n]), "other": describe(other),
            "original_units_other": describe(a[n:]),
            "bands": {k: describe(other[bands == i]) for i, k in
                      enumerate(("below1", "1_to_10", "10_to_100", "100_or_more"))}}


def analysis(phases):
    return {"ISS": clinical(), "Skylab": {k: describe(np.log2(v)) for k, v in skylab().items()},
            "RNA": {k: rna(v) for k, v in phases.items()}}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--download", action="store_true", help="retrieve missing pinned group summaries")
    args = parser.parse_args()
    print(json.dumps(analysis(nasa(args.download)), indent=2, allow_nan=False))
