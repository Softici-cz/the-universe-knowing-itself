"""Signed forecasts and continuous two-visit feasibility on aggregate measurements."""
from itertools import product

import numpy as np


GRID = (.5, 1., 2., 5., 10., 20., 40., 80., 160., 320.)
PAIRS = tuple(product(GRID, repeat=2))


def inputs(prefix, t, target):
    y, t = np.asarray(prefix, float), np.asarray(t, float)
    if (t.ndim != 1 or len(t) < 2 or not np.isfinite(t).all() or t[0] <= 0
            or np.any(np.diff(t) <= 0) or not np.isfinite(target) or target <= t[-1]
            or y.ndim != 2 or y.shape[1] != len(t) or not len(y) or not np.isfinite(y).all()):
        raise ValueError("Need finite observations at two or more ascending positive earlier dates")
    return y, t


def step_weights(width, tau):
    """Drive the reference with a straight segment, using stable endpoint weights."""
    if not 0 < width < np.inf or not 0 < tau < np.inf:
        raise ValueError("Use finite positive intervals and memory")
    z = width/tau
    carry = np.exp(-z)
    if z < 1e-4:
        return (carry, z*(.5-z*(1/3-z/8)), z*(.5-z*(1/6-z/24)))
    avg = -np.expm1(-z)/z
    return carry, avg-carry, 1-avg


def reference_weights(t, tau, start="launch"):
    """Basis order is launch (zero) followed by the actual flight visits."""
    t = np.r_[0., np.asarray(t, float)]
    if not np.isfinite(t).all() or len(t) < 3 or (np.diff(t) <= 0).any():
        raise ValueError("Check observation times")
    first = {"launch": 0, "first": 1, "reset": len(t)-2}[start]
    w = np.zeros(len(t))
    w[first] = 1.
    for j in range(first, len(t)-1):
        a, b, c = step_weights(t[j+1]-t[j], tau)
        w *= a
        w[j] += b
        w[j+1] += c
    return w


def share(h, tau, theta):
    if any(not 0 < x < np.inf for x in (h, tau, theta)):
        raise ValueError("Check horizon and time constants")
    return -np.expm1(-h*(1/theta+1/tau))*tau/(theta+tau)


def weights(t, target, tau, theta, start="launch"):
    w = reference_weights(t, tau, start)
    r = share(target-t[-1], tau, theta)
    w *= r
    w[-1] += 1-r
    return w


def predict(prefix, t, target, tau, theta, start="launch"):
    y, t = inputs(prefix, t, target)
    return y @ weights(t, target, tau, theta, start)[1:]


def batches(y, t, targets):
    """Keep target access separate from construction of predictors."""
    y, t = np.asarray(y, float), np.asarray(t, float)
    if (y.ndim != 2 or t.shape != (y.shape[1],) or len(targets) == 0
            or min(targets) < 2 or max(targets) >= len(t) or np.any(np.diff(targets) <= 0)):
        raise ValueError("Need chronological, nonempty forecasts")
    for j in targets:
        prefix, dates = inputs(y[:, :j], t[:j], t[j])
        if not np.isfinite(y[:, j]).all():
            raise ValueError("Missing or non-finite target")
        yield prefix, dates, float(t[j]), y[:, j]


def lag_fit(last, previous, actual):
    """Smallest MAE-minimizing weight in [0,1] via a weighted median."""
    d = previous-last
    keep = d != 0
    if not keep.any():
        return 0.
    x = (actual[keep]-last[keep])/d[keep]
    w = abs(d[keep])
    i = np.argsort(x)
    c = np.cumsum(w[i])
    return float(np.clip(x[i[np.searchsorted(c, c[-1]/2)]], 0., 1.))


def lag_limits(last, previous, actual):
    """Strict MAE improvement interval, including treatment of the domain endpoints.

    Every nonempty sublevel set contains a minimizer. Bisection on each side
    avoids materializing a matrix of all breakpoints by all observations.
    """
    q = lag_fit(last, previous, actual)

    def loss(a):
        return float(np.abs((last-actual)+a*(previous-last)).mean())

    def interval(cut):
        if loss(q) >= cut-1e-13:
            return None

        def edge(outside):
            if loss(outside) < cut:
                return outside, True
            inside = q
            for _ in range(60):
                mid = .5*(outside+inside)
                if loss(mid) < cut:
                    inside = mid
                else:
                    outside = mid
            return float(.5*(outside+inside)), False

        lo, left = edge(0.)
        hi, right = edge(1.)
        return {"lo": lo, "hi": hi, "include_lo": left, "include_hi": right}

    return {"q": q, "MAE": loss(q), "beat_last": interval(loss(0.)),
            "beat_both": interval(min(loss(0.), loss(.5)))}


def reversals(last, previous, actual):
    """Order diagnostic on signed increments. No independence across triples."""
    x, y = last-previous, actual-last
    distinct = (x != 0) & (y != 0) & (previous != actual)
    tied = (x == 0) & (y == 0)
    two = ~distinct & ~tied
    observed = int((x*y < 0).sum())
    expected = (2*int(distinct.sum())+int(two.sum()))/3
    return {"observed": observed, "fraction": observed/len(x),
            "three_distinct": int(distinct.sum()), "two_distinct": int(two.sum()),
            "expected_count": expected, "expected_fraction": expected/len(x),
            "q_least_squares": float(-(x @ y)/(x @ x)) if x.any() else None}


def design(spec):
    """Precompute per-row losses on calibration only, also on the visit clock."""
    joint, fixed, visits, days, series = [], [], [], [], []
    for y, t, target, truth in batches(*spec):
        def grid_loss(time, end):
            w = np.stack([weights(time, end, a, b)[1:] for a, b in PAIRS])
            return abs(y @ w.T-truth[:, None])
        joint.append(grid_loss(t, target))
        visits.append(grid_loss(np.arange(1., len(t)+1), len(t)+1.))
        fixed.append(abs(y[:, -1:] * np.exp(-(target-t[-1])/np.array(GRID))-truth[:, None]))
        days.extend([target]*len(y))
        series.extend(range(len(y)))
    last, previous, actual = triples(spec)
    return {"joint": np.vstack(joint), "visits": np.vstack(visits), "fixed": np.vstack(fixed),
            "day": np.array(days), "series": np.array(series), "last": last,
            "previous": previous, "actual": actual}


def calibrate(d, keep=None):
    if keep is None:
        keep = np.ones(len(d["day"]), bool)
    if keep.dtype != bool or keep.shape != d["day"].shape or not keep.any():
        raise ValueError("Invalid training subset")

    def best(k, values):
        loss = d[k][keep].mean(axis=0)
        return values[int(np.flatnonzero(loss <= loss.min()+1e-12)[0])]

    return {"joint": best("joint", PAIRS), "visits": best("visits", PAIRS),
            "fixed": best("fixed", GRID), "q": lag_fit(*(d[k][keep] for k in
                                                        ("last", "previous", "actual")))}


def forecast(y, t, target, model):
    y, t = inputs(y, t, target)
    last, previous = y[:, -1], y[:, -2]
    predictions = {
        "last": last, "mean2": .5*(last+previous), "mean_all": y.mean(axis=1),
        "fixed": last*np.exp(-(target-t[-1])/model["fixed"]),
        "lag": last+model["q"]*(previous-last),
        "visits": predict(y, np.arange(1., len(t)+1), len(t)+1., *model["visits"])}
    for key, start in (("joint", "launch"), ("reset", "reset"), ("first", "first")):
        predictions[key] = predict(y, t, target, *model["joint"], start)
    return predictions


def triples(spec):
    return tuple(np.concatenate(x) for x in zip(*(
        (y[:, -1], y[:, -2], truth) for y, _, _, truth in batches(*spec))))


def outputs(spec, model):
    grouped = {}
    for y, t, target, _ in batches(*spec):
        for k, v in forecast(y, t, target, model).items():
            grouped.setdefault(k, []).append(v)
    return {k: np.concatenate(v) for k, v in grouped.items()}
