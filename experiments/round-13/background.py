"""Note 26. Retrospective shape fits using the pinned DESI files from note 05."""
from argparse import ArgumentParser
from io import BytesIO
from math import asinh, sqrt
from pathlib import Path
import sys

import numpy as np
from scipy.integrate import quad
from scipy.optimize import least_squares

# Reuse note 05's pinned file digests and raw-input convention.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from bao_fit import source


def inputs(folder):
    lines = source(folder, "mean").decode().splitlines()
    rows = [line.split() for line in lines if line.strip() and not line.startswith("#")]
    z = np.array([float(row[0]) for row in rows])
    values = np.array([float(row[1]) for row in rows])
    tags = np.array([row[2].split("_")[0] for row in rows])
    cov = np.loadtxt(BytesIO(source(folder, "cov")))
    if set(tags) != {"DM", "DH", "DV"} or cov.shape != (13, 13):
        raise ValueError("Unexpected data layout")
    return z, values, tags, cov


def bao(folder):
    z,values,tags,cov = inputs(folder)
    white = np.linalg.solve(np.linalg.cholesky(cov),np.eye(len(z)))
    y = white@values
    X = (1+z.max())**3
    nodes, weights = np.polynomial.legendre.leggauss(96)
    grid = z[:,None]*(1+nodes)/2

    def residual(e2, verify=False):
        dh = e2(z)**(-0.5)
        dm = (z/2)*(e2(grid)**(-0.5)@weights)
        if verify:
            np.testing.assert_allclose(dm,[quad(lambda t: 1/sqrt(e2(t)),0,u,epsabs=1e-12)[0] for u in z])
        vector = np.select([tags=="DM",tags=="DH",tags=="DV"],
                           [dm,dh,np.cbrt(z*dm**2*dh)],default=np.nan)
        x = white@vector
        amp = np.clip((x@y)/(x@x),2997.92458/1000,2997.92458/10)
        return y-amp*x, 2997.92458/amp

    def fit(model, init, bounds):
        trials = [least_squares(lambda v: residual(model(*v))[0],start,bounds=bounds,
                               ftol=2e-13,xtol=2e-13,gtol=2e-13,max_nfev=2000)
                  for start in init]
        result = min((r for r in trials if r.success),key=lambda r:r.cost)
        r,hr = residual(model(*result.x),verify=True)
        print(f"  {model.__name__:10}   h*r_d={hr:.6f} Mpc   chi2={r@r:.8f}   shape={result.x}")
        reference = {"lcdm": 10.271041, "power": 96.965522, "bounce": 10.101355}
        np.testing.assert_allclose(r@r, reference[model.__name__], atol=2e-5, rtol=0.)
        return result.x

    # q measures a fraction of the critical value at z_max and keeps E^2 positive.
    def lcdm(m):
        return lambda z: 1+m*((1+z)**3-1)
    def B_of(m,q):
        return q*(1+m*(X-1))/(X**2-1)
    def bounce(m,q):
        b = B_of(m,q)
        return lambda z: 1+m*((1+z)**3-1)-b*((1+z)**6-1)
    def power(n,q):
        b = q/(1+z.max())**n
        return lambda z: (1+z)**n*(1-b*(1+z)**n)/(1-b)
    print("13 correlated BAO measurements. Shape = m, (n,q) or (m,q).")
    m0, = fit(lcdm,[(0.3,)],([0.01],[0.99]))
    n,q = fit(power,[(n,q) for n in (0.05,1,2,3,6,11) for q in (0.001,0.5,0.98)],
              ([0.01,0],[12,0.999999]))
    print(f"  p = {1/n:.9f}   b = {q/(1+z.max())**n:.3g} (boundary limit)")
    # A numerical near-match noticed after fitting. The family fits badly even at its best.
    sigma = 13/8 - 15*asinh(1)/(8*sqrt(2))
    r, _ = residual(power(1/sigma,0), verify=True)
    print(f"  Post hoc check p=sigma and b=0, chi2={r@r:.8f}")
    m,q = fit(bounce,[(m,q) for m in (0.1,0.3,0.8) for q in (0.005,0.5,0.98)],
              ([0.01,0],[0.99,0.999999]))
    B = B_of(m,q)
    vacuum = 1-m+B
    ab = (2*B/(m+sqrt(m**2+4*B*vacuum)))**(1/3)
    print(f"  B={B:.10g}    epsilon={B*vacuum/m**2:.8g}    z_b={1/ab-1:.7f}")
    # Algebraic diagnostic on exact model predictions, not on noisy inverse distances.
    coef = np.polynomial.polynomial.polyfit((1+z[tags=="DH"])**3,bounce(m,q)(z[tags=="DH"]),2)
    np.testing.assert_allclose(-coef[0]*coef[2]/coef[1]**2, B*vacuum/m**2)
    rad, u = 9e-5,1091.
    bound = (1+m0*(u**3-1)+rad*(u**4-1))/(u**6-1)
    w = 1+max(z)
    delta = bound*(w**6-1)/(1+m0*(w**3-1)+rad*(w**4-1))
    print("  Necessary for z=1090 with radiation. No CMB fit.")
    print(f"  B <= {bound:.6g}, direct fractional change in H(2.33) <= {delta/(1+sqrt(1-delta)):.6g}")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="directory with the two DESI DR2 files")
    bao(parser.parse_args().folder)
