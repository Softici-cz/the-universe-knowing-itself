"""Exact finite role partitions, sharp paired guarantees and counterexamples."""
import json
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import comb

import numpy as np


@lru_cache(maxsize=None)
def walk(d):
    """Mean absolute position after d fair +/-1 steps."""
    if d < 0:
        raise ValueError("Nonnegative degree required")
    if not d:
        return Fraction(0)
    return Fraction(d*comb(d-1, (d-1)//2), 2**(d-1))


def degree_optimum(values, q, k):
    """Exact knapsack over multigraph degrees using a common integer denominator."""
    if q < 1 or k < 2:
        raise ValueError("Need at least one pair and two messages")
    k = min(k, 2*q)
    scale = max(x.denominator for x in values)
    rewards = [int(x*scale) for x in values]
    if any(x*scale != n for x, n in zip(values, rewards)):
        raise ValueError("Use a common or nested denominator")
    best = {0: 0}
    for j in range(k):
        new = {}
        for total, score in best.items():
            low = max(0, 2*q-total-(k-j-1)*q)
            for d in range(low, min(q, 2*q-total)+1):
                new[total+d] = max(new.get(total+d, -1), score+rewards[d])
        best = new
    return Fraction(best[2*q], 2*q*scale)


def degrees(q, k):
    """Optimal degree sequence for an even message budget."""
    if q < 1 or k < 2 or k % 2:
        raise ValueError("Need positive q and even k >= 2")
    if k >= 2*q:
        return [1]*(2*q)
    if k == 2:
        return [q, q]
    low = 2*((2*q-k)//(2*k))+1
    high_count = q-k*low//2
    return [low+2]*high_count+[low]*(k-high_count)


def encoder(q, k):
    """Pair slots opposite on a circle. Endpoints share no message."""
    slots = [j for j, d in enumerate(degrees(q, k)) for _ in range(d)]
    edges = list(zip(slots[:q], slots[q:]))
    if len(edges) != q or any(i == j for i, j in edges):
        raise ArithmeticError("Invalid pairing")
    return edges


def fraction(q, k):
    if q < 1 or k < 1:
        raise ValueError("Positive pair and message counts required")
    if k == 1:
        return Fraction(0)
    if k >= 2*q:
        return Fraction(1)
    if k % 2:
        return degree_optimum([walk(i) for i in range(q+1)], q, k)
    return sum(map(walk, degrees(q, k)))/(2*q)


def partitions(n, k):
    """Generate each partition once, with at most k nonempty cells."""
    def extend(prefix, used):
        if len(prefix) == n:
            yield prefix
            return
        for label in range(min(k, used+1)):
            yield from extend(prefix+(label,), max(used, label+1))
    yield from extend((0,), 1)


def exhaustive(delta, k):
    """Signed weights per role and outcome. Divide by the labeled advantage."""
    full = int(abs(delta).sum())
    if not full:
        raise ValueError("Fully labeled recording has no time information")
    best = seen = 0
    sums = {}
    masks = np.left_shift(1, np.arange(len(delta)))
    for code in partitions(len(delta), k):
        v = 0
        for j in range(max(code)+1):
            where = np.asarray(code) == j
            key = int(masks[where].sum())
            if key not in sums:
                sums[key] = int(abs(delta[where].sum(axis=0)).sum())
            v += sums[key]
        best = max(v, best)
        seen += 1
    return Fraction(best, full), seen


def signs(q):
    return np.array(list(product((-1, 1), repeat=q)), dtype=np.int64).T


def paired(rows):
    return np.stack((rows, -rows), axis=1).reshape(2*len(rows), -1)


def study():
    checked = 0
    for q in range(1, 37):
        rewards = [walk(i) for i in range(q+1)]
        for k in range(2, 2*q+1, 2):
            if degree_optimum(rewards, q, k) != fraction(q, k):
                raise ArithmeticError("Formula disagrees with integer program")
            encoder(q, k)
            checked += 1
    cases = []
    for q in range(1, 5):
        d = paired(signs(q))
        for k in (1, 2, 3, 4, 2*q) if q > 2 else range(1, 2*q+1):
            exact, count = exhaustive(d, k)
            if exact != fraction(q, k):
                raise ArithmeticError("Sharp process check failed")
            cases.append({"q": q, "messages": k, "partitions": count, "value": str(exact)})
    rng = np.random.default_rng(180612)
    minimum = 1.
    trials = 0
    # Any antisymmetric row is realizable by a probability law on paired outcomes.
    for q in (2, 3, 4):
        for _ in range(16):
            raw = rng.integers(-7, 8, size=(q, 11))
            d = paired(np.hstack((raw, -raw)))
            for k in (2, 3, 4):
                gap = exhaustive(d, k)[0]-fraction(q, k)
                if gap < 0:
                    raise ArithmeticError("Lower bound failed")
                minimum = min(minimum, float(gap))
                trials += 1
    balanced = signs(6)
    balanced = balanced[:, balanced.sum(axis=0) == 0]
    counter, count = exhaustive(balanced, 2)
    return {"closed_form_checks": checked, "sharp_checks": cases, "random_seed": 180612,
            "random_checks": trials, "minimum_random_slack": minimum,
            "unpaired_six": {"partitions": count, "best_one_bit": str(counter),
                             "paired_six_guarantee": str(fraction(3, 2))},
            "lower_fraction": {q: {b: float(fraction(q, 2**b)) for b in range(1, q.bit_length()+2)}
                               for q in (1, 2, 3, 4, 8, 16, 32, 64, 256, 1024)}}


if __name__ == "__main__":
    print(json.dumps(study(), indent=2, allow_nan=False))
