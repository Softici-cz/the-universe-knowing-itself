"""Post-score diagnostics of the weights, ordering and the two-table obstruction."""
import json
from itertools import combinations, permutations

import numpy as np

from compare_reference import BONE_DAYS, FOLDER, common, schedule
from reference_order import events, orders
from reference_transfer import apply, compare, frozen, okada, summary


def two_tables(data):
    """Two supporting planes already prove the global table-date lower bound."""
    keys = ("iss_cytokines", "vitaminK2011")
    ref = json.loads((FOLDER/"bounds.json").read_text(encoding="utf-8"))
    u = ref["table_dates"]["all"]["weights"][0]
    planes = []
    actual = []
    for key in keys:
        a, b, c = data[key][0][:, :3].T
        base = min(abs(b-c).sum(), abs(.5*(a+b)-c).sum())
        residual = (b-c)+u*(a-b)
        s = np.sign(residual)
        planes.append(s @ np.stack([b-c, a-b, -b], axis=1)/base)
        actual.append(float(abs(residual).sum()/base))
    p, q = planes
    alpha = q[1]/(q[1]-p[1])
    mixed = alpha*p+(1-alpha)*q
    if not (0 <= alpha <= 1 and abs(mixed[1]) < 1e-12 and mixed[2] >= 0
            and np.allclose(mixed[0], actual, atol=1e-10, rtol=0)):
        raise ArithmeticError("Check the two active support planes")
    return {"planes": dict(zip(keys, np.array(planes).tolist())), "cytokine_fraction": float(alpha),
            "combination": mixed.tolist(), "day15_weight": u, "attained": actual}


def centered(a, ix):
    paths = a[:, ix]
    r = events(paths[:, :, :-2], paths[:, :, 1:-1], paths[:, :, 2:])
    return r["centered3"].sum(axis=2)


def ranking(v):
    best = v.min()
    return {"at_least_as_good": int((v <= v[0]+1e-12).sum()),
            "strictly_better": int((v < v[0]-1e-12).sum()),
            "true_score": float(v[0]/3), "minimum": float(best/3)}


def reconstruct(tables):
    """Use a common column order, accounting for actual ties in each triple."""
    ix = np.array(list(permutations(range(5))))
    rows, anchored, unadjusted, moves = [], [], [], []
    for key, spec in tables.items():
        a = spec[0]
        v = centered(a, ix)
        if not np.array_equal(v.sum(axis=0), orders(a, spec[2])[1]):
            raise ArithmeticError("Two order implementations disagree")
        rows.append(v)
        z = np.column_stack((np.zeros(len(a)), a))
        anchored.append(centered(z, np.column_stack((np.zeros(len(ix), int), ix+1))))
        paths = a[:, ix]
        e = events(paths[:, :, :-2], paths[:, :, 1:-1], paths[:, :, 2:])
        unadjusted.append(3*e["reversed"].sum(axis=(0, 2)))
        moves.append(abs(np.diff(paths, axis=2)).sum(axis=(0, 2)))
    score = np.array([a.sum(axis=0) for a in rows])
    combined = score.sum(axis=0)
    by_table = np.array([a.mean(axis=0) for a in rows])
    chosen = np.flatnonzero(combined == combined.min())
    dates = BONE_DAYS.astype(int)[ix]
    counts = {}
    for size in range(1, len(tables)+1):
        ids = list(combinations(range(len(tables)), size))
        sols = [ranking(score[list(u)].sum(axis=0)) for u in ids]
        counts[size] = {"cases": len(ids), "only_forward_reverse":
                        sum(s["at_least_as_good"] == 2 for s in sols)}
    anchor = np.vstack(anchored).sum(axis=0)
    return {"pooled": ranking(combined), "best_paths": dates[chosen].tolist(),
            "margin_to_next": float((np.unique(combined)[1]-combined.min())/3),
            "equal_tables": ranking(by_table.mean(axis=0)),
            "omit_table": {k: ranking(combined-v) for k, v in zip(tables, score)},
            "all_subsets": counts, "raw_turns": ranking(np.sum(unadjusted, axis=0)),
            "total_absolute_change": ranking(3*np.sum(moves, axis=0)),
            "preflight_anchor": {**ranking(anchor), "reverse_score": float(anchor[-1]/3)}}


def precision_check(model, reps=2000):
    """Deliberately perturb the rounding of reported means. No sampling inference."""
    a, table, marker, _ = okada()
    keep = (table != 4) & (marker != "pH")
    b = a[keep]
    labels = marker[keep]
    spec = schedule(np.log2(b[:, 1:]/b[:, :1]))
    w = frozen()
    err = compare(spec, w, model)
    drop = {m: summary(err, np.tile(labels != m, 3)) for m in np.unique(labels)}
    out = {"omit_marker": {k: v["ratio"] for k, v in drop.items()},
           "omissions_passed": sum(v["pass"] for v in drop.values())}
    # All source values used here are reported to one decimal place.
    rng = np.random.default_rng(20261216)
    shifts = rng.uniform(-.05, .05, (reps, *b.shape))
    values = (b[None, :, :]+shifts).reshape(-1, 6)
    d = np.log2(values[:, 1:]/values[:, :1])
    cal = apply(schedule(d), w).reshape(3, reps, -1)
    y = d.reshape(reps, -1, 5).transpose(2, 0, 1)
    def loss(p):
        return abs(p-y[2:]).mean(axis=(0, 2))
    better = np.minimum(loss(y[1:-1]), loss((y[:-2]+y[1:-1])/2))
    ratio = loss(cal)/better
    out["rounding"] = {"scenarios": reps, "wins": int((ratio < 1.).sum()),
                       "min_median_max": [float(q) for q in np.quantile(ratio, [0., .5, 1.])]}
    return out


if __name__ == "__main__":
    d = common()
    model = json.loads((FOLDER/"results.json").read_text(encoding="utf-8"))["model"]
    result = {"two_tables": two_tables(d), "ordering": reconstruct(d),
              "transfer_sensitivity": precision_check(model)}
    print(json.dumps(result, indent=2, allow_nan=False))
