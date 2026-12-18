"""Rational postprocessing of the 28-block certificate for Research Note 27.

The first input is an optional probability, the second is a regenerated table.
All assertions use fractions. The floats printed below are diagnostics only.
"""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Run with Python assertions enabled")

m = 28
U = 1 << 60
filename = sys.argv[2] if __name__ == "__main__" and len(sys.argv) > 2 else "bounds.txt"
lo, hi, energy = [], [], []
for row in Path(filename).read_text().splitlines():
    j, count, layers, volume, squares = map(int, row.split())
    assert j == len(lo) and count == comb(m, j)
    assert m * layers == (m + j) * count and squares >= 0
    lo.append(F(volume - 60000 * layers, U * count))
    hi.append(F(volume + 60000 * layers, U * count))
    energy.append(F(squares, U**2 * count))
assert len(lo) == m + 1 and max(energy) < F(13, 10**10)


def derivative(a, b):
    """Bernstein differences with the minuend and subtrahend rounded separately."""
    return [(len(a) - 1) * (x - y) for x, y in zip(a[1:], b)]


def evaluate(coefficients, p):
    n = len(coefficients) - 1
    return sum(a * comb(n, j) * p**j * (1-p)**(n-j)
               for j, a in enumerate(coefficients))


dl = derivative(lo, hi)
dh = derivative(hi, lo)
# Geometric moments of M_n = 30 + 4n in the remainder bound of Section 5.
q = F(24, 25)**2
M = m + 2
a0 = F(1, 25) / (1 - q)
a1 = a0 * (M + 4*q/(1-q))
a2 = a0 * (M*M + 8*M*q/(1-q) + 16*q*(1+q)/(1-q)**2)
err2 = 2 * a2 * max(energy)
low2 = min(derivative(dl, dh)) - err2
assert err2 < F("0.0000104") and low2 > F("0.194")


def density(p):
    p = F(p)
    assert 0 <= p <= 1
    return (2*evaluate(lo, p)/(1+p),
            2*(evaluate(hi, p) + a0*evaluate(energy, p))/(1+p))


def J(p):
    """Numerator controlling the sign of the derivative of the density."""
    p = F(p)
    e = evaluate(energy, p)
    v = a1 * max(energy)
    if 0 < p < 1:
        v = min(v, a1 * e / min(p, 1-p))
    return ((1+p)*(evaluate(dl, p)-v) - evaluate(hi, p) - a0*e,
            (1+p)*(evaluate(dh, p)+v) - evaluate(lo, p))


def inside(interval, lower, upper):
    assert F(lower) < interval[0] <= interval[1] < F(upper)
    print(lower, upper)


def check():
    print("Fpp >=", float(low2), "loss <=", float(err2))
    assert J(0)[1] < 0 < J(1)[0] and J(1)[1] < F("0.065") and 2*J(1)[1] < low2
    assert J("0.5")[1] < 0 and density("0.5")[0] > density(1)[1]
    print("D(1/2)")
    inside(density("0.5"), "1.857783175667", "1.857783175674")

    a, b = F("0.89016870497"), F("0.89016870504")
    assert J(a)[1] < 0 < J(b)[0]
    print("minimizer", float(a), float(b))
    # Supporting line of the convex density at a, and the feasible value there.
    print("minimum density")
    inside((density(a)[0] + 2*J(a)[0]*(b-a)/(1+a)**2, density(a)[1]),
           "1.8301357899118", "1.8301357899121")

    c, d = F("0.78435340294"), F("0.78435340296")
    assert density(c)[0] > density(1)[1] and density(d)[1] < density(1)[0] and d < a
    print("second point at pure-double density", float(c), float(d))


if __name__ == "__main__":
    check()
    if len(sys.argv) > 1:
        v, z = density(sys.argv[1])

        def outward(r):
            return "%d.%015d" % divmod(r, 10**15)

        print("D(p) in", outward((v*10**15)//1), outward(-((-z*10**15)//1)))
