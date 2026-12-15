"""Exact rational-function checks for note 21. Python standard library only."""
from fractions import Fraction as F
from math import lcm

TABLES = (
    (1, (2, 3, 4, 3)),
    (2, (2, 2, 3, 3, 3, 3, 4, 3, 2, 2, 3, 3)),
    (8, (7, 4, 1, 7, 1, 4, 7, 4)),
)


def score_integrand(t, divisor, values):
    m = len(values)
    numerator = sum(values[j % m]*t**(j-1) for j in range(1, m+1))
    return 2*(1-t)**2*numerator/(divisor*(1-t**m))


def decomposed(t):
    U, V = 1+t*t, 1+t
    W, X, Y = 1-t+t*t, 1-t*t+t**4, 1+t**4
    lu, lv, lw = 2*t/U, 1/V, (2*t-1)/W
    lx, ly = (4*t**3-2*t)/X, 4*t**3/Y
    return (2-4*t+4/U,
            1-2*t+1/U+(1-t*t)/(2*X)+(lu-lv)/3+lw/6+lx/12,
            F(5, 2)-7*t/4-15*(1-t*t)/(8*Y)+(3*lu+6*lv-9*ly)/16)


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions to check the identities.")
    assert lcm(*(len(row) for _, row in TABLES)) == 24
    assert [F(row[2], d) for d, row in TABLES] == [4, F(3, 2), F(1, 8)]
    # Multiply each difference by (1-t^m) U V W X Y. Its degree is
    # at most 12 + (2+1+2+4+4) + 1 = 26. All denominators below are
    # nonzero. Agreement at 27 distinct rational inputs proves identity.
    for j in range(27):
        t = F(j, 27)
        assert tuple(score_integrand(t, *row) for row in TABLES) == decomposed(t)
    print("All three integrands agree exactly. Their periods divide 24.")


if __name__ == "__main__":
    main()
