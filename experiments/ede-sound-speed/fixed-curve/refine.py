"""Refine anchor points. Release alpha from multiple starts, with bounded continuous steps."""

from profiles import *


def refresh(pool, states):
    tests = []
    tags = []
    for k, (x, r, J) in states.items():
        # Include background responses, and a one-sided alpha response at either endpoint.
        for j in [0, 1, 2, 7, 8]:
            for sign in [1, -1] if j in [7, 8] else [1]:
                t = x.copy()
                t[j] += sign * psteps[j]
                if lofit[j] <= t[j] <= hifit[j]:
                    tests.append(t)
                    tags.append((k, j, sign))
    v = batch(pool, tests, 1)
    for k, (x, r, J) in states.items():
        M = J.copy()
        for j in [0, 1, 2, 7, 8]:
            M[j] = (
                np.mean(
                    [s * (t - r) for (a, i, s), t in zip(tags, v) if a == k and i == j],
                    axis=0,
                )
                / psteps[j]
            )
        M[6] = calib(x, r)
        states[k] = x, r, M
    print("Updated derivatives", len(tests), flush=True)


def main(pool):
    controls = (amin, 0.0, amax)
    both = [False, True]
    states = {(a, b): read(key(a, b)) for a in controls for b in both}
    refresh(pool, states)
    fixedhist = refine(pool, states, 1, lambda k: np.arange(8), 3, lam=0.002)
    for b in both:
        states[1.0, b] = read(key(1.0, b))
    for k, state in states.items():
        save(key(*k, "polish"), state)
    starts = {(a, b): states[a, b] for a in (0.0, 1.0, amax) for b in both}
    history = refine(pool, starts, 1, lambda k: np.arange(9), 6, lam=0.001)
    rows = []
    for (a, b), t in starts.items():
        save(key(a, b, "continuous"), t)
        rows.append(dict(start=a, plus=b, **record(*t[:2], b)))
    pd.DataFrame(fixedhist + history).to_csv("steps_free.csv", index=False)
    df = pd.DataFrame(rows)
    df.to_csv("continuous.csv", index=False)
    print(df[["start", "plus", "alpha", "score", "Fmax", "H0"]].round(6), flush=True)
    for b in both:
        t = min(
            [t for (v, c), t in starts.items() if b == c]
            + [read(key(a, b)) for a in grid],
            key=lambda t: target(t[1], b),
        )
        save("free" + str(int(b)), t)


if __name__ == "__main__":
    with ProcessPoolExecutor(NW) as pool:
        main(pool)
