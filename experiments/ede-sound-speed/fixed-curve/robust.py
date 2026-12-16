"""Replays and diagnostics of sensitivity to the rounded inputs."""

from cache import *


def small(pool):
    out = []
    for prec in [0, 1]:
        jobs = []
        meta = []
        for tag in refs.index:
            x = start(tag)
            for i, step in [(None, 0), (0, 4.9e-7), (1, 4.9e-9), (2, -4.9e-9)]:
                y = x.copy()
                if i is not None:
                    y[i] += step
                meta.append((tag, prec, "base" if i is None else fields[i], step))
                jobs.append(y)
        r = batch(pool, jobs, prec)
        for (t, p, key, z), x, v in zip(meta, jobs, r):
            row = record(x, v, t.endswith("plus"))
            if key == "base":
                base = row["score"]
                r0 = v
            out.append(
                dict(
                    tag=t,
                    prec=p,
                    offset=key,
                    step=z,
                    score=row["score"],
                    change=row["score"] - base,
                    cmbdist=np.linalg.norm(v[:615] - r0[:615]),
                )
            )
        print("jitter", prec, pd.DataFrame(out).change.abs().max(), flush=True)
        pd.DataFrame(out).to_csv("rounding.csv", index=False)


if __name__ == "__main__":
    with ProcessPoolExecutor(min(NW, 4)) as pool:
        small(pool)
