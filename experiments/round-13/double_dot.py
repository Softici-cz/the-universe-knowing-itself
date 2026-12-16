"""Reanalysis of the rounded experimental rates in Singh et al., PRB 99, 115422 (2019).

CSV columns qAA_BB are counts per second of residence in AA, for AA -> BB.
The last eight entries are independent transcription checks from Tables I and II.
No fitted parameters, no raw trajectories. All logs are natural.
"""
from itertools import product
from pathlib import Path

import numpy as np
from scipy.linalg import expm
from scipy.optimize import linprog

from sampling import bridge_loss, close, kl, questions, rate, stationary, statistics


STATES = ["00", "01", "10", "11"]
PAIRS = [(0,1), (0,3), (0,2), (1,3), (2,3), (1,2)]
SRC, DST = np.array([edge for a,b in PAIRS for edge in ((a,b),(b,a))]).T
L = np.array([0,0,1,1])
R = np.array([0,1,0,1])
PARITY = L ^ R


def generator(vals):
    q = np.zeros((4,4))
    q[SRC,DST] = vals
    return q - np.diag(q.sum(axis=1))


def flows(q, p):
    flux = p[:,None]*q
    np.fill_diagonal(flux, 0)
    return flux


def paper_checks(q, p, reference):
    flow = flows(q, p)
    i,j = np.array(PAIRS).T
    signed = np.log(flow[i,j]/flow[j,i])
    cycles = np.array([signed[0]+signed[5]-signed[2], -signed[3]+signed[5]+signed[4]])
    values = np.abs(np.r_[cycles,signed])
    return np.flatnonzero(np.round(values,2) != reference), values


def corner_check(rates):
    # All endpoints of the rounding box. Each flux ratio is a ratio of
    # positive multi-affine polynomials by the Markov chain tree theorem.
    corners = rates+.005*np.array(list(product([-1,1],repeat=12)))
    q = np.zeros((len(corners),4,4))
    q[:,SRC,DST] = corners
    q -= np.eye(4)*q.sum(2)[:,:,None]
    p = np.linalg.solve(q.transpose(0,2,1)+1, np.ones((len(q),4,1)))[:,:,0]
    value = np.log(p[:,0]*q[:,0,3]/(p[:,3]*q[:,3,0]))
    assert value.min() < .065 < value.max()
    return value.min(), value.max()


def robust_accuracy(rates, bias):
    """Bounds from the printed rates with 0.005 Hz rounding and finite endpoints.

    Variables are the 12 shares of counted jumps and 4 residence times per
    counted jump. A 15 s record has at most one net crossing of each cut.
    The linear programs require neither independence nor exponential waits.
    """
    y = np.eye(16)[:12]
    x = np.eye(16)[12:]
    seconds = x.sum(0)
    inequalities = []
    for edge, i, r in zip(y, SRC, rates):
        inequalities.extend((edge-(r+.005)*x[i], (r-.005)*x[i]-edge))
    for f in questions(4):
        net = (f[SRC]-f[DST]) @ y
        inequalities.extend((net-seconds/15, -net-seconds/15))

    def minimum(c):
        result = linprog(c, A_ub=inequalities, b_ub=np.zeros(len(inequalities)),
                         A_eq=y.sum(0,keepdims=True), b_eq=[1.], bounds=(0,None),
                         method="highs", options={"primal_feasibility_tolerance":1e-10,
                                                 "dual_feasibility_tolerance":1e-10})
        if not result.success:
            raise RuntimeError(result.message)
        return result.fun

    # Guess forward on unequal answers at positive bias, on equal at negative.
    contrast = np.sign(bias)*((L[SRC]^PARITY[DST])-(L[DST]^PARITY[SRC])) @ y
    same_upper = .5-minimum(-seconds)/30
    lo = .5+.5*minimum(contrast)
    hi = .5-.5*minimum(-contrast)
    assert .5 <= same_upper < lo <= hi
    return same_upper, lo, hi


def pair_accuracy(joint, first, second):
    f = np.eye(2)[first].T
    g = np.eye(2)[second]
    return .5+.25*np.abs(f @ (joint-joint.T) @ g).sum()


def jump_analysis(q, p, bias):
    flow = flows(q, p)
    nu = flow.sum()
    events = flow/nu
    close(events.sum(0), events.sum(1))
    close(nu*kl(events, events.T), rate(p,q))
    fixed = questions(4)
    for f in fixed:
        close(pair_accuracy(events, f, f), .5)
    mixed = pair_accuracy(events, L, PARITY)
    by_agreement = .5-np.sign(bias)*L@(events-events.T)@PARITY
    close(mixed, by_agreement)
    best = max(pair_accuracy(events, f, g) for f,g in product(fixed,repeat=2))
    full = .5+.25*np.abs(events-events.T).sum()
    assert .5 < mixed <= best+1e-12 and best < full
    return nu, mixed, best, full


def clock_analysis(q, p, dt, n=12):
    """Requires an additional stationary continuous-time Markov assumption."""
    kernel = expm(dt*q)
    raw = rate(p,kernel)/dt
    bound = raw-bridge_loss(p,kernel)/(2*dt)
    assert 0 < bound < raw < rate(p,q)
    fixed = [L]*(n+1)
    alternating = [L if j%2 == 0 else PARITY for j in range(n+1)]
    a, d = statistics(p, kernel, fixed)
    b, e = statistics(p, kernel, alternating)
    assert 0 <= max(d,e)/(n*dt) <= bound+1e-12
    # Testing for visits to one particular state gives a reversible renewal record.
    close(statistics(p, kernel, [np.array([1,0,0,0])]*(n+1)), (.5,0))
    return raw, bound, a, b, e/(n*dt)


def main():
    source = Path(__file__).with_name("singh-rates.csv")
    names = source.read_text(encoding="utf-8").splitlines()[0].split(",")
    assert names[1:13] == [f"q{STATES[i]}_{STATES[j]}" for i,j in zip(SRC,DST)]
    rows = np.loadtxt(source, delimiter=",", skiprows=1)
    assert rows.shape == (5,21)
    models, diff = [], []
    for row in rows:
        bias = int(row[0])
        rates, check = row[1:13], row[13:]
        q = generator(rates)
        p = stationary(q)
        miss, values = paper_checks(q, p, check)
        diff.extend((bias, int(j), values[j], check[j]) for j in miss)
        models.append((bias, q, p, rates))
    assert [(b,j) for b,j,_,_ in diff] == [(-25,3)]
    _,_,calc,reported = diff[0]
    print("Table I, 10/10 absolute cycle affinities. Table II, 29/30 absolute increments.")
    print(f"-25 uV, 00 to 11: calculated {calc:.8f}, printed {reported:.2f}")
    lo, hi = corner_check(rows[3,1:13])
    print(f"Rate rounding only, 4096 corners: [{lo:.8f}, {hi:.8f}]")
    print("One jump sampled by count. V in uV, frequency in Hz, KL rate in nats/s.")
    print(" V     frequency     KL rate   same     L-parity      best pair     both states")
    for bias, q, p, _ in models:
        nu, mixed, best, full = jump_analysis(q,p,bias)
        print(f"{bias:3d} {nu:12.6f} {rate(p,q):11.7f}   .5   {mixed:12.9f} {best:13.9f} {full:14.9f}")
    print("Rounding + 15 s record endpoints. Deterministic envelopes, not confidence intervals.")
    print(" V   same at most   L-parity low   L-parity high")
    for bias, q, p, rates in models:
        fixed, lo, hi = robust_accuracy(rates,bias)
        assert lo <= jump_analysis(q,p,bias)[1] <= hi
        print(f"{bias:3d}   {fixed:.9f}    {lo:.9f}     {hi:.9f}")
    print("Markov predictions, 12 intervals of 5 ms, KL rates per second.")
    print(" V    site KL    binary ceiling   L accuracy   L-parity acc   L-parity KL")
    for bias, q, p, _ in models:
        values = clock_analysis(q,p,.005)
        print(f"{bias:3d}", " ".join(f"{z:12.8f}" for z in values))
    _, q, p, _ = models[0]
    print("+90 uV, sensitivity to clock spacing. All columns as above.")
    for dt in (.001,.002,.01,.02):
        print(f"{1000*dt:2.0f}ms", " ".join(f"{z:12.8f}" for z in clock_analysis(q,p,dt)))


if __name__ == "__main__":
    main()
