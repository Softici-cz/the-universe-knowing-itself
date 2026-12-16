"""Two-pass randomized importance integration. No emulated likelihood in the weights."""

from calibrate import *
import sys

LOG = np.log(2 * np.pi)
Fcap = 0.18


def shapes(kind, seed, N):
    assert N > 0 and N & (N - 1) == 0
    var = kind.startswith("v")
    k = 7 if var else 4
    t = qmc.Sobol(k + 10, seed=seed).random_base2(int(np.log2(N)))
    u = t[:, 1 : k + 1]
    s = u.copy()
    # Mixture of full prior and two truncated products, with normalized densities.
    mu = np.array(
        [
            [0.75, 0.28, 0.46, 0.59, 0.56, 0.52, 0.45],
            [0.5, 0.27, 0.76, 0.44, 0.53, 0.42, 0.49],
        ]
    )[:, :k]
    sd = np.array(
        [
            [0.31, 0.23, 0.22, 0.21, 0.23, 0.37, 0.38],
            [0.35, 0.24, 0.21, 0.22, 0.26, 0.38, 0.45],
        ]
    )[:, :k]
    q = np.full(N, 0.51)
    for i, edge in enumerate([0.51, 0.85]):
        mask = t[:, 0] >= edge
        s[mask] = trunc(u[mask], mu[i], sd[i])
    for i, a in enumerate([0.34, 0.15]):
        q += a * np.prod(pdf(s, mu[i], sd[i]), axis=1)
    return s, q, t[:, k + 1 :]


def run(name, stage):
    kind, seed, N = name.split("_")
    s, q, t = shapes(kind, int(seed), int(N))
    if stage == "screen":
        # The low-precision evaluation proposes Gaussian directions; its likelihood is discarded.
        with ProcessPoolExecutor(nw) as pool:
            X = list(pool.map(vector, [yy(s0, 0.035, default(0.035)) for s0 in s]))
        batch(np.array(X), 0.74, nw, "screen_" + name)
    else:
        evaluate(name, s, q, t)


if __name__ == "__main__" and sys.argv[1] == "screen":
    for name in sys.argv[2:]:
        run(name, "screen")


def runone(arg):
    y, acc = arg
    x, jac = to_x(y, True)
    xout = x if len(x) == 15 else np.r_[x, x[7], 1.0, 1.0]
    if (
        x[0] <= 51
        or x[0] >= 95
        or not (0.02 < x[10] < 0.12)
        or not (
            0.08 < x[1] < 0.2
            and 0.017 < x[2] < 0.03
            and 0.85 < x[8] < 1.15
            and 2.7 < x[9] < 3.4
        )
    ):
        return np.r_[xout, 0.0, np.zeros(660)]
    r, d = get(x, acc)
    return np.r_[xout, jac, r, d]


def compute(y, lq, file, acc=1):
    values = []
    if Path(file + ".npz").exists():
        old = np.load(file + ".npz")
        assert np.allclose(old["y"], y[: len(old["y"])])
        values = list(old["v"])
    t = time.monotonic()
    with ProcessPoolExecutor(nw) as pool:
        for v in pool.map(runone, [(yy, acc) for yy in y[len(values) :]]):
            values.append(v)
            i = len(values)
            if i % 16 == 0 or i == len(y):
                np.savez(file + ".part.npz", v=values, y=y[:i], lq=lq[:i])
                os.replace(file + ".part.npz", file + ".npz")
                print(file, i, round(time.monotonic() - t, 2), flush=True)


def base(N=128):
    r, J, J1 = anchors()
    m, V = meanvar(r, J)
    z = ndtri(qmc.Sobol(7, seed=91).random_base2(int(np.log2(N))))
    L = np.linalg.cholesky(V) * 1.03
    A = m + z @ L.T
    lq = -0.5 * np.sum(z * z, axis=1) - np.log(np.diag(L)).sum() - 3.5 * LOG
    y = np.array([yy([0.5] * 4, 0, u) for u in A])
    compute(y, lq, "base")


if __name__ == "__main__" and sys.argv[1] == "base":
    base()


def shape_response(name):
    lo = np.load("lowder.npz")["o"]
    a = np.load("screen_" + name + ".npz")["o"]
    Jlo = (lo[1:8] - lo[8:15]) / 1.36
    return (a - lo[0]) / 0.035 - default(1.0) @ Jlo


def evaluate(name, S, qS, t):
    d = shape_response(name)[:, :646]
    r, J, K = anchors()
    assert len(S) == len(d)
    M = J + 0.22 * (K - J)
    G = d - (d @ M.T) @ np.linalg.inv(M @ M.T) @ M
    sd = np.minimum(1 / np.maximum(np.linalg.norm(G, axis=1), 8.0), 0.06)
    m = np.clip(-(sd**2) * (G @ r), -0.03, 0.095)
    sd = np.clip(sd * 1.18, 0.002, 0.06)
    F = trunc(t[:, 1], m, sd, Fcap)
    low = t[:, 0] > 0.75
    hi = t[:, 0] > 0.92
    F[low] = trunc(t[low, 1], 0.0, 0.014, Fcap)
    F[hi] = trunc(t[hi, 1], 0.066, 0.025, Fcap)
    qF = (
        0.75 * pdf(F, m, sd, Fcap)
        + 0.17 * pdf(F, 0.0, 0.014, Fcap)
        + 0.08 * pdf(F, 0.066, 0.025, Fcap)
    )
    z = ndtri(t[:, 2:])
    ys = []
    lqs = []
    for i, f in enumerate(F):
        jf = J + np.clip(f / 0.072, 0, 1.2) * (K - J)
        res = r + f * d[i] + default(f) @ (J - jf)
        mu, V = meanvar(res, jf)
        L = np.linalg.cholesky(V) * (1.03 + min(f, 0.09) * 1.4)
        u = mu + L @ z[i]
        lq = (
            np.log(qS[i] * qF[i])
            - 0.5 * z[i] @ z[i]
            - np.log(np.diag(L)).sum()
            - 3.5 * LOG
        )
        ys.append(yy(S[i], f, u))
        lqs.append(lq)
    compute(np.array(ys), np.array(lqs), "fit_" + name)


if __name__ == "__main__" and sys.argv[1] == "fit":
    for name in sys.argv[2:]:
        run(name, "fit")
    base()
