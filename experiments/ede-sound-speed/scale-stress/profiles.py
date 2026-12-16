"""Profile searches in acoustic-angle coordinates with bounded Gauss-Newton steps."""

from engine import *
import optim as old
from seeds import targets
from scipy.optimize import lsq_linear, minimize, LinearConstraint
import warnings

L = np.r_[old.lower, 0, 0, 0, 0]
U = np.r_[old.upper, 1, 1, 1, 1]
h = np.r_[old.dy, 0.006, 0.007, 0.012, 0.006]
scales = np.r_[old.scale, 0.20, 0.20, 0.22, 0.115]
grid = np.array([0.03, 0.22, 0.40, 0.56, 0.73, 0.92])


def constrain(y, kind):
    a = np.clip(y, L, U)
    if kind in ("time", "stress"):
        a[15:17] = a[[3, 12]]
        a[17] = 0.50
    if kind in ("time", "scale"):
        a[18] = 0.5
    return a


def active(kind):
    return {
        "time": np.arange(15),
        "stress": np.r_[0:15, 18],
        "scale": np.arange(18),
        "both": np.arange(19),
    }[kind]


def job(y):
    x = physical(y)
    r, d = get(x, 1)
    return np.r_[r, x[0], 100 * d[4]] + correction(y[4])


def batch(pool, Y):
    return np.array(list(pool.map(job, Y)))


def objective(v):
    return v[:646] @ v[:646]


def sketch(pool, mode):
    file = Path("sketch_" + mode + ".npz")
    if file.exists():
        return
    y = initial_y("v_" + mode)
    step = np.where(y + h <= U, h, -h)
    probes = [y]
    for j in (*range(15), 18):
        z = y.copy()
        z[j] += step[j]
        probes.append(constrain(z, "stress"))
    for t in grid:
        for j in (15, 16):
            z = y.copy()
            z[17] = t
            z[j] += step[j]
            probes.append(z)
    vec = batch(pool, probes)
    A = np.zeros((19, 648))
    A[:15] = (vec[1:16] - vec[0]) / step[:15, None]
    A[18] = (vec[16] - vec[0]) / step[18]
    JV = []
    for i, t in enumerate(grid):
        M = A.copy()
        M[15:17] = (vec[17 + 2 * i : 19 + 2 * i] - vec[0]) / step[15:17, None]
        M[[3, 12]] -= M[15:17]
        JV.append(M)
    np.savez(file, y=y, v=vec[0], A=A, J=JV)
    print("sketch", mode, objective(vec[0]), vec[0, -2:], flush=True)


if __name__ == "__main__" and sys.argv[1] == "sketch":
    with ProcessPoolExecutor(nw) as pool:
        for mode in sys.argv[2:]:
            sketch(pool, mode)


def step(y, v, J, idx, mode, lam=0.20):
    scales0 = scales[idx]
    R = J[idx, :646].T * scales0
    b = -v[:646]
    lo = (L[idx] - y[idx]) / scales0
    hi = (U[idx] - y[idx]) / scales0
    C = J[idx, 646:].T * scales0
    lower, upper = np.array(targets[mode]) - v[646:]
    Q = R.T @ R + lam * np.eye(len(idx))
    g = R.T @ b
    fun = lambda t: (0.5 * t @ Q @ t - g @ t, Q @ t - g)
    cons = [
        LinearConstraint(C[j], lower[j], upper[j])
        for j in range(2)
        if mode in ("pair", "box") or (mode == "high" and j == 0)
    ]
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        r = minimize(
            fun,
            np.zeros(len(idx)),
            jac=True,
            bounds=list(zip(lo, hi)),
            constraints=cons,
            method="SLSQP",
            options={"ftol": 1e-10, "maxiter": 160},
        )
    if (
        not r.success
        and np.max(np.abs(C @ r.x - np.clip(C @ r.x, lower, upper))) > 2.0e-4
    ):
        raise RuntimeError(r.message)
    z = y.copy()
    z[idx] += scales0 * r.x
    return np.clip(z, L, U)


def score(v, mode):
    a = v[-2:]
    return objective(v) + np.sum(
        ((a - np.clip(a, *targets[mode])) / np.array([0.055, 0.080])) ** 2
    )


def proposal(kind, mode):
    sk = np.load("sketch_" + mode + ".npz")
    y = sk["y"]
    v = sk["v"]
    idx = active(kind)
    items = []
    for j, k in enumerate(grid if kind in ("scale", "both") else [0.5]):
        J = sk["J"][j] if kind in ("scale", "both") else sk["A"]
        u = constrain(y, kind)
        u[17] = k
        for lam in (0.12, 1.8):
            z = constrain(step(u, v, J, idx, mode, lam), kind)
            pred = v + (z - u) @ J
            items.append((objective(pred), u, v, z, J))
    return sorted(items, key=lambda q: q[0])


def rank():
    for m in ["pair", "box", "high", "free"]:
        if not Path("sketch_" + m + ".npz").exists():
            continue
        for k in ["time", "stress", "scale", "both"]:
            D, _, _, z, _ = proposal(k, m)[0]
            print(
                k,
                m,
                round(D, 3),
                "kt",
                round(0.005 * 100 ** z[17], 4),
                "eps",
                round(2 * z[18] - 1, 3),
                "deltas",
                np.round(z[15:17] - z[[3, 12]], 2),
            )


def secant(A, yy, v, tt, w, idx):
    # Update active directions in the metric of the trust region
    d = (tt - yy)[idx]
    c = d / scales[idx] ** 2
    B = A.copy()
    if c @ d > 1.0e-14:
        B[idx] += np.outer(c / (c @ d), w - v - d @ B[idx])
    return B


def save(name, state):
    y, v, J = state
    np.savez(name + ".part.npz", y=y, v=v, J=J)
    os.replace(name + ".part.npz", name + ".npz")


def read(name):
    t = np.load(name + ".npz")
    return t["y"], t["v"], t["J"]


def warm(pool, mode):
    file = Path("warm_" + mode + ".csv")
    if file.exists() and all(
        Path("warm_" + k + "_" + mode + ".npz").is_file()
        for k in ("time", "scale", "stress", "both")
    ):
        return
    items = []
    for kind in ["time", "stress", "scale", "both"]:
        selected = []
        for D, y, v, z, A in proposal(kind, mode):
            if len(selected) >= 4:
                break
            if len(selected) >= 2 and min(abs(z[17] - s[17]) for s in selected) < 0.10:
                continue
            if len(selected) and np.linalg.norm(z - selected[0]) < 0.001:
                continue
            selected.append(z)
            items.append((kind, D, y, v, z, A))
    trials = batch(pool, [p[4] for p in items])
    states = {}
    rows = []
    for (kind, D, y, v, z, A), w in zip(items, trials):
        idx = active(kind)
        J = secant(A, y, v, z, w, idx)
        if kind not in states:
            states[kind] = (y, v, A)
        if score(w, mode) < score(states[kind][1], mode):
            states[kind] = (z, w, J)
        rows.append(
            dict(
                kind=kind,
                mode=mode,
                forecast=D,
                D=objective(w),
                h0=w[-2],
                S8=w[-1] / 100,
                kt=0.005 * 100 ** z[17],
                eps=2 * z[18] - 1,
            )
        )
    for k, state in states.items():
        name = "warm_" + k + "_" + mode
        save(name, state)
        print(name, round(objective(state[1]), 4), state[1][-2:], flush=True)
    pd.DataFrame(rows).to_csv(file, index=False)


if __name__ == "__main__" and sys.argv[1] == "rank":
    rank()
if __name__ == "__main__" and sys.argv[1] == "warm":
    with ProcessPoolExecutor(nw) as pool:
        for mode in sys.argv[2:]:
            while not Path("sketch_" + mode + ".npz").exists():
                time.sleep(3)
            warm(pool, mode)
