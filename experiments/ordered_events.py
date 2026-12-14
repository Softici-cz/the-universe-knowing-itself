"""Three ways to count. Python 3.10+, standard library only.

Run with --help for options. No numerical value of either target is an input.
"""
from argparse import ArgumentParser
from fractions import Fraction
from itertools import permutations
from math import comb, factorial, sqrt
from random import Random


def return_probability(n, p=Fraction(1, 2)):
    """Probability of being home at step 2*n, including earlier visits."""
    return comb(2*n, n) * (p * (1-p))**n


def walk_bounds(n):
    p = return_probability(n)
    return 2 / ((2*n+1)*p*p), 1 / (n*p*p)


def pair_survival(k):
    """Probability that all of the first k pairs straddle the reference."""
    return Fraction(2**k * factorial(k)**2, factorial(2*k+1))


def bounds(terms):
    pairs = 2 * sum(pair_survival(k) for k in range(terms))
    rising = sum(Fraction(1, factorial(k)) for k in range(terms))
    return ((pairs, pairs + Fraction(4, 2**terms)),
            (rising, rising + Fraction(terms+1, terms*factorial(terms))))


def shared_trial(rng):
    """Both observers read the same random order, each until its own stop.

    The next observation enters a uniformly chosen slot in the sorted prefix.
    Ranks start at zero. This avoids ties and assigning physical magnitudes.
    """
    ref_rank = previous_rank = 0
    count = 1
    rising = pairs = None
    while rising is None or pairs is None:
        slot = rng.randrange(count + 1)
        count += 1
        if rising is None and slot <= previous_rank:
            rising = count
        previous_rank = slot
        below = slot <= ref_rank
        if below:
            ref_rank += 1
        if count % 2 == 0:
            first_below = below
        elif pairs is None and first_below == below:
            pairs = count - 1
    return pairs, rising


def decimal_bound(q, digits, upper):
    """Round outwards using integers so displayed bounds remain valid."""
    scale = 10**digits
    value, remainder = divmod(q.numerator * scale, q.denominator)
    if upper and remainder:
        value += 1
    return f"{value // scale}.{value % scale:0{digits}d}"


def interval(lo, hi, digits):
    return f"({decimal_bound(lo, digits, False)}, {decimal_bound(hi, digits, True)})"


def check():
    # Compare rank counts against all relative orders of up to seven values.
    for k in range(4):
        hits = 0
        for seq in permutations(range(2*k+1)):
            hits += all((seq[i] < seq[0]) != (seq[i+1] < seq[0])
                        for i in range(1, len(seq), 2))
        assert Fraction(hits, factorial(2*k+1)) == pair_survival(k)
    for k in range(1, 8):
        assert sum(all(a < b for a, b in zip(xs, xs[1:]))
                   for xs in permutations(range(k))) == 1
    (lo, hi), _ = bounds(40)
    for n in (1, 2, 10, 100, 1000):
        lower, upper = walk_bounds(n)
        assert lower < lo < hi < upper
    p = Fraction(3, 5)
    assert return_probability(100, p) / (2*return_probability(1, p))**100 == return_probability(100)

    # Insertion slots producing the relative order of 7, 2, 9, 8, 3, 4, 6.
    class Slots:
        def __init__(self):
            self.slots = iter((0, 2, 2, 1, 2, 3))

        def randrange(self, size):
            slot = next(self.slots)
            assert 0 <= slot < size
            return slot

    assert shared_trial(Slots()) == (6, 2)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--trials", type=int, default=100_000)
    parser.add_argument("--seed", type=int, default=1401)
    args = parser.parse_args()
    trials = args.trials
    if trials < 2:
        parser.error("--trials must be at least 2")
    if not __debug__:
        parser.error("Run without -O so the exact checks remain active.")
    check()
    print("Exact checks passed.")
    print("Steps  Return probability  Interval from exact walk counts")
    for n in (1, 10, 100, 1000, 10000):
        print(f"{2*n:5d}  {float(return_probability(n)):18.10f}  {interval(*walk_bounds(n), 8)}")
    p = Fraction(3, 5)
    q = return_probability(100, p)
    print(f"Biased walk, p=0.6, 200 steps, uncorrected: {float(1/(100*q*q)):.6f}")
    print("Bounds from 40 terms, rounded outwards")
    (lo, hi), (a, b) = bounds(40)
    print("Pairs: ", interval(lo, hi, 13))
    print("Rise:  ", interval(a, b, 13))

    print(f"Simulation, {trials} trials, seed {args.seed}")
    walk_rng, order_rng = Random(args.seed), Random(args.seed + 1)
    n = 100
    home = sum(walk_rng.getrandbits(2*n).bit_count() == n for _ in range(trials))
    print(f"At home after 200 steps: {home}/{trials}")
    if home:
        print(f"Walk statistic (finite, noisy): {1/(n*(home/trials)**2):.6f}")
    else:
        print("Walk statistic undefined. No returns observed.")
    totals, squares = [0, 0], [0, 0]
    for _ in range(trials):
        for i, value in enumerate(shared_trial(order_rng)):
            totals[i] += value
            squares[i] += value**2
    for name, total, square in zip(("Pairs", "Rise"), totals, squares):
        se = sqrt((trials*square - total**2)/(trials**2 * (trials-1)))
        print(f"{name} mean: {total/trials:.6f}  estimated standard error: {se:.6f}")


if __name__ == "__main__":
    main()
