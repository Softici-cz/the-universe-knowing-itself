"""Exact checks for the 64-vote construction. Python 3.8+, standard library only.

Run with assertions enabled. The 12-state linear system consumes one physical
observation per step. No geometric approximation or trajectory truncation.
"""
from fractions import Fraction as F
from itertools import product
from math import comb

N = 64
BIASES = (F(1, 4), F(1, 2), F(3, 4))


def correct(p, theta):
    """The count of positive votes is binomial with parameter theta."""
    ranges = (range(24), range(24, 41), range(41, 65))
    return sum(comb(N, k)*theta**k*(1-theta)**(N-k)
               for k in ranges[BIASES.index(p)])


def one_vote(p, q):
    """Solve for positive vote probability and mean additional raw symbols.

    The first symbol of a pair is already read. The symbol establishing
    the end of its second run starts the next pair, of the same orientation.
    """
    states = list(product((0, 1), (None, False, True), (False, True)))
    m = len(states)
    rows = []
    for i, (sign, previous_short, short) in enumerate(states):
        row = [F(0)]*(m+2)
        row[i] = row[-1] = F(1)
        switch = q*(1-p if sign else p)
        row[states.index((sign, previous_short, False))] -= 1-switch
        if previous_short is None:
            row[states.index((1-sign, short, True))] -= switch
        elif short == previous_short:
            row[states.index((1-sign, None, True))] -= switch
        else:
            row[-2] += switch*(1-sign if short else sign)
        rows.append(row)
    for i in range(m):
        pivot = next(k for k in range(i, m) if rows[k][i])
        rows[pivot], rows[i] = rows[i], rows[pivot]
        rows[i] = [v/rows[i][i] for v in rows[i]]
        for k in range(m):
            if k != i and rows[k][i]:
                rows[k] = [x-rows[k][i]*y for x, y in zip(rows[k], rows[i])]
    return [rows[states.index((first, None, True))][-2:] for first in (0, 1)]


def check(p, q):
    a, b = q*(1-p), q*p
    accept = a+b-2*a*b
    theta = (1-a)*b/accept
    fixed = 1+N*(1/a+1/b)/accept
    # Compare complete lengths. Sum a geometric series over shared prefixes.
    longer_plus = (1-a)*b/(1-(1-a)*(1-b))
    longer_minus = (1-b)*a/(1-(1-a)*(1-b))
    assert longer_plus/(longer_plus+longer_minus) == theta
    growing = 1+N*(1/a+1/b)/(longer_plus+longer_minus)
    d = p*(1-p)
    assert fixed == 1+N/(q*q*d*(1-2*q*d))
    assert growing == 1+N*(1-q*d)/(q*d*(1-2*q*d))
    assert growing-1 == (q-a*b)*(fixed-1)
    for prob, steps in one_vote(p, q):
        assert prob == theta and 1+N*steps == fixed
    success = correct(p, theta)
    assert success >= correct(p, p) > F(95, 100)
    return success, fixed, growing


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so that the checks are active.")
    for p in BIASES:
        print(f"p={p}, limiting success {float(correct(p, p)):.12f}")
        assert correct(p, p)-F(63, 8192) > F(95, 100)
    grid = sorted({F(i, 20) for i in range(1, 21)} |
                  {F(1, 10**i) for i in range(1, 7)}, reverse=True)
    print("q              success       q^2 mean (finite)     q mean (counter)  p=3/4")
    for q in grid:
        results = {p: check(p, q) for p in BIASES}
        success, fixed, growing = results[F(3, 4)]
        if q in (1, F(1, 2), F(1, 5)) or q <= F(1, 10):
            print(f"{float(q):.6f}   {float(success):.12f}    "
                  f"{float(q*q*fixed):13.7f}        {float(q*growing):13.7f}")
    print(f"Verified {len(grid)*len(BIASES)*2} starting conditions exactly.")
