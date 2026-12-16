"""Algebraic checks. No fit is performed by this file."""

from pathlib import Path
import math, json
import pandas as pd
import numpy as np
from scipy.optimize import brentq


def audit():
    p = pd.read_csv("../profiles.csv").set_index("model").loc["v_pair"]
    source = [p.cs2, p.cs2 - p.s2, p.ratio / (1 + p.zc), p.m]
    rounded = [round(y, n) for y, n in zip(source, [3, 3, 6, 2])]
    assert rounded == [0.871, 0.427, 0.000116, 4.2]
    n = 4.2
    P = 4.332

    def S(q):
        return 1 / (1 + q ** (-n))

    def Y(q):
        return 1.444 * q**n / (1 + q**n) ** (1 + P / n)

    left = 0.5
    right = brentq(lambda q: Y(q) - Y(left), 1, 10)
    assert abs(Y(right) - Y(left)) < 1e-12
    a = pd.read_csv("replay.csv")
    r = pd.read_csv("rounding.csv")
    out = {
        "prior_profile": dict(
            run=p.run, H0=float(p.h0), S8=float(p.S8), coefficients=source
        ),
        "barotropic_early_index_X_over_radiation": 4 - 3 * 1.871,
        "a_over_at": [left, right],
        "Y_over_rhoi": Y(left),
        "ds_per_alpha": 0.427 * (S(right) - S(left)),
        "K_power_for_constant": (1 + 1 / 0.444) / 2,
        "replay": [],
    }
    for i in [0, 1, 2]:
        A = a[a.prec == i].set_index("tag")
        t = A.score
        rr = np.load(f"replay_2508_{i}.npy")
        out["replay"].append(
            dict(
                prec=i,
                T_LCDM=math.sqrt(t.LCDM_plus - t.LCDM),
                T_X=math.sqrt(t.X_plus - t.X),
                dchi_constant=t.constant - t.X,
                distance_constant=np.linalg.norm(rr[2, :615] - rr[4, :615]),
                max_jitter=None if i == 2 else r[r.prec == i].change.abs().max(),
            )
        )
    Path("audit.json").write_text(json.dumps(out, indent=2, allow_nan=False) + "\n")
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    audit()
