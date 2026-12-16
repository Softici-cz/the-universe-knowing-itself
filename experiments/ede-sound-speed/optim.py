"""Constrained local profiles. Only accepted CAMB points are eligible for reporting."""

from seeds import *
from functools import lru_cache

# Unit-cube shape coordinates, F and the seven scaled standard parameters
lower = np.r_[
    np.zeros(5),
    -55,
    (np.array([0.08, 0.017, 0.85, 2.7, 0.020, 0.970]) - cent[1:]) / sc[1:],
    0,
    0,
    0,
]
upper = np.r_[
    np.ones(4),
    0.18,
    55,
    (np.array([0.2, 0.03, 1.15, 3.4, 0.120, 1.030]) - cent[1:]) / sc[1:],
    1,
    1,
    1,
]
dy = np.array(
    [
        0.016,
        0.005,
        0.006,
        0.008,
        0.0013,
        0.32,
        0.38,
        0.38,
        0.38,
        0.38,
        0.38,
        0.38,
        0.008,
        0.008,
        0.015,
    ]
)
scale = np.r_[
    0.22, 0.13, 0.12, 0.17, 0.025, 2.0, 4.0, 2.0, 2.0, 2.0, 2.0, 2.0, 0.17, 0.16, 0.28
]


@lru_cache(None)
def off():
    hi, lo = basic("fixed4"), basic("fixed1")
    return hi - lo


def job(y):
    x = to_x(y)
    r, d = get(x, 1)
    c = off()
    v = (
        np.r_[r, x[0], 100 * d[4]]
        + c[0]
        + np.clip(y[4] / 0.072, 0, 1.30) * (c[1] - c[0])
    )
    return y, x, v


def penalty(v, mode, only=False):
    lb, ub = np.array(targets[mode])
    loss = np.sum(((v[-2:] - np.clip(v[-2:], lb, ub)) / np.array([0.08, 0.11])) ** 2)
    return loss if only else v[:-2] @ v[:-2] + loss


def predict(y, v, A, mode, lam, idx):
    # Local regularized least squares with linearized equality or interval constraints
    D = A[:, :646].T
    scale1 = scale[idx]
    lo = lower[idx] - y[idx]
    hi = upper[idx] - y[idx]
    lb, ub = np.array(targets[mode]) - v[-2:]
    R = np.vstack([D, np.diag(np.sqrt(lam) / scale1)])
    b = np.r_[-v[:646], np.zeros(len(idx))]
    result = lsq_linear(R, b, bounds=(lo, hi), method="bvls", tol=1e-10)
    step = result.x
    C = A[:, 646:].T
    if np.any((C @ step < lb) | (C @ step > ub)):
        z = C @ step
        rows = [i for i in [0, 1] if z[i] < lb[i] or z[i] > ub[i]]
        Z = C[rows]
        # SLSQP on normalized coordinates. Use exact linear constraints for forced targets.
        from scipy.optimize import LinearConstraint

        extra = [
            LinearConstraint(C[i] * scale1, lb[i], ub[i])
            for i in [0, 1]
            if lb[i] > -80 or ub[i] < 100
        ]
        Q = (R.T @ R) * scale1[:, None] * scale1
        g = (R.T @ b) * scale1
        ss = minimize(
            lambda t: 0.5 * t @ Q @ t - g @ t,
            step / scale1,
            jac=lambda t: Q @ t - g,
            method="SLSQP",
            constraints=extra,
            bounds=list(zip(lo / scale1, hi / scale1)),
            options={"ftol": 1.0e-9, "maxiter": 150},
        )
        step = ss.x * scale1
        if (
            not ss.success
            and np.max(np.abs(np.clip(C @ step, lb, ub) - C @ step)) > 1.0e-4
        ):
            step = lsq_linear(
                np.vstack([R, Z * 100]),
                np.r_[b, np.clip(z, lb, ub)[rows] * 100],
                bounds=(lo, hi),
                method="bvls",
            ).x
    y1 = y.copy()
    y1[idx] += step
    return np.clip(y1, lower[: len(y1)], upper[: len(y1)])


def old(i, var):
    a = pd.read_csv("anchors.csv").iloc[i]
    x = a[labels].to_numpy(dtype=float)
    y = inverse(x, np.r_[a.theta100, np.zeros(5), a.fmax])
    if var:
        y = np.r_[y, y[3], 0.5, 0.57]
    return np.clip(y, lower[: len(y)], upper[: len(y)])


def linear(k, mode, i=0):
    a = pd.read_csv("seeds_" + k + ".csv")
    return a.loc[a["mode"] == mode].iloc[i, 4:].to_numpy(dtype=float)


def record(name, it, t):
    y, x, v = t
    D = v[:646] @ v[:646]
    print(
        "step",
        name,
        it,
        round(D, 3),
        np.round(v[646:], 5),
        np.round(y[[0, 1, 2, 3, 4] + ([12, 13, 14] if len(y) > 12 else [])], 4),
        flush=True,
    )
    np.savez("opt_" + name + ".npz", y=y, x=x, v=v)


def search(pool, name, y, n, base=False):
    mode = name.split("_")[1]
    y, x, v = job(y)
    record(name, 0, (y, x, v))
    J, K = deriv()
    idx = np.arange(5 if base else 0, len(y))
    std = list(range(5, 12))
    upd = None
    for it in range(n):
        useall = base or (it == 2 or it == n - 1)
        js = [j for j in idx if useall or j not in std]
        h = dy[: len(y)] * (1 if it < 3 else 0.65)
        h = np.where(y + h > upper[: len(y)], -h, h)
        probes = [y + np.eye(len(y))[j] * h[j] for j in js]
        jac = np.zeros((len(y), 648))
        jac[std] = J + (K - J) * np.clip(y[4] / 0.072, 0, 1.35) if upd is None else upd
        for j, (_, _, v1) in zip(js, pool.map(job, probes)):
            jac[j] = (v1 - v) / h[j]
        if useall:
            upd = jac[std].copy()
        candidates = [
            predict(y, v, jac[idx], mode, lam, idx) for lam in (0.08, 1.35, 8.0)
        ]
        prev = penalty(v, mode)
        trials = list(pool.map(job, candidates))
        t = min(trials, key=lambda t: penalty(t[2], mode))
        gain = prev - penalty(t[2], mode)
        if gain > 0:
            y, x, v = t
            record(name, it + 1, t)
        if gain < 0.008 and it >= 2:
            break
    return y


def launch(key, pool):
    k, mode, seed = key.split("_")
    var = k == "v"
    if Path("done_" + key + ".npy").is_file():
        return
    if seed.startswith("s"):
        y = linear(k, mode, int(seed[1:]))
    elif seed == "warm":
        y = np.load("opt_" + k + "_pair_a.npz")["y"]
    elif seed == "rise":
        y = old(1 if mode == "free" else 2, var)
        y[3] = 0.34
        y[12] = 0.64
        y[13] = 0.34
    elif seed == "fall":
        y = old(1 if mode == "free" else 2, var)
        y[3] = 0.64
        y[12] = 0.38
        y[13] = 0.57
    else:
        y = old(0 if k == "l" else 1 if mode == "free" else 2, var)
    out = search(pool, key, y, 2 if k == "l" and mode == "free" else 6, base=k == "l")
    np.save("done_" + key, out)


if __name__ == "__main__":
    with ProcessPoolExecutor(nw) as pool:
        for key in sys.argv[1:]:
            launch(key, pool)
