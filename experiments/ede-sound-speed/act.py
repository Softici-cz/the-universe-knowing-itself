"""ACT DR6 validation at frozen cosmological parameters with two free calibrations.
The ACT numbers are kept separate from Planck+BAO because the sky and modes overlap.
"""

from model import make_pars
from scipy.linalg import cholesky, solve_triangular
from scipy.optimize import least_squares
import simall
import fitsio, camb, numpy as np
from pathlib import Path
import tarfile, hashlib, io


def actdata():
    f = Path("data/dr6_data_cmbonly.fits")
    if not f.exists():
        from urllib.request import urlopen

        raw = urlopen(
            "https://lambda.gsfc.nasa.gov/data/act/pspipe/sacc_files/dr6_data_cmbonly.tar.gz",
            timeout=40,
        ).read()
        if (
            hashlib.sha256(raw).hexdigest()
            != "3f057c2569211ada03759530b74848b322edc3d68d66b6b8c2db0679547dbbd8"
        ):
            raise ValueError("NASA file has changed")
        with tarfile.open(fileobj=io.BytesIO(raw), mode="r:gz") as archive:
            f.write_bytes(archive.extractfile("v1.0/dr6_data_cmbonly.fits").read())
    if (
        hashlib.sha256(f.read_bytes()).hexdigest()
        != "c887dc9178d81f5e5e0ce76eca0cd3c9f089056630ab78a1cc4bb28ff8751c29"
    ):
        raise ValueError("Unexpected ACT SACC checksum")
    with fitsio.FITS(str(f)) as hd:
        W = {hd[i].read_header()["SACCNAME"]: hd[i].read() for i in [3, 4, 5]}
        bands = [hd[i].read() for i in [7, 8, 9]]
        cov = hd[10].read().astype(float)
    obs = np.concatenate([b["value"] for b in bands])
    windows = []
    for b in bands:
        w = W[b["window"][0]]
        v = w["values"]
        weight = w["weight"][:, b["window_ind"]]
        keep = np.any(weight != 0, axis=1)
        assert np.allclose(weight.sum(axis=0), 1) and np.all(
            (b["ell"] >= 600) & (b["ell"] <= 6500)
        )
        windows.append((v[keep], weight[keep].T))
    return obs, windows, cholesky(cov, lower=True)


def act(dl):
    obs, W, L = actdata()
    band = np.concatenate([w @ dl[ls, i] for i, (ls, w) in enumerate(W)])
    powers = np.repeat(np.arange(3), 45)

    def r(y):
        pred = band / (y[0] ** 2 * y[1] ** powers)
        return solve_triangular(L, pred - obs, lower=True)

    s = least_squares(r, [1.0, 1.0], bounds=([0.5, 0.9], [1.5, 1.1]))
    return dict(
        chiACT=2 * s.cost,
        Aact=s.x[0],
        Pact=s.x[1],
        chiACT11=float(np.sum(r([1.0, 1.0]) ** 2)),
    )


def validate(x, mode=1):
    cp, ox = make_pars(*x[:11], n=1900, transition=x[12:] if len(x) == 15 else None)
    cp.set_for_lmax(6800, lens_potential_accuracy=mode, lens_output_margin=1300)
    cp.min_l_logl_sampling = 5000
    cp.set_accuracy(AccuracyBoost=1.1, lAccuracyBoost=1.15, lSampleBoost=1.2)
    cp.set_matter_power(
        redshifts=[1.0, 0.61, 0.51, 0.38, 0.0], kmax=2.5, nonlinear=False
    )
    if mode > 0:
        cp.NonLinear = camb.model.NonLinear_lens
    r = camb.get_results(cp)
    dl = r.get_total_cls(lmax=6500, CMB_unit="muK")[:, [0, 3, 1]]
    out = act(dl)
    out["DlowE"] = simall.score(dl[:, 2], x[11])
    out["S8_6500"] = r.get_sigma8()[-1] * (r.Params.omegam / 0.3) ** 0.5
    return out


def task(pair):
    a, b = pair
    return dict(model=a, **validate(b, 4))


if __name__ == "__main__":
    import sys, pandas as pd
    from joint import labels, ProcessPoolExecutor, nw

    actdata()
    simall.table()
    prof = pd.read_csv("profiles.csv")
    jobs = []
    for _, a in prof.iterrows():
        if len(sys.argv) > 1 and a.model not in sys.argv[1:]:
            continue
        x = a[
            labels + (["s2", "ratio", "m"] if a.model.startswith(("v_", "w_")) else [])
        ].to_numpy(dtype=float)
        path = Path("validation_" + a.model + ".csv")
        if (
            path.exists()
            and pd.read_csv(path).run[0] == a.run
            and not a.model.startswith("w_")
        ):
            continue
        jobs.append((a.model, x))
    with ProcessPoolExecutor(min(nw, 3)) as pool:
        for out in pool.map(task, jobs):
            row = prof.loc[prof.model == out["model"]].iloc[0]
            print(row.run, out, flush=True)
            out.update(run=row.run, DwithEE=row.D - row.Dtau + out["DlowE"])
            pd.DataFrame([out]).to_csv("validation_" + row.model + ".csv", index=False)
    frames = [pd.read_csv(x) for x in Path(".").glob("validation_*.csv")]
    pd.concat(frames, ignore_index=True).sort_values("model").to_csv(
        "act.csv", index=False
    )
