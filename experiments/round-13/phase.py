"""Note 25. Distinguish opposite mixing angles with two different one-bit probes."""
from fractions import Fraction as F
from math import asin, comb, log, pi, sin, sqrt

import numpy as np


def majority(n, p):
    """Exact iid vote, splitting ties. Equal priors and symmetric bit channels."""
    d, a = p.denominator, p.numerator
    numerator = sum(comb(n, k)*a**k*(d-a)**(n-k)*(2 if 2*k > n else 1)
                    for k in range((n+1)//2, n+1))
    return F(numerator, 2*d**n)


def full(n):
    # The normalized sum of n independent exponential readings on each
    # input gives a Beta(n,n) order test, equivalent to a binomial tail.
    return majority(2*n-1, F(3, 4))


def check_votes():
    print("Equal priors. Number of pairs to reach 95% including half credit for ties.")
    print("Readout         pairs     previous    accuracy")
    cases = {
        "cross sign": lambda n: majority(n, F(2, 3)),
        "joint sign": lambda n: majority(n, F(3, 4)),
        "full data": full,
        "cross +10%": lambda n: majority(n, F(19, 30)),
        "joint +10%": lambda n: majority(n, F(7, 10)),
    }
    for (name, rule), expected in zip(cases.items(), (23, 9, 5, 37, 17)):
        n = next(i for i in range(1, 150) if rule(i) >= F(19, 20))
        if n != expected:
            raise AssertionError(name)
        print(f"{name:13}  {n:5}   {float(rule(n-1)):.8f}  {float(rule(n)):.8f}")
    print(f"Cross sign at 25 pairs = {float(cases['cross sign'](25)):.8f}")
    # Separate count with fair ties, cross-checked against the beta integral.
    from scipy.special import betainc
    for n in range(1, 51):
        np.testing.assert_allclose(float(full(n)), betainc(n, n, 0.75), atol=1e-14)
        np.testing.assert_allclose(float(majority(n, F(1, 2))), 0.5)


def mix(u, v, sign):
    return (u-1j*sign*v)/sqrt(2), (v-1j*sign*u)/sqrt(2)


def simulate(n=300_000, seed=20261217):
    rng = np.random.default_rng(seed)
    re, im = rng.normal(size=(2, 2, n))
    z1, z2 = (re+1j*im)*np.sqrt([[1.5], [0.5]])
    print(f"\n{n} independent input pairs, seed {seed}. Same inputs for both angles.")
    for sign in (+1, -1):
        a, b = mix(z1, z2, sign)
        rev_a, rev_b = mix(z1.conj(), z2.conj(), -sign)
        np.testing.assert_allclose([rev_a, rev_b], [a.conj(), b.conj()], atol=1e-13)
        np.testing.assert_allclose(mix(a, b, -sign), [z1, z2], atol=1e-13)
        np.testing.assert_allclose(abs(a)**2+abs(b)**2, abs(z1)**2+abs(z2)**2)
        y = -2*np.imag(np.conj(a)*b)
        np.testing.assert_allclose(y, sign*(abs(z1)**2-abs(z2)**2), atol=1e-12)
        # Both bits are coded as votes for +.
        cross = a.real*b.imag < 0
        joint = y > 0
        prob = 0.5+asin(sign/2)/pi
        np.testing.assert_allclose(-2*log(sin(pi*prob)), log(4/3), atol=1e-14)
        print(f"angle {sign:+d} * pi/4:  P(cross votes +)={cross.mean():.7f}"
              f"  P(joint votes +)={joint.mean():.7f}")
        for bits, target in ((cross, prob), (joint, 0.5+sign*0.25)):
            if abs(bits.mean()-target) > 6*sqrt(target*(1-target)/n):
                raise AssertionError("bit frequency")
        for label, scores, size, target in (
            ("cross", 2*cross.astype(int)-1, 23, majority(23, F(2, 3))),
            ("joint", 2*joint.astype(int)-1, 9, majority(9, F(3, 4))),
            ("full", y, 5, full(5)),
        ):
            groups = n//size
            outcome = sign*scores[:groups*size].reshape(groups, size).sum(axis=1)
            rate = np.mean(outcome > 0)
            se = sqrt(float(target*(1-target))/groups)
            if abs(rate-float(target)) > 6*se:
                raise AssertionError("group accuracy")
            print(f"  {label:5}  groups={groups:5}  accuracy={rate:.6f}  SE={se:.6f}")


if __name__ == "__main__":
    check_votes()
    simulate()
