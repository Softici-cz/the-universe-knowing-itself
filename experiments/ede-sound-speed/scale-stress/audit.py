"""Recompute checks and comparative tables from exported results, without CAMB."""

from pathlib import Path
import json
import pandas as pd
import numpy as np
from scipy.special import logsumexp

blocks = ["cmb", "bao", "lens", "growth", "pri"]
modes = ["free", "high", "box", "pair"]
nested = {
    "time": ["time"],
    "stress": ["time", "stress"],
    "scale": ["time", "scale"],
    "both": ["time", "scale", "stress", "both"],
}


def check_models(d):
    assert np.allclose(d.S8, d.sig8 * np.sqrt(d.Om / 0.3), atol=1.0e-9, rtol=1.0e-9)
    assert np.allclose(d.hrd, d.h0 * d.rd / 100, atol=1.0e-8)
    assert np.allclose(d.D, d[blocks].sum(axis=1), rtol=1.0e-10, atol=1.0e-7)
    assert d.eps.between(-1, 1).all() and d.kt.between(0.0049999, 0.500001).all()
    assert (
        d[["cs2", "s2", "s3", "s4"]]
        .apply(lambda col: col.between(-1.0e-9, 1 + 1.0e-9).all())
        .all()
    )
    assert d.fmax.between(0, 0.18001).all() and d.tau.between(0.019999, 0.120001).all()
    if "mode" in d.columns:
        assert np.allclose(d.pri, d.Dtau + d.Dgain)
        assert np.allclose(
            d.loc[d["mode"].isin(["pair", "high"]), "h0"], 73.5, rtol=0, atol=1.0e-8
        )
        assert np.allclose(d.loc[d["mode"] == "pair", "S8"], 0.79, rtol=0, atol=2.0e-6)
        b = d.loc[d["mode"] == "box"]
        assert b.h0.between(72.69, 74.31).all() and b.S8.between(0.778, 0.802).all()


def comparatives(p):
    rows = []
    for fam, group in p.groupby("family"):
        for reference in ["free", "high"]:
            r = group[group["mode"] == reference].iloc[0]
            for i, t in group.iterrows():
                dif = {
                    k: t[k] - r[k]
                    for k in blocks
                    + ["D", "DwithEE", "chiACT", "h0", "S8", "Om", "sig8", "rd"]
                }
                assert abs(dif["D"] - sum(dif[k] for k in blocks)) < 1e-6
                rows.append(
                    dict(family=fam, trial=t["mode"], reference=reference, **dif)
                )
    pd.DataFrame(rows).to_csv("deltas.csv", index=False)
    m = pd.read_csv("../des_moments.csv").set_index("quantity").loc[["Om", "S8"]]
    c = m[["cov_with_Om", "cov_with_S8"]].values
    delta = p[["Om", "S8"]].values - m["mean"].values
    out = p[["family", "mode", "Om", "S8"]].copy()
    out["quadratic_distance_sq"] = np.sum(delta * (delta @ np.linalg.inv(c)), axis=1)
    out.to_csv("des_check.csv", index=False)
    ref = pd.read_csv("../profiles.csv").set_index("model")
    summary = []
    for family, key, dim in [
        ("LCDM", "l", 7),
        ("constant", "c", 12),
        ("previous", "v", 15),
        ("time", None, 15),
        ("scale", None, 18),
        ("stress", None, 16),
        ("both", None, 19),
    ]:

        def entry(m):
            if key is not None:
                return ref.loc[key + "_" + m]
            return p[(p.family == family) & (p["mode"] == m)].iloc[0]

        u, b, c, t = map(entry, modes)
        summary.append(
            dict(
                model=family,
                parameters=dim,
                H_free=u.h0,
                S_free=u.S8,
                S_at_H_target=b.S8,
                free=u.D,
                high=b.D,
                box=c.D,
                pair=t.D,
                gap_high=b.D - u.D,
                gap_box=c.D - u.D,
                gap_pair=t.D - u.D,
                cost_S_given_H=t.D - b.D,
            )
        )
    a = pd.DataFrame(summary)
    for k in ["free", "pair", "gap_pair"]:
        a["change_" + k + "_vs_time"] = a[k] - a.loc[a.model == "time", k].iloc[0]
    a.to_csv("comparison.csv", index=False)
    print(
        a[["model", "H_free", "S_free", "free", "high", "box", "pair", "gap_pair"]]
        .round(5)
        .to_string(index=False)
    )


def verify():
    p = pd.read_csv("profiles.csv")
    c = pd.read_csv("candidates.csv")
    w = pd.read_csv("wide.csv")
    s = pd.read_csv("sensitivity.csv").set_index("case")
    m = pd.read_csv("draws.csv.gz")
    t = pd.read_csv("focused.csv.gz")
    g = pd.read_csv("gravity.csv")
    r = pd.read_csv("repeat.csv")
    f = pd.read_csv("first_pass.csv")
    assert (
        len(p) == 16
        and len(m) == 512
        and len(t) == 256
        and len(c) >= 22
        and len(w) == 1
    )
    assert len(g) == 30 and g.err_rms.max() < 0.001
    assert abs(r.D_original - r.D_repeat).max() < 0.004
    for d in [p, c, w, m[m.jac > 0], t[t.jac > 0], f]:
        check_models(d)
    for d in [m, t]:
        valid = d.jac > 0
        lw = -0.5 * d.D[valid] + np.log(d.jac[valid]) - d.logq[valid] - np.log(0.18)
        assert np.allclose(lw, d.logw[valid], atol=1.0e-6, rtol=1.0e-9)
    assert np.allclose(
        m.weight, np.exp(m.logw - logsumexp(m.logw)), rtol=1.0e-7, atol=1.0e-9
    )
    assert abs(1 / np.sum(m.weight**2) - s.at["primary", "ESS"]) < 1.0e-6
    cols = ["wLocal", "wJoint", "wCheck"] + (["wBox"] if "wBox" in t else [])
    for col in cols:
        assert np.isclose(t[col].sum(), 1)
    for d in [p, w, f]:
        assert np.allclose(d.DwithEE, d.D - d.Dtau + d.DlowE)
        assert np.all(d.chiACT <= d.chiACT11 + 1e-6)
    assert (
        c.zc.between(1499.9999, 20000.0001).all()
        and c.q.between(0.599999, 25.00001).all()
    )
    assert (
        w.zc.between(1499.9999, 60000.0001).all()
        and w.q.between(0.299999, 25.00001).all()
    )
    for family, subset in nested.items():
        a = p[p.family == family].set_index("mode")
        assert sorted(a.index) == sorted(modes)
        for k, r0 in a.iterrows():
            allowed = {
                "free": modes,
                "high": ["high", "pair"],
                "box": ["box", "pair"],
                "pair": ["pair"],
            }[k]
            d0 = c[(c.kind.isin(subset)) & c["mode"].isin(allowed)]
            assert (
                r0.gap >= -1.0e-9
                and c.loc[c.tag == r0.tag, "mode"].iloc[0] == r0.source_mode
            )
            assert abs(r0.D - d0.D.min()) < 1.0e-8
            assert abs(r0.D - a.loc["free", "D"] - r0.gap) < 1.0e-8
    for _, row in f.iterrows():
        assert abs(c.loc[c.tag == row.tag, "D"].iloc[0] - row.D) < 1.0e-8
    mt = pd.read_csv("matter.csv").set_index("name")
    h = pd.read_csv("histories.csv.gz")
    power = pd.read_csv("power.csv.gz")
    assert len(mt) == 10 and len(power) == 251 and len(h) == 4 * 321
    for k in modes:
        row = p[(p.family == "both") & (p["mode"] == k)].iloc[0]
        assert abs(mt.loc[k, "S8"] - row.S8) < 0.0006
        assert abs(h.loc[h.name == k, "F"].max() - row.fmax) < 0.0001
    for k in ["free", "pair"]:
        assert np.ptp(mt[mt.index.str.startswith(k)].rd) < 0.0001
    comparatives(p)
    mvalid = m.loc[m.jac > 0]
    metrics = dict(
        n_main=len(m),
        n_valid=len(mvalid),
        n_targeted=len(t),
        n_profiles=len(p),
        n_candidates=len(c),
        n_gravity=len(g),
        max_repeat_D=abs(r.D_original - r.D_repeat).max(),
        max_weyl_rel_L2=g.err_rms.max(),
        max_abs_D_corrected_vs_fine=abs(c.corrected - c.D).max(),
        max_abs_S8_1_vs_fine=abs(c.S8_1 - c.S8).max(),
        max_abs_S8_6500_vs_fine=abs(p.S8_6500 - p.S8).max(),
        max_abs_S8_from_integral=abs(mt.S8 - mt.S8_int).max(),
        max_abs_F_proposed=abs(mvalid.fmax - mvalid.Fdraw).max(),
        max_abs_theta_proposed=abs(mvalid.H100thetastar - mvalid.theta_draw).max(),
        split_logZ_spread=abs(
            s.at["main121", "logZ_relative_constant"]
            - s.at["main221", "logZ_relative_constant"]
        ),
        max_weight=m.weight.max(),
        ESS=s.at["primary", "ESS"],
    )
    print(json.dumps(metrics, indent=2))
    Path("audit.json").write_text(json.dumps(metrics, indent=2) + "\n")


if __name__ == "__main__":
    verify()
