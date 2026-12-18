"""Reproduce the two limiting clock ratios from issue #20 using exact fractions.

No external packages, data, network requests or stored digits are required.
Run with Python 3.10+ and use --digits 330 to check the extended result.
"""
import argparse
from fractions import Fraction as F


def log2_bounds(n):
    # log 2 = 2 atanh(1/3). Consecutive terms have ratio at most 1/9.
    lo = sum(F(2, (2*k + 1)*3**(2*k + 1)) for k in range(n))
    nxt = F(2, (2*n + 1)*3**(2*n + 1))
    return lo, lo + F(9, 8)*nxt


def odds(b):
    return b/(1-b)


def bounds(digits):
    # Y = 1 + sqrt(U), U uniform. b_s = E Y^(-s).
    # At s >= 3, b_s = 2 (1 - s*2^(1-s)) / ((s-1)(s-2)).
    m = 4*digits + 33  # first omitted exponent, odd
    ln_lo, ln_hi = log2_bounds(2*digits + 24)
    prefix = F(0)
    for s in range(3, m):
        b = 2*(1 - F(s, 2**(s-1)))/((s-1)*(s-2))
        prefix += odds(b) if s % 2 else -odds(b)

    # Replace b_s beyond m-1 by 2/((s-1)(s-2)).
    # The corresponding odds are (2/3)(1/(s-3) - 1/s).
    # A(n) = sum_{j>=0} (-1)^j / (n+j), A(1) = ln 2.
    # A(n+1) = 1/n - A(n). Track both endpoints under subtraction.
    a, b = ln_lo, ln_hi
    for i in range(1, m):
        if i == m-3:
            u, v = a, b
        a, b = F(1,i)-b, F(1,i)-a
    # The discarded part of b_s is <= 2^(3-s)/(s-2), and
    # odds' <= 4 on the tail. Sum the geometric majorant.
    error = F(1, (m-2)*2**(m-6))
    t_lo = F(2,3)*(u-b)-error
    t_hi = F(2,3)*(v-a)+error

    # b_1=2(1-ln 2), b_2=2 ln 2 - 1.
    l1min, l1max = odds(2*(1-ln_hi)), odds(2*(1-ln_lo))
    l2min, l2max = odds(2*ln_lo-1), odds(2*ln_hi-1)
    lo = l1min-l2max+prefix+t_lo
    hi = l1max-l2min+prefix+t_hi
    return {
        "sum": (1/(1+2*hi), 1/(1+2*lo)),
        "max": (2/(2+3*l1max-l2min), 2/(2+3*l1min-l2max)),
    }


def rounded(lo, hi, digits):
    scale = 10**digits
    n = round(lo*scale)
    if not (0 < lo <= hi < 1 and round(hi*scale) == n):
        raise ArithmeticError("Rounding could not be certified")
    return "0." + str(n).zfill(digits)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--digits", type=int, default=30, choices=range(1, 331), metavar="N")
    digits = cli.parse_args().digits
    for clock, interval in bounds(digits).items():
        print(clock, rounded(*interval, digits))
