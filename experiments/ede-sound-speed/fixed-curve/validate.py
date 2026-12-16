"""Numerical and arithmetic checks on the tracked tables, independent of solver installation."""

import json
from pathlib import Path
import pandas as pd
import numpy as np
from scipy.interpolate import PchipInterpolator


def frame(stem):
    return pd.read_csv(stem + ".csv")


def close(a, b, tol=3e-7):
    np.testing.assert_allclose(a, b, rtol=0, atol=tol)


def main():
    for name in [
        "replay",
        "camb_check",
        "baseline",
        "alpha",
        "continuous",
        "prof",
        "results",
        "joint",
        "frozen",
        "target",
        "steps_target",
        "confirm",
        "steps_confirm",
    ]:
        v = frame(name)
        plus = (
            v.plus
            if "plus" in v
            else (v.tag.str.endswith("_plus") if "tag" in v else 0)
        )
        close(v.D, v.cmb + v.bao + v.pri)
        close(v.local, ((v.H0 - 73.04) / 1.04) ** 2)
        close(v.pri, ((v.cal - 1) / 0.0025) ** 2 + ((v.tau - 0.054) / 0.007) ** 2)
        close(v.score, v.D + plus * v.local)
        if "S8" in v:
            close(v.S8, v.sigma8 * np.sqrt(v.Om / 0.30), 2e-6)
        assert (
            v.alpha.between(-0.444 / 0.427 - 1e-8, 0.556 / 0.427 + 1e-8).all()
            and v.Fmax.between(0, 0.15).all()
        )
    inp = frame("inputs").set_index("tag")
    r = frame("replay")
    a = frame("alpha")
    t = frame("results")
    l = frame("levels")
    u = frame("joint")
    v = frame("target")
    j = json.loads(Path("audit.json").read_text())
    close(j["ds_per_alpha"], 0.38076245136)
    assert len(t) == 8 and len(a) == 26 and len(l) == 4 and len(r) == 15
    for p in (0, 1, 2):
        df = r[r.prec == p].set_index("tag")
        close(df.loc[inp.index, "rd"], inp.rdref, 0.0001)
        close(df.loc[inp.index, "Fmax"], inp.Fref, 1e-6)
        close(df.loc["X", "rd"], df.loc["constant", "rd"], 1e-8)
        close(df.loc["X", "Fmax"], df.loc["constant", "Fmax"], 1e-10)
        if p == 0:
            close(df.loc[inp.index, "score"], inp.Dref, 0.20)
        for tag in ("X", "LCDM"):
            close(
                j["replay"][p]["T_" + tag] ** 2,
                df.loc[tag + "_plus", "score"] - df.loc[tag, "score"],
            )
    cam = frame("camb_check").set_index("tag")
    close(cam.loc[inp.index, "rd"], inp.rdref, 0.02)
    for m in t.model.unique():
        sel = t[t.model == m].set_index("plus").sort_index()
        close(sel["T"] ** 2, sel.score.iloc[1] - sel.score.iloc[0])
    for b in (False, True):
        grid = a[a.plus == b].sort_values("alpha")
        data = t[t.plus == b].set_index("model")
        close(grid.delta, grid.score - data.score["free"])
        assert (
            min(grid.delta) > -1e-7 and data.score["free"] <= data.score["curve"] + 1e-7
        )
        close(grid.loc[grid.alpha == 0, "score"].iloc[0], data.score["constant"])
        close(grid.loc[grid.alpha == 1, "score"].iloc[0], data.score["curve"])
        close(grid.alpha.iloc[[0, -1]], [-0.444 / 0.427, 0.556 / 0.427])
        for _, d in l[l.plus == b].iterrows():
            if d.bound_lo:
                continue
            close(PchipInterpolator(grid.alpha, grid.delta)(d.lo), d.dchi)
            match = u[(u.plus == b) & np.isclose(u.alpha, d.lo)]
            assert len(match) == 1
            close(match.delta.values[0], d.dchi, 0.12)
        assert len(u[(u.plus == b) & (u.test != "level")]) == 6
        df = frame("frozen")
        close(
            df[(df.prec == 1) & (df.plus == b)]
            .set_index("model")
            .loc[data.index, "score"],
            data.score,
        )
    close(v[v.lock].S8, 0.79, 1e-5)
    close(v[v.free].H0, 73.5)
    assert v.lock.sum() == 3 and len(v) == 7
    c = frame("confirm")
    assert len(c) == 3 and c.lock.sum() == 1
    close(c[c.lock].S8, 0.79, 1e-5)
    a0 = a[a.alpha == 0].set_index("plus")
    g = t[t.model == "free"].set_index("plus")
    fraction = (a0.local.loc[True] - g.local.loc[True]) / (
        a0.score.loc[True] - g.score.loc[True]
    )
    print("SH0ES contribution to gain", fraction)
    print(
        "OK | solver replays, score decomposition, profiles, thresholds, joint tests, growth, tension"
    )


if __name__ == "__main__":
    main()
