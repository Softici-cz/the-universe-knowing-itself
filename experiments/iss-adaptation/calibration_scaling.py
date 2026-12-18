"""Independent finite brackets for the many-role limit with zero hidden advantage."""
import json
from fractions import Fraction as F
from functools import lru_cache
from math import comb, lcm, pi, sqrt

from calibration_codes import fraction


@lru_cache(maxsize=None)
def term(n, d, r):
    """Telescoped absolute deviation of the hypergeometric count."""
    if d == 0 or d == n:
        return F(0)
    j = r*d//n
    return F(comb(r-1, j)*comb(n-r-1, d-j-1), comb(n, d))


def balanced_lower(n, k):
    """Uniform random partition with cell sizes differing by at most one."""
    d, extra = divmod(n, k)
    return min((k-extra)*term(n, d, r)+(extra*term(n, d+1, r) if extra else 0)
               for r in range(1, n))


def balanced_upper(n, sizes):
    """An adversary with floor(n/2) positive coordinates and no hidden advantage."""
    values = [term(n, d, n//2) for d in range(n+1)]
    scale = lcm(*(x.denominator for x in values))
    reward = [int(x*scale) for x in values]
    dp = reward
    result = {}
    for i in range(2, max(sizes)+1):
        dp = [max(dp[j]+reward[t-j] for j in range(t+1)) for t in range(n+1)]
        if i in sizes:
            result[i] = F(dp[n], scale)
    return result


def study():
    output = []
    for n in (16, 32, 64, 128, 256, 512, 1024):
        counts = (2, 4, 8, 16)
        high = balanced_upper(n, counts)
        for k in counts:
            lo, hi = balanced_lower(n, k), high[k]
            if lo > hi or hi > 1:
                raise ArithmeticError("Incompatible finite brackets")
            limit = sqrt(2*(k-1)/(pi*n))
            row = {"roles": n, "messages": k, "balanced_code_lower": float(lo),
                   "balanced_process_upper": float(hi), "leading": limit,
                   "lower_over_leading": float(lo)/limit, "upper_over_leading": float(hi)/limit,
                   "paired_guarantee": float(fraction(n//2, k))}
            output.append(row)
    return output


if __name__ == "__main__":
    print(json.dumps(study(), indent=2, allow_nan=False))
