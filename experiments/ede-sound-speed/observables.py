"""Planck 2018 Plik-lite v22, two low-T bins and DESI DR2 BAO. Run in this directory."""

import model
from pathlib import Path
import numpy as np
from scipy.io import FortranFile
from scipy.linalg import solve_triangular, cholesky


def arr(name):
    return np.loadtxt(Path("data") / name)


ttdat = arr("cl_cmb_plik_v22.dat")
with FortranFile("data/c_matrix_plik_v22.dat", "r") as cov_file:
    raw = cov_file.read_reals(dtype=np.float64).reshape(613, 613)
cov = np.tril(raw) + np.tril(raw, -1).T
white = solve_triangular(cholesky(cov, lower=True), np.eye(613), lower=True)
starts = arr("blmin.dat")[:215].astype(int)
stops = arr("blmax.dat")[:215].astype(int)
wt = arr("bweight.dat")[:2479]
assert np.all(starts[1:] == stops[:-1] + 1) and stops[-1] == 2478
lowt = arr("CTT_bin_low_ell_2018.dat")
loww = arr("bweight_low_ell.dat")


def planck(cl):
    # Input columns TT TE EE in microkelvin^2, l=0 for first row.
    b = np.add.reduceat(cl[30:2509] * wt[:, None], starts, axis=0)
    pred = np.r_[b[:, 0], b[:199, 1], b[:199, 2]]
    hi = white @ (pred - ttdat[:, 1])
    lo = (np.add.reduceat(cl[2:30, 0] * loww, [0, 14]) - lowt[:, 1]) / lowt[:, 2]
    return np.r_[hi, lo]


Z, means, typ = np.loadtxt(
    "data/desi_gaussian_bao_ALL_GCcomb_mean.txt", dtype=str, skiprows=1, unpack=True
)
Z = Z.astype(float)
means = means.astype(float)
bcov = arr("desi_gaussian_bao_ALL_GCcomb_cov.txt")
whitebao = solve_triangular(cholesky(bcov, lower=True), np.eye(len(Z)), lower=True)


def desi(bg):
    rd = bg.get_derived_params()["rdrag"]
    # Use scalar z also for repeated and non-monotonic rows.
    dm = np.array([bg.comoving_radial_distance(float(z)) for z in Z])
    dh = 299792.458 / bg.hubble_parameter(Z)
    dv = (Z * dm**2 * dh) ** (1 / 3)
    pred = (
        np.select(
            [typ == "DM_over_rs", typ == "DH_over_rs", typ == "DV_over_rs"],
            [dm, dh, dv],
            np.nan,
        )
        / rd
    )
    return whitebao @ (pred - means)


def test():
    ls, *dl = arr("Dl_planck2015fit.dat").T
    cl = np.vstack((np.zeros((2, 3)), (np.array(dl) * 2 * np.pi / (ls * (ls + 1))).T))
    r = planck(cl)
    assert np.isclose(-r[:613] @ r[:613] / 2, -291.33481235418026, atol=1.0e-7, rtol=0)
    assert np.isclose(-r @ r / 2, -293.95586501795134, atol=1.0e-7, rtol=0)
    print("Plik + lowTT regression OK", r @ r)
