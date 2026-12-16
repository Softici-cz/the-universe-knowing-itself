"""Linearize the likelihood and H0,S8 only for proposing starting points."""

from sample import *
from scipy.optimize import minimize

# S8 multiplied by 100 for conditioning
targets = {
    "free": [[-100, -100], [200, 200]],
    "high": [[73.5, -100], [73.5, 200]],
    "pair": [[73.5, 79.0], [73.5, 79.0]],
    "box": [[72.692, 77.805], [74.308, 80.195]],
}


def basic(name):
    dat = np.load(name + ".npz")
    return np.c_[dat["o"][:, :646], dat["x"][:, 0], 100 * dat["o"][:, 650]]


def shift(a):
    return (a[1:8] - a[8:15]) / 1.36


def deriv():
    dr = basic("der")
    return shift(dr), shift(dr[15:])


def forecast(names):
    a = basic("lowder")
    A = shift(a)
    for name in names:
        kind, seed, N = name.split("_")
        S, _, _ = shapes(kind, int(seed), int(N))
        B = basic("screen_" + name)
        yield from zip(S, (B - a[0]) / 0.035 - default(1.0) @ A)


def rank(names):
    scores = []
    res = basic("der")[0]
    res[:646] += correction(0)
    J, K = deriv()
    M = J + 0.22 * (K - J)
    for S, b in forecast(names):
        B = np.vstack([b + default(1.0) @ (J - M), M])
        R = B[:, :646]
        C = B[:, 646:]
        V = np.linalg.inv(R @ R.T)
        x0 = -V @ R @ res[:646]
        for mode, idx, hst in [
            ("free", [], []),
            ("high", [0], [73.5]),
            ("pair", [0, 1], [73.5, 79]),
            ("box", [0, 1], [72.692, 80.195]),
        ]:
            c = C[:, idx]
            x = x0 + V @ c @ np.linalg.solve(c.T @ V @ c, hst - res[646:][idx] - x0 @ c)
            if not (0 < x[0] < 0.18 and -3.88 < x[6] < 7.22):
                continue
            y = yy(S, x[0], x[1:])
            out = res + x @ B
            scores.append([mode, out[:646] @ out[:646], *out[646:], *y])
    return pd.DataFrame(
        scores,
        columns=["mode", "linD", "linH", "linS"] + ["y%d" % i for i in range(len(y))],
    ).sort_values("linD")


if __name__ == "__main__":
    for group, names in [
        ("v", ["v_113_256", "v_213_256", "v_313_256"]),
        ("c", ["c_157_256"]),
    ]:
        table = rank(names)
        top = table.groupby("mode").head(12)
        top.to_csv("seeds_" + group + ".csv", index=False)
        print(top.groupby("mode").head(2).round(3).to_string(index=False))
