"""Last free fit released from the refined fixed-H0 point to avoid a hidden constraint."""

from refine import *
from validate import rescore

if __name__ == "__main__":
    with ProcessPoolExecutor(nw) as pool:
        state = refresh(pool, {"both": read("opt_confirm_both_high")})
        state = local(pool, state, "free", "unbound", 6)
        save("opt_unbound_both_free", state["both"])
    t = rescore("unbound_both_free")
    pd.DataFrame([t]).to_csv("check_unbound_both_free.csv", index=False)
    print(t["D"], t["h0"], t["S8"], t["eps"], flush=True)
