"""Independent parallel updates on two bits. No normality or linear regression."""
import json
from itertools import product
from math import log

import numpy as np

from coupling_models import accuracy
from coupling_trials import CLIPS, LENGTHS

SEED = 182602
SWAP = np.array([0, 2, 1, 3])
U, V = .2, .1


def transition(u=U, v=V):
    if not (0 < u < 1 and 0 < v < 1):
        raise ValueError("Both bit flip rates must lie strictly inside (0,1)")
    k = np.zeros((4, 4))
    for x, y, i, j in product(range(2), repeat=4):
        k[2*x+y, 2*(x^i)+(x^y^j)] = (u if i else 1-u)*(v if j else 1-v)
    return k


def entropy(p):
    return -(p*np.log(np.where(p > 0, p, 1.))).sum(axis=-1)


def marginal(p, axes):
    """Last dimensions encode X, Y, X', Y' in that order."""
    z = p.reshape(len(p), 2, 2, 2, 2)
    remove = tuple(1+i for i in range(4) if i not in axes)
    return z.sum(axis=remove).reshape(len(p), -1)


def measures(p):
    """Conditional total correlation and the minimum of two information gains."""
    h0 = entropy(marginal(p, (0, 1)))
    joint = entropy(p.reshape(len(p), -1))
    cond = [entropy(marginal(p, (0, 1, 2+i)))-h0 for i in (0, 1)]
    self_only = [entropy(marginal(p, (i, i+2)))-entropy(marginal(p, (i,))) for i in (0, 1)]
    return np.array([sum(cond)-joint+h0, np.minimum(*(x-y for x, y in zip(self_only, cond)))])


def population(k):
    p = k[None, :, :]/4
    f, b = measures(p)[:, 0], measures(p.transpose(0, 2, 1))[:, 0]
    return {"D": float(np.sum(k*np.log(k/k.T))/4), "tc_fwd": float(f[0]),
            "tc_rev": float(b[0]), "min_fwd": float(f[1]), "min_rev": float(b[1])}


def enumerate_films(k, n):
    """All 4^n sequences under the stationary law, checking both scalar projections."""
    z = np.array(list(product(range(4), repeat=n)), dtype=int)
    def prob(record):
        return k[record[:, :-1], record[:, 1:]].prod(axis=1)/4
    p, q = prob(z), prob(z[:, ::-1])
    ff, bb = .5*(p+prob(SWAP[z])), .5*(q+prob(SWAP[z[:, ::-1]]))
    def total_variation(x, y):
        return float(.5*abs(x-y).sum())
    def scalar(values):
        idx = values@(2**np.arange(n))
        return total_variation(np.bincount(idx, weights=p), np.bincount(idx, weights=q))
    return {"frames": n, "known": .5+.5*total_variation(p, q), "hidden": .5+.5*total_variation(ff, bb),
            "scalar_tv": [scalar(z//2), scalar(z % 2)], "probability_sum": float(p.sum())}


def log_weight(counts, k):
    return (counts*np.log(k)).sum(axis=(1, 2))


def scores(counts, k):
    p = counts/counts.sum(axis=(1, 2), keepdims=True)
    b = p.transpose(0, 2, 1)
    ind, auto = measures(b)-measures(p)
    g = k[np.ix_(SWAP, SWAP)]
    fwd = np.logaddexp(log_weight(counts, k), log_weight(counts, g))
    rev = np.logaddexp(log_weight(counts, k.T), log_weight(counts, g.T))
    return {"independent": ind, "autonomous": auto, "hidden": fwd-rev}


def binary_trial(rng, stride, count=CLIPS):
    k = np.linalg.matrix_power(transition(), stride)
    ticks = stride*(max(LENGTHS)-1)+1
    # Draw independent bit flips and update both bits from the same old frame.
    u = rng.random((ticks-1, count)) < U
    v = rng.random((ticks-1, count)) < V
    x = rng.integers(2, size=count, dtype=np.int8)
    y = rng.integers(2, size=count, dtype=np.int8)
    z = np.empty((ticks, count), dtype=np.int8)
    z[0] = 2*x+y
    for i in range(1, ticks):
        x, y = x^u[i-1], x^y^v[i-1]
        z[i] = 2*x+y
    label = rng.choice([-1, 1], count)
    shuffle = rng.choice([False, True], (count, 1, 1))
    out = {}
    for n in LENGTHS:
        clip = z[::stride][:n].T
        code = 4*clip[:, :-1]+clip[:, 1:]+16*np.arange(count)[:, None]
        hist = np.bincount(code.ravel(), minlength=16*count).reshape(count, 4, 4)
        shown = np.where((label < 0)[:, None, None], hist.transpose(0, 2, 1), hist)
        hidden = np.where(shuffle, shown[:, SWAP][:, :, SWAP], shown)
        results = scores(hidden, k)
        results["known"] = log_weight(shown, k)-log_weight(shown, k.T)
        out[str(n)] = {name: accuracy(val, label) for name, val in results.items()}
    return out


def study():
    rng = np.random.default_rng(SEED)
    out = {"seed": SEED, "clips_per_setting": CLIPS, "u": U, "v": V}
    def h(p):
        return -p*log(p)-(1-p)*log(1-p)
    out["one_step_analytic_tc_rev"] = h(U+V-2*U*V)-h(V)
    for stride in (1, 2):
        k = np.linalg.matrix_power(transition(), stride)
        out[str(stride)] = {"K": k.tolist(), "population": population(k),
                            "exact": [enumerate_films(k, n) for n in range(2, 8)],
                            "trials": binary_trial(rng, stride)}
    return out


if __name__ == "__main__":
    print(json.dumps(study(), indent=2, allow_nan=False))
