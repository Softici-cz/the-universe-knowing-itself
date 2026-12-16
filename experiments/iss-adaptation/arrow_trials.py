"""Fixed-seed simulations. Each independent clip is shown once in a random direction."""
import json
from math import sqrt

import numpy as np

from arrow_models import (ceiling, contrast_precision, contrast_score, full_score,
                          lag_probability, lag_score, matched, matched_probability,
                          relaxation, slowing, sparse_marginal, tracking_parameters,
                          weak_optimum)

SEED = 20261216
TRIALS = 100000
RETENTION = (0., .1, .25, .5, .75, .9, .98)


def orient(a, label):
    return np.where(label[:, None] > 0, a, a[:, ::-1])


def accuracy(score, label, expected=None):
    if score.shape != label.shape or not np.isfinite(score).all():
        raise ValueError("Check orientation scores")
    margin = label*score
    decision = (margin > 1e-12)+.5*(abs(margin) <= 1e-12)
    out = {"estimate": float(decision.mean()), "se": float(decision.std(ddof=1)/sqrt(len(label)))}
    if expected is not None:
        out["exact"] = float(expected)
        se = sqrt(expected*(1-expected)/len(label))
        out["error_in_se"] = (out["estimate"]-expected)/se if se else None
    return out


def likelihood(score, label, kl):
    evidence = score*label
    out = accuracy(score, label)
    out.update(kl=float(kl), kl_estimate=float(evidence.mean()),
               kl_se=float(evidence.std(ddof=1)/sqrt(len(label))),
               accuracy_upper=ceiling(kl))
    return out


def transient(rng, n, r, signal, delay, frames=3, law="normal"):
    label = rng.choice([-1., 1.], n)
    sign = rng.choice([-1., 1.], (n, 1))
    noise = (rng.standard_normal((n, frames)) if law == "normal" else
             rng.laplace(scale=1/sqrt(2), size=(n, frames)))
    offset = rng.uniform(-20, 20, size=(n, 1))
    y = orient(offset+signal*sign*r**(delay+np.arange(frames))+noise, label)
    score = slowing(y) if frames == 3 else matched(y, r)
    exact = matched_probability(r, signal, frames, delay) if law == "normal" else None
    return {"r": r, "signal": signal, "delay": delay, "frames": frames, "law": law,
            **accuracy(score, label, exact)}


def linear_control(rng, n, times, speed):
    label = rng.choice([-1., 1.], n)
    slope = rng.choice([-speed, speed], (n, 1))
    y = orient(slope*np.array(times)+rng.standard_normal((n, len(times))), label)
    score = abs(y[:, 1]-y[:, 0])-abs(y[:, -1]-y[:, -2])
    return {"times": times, "speed": speed, **accuracy(score, label)}


def track(rng, n, r, gain, sigma, frames, stride=1, sparse=None):
    """Simulate all hidden intermediate steps, then keep every stride-th sample."""
    rho, beta, noise = tracking_parameters(r, gain, sigma, stride)
    ticks = 1+(frames-1)*stride
    raw_beta = gain*(1-r)
    b = np.empty((n, ticks))
    marginal = None
    if sparse is None:
        x = rng.standard_normal((n, ticks))
        b[:, 0] = rng.standard_normal(n)*np.sqrt((raw_beta**2+sigma**2)/(1-r*r))
    else:
        if r != 0 or stride != 1:
            raise ValueError("Sparse counterexample uses zero retention and unit stride")
        choices = rng.choice([-1., 0., 1.], (n, ticks+1), p=[sparse/2, 1-sparse, sparse/2])
        inputs = choices/sqrt(sparse)
        b[:, 0] = gain*inputs[:, 0]+sigma*rng.standard_normal(n)
        x = inputs[:, 1:]
        marginal = sparse_marginal(sparse, gain, sigma)
    for t in range(ticks-1):
        b[:, t+1] = r*b[:, t]+raw_beta*x[:, t]+sigma*rng.standard_normal(n)

    label = rng.choice([-1., 1.], n)
    x, b = [orient(v[:, ::stride], label) for v in (x, b)]
    score = full_score(x, b, rho, beta, noise, marginal)
    kl = (frames-1)*(beta/noise)**2
    out = {"r": r, "gain": gain, "sigma": sigma, "frames": frames, "stride": stride,
           "effective": [rho, beta, noise], "full": likelihood(score, label, kl)}
    if sparse is not None:
        out["pulse_probability"] = sparse
        out["rare_upper"] = 1-.5*(1-sparse)**(frames+1)
        return out
    # Give the contrast-based rules unknown, unrelated shifts on both channels.
    x += rng.uniform(-20, 20, size=(n, 1))
    b += rng.uniform(-20, 20, size=(n, 1))
    q, dkl = contrast_precision(frames, rho, beta, noise)
    out["contrasts"] = likelihood(contrast_score(x, b, q), label, max(0., dkl))
    if frames == 3:
        out["sign"] = accuracy(lag_score(x, b), label, lag_probability(rho, beta, noise))
        out["response_only"] = accuracy(slowing(b), label, .5)
    return out


def experiment(n=TRIALS):
    streams = [np.random.default_rng(s) for s in np.random.SeedSequence(SEED).spawn(7)]
    basic = [transient(streams[0], n, r, a, k)
             for k in (0, 1, 3) for a in (0., 1., 4., 10.) for r in RETENTION]
    more = [transient(streams[1], n, r, 4., 0, frames)
            for frames in (2, 5, 9) for r in (.25, .5, .9)]
    laplace = [transient(streams[2], n, r, 4., 0, law="laplace") for r in RETENTION]
    controls = [linear_control(streams[3], n, t, v) for v in (.5, 2.) for t in
                ([0, 1, 2], [0, 1, 3], [0, 2, 3], [0, 1, 2, 3], [0, 1, 2.2, 4.6])]
    fixed = [track(streams[4], n, r, 2., 1., 3) for r in RETENTION]
    same = [track(streams[5], n, r, 1/(1-r), 1., 3) for r in RETENTION]
    stride = [track(streams[6], n, .5, 2., 1., frames, skip)
              for frames in (2, 3, 5, 9) for skip in (1, 2, 4)]
    reversible = track(streams[6], n, .75, 0., 1., 3)
    rare = [track(streams[6], n, 0., 1., 1., 3, sparse=p) for p in (.1, .01, .001)]
    peaks = {}
    for delay in (1, 3):
        grid = np.linspace(0., 1., 10001)
        peaks[str(delay)] = {"weak_limit": weak_optimum(delay)}
        for a in (1., 4., 10.):
            p = [relaxation(r, a, delay) for r in grid]
            peaks[str(delay)][str(a)] = {"r": float(grid[np.argmax(p)]), "accuracy": max(p)}
    return {"seed": SEED, "clips_per_setting": n, "transient": basic, "longer": more,
            "laplace": laplace, "linear": controls, "peaks": peaks,
            "fixed_gain": fixed, "same_kl": same, "sampling": stride,
            "reversible": reversible, "sparse": rare}


if __name__ == "__main__":
    print(json.dumps(experiment(), indent=2, allow_nan=False))
