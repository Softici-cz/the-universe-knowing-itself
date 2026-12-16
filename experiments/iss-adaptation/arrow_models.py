"""Exact orientation rules. Frame coordinates are even under time reversal."""
from math import asin, erf, expm1, log1p, pi, sqrt

import numpy as np


def domain(r):
    if not 0 <= r <= 1:
        raise ValueError("Retention must be between zero and one")


def triple(y):
    a = np.asarray(y, float)
    if a.ndim != 2 or a.shape[1] != 3 or not np.isfinite(a).all():
        raise ValueError("Require rows of three finite measurements")
    return a.T


def slowing(y):
    a, b, c = triple(y)
    return abs(a-b)-abs(b-c)


def relaxation(r, signal, delay=0):
    """Three frames. Signal is the signed departure/noise before the delay."""
    domain(r)
    if delay < 0 or not np.isfinite([signal, delay]).all():
        raise ValueError("Check signal and delay")
    a = abs(signal)*r**delay
    return .5+.5*erf(a*(1-r*r)/2)*erf(a*(1-r)**2/sqrt(12))


def shape(r, frames):
    domain(r)
    if type(frames) is not int or frames < 2:
        raise ValueError("Need at least two frames")
    v = np.power(float(r), np.arange(frames))
    return v-v.mean()


def matched(y, r):
    """Compare two signed-amplitude fits after eliminating the unknown offset."""
    a = np.asarray(y, float)
    if a.ndim != 2 or not np.isfinite(a).all():
        raise ValueError("Check clips")
    u = shape(r, a.shape[1])
    centered = a-a.mean(axis=1, keepdims=True)
    return (centered @ (u+u[::-1]))*(centered @ (u-u[::-1]))


def matched_probability(r, signal, frames, delay=0):
    if delay < 0 or not np.isfinite([signal, delay]).all():
        raise ValueError("Check signal and delay")
    u = shape(r, frames)
    a = abs(signal)*r**delay/(2*sqrt(2))
    return .5+.5*erf(a*np.linalg.norm(u+u[::-1]))*erf(a*np.linalg.norm(u-u[::-1]))


def weak_optimum(delay):
    if delay < 0 or not np.isfinite(delay):
        raise ValueError("Nonnegative finite delay required")
    return 2*delay/(sqrt(1+4*delay*(delay+2))+1)


def tracking_parameters(r, gain, sigma, stride=1):
    """Stationary tracker subsampled once every stride elementary steps.

    Returns the retained fraction, innovation coupling and residual noise SD.
    The input at the start of each observed interval remains visible.
    """
    if (not 0 <= r < 1 or not 0 < sigma < np.inf or not np.isfinite(gain)
            or type(stride) is not int or stride < 1):
        raise ValueError("Invalid tracking or sampling parameters")
    b = (1-r)*gain
    if stride == 1:
        return r, b, sigma
    accumulated = -expm1(2*stride*np.log(r))/(1-r*r) if r else 1.
    seen = b*r**(stride-1)
    return r**stride, seen, sqrt(sigma*sigma*accumulated+b*b*(accumulated-r**(2*stride-2)))


def lag_score(x, b):
    """Three-frame orientation, invariant under separate shifts in both channels."""
    x0, x1, x2 = triple(x)
    b0, _, b2 = triple(b)
    if x0.shape != b0.shape:
        raise ValueError("Use paired clips")
    return (2*x1-x0-x2)*(b2-b0)


def lag_probability(r, beta, noise):
    corr = (2-r)*beta/sqrt(12*(beta*beta+noise*noise))
    return .5+asin(corr)/pi


def stationary_covariance(n, r, beta, noise):
    """Joint covariance in channel-major order, with the initial state integrated out."""
    if not (n >= 2 and 0 <= r < 1 and noise > 0):
        raise ValueError("Check frames, retention and noise")
    offset = np.arange(n)[None, :]-np.arange(n)[:, None]
    cross = np.where(offset > 0, beta*np.power(r, np.maximum(0, offset-1)), 0.)
    memory = (beta*beta+noise*noise)/(1-r*r)*np.power(r, abs(offset))
    return np.block([[np.eye(n), cross], [cross.T, memory]])


def contrast_precision(n, r, beta, noise):
    """The log likelihood ratio on the two channels of first differences."""
    cov = stationary_covariance(n, r, beta, noise)
    d = np.kron(np.eye(2), np.diff(np.eye(n), axis=0))
    c = d @ cov @ d.T
    precision = np.linalg.inv(c)
    rev = np.arange(2*(n-1)).reshape(2, n-1)[:, ::-1].ravel()
    q = .5*(precision[np.ix_(rev, rev)]-precision)
    return q, float(np.trace(q @ c))


def contrast_score(x, b, q):
    v = np.hstack((np.diff(x, axis=1), np.diff(b, axis=1)))
    return np.sum((v @ q)*v, axis=1)


def full_score(x, b, r, beta, noise, log_marginal=None):
    """Both likelihoods include the first state density in the proposed order."""
    if log_marginal is None:
        variance = (beta*beta+noise*noise)/(1-r*r)

        def log_marginal(y):
            return -.5*y*y/variance
    forward = b[:, 1:]-r*b[:, :-1]-beta*x[:, :-1]
    backward = b[:, :-1]-r*b[:, 1:]-beta*x[:, 1:]
    return (log_marginal(b[:, 0])-log_marginal(b[:, -1])
            +.5*((backward**2-forward**2).sum(axis=1))/noise**2)


def sparse_marginal(probability, gain, noise):
    """Stationary log density up to a constant for sparse inputs and zero retention."""
    if not (0 < probability < 1 and noise > 0):
        raise ValueError("Check mixture parameters")
    loc = gain/sqrt(probability)
    mass = np.log(probability/2)

    def density(y):
        a = log1p(-probability)-.5*(y/noise)**2
        b = mass-.5*((y-loc)/noise)**2
        c = mass-.5*((y+loc)/noise)**2
        return np.logaddexp(a, np.logaddexp(b, c))
    return density


def ceiling(kl):
    """Largest accuracy consistent with a given reversal divergence in nats."""
    if not 0 <= kl < np.inf:
        raise ValueError("Require finite nonnegative KL")
    lo, hi = 0., 1.
    for _ in range(60):
        d = (lo+hi)/2
        if d == 1 or d*(log1p(d)-log1p(-d)) >= kl:
            hi = d
        else:
            lo = d
    return (1+hi)/2
