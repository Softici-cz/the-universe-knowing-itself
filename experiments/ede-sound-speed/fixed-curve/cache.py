"""Finite CAMB-free CLASS cache. Separate artifacts for every numerical prescription."""

from engine import *
import hashlib

C = ROOT / ".cache"
C.mkdir(exist_ok=True)
VERSION = hashlib.sha256((ROOT / "build.py").read_bytes() + b"X1-3.044").hexdigest()[
    :14
]


def path(x, prec):
    return C / (
        VERSION
        + "_"
        + str(prec)
        + "_"
        + hashlib.sha256(np.asarray(x, dtype="<f8").tobytes()).hexdigest()[:23]
        + ".npz"
    )


def evaluate(args):
    x, prec = args
    f = path(x, prec)
    if f.exists():
        a = np.load(f)
        assert np.array_equal(a["x"], x)
        return a["r"]
    r = run(x, 2508, prec)
    tmp = f.with_suffix("." + str(os.getpid()) + ".npz")
    np.savez(tmp, x=x, r=r)
    os.replace(tmp, f)
    return r


def batch(pool, X, prec):
    return np.array(list(pool.map(evaluate, [(np.asarray(x, float), prec) for x in X])))


psteps = np.array(
    [0.055, 0.000044, 0.00019, 0.0025, 0.005, 0.003, 0.001, 0.00165, 0.022]
)
sc = np.array([1.0, 0.00017, 0.0014, 0.005, 0.015, 0.008, 0.0025, 0.018, 0.4])
lofit = np.array([55, 0.018, 0.085, 0.86, 2.7, 0.015, 0.985, 0.0, amin])
hifit = np.array([90, 0.027, 0.175, 1.14, 3.4, 0.15, 1.015, 0.15, amax])
nullplanck = planck(np.zeros((2509, 3)))


def calib(x, r):
    a = np.zeros(637)
    a[:615] = -2 * (r[:615] - nullplanck) / x[6]
    a[629] = 400.0
    return a


def deriv(pool, x, prec, idx=None):
    if idx is None:
        idx = [0, 1, 2, 3, 4, 5, 7, 8] if x[7] > 0 else range(6)
    d = np.zeros((9, 637))
    probes = [x]
    locations = []
    for i in idx:
        for sign in [1, -1]:
            z = x.copy()
            z[i] += sign * psteps[i]
            if lofit[i] <= z[i] <= hifit[i]:
                locations.append((i, sign))
                probes.append(z)
    v = batch(pool, probes, prec)
    for i in idx:
        rows = [(s, t) for (j, s), t in zip(locations, v[1:]) if j == i]
        d[i] = sum(s * (t - v[0]) for s, t in rows) / (len(rows) * psteps[i])
    d[6] = calib(x, v[0])
    return x, v[0], d


def save(name, state):
    t = name + ".tmp.npz"
    np.savez(t, x=state[0], r=state[1], J=state[2])
    os.replace(t, name + ".npz")


def read(name):
    t = np.load(name + ".npz")
    return t["x"], t["r"], t["J"]


def init(pool, prec, tag):
    name = f"anchor{prec}_{tag}"
    if Path(name + ".npz").exists():
        return
    state = deriv(pool, start(tag), prec)
    save(name, state)
    print(name, record(state[0], state[1], tag.endswith("plus"))["score"], flush=True)


if __name__ == "__main__":
    with ProcessPoolExecutor(NW) as pool:
        for tag in sys.argv[2:]:
            init(pool, int(sys.argv[1]), tag)
