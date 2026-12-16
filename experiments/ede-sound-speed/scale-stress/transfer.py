"""Test whether the high-H0 branch transfers to each of the target constraints."""

from refine import *
from validate import rescore


def transfer(pool):
    y, v, A = refresh(pool, {"both": read("opt_release_both_free")})["both"]
    idx = active("both")
    modes = ["free", "high", "box", "pair"]
    states = {m: (y, v, A) for m in modes}
    live = modes.copy()
    for it in range(7):
        work = []
        for mode in live:
            a, r, J = states[mode]
            for lam in [0.09, 1.3, 9.0] if it == 0 else [0.20, 2.7]:
                z = step(a, r, J, idx, mode, lam)
                work.append((mode, z))
        if not work:
            break
        best = states.copy()
        for (m, z), t in zip(work, batch(pool, [z for m, z in work])):
            if score(t, m) < score(best[m][1], m):
                a, r, J = states[m]
                best[m] = (z, t, secant(J, a, r, z, t, idx))
        live = [
            m for m in live if score(states[m][1], m) - score(best[m][1], m) > 0.009
        ]
        states = best
        for m, t in states.items():
            save("opt_cross_both_" + m, t)
        print(
            it + 1,
            " ".join(m + "=%.3f" % score(t[1], m) for m, t in states.items()),
            flush=True,
        )
    for m in modes:
        t = rescore("cross_both_" + m)
        print(m, t["D"], t["h0"], t["S8"], flush=True)
        pd.DataFrame([t]).to_csv("check_" + t["tag"] + ".csv", index=False)


if __name__ == "__main__":
    with ProcessPoolExecutor(nw) as pool:
        transfer(pool)
