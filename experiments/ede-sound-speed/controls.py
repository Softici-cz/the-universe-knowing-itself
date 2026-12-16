"""Numerical controls. Stock and modified CAMB must be loaded in different processes."""

import os, sys, subprocess
from pathlib import Path
import numpy as np
from joint import batch, points, fields, model, test, testpr


def run():
    x = points["smoothR"].copy()
    if model.stock:
        batch([x], 1, 1, "stock")
        return
    subprocess.run(
        [sys.executable, __file__], env=dict(os.environ, EDE_STOCK="1"), check=True
    )
    ref = np.load("stock.npz")["o"][0]
    ys = [
        np.r_[x, s, r, m]
        for s, r, m in [
            (x[7], 0.15, 0.6),
            (x[7], 8, 10),
            (0.1, 1, 3),
            (0.95, 1, 3),
            (0.02, 0.5, 6),
        ]
    ]
    arr = batch(ys, 1, 5, "switch")
    out = []
    for y, r in zip(ys, arr):
        f = fields(r[:646])
        out.append(
            [
                y[7],
                *y[12:],
                *f,
                f.sum(),
                r[650],
                r[648],
                np.linalg.norm(r[:615] - ref[:615]),
                np.max(abs(r[615:628] - ref[615:628])),
            ]
        )
    np.savetxt(
        "controls.csv",
        out,
        delimiter=",",
        header="s1,s2,ratio,m,primary,BAO,lensing,growth,priors,D,S8,rd,CMB_distance,BAO_max_diff",
        comments="",
    )
    print("max difference equal endpoints", np.abs(arr[:2] - ref).max(), flush=True)
    print(np.round(out, 5), flush=True)
    assert np.abs(arr[:2] - ref).max() < 0.002
    assert np.max(np.abs(arr[:, 615:628] - ref[615:628])) < 1e-4
    assert (
        np.ptp(arr[:, 650]) > 0.0001 and np.max(np.abs(arr[2:, :615] - ref[:615])) > 0.1
    )
    assert np.max(abs(arr[:, 648] - ref[648])) < 1.0e-5
    assert np.allclose(model.sound(1 / 5001, 0.2, 0.8, 1, 4, 5000), 0.5)
    test()
    testpr()


if __name__ == "__main__":
    run()
