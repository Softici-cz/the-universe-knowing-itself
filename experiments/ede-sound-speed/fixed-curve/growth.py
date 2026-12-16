"""Linear sigma8 in a separate power-spectrum run, with no external growth likelihood."""

from engine import *


def growth(x, kmax=2.0):
    c = classy.Class()
    try:
        p = config(x)
        del p["lensing"], p["l_max_scalars"]
        p.update(output="mPk", **{"P_k_max_1/Mpc": kmax})
        c.set(p)
        c.compute(["fourier"])
        s = float(c.sigma8())
        return s, s * np.sqrt(float(c.Omega_m()) / 0.30)
    finally:
        c.struct_cleanup()
        c.empty()


if __name__ == "__main__":
    for t in refs.index:
        print(t, growth(start(t)))
