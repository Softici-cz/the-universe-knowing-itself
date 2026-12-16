"""Additional starts with secant updates and a separate wider-background stress test."""

from optim import *


def polish(pool, key):
    kind, mode, seed = key.split("_")
    if seed.startswith("s"):
        y = linear(kind, mode, int(seed[1:]))
    elif seed == "more":
        y = np.load("done_v_pair_a.npy")
    elif seed == "edge":
        y = np.load("done_v_pair_more.npy")
    elif seed == "wide":
        y = np.load("done_v_pair_more.npy")
        lower[1] = np.log(0.3 / 0.6) / np.log(25 / 0.6)
        upper[2] = np.log(6.0e4 / 1500) / np.log(2.0e4 / 1500)
    else:
        raise ValueError(key)
    idx = np.arange(len(y))
    y, x, v = job(y)
    record(key, 0, (y, x, v))
    J, K = deriv()
    jac = np.zeros((len(y), 648))
    jac[5:12] = J + (K - J) * np.clip(y[4] / 0.072, 0, 1.35)
    for it in range(7):
        if it in (0, 3):
            js = idx if it == 3 else np.r_[0:5, 12 : len(y)]
            h = dy[idx] * (1 if it == 0 else 0.7)
            h = np.where(y + h > upper[idx], -h, h)
            probes = [y + np.eye(len(y))[j] * h[j] for j in js]
            for j, (_, _, v1) in zip(js, pool.map(job, probes)):
                jac[j] = (v1 - v) / h[j]
        cand = [predict(y, v, jac, mode, lam, idx) for lam in (0.20, 2.50)]
        best = min(pool.map(job, cand), key=lambda t: penalty(t[2], mode))
        gain = penalty(v, mode) - penalty(best[2], mode)
        if gain > 0:
            s = best[0] - y
            u = s / scale[idx] ** 2
            jac += np.outer(u / (u @ s), best[2] - v - s @ jac)
            y, x, v = best
            record(key, it + 1, best)
        if gain < 0.005 and it >= 3:
            break
    np.save("done_" + key, y)
    lower[1] = 0.0
    upper[2] = 1.0


if __name__ == "__main__":
    with ProcessPoolExecutor(nw) as pool:
        for key in sys.argv[1:]:
            if not Path("done_" + key + ".npy").exists():
                polish(pool, key)
