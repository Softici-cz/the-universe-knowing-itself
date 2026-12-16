"""Prefix-only cumulative exposure and forecasts for delayed compensation."""
import numpy as np

from delayed import (CLOCK, FRACTION, LEVEL, PENALTY, check, fast_scale, onset,
                     predict)

DOSE = (0., *(2.**(j/2) for j in range(-12, 17)), np.inf)
DAYS = (*CLOCK[:-1], 21, 28, 42, 56, 84, 112, np.inf)
EXPOSURE = ("area", "visit", "hold")
GRIDS = {**{k: DOSE for k in EXPOSURE}, "clock": DAYS, "level": LEVEL, "fraction": FRACTION}
EVENT_GRIDS = {"area": DOSE, "day": DAYS, "magnitude": LEVEL, "rectangle": DOSE,
               "average": LEVEL, "hold": DOSE}


class Path:
    """Integrate absolute values after interpolation of the signed trajectory.

    Represent each interval by two nonnegative linear pieces. The second has
    zero length unless a segment crosses zero. The hold variant keeps the
    last observation until the next sample and starts at zero.
    """
    def __init__(self, y, t, hold=False):
        y, self.t = check(y, t)
        left = np.column_stack((np.zeros(len(y)), y[:, :-1]))
        right = left if hold else y
        change = left*right < 0
        a, b = abs(left), abs(right)
        mid = np.where(change, 0., b)
        fraction = np.divide(a, a+b, out=np.ones_like(a), where=change)
        duration = np.diff(np.r_[0., self.t])
        first = fraction*duration
        begin = np.broadcast_to(np.r_[0., self.t[:-1]], y.shape)

        def pairs(x, z):
            return np.stack((x, z), axis=2).reshape(len(y), -1)

        self.start = pairs(begin, begin+first)
        end = np.broadcast_to(self.t, y.shape)
        self.stop = pairs(np.where(change, begin+first, end), end)
        self.width = pairs(first, duration-first)
        self.low = pairs(a, mid)
        self.high = pairs(mid, b)
        self.cumulative = np.cumsum(.5*(self.low+self.high)*self.width, axis=1)
        self.total = self.cumulative[:, -1]

    def starts(self, thresholds, visit=False):
        """First crossing day for each threshold and series, infinity if unseen."""
        grid = np.asarray(thresholds, dtype=float)
        if grid.ndim != 1 or np.isnan(grid).any() or (grid < 0).any():
            raise ValueError("Provide a vector of nonnegative thresholds")
        out = np.full((len(grid), len(self.total)), np.inf)
        out[grid == 0] = 0.
        for i, row in enumerate(self.cumulative):
            valid = (grid > 0) & (grid <= row[-1])
            h = grid[valid]
            j = np.searchsorted(row, h, side="left")
            if visit:
                out[valid, i] = self.t[j//2]
                continue
            before = np.where(j > 0, row[j-1], 0.)
            f = np.clip((h-before)/(row[j]-before), 0., 1.)
            a, b = self.low[i, j], self.high[i, j]
            # Invert the area fraction of a linear piece. This form also
            # works for flat nonzero segments and avoids subtractive loss.
            speed = np.sqrt((1-f)*a*a+f*b*b)
            u = np.where(f == 1, 1., f*(a+b)/(a+speed))
            day = self.start[i, j]+u*self.width[i, j]
            out[valid, i] = np.where(f == 1, self.stop[i, j], day)
        return out


def features(y, t):
    """What was known before observing a new visit."""
    y, t = check(y, t)
    last = abs(y[:, -1])
    area = Path(y, t).total
    return {"area": area, "day": np.full(len(y), t[-1]), "magnitude": last,
            "rectangle": t[-1]*last, "average": area/t[-1], "hold": Path(y, t, hold=True).total}


def forecasts(y, t, target, variable=True, penalty=PENALTY):
    """Evaluate every planned start using only a prefix and the target date."""
    y, t = check(y, t)
    fast = fast_scale(y, t, variable, penalty)
    path = Path(y, t)
    starts = {"area": path.starts(DOSE), "visit": path.starts(DOSE, visit=True),
              "hold": Path(y, t, hold=True).starts(DOSE)}
    for rule in ("clock", "level", "fraction"):
        starts[rule] = np.stack([onset(rule, h, y, t, fast) for h in GRIDS[rule]])
    predictions, counts = {}, {}
    for rule, d in starts.items():
        f, b = predict(np.tile(y, (len(d), 1)), t, target,
                       np.tile(fast, len(d)), [d.ravel()], penalty)
        predictions[rule] = f.reshape(d.shape)
        if rule in EXPOSURE:
            coef = abs(b.reshape(*d.shape, 2)) > 1e-9
            counts[rule] = {"reached": np.isfinite(d), "supported": d < t[-1],
                            "slow": coef[:, :, 1], "both": coef.all(axis=2)}
    predictions.update(immediate=predictions["clock"][:1], never=predictions["clock"][-1:],
                       mean2=y[:, -2:].mean(axis=1)[None, :],
                       mean_all=y.mean(axis=1)[None, :], last=y[:, -1][None, :])
    return predictions, counts


def smoothed(events):
    return float((events.sum()+1)/(len(events)+2))


def split_rule(values, events, grid):
    """Fit an increasing two-probability rule on calibration examples only."""
    p = smoothed(events)
    best = {"threshold": None, "low": p, "high": p,
            "brier": float(np.mean((events-p)**2))}
    for threshold in grid:
        above = values >= threshold
        if min(above.sum(), (~above).sum()) < 10:
            continue
        lo, hi = smoothed(events[~above]), smoothed(events[above])
        if hi <= lo:
            continue
        brier = float(np.mean((events-np.where(above, hi, lo))**2))
        if brier < best["brier"]-1e-12:
            best = {"threshold": threshold, "low": lo, "high": hi, "brier": brier}
    return best
