"""Diagnostic at the earlier requested targets. No SH0ES term is used in the fit.
H is imposed. At fixed H and S8, constrain As analytically in the linear matter spectrum.
"""

from pair import *
from growth import growth

Htarget = 73.5
Starget = 0.79


def constraint(x):
    y = x.copy()
    y[4] += 2 * np.log(Starget / growth(x)[1])
    return y


def tangent(pool, x):
    # Variation of ln As giving the requested S8. Tau and gain do not source matter.
    jj = [0, 1, 2, 3, 7, 8]
    dx = np.where(x + psteps > hifit, -psteps, psteps)
    values = [x] + [x + np.eye(9)[i] * dx[i] for i in jj]
    sig = np.array([v[1] for v in pool.map(growth, values)])
    d = np.zeros(9)
    d[jj] = -2 * np.log(sig[1:] / sig[0]) / dx[jj]
    return 2 * np.log(Starget / sig[0]), d


def test(pool):
    xs = {}
    pre = {}
    indices = {}
    kind = {}
    for a in [0.0, 1.0, amax]:
        x, r, J = fixed(a, True)
        da, d = tangent(pool, x)
        for H, lock, free in [(Htarget, False, True), (Htarget, True, True)] + (
            [(73.04, False, False)] if a == 1 else []
        ):
            k = (f"{a:.6f}/{H}/{int(lock)}", False)
            kind[k] = (a, H, lock, free)
            seed = x.copy()
            seed[0] = H
            M = J.copy()
            idx = [1, 2, 3, 5, 6, 7]
            if lock:
                seed[4] += da + d[0] * (H - x[0])
                M += np.outer(d, J[4])
            else:
                idx.append(4)
            if free:
                idx.append(8)
            idx = np.array(sorted(idx))
            indices[k] = idx
            t = r + (seed - x) @ J
            y = direction((seed, t, M), False, idx, 0.012)
            if lock:
                y[4] += d @ (y - seed)
            xs[k] = y
            pre[k] = (x, r, M)
    states = {}
    rows = []
    for it in range(5):
        if not xs:
            break
        locked = [k for k in xs if kind[k][2]]
        for k, y in zip(locked, pool.map(constraint, [xs[k] for k in locked])):
            xs[k] = y
        nextxs = {}
        vals = batch(pool, list(xs.values()), 1)
        for (k, y), r in zip(xs.items(), vals):
            z, t = fit_gain(y, r)
            prev = target(states[k][1], False) if k in states else 1.0e9
            val = target(t, False)
            a, H, lock, free = kind[k]
            rows.append(
                dict(
                    start=a,
                    H=H,
                    lock=lock,
                    free=free,
                    it=it,
                    accepted=val < prev,
                    **record(z, t, False),
                )
            )
            if val >= prev:
                continue
            if k not in states:
                M = pre[k][2].copy()
                M[6] = calib(z, t)
                states[k] = z, t, M
            else:
                states[k] = moved(states[k], z, t, indices[k])
            if prev - val < 0.02:
                continue
            u = direction(states[k], False, indices[k], 0.06)
            if np.max(abs(u - z) / sc) > 0.003:
                nextxs[k] = u
        xs = nextxs
        pd.DataFrame(rows).to_csv("steps_target.csv", index=False)
        print("target", it, "next", len(xs), flush=True)
    stats = []
    for k, (x, r, J) in states.items():
        a, H, lock, free = kind[k]
        sig, s8 = growth(x)
        assert abs(x[0] - H) < 1e-8 and (not lock or abs(s8 - Starget) < 1e-5)
        reference_score = target(
            reference("free" if free else "curve", False)[1], False
        )
        stats.append(
            dict(
                start=a,
                lock=lock,
                free=free,
                **record(x, r, False),
                sigma8=sig,
                S8=s8,
                delta=target(r, False) - reference_score,
            )
        )
    tab = pd.DataFrame(stats)
    tab.to_csv("target.csv", index=False)
    print(
        tab[["start", "H0", "lock", "alpha", "Fmax", "S8", "score", "delta"]]
        .round(5)
        .to_string(index=False),
        flush=True,
    )


if __name__ == "__main__":
    with ProcessPoolExecutor(NW) as pool:
        test(pool)
