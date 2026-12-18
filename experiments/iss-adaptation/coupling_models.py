"""Stationary Gaussian dynamics and observers with different prior information."""
from itertools import permutations
from math import log, sqrt
from typing import NamedTuple

import numpy as np


class Model(NamedTuple):
    a: np.ndarray
    q: np.ndarray
    s: np.ndarray


def stationary(a, q):
    a, q = np.asarray(a, float), np.asarray(q, float)
    if a.ndim != 2 or a.shape[0] != a.shape[1] or q.shape != a.shape:
        raise ValueError("Require two equal square matrices")
    if not np.allclose(q, q.T) or np.linalg.eigvalsh(q).min() <= 0:
        raise ValueError("Covariance must be positive definite")
    if max(abs(np.linalg.eigvals(a))) >= 1:
        raise ValueError("Dynamics must be stable")
    s = np.linalg.solve(np.eye(a.size)-np.kron(a, a), q.ravel()).reshape(a.shape)
    return Model(a, q, (s+s.T)/2)


def standardize(model):
    a, q, s = model
    sd = np.sqrt(s.diagonal())
    return Model(a*sd[None, :]/sd[:, None], q/np.outer(sd, sd), s/np.outer(sd, sd))


def pair(a, b, c):
    return standardize(stationary([[a, 0.], [c, b]], np.eye(2)))


def reverse(model):
    a, _, s = model
    r = np.linalg.solve(s, a@s).T
    return Model(r, s-r@s@r.T, s)


def subsample(model, stride):
    if not isinstance(stride, int) or stride < 1:
        raise ValueError("Require a positive integer stride")
    a, _, s = model
    h = np.linalg.matrix_power(a, stride)
    return Model(h, s-h@s@h.T, s)


def cycle(weights):
    # Edge j leads from j to j+1 around the ring.
    a = np.roll(np.diag(np.asarray(weights, float)), 1, axis=0)
    return stationary(a, np.eye(len(a))-a@a.T)


def network():
    return standardize(stationary([[.15, 0., 0.], [.7, .45, 0.], [-.5, .6, .75]], np.eye(3)))


def tc(q):
    """Gaussian total correlation, scalar or batch, in nats."""
    d = np.diagonal(q, axis1=-2, axis2=-1)
    sign, logdet = np.linalg.slogdet(q)
    if (sign <= 0).any() or (d <= 0).any():
        raise ValueError("Residual covariance must be positive definite")
    return .5*(np.log(d).sum(axis=-1)-logdet)


def population(model):
    """The input model can have correlated innovations, e.g. after subsampling."""
    a, q, s = model
    r = reverse(model)
    extra = (r.a-a)@s@(r.a-a).T
    d = .5*(np.trace(np.linalg.solve(q, r.q+extra))-len(a))
    f, b = tc(q), tc(r.q)
    return {"D": float(d), "tc_fwd": float(f), "tc_rev": float(b), "gap": float(b-f)}


def triangle(a, b, c):
    """Closed forms in units of innovation standard deviations."""
    if abs(a) >= 1 or abs(b) >= 1:
        raise ValueError("Require stationary retentions")
    d = c*c/(1-a*b)
    mismatch = a-b*(1+d)
    off = -c*mismatch/(1-a*b+d)
    delta = (1-a*a)*mismatch/(1-a*a+d*(1+a*b))
    return {"D": d, "precision_offdiag": off, "gap": .5*log(1+off*off), "lag1_delta": delta}


def film_cov(model, n, centered=True):
    """Exact channel-major covariance, optionally after projecting out both levels."""
    a, _, s = model
    lag = [np.linalg.matrix_power(a, k)@s for k in range(n)]
    c = np.block([[lag[i-j] if i >= j else lag[j-i].T for j in range(n)] for i in range(n)])
    order = np.arange(len(a)*n).reshape(n, len(a)).T.ravel()
    c = c[np.ix_(order, order)]
    if not centered:
        return c
    h = np.kron(np.eye(len(a)), np.eye(n)-np.ones((n, n))/n)
    return h@c@h


def distance(model, n, centered=True):
    """Zero iff reversal equals some relabeling. Magnitude is not a probability."""
    c = film_cov(model, n, centered)
    ids = np.arange(len(c)).reshape(len(model.a), n)
    rev = ids[:, ::-1].ravel()
    back = c[np.ix_(rev, rev)]
    return float(min(np.linalg.norm(back-c[np.ix_(idx, idx)]) for idx in
                     (ids[list(p)].ravel() for p in permutations(range(len(ids))))))


class Moments(NamedTuple):
    n: int
    start: np.ndarray
    end: np.ndarray
    xx: np.ndarray
    yy: np.ndarray
    yx: np.ndarray

    def flipped(self):
        return Moments(self.n, self.end, self.start, self.yy, self.xx, self.yx.swapaxes(-1, -2))

    def relabel(self, index):
        """One fixed permutation or one permutation for each film."""
        i = np.broadcast_to(np.array(index), self.start.shape)
        batch = np.arange(len(i))
        return Moments(self.n, self.start[batch[:, None], i], self.end[batch[:, None], i],
                       *(v[batch[:, None, None], i[:, :, None], i[:, None, :]]
                         for v in (self.xx, self.yy, self.yx)))

    def playback(self, label):
        if label.shape != (len(self.start),) or not np.isin(label, (-1, 1)).all():
            raise ValueError("Require one direction label per film")
        return Moments(self.n, *(np.where((label < 0).reshape((-1,)+(1,)*(f.ndim-1)), b, f)
                                 for f, b in zip(self[1:], self.flipped()[1:])))


def moments(z):
    """One film per row, then time, then channel. No time labels or baseline."""
    z = np.asarray(z, float)
    if z.ndim != 3 or z.shape[1] < 2 or not np.isfinite(z).all():
        raise ValueError("Require finite films with at least two frames")
    v = z-z.mean(axis=1, keepdims=True)
    x, y = v[:, :-1], v[:, 1:]
    return Moments(v.shape[1], v[:, 0], v[:, -1], x.transpose(0, 2, 1)@x,
                   y.transpose(0, 2, 1)@y, y.transpose(0, 2, 1)@x)


def residual(m):
    """Regress the new state on all old components and an intercept."""
    n, start, end, xx, yy, yx = m
    if n < 2*start.shape[1]+2:
        raise ValueError("Insufficient residual degrees of freedom")
    # The sums over the predictors and responses are -end and -start.
    def correction(u, v):
        return u[:, :, None]*v[:, None, :]/(n-1)
    xx = xx-correction(end, end)
    yy = yy-correction(start, start)
    yx = yx-correction(start, end)
    q = yy-yx@np.linalg.solve(xx, yx.transpose(0, 2, 1))
    return (q+q.transpose(0, 2, 1))/(2*(n-1))


def independent(m):
    """Larger score favors the supplied direction. No model or role is passed."""
    return tc(residual(m.flipped()))-tc(residual(m))


def logweight(m, model):
    """Projected Gaussian log density up to a common orientation-invariant constant."""
    a, q, s = model
    n, start, end, xx, yy, yx = m
    w, v = np.linalg.inv(q), np.linalg.inv(s)
    u = np.eye(len(a))-a
    h = start@v+(end@a.T-start)@w@u
    precision = v+(n-1)*u.T@w@u
    # Minimize the joint quadratic form over a common offset vector.
    energy = ((start@v)*start).sum(axis=1)-((h@np.linalg.inv(precision))*h).sum(axis=1)
    return -.5*(energy+np.sum(w*yy+(a.T@w@a)*xx-2*(w@a)*yx, axis=(1, 2)))


def likelihoods(m, model):
    """Return scores for known roles and for a uniform prior over all roles."""
    f, b = [], []
    for p in permutations(range(len(model.a))):
        y = m.relabel(p)
        f.append(logweight(y, model))
        b.append(logweight(y.flipped(), model))
    return f[0]-b[0], np.logaddexp.reduce(f, axis=0)-np.logaddexp.reduce(b, axis=0)


def accuracy(score, labels, tol=1e-10):
    margin = np.asarray(score)*labels
    if margin.ndim != 1 or not np.isfinite(margin).all():
        raise ValueError("Require finite one-dimensional scores")
    tied = abs(margin) <= tol
    credit = (margin > tol)+.5*tied
    return {"accuracy": float(credit.mean()), "ties": int(tied.sum()),
            "se": float(credit.std(ddof=1)/sqrt(len(credit)))}
