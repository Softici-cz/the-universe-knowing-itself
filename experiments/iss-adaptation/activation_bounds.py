"""Exploratory numerical error bounds for the three nominal ISS RNA forecasts.

Bound the best possible error between scan points using the closed-form
two-column fit. This calculation assumes fixed input scores and times.
"""
import numpy as np

from compare_responses import ISS_DAYS
from delayed import FAST, PENALTY, SCALES, crossing, fast_scale, predict


class Interval:
    """Array-valued interval arithmetic with outward rounding for basic operations."""
    def __init__(self, lo, hi=None):
        self.lo = np.asarray(lo, dtype=float)
        self.hi = self.lo if hi is None else np.asarray(hi, dtype=float)

    @classmethod
    def outer(cls, lo, hi):
        return cls(np.nextafter(lo, -np.inf), np.nextafter(hi, np.inf))

    def __add__(self, b):
        return self.outer(self.lo+b.lo, self.hi+b.hi)

    def __sub__(self, b):
        return self.outer(self.lo-b.hi, self.hi-b.lo)

    def __mul__(self, b):
        ends = np.array([self.lo*b.lo, self.lo*b.hi, self.hi*b.lo, self.hi*b.hi])
        return self.outer(ends.min(axis=0), ends.max(axis=0))

    def __truediv__(self, b):
        if (b.lo <= 0).any():
            raise ValueError("A positive denominator is required")
        return self * self.outer(1./b.hi, 1./b.lo)

    def error_floor(self, target):
        delta = self - Interval(target)
        return np.maximum(0., np.maximum(delta.lo, -delta.hi))


def error_bounds(y, times, fast, left, right, slack=1e-10):
    """Lower bound on absolute error for each series in each delay interval.

    Input shapes are series x visits for y, intervals x series for delays.
    Include both axes in case of an unresolved constrained optimum.
    """
    if np.any(left > right) or np.any(left < 0):
        raise ValueError("Unordered or negative delay bounds")
    n = len(times)-1
    ridge = Interval(n*PENALTY)
    a, b, c = ridge, Interval(0.), ridge
    u, v = Interval(0.), Interval(0.)
    for j, t in enumerate(times):
        fast_value = -np.expm1(-t/fast)
        x = Interval(fast_value-slack, fast_value+slack)
        # A later onset lowers the basis everywhere. Pad for rounding of
        # crossing times and exponential evaluation at the two endpoints.
        z = Interval(-np.expm1(-np.maximum(0., t-right)/SCALES[1])-slack,
                     -np.expm1(-np.maximum(0., t-left)/SCALES[1])+slack)
        if j < n:
            value = Interval(y[:, j])
            a, b, c = a+x*x, b+x*z, c+z*z
            u, v = u+x*value, v+z*value

    det = a*c-b*b
    # Cauchy-Schwarz gives det >= a * n * penalty even for a wide box.
    det = Interval(np.maximum(det.lo, (a*ridge).lo), det.hi)
    p, q = c*u-b*v, a*v-b*u
    signs = p*q
    full = (x*p+z*q)/det
    one, two = x*u/a, z*v/c
    gain = (u*u/a)-(v*v/c)
    target = y[:, -1]
    result = np.minimum.reduce([
        np.where(signs.lo <= 0, full.error_floor(target), np.inf),
        np.where((signs.hi >= 0) & (gain.hi >= 0), one.error_floor(target), np.inf),
        np.where((signs.hi >= 0) & (gain.lo <= 0), two.error_floor(target), np.inf)])
    if not np.isfinite(result).all():
        raise ValueError("No feasible face in an interval")
    return result


def onset_boxes(train, t, fast, rule, bins):
    """Cover continuously varying delay, response fraction or observed level."""
    m = len(train)
    if rule in ("clock", "fraction"):
        # The variable for fraction is -log(1-q). All later starts have
        # zero estimated slow amplitude once the last training day is reached.
        rates = fast if rule == "fraction" else np.ones(m)
        edges = np.linspace(0, t[-1]/rates.min(), bins+1)
        d = np.minimum(t[-1], edges[:, None]*rates)
        return d[:-1], d[1:]
    if rule != "level":
        raise ValueError(rule)
    # On a half-open interval (h0, h1] containing no observed magnitude
    # in its interior, the first qualifying sample stays fixed. The signed
    # linear crossing time is affine there. Recover its right limit at h0.
    h = np.unique(np.r_[np.linspace(0, abs(train).max(), bins+1), abs(train).ravel()])
    data = np.tile(train, (len(h)-1, 1))

    def at(level):
        d = crossing(data, t, np.repeat(level, m))
        return np.minimum(t[-1], d.reshape(-1, m))

    right = at(h[1:])
    mid = (h[1:]+h[:-1])/2
    if np.any((mid <= h[:-1]) | (mid >= h[1:])):
        raise ValueError("Insufficient floating-point resolution at a level boundary")
    left = 2*at(mid)-right
    if np.any(left < -1e-10) or np.any(left > right+1e-10):
        raise ValueError("Check interpolation on the level intervals")
    # Include h = 0 and h above all observations as two more cases.
    edges = np.array([np.zeros(m), np.full(m, t[-1])])
    return np.vstack([np.clip(left, 0, right), edges]), np.vstack([right, edges])


def rna_bounds(y, variable, bins=24000):
    fast = fast_scale(y[:, :-1], ISS_DAYS[:-1], variable)
    out = {}
    for rule in ("clock", "fraction", "level"):
        left, right = onset_boxes(y[:, :-1], ISS_DAYS[:-1], fast, rule, bins)
        bounds = error_bounds(y, ISS_DAYS, fast, left, right)
        out[rule] = {"intervals": len(left), "shared_MAE_floor": float(bounds.mean(axis=1).min())}
        if rule == "clock":
            out["separate_delay_MAE_floor"] = float(bounds.min(axis=0).mean())
            # Deliberately use the outcomes for an optimistic descriptive limit.
            days = np.vstack([left, right[-1:]])
            f, _ = predict(np.tile(y[:, :-1], (len(days), 1)), ISS_DAYS[:-1], ISS_DAYS[-1],
                           np.tile(fast, len(days)), [days.ravel()])
            e = abs(f.reshape(days.shape)-y[:, -1])
            out["separate_delay_oracle_grid_MAE"] = float(e.min(axis=0).mean())
            out["separate_delay_oracle_grid_days"] = days[e.argmin(axis=0), np.arange(len(y))].tolist()
    return out


def leverage_peak(times, fast, penalty):
    """Delay giving maximum correction on the unconstrained two-term face.

    Only the final training visit is after onset. This is a property of the
    observation design conditional on scales, independent of response values.
    """
    t = np.asarray(times, dtype=float)
    if len(t) < 3 or (np.diff(t) <= 0).any() or fast <= 0 or penalty <= 0:
        raise ValueError("Check times, fast scale and penalty")
    x = -np.expm1(-t/fast)
    slow = SCALES[1]
    r = (len(t)-1)*penalty
    a = x[:-1] @ x[:-1]+r
    e = np.exp(-(t[-1]-t[-2])/slow)
    k = 1-e
    b = e-x[-2]*x[-1]/a
    v = 1-x[-2]**2/a
    w = (b*r+np.sqrt((b*r)**2 + k*k*v*r))/(k*v)
    w = min(w, -np.expm1(-(t[-2]-t[-3])/slow))
    return float(t[-2]+slow*np.log1p(-w))


def design_sensitivity():
    """Shift the assumed last training visit and penalty without using any RNA."""
    return {str(tau): {str(lam): {str(day): leverage_peak([5, 30, day, 120], tau, lam)
                                  for day in (46, 60, 74)}
                       for lam in (.001, .01, .1)} for tau in FAST}
