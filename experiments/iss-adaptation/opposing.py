"""Constrained sums of exponential responses for the ISS and Skylab studies.

Coefficients are signed. Fitting functions accept earlier scores only.
The regularization term uses mean squared error to keep its scale fixed
when adding visits to a series. See responses/PLAN.md for the comparisons.
"""
from itertools import combinations

import numpy as np

from model import TAUS, step

SCALES = (5., 30., 60., 120.)
SEARCH = (2., 4., 5., 8., 16., 30., 32., 64., 128.)
PENALTY = .01


def basis(times, tau):
    return step(np.asarray(times, dtype=float)[..., None], np.asarray(tau), 1.)


def solve(y, times, tau, penalty=PENALTY, same=False):
    """Minimize penalized error over two opposite sign cones.

    Enumerating the nonzero columns covers all faces of each cone. A face's
    unconstrained solution is eligible if the signs match either orientation.
    When unpenalized and underdetermined, a vertex with at most n active
    columns suffices. We visit the empty face first to cover zero series.
    """
    t, tau, y = (np.asarray(z, dtype=float) for z in (times, tau, y))
    if (t.ndim != 1 or t.size < 2 or tau.ndim != 1 or not 1 <= tau.size <= 4
            or y.ndim != 2 or y.shape[1] != len(t) or not np.isfinite(y).all()
            or any(not np.isfinite(u).all() or u[0] <= 0 or np.any(np.diff(u) <= 0)
                   for u in (t, tau))
            or not np.isfinite(penalty) or penalty < 0):
        raise ValueError("Check series, positive increasing dates/scales and penalty")
    n, k = len(t), len(tau)
    design = basis(t, tau)
    signs = np.ones(k) if same else (-1.)**np.arange(k)
    coef = np.zeros((len(y), k))
    best = np.mean(y**2, axis=1)
    for count in range(1, (k if penalty else min(k, n))+1):
        for columns in combinations(range(k), count):
            ix = list(columns)
            x = design[:, ix]
            augmented = np.vstack((x, np.sqrt(n*penalty)*np.eye(count)))
            candidate = y @ np.linalg.pinv(augmented)[:, :n].T
            oriented = candidate * signs[ix]
            feasible = (oriented >= 0).all(axis=1) | (oriented <= 0).all(axis=1)
            loss = ((y - candidate @ x.T)**2).mean(axis=1)
            loss += penalty * (candidate**2).sum(axis=1)
            use = feasible & (loss < best)
            if np.any(use):
                best[use] = loss[use]
                coef[use] = 0.
                coef[np.ix_(use, ix)] = candidate[use]
    return coef, best


def select(y, times, target, options, penalty=PENALTY):
    """Search time scales on the training objective, one scale set per series."""
    best = np.full(len(y), np.inf)
    out = np.zeros(len(y))
    for tau in options:
        b, loss = solve(y, times, tau, penalty)
        ix = loss < best
        out[ix] = b[ix] @ basis(target, tau)
        best[ix] = loss[ix]
    return out


def predict(y, times, target, scale=1., penalty=PENALTY, extras=True):
    """Out-of-time prediction. Keep the date and score of the target separate."""
    t = np.asarray(times, dtype=float)
    y = np.asarray(y, dtype=float)
    if t.ndim != 1 or len(t) < 2 or not np.isfinite(target) or target <= t[-1]:
        raise ValueError("Only a strictly later visit may be forecast")
    forecasts = {}
    detail = {}
    for k in range(1, 5):
        tau = scale*np.array(SCALES[:k])
        b, _ = solve(y, t, tau, penalty)
        name = f"k{k}"
        forecasts[name] = b @ basis(target, tau)
        detail[name] = (b, tau)
    tau = scale*np.array(SCALES[:2])
    b, _ = solve(y, t, tau, penalty, same=True)
    forecasts["parallel2"] = b @ basis(target, tau)
    if extras:
        forecasts.update(last=y[:, -1].copy(), mean2=y[:, -2:].mean(axis=1),
                         mean_all=y.mean(axis=1), baseline=np.zeros(len(y)))
        forecasts["exp_fit"] = select(y, t, target, ((u,) for u in TAUS), 0.)
        forecasts["search1"] = select(y, t, target, ((u,) for u in SEARCH), penalty)
        forecasts["search2"] = select(y, t, target, combinations(SEARCH, 2), penalty)
    return forecasts, detail


def pair_turns(coef, tau):
    """Analytical time of a positive-time extremum, NaN for no interior turn."""
    a, b = coef.T
    result = np.full(len(a), np.nan)
    opposing = a*b < 0
    ratio = abs(a[opposing]/b[opposing]) * tau[1]/tau[0]
    time = np.log(ratio) / (1/tau[0] - 1/tau[1])
    result[opposing] = np.where(time > 0, time, np.nan)
    return result
