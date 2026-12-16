"""Two-stage importance sampling, conditional on the original shape design.

A second proposal locates the small amount of volume near the requested targets.
Each parent i has mass 1/(N*q_shape[i]) in shape space. If it is resampled with
probability p_i, multiply its proposal density by N*p_i. Projecting each cloud
onto a linearized Gaussian is only a way to propose new exact spectra.
"""

from integrator import *
from seeds import deriv, shift, basic


def forecast(names):
    a = basic("lowder")
    A = shift(a)
    for seed in names:
        S, _, _ = shapes(seed, 256)
        v = np.load("screen" + str(seed) + ".npz")["o"]
        B = np.c_[v[:, 20:666], v[:, 0], 100 * v[:, 670]]
        yield from zip(S, (B - a[0]) / 0.035 - default(1.0) @ A)


def project(tag):
    names = [121, 221]
    qs = np.concatenate([shapes(seed, 256)[1] for seed in names])
    J, K = deriv()
    M = J + 0.85 * (K - J)
    res = basic("der")[0]
    res += correction(0)
    if tag == "local":
        target = np.array([73.38, 80.5])
        width = np.array([0.92, 12.0])
    elif tag == "box":
        target = np.array([72.97, 79.55])
        width = np.array([0.52, 0.47])
    else:
        raise ValueError(tag)
    res[-2:] -= target
    res[-2:] /= width
    out = []
    for S, b in forecast(names):
        B = np.vstack([b + default(1.0) @ (J - M), M])
        B[:, -2:] /= width
        u, V = meanvar(res, B)
        sd = V[0, 0] ** 0.5
        p = max(ndtr((0.18 - u[0]) / sd) - ndtr(-u[0] / sd), 1.0e-16)
        base = res + u @ B
        l = -0.5 * base @ base + 0.5 * np.linalg.slogdet(V)[1] + np.log(p)
        out.append((l, S, u, V))
    lw = np.array([d[0] for d in out]) - np.log(qs)
    # Flatten the approximation and retain all candidates
    logw = 0.69 * (lw - lw.max())
    P = np.exp(logw - logsumexp(logw))
    P = 0.98 * P + 0.02 / len(P)
    return out, qs, P


def focal(tag, seed, n):
    out, qs, P = project(tag)
    t = qmc.Sobol(9, seed=seed).random_base2(int(np.log2(n)))
    ii = np.searchsorted(np.cumsum(P), t[:, 0])
    Y = []
    lq = []
    for j, k in enumerate(ii):
        _, s, u, V = out[k]
        sd = V[0, 0] ** 0.5 * 1.14
        f = trunc(t[j, 1], u[0], sd, 0.18)
        mu = u[1:] + V[1:, 0] / V[0, 0] * (f - u[0])
        U = V[1:, 1:] - np.outer(V[1:, 0], V[0, 1:]) / V[0, 0]
        L = np.linalg.cholesky(U) * 1.13
        z = ndtri(t[j, 2:])
        y = yy(s, f, mu + L @ z)
        lq.append(
            np.log(P[k] * len(P) * qs[k] * pdf(f, u[0], sd, 0.18))
            - 0.5 * z @ z
            - np.log(np.diag(L)).sum()
            - 3.5 * LOG
        )
        Y.append(y)
    assert np.isfinite(Y).all() and np.isfinite(lq).all()
    return np.array(Y), np.array(lq), ii


if __name__ == "__main__":
    for what in sys.argv[1:]:
        tag, seed, N = what.split("_")
        y, q, ii = focal(tag, int(seed), int(N))
        print(tag, len(y), len(np.unique(ii)), np.median(y[:, 4]), flush=True)
        if os.environ.get("DRY_RUN") != "1":
            compute("focus_" + what, y, q, 1)
