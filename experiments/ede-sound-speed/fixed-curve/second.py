"""Secondary, fixed-coordinate cross-solver check. No fitting to this output."""

from engine import *

sys.path.insert(1, str(ROOT.parent))
import model
from model import camb
from observables import desi, planck as original_planck


def evaluate_camb(x):
    H, wb, wc, ns, lnA, tau, gain, F, alpha = x
    zc = 1 / at - 1
    e = float(np.clip(0.444 + 0.427 * alpha, 0, 1))
    params = [H, wc, wb, 0, zc, B, n, e, ns, lnA, tau]
    cp, _ = model.make_pars(*params)
    ref = camb.get_background(cp, no_thermo=True)
    ox = omega(x)
    params[3] = (
        ox * shape(at) / ((ref.hubble_parameter(zc) / H) ** 2 + ox * (shape(at) - 1))
    )
    cp, o = model.make_pars(*params, n=1800, transition=[0.444, 1.0, n])
    assert abs(o - ox) < 1e-14
    cp.set_for_lmax(
        3400, lens_potential_accuracy=2, nonlinear=False, lens_output_margin=800
    )
    cp.set_accuracy(AccuracyBoost=1.1, lAccuracyBoost=1.15, lSampleBoost=1.3)
    cp.set_matter_power(redshifts=[0.0], kmax=2.0, nonlinear=False)
    cp.NonLinear = camb.model.NonLinear_none
    res = camb.get_results(cp)
    cl = (
        res.get_total_cls(lmax=2508, raw_cl=True, CMB_unit="muK")[:, [0, 3, 1]]
        / gain**2
    )
    r = planck(cl)
    assert np.allclose(original_planck(cl), r, atol=2e-8)
    peak, zpeak, _ = model.peak(params, res, o)
    p = res.get_derived_params()
    sig = res.get_sigma8()[-1]
    om = res.Params.omegam
    return np.r_[
        r,
        desi(res),
        (tau - 0.054) / 0.007,
        (gain - 1.0) / 0.0025,
        (H - 73.04) / 1.04,
        peak,
        1 / (1 + zpeak) if F else 0.0,
        p["rdrag"],
        om,
        p["age"],
        ox,
        sig,
        sig * np.sqrt(om / 0.3),
    ]


if __name__ == "__main__":
    rows = []
    spectra = []
    for tag in [*refs.index, "constant", "constant_plus"]:
        x = start(tag.replace("constant", "X"))
        if tag.startswith("constant"):
            x[8] = 0.0
        r = evaluate_camb(x)
        row = record(x, r, tag.endswith("plus"))
        print(tag, row["score"], row["rd"], r[-1], flush=True)
        rows.append(dict(tag=tag, **row, sigma8=r[-2], S8=r[-1]))
        spectra.append(r)
    pd.DataFrame(rows).to_csv("camb_check.csv", index=False)
    np.save("camb_check.npy", spectra)
