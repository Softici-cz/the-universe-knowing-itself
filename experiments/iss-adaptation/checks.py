"""Exploratory checks added after viewing the primary result."""
import numpy as np

from model import DAYS, TAUS, step


def fixed_shape(early, beta, taus=TAUS):
    """Fit one beta to a batch of three-point series, one amplitude and tau each."""
    y = np.asarray(early, dtype=float)
    if y.ndim != 2 or y.shape[1] != 3 or not np.isfinite(y).all():
        raise ValueError("Expected one row per feature, with three training scores")
    x = step(np.array(DAYS), taus[:, None], beta)
    den = (x*x).sum(axis=1)
    dot = y @ x.T
    i = (dot**2 / den).argmax(axis=1)
    a = dot[np.arange(len(y)), i] / den[i]
    sse = np.sum((y - a[:, None]*x[i])**2, axis=1)
    return a*step(120., taus[i], beta), sse


def grid_check(y):
    """Refine the time and shape grids without optimizing on forecast error."""
    taus = np.geomspace(2., 240., 1201)
    rows = []
    for beta in np.linspace(.5, 2., 301):
        pred, sse = fixed_shape(y[:, :3], beta, taus)
        rows.append((float(sse.sum()), float(beta), pred))
    minimum, beta, forecast = min(rows, key=lambda x: x[0])
    band = [b for e, b, _ in rows if e <= minimum * 1.001]
    return {"beta": beta, "sse": minimum, "MAE": float(abs(forecast - y[:, 3]).mean()),
            "within_0.1_percent_sse_range": [min(band), max(band)]}


def background_test(means, beta):
    """Apply the three-panel estimate to other features in this same cohort."""
    pre = means[:, :3].mean(axis=1)
    keep = pre >= 1
    pre = pre[keep]
    scores = np.log2((means[keep, 3:] + 1.) / (pre[:, None] + 1.))
    early = scores[:, :3]
    pred = {"last": early[:, -1], "exp": fixed_shape(early, 1.)[0],
            "frozen_beta": fixed_shape(early, beta)[0], "mean30_60": early[:, 1:].mean(axis=1)}
    e = {k: abs(row - scores[:, 3]) for k, row in pred.items()}
    result = {"available_outside_panels": len(means)}
    for floor in (1, 10, 100):
        subset = pre >= floor
        result[f"pre_at_least_{floor}"] = {
            "n": int(subset.sum()),
            "MAE": {k: float(row[subset].mean()) for k, row in e.items()},
            "median_absolute_error": {k: float(np.median(row[subset])) for k, row in e.items()},
            "beats_mean": int((e["frozen_beta"][subset] < e["mean30_60"][subset]).sum()),
        }
    return result


def monotone_floor(early):
    """Minimum squared loss for either monotone direction from a fixed zero.

    With three points, every isotonic solution is described by one of the
    four contiguous partitions. Use block means, clipped to zero.
    """
    partitions = ((0, 1, 2, 3), (0, 1, 3), (0, 2, 3), (0, 3))
    total = 0.
    for row in early:
        losses = []
        for sign in (-1, 1):
            values = sign * row
            for edges in partitions:
                blocks = [values[a:b] for a, b in zip(edges, edges[1:])]
                levels = np.maximum(0., [np.mean(block) for block in blocks])
                if np.all(np.diff(levels) >= 0):
                    losses.append(sum(float(np.sum((block - z)**2))
                                      for block, z in zip(blocks, levels)))
        total += min(losses)
    return total


def separation(fitted):
    """Largest RMS disagreement of the shared and ordinary fitted curves."""
    days = np.arange(5, 31)[:, None]

    def forecast_at(name):
        amp, tau, beta = fitted[name]
        return amp * step(days, tau, beta)

    gap = np.sqrt(np.mean((forecast_at("shared") - forecast_at("exp"))**2, axis=1))
    peak = 1 + np.argmax(gap[1:-1])
    return {"day_between_first_two_visits": int(days[peak, 0]),
            "rms_gap": float(gap[peak]),
            "by_day": {str(day): float(v) for day, v in zip(days[:, 0], gap)}}
