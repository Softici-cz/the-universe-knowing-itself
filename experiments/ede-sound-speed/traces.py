"""Analytic X density divided by the CAMB background, including massive neutrinos."""

from joint import *
import pandas as pd


def histories():
    p = pd.read_csv("profiles.csv").set_index("model")
    z = np.geomspace(120, 1.5e5, 350)[::-1]
    a = 1 / (z + 1)
    out = {"z": z}
    for key in ["v_free", "v_high", "v_box", "v_pair", "c_free"]:
        row = p.loc[key]
        x = row[labels].to_numpy(dtype=float)
        bg, _, ox = model.background(x[:11], n=1600)
        ac = 1 / (1 + x[4])
        fg = (
            ox
            * ((1 + ac ** x[6]) / (a ** x[6] + ac ** x[6])) ** (x[5] / x[6])
            * (x[0] / bg.hubble_parameter(z)) ** 2
        )
        assert abs(fg.max() - row.fmax) < 5.0e-5
        out[key] = fg
        out[key + "_cs_over_c"] = np.sqrt(
            model.sound(a, x[7], row.s2, row.ratio, row.m, row.zc)
        )
    pd.DataFrame(out).to_csv("histories.csv", index=False, float_format="%.10g")


if __name__ == "__main__":
    histories()
