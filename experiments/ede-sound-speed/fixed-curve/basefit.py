"""Refit the seven conventional parameters in LCDM and repeat the supplied inputs."""

from profiles import *


def references(pool):
    out = []
    for p in (0, 1, 2):
        tags = [*refs.index, "constant"]
        if p != 1:
            raw = np.load(f"replay_2508_{p}.npy")
        else:
            y = start("X")
            y[8] = 0.0
            raw = batch(pool, [start(t) for t in tags[:-1]] + [y], 1)
            np.save("replay_2508_1.npy", raw)
        for tag, r in zip(tags, raw):
            t = "X" if tag == "constant" else tag
            x = start(t)
            if tag == "constant":
                x[8] = 0.0
            row = record(x, r, t.endswith("plus"))
            out.append(
                dict(
                    tag=tag,
                    prec=p,
                    **row,
                    dscore=row["score"]
                    - (refs.loc[t, "Dref"] + (4.75 if tag == "constant" else 0.0)),
                    drd=row["rd"] - refs.loc[t, "rdref"],
                    dF=row["Fmax"] - refs.loc[t, "Fref"],
                )
            )
    df = pd.DataFrame(out)
    df.to_csv("replay.csv", index=False)
    print(
        df[["tag", "prec", "score", "dscore", "drd", "dF"]]
        .round(7)
        .to_string(index=False),
        flush=True,
    )


def base(pool):
    states = {}
    for plus in (False, True):
        tag = "LCDM_plus" if plus else "LCDM"
        x = start(tag)
        r = evaluate((x, 1))
        _, _, J = getanchor("X_plus" if plus else "X")
        y, t = fit_gain(x, r)
        states["base", plus] = y, t, J.copy()
    refine(pool, states, 1, lambda k: np.arange(7), 2)
    for k, (x, r, J) in states.items():
        # Check the updated minimum with the standard-model response.
        M = J.copy()
        idx = list(range(6))
        trials = [x + np.eye(9)[i] * psteps[i] for i in idx]
        for j, t in enumerate(batch(pool, trials, 1)):
            M[j] = (t - r) / psteps[j]
        M[6] = calib(x, r)
        states[k] = (x, r, M)
    refine(pool, states, 1, lambda k: np.arange(7), 2)
    rows = []
    for k, state in states.items():
        save("base" + str(int(k[1])), state)
        rows.append(dict(plus=k[1], **record(*state[:2], k[1])))
    pd.DataFrame(rows).to_csv("baseline.csv", index=False)
    print([(d["H0"], d["score"]) for d in rows], flush=True)


if __name__ == "__main__":
    with ProcessPoolExecutor(NW) as pool:
        references(pool)
        base(pool)
