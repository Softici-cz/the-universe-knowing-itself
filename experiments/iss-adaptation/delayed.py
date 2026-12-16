"""Delayed exponential responses with simultaneous, clock and level controls.

Only a training prefix enters this module. Dates are nominal flight days.
"""
from itertools import combinations

import numpy as np

from opposing import PENALTY, SCALES

CLOCK = (0, 1, 2, 3, 5, 7, 10, 14, np.inf)
LEVEL = (0., .025, .05, .1, .2, .4, .8, 1.6, np.inf)
FRACTION = (0., .1, .25, .5, .75, .9, .95, 1.)
FAST = (2., 5., 10., 20.)
RULES = {"clock": CLOCK, "level": LEVEL, "sample": LEVEL, "fraction": FRACTION}
MULTI = {"three": tuple(combinations(CLOCK[:-1], 2)), "four": tuple(combinations(CLOCK[:-1], 3))}


def check(y, t):
    y = np.asarray(y, dtype=float)
    t = np.asarray(t, dtype=float)
    if (t.ndim != 1 or len(t) < 2 or t[0] <= 0 or np.any(np.diff(t) <= 0)
            or not np.isfinite(t).all() or y.ndim != 2 or y.shape[1] != len(t)
            or not len(y) or not np.isfinite(y).all()):
        raise ValueError("Expected finite series on increasing positive training days")
    return y, t


def crossing(y, t, level, interpolate=True):
    """First recorded |y| >= h, optionally interpolating the signed segment."""
    level = np.broadcast_to(np.asarray(level, dtype=float), (len(y),))
    if np.isnan(level).any() or (level < 0).any():
        raise ValueError("Nonnegative level required")
    start = np.full(len(y), np.inf)
    start[level == 0] = 0.
    hit = abs(y) >= level[:, None]
    rows = np.flatnonzero(hit.any(axis=1) & (level > 0))
    if not len(rows):
        return start
    j = hit[rows].argmax(axis=1)
    if not interpolate:
        start[rows] = t[j]
        return start
    prev = np.where(j > 0, y[rows, j-1], 0.)
    begin = np.where(j > 0, t[j-1], 0.)
    end = y[rows, j]
    weight = (np.sign(end)*level[rows]-prev)/(end-prev)
    start[rows] = np.where(abs(end) == level[rows], t[j], begin + weight*(t[j]-begin))
    return start


def onset(rule, setting, y, t, fast):
    if rule == "clock":
        return np.full(len(y), setting, dtype=float)
    if rule in ("level", "sample"):
        return crossing(y, t, setting, interpolate=(rule == "level"))
    if rule == "fraction" and 0 <= setting <= 1:
        if setting == 1:
            return np.full(len(y), np.inf)
        return -fast*np.log1p(-setting)
    raise ValueError("Unrecognized onset rule or setting")


def design(t, scales, starts):
    """One design matrix per series. Infinite delay disables a term."""
    elapsed = np.maximum(0., t[None, :, None] - starts[:, None, :])
    return -np.expm1(-elapsed/scales[:, None, :])


def amplitudes(y, x, penalty):
    """Exact ridge fit in the two opposite cones for up to four terms.

    Enumerate all active faces. The penalty makes each restricted problem
    strictly convex even with empty columns. The empty face covers zero data.
    """
    if not np.isfinite(penalty) or penalty <= 0:
        raise ValueError("This solver assumes strictly positive regularization")
    m, n, k = x.shape
    if y.shape != (m, n) or not 1 <= k <= 4:
        raise ValueError("Incompatible data or model size")
    signs = (-1.)**np.arange(k)
    coef = np.zeros((m, k))
    loss = np.mean(y**2, axis=1)
    gram = x.swapaxes(1, 2) @ x + n*penalty*np.eye(k)
    rhs = x.swapaxes(1, 2) @ y[..., None]
    for count in range(1, k+1):
        for face in combinations(range(k), count):
            ix = list(face)
            matrix = gram[:, ix, :][:, :, ix]
            trial = np.linalg.solve(matrix, rhs[:, ix, :])[..., 0]
            oriented = trial * signs[ix]
            valid = (oriented >= 0).all(axis=1) | (oriented <= 0).all(axis=1)
            residual = y - (x[:, :, ix] @ trial[..., None])[..., 0]
            cost = (residual**2).mean(axis=1) + penalty*(trial**2).sum(axis=1)
            take = valid & (cost < loss)
            if np.any(take):
                coef[take] = 0.
                coef[np.ix_(take, ix)] = trial[take]
                loss[take] = cost[take]
    return coef, loss


def fast_scale(y, t, variable, penalty=PENALTY):
    """Select a fast scale per marker from the current prefix, prior to gating."""
    if not variable:
        return np.full(len(y), SCALES[0])
    x = -np.expm1(-t[None, :]/np.array(FAST)[:, None])
    gain = (y @ x.T)**2 / ((x*x).sum(axis=1) + len(t)*penalty)
    return np.array(FAST)[gain.argmax(axis=1)]


def predict(y, t, target, fast, delays, penalty=PENALTY):
    """Forecast given a fast scale and one to three delays after initial exposure."""
    y, t = check(y, t)
    if not np.isfinite(target) or target <= t[-1]:
        raise ValueError("Target must follow every training visit")
    if not 1 <= len(delays) <= 3:
        raise ValueError("Expected one to three delayed components")
    starts = np.column_stack([np.zeros(len(y))] + [
        np.broadcast_to(np.asarray(d, dtype=float), (len(y),)) for d in delays])
    scales = np.tile(np.array(SCALES[:starts.shape[1]]), (len(y), 1))
    scales[:, 0] = fast
    if (np.isnan(starts).any() or np.any(starts[:, 1:] < starts[:, :-1])
            or not np.isfinite(scales).all() or np.any(scales <= 0)):
        raise ValueError("Invalid delay order or time scale")
    b, _ = amplitudes(y, design(t, scales, starts), penalty)
    at_target = design(np.array([target]), scales, starts)[:, 0, :]
    return (at_target*b).sum(axis=1), b


def candidates(y, t, target, variable=False, penalty=PENALTY, multi=False):
    """Generate every prespecified forecast without receiving target scores."""
    y, t = check(y, t)
    fast = fast_scale(y, t, variable, penalty)
    result = {}
    supported = {}
    active = {}
    all_nonzero = {}
    for rule, settings in RULES.items():
        for i, setting in enumerate(settings):
            d = onset(rule, setting, y, t, fast)
            pred, b = predict(y, t, target, fast, [d], penalty)
            key = f"{rule}_{i}"
            result[key] = pred
            supported[key] = d < t[-1]
            active[key] = abs(b[:, 1]) > 1e-9
            all_nonzero[key] = (abs(b) > 1e-9).all(axis=1)
    result.update(immediate=result["clock_0"], never=result[f"clock_{len(CLOCK)-1}"],
                  mean2=y[:, -2:].mean(axis=1), mean_all=y.mean(axis=1),
                  last=y[:, -1].copy(), preflight=np.zeros(len(y)))
    if multi:
        for name, grid in MULTI.items():
            result[name+"_now"] = predict(y, t, target, fast, [0.]*len(grid[0]), penalty)[0]
            for i, delays in enumerate(grid):
                key = f"{name}_{i}"
                result[key], b = predict(y, t, target, fast, delays, penalty)
                all_nonzero[key] = (abs(b) > 1e-9).all(axis=1)
    return result, supported, active, all_nonzero, fast
