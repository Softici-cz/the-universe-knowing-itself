"""Spusťte python3 over_D.py. Selhání ukončí běh nenulovým kódem."""
from fractions import Fraction as Q
from math import fsum, log1p, sqrt


def reference(m=96):
    s = sum(Q(1, (2*k + 1) * 2**k) for k in range(m))
    hi = Q(13, 8) - Q(15, 16) * s
    return hi - Q(15, 8 * (2*m + 1) * 2**m), hi


LO, HI = reference()


def error(y):
    return max(abs(Q(y) - LO), abs(Q(y) - HI))


def f(x):
    return (15/8) * (1 - x*x)**3 / (2 - x*x)


def simpson(g, n):
    def weight(i):
        return 1 if i in (0, n) else (4 if i % 2 else 2)
    return fsum(weight(i)*g(i/n) for i in range(n+1)) / (3*n)


def passes(g, verbose=False):
    errors = []
    for n in (32, 64, 128, 256, 512):
        e = error(simpson(g, n))
        if verbose:
            print(f"n={n:3}  chyba do {float(e):.5e} (zaokrouhleno)")
        errors.append(e)
    return errors[-1] < Q(1, 10**11) and all(
        15*b < a < 17*b for a, b in zip(errors, errors[1:]))


def check(ok, label):
    if not ok:
        raise SystemExit("SELHÁNÍ – " + label)
    print("OK – " + label)


if __name__ == "__main__":
    print(f"D ≈ {float(HI):.16f}")
    r = sqrt(2)
    check(error(13/8 - 15*log1p(r)/(8*r)) < Q(1, 10**15), "uzavřený tvar")
    check(passes(f, True), "Simpsonovo pravidlo")
    check(not passes(lambda x: f(x)*14/15), "odhalen chybný koeficient")
    check(not passes(lambda x: f(x)+1e-9), "odhalen konstantní posun")
    check(passes(lambda x: f(x)+(x-0.5)), "ukázka meze testu – změna prošla")
