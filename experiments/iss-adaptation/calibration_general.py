"""Sharp finite role game. Only --solve needs SciPy. Certificates use exact rationals."""
import argparse
import json
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import comb, lcm
from pathlib import Path

import numpy as np

from calibration_codes import exhaustive

HERE = Path(__file__).resolve().parent/"calibration"


def shapes(n, k, least=1):
    """Integer partitions into at most k nonempty cells."""
    if n == 0:
        yield ()
    elif k:
        for i in range(least, n+1):
            for tail in shapes(n-i, k-1, i):
                yield (i,)+tail


def types(n):
    """Breakpoints shared by the payoffs of all partition sizes."""
    for r in range(1, n):
        s = {F(0), F(1)}
        for i in range(1, r+1):
            for j in range(1, n-r+1):
                a, b = i*(n-r), j*r
                if b >= a:
                    s.add(F(b-a, b+a))
        for t in sorted(s):
            yield r, t


@lru_cache(maxsize=None)
def cell(n, d, r, s):
    plus, minus = (1+s)/(2*r), (1-s)/(2*(n-r))
    return sum(comb(r, i)*comb(n-r, d-i)*abs(i*plus-(d-i)*minus)
               for i in range(max(0, d+r-n), min(r, d)+1))/comb(n, d)


@lru_cache(maxsize=None)
def game(n, k):
    if n < 2 or k < 1:
        raise ValueError("Check number of roles and messages")
    rows, cols = list(shapes(n, k)), list(types(n))
    table = [[sum(cell(n, size, r, s) for size in row) for r, s in cols] for row in rows]
    return rows, cols, table


def solve(n, k, h):
    """Find a candidate least favorable process and a mixture of partition sizes."""
    from scipy.optimize import linprog
    rows, cols, table = game(n, k)
    t = np.array(table, float)
    values = np.array([s for r, s in cols], float)
    c = np.r_[np.zeros(len(cols)), 1.]
    a_ub = np.column_stack((t, -np.ones(len(rows))))
    a_eq = np.column_stack((np.stack((np.ones(len(cols)), values)), np.zeros(2)))
    result = linprog(c, A_ub=a_ub, b_ub=np.zeros(len(rows)), A_eq=a_eq, b_eq=[1., float(h)],
                     bounds=[(0, None)]*len(cols)+[(None, None)], method="highs")
    if not result.success:
        raise ArithmeticError(result.message)

    def rational(v):
        return str(F(float(v)).limit_denominator(10000000))

    w = [(r, str(s), rational(x)) for (r, s), x in zip(cols, result.x[:-1]) if x > 1e-10]
    y = [(list(row), rational(-x)) for row, x in zip(rows, result.ineqlin.marginals) if x < -1e-10]
    cert = {"n": n, "k": k, "hidden_ratio": str(h), "retained": rational(result.fun),
            "witness": w, "partition_strategy": y, "line": list(map(rational, result.eqlin.marginals))}
    verify(cert)
    return cert


def verify(cert):
    """No tolerances. Match the upper and lower bounds on every game constraint."""
    n, k, h = cert["n"], cert["k"], F(cert["hidden_ratio"])
    rows, cols, matrix = game(n, k)
    a, b = map(F, cert["line"])
    v = F(cert["retained"])
    w = {cols.index((r, F(s))): F(x) for r, s, x in cert["witness"]}
    y = {rows.index(tuple(row)): F(x) for row, x in cert["partition_strategy"]}
    if not (sum(w.values()) == sum(y.values()) == 1 and min(*w.values(), *y.values()) >= 0):
        raise ArithmeticError("Invalid mixing probabilities")
    if sum(cols[j][1]*x for j, x in w.items()) != h or a+b*h != v:
        raise ArithmeticError("Inconsistent hidden advantage or value")
    if max(sum(row[j]*x for j, x in w.items()) for row in matrix) != v:
        raise ArithmeticError("Upper witness failed")
    for j, (_, s) in enumerate(cols):
        if sum(matrix[i][j]*x for i, x in y.items()) < a+b*s:
            raise ArithmeticError("Lower certificate failed")
    return v


def pulse_check(cert):
    """Build the stationary three-frame records and test all encoders directly."""
    n, k = cert["n"], cert["k"]
    if n > 7:
        raise ValueError("Full enumeration reserved for small examples")
    rows = [Counter() for _ in range(n)]
    for tag, (r, s, w) in enumerate(cert["witness"]):
        s, w = F(s), F(w)
        for group in combinations(range(n), r):
            high = tuple(2*tag+2 if i in group else 0 for i in range(n))
            low = tuple(0 if i in group else 2*tag+1 for i in range(n))
            for i, row in enumerate(rows):
                if i in group:
                    path = (high, low, (0,)*n)
                    p = w*(1+s)/(6*comb(n-1, r-1))
                else:
                    path = (low, high, (0,)*n)
                    p = w*(1-s)/(6*comb(n-1, r))
                for j in range(3):
                    if p:
                        row[path[j:]+path[:j]] += p
    for row in rows:
        if sum(row.values()) != 1:
            raise ArithmeticError("Probability normalization")
        for channel in range(n):
            paths = Counter()
            for clip, p in row.items():
                paths[tuple(frame[channel] for frame in clip)] += p
            if any(paths[path[::-1]] != w for path, w in paths.items()):
                raise ArithmeticError("A scalar projection reveals time")
    support = {z for row in rows for z in row}
    films = sorted(support | {z[::-1] for z in support})
    scale = lcm(*(p.denominator for row in rows for p in row.values()))
    delta = np.array([[int(scale*(row[z]-row[z[::-1]])) for z in films] for row in rows],
                     dtype=np.int64)
    value, count = exhaustive(delta, k)
    if int(abs(delta).sum()) != 2*n*scale or value != F(cert["retained"]):
        raise ArithmeticError("Explicit records disagree")
    if F(int(abs(delta.sum(axis=0)).sum()), 2*n*scale) != F(cert["hidden_ratio"]):
        raise ArithmeticError("Hidden advantage disagrees")
    return {"films": len(films), "partitions": count, "value": str(value)}


def settings():
    for n in range(2, 11):
        for power in range((n-1).bit_length()+1):
            for h in ([F(i, 4) for i in range(5)] if n == 6 else [F(0), F(1, 2), F(1)]):
                yield n, 2**power, h


def study():
    records = []
    for n, k, h in settings():
        cert = solve(n, k, h)
        if n <= 6:
            cert["direct"] = pulse_check(cert)
        records.append(cert)
    return records


def verify_all():
    records = json.loads((HERE/"general.json").read_text())
    if [(c["n"], c["k"], F(c["hidden_ratio"])) for c in records] != list(settings()):
        raise ArithmeticError("Missing or repeated cases")
    for c in records:
        verify(c)
        if c["n"] <= 6 and pulse_check(c) != c["direct"]:
            raise ArithmeticError("Direct enumeration changed")
    print(f"Verified {len(records)} rational certificates and {sum('direct' in c for c in records)} pulse experiments.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--solve", action="store_true", help="regenerate numerical candidates and verify exactly")
    if parser.parse_args().solve:
        print(json.dumps(study(), indent=2, allow_nan=False))
    else:
        verify_all()
