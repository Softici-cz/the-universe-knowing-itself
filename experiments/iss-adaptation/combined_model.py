"""Combine current magnitude, backward speed and an exponentially weighted integral."""
from dataclasses import dataclass
from types import SimpleNamespace

import numpy as np

from delayed import check
from exposure import Path
from exposure_checks import fading

TAUS = (.5, 1., 2., 5., 10., 20., 40., 80., 160., np.inf)
PENALTY = .05
BASE = ("null", "M", "V", "H", "MV", "MH", "VH")
MODELS = (*BASE, "MVH", "MVR", "MWH")
ENDPOINTS = ("return", "size")


def signals(y, t, taus=TAUS):
    """Only visits through the forecast origin enter the predictors.

    H is the full fading integral. O comes from before the penultimate visit
    and R from the last interval alone. V is absolute speed of signed D.
    W is the signed rate of change of its magnitude.
    """
    y, t = check(y, t)
    delta = t[-1]-t[-2]
    m, previous = abs(y[:, -1]), abs(y[:, -2])
    path = Path(y, t)
    # Path represents each inter-visit segment by exactly two linear pieces,
    # including a zero-width second piece if the segment has no sign change.
    prior = SimpleNamespace(width=path.width[:, :-2], low=path.low[:, :-2],
                            high=path.high[:, :-2], total=path.cumulative[:, -3])
    h = np.column_stack([fading(path, tau) for tau in taus])
    older = np.column_stack([np.exp(-delta/tau)*fading(prior, tau) for tau in taus])
    return {"M": m, "V": abs(y[:, -1]-y[:, -2])/delta, "W": (m-previous)/delta,
            "H": h, "O": older, "R": h-older, "mean2": .5*(m+previous),
            "gap": np.full(len(m), delta)}


def samples(y, days, targets):
    """Stack complete chronological forecasts with labels attached after features."""
    y, days = np.asarray(y, float), np.asarray(days, float)
    if (y.ndim != 2 or days.shape != (y.shape[1],) or not np.isfinite(days).all()
            or np.any(np.diff(days) <= 0) or not len(targets)
            or np.any(np.diff(targets) <= 0) or min(targets) < 2 or max(targets) >= len(days)):
        raise ValueError("Check series, ordered dates and target indices")
    batches = []
    for i in targets:
        row = signals(y[:, :i], days[:i])
        size = abs(y[:, i])
        if not np.isfinite(size).all():
            raise ValueError("Every target must be available")
        row.update(size=size, day=np.full(len(y), days[i]), series=np.arange(len(y)))
        row["return"] = (size < row["M"]).astype(float)
        batches.append(row)
    return {k: np.concatenate([r[k] for r in batches]) for k in batches[0]}


def subset(data, mask):
    return {k: v[mask] for k, v in data.items()}


def matrix(data, name, index=None):
    if name == "null":
        return np.empty((len(data["M"]), 0))
    return np.column_stack([data[k][:, index] if k in "HR" else data[k] for k in name])


def sigmoid(z):
    return np.exp(-np.logaddexp(0., -z))


def estimate(x, y, endpoint, penalty):
    """Fit standardized slopes and a free intercept. Logistic uses damped Newton."""
    if (endpoint not in ENDPOINTS or penalty <= 0 or not np.isfinite(penalty)
            or not len(y) or x.ndim != 2 or y.shape != (len(x),)
            or not np.isfinite(x).all() or not np.isfinite(y).all()):
        raise ValueError("Check endpoint, finite inputs and positive penalty")
    center = x.mean(axis=0)
    scale = x.std(axis=0)
    scale[np.ptp(x, axis=0) == 0] = 1.
    z = np.column_stack([np.ones(len(y)), (x-center)/scale])
    ridge = np.r_[0., np.full(x.shape[1], penalty)]
    if endpoint == "size":
        w = np.linalg.solve(z.T @ z/len(y)+np.diag(ridge), z.T @ y/len(y))
        return center, scale, w
    if not np.isin(y, [0., 1.]).all() or not 0 < y.mean() < 1:
        raise ValueError("The training fold must contain both binary outcomes")
    w = np.zeros(z.shape[1])
    w[0] = np.log(y.mean()/(1-y.mean()))

    def loss(b):
        a = z @ b
        return float(np.mean(np.logaddexp(0., a)-a*y)+.5*ridge @ (b*b))

    for _ in range(60):
        p = sigmoid(z @ w)
        grad = z.T @ (p-y)/len(y)+ridge*w
        if abs(grad).max() < 1e-10:
            return center, scale, w
        hessian = (z.T*(p*(1-p))) @ z/len(y)+np.diag(ridge)
        step = np.linalg.solve(hessian, grad)
        length = 1.
        old = loss(w)
        while loss(w-length*step) > old-1e-4*length*(grad @ step)+1e-15:
            length *= .5
            if length < 1e-12:
                raise ArithmeticError("Line search failed")
        w -= length*step
    raise ArithmeticError("Logistic fit did not converge")


@dataclass
class Fit:
    name: str
    endpoint: str
    index: int | None
    center: np.ndarray
    scale: np.ndarray
    weights: np.ndarray
    profile: list

    def predict(self, data, truncate=False, single_tau=False):
        name = self.name.replace("H", "R") if truncate else self.name
        x = matrix(data, name, 0 if single_tau else self.index)
        z = self.weights[0]+((x-self.center)/self.scale) @ self.weights[1:]
        return sigmoid(z) if self.endpoint == "return" else np.maximum(0., z)

    def summary(self):
        raw = self.weights[1:]/self.scale
        tau = TAUS[self.index] if self.index is not None else None
        return {"tau_days": "infinite" if tau == np.inf else tau,
                "terms": [] if self.name == "null" else list(self.name),
                "mean": self.center.tolist(), "sd_divisor": self.scale.tolist(),
                "standard_intercept": float(self.weights[0]),
                "standard_slopes": self.weights[1:].tolist(),
                "raw_intercept": float(self.weights[0]-self.center @ raw),
                "raw_slopes": raw.tolist(), "forward_losses": self.profile}


def errors(endpoint, prediction, target):
    return (prediction-target)**2 if endpoint == "return" else abs(prediction-target)


def fit(cal, name, endpoint, penalty=PENALTY):
    """Select memory on forward splits within calibration, then refit once."""
    if name not in MODELS:
        raise ValueError(name)
    days = np.unique(cal["day"])
    if len(days) < 2:
        raise ValueError("At least two calibration target dates required")
    choices = range(len(TAUS)) if "H" in name or "R" in name else [None]
    profile = []
    y = cal[endpoint]
    for index in choices:
        x = matrix(cal, name, index)
        scores = []
        for day in days[1:]:
            before = cal["day"] < day
            at = cal["day"] == day
            center, scale, w = estimate(x[before], y[before], endpoint, penalty)
            z = w[0]+((x[at]-center)/scale) @ w[1:]
            pred = sigmoid(z) if endpoint == "return" else np.maximum(0., z)
            scores.extend(errors(endpoint, pred, y[at]))
        profile.append(float(np.mean(scores)))
    pick = next(i for i, v in enumerate(profile) if v <= min(profile)+1e-12)
    index = choices[pick]
    center, scale, w = estimate(matrix(cal, name, index), y, endpoint, penalty)
    return Fit(name, endpoint, index, center, scale, w, profile)
