"""Strict reversals in consecutive triples, accounting for ties and time order."""
import argparse
import json
from itertools import permutations
from math import factorial

import numpy as np

from analyze import scores
from compare_reference import (ADDED, FOLDER, MAIN, SAME_DAYS, SKY_DAYS,
                               schedule, skylab, tables)
from reference_bounds import STRATA
from reference_transfer import GROUPS, okada
from source import load, parse


def events(a, b, c):
    """Integer quantities. Expected and centered counts are multiplied by three."""
    x = np.sign(b-a)
    y = np.sign(c-b)
    strict = (x*y == -1)
    distinct = (x*y != 0) & (a != c)
    expected3 = distinct.astype(int)+((x != 0) | (y != 0))
    return {"reversed": strict, "continued": x*y == 1, "adjacent_tie": x*y == 0,
            "all_distinct": distinct, "reversed_distinct": strict & distinct,
            "expected3": expected3, "centered3": 3*strict-expected3}


def summarize(e):
    totals = {k: int(v.sum()) for k, v in e.items()}
    distinct = totals["all_distinct"]
    out = {"n": int(e["reversed"].size),
           **{k: totals[k] for k in ("reversed", "continued", "adjacent_tie",
                                      "all_distinct", "reversed_distinct")},
           "expected": totals["expected3"]/3, "difference": totals["centered3"]/3,
           "deficit": bool(totals["centered3"] < 0),
           "deficit_distinct": bool(3*totals["reversed_distinct"] < 2*distinct),
           "continuation_wins": totals["continued"] > totals["reversed"]}
    return out


def gather(a, targets):
    t = np.asarray(targets)
    if (a.ndim != 2 or not a.size or t.ndim != 1 or not t.size or np.any(np.diff(t) <= 0)
            or t.min() < 2 or t.max() >= a.shape[1] or not np.isfinite(a[:, :t.max()+1]).all()):
        raise ValueError("Check targets and complete chronological prefix")
    return events(a[:, t-2], a[:, t-1], a[:, t])


def orders(a, targets):
    """Enumerate all flight column orders, collapsing irrelevant leading columns."""
    k = max(targets)+1
    pos = np.unique([j-i for j in targets for i in (0, 1, 2)])
    ix = np.array(list(permutations(range(k), len(pos))))
    # Keep one result for each ordering of the columns that actually enter a triple.
    # Each such ordering appears factorial(k-len(pos)) times among all permutations.
    u = np.searchsorted(pos, targets)
    observed = int(gather(a, targets)["centered3"].sum())
    scores_by_order = np.zeros(len(ix), dtype=int)
    block = max(1, 250000//len(a))
    for j in range(0, len(ix), block):
        seg = ix[j:j+block]
        for i in u:
            e = events(a[:, seg[:, i-2]], a[:, seg[:, i-1]], a[:, seg[:, i]])
            scores_by_order[j:j+block] += e["centered3"].sum(axis=0)
    return observed, scores_by_order, factorial(k-len(pos))


def order_report(observed, shuffled, repeat):
    return {"orders": len(shuffled)*repeat,
            "as_low_or_lower": int((shuffled <= observed+1e-10).sum())*repeat,
            "mean_centered": float(shuffled.mean()/3), "observed_centered": float(observed/3)}


def describe(spec, group_count=1):
    a, days, targets = spec
    if len(a) % group_count:
        raise ValueError("Every marker must have all the requested groups")
    e = gather(a, targets)
    out = summarize(e)
    out["dates"] = {str(days[d]): summarize({k: v[:, j] for k, v in e.items()})
                    for j, d in enumerate(targets)}
    n = len(a)//group_count
    # Delete one marker across all strata and times, keeping the others fixed.
    delta = e["centered3"].reshape(n, -1).sum(axis=1)
    distinct = (3*e["reversed_distinct"]-2*e["all_distinct"]).reshape(n, -1).sum(axis=1)
    out["omit_marker"] = {"cases": n, "deficits": int((delta.sum()-delta < 0).sum()),
                          "distinct_deficits": int((distinct.sum()-distinct < 0).sum())}
    out["permutations"] = order_report(*orders(a, targets))
    return out


def combined(tests):
    order = [orders(tests[k][0], tests[k][2]) for k in SAME_DAYS]
    sizes = np.array([len(tests[k][0])*len(tests[k][2]) for k in SAME_DAYS])
    actual = np.array([v[0] for v in order])
    shuffled = np.stack([v[1] for v in order])
    return {"pooled": order_report(actual.sum(), shuffled.sum(axis=0), 1),
            "equal_tables": order_report((actual/sizes).mean(),
                                         (shuffled/sizes[:, None]).mean(axis=0), 1)}


def new_test():
    a, table, _, group = okada()
    raw = a[:, 1:]
    result = {}
    for key, keep in (("primary", table <= 3), ("derived", table == 4)):
        summary = describe(schedule(raw[keep]), 2)
        groups = {g: describe(schedule(raw[keep & (group == g)])) for g in GROUPS}
        by_table = {str(t): describe(schedule(raw[table == t]), 2) for t in np.unique(table[keep])}
        passed = all(d["deficit"] and d["deficit_distinct"] for d in (summary, *groups.values()))
        result[key] = {"overall": summary, "groups": groups, "tables": by_table,
                       "criterion": passed}
    return result


def analysis(iss, other):
    tests = tables(iss)
    rows = {k: describe(tests[k], STRATA.get(k, 1)) for k in MAIN}
    late = {}
    for edition in ("1989", "1974"):
        v = skylab(edition)
        late[edition] = describe((v[np.isfinite(v).all(axis=1)], SKY_DAYS, (8, 9)))
    pre = other[:, :3].mean(axis=1)
    # Strictly increasing row-wise transforms preserve order. Use raw means.
    background = {str(c): describe((other[pre >= c, 3:], tests["iss_rna"][1], (3,)))
                  for c in (1, 10, 100)}
    return {"tests": rows, "common_order": combined(tests), "late_skylab": late,
            "background_RNA": background, "okada": new_test()}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--download", action="store_true", help="retrieve missing pinned group summaries")
    args = parser.parse_args()
    means, _, _ = load(args.download)
    print(json.dumps(analysis(scores(means), parse(11, args.download, background=True)),
                     indent=2, allow_nan=False))
