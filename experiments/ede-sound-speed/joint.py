"""Model and data. CAMB computed at each requested point. Array order in units below."""

import model, camb, json, time, os
import numpy as np
from pathlib import Path
from observables import planck, desi, test
from scipy.linalg import cholesky
from concurrent.futures import ProcessPoolExecutor

P = Path("data")
PR = next(P.glob("pp*PS1.dataset")).stem


def prfile(ext):
    return np.loadtxt(P / (PR + "_" + ext + ".dat"))


obs = prfile("bandpowers")[:, 4]
prwhite = np.linalg.inv(cholesky(prfile("cov"), lower=True))
lfid = prfile("lensing_fiducial_correction")[:, 1]
lw = np.empty((9, 2501, 4))
for j in range(9):
    u = prfile("lens_delta_window_window%d" % (j + 1))
    w = prfile("window_window%d" % (j + 1))
    assert np.all(u[:, 0] == np.arange(2501))
    lw[j] = u[:, 1:]
    lw[j, w[:, 0].astype(int), 3] += w[:, 1]


def lens(dl, pp, gain):
    d = np.column_stack([dl[:2501, [0, 1, 3]] / gain**2, pp[:2501]])
    est = np.einsum("ijk,jk->i", lw, d) - lfid
    return prwhite @ (est - obs)


wig = np.array([0.482, 0.650, 0.865, 0.413, 0.390, 0.437])
cov = (
    np.array(
        [
            [2.401, 1.350, 0, 2.862, 1.080, 0],
            [0, 2.809, 1.934, 1.611, 2.471, 1.641],
            [0, 0, 5.329, 0, 1.978, 4.468],
            [0, 0, 0, 6.400, 2.570, 0],
            [0, 0, 0, 0, 3.969, 2.540],
            [0, 0, 0, 0, 0, 5.184],
        ]
    )
    * 0.001
)
cov += np.triu(cov, 1).T
gw = np.linalg.inv(cholesky(cov, lower=True))
zz = np.array([0.44, 0.60, 0.73])


def growth(bg):
    fs = bg.get_fsigma8()
    geom = bg.comoving_radial_distance(zz) * bg.hubble_parameter(zz) / 299792.458
    r = gw @ (np.r_[geom, fs[2::-1]] - wig)
    return np.r_[r, (fs[3] - 0.423) / 0.055]


# vector -- H0 wc wb fc zc p q cs2 ns lnA tau gain
labels = "h0 wc wb fc zc p q cs2 ns lnA tau gain".split()
dlabels = (
    "H100thetastar hrd rd Om S8 sig8 fmax zmax fs73 fs60 fs44 fs067 fs0 age".split()
)
points = {k: np.r_[v, 0.0544, 1.0] for k, v in json.load(open("points.json")).items()}
# approximate optical depth information, independently specified prior, not an additional data likelihood
tau0 = 0.055
stau = 0.009


def obsvec(bg, cal):
    dl = bg.get_total_cls(lmax=2508, CMB_unit="muK")
    pp = bg.get_lens_potential_cls(lmax=2500)[:, 0]
    cl = bg.get_total_cls(lmax=2508, CMB_unit="muK", raw_cl=True)[:, [0, 3, 1]]
    return np.r_[planck(cl / cal**2), desi(bg), lens(dl, pp, cal), growth(bg)]


def get(x, acc=1):
    cp, ox = model.make_pars(
        *x[:11],
        n=1000 if acc < 2 else 1600,
        transition=x[12:] if len(x) == 15 else None,
    )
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


def fields(r):
    return np.array(
        [
            np.sum(r[..., s] ** 2, axis=-1)
            for s in (
                slice(615),
                slice(615, 628),
                slice(628, 637),
                slice(637, 644),
                slice(644, None),
            )
        ]
    ).T


def testpr():
    cp = camb.set_params(
        ombh2=0.022274,
        omch2=0.11913,
        cosmomc_theta=0.01040867,
        As=0.2132755716e-8,
        ns=0.96597,
        tau=0.0639,
        lens_potential_accuracy=1,
        lmax=2500,
        halofit_version="mead",
    )
    bg = camb.get_results(cp)
    l = lens(
        bg.get_total_cls(lmax=2500, CMB_unit="muK"),
        bg.get_lens_potential_cls(lmax=2500)[:, 0],
        1.0,
    )
    print("PR4 regression, target 8.705:", l @ l, flush=True)
    assert abs(l @ l - 8.705) < 0.06


def worker(a):
    x, acc = a
    return get(x, acc)


nw = int(os.environ.get("EDE_WORKERS", 8))


def batch(xs, acc=1, nw=nw, ofile=None):
    t = time.monotonic()
    out = []
    with ProcessPoolExecutor(nw) as pool:
        for i, (r, d) in enumerate(pool.map(worker, [(x, acc) for x in xs])):
            out.append(np.r_[r, d])
            if (i + 1) % 32 == 0 or i == len(xs) - 1:
                if ofile:
                    np.savez(ofile, x=xs[: i + 1], o=out)
                print("eval", i + 1, acc, round(time.monotonic() - t, 1), flush=True)
    return np.array(out)
