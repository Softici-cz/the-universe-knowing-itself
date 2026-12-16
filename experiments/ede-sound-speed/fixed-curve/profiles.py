"""Constrained profile likelihood. Only exact CLASS residuals can be accepted."""

from cache import *
from scipy.optimize import lsq_linear

grid = [amin, -0.80, -0.60, -0.40, -0.20, 0.0, 0.20, 0.40, 0.60, 0.80, 1.0, 1.15, amax]


def target(r, plus):
    return r[: 630 + int(plus)] @ r[: 630 + int(plus)]


def fit_gain(x, r):
    # At common cosmology r(C) = (r(1)-r(0 model))/C^2 + r(0 model).
    y = x.copy()
    v = r.copy()
    p = (v[:615] - nullplanck) * x[6] ** 2
    pp = p @ p
    py = p @ nullplanck

    def grad(g):
        return (g - 1) / 0.0025**2 - 2 * (pp / g**2 + py) / g**3

    g = brentq(grad, 0.90, 1.10)
    y[6] = g
    v[:615] = nullplanck + p / g**2
    v[629] = (g - 1) / 0.0025
    return y, v


def direction(state, plus, idx, lam=0.012):
    x, r, J = state
    j = 630 + int(plus)
    Z = J[idx, :j].T * sc[idx]
    lhs = np.vstack([Z, np.eye(len(idx)) * lam**0.5])
    rhs = np.r_[-r[:j], np.zeros(len(idx))]
    lim = np.r_[4.0, 4.0, 8.0, 5.0, 4.0, 4.0, 4.0, 2.0, 0.95][idx]
    lower = np.maximum(-lim, (lofit[idx] - x[idx]) / sc[idx])
    upper = np.minimum(lim, (hifit[idx] - x[idx]) / sc[idx])
    u = lsq_linear(lhs, rhs, bounds=(lower, upper), method="bvls", tol=1.0e-11).x
    y = x.copy()
    y[idx] += sc[idx] * u
    return np.clip(y, lofit, hifit)


def moved(state, y, t, idx):
    x, r, J = state
    J = J.copy()
    d = (y - x)[idx]
    v = d / sc[idx] ** 2
    if d @ v > 1.0e-15:
        J[idx] += np.outer(v / (d @ v), t - r - d @ J[idx])
    J[6] = calib(y, t)
    return y, t, J


def key(alpha, plus, stage="prof"):
    return f"{stage}{'p' if plus else 'd'}_{alpha:+.9f}"


def refine(pool, states, prec, idx, rounds, lam=0.012):
    live = list(states)
    history = []
    for step in range(rounds):
        names = []
        xs = []
        for k in live:
            m = idx(k)
            y = direction(states[k], k[1], m, lam)
            x, r, J = states[k]
            if np.max(abs(y - x) / sc) < 0.002:
                continue
            names.append(k)
            xs.append(y)
        if not xs:
            break
        live = []
        for k, y, v in zip(names, xs, batch(pool, xs, prec)):
            state = states[k]
            plus = k[1]
            y, t = fit_gain(y, v)
            d0 = target(state[1], plus)
            d1 = target(t, plus)
            history.append(dict(k=str(k), it=step, old=d0, trial=d1))
            if d1 < d0:
                states[k] = moved(state, y, t, idx(k))
                if d0 - d1 > 0.004:
                    live.append(k)
        print(
            "step",
            step + 1,
            "trials",
            len(names),
            "continue",
            len(live),
            "lowest D",
            min(target(t[1], k[1]) for k, t in states.items()),
            flush=True,
        )
    return history


def getanchor(tag, prec=1):
    name = f"anchor{prec}_{tag}"
    while not Path(name + ".npz").exists():
        time.sleep(2)
    return read(name)


def profile(pool, values, stage="prof"):
    A = {b: getanchor("X_plus" if b else "X") for b in [False, True]}
    todo = [
        (v, b)
        for v in values
        for b in [False, True]
        if not Path(key(v, b, stage) + ".npz").is_file()
    ]
    if not todo:
        return
    seeds = []
    for v, b in todo:
        y = A[b][0].copy()
        y[8] = v
        seeds.append(y)
    states = {}
    for k, y, r in zip(todo, seeds, batch(pool, seeds, 1)):
        x, w, J = A[k[1]]
        M = J.copy()
        M[7] += (r - w) / x[7]
        z, t = fit_gain(y, r)
        M[6] = calib(z, t)
        states[k] = z, t, M
    print("fixed backgrounds", len(states), flush=True)
    hist = refine(pool, states, 1, lambda k: np.arange(8), 4)
    for k, state in states.items():
        save(key(*k, stage), state)
    pd.DataFrame(hist).to_csv("steps_" + stage + ".csv", index=False)
    summarize(stage, values)


def summarize(stage, values):
    rows = []
    for v in values:
        for b in [False, True]:
            x, r, J = read(key(v, b, stage))
            rows.append(dict(plus=b, **record(x, r, b)))
    t = pd.DataFrame(rows)
    t["delta"] = t.score - t.groupby("plus").score.transform("min")
    t.to_csv(stage + ".csv", index=False)
    print(
        t[["alpha", "plus", "H0", "Fmax", "score", "delta"]]
        .round(5)
        .to_string(index=False),
        flush=True,
    )


if __name__ == "__main__":
    with ProcessPoolExecutor(NW) as pool:
        profile(pool, grid)
