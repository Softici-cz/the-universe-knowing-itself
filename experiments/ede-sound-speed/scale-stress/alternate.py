"""Restarts for the joint model. Only evaluated spectra are used for acceptance."""

from refine import *
from validate import rescore


def restart(pool, mode, which):
    tag = which + "_both_" + mode
    file = Path("check_" + tag + ".csv")
    if file.exists():
        return
    while not Path("done_" + mode).exists():
        time.sleep(3)
    y, v, J = read("opt_full_both_" + mode)
    if which == "lift":
        y, v, J = read("opt_full_scale_" + mode)
    elif which == "opposite":
        y = initial_y("v_" + mode)
        y[[3, 12, 15, 16]] = 0.55
        y[17] = 0.59
        y[18] = 0.10
        v = job(y)
    elif which == "other":
        choice = next(i for i in proposal("both", mode) if abs(i[3][17] - y[17]) > 0.27)
        y = choice[3].copy()
        v = job(y)
    elif which == "polish":
        pass
    elif which == "best":
        keys = ["full", "polish", "lift", "opposite", "other"]
        vals = [
            read("opt_" + a + "_both_" + mode)
            for a in keys
            if Path("opt_" + a + "_both_" + mode + ".npz").exists()
        ]
        y, v, J = min(vals, key=lambda t: score(t[1], mode))
    else:
        raise ValueError(which)
    print(tag, "start", score(v, mode), y[[3, 12, 15, 16, 17, 18]], flush=True)
    state = refresh(pool, {"both": (y, v, J)})
    final = local(pool, state, mode, which, 7)["both"]
    save("opt_" + tag, final)
    t = rescore(tag)
    pd.DataFrame([t]).to_csv(file, index=False)
    print(tag, "D4", t["D"], t["S8"], t["eps"], t["kt"], flush=True)


if __name__ == "__main__":
    with ProcessPoolExecutor(nw) as pool:
        for item in sys.argv[1:]:
            mode, name = item.split(":")
            restart(pool, mode, name)
