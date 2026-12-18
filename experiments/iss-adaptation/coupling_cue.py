"""Bayes accuracy of time orientation with an independent, fallible role cue."""
import json
from itertools import product
from math import sqrt

import numpy as np

from coupling_binary import SWAP, transition
from coupling_models import accuracy, logweight, moments, pair
from coupling_trials import simulate

SEED, CLIPS, FINITE = 182604, 30000, 5000
QUALITIES = (.5, .6, .75, .9, 1.)
LENGTHS = (3, 5, 16, 64, 256)


def clues(q):
    if not .5 <= q <= 1:
        raise ValueError("Role accuracy must be between .5 and 1")
    r = 2*q-1
    return {"flip": np.array([[q, 1-q], [1-q, q]]),
            "erase": np.array([[r, 0., 1-r], [0., r, 1-r]])}


def report(l, h, r, a):
    """Inputs are normalized advantages. Output probabilities are on the usual scale."""
    return {"labeled": (1+l)/2, "hidden": (1+h)/2, "role": (1+r)/2, "assisted": (1+a)/2,
            "lower": (1+max(h, l*r))/2, "upper": (1+h*(1-r)+l*r)/2}


def exact(laws, cue):
    """Four row distributions P, SP, RP, SRP. Integrate over hidden roles explicitly."""
    p, s, b, t = np.asarray(laws, float)
    if cue.shape[0] != 2 or (cue < 0).any() or not np.allclose(cue.sum(axis=1), 1.):
        raise ValueError("Require one probability law per role")
    if (np.asarray(laws) < 0).any() or not np.allclose(np.sum(laws, axis=1), 1.):
        raise ValueError("Check film probabilities")
    f = .5*(np.outer(cue[0], p)+np.outer(cue[1], s))
    rev = .5*(np.outer(cue[0], b)+np.outer(cue[1], t))
    l = .5*abs(p-b).sum()
    h = .25*abs(p+s-b-t).sum()
    r = .5*abs(cue[0]-cue[1]).sum()
    a = .5*abs(f-rev).sum()
    out = report(l, h, r, a)
    plus, minus = abs(p-b+s-t), abs(p-b-s+t)
    predicted = np.maximum(np.outer(cue.sum(axis=0), plus),
                           np.outer(abs(cue[0]-cue[1]), minus)).sum()/8
    out["identity_error"] = float(abs(predicted-a))
    return out


def copy_kernel(error=.1):
    """Fresh X and a lagged noisy copy of the preceding X. Stationary law is uniform."""
    x = np.arange(4)//2
    y = np.arange(4) % 2
    return .5*np.where(x[:, None] == y[None, :], 1-error, error)


def films(k, n):
    z = np.array(list(product(range(4), repeat=n)), dtype=int)
    def prob(seq):
        return k[seq[:, :-1], seq[:, 1:]].prod(axis=1)/4
    return np.stack([prob(v) for v in (z, SWAP[z], z[:, ::-1], SWAP[z[:, ::-1]])])


def finite(rng, n=FINITE):
    errors = {"identity": 0., "bounds": 0., "flip_min": 0., "erase_max": 0., "product": 0.}
    witness, max_diff = None, -1.
    for i in range(n):
        law = rng.dirichlet(np.full(4*(1+i % 12), .6)).reshape(2, 2, -1)
        if i % 2 == 0:
            # Force equality under simultaneous role exchange and reversal.
            law = .5*(law+law[::-1, ::-1])
        laws = np.stack([a.ravel() for a in (law, law[:, ::-1], law[::-1], law[::-1, ::-1])])
        cue = rng.dirichlet(np.full(2+i % 7, .8), size=2)
        got = exact(laws, cue)
        standardized = {k: exact(laws, c)["assisted"] for k, c in clues(got["role"]).items()}
        a = got["assisted"]
        checks = {"identity": got["identity_error"], "bounds": max(got["lower"]-a, a-got["upper"]),
                  "flip_min": standardized["flip"]-a, "erase_max": abs(standardized["erase"]-got["upper"]),
                  "product": abs(got["upper"]-a) if i % 2 == 0 else 0.}
        for key, err in checks.items():
            errors[key] = max(errors[key], float(err))
        spread = standardized["erase"]-standardized["flip"]
        if spread > max_diff:
            max_diff = spread
            witness = {"law": law.tolist(), "report": got, "same_role_accuracy": standardized}
    return {"cases": n, "forced_symmetric": (n+1)//2, "worst_errors": errors,
            "largest_observed_spread": max_diff, "example": witness}


def posterior(weights):
    """Columns hold P, SP, RP, SRP likelihoods on a uniformly randomized orbit."""
    p, s, b, t = weights.T
    z = p+s+b+t
    return (abs(p-b)+abs(s-t))/z, abs((p-b)+(s-t))/z, abs((p-b)-(s-t))/z


def gaussian(rng, a, n, size=CLIPS):
    m = pair(a, .3, sqrt(1-.3*a))
    shown = []
    time = rng.choice([-1, 1], size)
    role = rng.integers(2, size=size)
    order = np.column_stack((role, 1-role))
    for lo in range(0, size, 1000):
        sl = slice(lo, min(lo+1000, size))
        z = simulate(rng, m, n, len(time[sl]))
        y = moments(z).playback(time[sl]).relabel(order[sl])
        s = y.relabel([1, 0])
        w = np.stack([logweight(v, m) for v in (y, s, y.flipped(), s.flipped())], axis=1)
        shown.append(np.exp(w-w.max(axis=1, keepdims=True)))
    weights = np.vstack(shown)
    lv, hv, mv = posterior(weights)
    l, h = lv.mean(), hv.mean()
    p, s, b, t = weights.T
    result = []
    for q in QUALITIES:
        row = {}
        for key, cue in clues(q).items():
            # Direct Bayes decision on the randomly presented films and fresh role reports.
            obs = (rng.random((size, 1)) > cue[role].cumsum(axis=1)[:, :-1]).sum(axis=1)
            score = cue[0, obs]*(p-b)+cue[1, obs]*(s-t)
            direct = accuracy(score, time, tol=1e-12)
            # Integrate the role reports and both playback orientations for the same films.
            v = np.abs(np.outer(cue[0], p-b)+np.outer(cue[1], s-t)).sum(axis=0)/weights.sum(axis=1)
            predicted = np.maximum(hv, (2*q-1)*mv) if key == "flip" else hv*(2-2*q)+lv*(2*q-1)
            row[key] = {**report(l, h, 2*q-1, v.mean()), "direct": direct,
                        "averaged_se": float(v.std(ddof=1)/(2*sqrt(size))),
                        "identity_error": float(abs(v-predicted).max())}
        result.append(row)
    return {"a": a, "frames": n, "results": result}


def study():
    rng = np.random.default_rng(SEED)
    binary = {}
    for key, k in (("copy", copy_kernel()), ("xor", transition())):
        law = films(k, 7)
        binary[key] = [{name: exact(law, cue) for name, cue in clues(q).items()} for q in QUALITIES]
    return {"seed": SEED, "clips_per_setting": CLIPS, "binary_n7": binary,
            "finite": finite(rng), "gaussian": [gaussian(rng, a, n) for a in (.6, .5) for n in LENGTHS]}


if __name__ == "__main__":
    print(json.dumps(study(), indent=2, allow_nan=False))
