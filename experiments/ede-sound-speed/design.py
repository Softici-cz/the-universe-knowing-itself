"""Coordinates for continuous-parameter importance sampling and numerical optimization."""

from joint import *
from scipy.stats import qmc

b0 = points["baseR"].copy()
t0 = 1.04138
# theta, omega_c, omega_b, ns, log amplitude, tau, cal
i0 = np.array([0, 1, 2, 8, 9, 10, 11])
sc = np.array([0.00031, 0.0011, 0.00015, 0.004, 0.014, 0.009, 0.0025])
cent = b0[i0].copy()
cent[0] = t0


def coord(s):
    # unit cube to (p,log q,log zc,c^2_s) with flat priors in these coordinates
    p, q, z, cs = s
    return [1500 * (20000 / 1500) ** z, 4.0 + 2 * p, 0.6 * (25 / 0.6) ** q, cs]


def cube(x):
    return np.array(
        [
            (x[5] - 4) / 2,
            np.log(x[6] / 0.6) / np.log(25 / 0.6),
            np.log(x[4] / 1500) / np.log(20000 / 1500),
            x[7],
        ]
    )


def inverse(x, d):
    tmp = x[i0].copy()
    tmp[0] = d[0]
    tail = (
        [x[12], np.log10(x[13] * 10) / 2, np.log(x[14] / 0.5) / np.log(24)]
        if len(x) == 15
        else []
    )
    return np.r_[cube(x), d[6], (tmp - cent) / sc, tail]


def to_x(y, deriv=False):
    # F = true peak fraction. Fixed-point steps use CAMB's actual neutrino background.
    s, F, A = y[:4], y[4], y[5:12]
    x = b0.copy()
    t = cent + sc * A
    x[i0] = t
    x[4:8] = coord(s)
    x[0] = 68.43
    if F > 0:
        ref, _ = model.make_pars(*x[:11])
        bg = camb.get_background(ref, no_thermo=True)
        a = 1 / (1 + x[4])
        fa = ((1 + a ** x[6]) / (2 * a ** x[6])) ** (x[5] / x[6])

        # Solve Fpeak for a trial Omega_X in a flat background via max((f-1)/E^2)
        def ratio(zl):
            z = np.exp(zl)
            f = ((1 + a ** x[6]) / ((1 + z) ** (-x[6]) + a ** x[6])) ** (x[5] / x[6])
            return (f - 1.0) * (x[0] / bg.hubble_parameter(z)) ** 2

        pk = -model.minimize_scalar(
            lambda t: -ratio(t), bounds=(np.log(50.0), np.log(2e5)), method="bounded"
        ).fun
        ox = (F / (1 - F)) / pk
        x[3] = ox * fa / ((bg.hubble_parameter(x[4]) / x[0]) ** 2 + ox * (fa - 1.0))
    else:
        x[3] = 0.0
    # Solve theta in H0 by secant method. Keep Jacobian for flat-H0 target.
    slope = 0.00298
    for j in range(7):
        bg, d, ox = model.background(x[:11], n=1000)
        tcur = d["thetastar"]
        if j > 0 and abs(x[0] - hprev) > 1.0e-5:
            slope = (tcur - tprev) / (x[0] - hprev)
        if abs(tcur - t[0]) < 2.0e-8:
            break
        tprev = tcur
        hprev = x[0]
        x[0] = np.clip(hprev + (t[0] - tcur) / slope, 51, 95)
        if abs(hprev - x[0]) < 1e-10:
            break
    if len(y) == 15:
        x = np.r_[x, y[12], 10 ** (2 * y[13] - 1), 0.5 * 24 ** y[14]]
    if not deriv:
        return x
    # More accurate derivative when secant steps are dominated by recombination solver noise
    xt = x.copy()
    xt[0] += 0.08
    _, dt, _ = model.background(xt[:11], n=1000)
    return x, 0.00298 * 0.08 / (dt["thetastar"] - tcur)


def yy(s, F, u=None):
    if u is None:
        u = np.zeros(7)
    return np.r_[s[:4], F, u, s[4:]]


def default(F):
    return F * np.array([-0.008, 0.151, 0.006, 0.219, 0.209, 0, 0]) / sc


def vector(y):
    return to_x(y)
