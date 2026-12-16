"""Cross-check S8 by direct integration and isolate each perturbation switch."""

from engine import *
from scipy.special import spherical_jn
from scipy.integrate import simpson


def power(task):
    name, x = task
    cp, ox = setup(x, 1800)
    cp.WantCls = False
    cp.set_matter_power(redshifts=[0.0], kmax=6.0, k_per_logint=16, nonlinear=False)
    cp.set_accuracy(AccuracyBoost=1.1)
    r = camb.get_results(cp)
    pk = r.get_matter_power_interpolator(
        nonlinear=False, hubble_units=False, k_hunit=False
    )
    k = np.geomspace(max(2.0e-5, pk.kmin), min(5.9, pk.kmax), 1501)
    P = pk.P(0.0, k)
    h = x[0] / 100.0
    R = 8 / h
    top = 3 * spherical_jn(1, k * R) / (k * R)
    integrand = k**3 / (2 * np.pi**2) * P * top**2
    sig = simpson(integrand, x=np.log(k)) ** 0.5
    calc = r.get_sigma8()[-1]
    om = r.Params.omegam
    S = sig * (om / 0.3) ** 0.5
    z = np.geomspace(150.0, 2.0e5, 321)[::-1]
    a = 1 / (1 + z)
    ac = 1 / (1 + x[4])
    F = (
        ox
        * ((1 + ac ** x[6]) / (a ** x[6] + ac ** x[6])) ** (x[5] / x[6])
        * (x[0] / r.hubble_parameter(z)) ** 2
    )
    hist = {"name": name, "z": z, "F": F}
    for v in (0.005, 0.02, 0.05, 0.1, 0.2):
        s, A, par, perp = coefficients(x, a, v)
        assert (
            np.min([s, par, perp]) >= -1.0e-10 and np.max([s, par, perp]) <= 1 + 1.0e-10
        )
        hist["s_" + str(v)] = s
        hist["A_" + str(v)] = A
    diag = dict(
        name=name,
        H0=x[0],
        Om=om,
        sig8=calc,
        sig_int=sig,
        S8=calc * (om / 0.3) ** 0.5,
        S8_int=S,
        k_peak=k[integrand.argmax()],
        rd=r.get_derived_params()["rdrag"],
    )
    output = dict(k=k[::6], P=P[::6], windowed=integrand[::6])
    print(name, calc, sig, S, flush=True)
    return diag, pd.DataFrame(hist), pd.DataFrame(output)


def make(tag):
    d = pd.read_csv("best.csv")
    jobs = []
    for mode in ("free", "high", "box", "pair"):
        a = d[(d["mode"] == mode) & (d.family == "both")]
        if len(a) == 0:
            continue
        row = a.iloc[0]
        if tag == "final":
            assert len(d) == 16
        x = row[PARS].to_numpy(dtype=float)
        jobs.append((mode, x.copy()))
        if mode in ("free", "pair"):
            for what in ("zero_shear", "equal_speeds", "both_off"):
                y = x.copy()
                if what != "equal_speeds":
                    y[18] = 0.0
                if what != "zero_shear":
                    y[15:17] = y[[7, 12]]
                jobs.append((mode + "_" + what, y))
    with ProcessPoolExecutor(min(nw, 4)) as pool:
        results = list(pool.map(power, jobs))
    stats = pd.DataFrame([u[0] for u in results])
    print(stats.round(6).to_string(index=False), flush=True)
    assert (stats.sig8 - stats.sig_int).abs().max() < 0.0006
    if tag == "final":
        stats.to_csv("matter.csv", index=False)
        history = pd.concat([u[1] for u in results if "_" not in u[0]["name"]])
        history.to_csv(
            "histories.csv.gz",
            index=False,
            compression={"method": "gzip", "mtime": 0},
            float_format="%.8g",
        )
        sample = {"k": results[0][2].k}
        for u, _, df in results:
            assert np.allclose(sample["k"], df.k)
            sample["P_" + u["name"]] = df.P
            sample["dvar_" + u["name"]] = df.windowed
        pd.DataFrame(sample).to_csv(
            "power.csv.gz",
            index=False,
            compression={"method": "gzip", "mtime": 0},
            float_format="%.9g",
        )


if __name__ == "__main__":
    make(sys.argv[1])
