"""Planck 2018 Plik-lite + compressed low-T, DESI DR2, calibration, tau, optional SH0ES."""

from build import ROOT, LIB
import os, sys, time
from pathlib import Path
import numpy as np
from scipy.linalg import solve_triangular, cholesky
from scipy.io import FortranFile
from scipy.optimize import minimize_scalar, brentq
import pandas as pd
from concurrent.futures import ProcessPoolExecutor

sys.path.insert(0, str(LIB))
import classy

assert Path(classy.__file__).resolve().parents[1] == LIB
NW = int(os.getenv("X_WORKERS", "6"))
P = ROOT / "data"


def load(name):
    return np.loadtxt(P / name)


clobs = load("cl_cmb_plik_v22.dat")[:, 1]
with FortranFile(P / "c_matrix_plik_v22.dat", "r") as f:
    V = f.read_reals(dtype=np.float64).reshape(613, 613)
V = np.tril(V) + np.tril(V, -1).T
L = cholesky(V, lower=True)
lo = load("CTT_bin_low_ell_2018.dat")
# Explicit band matrices. Column order of the input spectra is TT, TE, EE.
W = np.zeros((215, 2509))
wt = load("bweight.dat")
for j, (i, k) in enumerate(
    zip(load("blmin.dat")[:215].astype(int), load("blmax.dat")[:215].astype(int))
):
    W[j, 30 + i : 31 + k] = wt[i : k + 1]
U = np.zeros((2, 2509))
ww = load("bweight_low_ell.dat")
U[0, 2:16] = ww[:14]
U[1, 16:30] = ww[14:28]


def planck(c):
    b = W @ c
    d = np.r_[b[:, 0], b[:199, 1], b[:199, 2]] - clobs
    return np.r_[
        solve_triangular(L, d, lower=True, check_finite=False),
        (U @ c[:, 0] - lo[:, 1]) / lo[:, 2],
    ]


def check():
    ell, *dl = load("Dl_planck2015fit.dat").T
    c = np.zeros((2509, 3))
    mask = (ell >= 2) & (ell <= 2508)
    c[ell[mask].astype(int)] = (
        np.array(dl)[:, mask] * (2 * np.pi / (ell[mask] * (ell[mask] + 1)))
    ).T
    r = planck(c)
    ll = [-0.5 * r[:613] @ r[:613], -0.5 * r @ r]
    print("Planck test", ll, flush=True)
    assert np.allclose(ll, [-291.334812354, -293.955865018], atol=2.0e-6, rtol=0.0)
    return ll


m = np.loadtxt(P / "desi_gaussian_bao_ALL_GCcomb_mean.txt", dtype=str, skiprows=1)
z, dist, kind = m[:, 0].astype(float), m[:, 1].astype(float), m[:, 2]
BL = cholesky(load("desi_gaussian_bao_ALL_GCcomb_cov.txt"), lower=True)


def bao(c, rd):
    dm = np.array([(1 + v) * float(c.angular_distance(v)) for v in z])
    dh = np.array([1.0 / float(c.Hubble(v)) for v in z])
    pred = (
        np.select(
            [kind == "DM_over_rs", kind == "DH_over_rs", kind == "DV_over_rs"],
            [dm, dh, np.cbrt(z * dm**2 * dh)],
            default=np.nan,
        )
        / rd
    )
    return solve_triangular(BL, pred - dist, lower=True)


at = 0.000116
n = 4.2
B = 4.332
s0, s1 = 0.871, 0.444
amax = (1 - s1) / 0.427
amin = -s1 / 0.427
wr = 2.47297533e-5 * (1 + 7 / 8 * (4 / 11) ** (4 / 3) * 3.044)


def shape(a):
    return ((a**n + at**n) / (1 + at**n)) ** (-B / n)


def omega(x):
    h = x[0] / 100
    wb, wc = x[1:3]
    F = x[7]
    if F == 0:
        return 0.0
    # Peak of X / (massless radiation + baryons + CDM).
    a = brentq(
        lambda a: B / (1 + (at / a) ** n) - 3 - wr / (wr + (wb + wc) * a),
        at,
        10 * at,
        xtol=1.0e-16,
    )
    return F / (1 - F) * (wr + (wb + wc) * a) / (a**4 * shape(a) * h * h)


fields = "H0 wb wc ns lnA tau cal Fin alpha".split()
extra = "Fmax ap rd Om age OmX".split()
refs = pd.read_csv("inputs.csv").set_index("tag")


def start(tag):
    return refs.loc[tag, fields].to_numpy(dtype=float)


def config(x, lmax=2508, prec=0, pk=False):
    H, wb, wc, ns, lnA, tau, cal, F, A = x
    parameters = {
        "H0": H,
        "omega_b": wb,
        "omega_cdm": wc,
        "n_s": ns,
        "A_s": np.exp(lnA) * 1.0e-10,
        "tau_reio": tau,
        "N_ncdm": 1,
        "m_ncdm": 0.06,
        "N_ur": 2.0328,
        "output": "tCl,pCl,lCl",
        "lensing": "yes",
        "l_max_scalars": lmax,
        "gauge": "synchronous",
        "recombination": "HyRec",
    }
    if F > 0:
        assert amin - 1.0e-9 <= A <= amax + 1.0e-9 and F < 0.3
        parameters.update(
            Omega_fld=omega(x),
            use_ppf="no",
            w0_fld=0.444,
            wa_fld=at,
            cs2_fld=float(np.clip(0.444 + 0.427 * A, 0, 1)),
        )
    if pk:
        parameters.update(output="tCl,pCl,lCl,mPk", **{"P_k_max_1/Mpc": 2.0})
    if prec >= 1:
        parameters.update(
            accurate_lensing=1, delta_l_max=1300, l_logstep=1.015, l_linstep=25
        )
    if prec == 2:
        parameters.update(**{"non linear": "halofit"})
    return parameters


def run(x, lmax=2508, prec=0, pk=False):
    c = classy.Class()
    try:
        c.set(config(x, lmax, prec, pk))
        c.compute(["lensing"])
        cl = c.lensed_cl(2508)
        cmb = planck(
            np.column_stack([cl[k] for k in ("tt", "te", "ee")])
            * (float(c.T_cmb()) * 1e6 / x[6]) ** 2
        )
        rd = float(c.rs_drag())
        y = bao(c, rd)
        r = np.r_[
            cmb, y, (x[5] - 0.054) / 0.007, (x[6] - 1) / 0.0025, (x[0] - 73.04) / 1.04
        ]
        O = omega(x)
        F = ap = 0.0
        if O > 0:

            def frac(t):
                a = t * at
                return (
                    O * shape(a) * (x[0] / 299792.458 / float(c.Hubble(1 / a - 1))) ** 2
                )

            result = minimize_scalar(
                lambda t: -frac(t),
                bounds=(1, 3),
                method="bounded",
                options={"xatol": 1e-10},
            )
            F = -result.fun
            ap = at * result.x
        v = np.r_[F, ap, rd, float(c.Omega_m()), float(c.age()), O]
        if pk:
            v = np.r_[v, c.sigma8(), c.sigma8() * np.sqrt(v[3] / 0.30)]
        assert len(r) == 631 and np.isfinite(r).all()
        return np.r_[r, v]
    finally:
        c.struct_cleanup()
        c.empty()


def record(x, r, plus):
    ll = [
        r[:615] @ r[:615],
        r[615:628] @ r[615:628],
        r[628:630] @ r[628:630],
        r[630] ** 2,
    ]
    return dict(
        **dict(zip(fields, x)),
        **dict(zip(extra, r[631:637])),
        cmb=ll[0],
        bao=ll[1],
        pri=ll[2],
        local=ll[3],
        D=sum(ll[:3]),
        score=sum(ll[: 3 + int(plus)]),
    )


def trial(arg):
    t = time.monotonic()
    tag, lmax, prec = arg
    x = start("X" if tag == "constant" else tag)
    if tag == "constant":
        x[-1] = 0.0
    r = run(x, lmax, prec)
    return dict(
        name=tag,
        lmax=lmax,
        prec=prec,
        **record(x, r, tag.endswith("plus")),
        secs=time.monotonic() - t,
    ), r


if __name__ == "__main__":
    check()
    jobs = [
        (tag, int(sys.argv[1]), int(sys.argv[2])) for tag in [*refs.index, "constant"]
    ]
    with ProcessPoolExecutor(min(NW, len(jobs))) as pool:
        out = list(pool.map(trial, jobs))
    df = pd.DataFrame([v[0] for v in out])
    print(
        df[
            [
                "name",
                "Fmax",
                "ap",
                "rd",
                "Om",
                "age",
                "cmb",
                "bao",
                "pri",
                "local",
                "score",
                "secs",
            ]
        ]
        .round(7)
        .to_string(index=False),
        flush=True,
    )
    label = "replay_" + sys.argv[1] + "_" + sys.argv[2]
    df.to_csv(label + ".csv", index=False)
    np.save(label + ".npy", [v[1] for v in out])
