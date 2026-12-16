"""Release the H0 constraint from the high-H0 branch, then refresh all directions."""

from refine import *
from validate import rescore

if __name__ == "__main__":
    with ProcessPoolExecutor(nw) as pool:
        init = read("opt_full_both_high")
        state = {"both": init}
        state = local(pool, state, "free", "release1", 4)
        state = refresh(pool, state)
        state = local(pool, state, "free", "release", 7)
        save("opt_release_both_free", state["both"])
    t = rescore("release_both_free")
    pd.DataFrame([t]).to_csv("check_release_both_free.csv", index=False)
    print(t["D"], t["h0"], t["S8"], t["eps"], flush=True)
