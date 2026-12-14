#!/usr/bin/env python3
"""Exhaustive integer relation test. Python 3.9+, standard library only."""
from fractions import Fraction as Q
from math import factorial, gcd
from itertools import product

B = 12
N = 90
S = 10**23


def atan_inv(q):
    partial = sum(Q((-1)**k, (2*k+1)*q**(2*k+1)) for k in range(N))
    nxt = Q((-1)**N, (2*N+1)*q**(2*N+1))
    return min(partial, partial+nxt), max(partial, partial+nxt)


def log_part(m):
    # atanh(1/sqrt(m))/sqrt(m)
    partial = sum(Q(1, (2*k+1)*m**(k+1)) for k in range(N))
    return partial, partial + Q(1, (2*N+1)*m**N*(m-1))


def bounds():
    e0 = sum(Q(1, factorial(k)) for k in range(N+1))
    e1 = e0 + Q(1, N*factorial(N))
    a, b = atan_inv(5)
    c, d = atan_inv(239)
    p0, p1 = 16*a - 4*d, 16*b - 4*c
    u, v = log_part(3)
    w, z = log_part(2)
    return ((e0, e1), (p0, p1), (p0/4+u, p1/4+v),
            ((13-15*z)/8, (13-15*w)/8))


def main():
    intervals = [(int(lo*S//1), -int(-hi*S//1)) for lo, hi in bounds()]
    print("scale", S, "intervals (e, pi, C, D)", intervals)
    # Twice the scaled midpoint, twice the scaled radius.
    mid = [l+h for l, h in intervals]
    rad = [h-l for l, h in intervals]
    radius = B*sum(rad)
    nz = [i for i in range(-B, B+1) if i]
    count = 0
    best = second = None
    for a, b, c, d in product(range(1, B+1), nz, nz, nz):
        g = gcd(a, b, c, d)
        center = a*mid[0]+b*mid[1]+c*mid[2]+d*mid[3]
        for t in range(-B, B+1):
            if gcd(g, t) != 1:
                continue
            count += 1
            r = center + 2*S*t
            if best is None or abs(r) < best[0]:
                second = best
                best = (abs(r), (a,b,c,d,t), r)
            elif second is None or abs(r) < second[0]:
                second = (abs(r), (a,b,c,d,t), r)
    if best[0] <= radius or second[0]-best[0] <= 2*radius:
        raise ArithmeticError("insufficient precision")
    print("count", count, "denominator", 2*S, "radius numerator", radius)
    print("closest (a,b,c,d,t)", best[1], "signed numerator bounds",
          best[2]-radius, best[2]+radius)
    print("all others: lower bound numerator for absolute value", second[0]-radius)


if __name__ == "__main__":
    main()
