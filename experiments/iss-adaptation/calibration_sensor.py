"""Exact three-site probe archives for the driven and neutral laws."""
import json
from bisect import bisect_left
from collections import Counter
from fractions import Fraction
from itertools import product
from math import lcm, log


def archive(n, sensor):
    """Integer counts with denominators 3*4**n for +/- and 3*2**n for neutral."""
    if sensor not in ("full", "fixed", "rotating"):
        raise ValueError(sensor)
    table = {}
    for moves in product((-1, 1), repeat=n):
        k = moves.count(1)
        for start in range(3):
            site = start
            word = int(site == 0)
            for j, move in enumerate(moves, 1):
                site = (site+move) % 3
                target = j % 3 if sensor == "rotating" else 0
                word = 2*word+int(site == target)
            key = k if sensor == "full" else word
            f, r, w, low, high = table.get(key, (0, 0, 0, n, 0))
            table[key] = (f+3**k, r+3**(n-k), w+1, min(k, low), max(k, high))
    return table


def convolve(x, y, sign=1):
    out = Counter()
    for a, m in x.items():
        for b, k in y.items():
            out[a+sign*b] += m*k
    return out


def absolute_sum(x, y):
    """Weighted sum of |a+b| via sorted prefix totals, keeping exact integers."""
    keys, counts, totals = sorted(y), [0], [0]
    for b in keys:
        counts.append(counts[-1]+y[b])
        totals.append(totals[-1]+b*y[b])
    total = 0
    for a, w in x.items():
        j = bisect_left(keys, -a)
        total += w*(a*(counts[-1]-2*counts[j])+totals[-1]-2*totals[j])
    return total


def exact_one_bit(weights, base, scale, q):
    """Count all +/- encoder signs by convolution of integer likelihood differences.

    Identical modules make only the number of plus signs relevant. A pair with
    no sign assigned can always be separated without reducing the objective.
    """
    def build(tags):
        counts = Counter({0: 1})
        for tag in tags:
            counts = convolve(counts, weights, tag)
        return counts
    out = []
    for negatives in range(q//2+1):
        tags = [1]*(q-negatives)+[-1]*negatives
        numerator = absolute_sum(build(tags[:q//2]), build(tags[q//2:]))
        advantage = Fraction(numerator, 2*scale*q*base**q)
        out.append((1+advantage)/2)
    return out


def sensor_case(n, sensor, groups=(1, 2, 4)):
    table = archive(n, sensor)
    base = 3*2**n
    den = 3*4**n
    if tuple(sum(v[i] for v in table.values()) for i in range(3)) != (den, den, base):
        raise ArithmeticError("Incomplete trajectory counts")
    common = lcm(*(w for _, _, w, _, _ in table.values()))
    weights = Counter()
    rate = [0., 0.]
    for f, r, w, _, _ in table.values():
        weights[(f-r)*(common//w)] += w
        for i, x in enumerate((f, r)):
            rate[i] += x/den*log(x/(w*2**n))/n
    out = {}
    for q in groups:
        a = exact_one_bit(weights, base, common*2**n, q)
        out[str(q)] = {"accuracy": float(max(a)), "best_fraction": str(max(a)),
                       "accuracy_by_number_of_negative_tags": [float(x) for x in a]}
    return {"sensor": sensor, "steps": n, "classes": len(table),
            "max_step_count_range": max(h-l for _, _, _, l, h in table.values()),
            "kl_per_step_to_neutral": rate, "one_bit": out}


def study():
    return {s: [sensor_case(n, s) for n in (1, 2, 3, 5, 8, 10, 12)]
            for s in ("full", "rotating", "fixed")}


if __name__ == "__main__":
    print(json.dumps(study(), indent=2, allow_nan=False))
