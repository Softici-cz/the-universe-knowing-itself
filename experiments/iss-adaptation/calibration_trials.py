"""Matched information rates for an active module hidden among neutral modules."""
import json
from math import exp, log, sqrt

import numpy as np

SEED, CLIPS, BATCH = 180614, 5000, 100
STEPS = (8, 16, 32, 64, 96)
COUNTS = (1, 4, 16, 64, 256)


def walk_rate(p):
    return p*log(2*p)+(1-p)*log(2*(1-p))


D = walk_rate(.75)
MOVE = D/walk_rate(.9)
RHO = sqrt(1-exp(-2*D))
VAR = .75*.25*log(3)**2
LAZY_VAR = MOVE*(.9*log(1.8)**2+.1*log(.2)**2)-D**2


def walk(rng, n, direction, m, lazy=False):
    """The first module is active. The decoder only receives symmetric sums."""
    p = .9 if lazy else .75
    prob = np.full((len(direction), m), .5)
    prob[:, 0] = np.where(direction > 0, p, 1-p)
    moves = rng.binomial(n, MOVE, prob.shape) if lazy else n
    k = rng.binomial(moves, prob)
    a, b = log(2*p), log(2*(1-p))
    return k*a+(moves-k)*b, k*b+(moves-k)*a


def gaussian_logs(x, y, rho=RHO):
    """Log likelihood relative to independent white noise in each direction."""
    def weight(a, b):
        cross = (a*b).sum(axis=-1)
        energy = (a*a+b*b).sum(axis=-1)
        return (-.5*a.shape[-1]*log(1-rho*rho)
                +(rho*cross-.5*rho*rho*energy)/(1-rho*rho))
    return weight(x[..., :-1], y[..., 1:]), weight(y[..., :-1], x[..., 1:])


def gaussian(rng, n, direction, m):
    x, y = rng.standard_normal((2, len(direction), m, n+1))
    y[:, 0, 1:] = RHO*x[:, 0, :-1]+sqrt(1-RHO**2)*y[:, 0, 1:]
    # Reversing this stationary pair has exactly the law of exchanging its two channels.
    neg = direction < 0
    x[neg, 0], y[neg, 0] = y[neg, 0], x[neg, 0]
    return gaussian_logs(x, y)


def rotating_logs(n, first, last, gaps):
    """Integrate over the unreported ends of each hit sequence under the neutral law."""
    def likelihood(p):
        z = p/(1-p)
        def boundary(length):
            positive = np.maximum(1, length)
            return np.where(length > 0, z*(1+(positive-1)*z)/positive, 1.)
        factor = np.where(first < 0, (2+n*z)/(2+n), boundary(first)*boundary(n-last))
        return n*log(2*(1-p))+3*gaps*log(z)+np.log(factor)
    return likelihood(.25), likelihood(.75)


def rotating(rng, n, direction, m):
    prob = np.full((len(direction), m), .5)
    prob[:, 0] = np.where(direction > 0, .25, .75)
    site = rng.integers(3, size=prob.shape, dtype=np.int16)
    first = np.where(site == 0, 0, -1).astype(np.int16)
    last = first.copy()
    gaps = np.zeros_like(first)
    for t in range(1, n+1):
        site += (rng.random(prob.shape) < prob)
        site %= 3
        hit = site == 0
        gaps += hit & (last >= 0) & (last < t-1)
        first = np.where(hit & (first < 0), t, first)
        last = np.where(hit, t, last)
    return rotating_logs(n, first, last, gaps)


def margins(f, b, counts):
    """Each column uses one active and m-1 neutral channels. No active index is scored."""
    result = []
    for m in counts:
        # A common scale preserves the sign. Leave the neutral evidence in the sum.
        scale = np.maximum(f[:, :m].max(axis=1), b[:, :m].max(axis=1))[:, None]
        wf, wb = np.exp(f[:, :m]-scale), np.exp(b[:, :m]-scale)
        result.append((wf-wb).sum(axis=1)/(wf+wb).sum(axis=1))
    return np.column_stack(result)


def simulate(rng, name, n, count=CLIPS):
    counts = COUNTS+(1024, 4096) if name == "walk" else COUNTS
    fn = {"walk": walk, "intermittent": walk, "copy": gaussian, "rotating": rotating}[name]
    kwargs = {"lazy": True} if name == "intermittent" else {}
    values, active = [], []
    for lo in range(0, count, BATCH):
        k = min(BATCH, count-lo)
        # Uniform playback and an independent uniform drive sign sent as the role bit.
        label = rng.choice([-1, 1], k)
        clue = rng.choice([-1, 1], k)
        sign = label*clue
        f, b = fn(rng, n, sign, max(counts), **kwargs)
        active.append(np.where(sign > 0, f[:, 0], b[:, 0]))
        values.append(label[:, None]*clue[:, None]*margins(f, b, counts))
    logs = np.concatenate(active)
    scores = np.vstack(values)
    out = {}
    for m, v in zip(counts, scores.T):
        tied = abs(v) < 1e-12
        outcome = np.where(tied, .5, (v > 0).astype(float))
        bayes = .5+.5*abs(v)
        out[m] = {"direct": float(outcome.mean()), "direct_se": float(outcome.std(ddof=1)/sqrt(count)),
                  "ties": int(tied.sum()), "posterior": float(bayes.mean()),
                  "posterior_se": float(bayes.std(ddof=1)/sqrt(count))}
    return {"results": out, "active_rate": float(logs.mean()/n),
            "active_rate_se": float(logs.std(ddof=1)/sqrt(count)/n),
            "active_variance_per_step": float(logs.var(ddof=1)/n)}


def study():
    names = ("walk", "intermittent", "copy", "rotating")
    seeds = np.random.SeedSequence(SEED).spawn(len(names))
    data = {}
    for name, seed in zip(names, seeds):
        rng = np.random.default_rng(seed)
        data[name] = {n: simulate(rng, name, n) for n in STEPS}
    return {"seed": SEED, "clips_per_setting": CLIPS, "D": D, "steps_per_bit": log(2)/D,
            "walk_variance": VAR, "intermittent_move_probability": MOVE,
            "intermittent_variance": LAZY_VAR, "copy_rho": RHO, "copy_variance": RHO**2,
            "data": data}


if __name__ == "__main__":
    print(json.dumps(study(), indent=2, allow_nan=False))
