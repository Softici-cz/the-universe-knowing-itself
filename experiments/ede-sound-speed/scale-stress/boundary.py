"""Exploratory wider background bounds, kept out of the primary model comparison."""

from refine import *
from validate import rescore, holdout

if __name__ == "__main__":
    L[1] = np.log(0.3 / 0.6) / np.log(25 / 0.6)
    U[2] = np.log(60000 / 1500) / np.log(20000 / 1500)
    with ProcessPoolExecutor(nw) as pool:
        state = {"both": read("opt_full_both_pair")}
        state = local(pool, state, "pair", "widefirst", 3)
        state = refresh(pool, state)
        state = local(pool, state, "pair", "wide", 8)
        save("opt_wide_both_pair", state["both"])
    t = rescore("wide_both_pair")
    print("wide pair", t["D"], t["zc"], t["q"], t["S8"], flush=True)
    t.update(holdout(np.array([t[j] for j in PARS])))
    t["DwithEE"] = t["D"] - t["Dtau"] + t["DlowE"]
    pd.DataFrame([t]).to_csv("wide.csv", index=False)
