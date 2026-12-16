"""One symmetric final derivative refresh on the four competitive branches."""

from refine import *
from validate import rescore


def confirm(pool, src, mode):
    tag = "confirm_both_" + mode
    if Path("check_" + tag + ".csv").exists():
        return
    y, v, A = read("opt_" + src)
    state = refresh(pool, {"both": (y, v, A)})
    state = local(pool, state, mode, "confirm", 6)
    save("opt_" + tag, state["both"])
    print("complete", tag, objective(state["both"][1]), flush=True)


if __name__ == "__main__":
    starts = {
        "pair": "matched_scale_pair",
        "box": "full_both_box",
        "free": "cross_both_free",
        "high": "cross_both_high",
    }
    with ProcessPoolExecutor(nw) as pool:
        for mode, tag in starts.items():
            confirm(pool, tag, mode)
    tags = [
        "confirm_both_" + k
        for k in starts
        if not Path("check_confirm_both_" + k + ".csv").exists()
    ]
    with ProcessPoolExecutor(min(nw, 2)) as pool:
        for t in pool.map(rescore, tags):
            pd.DataFrame([t]).to_csv("check_" + t["tag"] + ".csv", index=False)
            print("fine", t["tag"], t["D"], t["h0"], t["S8"], flush=True)
