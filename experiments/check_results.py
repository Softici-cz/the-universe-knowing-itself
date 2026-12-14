"""Reproduce selected numbers from notes 06 and 07 and the optical model.

Run with Python 3.10+ and NumPy. Uses only local files.
"""
from itertools import product
from math import comb, gcd, log, pi, sqrt, tan
from pathlib import Path

import numpy as np


def scores():
    path = Path(__file__).with_name("pair-scores.csv")
    table = np.genfromtxt(path, delimiter=",", names=True, dtype=None, encoding="utf-8")
    print("Family     K       Count+K  Bit      Baseline Primary  Rule-aware")
    for group in ("F1", "F1b", "F2", "F3"):
        rows = table[table["family"] == group]
        assert len(rows) == 100
        print(f"{group:10}", " ".join(f"{rows[name].mean():.5f}" for name in table.dtype.names[1:]))
        if group == "F1":
            delta = rows["primary"] - rows["baseline"]
            assert np.isclose(delta.mean(), .06015)
            draws = np.random.default_rng(411).choice(delta, (50000, len(rows)))
            interval = np.quantile(draws.mean(axis=1), [.025, .975])
    print("F1 paired bootstrap, 95% interval:", *interval.round(6))


def catalogue(k, u, weights):
    # Extending a rule to a longer block and ignoring its last values
    # preserves q, so length k includes all shorter profiles.
    basis = np.array([u**j * (1-u)**(k-j) for j in range(1, k)])
    limits = [range(comb(k, j)+1) for j in range(1, k)]
    profiles = [p for p in product(*limits) if p <= p[::-1]]
    means = (1 / (1 - np.array(profiles) @ basis)) @ weights
    # Numerical grouping only. This does not certify algebraic identities.
    distinct = np.unique(np.round(means, 12))
    print(f"k <= {k}: {len(profiles)} profiles, {len(distinct)} numerical means")
    return distinct


def first_root(slope):
    # The unique positive solution on (0, pi/2) is bracketed here.
    lo, hi = 0., pi/2
    for _ in range(60):
        x = (lo+hi)/2
        if tan(x) < slope*x:
            lo = x
        else:
            hi = x
    return (lo+hi)/2


def coverage(values, gap):
    end = covered = 0.
    limit = log(pi/2)
    for x in np.log(values):
        left, right = max(0, x-gap), min(limit, x+gap)
        covered += max(0, right-max(left, end))
        end = max(end, right)
    return covered/limit


def main():
    scores()
    x, w = np.polynomial.legendre.leggauss(128)
    u, w = (x+1)/2, w/2
    mean = pi/4 + log(2+sqrt(3))/(2*sqrt(3))
    gap = log(mean / first_root(2))
    for k in (4, 5):
        values = catalogue(k, u, w)
        print(f"One log-uniform target: {coverage(values, gap):.6%}")
    assert len(values) == 2209
    matches = []
    for p in range(2, 13):
        for q in range(1, p):
            if gcd(p, q) == 1:
                root = first_root(p/q)
                distances = abs(np.log(values/root))
                i = distances.argmin()
                matches.append((distances[i], p, q, root, values[i]))
    assert len(matches) == 45 and sorted(matches)[3][1:3] == (2, 1)
    for distance, p, q, root, value in sorted(matches)[:4]:
        print(f"{p}/{q}  {root:.9f}  {value:.9f}  {distance*1e6:.3f}")

    # Reconstruct each power profile from sensor position.
    def energy(duration, ride):
        t = duration*u
        z = 2*t-1
        y = t*t if ride == "A" else (1+z*np.sqrt(2-z*z))/2
        return duration * (w @ (1/(1-y+y*y)))

    for ride in ("A", "B"):
        total = energy(1, ride)
        assert abs(total-mean) < 1e-12
        print(f"Ride {ride}: energy {total:.12f}, first half {energy(.5, ride)/total:.6%}")


if __name__ == "__main__":
    main()
