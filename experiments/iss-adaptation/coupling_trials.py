"""Hide time, channel roles and levels. Compare observers on the same films."""
import json
from itertools import permutations
from math import sqrt

import numpy as np

from coupling_models import (accuracy, cycle, distance, likelihoods, logweight, moments,
                             network, pair, population, residual, reverse, subsample, tc)

SEED, CLIPS, BATCH = 182601, 6000, 500
LENGTHS = (16, 64, 256, 1024)
DRIVERS = (.1, .35, .5, .6, .7, .85, .95)
STRIDES = (1, 2, 4)
RINGS = ((.25, .55, .85), (.25, .55, .55), (.55, .55, .55))


def improvements(model):
    a, q, s = model
    v = s.diagonal()
    alone = v-(a@s).diagonal()**2/v
    return .5*np.log(alone/q.diagonal())


def profile(model):
    f, b = [improvements(v) for v in (model, reverse(model))]
    return {**population(model), "improvement_fwd": f.tolist(), "improvement_rev": b.tolist(),
            "min_gap": float(b.min()-f.min())}


def estimated_min(m, q):
    n, start, end, xx, yy, yx = m
    x = xx.diagonal(axis1=-2, axis2=-1)-end**2/(n-1)
    y = yy.diagonal(axis1=-2, axis2=-1)-start**2/(n-1)
    cross = yx.diagonal(axis1=-2, axis2=-1)-start*end/(n-1)
    restricted = (y-cross**2/x)/(n-1)
    return .5*np.log(restricted/q.diagonal(axis1=-2, axis2=-1)).min(axis=1)


def scores(m):
    """Both fitted rules are blind to all model parameters, channel order and playback."""
    back = m.flipped()
    f, b = residual(m), residual(back)
    return {"independent": tc(b)-tc(f), "autonomous": estimated_min(back, b)-estimated_min(m, f)}


def simulate(rng, model, n, size):
    a, q, s = model
    # Draw once for all ticks and update the array in time-major order.
    z = rng.standard_normal((n, size, len(a)))
    z[0] = z[0]@np.linalg.cholesky(s).T
    z[1:] = z[1:]@np.linalg.cholesky(q).T
    for j in range(1, n):
        z[j] += z[j-1]@a.T
    z += rng.uniform(-20, 20, size=(1, size, len(a)))
    return z.transpose(1, 0, 2)


def trial(rng, model, count=CLIPS, mix=False):
    """Nested lengths share the same trajectories. Different batches are independent."""
    k = len(model.a)
    perms = np.array(list(permutations(range(k))))
    raw = {n: {} for n in LENGTHS}
    for lo in range(0, count, BATCH):
        size = min(BATCH, count-lo)
        z = simulate(rng, model, max(LENGTHS), size)
        order = perms[rng.integers(len(perms), size=size)]
        label = rng.choice([-1, 1], size)
        reflection = rng.choice([-1, 1], size) if mix else np.ones(size, int)
        for n in LENGTHS:
            # At stationarity reversing the generator sample draws the reflected dynamics.
            known = moments(z[:, :n]).playback(label*reflection)
            hidden = known.relabel(order)
            _, blind = likelihoods(hidden, model)
            if mix:
                # The equal mixture with the reflected law is its own reverse.
                # Explicitly average the log weights in each orientation.
                f = np.logaddexp.reduce([logweight(hidden.relabel(p), model) for p in perms], axis=0)
                b = np.logaddexp.reduce([logweight(hidden.flipped().relabel(p), model) for p in perms], axis=0)
                vals = {"mixture": np.logaddexp(f, b)-np.logaddexp(b, f), "fixed_template": blind}
            else:
                vals = {"known": logweight(known, model)-logweight(known.flipped(), model),
                        "hidden": blind}
            vals.update(scores(hidden))
            for key, v in vals.items():
                raw[n].setdefault(key, []).append(label*v)
    result = {}
    for n, items in raw.items():
        margin = {k: np.concatenate(v) for k, v in items.items()}
        result[str(n)] = {k: accuracy(v, np.ones(count)) for k, v in margin.items()}
        # Paired error of the difference on shared trials, including ties.
        votes = [np.where(abs(margin[k]) <= 1e-10, 0., np.sign(margin[k]))
                 for k in ("autonomous", "independent")]
        diff = .5*(votes[0]-votes[1])
        result[str(n)]["auto_minus_independent"] = {"difference": float(diff.mean()),
                                                   "se": float(diff.std(ddof=1)/sqrt(count))}
    return result


def study():
    rng = np.random.default_rng(SEED)
    series = []
    b = .3
    for a in DRIVERS:
        c = sqrt(1-a*b)
        m = pair(a, b, c)
        entry = {"a": a, "b": b, "c": c, "population_by_stride": {}, "trials_by_stride": {}}
        for stride in range(1, 9):
            current = subsample(m, stride)
            entry["population_by_stride"][str(stride)] = profile(current)
            if stride in STRIDES:
                entry["trials_by_stride"][str(stride)] = trial(rng, current)
        series.append(entry)
    others = {}
    for name, m in [("network", network()), ("white_driver", pair(0., .3, 1.)),
                    ("opposite", pair(-.3, .3, 1.)), ("opposite_stride2", subsample(pair(-.3, .3, 1.), 2)),
                    ("uncoupled", pair(.6, .3, 0.))]+[(f"ring{i}", cycle(w)) for i, w in enumerate(RINGS)]:
        others[name] = {"A": m.a.tolist(), "Q": m.q.tolist(), "population": profile(m),
                        "distance_n5": distance(m, 5), "trials": trial(rng, m)}
    return {"seed": SEED, "clips_per_setting": CLIPS, "frames": LENGTHS, "pairs": series,
            "others": others, "mixed_ring": trial(rng, cycle(RINGS[0]), mix=True)}


if __name__ == "__main__":
    print(json.dumps(study(), allow_nan=False, separators=(",", ":")))
