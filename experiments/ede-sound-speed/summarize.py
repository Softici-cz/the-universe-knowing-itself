"""Weighted posterior, numerical and prior sensitivity. Independent of MCMC packages."""

from sample import *

xls = labels + ["s2", "ratio", "m"]
cols = ["cmb", "bao", "lens", "growth", "pri"]


def unpack(name):
    a = np.load(name + ".npz")
    x, jac, r, d = np.split(a["v"], [15, 16, 662], axis=1)
    f = a["y"][:, 4]
    cal = r + correction(f)
    df = pd.DataFrame(np.c_[x, d, fields(cal)], columns=xls + dlabels + cols)
    df["D"] = np.sum(cal**2, axis=1)
    df["D1"] = np.sum(r**2, axis=1)
    df["tau_D"] = cal[:, -2] ** 2
    df["Fdraw"] = f
    df["theta_draw"] = cent[0] + a["y"][:, 5] * sc[0]
    df["logq"] = a["lq"]
    df["jac"] = jac.ravel()
    df["batch"] = name
    df["row"] = np.arange(len(df))
    df["model"] = "l" if name == "base" else "c" if name.startswith("fit_c") else "v"
    df["delta"] = df.s2 - df.cs2
    df["zsound"] = (df.zc + 1) / df.ratio - 1
    df["s_peak"] = model.sound(1 / (df.zmax + 1), df.cs2, df.s2, df.ratio, df.m, df.zc)
    df["s_drag"] = model.sound(1 / 1060.0, df.cs2, df.s2, df.ratio, df.m, df.zc)
    df["in_box"] = (
        ((df.h0 - 73.5).abs() <= 0.81000001)
        & ((df.S8 - 0.790).abs() <= 0.01200001)
        & (df.jac > 0)
    )
    df["Dlocal"] = ((df.h0 - 73.5) / 0.81) ** 2
    df["Ddes"] = ((df.S8 - 0.789) / 0.012) ** 2
    df["logw"] = (
        -0.5 * df.D
        + np.log(df.jac.where(df.jac > 0, 1.0))
        - df.logq
        - (0 if name == "base" else np.log(0.18))
    )
    df.loc[df.jac <= 0, "logw"] = -np.inf
    return df


def quantile(x, w):
    i = np.argsort(np.asarray(x))
    a = np.asarray(x)[i]
    z = np.asarray(w)[i]
    keep = z > 0
    return np.interp(
        [0.025, 0.16, 0.50, 0.84, 0.975],
        (np.cumsum(z) - z * 0.5)[keep] / z.sum(),
        a[keep],
    )


def summarize(df, model_id, which="primary", shift=0):
    lw = np.array(df.logw + shift)
    lz = logsumexp(lw) - np.log(len(df))
    w = np.exp(lw - logsumexp(lw))
    ess = 1 / (w @ w)
    avg = lambda b: np.asarray(b, dtype=float) @ w
    cov = np.cov(df.h0, df.S8, aweights=w, ddof=0)
    row = dict(
        model=model_id,
        case=which,
        N=len(df),
        valid=sum(np.isfinite(lw)),
        ESS=ess,
        logZ_relative_constant=lz,
        maxwt=max(w),
        P72=avg(df.h0 >= 72),
        Pbox=avg(df.in_box),
        Pfall=avg(df.delta < 0),
        corr_H_S=cov[0, 1] / np.prod(np.diag(cov) ** 0.5),
    )
    q = []
    for p in [
        "h0",
        "S8",
        "Om",
        "sig8",
        "fmax",
        "zmax",
        "cs2",
        "s2",
        "ratio",
        "m",
        "delta",
        "s_peak",
        "s_drag",
        "zsound",
        "p",
        "q",
        "zc",
        "rd",
        "ns",
        "wc",
        "wb",
        "tau",
        "lnA",
        "gain",
        "age",
    ]:
        if (
            p in ["s2", "ratio", "m", "delta", "s_peak", "s_drag", "zsound"]
            and model_id != "v"
        ) or (model_id == "l" and p in ["fmax", "zmax", "cs2", "p", "q", "zc"]):
            continue
        qr = quantile(df[p], w)
        q.append(
            dict(
                model=model_id,
                case=which,
                par=p,
                mean=avg(df[p]),
                sd=avg((df[p] - avg(df[p])) ** 2) ** 0.5,
                **dict(zip(["lo95", "lo68", "median", "hi68", "hi95"], qr)),
            )
        )
        if p in ["h0", "S8", "fmax"]:
            row.update(
                {p + "_" + col: v for col, v in zip(["lo", "med", "hi"], qr[1:4])}
            )
    return row, q, w


def main(final):
    parts = [
        unpack(str(x.with_suffix("")))
        for x in sorted(Path(".").glob("fit_*.npz"))
        if ".part" not in x.name
    ]
    if Path("base.npz").exists():
        parts.append(unpack("base"))
    df = pd.concat(parts, ignore_index=True)
    records = []
    qr = []
    side = []

    def add(what, mode, d, z=0):
        a, b, w = summarize(d, what, mode, z)
        records.append(a)
        if mode in ("primary", "targeted_local", "targeted_both"):
            qr.extend(b)
        return w

    for kind, d in df.groupby("model"):
        w = add(kind, "primary", d)
        df.loc[d.index, "weight"] = w
        add(kind, "raw_precision", d, 0.5 * (d.D - d.D1))
        add(kind, "broad_tau", d, 0.5 * (d.tau_D - ((d.tau - 0.055) / 0.016) ** 2))
        add(kind, "lower_tau", d, 0.5 * (d.tau_D - ((d.tau - 0.05) / 0.008) ** 2))
        add(kind, "DES_summary", d, -0.5 * d.Ddes)
        for key in ["no_growth", "no_lens"]:
            add(kind, key, d, 0.5 * d[key[3:]])
        if kind != "l":
            ok = (d.cs2 >= 0.25) & (d.s2 >= 0.25)
            add(
                kind,
                "cs2_above_025",
                d,
                np.where(ok, -(2 if kind == "v" else 1) * np.log(0.75), -np.inf),
            )
        if kind == "v":
            for j, mask in zip(["fall", "rise"], [d.delta < 0, d.delta >= 0]):
                add(kind, j, d, np.where(mask, np.log(2.0), -np.inf))
            for name, b in d.groupby("batch"):
                add(kind, name, b)
        else:
            for j, b in d.groupby(d.row // 128):
                add(kind, "split%d" % j, b)
    out = pd.DataFrame(records)
    print(
        out[
            out.case.isin(
                ["primary", "fit_v_113_256", "fit_v_213_256", "fit_v_313_256"]
            )
        ][
            [
                "model",
                "case",
                "N",
                "ESS",
                "logZ_relative_constant",
                "maxwt",
                "Pfall",
                "P72",
                "Pbox",
                "h0_med",
                "S8_med",
            ]
        ]
        .round(5)
        .to_string(index=False),
        flush=True,
    )
    if final:
        assert len(df) == 1152
        ok = df.jac > 0
        print(
            "max errors in F and 100theta",
            np.max(abs((df.fmax - df.Fdraw)[ok])),
            np.max(abs((df.H100thetastar - df.theta_draw)[ok])),
        )
        df.to_csv(
            "draws.csv.gz", index=False, compression={"method": "gzip", "mtime": 0}
        )
        ref = out.loc[
            (out.model == "v") & (out.case == "primary"), "logZ_relative_constant"
        ].iloc[0]
        if Path("focal_box_785_128.npz").exists():
            for name in ["focal_local_532_128", "focal_box_785_128"]:
                d = unpack(name)
                assert len(d) == 128
                if "local" in name:
                    more = Path("focal_local_741_128.npz")
                    if more.exists() and len(np.load(more)["v"]) == 128:
                        d = pd.concat([d, unpack(more.stem)], ignore_index=True)
                    for nm, subset in d.groupby("batch"):
                        add("v", nm + "_local", subset, -0.5 * subset.Dlocal)
                        add(
                            "v",
                            nm + "_both",
                            subset,
                            -0.5 * (subset.Dlocal + subset.Ddes),
                        )
                    d["w_local"] = add("v", "targeted_local", d, -0.5 * d.Dlocal)
                    d["w_both"] = add(
                        "v", "targeted_both", d, -0.5 * (d.Dlocal + d.Ddes)
                    )
                else:
                    print("Box raw hits", sum(d.in_box))
                    if sum(d.in_box) > 1:
                        d["w_box"] = add(
                            "v", "targeted_box", d, np.where(d.in_box, 0, -np.inf)
                        )
                        records[-1]["Pbox"] = np.exp(
                            records[-1]["logZ_relative_constant"] - ref
                        )
                side.append(d)
            pd.concat(side, ignore_index=True).to_csv(
                "focused.csv.gz",
                index=False,
                compression={"method": "gzip", "mtime": 0},
            )
        out = pd.DataFrame(records)
        out["Zratio_to_LCDM_primary"] = np.exp(
            out.logZ_relative_constant
            - out.loc[
                (out.model == "l") & (out.case == "primary"), "logZ_relative_constant"
            ].iloc[0]
        )
        out.loc[
            ~out.case.isin(
                [
                    "primary",
                    "cs2_above_025",
                    "fit_v_113_256",
                    "fit_v_213_256",
                    "fit_v_313_256",
                    "split0",
                    "split1",
                ]
            ),
            "Zratio_to_LCDM_primary",
        ] = np.nan
        out.to_csv("sensitivity.csv", index=False)
        pd.DataFrame(qr).to_csv("intervals.csv", index=False)


if __name__ == "__main__":
    main("final" in sys.argv)
