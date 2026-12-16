"""Recompute the profiles with higher resolution, enforcing the targets explicitly."""

from optim import *


def vector_for(name):
    if name in ["l_free", "c_free", "c_high"]:
        row = pd.read_csv("anchors.csv").iloc[
            ["l_free", "c_free", "c_high"].index(name)
        ]
        return row[labels].to_numpy(dtype=float)
    return to_x(np.load("done_" + name + ".npy"))


def final(name):
    x = vector_for(name)
    mode = name.split("_")[1]
    if mode == "pair" or mode == "high":
        x[0] = 73.5
    elif mode == "box":
        x[0] = np.clip(x[0], 72.692, 74.308)
    r, d = get(x, 4)
    if mode == "pair" or mode == "box":
        target = 0.79 if mode == "pair" else np.clip(d[4], 0.77805, 0.80195)
        # Linear matter fluctuation amplitude scales exactly as sqrt(A_s).
        x[9] += 2 * np.log(target / d[4])
        r, d = get(x, 4)
        assert abs(d[4] - target) < 2e-6
    assert (
        0.02 <= x[10] <= 0.12
        and 0.08 < x[1] < 0.2
        and 0.017 < x[2] < 0.03
        and 0.85 < x[8] < 1.15
        and 2.7 < x[9] < 3.4
    )
    rm, dm = get(x, 1)
    est = rm + correction(d[6])
    xout = x if len(x) == 15 else np.r_[x, x[7], 1.0, 1.0]
    return dict(
        model="_".join(name.split("_")[:2]),
        run=name,
        **dict(zip(labels + ["s2", "ratio", "m"], xout)),
        **dict(zip(dlabels, d)),
        **dict(zip(["cmb", "bao", "lens", "growth", "pri"], fields(r))),
        D=r @ r,
        Dtau=r[-2] ** 2,
        Dgain=r[-1] ** 2,
        D1=rm @ rm,
        Dcorr=est @ est,
        S8_1=dm[4],
    )


def merge():
    files = sorted(Path(".").glob("check_*.csv"))
    a = pd.concat([pd.read_csv(x) for x in files], ignore_index=True)
    # The variable-speed family includes the exact constant-speed solution.
    # This avoids artificial score gaps when a search misses the nested limit.
    same = a[a.model.str.startswith("c_")].copy()
    same["model"] = "v_" + same.model.str[2:]
    same["run"] = same.model + "_equal"
    a = pd.concat([a, same], ignore_index=True)
    a.to_csv("multistart.csv", index=False)
    b = a.sort_values("D").drop_duplicates("model").sort_values("model")
    b.to_csv("profiles.csv", index=False)
    print(
        b[["run", "h0", "S8", "cs2", "s2", "p", "q", "fmax", "tau", "D", "Dcorr"]]
        .round(5)
        .to_string(index=False),
        flush=True,
    )


if __name__ == "__main__":
    names = sys.argv[1:]
    if names and names[0] == "watch":
        names = names[1:]
        n = 0
        while n < len(names):
            n = 0
            ready = []
            for name in names:
                if Path("check_" + name + ".csv").exists():
                    n += 1
                elif Path("done_" + name + ".npy").exists() or name in (
                    "l_free",
                    "c_free",
                    "c_high",
                ):
                    ready.append(name)
            if ready:
                with ProcessPoolExecutor(min(nw, 3)) as pool:
                    for row in pool.map(final, ready):
                        pd.DataFrame([row]).to_csv(
                            "check_" + row["run"] + ".csv", index=False
                        )
                        print("final", row["run"], row["D"], row["S8"], flush=True)
                merge()
            elif n < len(names):
                time.sleep(10)
    else:
        with ProcessPoolExecutor(min(nw, 3)) as pool:
            for row in pool.map(final, names):
                pd.DataFrame([row]).to_csv("check_" + row["run"] + ".csv", index=False)
    merge()
