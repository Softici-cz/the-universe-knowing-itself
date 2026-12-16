"""Research note 25. Sampling and irreversibility. All logarithms are natural."""
from itertools import product
from math import asin, exp, log, pi, sin

import numpy as np
from scipy.linalg import expm
from scipy.special import rel_entr


def close(x, y, tol=2e-11):
    np.testing.assert_allclose(x, y, atol=tol, rtol=tol)


def stationary(q):
    """Row generator, normalized stationary row."""
    p = np.linalg.solve(q.T + np.ones_like(q), np.ones(len(q)))
    close(p.sum(), 1)
    close(p @ q, 0)
    assert min(p) > 0
    return p


def reverse(p, kernel):
    return (p[:, None]*kernel).T / p[:, None]


def kl(x, y):
    return float(np.sum(rel_entr(x, y)))


def rate(p, kernel):
    flow = p[:, None]*kernel
    # Zero diagonal works for both a generator and a transition matrix.
    np.fill_diagonal(flow, 0)
    return kl(flow, flow.T)


def questions(m):
    # Representatives up to swapping output names. A constant is redundant.
    return [np.array((0,)+tail) for tail in product((0, 1), repeat=m-1) if any(tail)]


def bridge_loss(p, kernel):
    """Lower bound on the loss per pair of steps, even for adaptive queries."""
    assert np.min(kernel) > 0
    close(kernel.sum(axis=1), 1)
    close(p @ kernel, p)
    rev = reverse(p, kernel)
    m = len(p)
    masks = questions(m)
    losses = np.zeros((m, len(masks)))
    for i in range(m):
        for k in range(m):
            a = kernel[i, :] * kernel[:, k]
            b = rev[i, :] * rev[:, k]
            u, v = a/a.sum(), b/b.sum()
            raw = kl(u, v)
            for s, mask in enumerate(masks):
                bit = kl(np.bincount(mask, weights=u), np.bincount(mask, weights=v))
                assert raw >= bit - 2e-13
                losses[i, s] += a.sum() * (raw-bit)
    # The query may see the starting state i but cannot see the endpoint k.
    return float(p @ losses.min(axis=1))


def adaptive_kl(p, kernel, n):
    """Independent optimization over binary decision trees, n steps and n+1 frames."""
    rev = reverse(p, kernel)
    masks = questions(len(p))

    def best(f, r, left):
        values = []
        for mask in masks:
            total = 0.
            for keep in (mask, 1-mask):
                a, b = f*keep, r*keep
                if left:
                    total += best(a @ kernel, b @ rev, left-1)
                else:
                    total += a.sum()*log(a.sum()/b.sum())
            values.append(total)
        return max(values)

    return best(p, p, n)


def words(p, kernel, sequence):
    """Exact word probabilities by summing hidden paths, up to float error."""
    frontier = p[None, :]
    for t, mask in enumerate(sequence):
        if t:
            frontier = frontier @ kernel
        frontier = np.stack((frontier*(1-mask), frontier*mask), axis=1).reshape(-1, len(p))
    mass = frontier.sum(axis=1)
    close(mass.sum(), 1)
    return mass


def statistics(p, kernel, sequence):
    f = words(p, kernel, sequence)
    r = words(p, reverse(p, kernel), sequence)
    # Reversing the movie also reverses the order of the questions relative
    # to the original frames. Reverse the sequence AND the resulting words.
    backward = words(p, kernel, sequence[::-1])
    close(r, backward.reshape((2,)*len(sequence)).T.ravel())
    return .5 + .25*np.abs(f-r).sum(), kl(f, r)


def extra_checks():
    # A reversible source with two different, externally clocked questions.
    p = np.array([.9,.1])
    kernel = np.tile(p, (2,1))
    seq = [np.array([1,0]),np.array([0,1])]
    close(statistics(p, kernel, seq), (.5,0))
    observed = words(p, kernel, seq).reshape(2,2)
    wrong = .5+.25*np.abs(observed-observed.T).sum()
    close(wrong, .9)
    print("Equilibrium source. Reverse input 0.500000, reverse stored tape 0.900000.")

    rng = np.random.default_rng(20261216)
    for m in (3,4):
        for _ in range(6):
            kernel = rng.dirichlet(np.ones(m),size=m)
            p = stationary(kernel-np.eye(m))
            loss = bridge_loss(p, kernel)
            assert loss > 0
            d = rate(p, kernel)
            n = 3 if m == 3 else 2
            assert adaptive_kl(p,kernel,n) <= n*d - (n//2)*loss + 1e-12
            flow = p[:,None]*kernel
            both = (flow+flow.T)/2/p[:,None]
            close(bridge_loss(p,both), 0)

            # Split the last state in two, with the same conditional transition
            # probabilities to the original classes. The class record is sufficient.
            indices = list(range(m))+[m-1]
            split = kernel[np.ix_(indices,indices)].copy()
            split[:,-2:] *= [.4,.6]
            prob = stationary(split-np.eye(m+1))
            a = np.log(split/reverse(prob,split))
            close(a[-1], a[-2])
            close(rate(prob,split),d)
    print("12 random positive kernels, their reversible controls and state splits passed.")


def ring():
    # A homogeneous continuous-time ring. The mean jump rate is 1 per unit time.
    jump = np.array([[0, .75, .25], [.25, 0, .75], [.75, .25, 0]])
    q = jump-np.eye(3)
    p = stationary(q)
    close(rate(p, q), log(3)/2)
    mask = np.eye(3, dtype=int)
    probe = [mask[j%3] for j in range(13)]
    print("Driven ring. Continuous path KL per unit time =", f"{rate(p, q):.9f}")
    print("One frame per jump, 12 jumps. Accuracy and KL per jump.")
    acc, info = statistics(p, jump, probe)
    close(acc, .9608058929443359)
    print(f"  {acc:.9f}   {info/12:.9f}")
    lower = (2*acc-1)*log(acc/(1-acc))
    assert lower < 12*rate(p,q)
    print(f"Lower bound on full KL from this accuracy: {lower:.9f} nats in 12 jumps.")
    print("Clock sampling. All rates per unit time. Last column is for 12 intervals.")
    print("   dt    all sites    binary ceiling    rotating KL    rotating accuracy")
    for dt in (.01, .1, .25, .5, 1., 2.):
        kernel = expm(dt*q)
        raw = rate(p, kernel)
        loss = bridge_loss(p, kernel)
        acc, info = statistics(p, kernel, probe)
        assert 0 < loss/2 < raw < dt*rate(p, q)
        assert info <= 12*raw-6*loss+1e-12
        close(statistics(p, kernel, [mask[0]]*13), (.5, 0))
        print(f"{dt:5.2f} {raw/dt:13.9f} {(raw-loss/2)/dt:17.9f}"
              f" {info/(12*dt):14.9f} {acc:20.9f}")

    kernel = expm(q)
    loss = bridge_loss(p, kernel)
    print("dt=1. Optimal adaptive KL vs upper bound, total nats for n steps.")
    for n in range(5):
        best = adaptive_kl(p, kernel, n)
        bound = n*rate(p, kernel)-(n//2)*loss
        assert -1e-12 <= best <= bound+1e-12
        print(f"  {n}   {best:.9f}   {bound:.9f}")

    # Antisymmetric phase of the nontrivial eigenvalue is a multiple of pi.
    blind = 4*pi/np.sqrt(3)
    close(expm(q*blind), expm(q*blind).T)
    print(f"First blind sampling period {blind:.9f}. Sampled KL = 0.")

    # For any n, a reversible walk admits no advantage from the same probe.
    equilibrium = (q+q.T)/2
    close(statistics(p, expm(equilibrium), probe), (.5, 0))
    close(bridge_loss(p, expm(equilibrium)), 0)


def gaussian():
    """Driven overdamped harmonic trap in units D = lambda = 1."""
    omega = 2.
    print("Planar diffusion. lambda = D = 1, omega = 2. Continuous KL rate = 8.")
    print("  dt     sampled KL/time    xy accuracy   simulation   standard error")
    rng = np.random.default_rng(251216)
    n = 250_000
    for dt in (.1, .5, pi/2):
        r, angle = exp(-dt), omega*dt
        rot = np.array([[np.cos(angle), -sin(angle)], [sin(angle), np.cos(angle)]])
        a = r*rot
        # Both coordinate variances are 1 at stationarity.
        cov = np.block([[np.eye(2), a.T], [a, np.eye(2)]])
        rev = np.block([[np.eye(2), a], [a.T, np.eye(2)]])
        analytic = 4*r*r*sin(angle)**2/(1-r*r)
        close(.5*(np.trace(np.linalg.solve(rev, cov))-4), analytic)
        close(cov[::2, ::2], rev[::2, ::2])
        acc = .5 + asin(r*sin(angle))/pi
        z = rng.normal(size=(n, 2))
        end = z @ a.T + np.sqrt(1-r*r)*rng.normal(size=(n, 2))
        observed = np.mean(z[:, 0]*end[:, 1] > 0)
        se = np.sqrt(acc*(1-acc)/n)
        assert abs(observed-acc) < 6*se
        print(f"{dt:6.3f} {analytic/dt:16.9f} {acc:14.9f} {observed:12.6f} {se:15.7f}")
    close(analytic, 0)


def exchange():
    """An isolated pair of resonant qubits. Zero- and two-excitation sectors are empty."""
    x = np.array([[0., 1.], [1., 0.]])
    y = np.array([[0., -1j], [1j, 0.]])
    h = (np.kron(x, x)+np.kron(y, y))/2
    energy = np.diag([0., 1., 1., 2.])
    initial = np.diag([0., .1, .9, 0.])
    states = []
    for s in (1, -1):
        u = expm(-1j*s*pi*h/4)
        rho = u @ initial @ u.conj().T
        close(u @ energy, energy @ u)
        close(np.linalg.eigvalsh(rho), [0, 0, .1, .9])
        close(np.diag(rho), [0., .5, .5, 0.])
        for axes in [(0,2), (1,3)]:
            close(np.trace(rho.reshape(2,2,2,2), axis1=axes[0], axis2=axes[1]), np.eye(2)/2)
        states.append(rho)
    delta = states[0]-states[1]
    full = .5+.25*np.abs(np.linalg.eigvalsh(delta)).sum()
    corr = .5+.25*abs(np.trace(delta @ np.kron(x, y)))
    close([full, corr], [.9, .9])
    close(states[0], states[1].conj())
    print(f"Two qubits. Energy or one subsystem 0.500000, XY parity {corr:.6f}, optimum {full:.6f}.")


if __name__ == "__main__":
    extra_checks()
    ring()
    gaussian()
    exchange()
