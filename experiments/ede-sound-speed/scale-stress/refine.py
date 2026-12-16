"""Finite-difference response matrices, bounded profile fitting and repeated starts."""

from profiles import *

KINDS = ["time", "stress", "scale", "both"]


def refresh(pool, states, full=True):
    points = []
    slots = []
    out = {}
    for kind, (y, v, J) in states.items():
        out[kind] = (y, v, J.copy())
        for j in active(kind):
            if not full and j in range(5, 12):
                continue
            u = h[j] * (1.0 if full else 0.60)
            if y[j] + u > U[j]:
                u = -u
            z = y.copy()
            z[j] += u
            points.append(constrain(z, kind))
            slots.append((kind, j, u))
    for (kind, j, u), w in zip(slots, batch(pool, points)):
        y, v, A = out[kind]
        A[j] = (w - v) / u
    return out


def local(pool, states, mode, name, rounds=5):
    idx = {k: active(k) for k in states}
    for it in range(rounds):
        Y = []
        tags = []
        for k, (y, v, A) in states.items():
            for lam in [0.08, 1.3, 12.0] if it == 0 else [0.26, 3.6]:
                z = constrain(step(y, v, A, idx[k], mode, lam), k)
                if np.max(abs(z - y)) < 1e-6:
                    continue
                Y.append(z)
                tags.append(k)
        if not Y:
            break
        best = states.copy()
        for k, z, w in zip(tags, Y, batch(pool, Y)):
            if score(w, mode) < score(best[k][1], mode):
                y, v, A = states[k]
                best[k] = (z, w, secant(A, y, v, z, w, idx[k]))
        gain = max(
            score(s[1], mode) - score(best[k][1], mode) for k, s in states.items()
        )
        states = best
        for k, t in states.items():
            save("opt_" + name + "_" + k + "_" + mode, t)
        print(
            name,
            mode,
            it + 1,
            " ".join(k + "=%.3f" % score(t[1], mode) for k, t in states.items()),
            flush=True,
        )
        if gain < 0.007:
            break
    return states


def run(pool, mode):
    if Path("done_" + mode).exists():
        return
    while not Path("warm_" + mode + ".csv").exists():
        time.sleep(5)
    states = {k: read("warm_" + k + "_" + mode) for k in KINDS}
    # First refine using a common derivative, then update both the shape and the standard parameters.
    states = local(pool, states, mode, "initial", 2)
    sub = {k: t for k, t in states.items() if k != "time"}
    sub = refresh(pool, sub)
    states.update(sub)
    states = local(pool, states, mode, "full", 6)
    for k, t in states.items():
        save("opt_full_" + k + "_" + mode, t)
    Path("done_" + mode).touch()


if __name__ == "__main__":
    with ProcessPoolExecutor(nw) as pool:
        for mode in sys.argv[1:]:
            run(pool, mode)
