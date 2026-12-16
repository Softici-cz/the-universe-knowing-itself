"""Note 26. Minimum duration of a movie under one binary state question per frame."""
from fractions import Fraction
from functools import cache
from itertools import product
from math import comb, gcd

import numpy as np

from ring import long_records, paths

START = (1, 1, 1)


def mask(v, site, hit):
    return tuple(x if (i == site) == hit else 0 for i, x in enumerate(v))


def propagate(f, r):
    # Both vectors are unnormalized. Each step multiplies total mass by four.
    return (tuple(3*f[j-1] + f[(j+1) % 3] for j in range(3)),
            tuple(r[j-1] + 3*r[(j+1) % 3] for j in range(3)))


def value(left, f, r):
    """Optimal correct mass before asking at the current frame, left steps to go.

    Rotating all sites and multiplying both vectors by a common factor
    preserve the policy value up to that factor. Cache one representative.
    """
    factor = gcd(*f, *r)
    if not factor:
        return 0
    f = tuple(x//factor for x in f)
    r = tuple(x//factor for x in r)
    a, b = min((f[i:]+f[:i], r[i:]+r[:i]) for i in range(3))
    return factor * optimal(left, a, b)


def score(site, left, f, r):
    mass = 0
    for hit in (False, True):
        u, v = mask(f, site, hit), mask(r, site, hit)
        if left:
            mass += value(left-1, *propagate(u, v))
        else:
            mass += max(sum(u), sum(v))
    return mass


@cache
def optimal(left, f, r):
    return max(score(i, left, f, r) for i in range(3))


def replay(n):
    """Extract the first maximizing question on ties. Score every original path."""
    decisions = {}

    def decision(x):
        f = r = START
        prefix = ()
        for t, pos in enumerate(x):
            if prefix not in decisions:
                decisions[prefix] = max(range(3), key=lambda i: score(i, n-t, f, r))
            site = decisions[prefix]
            hit = pos == site
            prefix += (hit,)
            f, r = mask(f, site, hit), mask(r, site, hit)
            if t < n:
                f, r = propagate(f, r)
        return sum(f) >= sum(r)

    return sum(3**(n-k) if decision(x) else 3**k for x, k in paths(3, n))


def scheduled(n):
    """All preassigned site lists, fixing the first site at 0 by rotation.

    Each path is represented by three masks marking visits to each site.
    For each list compute the total variation using signed integer weights.
    """
    def visits(x, site):
        return sum(1 << t for t, pos in enumerate(x) if pos == site)

    table = np.array([(visits(x, 0), visits(x, 1), visits(x, 2), 3**(n-k)-3**k)
                      for x, k in paths(3, n)], dtype=np.int64)
    a, b, c, delta = table.T.copy()
    best, winner = -1, None
    diff = np.empty(2**(n+1), dtype=np.int64)
    for tail in product(range(3), repeat=n):
        schedule = (0,) + tail
        i, j, k = (visits(schedule, s) for s in range(3))
        words = (a & i) | (b & j) | (c & k)
        diff.fill(0)
        np.add.at(diff, words, delta)
        gap = int(np.abs(diff).sum())
        if gap > best:
            best, winner = gap, schedule
    return Fraction(1, 2) + Fraction(best, 12*4**n), winner


def main():
    print("Uniform starting site, equal priors. One binary state question per frame.")
    print("steps   rotating    adaptive       full      exact adaptive")
    for n in range(11):
        denom = 6*4**n
        best = value(n, START, START)
        adaptive = Fraction(best, denom)
        full = Fraction(sum(comb(n,k)*max(3**k, 3**(n-k)) for k in range(n+1)), 2*4**n)
        moving = long_records(3, n)[0]
        assert moving <= adaptive <= full
        if n in (9,10):
            assert best == replay(n)
        assert (adaptive >= Fraction(19,20)) == (n == 10)
        print(f"{n:5} {moving:11.8f} {float(adaptive):11.8f} {float(full):11.8f}   {adaptive}")
    assert moving == adaptive == full
    fixed, schedule = scheduled(9)
    assert fixed == Fraction(1384932, 12*4**9) + Fraction(1, 2)
    assert long_records(3, 9)[0] < fixed < Fraction(value(9, START, START), 6*4**9)
    print(f"9 steps, best preassigned schedule: {float(fixed):.8f} = {fixed}")
    print("First maximizing list with initial target 0:", *schedule)
    print("Adaptive decisions replayed on all paths with 9 and 10 steps.")


if __name__ == "__main__":
    main()
