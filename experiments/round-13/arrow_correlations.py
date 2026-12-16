"""Note 26. Finite-state sampling of a single Markov stream and a hidden-state control."""
from bisect import bisect_right
from fractions import Fraction as F
from itertools import product
from math import sqrt
from pathlib import Path
from random import Random

import numpy as np

from arrow_capacity import PRICE, capacity, klbits, phi
from double_dot import generator, stationary
from heat_memory import FAST, line, require, solve
from memory_trials import law, operators

RULE = line(*FAST)
START, GATES = operators(RULE)
M = len(START)


def sampler():
    """States (wait for -, wait for +, test from -, test from +) times live gate state.

    Input at every update is the current observed sign. Once tested, the sign
    is consumed. The next search starts at the next observation.
    """
    live = 4*M
    kernel = np.zeros((2, live, live+3))
    for x, target in product(range(2), repeat=2):
        wait = slice(target*M, (target+1)*M)
        test = slice((target+2)*M, (target+3)*M)
        kernel[x, wait, test if x == target else wait] = np.eye(M)
        step = np.eye(M, M+3) if x == target else GATES[x, :M]
        kernel[x, test, :2*M] = np.tile(step[:, :M]/2, (1, 2))
        kernel[x, test, live:] = step[:, M:]
    np.testing.assert_allclose(kernel.sum(2), 1)
    return np.r_[START/2, START/2, np.zeros(2*M)], kernel


FILTER = sampler()
PLAIN = START, GATES[:, :M, :]


def joint(transition, initial, controller=FILTER, emission=np.eye(2)):
    """Absorb on source x controller. The latent source emits before advancing."""
    start, kernel = controller
    live = len(start)
    a, b = np.einsum("sx,xij->sij", emission, kernel)
    transient = np.block([[transition[i, j]*k[:, :live] for j in range(2)]
                          for i, k in enumerate((a, b))])
    exits = np.vstack([a[:, live:], b[:, live:]])
    return np.kron(initial, start), transient, exits


def evaluate(transition, initial, controller=FILTER, emission=np.eye(2)):
    start, transient, exits = joint(transition, initial, controller, emission)
    visits = np.linalg.solve((np.eye(len(start))-transient).T, start)
    verdict = visits @ exits
    np.testing.assert_allclose(verdict.sum(), 1, atol=2e-8, rtol=0)
    return verdict, visits.sum()


def chain(p, rho):
    pi = np.array([1-p, p])
    t = rho*np.eye(2)+(1-rho)*np.tile(pi, (2, 1))
    require(t.min() >= 0 and t[0, 1]*t[1, 0] > 0, "irreducible transition matrix")
    return t, pi


def trials(p, rho, n, rng):
    """Simulate decisions independently of the joint matrix.

    Only skipped stretches of the opposite sign are jumped over with their
    geometric waiting law. Sample the source transitions and gate coins.
    """
    kernel, _ = chain(p, rho)
    clock = np.zeros(n, dtype=np.int64)
    x = rng.random(n) < p
    state = np.full(n, M//2)
    active = np.arange(n)
    # Each live gate uses at most two destinations. Build the sampling table.
    first = GATES[:, :M, :].argmax(2)
    high = GATES[:, :M, :].max(2)
    second = GATES[:, :M, :].copy()
    np.put_along_axis(second, first[:, :, None], 0, axis=2)
    other = second.argmax(2)
    require(((GATES[:, :M, :] > 0).sum(2) <= 2).all(), "gate arity")
    while len(active):
        goal = rng.integers(2, size=len(active))
        clock[active] += 2
        miss = goal != x
        clock[active[miss]] += rng.geometric(kernel[1-goal[miss], goal[miss]])
        dest = (rng.random(len(active)) < kernel[goal, 1]).astype(int)
        switched = dest != goal
        ids = active[switched]
        pair = dest[switched], state[ids]
        state[ids] = np.where(rng.random(len(ids)) < high[pair], first[pair], other[pair])
        pending = state[active] < M
        active = active[pending]
        x = rng.random(len(active)) < kernel[dest[pending], 1]
    return np.bincount(state-M, minlength=3)/n, clock.mean(), clock.std(ddof=1)/sqrt(n)


def signs():
    print("Stationary binary Markov source. FAST before and after the sampler.")
    print("rho      repeat0    raw_false     sampled_false   sampled_forward   mean0    mean_forward")
    for rho in (-.30, 0, .1, .2, .5, .8, .96, .99):
        t, pi = chain(.5, rho)
        raw = evaluate(t, pi, PLAIN)[0]
        neutral, time0 = evaluate(t, pi)
        forward, time1 = evaluate(*chain(.75, rho))
        reverse, timer = evaluate(*chain(.25, rho))
        q = 1-rho
        np.testing.assert_allclose(time0, (4/q+2/q**2)*law(RULE, .5)[1], rtol=2e-8)
        np.testing.assert_allclose(time1, timer, rtol=2e-8)
        np.testing.assert_allclose(forward, reverse[::-1], atol=2e-8)
        for actual, p in ((neutral, .5), (forward, .75)):
            np.testing.assert_allclose(actual, law(RULE, p)[0], rtol=0, atol=2e-8)
        print(f"{rho:5.2f}    {t[0,0]:.3f}      {1-raw[1]:.8f}    {1-neutral[1]:.8f}"
              f"      {forward[2]:.8f}  {time0:11.2f} {time1:11.2f}")
    # Nonstationary starts and asymmetric rates, including antipersistence.
    rng = np.random.default_rng(26501)
    for a, b in rng.uniform(.04, .99, (80, 2)):
        t = np.array([[1-b, b], [a, 1-a]])
        result = law(RULE, b/(a+b))[0]
        for initial in np.eye(2):
            np.testing.assert_allclose(evaluate(t, initial)[0], result, atol=2e-10, rtol=0)
    print("80 extra rate pairs x both fixed initial states checked. Seed 26501.")
    n = 6000
    print(f"Monte Carlo, {n} per row. Continuing seed 26501.")
    print("rho    p    correct  model     SE        mean     model    mean_SE")
    for rho, p in [(-.30, .25), (.50, .5), (.80, .75), (.80, .5)]:
        prob, mean, mean_se = trials(p, rho, n, rng)
        theory, time = evaluate(*chain(p, rho))
        i = int(4*p-1)
        se = sqrt(theory[i]*(1-theory[i])/n)
        require(abs(prob[i]-theory[i]) < 6*se, "sampled decision")
        require(abs(mean-time) < 6*mean_se, "sampled duration")
        print(f"{rho:5.2f} {p:4.2f}  {prob[i]:.6f} {theory[i]:.6f} {se:.6f}"
              f" {mean:9.2f} {time:9.2f} {mean_se:8.2f}")


def run_kernel(gate, r):
    # Average T^L for a geometric run of symbols, including its first sign.
    return np.linalg.solve(np.eye(len(gate))-(1-r)*gate, r*gate)


def scales():
    # Bound the thinned verdict odds by comparing 26-edge forests against IID.
    worst = min(solve(RULE, F(i+1, 4))[i] for i in range(3))
    odds = worst/(1-worst)*F(8191, 8195)**(2*M)
    require(odds > 19, "uniform thinning")
    print(f"q_min/8192 thinning. Certified floor for the three labels={float(odds/(1+odds)):.9f}.")
    start, kernel = FILTER
    m = len(start)
    gates = np.concatenate((kernel, np.tile(np.eye(m+3)[-3:], (2,1,1))), axis=1)
    print("q       run_TV/q    q^2 mean+    q mean+_thin    q KL_floor   thin_min_success")
    for q in (.2, .1, .05, .02, .01, .005, .002):
        a = np.array([run_kernel(gate, q*r) for gate, r in zip(gates, (.75,.25))])
        b = np.array([run_kernel(gate, q*r) for gate, r in zip(gates, (.25,.75))])
        gap = np.abs(a-b).sum(axis=2).max()/2
        # Independently solve the alternating chain at run boundaries.
        transient = np.zeros((2*m, 2*m))
        transient[:m, m:] = a[0, :m, :m]
        transient[m:, :m] = a[1, :m, :m]
        visits = np.linalg.solve((np.eye(2*m)-transient).T, np.kron([.25,.75], start))
        run_result = visits @ np.vstack(a[:, :m, m:])
        result, mean = evaluate(*chain(.75, 1-q))
        np.testing.assert_allclose(run_result, result, atol=3e-8, rtol=0)
        require(.5+gap*visits.sum() >= .9 and visits.sum() <= 1+q*mean, "run bound")
        row_kl = max(klbits(q*r, q/2) for r in (.25, .75))
        lower = 1+(PRICE-phi(.5))/row_kl
        # At each q the calibrated family takes q_min=q. The universal sampler
        # above never takes q as an input. All means count raw observations.
        s = q/8192
        rho = (1-q)*s/(q+(1-q)*s)
        thinned = [evaluate(*chain(p, rho), PLAIN) for p in (.25, .5, .75)]
        accuracy = min(law_[0][i] for i, law_ in enumerate(thinned))
        duration = thinned[2][1]/s
        require(accuracy >= float(odds/(1+odds)) and min(mean, duration) >= lower,
                "time and accuracy")
        print(f"{q:.3f}    {gap/q:.6f}    {q*q*mean:10.4f}    {q*duration:12.3f}"
              f"    {q*lower:8.4f}    {accuracy:.9f}")


def hidden():
    print("Stationary reversible hidden null vs Markov null with identical pair law.")
    print("flip_rate    lag_one       Markov_false   hidden_false  hidden_mean")
    emission = np.array([[.75, .25], [.25, .75]])
    for flip in (.5, .1, .01, .001, .0001, .00001, .000001):
        t, pi = chain(.5, 1-2*flip)
        rho = .25*(1-2*flip)
        equivalent, _ = chain(.5, rho)
        joint = emission.T @ (pi[:, None]*t) @ emission
        np.testing.assert_allclose(joint, pi[:, None]*equivalent)
        result, mean = evaluate(t, pi, emission=emission)
        baseline = evaluate(equivalent, pi)[0]
        print(f"{flip:.6f}     {rho:.7f}     {1-baseline[1]:.8f}     {1-result[1]:.8f}   {mean:.2f}")
    require(1-result[1] > .94, "slow hidden mode")


def tree(parent, root):
    """Does every vertex reach the root? The root points to itself."""
    for x in range(len(parent)):
        for _ in range(len(parent)-1):
            x = parent[x]
        if x != root:
            return False
    return True


def tree_probabilities(t):
    n = len(t)
    mass = np.zeros(n)
    for root in range(n):
        nodes = [i for i in range(n) if i != root]
        for dest in product(range(n), repeat=n-1):
            parent = list(range(n))
            for i, j in zip(nodes, dest):
                parent[i] = j
            if tree(parent, root):
                mass[root] += np.prod(t[nodes, list(dest)])/n
    return mass


def single_stream(t, count, rng):
    """Read one chain without restarting or choosing its next state."""
    n = len(t)
    cdf = t.cumsum(1)
    cdf[:, -1] = 1
    rows = cdf.tolist()
    current, steps = 0, 0

    def observe():
        nonlocal steps, current
        steps += 1
        current = bisect_right(rows[current], rng.random())
        return current

    def sample_from(source):
        while observe() != source:
            pass
        return observe()

    edges = np.empty((count, 2), dtype=int)
    trials = 0
    for i in range(count):
        while True:
            trials += 1
            root = rng.randrange(n)
            parent = [j if j == root else sample_from(j) for j in range(n)]
            if tree(parent, root):
                edges[i] = root, sample_from(root)
                break
    return edges, steps/count, count/trials


def dot():
    print("Singh Table I, stationary jumps from a single simulated trajectory.")
    n = 40_000
    rng = Random(26502)
    print(f"{n} accepted edges per voltage, seed 26502. Bits = controller alone / with sampler.")
    print("uV    tree_P    MC_tree    V      live bits   P_plus    MC_plus     SE    lag1  jumps/edge")
    for bias, *values in np.loadtxt(Path(__file__).with_name("singh-rates.csv"),
                                   skiprows=1, delimiter=","):
        q = generator(values[:12])
        t = np.eye(4)+q/(-q.diagonal()[:, None])
        pi = stationary(t-np.eye(4))
        roots = tree_probabilities(t)
        np.testing.assert_allclose(roots/roots.sum(), pi, atol=1e-13)
        flux = pi[:, None]*t
        sign = np.sign(flux-flux.T)
        v = (flux*sign).sum()
        m, bits = capacity(v)
        modes = 2*4*(1+1+4+4**2)
        total = (m*modes+2).bit_length()
        edges, jumps, acceptance = single_stream(t, n, rng)
        seq = sign[tuple(edges.T)]
        require((seq != 0).all(), "ties")
        plus = (1+seq.mean())/2
        p = (1+v)/2
        se = sqrt(p*(1-p)/n)
        lag = np.corrcoef(seq[1:], seq[:-1])[0, 1]
        require(abs(plus-p) < 6*se and abs(lag) < 6/sqrt(n), "edge law")
        require(abs(acceptance/roots.sum()-1) < 6/sqrt(n), "tree acceptance")
        print(f"{bias:3.0f}  {roots.sum():.6f}  {acceptance:.6f} {v:.6f} {m:3d}"
              f" {bits}/{total}  {p:.6f}  {plus:.6f}  {se:.6f} {lag:7.4f}  {jumps:6.1f}")


if __name__ == "__main__":
    signs()
    scales()
    hidden()
    dot()
