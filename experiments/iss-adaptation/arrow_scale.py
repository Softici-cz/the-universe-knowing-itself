"""Delayed three-frame test. Compute very small excess probabilities directly."""
import json
from functools import lru_cache
from math import erf, expm1, pi, sqrt

import numpy as np

from arrow_models import slowing

SHAPES = ("exp", "power0.5", "power1", "power2", "power5", "mixture")
NOISE = ("normal", "laplace", "uniform", "ar0.6")
STEPS = (1., .25, .1, .01, .001)
SEED = 37051
RUNS = 200000
MIX = ((.5, .2), (.5, 1.8))


def curve(z, name):
    """Normalized relaxation, negative first derivative, second derivative."""
    if name not in SHAPES:
        raise ValueError("Check relaxation shape")
    z = np.asarray(z, float)
    if name.startswith("power"):
        p = float(name[5:])
        a = 1+z/p
        f = a**(-p)
        return f, f/a, (1+1/p)*f/(a*a)
    components = MIX if name == "mixture" else ((1., 1.),)
    return tuple(sum(w*rate**i*np.exp(-rate*z) for w, rate in components) for i in range(3))


def contrasts(z, step, name):
    """Endpoint and second differences using stable formulas for short windows."""
    z = np.asarray(z, float)
    if (z < 0).any() or step <= 0 or name not in SHAPES:
        raise ValueError("Check wait, step and shape")
    h = z*step
    if name.startswith("power"):
        p = float(name[5:])
        f = (1+z/p)**(-p)
        t = h/(p+z)
        log_r = -p*np.log1p(t)
        extra = np.exp(2*log_r)*np.expm1(p*np.log1p(t*t/(1+2*t)))
        return -f*np.expm1(-p*np.log1p(2*t)), f*(np.expm1(log_r)**2+extra)
    a, b = 0., 0.
    for w, rate in (MIX if name == "mixture" else ((1., 1.),)):
        f = w*np.exp(-rate*z)
        a = a-f*np.expm1(-2*rate*h)
        b = b+f*np.expm1(-rate*h)**2
    return a, b


def variance(name):
    c = .6 if name == "ar0.6" else 0.
    return 2*(1-c*c), 6-8*c+2*c*c


def density_at_zero(name):
    if name in ("normal", "ar0.6"):
        a, b = variance(name)
        return 1/(2*pi*sqrt(a*b))
    if name in ("laplace", "uniform"):
        return 1/12 if name == "laplace" else 1/24
    raise ValueError(name)


@lru_cache(maxsize=3)
def quadrature(nodes):
    x, w = np.polynomial.legendre.leggauss(nodes)
    return (x+1)/2, w/2


def density(u, v, name):
    """Positive quadrant density of (e0-e2,e0-2e1+e2) for independent errors."""
    p = np.where(u >= v, (u+v)/2, u)
    q = abs(u-v)/2
    if name == "uniform":
        width = 2*sqrt(3)
        return np.maximum(0., width-p-q)/(2*width**3)
    if name == "laplace":
        lam = sqrt(2)
        return (lam**2/8*np.exp(-lam*(p+q))
                *(1-(np.exp(-lam*p)+np.exp(-lam*q))/3))
    raise ValueError(name)


def advantage(a, b, name, nodes=12):
    """Half the probability mass of the rectangle, for a >= b >= 0."""
    a, b = np.broadcast_arrays(np.asarray(a, float), np.asarray(b, float))
    if (b < 0).any() or (a < b-1e-13).any():
        raise ValueError("Contrasts require a decreasing convex curve and positive amplitude")
    if name in ("normal", "ar0.6"):
        u, v = variance(name)
        if a.ndim == 0:
            return .5*erf(a.item()/sqrt(2*u))*erf(b.item()/sqrt(2*v))
        f = np.vectorize(erf, otypes=[float])
        return .5*f(a/sqrt(2*u))*f(b/sqrt(2*v))
    # Split the first quadrant at u=v to integrate each smooth piece separately.
    x, w = quadrature(nodes)
    v = b[..., None, None]*x[:, None]
    rest = np.maximum(0., a[..., None, None]-v)
    val = v*density(v*x, v, name)+rest*density(v+rest*x, v, name)
    return 2*b*np.sum(val*(w[:, None]*w[None, :]), axis=(-1, -2))


def leading(z, name):
    _, d, dd = curve(z, name)
    return np.asarray(z)**3*d*dd


def maximize(fn):
    """Bracket each local maximum on [0,20] and refine by golden section."""
    z = np.linspace(0., 20., 401)
    val = fn(z)
    peaks = np.flatnonzero((val[1:-1] >= val[:-2]) & (val[1:-1] > val[2:]))+1
    candidates = [(float(val[j]), float(z[j])) for j in (0, -1)]
    factor = (sqrt(5)-1)/2
    for j in peaks:
        l, h = z[j-1], z[j+1]
        for _ in range(45):
            a, b = h-factor*(h-l), l+factor*(h-l)
            if fn(a) < fn(b):
                l = a
            else:
                h = b
        mid = float((l+h)/2)
        candidates.append((float(fn(mid)), mid))
    return max(candidates)


def peak(name, noise, step, signal=4.):
    def score(z):
        a, b = contrasts(z, step, name)
        return advantage(a*signal, b*signal, noise)
    value, z = maximize(score)
    a, b = contrasts(z, step, name)
    high = advantage(a*signal, b*signal, noise, 24)
    approx = 4*density_at_zero(noise)*signal**2*step**3*leading(z, name)
    return {"tau_over_wait": 1/z, "gain": value, "leading_ratio": float(value/approx),
            "quadrature_change": float(abs(value-high))}


def error_draws(rng, n, noise):
    if noise == "normal":
        return rng.standard_normal((n, 3))
    if noise == "ar0.6":
        eps = rng.standard_normal((n, 3))
        for j in (1, 2):
            eps[:, j] = .6*eps[:, j-1]+.8*eps[:, j]
        return eps
    if noise == "laplace":
        return rng.laplace(scale=1/sqrt(2), size=(n, 3))
    if noise == "uniform":
        return rng.uniform(-sqrt(3), sqrt(3), (n, 3))
    if noise == "skew":
        return rng.exponential(size=(n, 3))-1.
    raise ValueError(noise)


def simulate(rng, name, noise, n=RUNS, sign=1):
    z, step, signal = 1., 1., 4.
    base = curve(z*(1+np.arange(3)*step), name)[0]
    a, b = contrasts(z, step, name)
    e = error_draws(rng, n, noise)
    film = e+sign*signal*base+rng.uniform(-10, 10, (n, 1))
    outcome = (slowing(film) > 0).astype(float)
    rectangle = ((abs(e[:, 0]-e[:, 2]) < signal*a)
                 & (abs(e[:, 0]-2*e[:, 1]+e[:, 2]) < signal*b))
    surrogate = .5+.5*rectangle
    diff = outcome-surrogate
    return {"accuracy": float(outcome.mean()), "se": float(outcome.std(ddof=1)/sqrt(n)),
            "rectangle": float(surrogate.mean()), "difference": float(diff.mean()),
            "paired_se": float(diff.std(ddof=1)/sqrt(n)),
            "predicted": None if noise == "skew" else float(.5+advantage(signal*a, signal*b, noise))}


def analysis():
    rng = np.random.default_rng(SEED)
    data = {}
    for shape in SHAPES:
        value, z = maximize(lambda u: leading(u, shape))
        if shape.startswith("power"):
            p = float(shape[5:])
            efold = p*expm1(1/p)
        elif shape == "mixture":
            lo, hi = 0., 10.
            for _ in range(55):
                mid = .5*(lo+hi)
                if curve(mid, shape)[0] > np.exp(-1.):
                    lo = mid
                else:
                    hi = mid
            efold = .5*(lo+hi)
        else:
            efold = 1.
        data[shape] = {"leading_peak": {"z": z, "tau_over_wait": 1/z, "value": value,
                                       "value_at_1.5": float(leading(1.5, shape)),
                                       "efold_over_wait": efold/z},
                       "finite": {k: [peak(shape, k, step) for step in STEPS] for k in NOISE},
                       "simulation": {k: simulate(rng, shape, k) for k in NOISE}}
    return {"steps_over_wait": STEPS, "signal": 4., "runs_per_setting": RUNS, "seed": SEED,
            "shapes": data, "skew_control": {str(sign): simulate(rng, "exp", "skew", sign=sign)
                                             for sign in (1, -1)}}


if __name__ == "__main__":
    print(json.dumps(analysis(), indent=2, allow_nan=False))
