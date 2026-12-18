"""Stationary coupled Gaussian rings, no reference levels or known initial state."""
import json
from itertools import combinations, permutations
from math import factorial

import numpy as np

from coupling_models import accuracy, cycle, logweight, moments
from coupling_trials import simulate

SEED, CLIPS, WEIGHT = 180613, 6000, .6
LENGTHS = (5, 16, 64, 256)


def orders(d):
    if d < 3:
        raise ValueError("Cycle needs at least three channels")
    return np.array([(0,)+tail for tail in permutations(range(1, d))])


def skew(order):
    d = len(order)
    out = np.zeros((d, d), int)
    out[np.roll(order, -1), order] = 1
    return out-out.T


def witness(a, b):
    """Integer-valued trace with opposite likelihood signs for two cycle assignments."""
    i = np.flatnonzero((a != b).any(axis=0))[0]
    u = np.eye(len(a), dtype=int)[i]
    v = (a-b)@u
    z = np.zeros_like(u)
    return np.array([z, u, v, -u-v, z])


def conflicts(d):
    choices = orders(d)
    matrices = np.stack([skew(o) for o in choices])
    tested = 0
    minimum = np.inf
    for i, j in combinations(range(len(choices)), 2):
        a, b = matrices[i], matrices[j]
        z = witness(a, b)
        va, vb = (int(np.sum((z[1:]@m)*z[:-1])) for m in (a, b))
        if not va > 0 > vb:
            raise ArithmeticError("Conflict was not strict")
        minimum = min(minimum, va, -vb)
        tested += 1
    return {"channels": d, "roles": len(choices), "strict_conflicts": tested, "min_integer_margin": int(minimum),
            "bits_zero_loss": (factorial(d-1)-1).bit_length()}


def evaluate(shown, choice, model):
    """All assignments are anchored at channel 0. No revealed role enters the fits."""
    p = orders(len(model.a))
    inv = {tuple(o): j for j, o in enumerate(p)}
    reflected = [inv[(0,)+tuple(o[:0:-1])] for o in p]
    weights = np.stack([logweight(shown.relabel(o), model) for o in p], axis=1)
    back = weights[:, reflected]
    bit = p[:, 1] < p[:, -1]
    matches = bit[choice, None] == bit[None, :]
    def mix(w, mask=True):
        return np.logaddexp.reduce(np.where(mask, w, -np.inf), axis=1)
    rows = np.arange(len(choice))
    return {"full": weights[rows, choice]-back[rows, choice],
            "one_bit": mix(weights, matches)-mix(back, matches),
            "hidden": mix(weights)-mix(back)}


def experiment(rng, d, count=CLIPS):
    m = cycle([WEIGHT]*d)
    p = orders(d)
    raw = {n: {} for n in LENGTHS}
    for lo in range(0, count, 500):
        k = min(500, count-lo)
        role = rng.integers(len(p), size=k)
        label = rng.choice([-1, 1], size=k)
        z = simulate(rng, m, max(LENGTHS), k)
        for n in LENGTHS:
            shown = moments(z[:, :n]).playback(label).relabel(p[role].argsort(axis=1))
            for key, value in evaluate(shown, role, m).items():
                raw[n].setdefault(key, []).append(value*label)
    results = {}
    for n, scores in raw.items():
        margins = {name: np.concatenate(v) for name, v in scores.items()}
        out = {name: accuracy(v, np.ones(count)) for name, v in margins.items()}
        disagreement = np.sign(margins["full"]) != np.sign(margins["one_bit"])
        loss = .5*(np.sign(margins["full"])-np.sign(margins["one_bit"]))
        out.update(decisions_differ=int(disagreement.sum()), loss=float(loss.mean()),
                   paired_se=float(loss.std(ddof=1)/np.sqrt(count)))
        results[n] = out
    return results


def study():
    rng = np.random.default_rng(SEED)
    return {"seed": SEED, "clips_per_size": CLIPS, "weight": WEIGHT,
            "conflict_graphs": [conflicts(d) for d in range(3, 7)],
            "trials": {d: experiment(rng, d) for d in (3, 4, 5)}}


if __name__ == "__main__":
    print(json.dumps(study(), indent=2, allow_nan=False))
