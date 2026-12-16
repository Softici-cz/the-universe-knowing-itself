"""Cross-check exported numbers, weights, physical domains and stale file hazards."""

import numpy as np
import pandas as pd
from pathlib import Path
import json


def run():
    a = pd.read_csv("profiles.csv").set_index("model")
    m = pd.read_csv("multistart.csv")
    f = pd.read_csv("draws.csv.gz")
    h = pd.read_csv("focused.csv.gz")
    g = pd.read_csv("sensitivity.csv").set_index(["model", "case"])
    r = pd.read_csv("act.csv").set_index("model").loc[a.index]
    assert set(a.index) == {
        k + "_" + j for k in ["l", "c", "v"] for j in ["free", "high", "box", "pair"]
    } | {"w_pair"}
    assert np.all(a.run == r.run)
    assert np.allclose(a.D, m.groupby("model").D.min().loc[a.index], atol=1e-8, rtol=0)
    assert len(f) == 1152 and len(h) == 384 and len(m) >= 19
    blocks = ["cmb", "bao", "lens", "growth", "pri"]
    for d in [m, f[f.jac > 0], h[h.jac > 0]]:
        assert np.allclose(d.S8, d.sig8 * np.sqrt(d.Om / 0.3), rtol=1.0e-8, atol=1.0e-9)
        assert np.allclose(d.D, d[blocks].sum(axis=1), rtol=1.0e-10)
        assert np.allclose(d.hrd, d.rd * d.h0 / 100, rtol=1.0e-8)
        assert np.all((d.cs2 >= 0) & (d.cs2 <= 1) & (d.s2 >= 0) & (d.s2 <= 1))
        assert np.all((d.fmax >= 0) & (d.fmax <= 0.18001))
        assert np.all((d.tau >= 0.02 - 1.0e-9) & (d.tau <= 0.12 + 1.0e-9))
    for k, df in f.groupby("model"):
        assert np.isclose(df.weight.sum(), 1)
        assert np.isclose(1 / np.sum(df.weight**2), g.loc[(k, "primary"), "ESS"])
    for k in ["w_local", "w_both", "w_box"]:
        assert np.isclose(h[k].sum(), 1)
    for key, row in a.iterrows():
        if key.endswith(("_pair", "_high")):
            assert abs(row.h0 - 73.5) < 1e-8
        if key.endswith("_pair"):
            assert abs(row.S8 - 0.79) < 1e-6
        if key.endswith("_box"):
            assert abs(row.h0 - 73.5) <= 0.81 and abs(row.S8 - 0.79) <= 0.012
        if key.startswith("v_"):
            assert row.D <= a.loc["c_" + key[2:], "D"] + 1.0e-7
    assert np.allclose(a.D - a.Dtau + r.DlowE, r.DwithEE)
    # Export differences within model for correct referencing of the observations.
    deltas = []
    for key, row in a.iterrows():
        ref = "v_free" if key == "w_pair" else key[0] + "_free"
        dx = (row[blocks + ["D"]] - a.loc[ref, blocks + ["D"]]).to_dict()
        deltas.append(
            dict(
                model=key,
                reference=ref,
                **dx,
                ACT=r.loc[key, "chiACT"] - r.loc[ref, "chiACT"],
                SimAll_total=r.loc[key, "DwithEE"] - r.loc[ref, "DwithEE"],
            )
        )
    pd.DataFrame(deltas).to_csv("deltas.csv", index=False)
    metrics = dict(
        n_main=len(f),
        n_focused=len(h),
        n_box_hits=int(h.loc[h.batch.str.contains("box"), "in_box"].sum()),
        n_profiles=len(a),
        n_candidates=len(m),
        max_abs_f_error=max(abs(f.fmax - f.Fdraw)[f.jac > 0]),
        max_abs_theta100_error=max(abs(f.H100thetastar - f.theta_draw)[f.jac > 0]),
        max_abs_S8_error=max(abs(a.S8 - a.S8_1)),
        max_abs_S8_error_ACT=max(abs(a.S8 - r.S8_6500)),
        max_abs_score_shift=max(abs(a.D - a.Dcorr)),
        max_abs_score_shift_variable=max(
            abs((a.D - a.Dcorr)[a.index.str.startswith("v_")])
        ),
        Z_variable_over_constant=float(
            np.exp(
                g.loc[("v", "primary"), "logZ_relative_constant"]
                - g.loc[("c", "primary"), "logZ_relative_constant"]
            )
        ),
        Z_LCDM_over_variable=float(
            1 / g.loc[("v", "primary"), "Zratio_to_LCDM_primary"]
        ),
    )
    print(metrics)
    Path("audit.json").write_text(json.dumps(metrics, indent=2) + "\n")


if __name__ == "__main__":
    run()
