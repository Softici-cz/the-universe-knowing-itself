"""Explore signed three-point contrasts and their short-window limit."""
import json
from math import erf, exp, sqrt

import numpy as np

from arrow_models import slowing
from arrow_scale import NOISE, density_at_zero, error_draws, variance
from arrow_trials import orient

SEED = 37052
N = 200000
PATHS = {
    "affine": (0., 4., 6.),
    "nonlinear": (0., 4., 7.),
    "linear_ramp": (0., 2., 4.),
    "acceleration": (0., 1., 4.),
    "pulse": (0., 4., 0.),
    "damped": 4*np.exp(-.25*np.arange(3))*np.cos(2*np.arange(3)),
}


def signed(m):
    a, b, c = np.asarray(m, float)
    return a-c, a-2*b+c


def gaussian(m, noise="normal"):
    if noise not in ("normal", "ar0.6"):
        raise ValueError("Require Gaussian errors")
    a, b = signed(m)
    u, v = variance(noise)
    return .5*erf(a/sqrt(2*u))*erf(b/sqrt(2*v))


def trial(rng, m, noise, n=N):
    a, b = signed(m)
    label = rng.choice([-1., 1.], n)
    sign = rng.choice([-1., 1.], (n, 1))
    e = error_draws(rng, n, noise)
    clips = rng.uniform(-20, 20, (n, 1))+sign*(m+e)
    delta = label*slowing(orient(clips, label))
    correct = .5+.5*np.sign(delta)
    inside = (abs(e[:, 0]-e[:, 2]) < abs(a)) & (abs(e[:, 0]-2*e[:, 1]+e[:, 2]) < abs(b))
    rectangle = .5+.5*np.sign(a*b)*inside
    diff = correct-rectangle
    expected = .5+gaussian(m, noise) if noise in ("normal", "ar0.6") else None
    return {"accuracy": float(correct.mean()), "se": float(correct.std(ddof=1)/sqrt(n)),
            "rectangle": float(rectangle.mean()), "paired_gap": float(diff.mean()),
            "paired_se": float(diff.std(ddof=1)/sqrt(n)), "exact": expected}


def local(name, steps):
    """Compare exact Gaussian gains with a local derivative and a sum over [0,1]."""
    h = 1/steps
    t = np.linspace(0., 1., steps+1)
    if name == "nonlinear":
        # m' = -m^2/4, local tangent memory (1+t)/2
        y = 4/(1+t)
        speed, curvature, end = -4., 8., -1.
    elif name == "acceleration":
        y = (1+t)**2
        speed, curvature, end = 2., 2., 4.
    elif name == "damped":
        y = 4*np.exp(-.25*t)*np.cos(2*t)
        speed, curvature = -1., 4*(.25**2-4)
        end = -4*exp(-.25)*(.25*np.cos(2.)+2*np.sin(2.))
    else:
        raise ValueError(name)
    gain = np.array([gaussian(y[j:j+3]) for j in range(steps-1)])
    g = density_at_zero("normal")
    return {"intervals": steps, "first_scaled": float(gain[0]/h**3),
            "first_limit": -4*g*speed*curvature,
            "sum_scaled": float(gain.sum()/h**2), "sum_limit": float(2*g*(speed**2-end**2)),
            "positive_windows": int((gain > 0).sum()), "negative_windows": int((gain < 0).sum())}


def analysis():
    rng = np.random.default_rng(SEED)
    paths = {}
    for key, m in PATHS.items():
        d0, d1 = np.diff(m)
        paths[key] = {"values": np.asarray(m).tolist(), "increment_ratio": float(d1/d0),
                      "difference_of_squares": float(d0**2-d1**2),
                      "trials": {k: trial(rng, m, k) for k in NOISE}}
    limits = {name: [local(name, n) for n in (10, 100, 1000, 10000)]
              for name in ("nonlinear", "acceleration", "damped")}
    return {"seed": SEED, "clips_per_setting": N, "paths": paths, "limits": limits}


if __name__ == "__main__":
    print(json.dumps(analysis(), indent=2, allow_nan=False))
