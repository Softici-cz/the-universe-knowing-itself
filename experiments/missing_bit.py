"""Research notes 03 and 04. Exact enumeration and rational bounds, Python 3.10+."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from math import comb, factorial

RULES = {"A": {"1100", "1110", "1101"}, "B": {"1100", "1010", "1001", "0110"}}


def first_block(rule):
    table = Counter()
    for ref, *block in permutations(range(5)):
        pattern = "".join("1" if v < ref else "0" for v in block)
        table[pattern.count("1") == 3, pattern in rule] += 1
    return tuple(table[bit, more] for bit in (True, False) for more in (True, False))


def tail_a(m):
    # Integrate u^(2m) (1-u^2)^m after binomial expansion.
    return sum(F((-1)**j * comb(m, j), 2*m+2*j+1) for j in range(m+1))


def tail_b(m):
    return F(4**m * factorial(2*m)**2, factorial(4*m+1))


def classes():
    # Shorter block rules can ignore the final positions in a five-value block.
    profiles = product(*(range(comb(5, j)+1) for j in range(6)))
    canonical = [a for a in profiles if a <= a[::-1]]
    return len(canonical), sum(a[0] == a[-1] == 0 for a in canonical)


def trig_bounds(x, offset):
    # sin and cos alternating series on [1, 1.3]. The terms decrease.
    terms = [(-1)**i * x**(2*i+offset) / factorial(2*i+offset) for i in range(22)]
    return sum(terms), sum(terms[:-1])


def sign(x):
    sl, su = trig_bounds(x, 1)
    cl, cu = trig_bounds(x, 0)
    if sl - 2*x*cu > 0:
        return 1
    if su - 2*x*cl < 0:
        return -1
    raise ArithmeticError("Increase the series length.")


def root_bounds():
    lo, hi = F(1), F(13, 10)
    assert sign(lo) < 0 < sign(hi)
    for _ in range(90):
        mid = (lo + hi)/2
        if sign(mid) > 0:
            hi = mid
        else:
            lo = mid
    return lo, hi


def interval(lo, hi, places=18):
    scale = 10**places
    def fmt(n):
        return f"{n//scale}.{n%scale:0{places}d}"
    return f"({fmt(int(lo*scale))}, {fmt(-((-hi*scale)//1))})"


def main():
    if not __debug__:
        raise SystemExit("Run without -O to keep checks enabled.")
    print("Profiles up to reflection, finite means:", classes())
    assert classes() == (8778, 2211)
    for name, patterns in RULES.items():
        counts = first_block(patterns)
        assert counts == {"A": (12, 12, 4, 92), "B": (0, 24, 16, 80)}[name]
        print(name, "yes-continue, yes-stop, no-continue, no-stop:", counts)
    for n in (1, 10, 29):
        hit_a = 1 - F(9, 10)**n
        print(f"{n} trials: correct A {float(hit_a):.6%}, correct B 100%, equal priors {float((1+hit_a)/2):.6%}")
    terms = 45
    assert all(tail_a(m) == tail_b(m) for m in range(terms))
    print("Tail probabilities agree exactly for m = 0 through", terms-1)
    # Both continuation probabilities are at most 1/4.
    low = sum(tail_b(m) for m in range(terms))
    high = low + F(4, 3 * 4**terms)
    left, right = root_bounds()
    assert low > right
    print("Mean waiting time:", interval(low, high))
    print("First positive root of tan(x) = 2x:", interval(left, right))
    print("Difference:", interval(low-right, high-left))
    print("Relative difference (ppm):", interval(10**6*(low/right-1), 10**6*(high/left-1), 10))
    assert low - right > F("0.00000997634")


if __name__ == "__main__":
    main()
