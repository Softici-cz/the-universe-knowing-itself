"""Elementary rational inequalities in Sections 2, 4 and 6 of Note 27."""
from fractions import Fraction as F
from math import factorial
from coefficients import Q, pi

if not __debug__:
    raise RuntimeError("Run with Python assertions enabled")


def sin_lower(x):
    # Alternating lower bound for these positive arguments (all below 2).
    return sum((-1)**k * x**(2*k+1) / factorial(2*k+1) for k in range(8))


def cos_upper(x):
    return sum((-1)**k * x**(2*k) / factorial(2*k) for k in range(9))


# The cotangent is decreasing, and the minimum sine occurs at an endpoint.
for box, norms, caps in [
    ([(64, 125), (64, 125), (89, 185)], [3, 3, 2], [150, 150, 85]),
    ([(146, 194), (48, 87), (71, 82)], [2, 4, 2], [20, 220, 130]),
]:
    for radius, required in [(F(1, 100), F(1, 4)), (F(1, 1000), F(1, 3))]:
        sine = []
        for (lo, hi), norm, cap in zip(box, norms, caps):
            x = F(lo, 100) - norm * radius
            y = F(hi, 100) + norm * radius
            assert F(2, 5) < x <= y < 2
            assert cos_upper(x) < F(cap, 100) * sin_lower(x)
            sine.append(min(sin_lower(x), sin_lower(y)))
        assert sine[0] * sine[1] > required

    # Weighted absolute row sums for the center and either neighbor.
    for offset, bound in [(0, 2280), (1, 920)]:
        dx = [1, 1, 0] if offset else ([1, 1, 2] if norms[0] == 3 else [0, 2, 2])
        assert sum(a*b*c for a, b, c in zip(dx, norms, caps)) <= bound

assert 2280 + 2*920 < 4900
assert F(97, 10**8) < F(1, 1000)**2
ratio = F(26, 100)
assert (F(8, 5) / F(pi, Q))**2 < ratio
assert 2*ratio**33 / (33*(1-ratio)) < F(1, Q)
assert 2*F(3, 7)**49 / (49*(1-F(9, 49))) < F(1, Q)
assert 20/(1-F(65, 100)) < 60
assert (4*Q**2//10000) * 10**7 > 4 * (4*Q**2)
print("Angle, curvature, series-tail and graph-margin checks passed")
