"""Weighted posterior, prior checks, evidence ratios and targeted quadrature."""

from integrator import *
from summarize import summarize, quantile


def draws(name):
    t = np.load(name + ".npz")
    x, jac, r, d = np.split(t["o"], [19, 20, 666], axis=1)
    f = t["y"][:, 4]
    cal = r + correction(f)[:, :646]
    df = pd.DataFrame(np.c_[x, d, fields(cal)], columns=PARS + dlabels + COLUMNS)
    df["D"] = np.sum(cal**2, axis=1)
    df["D1"] = np.sum(r**2, axis=1)
    df["tau_D"] = cal[:, -2] ** 2
    df["Fdraw"] = f
    df["theta_draw"] = cent[0] + t["y"][:, 5] * sc[0]
    df["logq"] = t["q"]
    df["jac"] = jac.ravel()
    df["batch"] = name
    df["row"] = np.arange(len(df))
    df["delta"] = df.s2 - df.cs2
    df["delta_high"] = df.s4 - df.s3
    df["contrast_early"] = df.s3 - df.cs2
    df["contrast_late"] = df.s4 - df.s2
    df["zsound"] = (df.zc + 1) / df.ratio - 1
    for where, a in [("peak", 1 / (df.zmax + 1)), ("drag", 1 / 1060.0)]:
        low = model.sound(a, df.cs2, df.s2, df.ratio, df.m, df.zc)
        high = model.sound(a, df.s3, df.s4, df.ratio, df.m, df.zc)
        s = low + (high - low) * 0.05**2 / (0.05**2 + df.kt**2)
        df["s_" + where] = s
        df["A_" + where] = df.eps * s * (1 - s)
    df["in_box"] = (
        ((df.h0 - 73.5).abs() <= 0.81000001)
        & ((df.S8 - 0.790).abs() <= 0.01200001)
        & (df.jac > 0)
    )
    df["Dlocal"] = ((df.h0 - 73.5) / 0.81) ** 2
    df["Ddes"] = ((df.S8 - 0.789) / 0.012) ** 2
    df["logw"] = (
        -0.5 * df.D + np.log(df.jac.where(df.jac > 0, 1.0)) - df.logq - np.log(0.18)
    )
    df.loc[df.jac <= 0, "logw"] = -np.inf
    return df


EXTRA = [
    "s3",
    "s4",
    "kt",
    "eps",
    "A_peak",
    "A_drag",
    "contrast_early",
    "contrast_late",
    "delta_high",
    "hrd",
]


def main(final):
    rec = []
    intervals = []

    def add(d, case, change=0):
        row, q, w = summarize(d, "v", case, change)
        row.update(
            model="both",
            P_eps_pos=w @ (d.eps > 0),
            P_high_fall=w @ (d.delta_high < 0),
            Nbox=int(d.in_box.sum()),
            ESSbox=0
            if not d.in_box.any()
            else (w @ d.in_box) ** 2 / max(1e-300, (w * w) @ d.in_box),
        )
        rec.append(row)
        for k in EXTRA:
            m = w @ d[k]
            q.append(
                dict(
                    case=case,
                    par=k,
                    mean=m,
                    sd=(w @ (d[k] - m) ** 2) ** 0.5,
                    **dict(
                        zip(
                            ["lo95", "lo68", "median", "hi68", "hi95"],
                            quantile(d[k], w),
                        )
                    ),
                )
            )
        for qi in q:
            qi["model"] = "both"
        intervals.extend(q)
        return w

    pool = []
    for name in ["main121", "main221"]:
        if not final and not Path(name + ".npz").exists():
            continue
        d = draws(name)
        if final:
            assert len(d) == 256
        add(d, name)
        pool.append(d)
    m = pd.concat(pool, ignore_index=True)
    m["weight"] = add(m, "primary")
    add(m, "raw_precision", 0.5 * (m.D - m.D1))
    add(m, "broad_tau", 0.5 * (m.tau_D - ((m.tau - 0.055) / 0.016) ** 2))
    add(m, "lower_tau", 0.5 * (m.tau_D - ((m.tau - 0.05) / 0.008) ** 2))
    add(m, "DES_summary", -0.5 * m.Ddes)
    for k in ("growth", "lens", "bao"):
        add(m, "no_" + k, 0.5 * m[k])
    for name, ok in [
        ("eps_positive", m.eps > 0),
        ("eps_negative", m.eps < 0),
        ("eps_narrow", abs(m.eps) < 0.5),
        ("kt_low", m.kt < 0.05),
        ("kt_high", m.kt >= 0.05),
    ]:
        add(m, name, np.where(ok, np.log(2.0), -np.inf))
    ok = (m[["cs2", "s2", "s3", "s4"]] >= 0.25).all(axis=1)
    add(m, "all_s_above_025", np.where(ok, -4 * np.log(0.75), -np.inf))
    focused = []
    for name, tag in [("focus_local_398_128", "local"), ("focus_box_457_128", "box")]:
        if not final and not Path(name + ".npz").exists():
            continue
        d = draws(name)
        if final:
            assert len(d) == 128
        if tag == "local":
            d["wLocal"] = add(d, "targeted_local", -0.5 * d.Dlocal)
            d["wJoint"] = add(d, "targeted_joint", -0.5 * (d.Dlocal + d.Ddes))
        else:
            d["wCheck"] = add(d, "joint_from_box_proposal", -0.5 * (d.Dlocal + d.Ddes))
            if d.in_box.sum() >= 2:
                d["wBox"] = add(d, "targeted_box", np.where(d.in_box, 0.0, -np.inf))
                ref = next(r for r in rec if r["case"] == "primary")
                rec[-1]["mass_vs_primary"] = np.exp(
                    rec[-1]["logZ_relative_constant"] - ref["logZ_relative_constant"]
                )
        focused.append(d)
    a = pd.DataFrame(rec)
    print(
        a[
            [
                "case",
                "N",
                "ESS",
                "logZ_relative_constant",
                "maxwt",
                "P_eps_pos",
                "P72",
                "Pbox",
                "ESSbox",
                "h0_med",
                "S8_med",
            ]
        ]
        .round(5)
        .to_string(index=False),
        flush=True,
    )
    if final:
        a.to_csv("sensitivity.csv", index=False)
        pd.DataFrame(intervals).to_csv("intervals.csv", index=False)
        for name, df in [
            ("draws", m),
            ("focused", pd.concat(focused, ignore_index=True)),
        ]:
            df.to_csv(
                name + ".csv.gz",
                index=False,
                compression={"method": "gzip", "mtime": 0},
                float_format="%.13g",
            )
        prev = pd.read_csv("../sensitivity.csv")
        table = pd.concat([prev, a], ignore_index=True)
        table = table.loc[
            table.case == "primary",
            [
                "model",
                "N",
                "ESS",
                "logZ_relative_constant",
                "maxwt",
                "h0_med",
                "S8_med",
            ],
        ]
        table["dlogZ_vs_time"] = (
            table.logZ_relative_constant
            - table.loc[table.model == "v", "logZ_relative_constant"].iloc[0]
        )
        table["dlogZ_vs_LCDM"] = (
            table.logZ_relative_constant
            - table.loc[table.model == "l", "logZ_relative_constant"].iloc[0]
        )
        table.to_csv("evidence.csv", index=False)


if __name__ == "__main__":
    main("final" in sys.argv)
