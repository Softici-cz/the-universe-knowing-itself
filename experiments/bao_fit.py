"""Fit flat LCDM to the 13 public DESI DR2 BAO measurements.

Pass a folder containing the two pinned files. The script runs offline.
"""
from argparse import ArgumentParser
from hashlib import sha256
from io import BytesIO
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.optimize import least_squares


DIGEST = {
    "mean": "9ac154ab583ce759c0f7eef3c978c7c70a6ead2d18774caceadf1a350a640585",
    "cov": "252a143274c8a07c78694c119617d36594f6d7965d00319ca611c6ffb886e509",
}


def source(folder, name):
    path = folder / f"desi_gaussian_bao_ALL_GCcomb_{name}.txt"
    raw = path.read_bytes()
    if sha256(raw).hexdigest() != DIGEST[name]:
        raise ValueError(f"{path} differs from the specified DESI DR2 input")
    return raw


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    folder = parser.parse_args().folder
    lines = source(folder, "mean").decode().splitlines()
    rows = [line.split() for line in lines if line.strip() and not line.startswith("#")]
    measured = np.array([float(row[1]) for row in rows])
    cov = np.loadtxt(BytesIO(source(folder, "cov")))
    chol = np.linalg.cholesky(cov)

    def residual(parameters):
        omega_m, h_rd = parameters

        def inverse_e(z):
            return (1 + omega_m*((1+z)**3-1))**(-0.5)

        prediction = []
        for redshift, _, quantity in rows:
            z = float(redshift)
            dm = quad(inverse_e, 0, z)[0]
            dh = inverse_e(z)
            relative = {"DM_over_rs": dm, "DH_over_rs": dh,
                        "DV_over_rs": (dm*dm*z*dh)**(1/3)}
            prediction.append(2997.92458*relative[quantity]/h_rd)
        return np.linalg.solve(chol, measured-prediction)

    fit = least_squares(residual, [0.30, 101.5], bounds=([0.01, 10], [0.99, 1000]))
    if not fit.success:
        raise RuntimeError(fit.message)
    print(f"{len(rows)} measurements, {len(rows)-len(fit.x)} degrees of freedom")
    print(f"Omega_m = {fit.x[0]:.6f}")
    print(f"h r_d = {fit.x[1]:.6f} Mpc")
    print(f"chi^2 = {2*fit.cost:.6f}")


if __name__ == "__main__":
    main()
