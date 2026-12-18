"""Descriptive orientation of all Skylab pairs with the two blind rules."""
import json
from itertools import combinations

import numpy as np

from arrow_data import rows, skylab
from coupling_models import moments
from coupling_trials import scores

SEED, SHUFFLES, TOL = 182603, 2000, 1e-10
RULES = ("independent", "autonomous")


def labels(which):
    old = rows("skylab/measurements.csv")
    extra = {r["measure"]: r for r in rows("responses/additional_means.csv")}
    earlier = {r["measure"]: r for r in rows("responses/edition_1974.csv")}
    names = []
    for r in old:
        key = r["measure"]
        rec = {**extra[key], **(earlier.get(key, {}) if which == "1974" else {})}
        if which == "first_eight" or (rec["d73"] and rec["d82"]):
            names.append(key)
    return names


def votes(z):
    """Exclude singular designs or residuals in either orientation, before scoring."""
    n = z.shape[1]
    if n < 6 or z.shape[-1] != 2:
        raise ValueError("Need at least six visits per pair")
    v = z-z.mean(axis=1, keepdims=True)
    sd = np.sqrt((v*v).mean(axis=1, keepdims=True))
    v /= np.where(sd > 0, sd, 1.)
    joint = np.concatenate((np.ones((len(v), n-1, 1)), v[:, :-1], v[:, 1:]), axis=2)
    ok = np.linalg.matrix_rank(joint) == 5
    out = {k: np.full(len(v), np.nan) for k in RULES}
    if ok.any():
        for k, s in scores(moments(v[ok])).items():
            out[k][ok] = np.where(abs(s) <= TOL, 0., np.sign(s))
    return out


def describe(s):
    v = s[np.isfinite(s)]
    return {"valid": len(v), "excluded": int(len(s)-len(v)), "correct": int((v > 0).sum()),
            "wrong": int((v < 0).sum()), "ties": int((v == 0).sum()),
            "accuracy": float(.5+.5*v.mean()) if len(v) else None}


def examine(y, names, orders):
    if len(y) != len(names):
        raise ValueError("Check table and labels")
    ij = np.array(list(combinations(range(len(y)), 2)))
    z = y[ij].transpose(0, 2, 1)
    raw, log = votes(z), votes(np.log2(z))
    reverse = votes(np.log2(z[:, ::-1, ::-1]))
    checks = {k: [] for k in RULES}
    for block in np.array_split(orders, 40):
        films = np.log2(y[:, block].transpose(1, 0, 2))
        films = films[:, ij].transpose(0, 1, 3, 2).reshape(-1, y.shape[1], 2)
        for k, s in votes(films).items():
            checks[k].extend(.5+.5*np.nanmean(s.reshape(len(block), len(ij)), axis=1))
    out = {}
    for k in RULES:
        if not np.array_equal(log[k], -reverse[k], equal_nan=True):
            raise ArithmeticError("Reversal check failed")
        result = describe(log[k])
        a = result["accuracy"]
        shuffled = np.asarray(checks[k])
        out[k] = {"log2": result, "raw": describe(raw[k]),
                  "omit_one": {name: describe(log[k][(ij != i).all(axis=1)])["accuracy"]
                               for i, name in enumerate(names)},
                  "common_orders": {"trials": len(shuffled), "mean": float(shuffled.mean()),
                                    "central_95": np.quantile(shuffled, [.025, .975]).tolist(),
                                    "at_least_as_high": int((shuffled >= a-TOL).sum())}}
    return out


def study():
    rng = np.random.default_rng(SEED)
    common = {n: np.stack([rng.permutation(n) for _ in range(SHUFFLES)]) for n in (8, 10)}
    return {"seed": SEED, "rank_check": {str(n): {"residual_df": n-4, "enough": n >= 6}
                                          for n in (4, 5, 8, 10)},
            "tables": {k: examine(y, labels(k), common[y.shape[1]]) for k, y in skylab().items()}}


if __name__ == "__main__":
    print(json.dumps(study(), indent=2, allow_nan=False))
