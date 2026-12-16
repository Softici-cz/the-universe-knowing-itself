"""One likelihood for all four fits. Run in this directory."""

from pathlib import Path
import sys
from prepare_solver import SRC, ROOT

sys.path.insert(1, str(ROOT.parent))
from design import *
import pandas as pd
from functools import lru_cache
import joint

assert hasattr(camb.dark_energy.DarkEnergyFluid(), "k_turn")
assert Path(camb.__file__).resolve().parents[1] == SRC
PARS = labels + ["s2", "ratio", "m", "s3", "s4", "kt", "eps"]
COLUMNS = ["cmb", "bao", "lens", "growth", "pri"]
prior = pd.read_csv("../profiles.csv").set_index("model")


def initial(key="v_pair", kt=0.06, eps=0.0):
    row = prior.loc[key]
    x = row[PARS[:15]].to_numpy(dtype=float)
    return np.r_[x, x[7], x[12], kt, eps]


def unpack(x, d):
    return np.r_[
        inverse(x[:15], d), x[15:17], np.log10(x[17] / 0.005) / 2, (x[18] + 1) / 2
    ]


def initial_y(key):
    row = prior.loc[key]
    return np.clip(
        unpack(initial(key), row[dlabels].to_numpy(dtype=float)),
        [0] * 5 + [-100] * 7 + [0] * 7,
        [1] * 4 + [0.18] + [100] * 7 + [1] * 7,
    )


def physical(y, deriv=False):
    v = to_x(y[:15], deriv)
    x = v[0] if deriv else v
    x = np.r_[x, y[15:17], 0.005 * 100 ** y[17], 2 * y[18] - 1]
    return (x, v[1]) if deriv else x


def setup(x, n):
    cp, ox = model.make_pars(*x[:11], n=n, transition=x[12:15])
    if x[3] > 0:
        de = cp.DarkEnergy
        de.s_early_hi, de.s_late_hi, de.k_turn, de.shear_eps = x[15:]
        assert de.k_turn == x[17] and cp.DarkEnergy.shear_eps == x[18]
        assert (
            x[17] > 0 and abs(x[18]) <= 1 and np.all((x[15:17] >= 0) & (x[15:17] <= 1))
        )
    return cp, ox


def coefficients(x, a, k):
    lo = model.sound(a, x[7], x[12], x[13], x[14], x[4])
    hi = model.sound(a, x[15], x[16], x[13], x[14], x[4])
    s = lo + (hi - lo) * k**2 / (k**2 + x[17] ** 2)
    A = x[18] * s * (1 - s)
    return s, A, s - A, s + A / 2


def get(x, acc=1):
    cp, ox = setup(x, 1000 if acc < 2 else 1600)
    if acc >= 1:
        cp.set_for_lmax(
            2830 if acc < 3 else 3800,
            lens_potential_accuracy=acc,
            lens_output_margin=450 if acc < 3 else 950,
        )
        if acc >= 3:
            cp.set_accuracy(AccuracyBoost=1.12, lAccuracyBoost=1.14, lSampleBoost=1.3)
        cp.min_l_logl_sampling = 3000
    else:
        cp.set_for_lmax(2680, lens_potential_accuracy=0)
        cp.set_accuracy(
            AccuracyBoost=acc, lAccuracyBoost=max(0.79, acc), lSampleBoost=1.0
        )
    cp.set_matter_power(
        redshifts=[0.73, 0.6, 0.44, 0.067, 0.0], kmax=2.0, nonlinear=False
    )
    if acc >= 1:
        cp.NonLinear = camb.model.NonLinear_lens
    bg = camb.get_results(cp)
    r = obsvec(bg, x[11])
    r = np.r_[r, (x[10] - tau0) / stau, (x[11] - 1.0) / 0.0025]
    d = bg.get_derived_params()
    sig = bg.get_sigma8()[-1]
    om = bg.Params.omegam
    pk, zp, fcheck = model.peak(x, bg, ox)
    dv = np.r_[
        d["thetastar"],
        d["rdrag"] * x[0] / 100,
        d["rdrag"],
        om,
        sig * (om / 0.3) ** 0.5,
        sig,
        pk,
        zp,
        bg.get_fsigma8(),
        d["age"],
    ]
    assert abs(x[3] - fcheck) < 2e-5 and np.isfinite(r).all() and len(r) == 646
    return r, dv


@lru_cache(None)
def offsets():
    hi = np.load("fixed4.npz")["o"]
    diff = hi - np.load("fixed1.npz")["o"]
    return np.c_[diff[:, :646], np.zeros(2), 100 * diff[:, 650]], hi[1, 652]


def correction(f):
    m, u = offsets()
    return m[0] + np.clip(np.asarray(f)[..., None] / u, 0, 1.3) * (m[1] - m[0])


def calc(arg):
    x, acc = arg
    r, d = get(x, acc)
    return np.r_[r, d]


def controls():
    xs = [initial(k) for k in ["v_free", "v_high", "v_box", "v_pair"]]
    tests = [("time_only", xs[-1].copy())]
    for name, s3, s4, ep in [
        ("scale", 0.62, 0.76, 0.0),
        ("negative", *xs[-1][15:17], -0.55),
        ("positive", *xs[-1][15:17], 0.55),
        ("combined", 0.72, 0.39, -0.45),
    ]:
        x = xs[-1].copy()
        x[15:17] = [s3, s4]
        x[18] = ep
        tests.append((name, x))
    with ProcessPoolExecutor(min(nw, 8)) as pool:
        out = list(pool.map(calc, [(x, 4) for x in xs] + [(x, 1) for _, x in tests]))
    a = np.array(out[:4])
    b = np.array(out[4:])
    names = ["v_free", "v_high", "v_box", "v_pair"]
    base = prior.loc[names]
    D = (a[:, :646] ** 2).sum(axis=1)
    rep = pd.DataFrame(
        dict(
            anchor=names,
            D_original=base.D.to_numpy(),
            D_repeat=D,
            S_original=base.S8.to_numpy(),
            S_repeat=a[:, 650],
        )
    )
    print(rep, flush=True)
    rep.to_csv("repeat.csv", index=False)
    assert (
        np.max(abs(D - base.D.to_numpy())) < 0.004
        and np.max(abs(a[:, 650] - base.S8.to_numpy())) < 0.00002
    )
    rows = []
    for (name, x), v in zip(tests, b):
        z = v[:646]
        rows.append(
            dict(
                case=name,
                **dict(zip(PARS, x)),
                D=z @ z,
                **dict(zip(COLUMNS, fields(z))),
                S8=v[650],
                rd=v[648],
                CMB_distance=np.linalg.norm(z[:615] - b[0, :615]),
                BAO_shift=np.max(abs(z[615:628] - b[0, 615:628])),
            )
        )
    data = pd.DataFrame(rows)
    print(data[["case", "D", "S8", "rd", "CMB_distance", "BAO_shift"]], flush=True)
    data.to_csv("switch.csv", index=False)
    assert data.BAO_shift.max() < 1.0e-6 and np.ptp(data.rd) < 1.0e-6
    assert (data.CMB_distance.iloc[1:] > 1.0e-2).all() and np.ptp(data.S8) > 1.0e-5


if __name__ == "__main__":
    controls()
