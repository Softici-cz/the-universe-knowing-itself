"""Finite likelihood bounds and the Gaussian transition window for the ring."""
import json
from math import erfc, exp, log, sqrt

import numpy as np

from calibration_trials import D, VAR

LOG2 = log(2.)
SLOPE = log(3.)


def binomial_weights(n, p=.75):
    """Build the mass function from consecutive log ratios around its mode."""
    if not isinstance(n, int) or n < 1 or not 0 < p < 1:
        raise ValueError("Check number of steps and probability")
    k = np.arange(1, n+1, dtype=float)
    differences = np.log(((n+1-k)/k)*(p/(1-p)))
    mode = int((n+1)*p)
    left = -np.cumsum(differences[:mode][::-1])[::-1]
    right = np.cumsum(differences[mode:])
    w = np.exp(np.r_[left, 0., right])
    return w/w.sum()


def envelope(n, z, rotating, pmf):
    """Use m=2^power without constructing its exponentially many modules.

    The tail bound is evaluated using x=log m +/- c. A rotating archive can
    shift either log likelihood relative to neutral by at most 2 log 3.
    """
    power = max(0, round((n*D+z*sqrt(n*VAR))/LOG2))
    ell = power*LOG2
    shift = 2*SLOPE if rotating else 0.
    z_real = (ell-n*D)/sqrt(n*VAR)
    approx = .5+.25*erfc(z_real/sqrt(2))
    k = np.arange(n+1)
    weights = k*SLOPE-n*LOG2
    # Lower limit on advantage of the fully calibrated sensor.
    fail = pmf[:n//2+(2 if rotating else 0)+1].sum()
    # Optimize several valid threshold choices. This involves no Monte Carlo decisions.
    # c > 0 below, high threshold for achievability, low threshold for converse.
    c = np.arange(.125, 3*log(n+1)+8., .125)
    survival = np.r_[np.cumsum(pmf[::-1])[::-1], 0.]
    def tail(x):
        return survival[np.searchsorted(weights, x, side="right")]
    low = tail(ell+c+shift)-2*fail-2*(1-exp(-ell))*np.exp(-c)
    high = tail(ell-c-shift)+np.exp(-.5*c)/sqrt(2)
    lo, hi = max(0., float(max(low))), min(1., float(min(high)))
    if lo > hi+1e-12:
        raise ArithmeticError("Inconsistent bounds")
    return {"steps": n, "requested_z": z, "z": z_real, "log2_m": power,
            "lower_accuracy": .5+.5*lo, "upper_accuracy": .5+.5*hi,
            "profile": approx}


def study():
    result = {"full": [], "rotating": []}
    for n in (100, 1000, 10000, 100000, 1000000):
        weights = binomial_weights(n)
        for tag in result:
            for z in (-2., -1., 0., 1., 2.):
                result[tag].append(envelope(n, z, tag == "rotating", weights))
    return result


if __name__ == "__main__":
    print(json.dumps(study(), indent=2, allow_nan=False))
