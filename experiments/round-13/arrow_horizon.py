"""Note 26. Distinguishability from all remaining events in a finite patch.

Three possible mark laws on a common Poisson clock. All functions use the
expected remaining event count, never an externally chosen number of events.
"""
from math import asin, exp, log, log1p, sqrt

import numpy as np
from scipy.integrate import quad
from scipy.linalg import expm
from scipy.optimize import brentq, linprog
from scipy.sparse import eye, hstack, vstack
from scipy.stats import binom, poisson, skellam

from arrow_capacity import PRICE, phi
from arrow_correlations import chain, joint
from heat_memory import FAST, deterministic, line, require
from memory_trials import operators

TAIL = 1e-13
V = .5
TARGET = .95


def binary(nu, v):
    if nu == 0:
        return .5
    k = skellam(nu*(1+v)/2, nu*(1-v)/2)
    return k.sf(0)+.5*k.pmf(0)


def cells(nu, v):
    """Fold the two mirror outcomes. k is the majority count out of n."""
    top = int(poisson.isf(TAIL, nu))
    require(poisson.sf(top, nu) < 1.01*TAIL, "tail error")
    n, minority = np.tril_indices(top+1)
    keep = minority <= n//2
    n = n[keep]
    k = n-minority[keep]
    w = poisson.pmf(n, nu)*np.where(2*k == n, 1, 2)
    c = w*binom.pmf(k, n, .5)
    d = .5*w*binom.pmf(k, n, (1+v)/2)
    score = k*log1p(v)+(n-k)*log1p(-v)
    np.testing.assert_allclose(c.sum(), 1, atol=1e-12, rtol=0)
    np.testing.assert_allclose(d.sum(), binary(nu, v), atol=1e-12, rtol=0)
    return c, d, score


def oracle(nu, v, verify=False):
    """Maximise worst-class success. At one boundary cell use a random choice."""
    c, d, score = cells(nu, v)
    order = np.argsort(-score)
    mass = c.sum()
    cost = (c+d)[order].cumsum()
    j = int(np.searchsorted(cost, mass))
    previous = cost[j-1] if j else 0.
    boundary = order[j]
    alpha = (mass-previous)/(c[boundary]+d[boundary])
    decided = order[:j]
    result = d[decided].sum()+alpha*d[boundary]
    neutral = mass-c[decided].sum()-alpha*c[boundary]
    np.testing.assert_allclose(result, neutral, atol=3e-12, rtol=0)
    if verify:
        # Independent LP on unfolded count pairs. All three labels permitted
        # at every outcome, without imposing symmetry or a majority rule.
        top = int(poisson.isf(TAIL, nu))
        n, k = np.tril_indices(top+1)
        w = poisson.pmf(n, nu)
        laws = [w*binom.pmf(k, n, p) for p in ((1-v)/2, .5, (1+v)/2)]
        # Eliminate neutral as 1 - forward - reverse.
        m = len(n)
        unit = eye(m)
        zero = np.zeros(m)
        rows = np.array([np.r_[-laws[0], zero, 1.], np.r_[laws[1], laws[1], 1.],
                         np.r_[zero, -laws[2], 1.]])
        a = vstack([hstack([unit, unit, zero[:, None]]), rows])
        opt = linprog(np.r_[zero, zero, -1.], A_ub=a, b_ub=np.r_[np.ones(m), 0., mass, 0.],
                      bounds=(0, 1), method="highs", options={"primal_feasibility_tolerance": 1e-10,
                                                           "dual_feasibility_tolerance": 1e-10})
        require(opt.success, "three-action LP")
        np.testing.assert_allclose(result, -opt.fun, atol=2e-8, rtol=0)
    return result, score[boundary], alpha


def online(nu, rule):
    """Minimum probability of stopping with the right verdict, pending counts as failure."""
    start, gates = operators(rule)
    initial = np.r_[start, 0., 0., 0.]
    outcomes = []
    for i, p in enumerate((.25, .5, .75)):
        step = (1-p)*gates[0]+p*gates[1]
        distribution = initial @ expm(nu*(step-np.eye(len(initial))))
        np.testing.assert_allclose(distribution.sum(), 1, atol=1e-10, rtol=0)
        outcomes.append(distribution[len(start)+i])
    return min(outcomes)


def threshold(f, hi):
    return brentq(lambda x: f(x)-TARGET, .01, hi, xtol=2e-9)


def benchmarks():
    print("Future count with a common clock, maximin three-way test and binary test.")
    print("v      binary95   three95   KL_floor3    overlap_floor2")
    for v in (.25, .5, .75):
        n2 = threshold(lambda x: binary(x, v), 50)
        n3 = threshold(lambda x: oracle(x, v)[0], 350)
        floor = PRICE/phi(v)
        overlap = -log(1-(2*TARGET-1)**2)/(2*(1-sqrt(1-v*v)))
        require(n2 >= overlap and n3 >= floor and n3 > n2, "necessary counts")
        print(f"{v:.2f}  {n2:10.6f} {n3:10.6f} {floor:10.6f} {overlap:12.6f}")
        if v == V:
            critical = n3
    fast, det = line(*FAST), deterministic(True)
    four = threshold(lambda x: online(x, fast), 50_000)
    five = threshold(lambda x: online(x, det), 50_000)
    print(f"v=0.5. FAST threshold={four:.6f}, deterministic threshold={five:.6f}.")
    print("nu      binary    oracle    FAST4    deterministic5")
    for nu in (.1, 1., 5., 10., 25., 50., 100., 250., 500., 1000., 3000., 10000.):
        # Leave scores blank beyond the enumerated grid.
        reference = "      -         -  "
        if nu <= 500:
            score = oracle(nu, V, verify=nu in (1, 10, 50))[0]
            reference = f"{binary(nu, V):.7f} {score:.7f}"
        print(f"{nu:7.1f} {reference}  {online(nu,fast):.7f} {online(nu,det):.7f}")
    print("Unfolded three-action LP checked at nu=1,10,50. Count tail below 1.01e-13.")
    # Convert only a ratio of thresholds. No present rate or forecast assumed.
    h = 67.4*sqrt(1-.315)*1000/3.085677581491367e22  # s^-1, flat LCDM example
    horizon_gyr = 1/h/(365.25*86400*1e9)
    print(f"Example H^-1={horizon_gyr:.5f} Gyr with H=H0 sqrt(1-Omega_m).")
    for name, count in (("FAST", four), ("deterministic", five)):
        gap = log(count/critical)/3
        print(f"Gap from {name} to offline threshold with a^-3 dilution: {gap:.6f} e-folds,"
              f" {gap*horizon_gyr:.3f} Gyr at example H.")
    return critical


def monte_carlo(critical):
    rng = np.random.default_rng(26505)
    size = 100_000
    print(f"Poisson counts then binomial signs, {size} paths per class per row, seed 26505.")
    print("nu        model      MC_reverse  MC_neutral  MC_forward  SE")
    for nu in (1., 10., critical, 100.):
        expected, score, alpha = oracle(nu, V)
        se = sqrt(expected*(1-expected)/size)
        rates = []
        for label in (-1, 0, 1):
            n = rng.poisson(nu, size)
            k = rng.binomial(n, (1+label*V)/2)
            majority = np.maximum(k, n-k)
            s = majority*log1p(V)+(n-majority)*log1p(-V)
            choose = (s > score+1e-11) | ((abs(s-score) <= 1e-11) & (rng.random(size) < alpha))
            direction = np.sign(2*k-n)
            tie = direction == 0
            direction[tie] = rng.choice([-1, 1], size=tie.sum())
            success = np.mean(np.where(choose, direction, 0) == label)
            require(abs(success-expected) < 6*se, "oracle Monte Carlo")
            rates.append(success)
        print(f"{nu:9.5f} {expected:.7f}   "+"   ".join(f"{r:.7f}" for r in rates)+f"  {se:.7f}")


def finite_correlated():
    """Poisson event count independent of a stationary Markov chain of marks."""
    print("Stationary correlated marks. Six bits including the sampler, pending = failure.")
    print("q      necessary_KL    sampled_95      q^2 sampled_95     worst_success")
    for q in (1., .5, .2, .1, .05):
        # If all refresh flags are supplied, only the first mark and
        # subsequent refreshes have label-dependent probability.
        lower = brentq(lambda nu: (q*nu-(1-q)*np.expm1(-nu))*phi(V)-PRICE, 0, 100/q)
        laws = []
        for p in (.25, .5, .75):
            start, transient, exits = joint(*chain(p, 1-q))
            m = len(start)
            generator = np.zeros((m+3, m+3))
            generator[:m, :m] = transient-np.eye(m)
            generator[:m, m:] = exits
            np.testing.assert_allclose(generator.sum(axis=1), 0, atol=1e-14)
            laws.append((np.r_[start, 0., 0., 0.], generator))

        def accuracy(nu):
            scores = []
            for i, (start, generator) in enumerate(laws):
                dist = start @ expm(nu*generator)
                np.testing.assert_allclose(dist.sum(), 1, atol=2e-8, rtol=0)
                scores.append(dist[i-3])
            return min(scores)

        needed = threshold(accuracy, 50_000/q**2)
        require(needed > lower and accuracy(.9999*needed) < TARGET < accuracy(1.0001*needed),
                "correlated threshold")
        print(f"{q:.2f}    {lower:10.4f}    {needed:12.2f}      {q*q*needed:10.2f}        {accuracy(needed):.8f}")


def infinite_counts():
    # Dimensionless rate 1 and contrast v(s)=V/(1+s) for s>=0.
    def density(s):
        x = (V/(1+s))**2
        return x/(1+sqrt(1-x))
    a = quad(density, 0, np.inf, epsabs=1e-13)[0]
    np.testing.assert_allclose(a, sqrt(1-V*V)-1+V*asin(V), atol=1e-12)
    ceiling = (1+sqrt(1-exp(-2*a)))/2
    print(f"Infinite event count, decaying contrast. A={a:.9f}, binary accuracy <= {ceiling:.9f}.")
    print(f"Empty-record necessary nu: binary {log(10):.6f}, three labels {log(2/(3*.05)):.6f}.")


if __name__ == "__main__":
    cutoff = benchmarks()
    monte_carlo(cutoff)
    finite_correlated()
    infinite_counts()
