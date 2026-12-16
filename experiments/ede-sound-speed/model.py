"""Smooth transition EDE fluid in flat cosmology with a cosmological constant."""

import os

for key in ["OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"]:
    os.environ[key] = "1"
import numpy as np
from scipy.optimize import minimize_scalar
import sys
from prepare_solver import SRC

stock = os.environ.get("EDE_STOCK", "0") == "1"
if not stock:
    sys.path.insert(0, str(SRC))
import camb

if camb.__version__ != "2.0.5" or (
    not stock and not hasattr(camb.dark_energy.DarkEnergyFluid(), "cs2_final")
):
    raise ImportError("Run prepare_solver.py in a clean Python process first")


def sound(a, s1, s2, ratio, m, zc):
    """Rest-frame squared speed in units of c squared."""
    return s1 + (s2 - s1) / (1 + (ratio / ((1 + zc) * np.asarray(a))) ** m)


def make_pars(
    h0,
    wc,
    wb,
    fc,
    zc,
    p,
    q,
    cs2,
    ns=0.9649,
    lnA=3.044,
    tau=0.0544,
    n=1100,
    transition=None,
):
    cp = camb.set_params(
        H0=h0,
        omch2=wc,
        ombh2=wb,
        As=1.0e-10 * np.exp(lnA),
        ns=ns,
        omk=0,
        tau=tau,
        mnu=0.06,
    )
    if fc == 0:
        return cp, 0.0
    ref = camb.get_background(cp, no_thermo=True)
    ac = 1 / (zc + 1)
    # Omega_X0 from F_X(ac), analytically accounting for the shift in Omega_Lambda
    ratio = (1 + ac**q) ** (p / q) / (2 * ac**q) ** (p / q)
    ox = fc * (ref.hubble_parameter(zc) / h0) ** 2 / (ratio * (1 - fc) + fc)
    ol = ref.get_Omega("de") - ox
    a = np.geomspace(1.0e-9, 1, n)
    xa = ox * ((1 + ac**q) / (a**q + ac**q)) ** (p / q)
    w = -1 + (p / 3) * (a**q / (a**q + ac**q)) * (xa / (xa + ol))
    fluid = camb.dark_energy.DarkEnergyFluid()
    fluid.set_params(cs2=cs2)
    if transition is not None:
        s2, ratio, m = transition
        if stock:
            raise RuntimeError("The stock solver cannot model a time-varying speed")
        if not (0 <= cs2 <= 1 and 0 <= s2 <= 1 and ratio > 0 and 0 < m <= 16):
            raise ValueError(transition)
        fluid.cs2_final = s2
        fluid.sound_a = ratio * ac
        fluid.sound_m = m
    fluid.set_w_a_table(a, w)
    cp.DarkEnergy = fluid
    return cp, ox


def background(x, n=1100, transition=None):
    pars, ox = make_pars(*x, n=n, transition=transition)
    bg = camb.get_background(pars)
    d = bg.get_derived_params()
    return bg, d, ox


def peak(x, bg, ox):
    h0, wc, wb, fc, zc, p, q = x[:7]
    if not fc:
        return 0.0, 0.0, 0.0
    ac = 1 / (zc + 1.0)

    def fx(z):
        return (
            ox
            * ((1 + ac**q) / ((1 / (1 + z)) ** q + ac**q)) ** (p / q)
            * (h0 / bg.hubble_parameter(z)) ** 2
        )

    m = minimize_scalar(
        lambda y: -fx(np.exp(y)), bounds=(np.log(50.0), np.log(2e5)), method="bounded"
    )
    return -m.fun, np.exp(m.x), fx(zc)
