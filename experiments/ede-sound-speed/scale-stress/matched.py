"""Refit the scale-only alternative from the nearly zero-shear branch."""

from refine import *
from validate import rescore


def match(pool, tag):
    name, _, mode = tag.split("_")
    y, v, J = read("opt_" + tag)
    y0 = constrain(y, "scale")
    t0 = job(y0)
    state = {"scale": (y0, t0, J)}
    print("zero", tag, objective(t0), t0[-2:], flush=True)
    state = local(pool, state, mode, "matched", 6)
    save("opt_matched_scale_" + mode, state["scale"])
    t = rescore("matched_scale_" + mode)
    pd.DataFrame([t]).to_csv("check_matched_scale_" + mode + ".csv", index=False)
    print(tag, "matched scale", t["D"], t["S8"], flush=True)


if __name__ == "__main__":
    with ProcessPoolExecutor(min(nw, 3)) as pool:
        for tag in sys.argv[1:]:
            match(pool, tag)
