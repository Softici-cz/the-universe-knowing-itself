"""Common comparisons, fixed-coordinate numerical checks and peak density correlation."""

from pair import *
from growth import growth

names = ["LCDM", "constant", "curve", "free"]


def freeze(pool):
    rows = []
    dist = []
    states = {(m, b): reference(m, b) for b in both for m in names}
    X = [s[0] for s in states.values()]
    growths = list(pool.map(growth, X))
    for (m, b), (x, r, J), (sig, s8) in zip(states, states.values(), growths):
        rows.append(dict(model=m, plus=b, **record(x, r, b), sigma8=sig, S8=s8))
    t = pd.DataFrame(rows)
    t["T"] = t.model.map(
        (t[t.plus].set_index("model").score - t[~t.plus].set_index("model").score)
        ** 0.5
    )
    t["dLCDM"] = t.score - t.plus.map(t[t.model == "LCDM"].set_index("plus").score)
    t["dfree"] = t.score - t.plus.map(t[t.model == "free"].set_index("plus").score)
    t.to_csv("results.csv", index=False)
    print(
        t[["model", "plus", "alpha", "score", "H0", "Fmax", "S8", "T", "rd", "dfree"]]
        .round(5)
        .to_string(index=False),
        flush=True,
    )
    for p in (1, 0, 2):
        data = [s[1] for s in states.values()] if p == 1 else batch(pool, X, p)
        table = dict(zip(states, data))
        for (m, b), r in table.items():
            w = table["curve", b]
            dist.append(
                dict(
                    model=m,
                    plus=b,
                    prec=p,
                    **record(states[m, b][0], r, b),
                    dscore_curve=target(r, b) - target(w, b),
                    cmbdist=np.linalg.norm(r[:615] - w[:615]),
                )
            )
        pd.DataFrame(dist).to_csv("frozen.csv", index=False)
        print(
            "precision",
            p,
            "constant minus curve",
            [
                (
                    b,
                    round(
                        target(table["constant", b], b) - target(table["curve", b], b),
                        5,
                    ),
                )
                for b in both
            ],
            flush=True,
        )


if __name__ == "__main__":
    with ProcessPoolExecutor(min(NW, 4)) as pool:
        freeze(pool)
