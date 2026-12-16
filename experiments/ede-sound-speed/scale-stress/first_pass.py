"""Preserve original targeted fits and ACT diagnostics before comparing restarts."""

from validate import *

if __name__ == "__main__":
    rows = []
    for kind in ["time", "scale", "stress", "both"]:
        tag = "full_" + kind + "_pair"
        row = pd.read_csv("check_" + tag + ".csv").iloc[0].to_dict()
        path = Path("hold_" + tag + ".csv")
        if not path.exists():
            out = holdout(np.array([row[k] for k in PARS]))
            pd.DataFrame([dict(tag=tag, **out)]).to_csv(path, index=False)
        row.update(pd.read_csv(path).iloc[0].to_dict())
        row["DwithEE"] = row["D"] - row["Dtau"] + row["DlowE"]
        rows.append(row)
    f = pd.DataFrame(rows)
    assert np.allclose(f.h0, 73.50) and np.allclose(f.S8, 0.790)
    f.to_csv("first_pass.csv", index=False)
    print(
        f[["kind", "h0", "S8", "D", "chiACT", "DwithEE"]]
        .round(5)
        .to_string(index=False)
    )
