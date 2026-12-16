"""Randomized importance sampling. A first CAMB pass proposes, a separate one scores."""

from engine import *
from calibrate import trunc, pdf, meanvar, anchors, ndtri, logsumexp
from scipy.special import ndtr

LOG = np.log(2 * np.pi)


def shapes(seed, n):
    assert n > 0 and (n & (n - 1)) == 0
    # Unit coordinates p,logq,logzc,s1,s2,logr,logm,s3,s4,logkt,epsilon
    t = qmc.Sobol(21, seed=seed).random_base2(int(np.log2(n)))
    u = t[:, 1:12]
    S = u.copy()
    mu = np.array(
        [
            [0.70, 0.24, 0.52, 0.62, 0.52, 0.50, 0.42, 0.60, 0.48, 0.54, 0.50],
            [0.64, 0.18, 0.77, 0.71, 0.46, 0.54, 0.51, 0.57, 0.45, 0.48, 0.40],
        ]
    )
    sd = np.array(
        [
            [0.35, 0.24, 0.26, 0.23, 0.26, 0.38, 0.38, 0.24, 0.25, 0.35, 0.30],
            [0.34, 0.19, 0.24, 0.25, 0.24, 0.36, 0.38, 0.27, 0.25, 0.29, 0.30],
        ]
    )
    mix = np.array([0.50, 0.34, 0.16])
    q = np.full(n, mix[0])
    for j in range(2):
        mask = t[:, 0] >= mix[: j + 1].sum()
        S[mask] = trunc(u[mask], mu[j], sd[j])
    for j in range(2):
        q += mix[j + 1] * pdf(S, mu[j], sd[j]).prod(axis=1)
    return S, q, t[:, 12:]


def point(y, acc):
    x, jac = physical(y, True)
    if not (
        51 < x[0] < 95
        and 0.02 < x[10] < 0.12
        and 0.08 < x[1] < 0.2
        and 0.017 < x[2] < 0.03
        and 0.85 < x[8] < 1.15
        and 2.7 < x[9] < 3.4
    ):
        return np.r_[x, 0.0, np.zeros(660)]
    r, d = get(x, acc)
    return np.r_[x, jac, r, d]


def work(arg):
    return point(*arg)


def compute(name, Y, lq, acc):
    st = time.monotonic()
    o = []
    path = Path(name + ".npz")
    if path.exists():
        a = np.load(path)
        assert np.allclose(a["y"], Y[: len(a["y"])])
        o = list(a["o"])
    with ProcessPoolExecutor(nw) as pool:
        for i, v in enumerate(
            pool.map(work, [(y, acc) for y in Y[len(o) :]]), len(o) + 1
        ):
            o.append(v)
            if i % 16 == 0 or i == len(Y):
                np.savez(name + ".part.npz", y=Y[:i], q=lq[:i], o=o)
                os.replace(name + ".part.npz", path)
                print(name, i, round(time.monotonic() - st, 2), flush=True)


def screen(seed, n):
    S, q, t = shapes(seed, n)
    ys = np.array([yy(s, 0.035, default(0.035)) for s in S])
    compute("screen" + str(seed), ys, np.log(q), 0.74)


if __name__ == "__main__" and sys.argv[1] == "screen":
    for k in sys.argv[2:]:
        screen(int(k), 256)


def design(seed, n):
    S, qS, t = shapes(seed, n)
    low = np.load("lowder.npz")["o"][:, :646]
    a = np.load("screen" + str(seed) + ".npz")["o"]
    assert len(a) == n and np.all(a[:, 19] > 0)
    J_L = (low[1:8] - low[8:15]) / 1.36
    B = (a[:, 20:666] - low[0]) / 0.035 - default(1.0) @ J_L
    r, J, K = anchors()
    M = J + 0.22 * (K - J)
    G = B - (B @ M.T) @ np.linalg.inv(M @ M.T) @ M
    sd = np.minimum(1 / np.maximum(np.linalg.norm(G, axis=1), 8.0), 0.06)
    mean = np.clip(-(sd**2) * (G @ r), -0.03, 0.095)
    sd = np.clip(sd * 1.18, 0.002, 0.06)
    cap = 0.18
    F = trunc(t[:, 1], mean, sd, cap)
    for cutoff, mu, sigma in [(0.75, 0.0, 0.014), (0.92, 0.066, 0.025)]:
        m = t[:, 0] > cutoff
        F[m] = trunc(t[m, 1], mu, sigma, cap)
    qF = (
        0.75 * pdf(F, mean, sd, cap)
        + 0.17 * pdf(F, 0.0, 0.014, cap)
        + 0.08 * pdf(F, 0.066, 0.025, cap)
    )
    z = ndtri(t[:, 2:])
    ys = []
    lqs = []
    for i, f in enumerate(F):
        jf = J + np.clip(f / 0.072, 0, 1.2) * (K - J)
        res = r + f * B[i] + default(f) @ (J - jf)
        mu, V = meanvar(res, jf)
        L = np.linalg.cholesky(V) * (1.03 + min(f, 0.09) * 1.4)
        lq = (
            np.log(qS[i] * qF[i])
            - 0.5 * z[i] @ z[i]
            - np.log(np.diag(L)).sum()
            - 3.5 * LOG
        )
        ys.append(yy(S[i], f, mu + L @ z[i]))
        lqs.append(lq)
    assert np.isfinite(ys).all() and np.isfinite(lqs).all()
    return np.array(ys), np.array(lqs)


if __name__ == "__main__" and sys.argv[1] == "main":
    for k in sys.argv[2:]:
        Y, lq = design(int(k), 256)
        compute("main" + k, Y, lq, 1)
