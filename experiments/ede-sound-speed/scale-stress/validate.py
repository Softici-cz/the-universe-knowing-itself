"""Rescore selected coordinates with the original high-accuracy CAMB setup.
Use actual H0 and S8 in the saved table, not a local linear prediction.
"""

from profiles import *
from act import act, actdata
import simall


def fixed(x, mode):
    x = x.copy()
    if mode in ("pair", "high"):
        x[0] = 73.5
    if mode == "box":
        x[0] = np.clip(x[0], 72.692, 74.308)
    r, d = get(x, 4)
    if mode in ("box", "pair"):
        value = 0.79 if mode == "pair" else np.clip(d[4], 0.77805, 0.80195)
        if abs(d[4] - value) > 1.0e-9:
            x[9] += 2 * np.log(value / d[4])
            r, d = get(x, 4)
        assert abs(d[4] - value) < 2e-6
    assert (
        0.02 - 1.0e-10 <= x[10] <= 0.12 + 1.0e-10
        and 0.08 <= x[1] <= 0.20
        and 0.017 <= x[2] <= 0.03
        and 0.85 <= x[8] <= 1.15
        and 2.7 <= x[9] <= 3.4
    )
    rm, dm = get(x, 1)
    estimate = rm + correction(d[6])[:646]
    return dict(
        **dict(zip(PARS, x)),
        **dict(zip(dlabels, d)),
        **dict(zip(COLUMNS, fields(r))),
        D=r @ r,
        Dtau=r[-2] ** 2,
        Dgain=r[-1] ** 2,
        raw=rm @ rm,
        corrected=estimate @ estimate,
        S8_1=dm[4],
    )


def rescore(tag):
    name, kind, mode = tag.split("_")
    y, v, _ = read("opt_" + tag)
    out = fixed(physical(y), mode)
    return dict(tag=tag, kind=kind, mode=mode, proposal=objective(v), **out)


def benchmark(mode):
    row = prior.loc["v_" + mode]
    out = {
        p: row[p]
        for p in (PARS[:15] + dlabels + COLUMNS + ["D", "Dtau", "Dgain", "S8_1"])
    }
    return dict(
        tag="previous_time_" + mode,
        kind="time",
        mode=mode,
        **out,
        proposal=row.Dcorr,
        corrected=row.Dcorr,
        raw=row.D1,
        s3=row.cs2,
        s4=row.s2,
        kt=0.05,
        eps=0,
    )


def merge():
    modes = ["free", "high", "box", "pair"]
    a = pd.DataFrame([benchmark(m) for m in modes])
    checks = [pd.read_csv(x) for x in sorted(Path(".").glob("check_*.csv"))]
    df = pd.concat([a] + checks, ignore_index=True)
    df.to_csv("candidates.csv", index=False)
    out = []
    for kind, subset in [
        ("time", ["time"]),
        ("scale", ["time", "scale"]),
        ("stress", ["time", "stress"]),
        ("both", ["time", "scale", "stress", "both"]),
    ]:
        if not (df.kind == kind).any():
            continue
        for mode in modes:
            if not ((df.kind == kind) & (df["mode"] == mode)).any():
                continue
            # A restricted point also belongs to each less constrained problem.
            feasible = {
                "free": modes,
                "high": ["high", "pair"],
                "box": ["box", "pair"],
                "pair": ["pair"],
            }[mode]
            u = (
                df.loc[df.kind.isin(subset) & df["mode"].isin(feasible)]
                .sort_values("D")
                .iloc[0]
                .copy()
            )
            u["source_mode"] = u["mode"]
            u["mode"] = mode
            u["family"] = kind
            out.append(u)
    best = pd.DataFrame(out)
    best["gap"] = np.nan
    for kind, df0 in best.groupby("family"):
        if (df0["mode"] == "free").any():
            best.loc[best.family == kind, "gap"] = (
                df0.D.to_numpy() - df0.loc[df0["mode"] == "free"].D.iloc[0]
            )
    best.to_csv("best.csv", index=False)
    print(
        best[["family", "mode", "tag", "h0", "S8", "D", "gap", "eps", "kt"]]
        .round(5)
        .to_string(index=False),
        flush=True,
    )


def ready(pool, tags):
    for obj in pool.map(rescore, tags):
        pd.DataFrame([obj]).to_csv("check_" + obj["tag"] + ".csv", index=False)
        print("verified", obj["tag"], obj["D"], obj["S8"], flush=True)


def holdout(x):
    cp, ox = setup(x, 1900)
    cp.set_for_lmax(6800, lens_potential_accuracy=4, lens_output_margin=1300)
    cp.min_l_logl_sampling = 5000
    cp.set_accuracy(AccuracyBoost=1.1, lAccuracyBoost=1.15, lSampleBoost=1.2)
    cp.set_matter_power(
        redshifts=[1.0, 0.61, 0.51, 0.38, 0.0], kmax=2.5, nonlinear=False
    )
    cp.NonLinear = camb.model.NonLinear_lens
    r = camb.get_results(cp)
    dl = r.get_total_cls(lmax=6500, CMB_unit="muK")[:, [0, 3, 1]]
    out = act(dl)
    out["DlowE"] = simall.score(dl[:, 2], x[11])
    out["S8_6500"] = r.get_sigma8()[-1] * (r.Params.omegam / 0.3) ** 0.5
    return out


def held():
    actdata()
    simall.table()
    base = pd.read_csv("best.csv")
    d = base.drop_duplicates("tag")
    oldact = pd.read_csv("../act.csv").set_index("model")
    tags = []
    for _, t in d.iterrows():
        if t.tag.startswith("previous"):
            oldrow = oldact.loc["v_" + t.get("source_mode", t["mode"])]
            pd.DataFrame(
                [
                    dict(
                        tag=t.tag,
                        **{
                            j: oldrow[j]
                            for j in (
                                "chiACT",
                                "Pact",
                                "Aact",
                                "chiACT11",
                                "DlowE",
                                "S8_6500",
                            )
                        },
                    )
                ]
            ).to_csv("hold_" + t.tag + ".csv", index=False)
        elif not Path("hold_" + t.tag + ".csv").exists():
            tags.append(t.tag)
    with ProcessPoolExecutor(min(4, nw)) as pool:
        for tag, out in zip(
            tags,
            pool.map(
                holdout,
                [
                    d.loc[d.tag == tag, PARS].iloc[0].to_numpy(dtype=float)
                    for tag in tags
                ],
            ),
        ):
            pd.DataFrame([dict(tag=tag, **out)]).to_csv(
                "hold_" + tag + ".csv", index=False
            )
            print("ACT", tag, out["chiACT"], flush=True)
    hold = pd.concat([pd.read_csv("hold_" + k + ".csv") for k in d.tag])
    m = base.merge(hold, on="tag", validate="many_to_one")
    assert len(m) == len(base)
    m["DwithEE"] = m.D - m.Dtau + m.DlowE
    m.to_csv("profiles.csv", index=False)


if __name__ == "__main__":
    if sys.argv[1] == "hold":
        held()
    else:
        with ProcessPoolExecutor(min(nw, 4)) as pool:
            if sys.argv[1] == "watch":
                for mode in sys.argv[2:]:
                    while not Path("done_" + mode).exists():
                        time.sleep(5)
                    ready(
                        pool,
                        [
                            "full_" + k + "_" + mode
                            for k in ("time", "stress", "scale", "both")
                            if not Path(
                                "check_full_" + k + "_" + mode + ".csv"
                            ).exists()
                        ],
                    )
                    merge()
            else:
                ready(pool, sys.argv[2:])
        merge()
