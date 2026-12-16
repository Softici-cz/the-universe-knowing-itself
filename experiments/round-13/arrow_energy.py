"""Note 26. Entropy in independent trials and isothermal reset of the verdict.

The reset experiment simulates ideal level quenches and complete thermalisation.
Joules refer only to the specified degenerate register and temperature.
"""
from fractions import Fraction
from itertools import product
from math import log, log2, sqrt

import numpy as np
from scipy.special import rel_entr

from arrow_capacity import PRICE
from heat_memory import FAST, line, require, solve

KB = 1.380649e-23
TEMP = 300.
EPS = .05
RULE = line(*FAST)


def h(p):
    """Entropy in nats, along the last axis."""
    return -np.sum(np.asarray(p)*np.log(p), axis=-1)


def classifier():
    laws = np.array([solve(RULE, Fraction(i, 4)) for i in [1, 2, 3]], dtype=float)
    prob = laws[:, :3]
    prior = np.full(3, 1/3)
    y = prior @ prob
    hy, cond = h(y)/log(2), prior @ h(prob)/log(2)
    fano = log2(3)-h([EPS, 1-EPS])/log(2)-EPS
    # Extreme rows of the confusion simplex with at least 1-epsilon diagonal mass.
    vertices = []
    for dest in product(range(3), repeat=3):
        m = (1-EPS)*np.eye(3)+EPS*np.eye(3)[list(dest)]
        vertices.append(h(prior @ m)/log(2))
    min_bits = h([(1+2*EPS)/3, (1-EPS)/3, (1-EPS)/3])/log(2)
    np.testing.assert_allclose(min(vertices), min_bits)
    require(min_bits <= hy and hy-cond >= fano, "information floors")
    print("FAST channel. Rows and columns reverse, neutral, forward.")
    for row in prob:
        print(" ".join(f"{p:.10f}" for p in row))
    print("Uniform input, verdict probabilities", " ".join(f"{p:.10f}" for p in y))
    print(f"H(Y)={hy:.9f}, H(Y|label)={cond:.9f}, I={hy-cond:.9f}, Fano={fano:.9f} bits")
    print(f"Blind perfect reset, 27 vertices, entropy floor={min_bits:.9f} bits")
    print(f"FAST ideal reset at {TEMP:.0f} K, W/kBT={h(y):.9f}, W={KB*TEMP*h(y):.9e} J")
    return prob, y


def source():
    lower = 4*log(2)*PRICE
    steps = float(solve(RULE, Fraction(3, 4))[-1])
    print(f"IID source, max directional mean entropy / kB >= {lower:.9f} under physical hypotheses.")
    print(f"3:1 signs, full measurement, FAST mean={steps*log(3)/2:.6f} kB per directional run.")
    rng = np.random.default_rng(26503)
    ratios = []
    for _ in range(500):
        p = rng.dirichlet(np.ones(20))
        q = p[::-1]
        js = rel_entr(p, (p+q)/2).sum()
        ratios.append(rel_entr(p, q).sum()/js)
    require(min(ratios) >= 4, "symmetric divergence")
    print(f"500 finite reversal pairs, seed 26503, minimum D/JS in like units={min(ratios):.6f}")


def sample(prob, n, rng):
    cuts = np.cumsum(prob, axis=-1)[..., :2]
    u = rng.random(n)
    return (u >= cuts[..., 0]).astype(int)+(u >= cuts[..., 1])


def protocol(confusion, y, target, levels, n, rng):
    # Energy in kBT units. At both ends all energies are zero.
    path = np.linspace(np.sqrt(y), np.sqrt(target), levels+1)**2
    path /= path.sum(axis=1, keepdims=True)
    energy = -np.log(path)
    penalty = rel_entr(path[:-1], path[1:]).sum()
    ideal = h(y)-h(target)
    exact = (y @ energy[0] + np.sum(path[:-1]*np.diff(energy, axis=0))
             - target @ energy[-1])
    np.testing.assert_allclose(exact, ideal+penalty, atol=1e-13)
    # Sample actual FAST verdicts via their absorption law under a uniform label.
    state = sample(confusion[rng.integers(3, size=n)], n, rng)
    work = energy[0, state].copy()
    heat_out = np.zeros(n)
    for k in range(1, levels+1):
        work += energy[k, state]-energy[k-1, state]
        new = sample(path[k], n, rng)
        heat_out += energy[k, state]-energy[k, new]
        state = new
    work -= energy[-1, state]
    np.testing.assert_allclose(work, heat_out, atol=1e-12)
    residual = np.mean(state != 0)
    se = work.std(ddof=1)/sqrt(n)
    require(abs(work.mean()-exact) < 6*se, "mean work")
    require(abs(residual-(1-target[0])) < 6*sqrt(target[0]*(1-target[0])/n), "residual")
    return exact, work.mean(), se, residual, penalty


def reset(confusion, y):
    target = np.array([.999, .0005, .0005])
    n = 100_000
    rng = np.random.default_rng(26504)
    print(f"Reset to {target}, {n} paths per row, seed 26504.")
    print(f"Quasistatic imperfect reset W/kBT={h(y)-h(target):.9f}.")
    print("stages   exact_W   MC_W     MC_SE    residual   excess_KL")
    previous = np.inf
    for levels in (1, 4, 16, 64, 256, 1024):
        row = protocol(confusion, y, target, levels, n, rng)
        require(0 < row[-1] < previous, "decreasing excess for this grid")
        previous = row[-1]
        print(f"{levels:4d}   "+"  ".join(f"{x:.6f}" for x in row))
    print("Jun, Gavrilov and Bechhoefer, Table I. Binary check only, work / kBT.")
    for name, measured, theory in [("full", .71, log(2)), ("none", .05, 0.)]:
        print(f"{name:4} measured {measured:.2f} +/- 0.03, theory {theory:.6f},"
              f" difference / 0.03 = {(measured-theory)/.03:.3f}")


if __name__ == "__main__":
    channel, verdict = classifier()
    source()
    reset(channel, verdict)
