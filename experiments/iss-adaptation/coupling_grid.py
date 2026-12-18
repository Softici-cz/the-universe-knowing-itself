"""Check analytical expressions against stationary matrix calculations."""
import json
from itertools import product
from math import log1p, sqrt

import numpy as np

from coupling_models import distance, reverse, stationary, standardize, subsample, triangle
from coupling_trials import profile


def hidden_steps(model, stride):
    """Expand each missing elementary innovation, independently of the Lyapunov shortcut."""
    a, q, _ = model
    residual = np.zeros_like(q)
    h = np.eye(len(a))
    for _ in range(stride):
        residual += h@q@h.T
        h = h@a
    return residual


def grid():
    errors = {}

    def record(name, value):
        errors[name] = max(errors.get(name, 0.), float(np.max(np.abs(value))))

    n, blind_count, positive, negative, zero = 0, 0, 0, 0, 0
    values = (-.9, -.55, -.3, 0., .1, .3, .45, .6, .8, .95)
    for a, b, d, sign in product(values, values, (0., .05, .5, 1., 2., 5.), (-1, 1)):
        c = sign*sqrt(d*(1-a*b))
        raw = stationary([[a, 0.], [c, b]], np.eye(2))
        rev = reverse(raw)
        model = standardize(raw)
        expr = triangle(a, b, c)
        metrics = profile(model)
        record("D", d-metrics["D"])
        record("reverse_precision", expr["precision_offdiag"]-np.linalg.inv(rev.q)[0, 1])
        record("reverse_cross", rev.a[1, 0]+a*expr["precision_offdiag"])
        record("tc_gap", expr["gap"]-metrics["gap"])
        record("determinant", 1-np.linalg.det(rev.q))
        lag = model.a@model.s
        record("lag1_delta", lag[0, 0]-lag[1, 1]-expr["lag1_delta"])
        record("gap_above_D", max(0., metrics["gap"]-d))
        if a >= 0 and b >= 0:
            record("gap_above_log_bound", max(0., metrics["gap"]-.5*log1p(d)))
        blind = d == 0. or abs(a-b*(1+d)) < 1e-12
        if (distance(model, 3) < 1e-10) != blind:
            raise ArithmeticError("Unexpected orbit test")
        n += 1
        blind_count += int(blind)
        for stride in (1, 2, 4, 8):
            m = subsample(raw, stride)
            current = profile(m)
            record("subsample_covariance", hidden_steps(raw, stride)-m.q)
            record("subsample_reversal", subsample(rev, stride).a-reverse(m).a)
            record("information_balance", sum(current["improvement_fwd"])
                   -sum(current["improvement_rev"])-current["gap"])
            u = sum(a**j*b**(stride-1-j) for j in range(stride))
            back = reverse(m)
            record("power_offdiag", back.q[0, 1]-m.q[0, 1]+u*u*expr["precision_offdiag"])
            if stride == 2 and a > 0 and b > 0 and not blind:
                if current["gap"] > 1e-12:
                    positive += 1
                elif current["gap"] < -1e-12:
                    negative += 1
                else:
                    zero += 1
    # Keep the second grid away from machine-zero values of the reverse minimum.
    count, minimum = 0, 1.
    for a, b, d, stride in product((.25, .4, .55, .7, .85), (.2, .35, .5, .65),
                                    (.2, .6, 1., 2.), (1, 2, 3, 4)):
        if abs(a-b*(1+d)) < 1e-12:
            continue
        model = standardize(stationary([[a, 0.], [sqrt(d*(1-a*b)), b]], np.eye(2)))
        observed = profile(subsample(model, stride))["min_gap"]
        if observed <= 0.:
            raise ArithmeticError("Expected strictly positive reverse minimum")
        minimum = min(observed, minimum)
        count += 1
    curve = []
    for d in (.001, .01, .1, 1., 10., 100., 1000.):
        a = .6
        b = a/(1+d)
        m = standardize(stationary([[a, 0.], [sqrt(d*(1-a*b)), b]], np.eye(2)))
        curve.append({"D": d, "computed_D": profile(m)["D"], "a": a, "b": b,
                      "orbit_distance": distance(m, 7)})
    return {"grid": n, "blind_including_uncoupled": blind_count, "max_abs_errors": errors,
            "stride_two_positive_retentions_nonblind": {"positive": positive, "negative": negative,
                                                        "zero": zero},
            "autonomous_checks": count, "smallest_gap_in_second_grid": minimum, "blind_curve": curve}


if __name__ == "__main__":
    print(json.dumps(grid(), indent=2, allow_nan=False))
