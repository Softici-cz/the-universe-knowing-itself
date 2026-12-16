"""One independent local response per constraint near the high-H0 solutions."""

from target import *


def adjusted(pool, z, locked):
    result = list(z)
    for i, y in zip(locked, pool.map(constraint, [z[i] for i in locked])):
        result[i] = y
    return result


def confirm(pool):
    steps = pd.read_csv("steps_target.csv", float_precision="round_trip")
    w = (
        steps[(steps.it == 1) & steps.accepted]
        .sort_values("score")
        .drop_duplicates(["H", "lock"])
    )
    assert len(w) == 3
    states = {}
    tests = []
    keys = []
    locked = []
    indices = {}
    seed = {}
    for i, z in w.iterrows():
        x = z[fields].to_numpy(dtype=float)
        k = (float(z.H), bool(z.lock))
        seed[k] = z.start
        r = evaluate((x, 1))
        assert abs(target(r, False) - z.score) < 1.0e-6
        states[k] = x, r, np.zeros((9, len(r)))
        idx = [1, 2, 3, 5, 6, 7]
        if z.free:
            idx.append(8)
        if not z.lock:
            idx.append(4)
        indices[k] = np.array(idx)
        for j in idx:
            if j == 6:
                continue
            step = psteps[j] * (-1 if x[j] + psteps[j] > hifit[j] else 1)
            y = x.copy()
            y[j] += step
            if z.lock:
                locked.append(len(tests))
            tests.append(y)
            keys.append((k, j, step))
    X = adjusted(pool, tests, locked)
    for (k, j, step), r in zip(keys, batch(pool, X, 1)):
        x, w, M = states[k]
        M[j] = (r - w) / step
        M[6] = calib(x, w)
    print("local derivatives ready", flush=True)
    stats = []
    live = list(states)
    for i in range(3):
        proposals = [direction(states[k], False, indices[k], 0.06) for k in live]
        X = adjusted(pool, proposals, [j for j, k in enumerate(live) if k[1]])
        nxt = []
        for k, y, r in zip(live, X, batch(pool, X, 1)):
            y, r = fit_gain(y, r)
            val = target(r, False)
            diff = val - target(states[k][1], False)
            if diff < 0:
                states[k] = moved(states[k], y, r, indices[k])
            if diff < -0.01:
                nxt.append(k)
            stats.append(
                dict(it=i, lock=k[1], accepted=diff < 0, **record(y, r, False))
            )
        print(
            i,
            [(k, round(target(t[1], False), 4)) for k, t in states.items()],
            flush=True,
        )
        live = nxt
        if not live:
            break
    pd.DataFrame(stats).to_csv("steps_confirm.csv", index=False)
    result = []
    for (H, lock), (x, r, J) in states.items():
        sig, S = growth(x)
        assert not lock or abs(S - 0.79) < 1e-5
        free = H == 73.5
        low = target(reference("free" if free else "curve", False)[1], False)
        result.append(
            dict(
                start=seed[H, lock],
                lock=lock,
                free=free,
                **record(x, r, False),
                sigma8=sig,
                S8=S,
                delta=target(r, False) - low,
            )
        )
    pd.DataFrame(result).to_csv("confirm.csv", index=False)


if __name__ == "__main__":
    with ProcessPoolExecutor(min(NW, 3)) as pool:
        confirm(pool)
