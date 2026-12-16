"""Heat memory experiments. Exact Markov calculations, independent simulations and controls."""
from fractions import Fraction as F
from itertools import product
from math import exp, log, sqrt
from pathlib import Path

import numpy as np

from double_dot import generator, stationary
from heat_memory import FAST, SMALL, WEAK, deterministic, line, minimum, require, solve


def close(x, y, tol=2e-10):
    np.testing.assert_allclose(x, y, rtol=tol, atol=tol)


def operators(rule):
    rows, start, labels = rule
    n = len(rows)
    ops = np.zeros((2, n+labels, n+labels))
    for k in range(2):
        for i, pair in enumerate(rows):
            for dest, weight in pair[k]:
                ops[k,i,dest] += float(weight)
        ops[k,n:,n:] = np.eye(labels)
    init = np.zeros(n)
    init[start] = 1/len(start)
    close(ops.sum(axis=2), 1)
    return init, ops


def law(rule, p, repeat=1):
    """Allow a block of identical inputs. The observer still updates every tick."""
    init, ops = operators(rule)
    m = len(init)
    minus, plus = (np.linalg.matrix_power(k, repeat) for k in ops)
    t = (1-p)*minus+p*plus
    transient = t[:m,:m]
    visits = np.linalg.solve((np.eye(m)-transient).T, init)
    result = visits @ t[:m,m:]
    close(result.sum(), 1)
    return result, visits.sum(), transient


def quantile(rule, p, level=.95):
    init, _ = operators(rule)
    _,_,t = law(rule,p)
    def reached(n):
        return (init @ np.linalg.matrix_power(t,n)).sum() <= 1-level
    lo, hi = 0,1
    while not reached(hi):
        lo, hi = hi, 2*hi
    while hi-lo>1:
        mid = (lo+hi)//2
        if reached(mid):
            hi = mid
        else:
            lo = mid
    return hi


def monte_carlo(config, p, trials, rng):
    """Step an ensemble of counters without a matrix power or per-trial history.

    Draw the numbers in each branch from binomial laws. This implements the
    counters directly using independent signs and independent gates. For long
    tails the count of active observers declines to zero without a timeout.
    """
    m,c,e,t = config
    c,e,t = map(float,(c,e,t))
    h = m//2
    active = np.zeros(m, dtype=np.int64)
    if m%2:
        active[h] = trials
    else:
        active[h] = rng.binomial(trials,.5)
        active[h-1] = trials-active[h]
    answers = np.zeros(3, dtype=np.int64)
    duration = 0
    while active.any():
        duration += int(active.sum())
        new = np.zeros(m, dtype=np.int64)
        up = rng.binomial(active,p)
        down = active-up
        # Treat both sides together by reflecting one array.
        for side, outward, inward, result in [(new,up,down,2),(new[::-1],down[::-1],up[::-1],0)]:
            k = m-h
            emitted = rng.binomial(int(outward[-1]),e)
            answers[result] += emitted
            side[-1] += outward[-1]-emitted
            moving = rng.binomial(outward[k:-1],c)
            side[k+1:] += moving
            side[k:-1] += outward[k:-1]-moving
            side[k-1:-1] += inward[k:]
            if not m%2:
                stop = rng.binomial(int(inward[k]),t)
                side[k-1] -= stop
                answers[1] += stop
            else:
                stop = rng.binomial(int(outward[h]),t)
                side[h+1] += outward[h]-stop
                answers[1] += stop
        active = new
    require(answers.sum()==trials, "lost outcomes")
    return answers/trials, duration/trials


def simulation():
    # The long-state machine is also checked with sampled runs. To keep this
    # script fast, jump over blocks of 256 inputs while retaining absorption.
    rng = np.random.default_rng(20261216)
    n = 100_000
    print(f"Simulated independent runs, {n:,} per cell, seed 20261216.")
    print("line  p        exact       observed       SE      mean inputs     95th pct")
    for config in (SMALL,FAST,WEAK):
        rule = line(*config)
        for i, p in enumerate([F(1,3),F(1,2),F(2,3)] if config==WEAK else [F(1,4),F(1,2),F(3,4)]):
            target = solve(rule,p)
            prob, mean, _ = law(rule,float(p))
            close(np.r_[prob,mean],np.array(target,dtype=float))
            se = sqrt(prob[i]*(1-prob[i])/n)
            if config == SMALL:
                init, (minus,plus) = operators(rule)
                step = (1-float(p))*minus+float(p)*plus
                block = np.linalg.matrix_power(step,256)
                block = np.maximum(0,block)
                cdf = (block/block.sum(1,keepdims=True)).cumsum(1)
                cdf[:,-1] = 1.
                # A draw from a row CDF using one uniform per run and block.
                current = rng.choice(len(init), size=n, p=init)
                totals = np.zeros(3, dtype=int)
                while len(current):
                    u = rng.random(len(current))
                    current = (u[:,None] > cdf[current]).sum(axis=1)
                    done = current>=len(init)
                    totals += np.bincount(current[done]-len(init), minlength=3)
                    current = current[~done]
                observed = totals/n
            else:
                observed, duration = monte_carlo(config,float(p),n,rng)
                require(abs(duration-mean)<.025*mean, "mean duration")
            require(abs(observed[i]-prob[i]) < 6*se, "success probability")
            print(f"{config[0]:4} {str(p):>4}   {prob[i]:.8f}  {observed[i]:.8f}  {se:.6f}"
                  f"  {mean:13.3f} {quantile(rule,float(p)):10}")
    print("Small uses 256-step absorbing blocks. Fast and weak update at each input.")


def exact_control():
    """Enumerate all acyclic input assignments for a deterministic binary rule."""
    rows,start,_ = deterministic(False)
    m = len(rows)
    coeff = np.zeros((2,m+1),dtype=np.int64)
    for bits in product([0,1],repeat=m):
        dest = [rows[i][bit][0][0] for i,bit in enumerate(bits)]
        roots = []
        for i in range(m):
            j=i
            for _ in range(m):
                if j>=m:
                    break
                j=dest[j]
            if j<m:
                break
            roots.append(j-m)
        if len(roots)==m:
            coeff[roots[start[0]],sum(bits)] += 1
    for p in (F(1,4),F(1,2),F(3,4)):
        x=p/(1-p)
        weights=[sum(int(a)*x**j for j,a in enumerate(c)) for c in coeff]
        require([v/sum(weights) for v in weights]==solve(deterministic(False),p)[:-1], "forest")
    print("All 2048 assignments of the 11-state deterministic working rule checked.")


def physical_contacts():
    """A second simulation from independent occupations, including null transfers.

    Simulate individual runs of the deterministic three-output machine.
    Randomizing which physical side is the warm source must not matter if the
    label travels with the sensor. Forgetting the side destroys the drift.
    """
    rng = np.random.default_rng(130125)
    rows, start, labels = deterministic(True)
    dest = np.array([[b[0][0] for b in pair] for pair in rows])
    n, m = 100_000, len(rows)
    print(f"Raw swap simulation, {n:,} records per cell, seed 130125. Deterministic 29-state rule.")
    print("condition    plus share  P(-)      P(0)      P(+)     contacts   transfers")
    for mode in ("tracked", "equal", "scrambled", "reversed"):
        current = np.full(n,start[0])
        total, events, forward = 0,0,0
        counts = np.zeros(labels,dtype=int)
        while current.size:
            size = current.size
            total += size
            # 'a' and 'b' label the two preparations before assigning physical sides.
            a = rng.random(size) < (.2 if mode=="equal" else 3/7)
            b = rng.random(size) < .2
            left_is_a = rng.integers(2,size=size,dtype=np.int8).astype(bool)
            left = np.where(left_is_a,a,b)
            right = np.where(left_is_a,b,a)
            transfer = left != right
            bit = left[transfer] if mode=="scrambled" else left[transfer]==left_is_a[transfer]
            if mode=="reversed":
                bit = ~bit
            forward += int(bit.sum())
            events += len(bit)
            current[transfer] = dest[current[transfer],bit.astype(int)]
            done = current>=m
            counts += np.bincount(current[done]-m,minlength=labels)
            current = current[~done]
        p = {"tracked":.75,"equal":.5,"scrambled":.5,"reversed":.25}[mode]
        frequency = .32 if mode=="equal" else 16/35
        expected, mean, _ = law(deterministic(True),p)
        observed = counts/n
        require(np.all(abs(observed-expected)<=6*np.sqrt(expected*(1-expected)/n)+5/n),mode)
        require(abs(forward/events-p)<.002, "comparison probability")
        require(abs(events/n-mean) < .02*mean and abs(total/n-mean/frequency)<.02*mean/frequency,mode)
        print(f"{mode:10}  {forward/events:.6f}    "+"  ".join(f"{z:.6f}" for z in observed)
              +f"  {total/n:9.3f}  {events/n:9.3f}")


def variable_heat():
    # Test the randomised reduction of a bounded, variable heat to a sign.
    # B=1. The transfer is +1 w.p. 0.6 and -1/4 w.p. 0.4, so E[X]=0.5.
    rng = np.random.default_rng(20261218)
    n = 1_000_000
    x = np.where(rng.random(n)<.6, 1., -.25)
    u = rng.random(n)
    print("Variable heat. 1,000,000 draws, seed 20261218.")
    for values, target in [(x,.75),(-x,.25)]:
        plus = np.mean(u<(1+values)/2)
        require(abs(plus-target)<.003, "bounded randomisation")
        print(f"  mean {values.mean():+.6f}  positive share {np.mean(values>0):.6f}  "
              f"randomised plus share {plus:.6f}")
    for p in [.6,.75]:
        outcomes,_,_ = law(line(*FAST),p)
        print(f"  effective p {p:.2f}   P(positive verdict) {outcomes[2]:.8f}")


def stress():
    test=line(*FAST)
    print("Fast four-bit rule. A fair input repeated in blocks.")
    for length in (1,2,5,10):
        outcomes,_,_ = law(test,.5,length)
        print(f"  length {length:2d}   false direction {1-outcomes[1]:.8f}")
    print("True p = 0.75. Independent read error, effective p, success.")
    for error in (0.,.01,.05,.1,.25):
        p = error+(1-2*error)*.75
        outcomes,_,_ = law(test,p)
        print(f"  {error:5.2f}   {p:.4f}    {outcomes[2]:.8f}")


def minimum_log(a):
    # Evaluate the strict condition after division by exp(m*a).
    for m in range(1,10000):
        if 19*exp(-m*a)+361*(exp(-(m//2)*a)+exp(-((m+1)//2)*a)) < 1:
            return m
    raise ArithmeticError("extend the search range")


def resolution():
    """Find the infimum p_* of a solvable three-way test for each bit budget."""
    print("Randomised rules. Strict bias threshold by bit budget.")
    print("bits  live    log odds     p floor")
    for bits in range(3,10):
        m = 2**bits - 3
        lo,hi = 0.,4.
        for _ in range(60):
            a = (lo+hi)/2
            if 19*exp(-m*a) + 361*(exp(-(m//2)*a)+exp(-((m+1)//2)*a)) < 1:
                hi = a
            else:
                lo = a
        require(minimum_log(hi+1e-8)<=m<minimum_log(hi-1e-8), "resolution")
        print(f"{bits:4d}  {m:4d}    {hi:.6f}    {1/(1+exp(-hi)):.6f}")


def data():
    print("Pal et al., arXiv:1811.07291 Fig. 4(e). Conditional calculations, no raw runs.")
    print(" T1/nK  log ratio       p    m bits    P4(+)    P5(+)   mean4   mean5")
    for temp,slope in [(22.53,21.57),(29.84,15.57),(63.90,7.01)]:
        a = .1*slope  # magnitude of the fitted slope in inverse kHz times 1 kHz
        p = 1/(1+exp(-a))
        m = minimum_log(a)
        require(m==minimum(F(str(exp(a)))), "minimum check")
        four,f,_=law(line(*FAST),p)
        five,g,_=law(line(*WEAK),p)
        print(f"{temp:6.2f}  {a:.3f}     {p:.6f} {m:3d}  {(m+2).bit_length()}   "
              f"{four[2]:.6f} {five[2]:.6f}  {f:7.2f} {g:7.2f}")
    print("Singh et al., Table I. Three-jump return via 01 then 10 vs reverse.")
    print(" V/uV   log odds     p      m bits    Hz       P4(+)   mean4 events  seconds")
    for row in np.loadtxt(Path(__file__).with_name("singh-rates.csv"),delimiter=",",skiprows=1):
        q = generator(row[1:13])
        pi = stationary(q)
        jump = q/(-np.diag(q)[:,None])
        np.fill_diagonal(jump,0.)
        close(jump.sum(1),1)
        f = jump[0,1]*jump[1,2]*jump[2,0]
        b = jump[0,2]*jump[2,1]*jump[1,0]
        hz = pi[0]*(-q[0,0])*(f+b)
        if row[0]<0:
            f,b = b,f
        p = f/(f+b)
        a = log(f/b)
        close(a,row[13],.005)
        m = minimum_log(a)
        four,n,_ = law(line(*FAST),p)
        print(f"{int(row[0]):4d}   {a:.6f}  {p:.6f} {m:4}  {(m+2).bit_length()}   {hz:.5f}  "
              f"{four[2]:.6f}  {n:10.3f}  {n/hz:8.2f}")


if __name__ == "__main__":
    exact_control()
    simulation()
    physical_contacts()
    variable_heat()
    stress()
    resolution()
    data()
