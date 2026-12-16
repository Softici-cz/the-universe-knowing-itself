"""Bounds on every common linear smoother with nonnegative weights summing to one.

The optimizer only generates candidates. NumPy checks feasible forecast weights
and a lower bound from arbitrary signed residual multipliers independently.
"""
import argparse
import json

import numpy as np

from compare_reference import ADDED, FOLDER, SAME_DAYS, common, read_new, schedule
from moving_reference import batches


# The zero at launch gets the remaining mass of each block.
BLOCKS = (slice(0, 2), slice(2, 5), slice(5, 9))
STRATA = {"iss_bone": 2, "iss_iron": 2, "smith2012_urine": 2, "serum2022": 3}


def problem(tables, by_day=False, by_group=False):
    """Assemble design and loss groups. The normalization is local to each group."""
    design, actual, label = [], [], []
    for key, spec in tables.items():
        if not np.array_equal(spec[1], [15, 30, 60, 120, 180]) or tuple(spec[2]) != (2, 3, 4):
            raise ValueError("Bounds require the common five-visit calendar")
        count = STRATA.get(key, 1)
        if len(spec[0]) % count:
            raise ValueError("Incomplete strata")
        for block, (y, _, day, truth) in zip(BLOCKS, batches(*spec), strict=True):
            z = np.zeros((len(y), 9))
            z[:, block] = y
            design.append(z)
            actual.append(truth)
            for i in range(len(y)):
                group = f"/group{i % count}" if by_group and count > 1 else ""
                label.append(key+group+(f"/day{int(day)}" if by_day else ""))
    x, y = np.vstack(design), np.concatenate(actual)
    names, ids = np.unique(label, return_inverse=True)
    mask = (ids == np.arange(len(names))[:, None]).astype(float)
    last = np.zeros(9)
    mean = np.zeros(9)
    for b in BLOCKS:
        last[b.stop-1] = 1.
        mean[b.stop-2:b.stop] = .5
    scale = np.minimum(mask @ abs(x @ last-y), mask @ abs(x @ mean-y))
    if not np.isfinite(scale).all() or min(scale) <= 0:
        raise ValueError("Relative benchmark undefined for a perfect control")
    return x, y, names.tolist(), mask, scale


def bound(p, w, v):
    """Bound the optimum from both sides, using no optimization library."""
    x, y, names, mask, scale = p
    w, v = np.asarray(w, float), np.asarray(v, float)
    if (w.shape != (9,) or v.shape != y.shape or not np.isfinite(w).all()
            or not np.isfinite(v).all() or min(w) < 0 or any(w[b].sum() > 1+1e-12 for b in BLOCKS)):
        raise ValueError("Invalid candidate")
    ratio = (mask @ abs(x @ w-y))/scale
    # v'(Xw-y) <= sum_g max_{i in g} |v_i| * sum_{i in g} |(Xw-y)_i|
    #            <= max_g(relative loss_g) * sum_g max_{i in g} |v_i| * scale_g
    denominator = np.max(mask*abs(v), axis=1) @ scale
    if denominator <= 0:
        raise ValueError("Zero witness gives no lower bound")
    c = x.T @ v
    lower = (-v @ y + sum(min(0., c[b].min()) for b in BLOCKS))/denominator
    return {"lower": float(lower), "upper": float(max(ratio)),
            "ratios": dict(zip(names, ratio.tolist())),
            "weights_from_launch": [[max(0., float(1-w[b].sum())), *w[b].tolist()] for b in BLOCKS]}


def solve(p, witness=False):
    from scipy.optimize import linprog
    from scipy.sparse import bmat, eye, csr_matrix

    x, y, _, mask, scale = p
    n = len(y)
    budget = np.zeros((3, 9))
    for j, b in enumerate(BLOCKS):
        budget[j, b] = 1.
    # Variables are nine visit weights, n absolute errors and worst relative MAE.
    a = bmat([[csr_matrix(x), -eye(n), None], [-csr_matrix(x), -eye(n), None],
              [None, csr_matrix(mask), csr_matrix(-scale[:, None])],
              [csr_matrix(budget), None, None]], format="csr")
    result = linprog(np.r_[np.zeros(n+9), 1.], A_ub=a,
                     b_ub=np.r_[y, -y, np.zeros(len(mask)), np.ones(3)],
                     bounds=(0, None), method="highs",
                     options={"dual_feasibility_tolerance": 1e-9, "primal_feasibility_tolerance": 1e-9})
    if not result.success:
        raise ArithmeticError(result.message)
    w = np.maximum(0., result.x[:9])
    for b in BLOCKS:
        w[b] /= max(1., w[b].sum())
    multipliers = result.ineqlin.marginals
    v = multipliers[n:2*n]-multipliers[:n]
    out = bound(p, w, v)
    if max(abs(out[k]-result.fun) for k in ("lower", "upper")) > 2e-8:
        raise ArithmeticError("Primal and dual bounds do not agree")
    if witness:
        out["weights"] = w.tolist()
        out["multipliers"] = v.tolist()
    return out


def variants(data):
    yield "all", data, False
    yield "earlier_five", {k: v for k, v in data.items() if k not in ADDED}, False
    yield "new_two", {k: data[k] for k in ADDED}, False
    yield "alternatives", {**data, ADDED[0]: schedule(read_new(True, True)),
                           ADDED[1]: schedule(read_new(False, True))}, False
    yield "separate_groups", data, True
    for drop in SAME_DAYS:
        yield "without_"+drop, {k: v for k, v in data.items() if k != drop}, False


def analysis():
    data = common()
    out = {}
    for by_day, label in ((False, "tables"), (True, "table_dates")):
        row = {}
        for case, tables, by_group in variants(data):
            full = case in ("all", "earlier_five")
            sol = solve(problem(tables, by_day, by_group), full)
            row[case] = sol if full else [sol["lower"], sol["upper"]]
        out[label] = row
    return out


def verify(document):
    data = common()
    out = {}
    for by_day, key in ((False, "tables"), (True, "table_dates")):
        for case, tables, by_group in variants(data):
            if case not in ("all", "earlier_five"):
                continue
            r = document[key][case]
            checked = bound(problem(tables, by_day, by_group), r["weights"], r["multipliers"])
            lo, hi = checked["lower"], checked["upper"]
            if (not -1e-9 <= hi-lo <= 2e-8 or any(abs(checked[k]-r[k]) > 1e-10
                                                   for k in ("lower", "upper"))):
                raise ArithmeticError("Invalid certificate")
            out[key+"/"+case] = (lo, hi)
    return out


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify", action="store_true", help="check the saved bounds with NumPy alone")
    args = parser.parse_args()
    saved = FOLDER/"bounds.json"
    print(json.dumps(verify(json.loads(saved.read_text(encoding="utf-8"))) if args.verify else analysis(),
                     indent=2, allow_nan=False))
