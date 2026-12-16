"""DES Y6 released posterior, used for a diagnostic in Omega_m and S8 only.
This file does not convert an LCDM posterior into an EDE likelihood.
"""

import numpy as np, pandas as pd, hashlib
from pathlib import Path
from urllib.request import urlopen
from scipy.special import softmax

FILE = "fixmnu_32pt_wolensbin2_lin_lcdm_DV0728_R0909.txt"
URL = (
    "https://desdr-server.ncsa.illinois.edu/despublic/y6a2_files/y6_key/chains_release/"
    + FILE
)
SHA = "e253e10563db9886eab81b5df0a3ce636c5842246bd807854a8cc27ab37dd433"


def read():
    f = Path("data/des_fixedmnu.txt")
    if not f.exists():
        f.write_bytes(urlopen(URL, timeout=1400).read())
    assert hashlib.sha256(f.read_bytes()).hexdigest() == SHA
    names = f.open().readline()[1:].strip().lower().split()
    ids = [
        names.index(i)
        for i in [
            "cosmological_parameters--omega_m",
            "cosmological_parameters--sigma_8",
            "cosmological_parameters--s_8",
            "log_weight",
        ]
    ]
    om, s8, S, lw = np.loadtxt(f, unpack=True, usecols=ids)
    keep = np.isfinite([om, s8, S, lw]).all(axis=0)
    w = softmax(lw[keep])
    assert np.max(abs((S - s8 * np.sqrt(om / 0.3))[keep])) < 1.0e-6
    return np.c_[om[keep], S[keep]], w


def summary():
    x, w = read()
    mu = w @ x
    cov = np.cov(x.T, aweights=w, ddof=0)
    print("DES Y6 fixed mnu", len(w), "effective", 1.0 / (w @ w), mu, cov, flush=True)
    records = []
    for j, key in enumerate(["Om", "S8"]):
        order = np.argsort(x[:, j])
        lo, m, hi = np.interp([0.16, 0.5, 0.84], np.cumsum(w[order]), x[order, j])
        records.append(
            dict(
                quantity=key,
                N=len(w),
                ESS=1.0 / (w @ w),
                mean=mu[j],
                lo68=lo,
                med=m,
                hi68=hi,
                std=cov[j, j] ** 0.5,
                cov_with_Om=cov[j, 0],
                cov_with_S8=cov[j, 1],
            )
        )
    pd.DataFrame(records).to_csv("des_moments.csv", index=False)
    if Path("profiles.csv").is_file():
        a = pd.read_csv("profiles.csv")[["model", "Om", "S8"]]
        delta = a[["Om", "S8"]].values - mu
        a["quadratic_distance_sq"] = np.sum(
            delta * (delta @ np.linalg.inv(cov)), axis=1
        )
        a.to_csv("des_check.csv", index=False)
        print(a.round(5).to_string(index=False))


if __name__ == "__main__":
    summary()
