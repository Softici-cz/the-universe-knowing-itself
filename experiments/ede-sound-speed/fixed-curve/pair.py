"""Direct tests along and across the profile. Plus means with SH0ES."""

from profiles import *
from scipy.interpolate import PchipInterpolator

both = [False, True]


def fixed(a, b):
    if a in (amin, 0.0, 1.0, amax):
        candidates = [read(key(a, b)), read(key(a, b, "polish"))]
        free = read("free" + str(int(b)))
        if abs(a - free[0][8]) < 1e-8:
            candidates.append(free)
        return min(candidates, key=lambda t: target(t[1], b))
    return read(key(a, b))


def reference(kind, b):
    return {
        "LCDM": lambda: read("base" + str(int(b))),
        "constant": lambda: fixed(0.0, b),
        "curve": lambda: fixed(1.0, b),
        "free": lambda: read("free" + str(int(b))),
    }[kind]()


def scale(t, b):
    G = t[2][:8, : 630 + int(b)]
    V = np.linalg.inv(G @ G.T)
    return V[:, 7] / np.sqrt(V[7, 7])


def profileframe():
    rows = []
    for b in both:
        low = target(reference("free", b)[1], b)
        for a in grid:
            state = fixed(a, b)
            x, r, J = state
            rows.append(
                dict(
                    plus=b,
                    **record(x, r, b),
                    delta=target(r, b) - low,
                    local_sigma_input=scale(state, b)[7],
                )
            )
    df = pd.DataFrame(rows)
    df.to_csv("alpha.csv", index=False)
    return df


def qlevels(df):
    rows = []
    for b in both:
        sub = df[df.plus == b].sort_values("alpha")
        p = PchipInterpolator(sub.alpha, sub.delta)
        for q in (1.0, 3.84):
            roots = sorted(p.solve(q, extrapolate=False))
            ends = [amin, *roots, amax]
            for a, c in zip(ends, ends[1:]):
                if p((a + c) / 2) <= q:
                    rows.append(
                        dict(
                            plus=b,
                            dchi=q,
                            lo=a,
                            hi=c,
                            bound_lo=a == amin,
                            bound_hi=c == amax,
                        )
                    )
    pd.DataFrame(rows).to_csv("levels.csv", index=False)
    return rows


def cross(pool):
    df = profileframe()
    levels = qlevels(df)
    todo = {}
    from_state = {}
    for b in both:
        for a in [0.0, 1.0, amax]:
            state = fixed(a, b)
            x, r, J = state
            dz = scale(state, b)
            for sign in (-1, 1):
                y = x.copy()
                y[:8] += dz * sign
                assert y[7] > 0
                k = (str(sign), b, a)
                todo[k] = y
                from_state[k] = state
    for root in levels:
        b = root["plus"]
        for a in [root["lo"], root["hi"]]:
            if a in [amin, amax]:
                continue
            k = ("level", b, a)
            state = fixed(min(grid, key=lambda v: abs(v - a)), b)
            y = state[0].copy()
            sub = df[df.plus == b].sort_values("alpha")
            y[:8] = PchipInterpolator(sub.alpha, sub[fields[:8]], axis=0)(a)
            y[8] = a
            todo[k] = y
            from_state[k] = state
    ss = {}
    for (k, y), r in zip(todo.items(), batch(pool, list(todo.values()), 1)):
        z, t = fit_gain(y, r)
        ss[k] = z, t, from_state[k][2].copy()
    hist = refine(pool, ss, 1, lambda k: np.arange(8 if k[0] == "level" else 7), 2)
    pd.DataFrame(hist).to_csv("steps_pair.csv", index=False)
    rows = []
    for (tag, b, a), t in ss.items():
        low = target(reference("free", b)[1], b)
        diff = target(t[1], b) - low
        rows.append(
            dict(
                test=tag,
                plus=b,
                **record(*t[:2], b),
                delta=diff,
                versus_fixed=(
                    np.nan
                    if tag == "level"
                    else target(t[1], b) - target(fixed(a, b)[1], b)
                ),
            )
        )
    df = pd.DataFrame(rows)
    df.to_csv("joint.csv", index=False)
    print(
        df[["test", "plus", "alpha", "Fmax", "delta", "versus_fixed"]]
        .round(5)
        .to_string(index=False),
        flush=True,
    )


if __name__ == "__main__":
    with ProcessPoolExecutor(NW) as pool:
        cross(pool)
