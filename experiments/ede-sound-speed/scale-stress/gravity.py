"""Numerically differentiate the Weyl history and check CAMB's actual ISW source."""

from engine import *
from camb import symbolic as sym
from sympy import diff
from scipy.interpolate import CubicSpline


def run(name, x):
    cp, ox = setup(x, 1600)
    cp.set_for_lmax(2600)
    bg = camb.get_background(cp)
    eta = np.linspace(12, 510, 1201)
    k = np.array([0.005, 0.02, 0.08, 0.2, 0.4])
    v = bg.get_time_evolution(
        k, eta, vars=["a", sym.phi, diff(sym.phi, sym.t)], lAccuracyBoost=3
    )
    assert np.isfinite(v).all()
    data = []
    for stride in (2, 1):
        times = eta[::stride]
        full = v[:, ::stride, :]
        num = CubicSpline(times, full[:, :, 1], axis=1)(times, 1)[:, 5:-5]
        der = full[:, 5:-5, 2]
        for j, K in enumerate(k):
            norm = np.linalg.norm(der[j])
            delta = num[j] - der[j]
            data.append(
                dict(
                    test=name,
                    k=K,
                    deta=times[1] - times[0],
                    err_rms=np.linalg.norm(delta) / norm,
                    err_peak=max(abs(delta)) / max(abs(der[j])),
                    phi_min=full[j, :, 1].min(),
                    phi_max=full[j, :, 1].max(),
                )
            )
    return data


if __name__ == "__main__":
    samples = {"base": initial("v_pair")}
    for e in [-0.6, 0.6]:
        x = initial("v_pair", kt=0.06, eps=e)
        x[15:17] = [0.63, 0.37]
        samples["neg" if e < 0 else "pos"] = x
    rows = []
    for name, x in samples.items():
        rows.extend(run(name, x))
        print(name, rows[-1], flush=True)
    t = pd.DataFrame(rows)
    t.to_csv("gravity.csv", index=False)
    print(t.groupby(["test", "deta"]).err_rms.max(), flush=True)
