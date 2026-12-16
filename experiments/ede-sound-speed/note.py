"""Regenerate the project's result note from the validated run."""

import json
from pathlib import Path
import numpy as np
import pandas as pd

root = Path("../../research")
root.mkdir(exist_ok=True)
p = pd.read_csv("profiles.csv").set_index("model")
d = pd.read_csv("deltas.csv").set_index("model")
s = pd.read_csv("sensitivity.csv").set_index(["model", "case"])
i = pd.read_csv("intervals.csv").set_index(["model", "case", "par"])
a = json.load(open("audit.json"))
f = p.loc["v_free"]
b = p.loc["v_box"]
h = p.loc["v_high"]
t = p.loc["v_pair"]
w = p.loc["w_pair"]
c = p.loc["c_pair"]
x = d.loc["v_pair"]
v = s.loc["v", "primary"]
u = s.loc["v", "targeted_local"]
j = s.loc["v", "targeted_both"]
box = s.loc["v", "targeted_box"]
r = "../experiments/ede-sound-speed"


def summary(k):
    q = s.loc[k, "primary"]
    return f"{q.h0_med:.2f} [{q.h0_lo:.2f}, {q.h0_hi:.2f}] | {q.S8_med:.3f} [{q.S8_lo:.3f}, {q.S8_hi:.3f}] | {q.ESS:.0f} | {q.Zratio_to_LCDM_primary:.2f}"


def score(k):
    u = p.loc[k]
    return f"{u.h0:.3f} | {u.S8:.5f} | {u.Om:.4f} | {u.rd:.2f} | {u.D:.2f} | {d.loc[k, 'D']:+.2f}"


def qrow(k):
    z = i.loc["v", "primary", k]
    return f"{z['median']:.3g} [{z.lo68:.3g}, {z.hi68:.3g}]"


doc = f"""# Can pressure perturbations in early dark energy reconcile H₀ and S₈?

**16 December 2026** · Exploratory numerical result. [Test plan]({r}/PLAN.md) · [Reproduction]({r}/README.md) · [Czech report]({r}/output/pdf/Rychlost_zvuku_H0_S8.pdf)

The fluid can reach **73.50 km/s/Mpc and 0.790** simultaneously. The best such candidate has a score penalty of **{t.D - f.D:.2f}** against the best unconstrained point in the same family. Allowing both targets to move within one quoted error reduces this penalty to **{b.D - f.D:.2f}**. The data used here favor a lower H₀. A time-dependent pressure response improves the forced joint solution over constant speed by {c.D - t.D:.2f} points but gives essentially no improvement at the free optimum.

## What was changed

Let $s=(c_{{s,X}}/c)^2=s_1+(s_2-s_1)/[1+(a_s/a)^m]$ be the squared rest-frame sound speed of a shear-free component X. The speed of the baryon–photon plasma is unchanged. X alters the expansion rate through its density and modifies the perturbations through its pressure. [Equations and CAMB implementation]({r}/THEORY.md) explain the distinction.

We use Planck 2018 Plik-lite and compressed low-ℓ temperature data, DESI DR2 BAO, Planck PR4 lensing, WiggleZ, 6dFGS and Gaussian constraints on optical depth and calibration. Neither the local H₀ nor the DES Y6 S₈ summary enters the primary score. [Likelihoods, bounds and assumptions]({r}/METHODS.md) are specified separately.

## Best points found

| Model and constraint | H₀ | S₈ | Ωₘ | r_d, Mpc | D | ΔD within family |
|---|---:|---:|---:|---:|---:|---:|
| ΛCDM free | {score("l_free")} |
| Constant speed, free | {score("c_free")} |
| Constant speed, H₀ fixed | {score("c_high")} |
| Constant speed, box | {score("c_box")} |
| Constant speed, exact pair | {score("c_pair")} |
| Variable speed, free | {score("v_free")} |
| Variable speed, H₀ fixed | {score("v_high")} |
| Variable speed, box | {score("v_box")} |
| Variable speed, exact pair | {score("v_pair")} |

H₀ is in km/s/Mpc. Lower D indicates better agreement. The box is [72.69, 74.31] × [0.778, 0.802]. The matched constant-speed solution is available to the variable family at equal endpoints. A ridge of equivalent transition times and widths then exists. The optimized points are local candidates. There is no proof of global optimality and no universal chi-square significance for extensions with these boundaries.

The best joint candidate has $s_1={t.cs2:.4f}$, $s_2={t.s2:.4f}$, $a_s/a_c={t.ratio:.3f}$ and $m={t.m:.3f}$. Its physical speed falls from {t.cs2**0.5:.3f} c to {t.s2**0.5:.3f} c. X reaches {100 * t.fmax:.2f}% of the energy density near z = {t.zmax:.0f}. The background parameters are p = {t.p:.3f}, q = {t.q:.3f} and z_c = {t.zc:.0f}. Both q and z_c reach prior bounds. A separate, wider search at the exact pair gives D = {w.D:.2f} at q = {w.q:.3f} and z_c = {w.zc:.0f}. This is {w.D - f.D:.2f} above the original free solution. No wider-domain evidence is inferred.

The joint change in D consists of {x.cmb:+.2f} in primary Planck, {x.bao:+.2f} in BAO, {x.lens:+.2f} in PR4 lensing, {x.growth:+.2f} in growth and geometry and {x.pri:+.2f} in the two constraints. The move reduces σ₈ from {f.sig8:.4f} to {t.sig8:.4f} and Ωₘ from {f.Om:.4f} to {t.Om:.4f}. At fixed H₀ alone the preferred S₈ is {h.S8:.4f}. The additional cost of imposing the low amplitude is {t.D - h.D:.2f}.

## Marginal results and prior dependence

| Model | H₀, median [68%] | S₈, median [68%] | ESS | Z / Z(ΛCDM) |
|---|---:|---:|---:|---:|
| ΛCDM | {summary("l")} |
| Constant speed | {summary("c")} |
| Variable speed | {summary("v")} |

The ratio Z(variable)/Z(constant) is about **{a["Z_variable_over_constant"]:.2f}**. Three 256-point scrambles give H₀ medians between 69.01 and 69.16. The small difference in evidence is comparable to the numerical scatter. The prior for each squared speed is uniform between zero and one. For that choice, {v.Pfall * 100:.1f}% of posterior weight favors a decreasing speed, against 50% before observing the data. The signed change has median and central interval {qrow("delta")}. The peak energy fraction gives {qrow("fmax")}. Marginal results include small X fractions where the extra parameters are weakly constrained.

Two additional 128-draw proposals focused on local distances give H₀ ≈ {u.h0_med:.2f} and S₈ ≈ {u.S8_med:.3f} when adding 73.50 ± 0.81 (ESS {u.ESS:.0f}). Including the DES ΛCDM summary 0.789 ± 0.012 as well gives {j.h0_med:.2f} and {j.S8_med:.3f} (ESS {j.ESS:.0f}). This is a sensitivity check. A dedicated 128-draw proposal places {a["n_box_hits"]} points inside the requested box. Their ESS is only {box.ESS:.1f}, so the tail is too sparsely sampled to report a reliable joint probability. Use the profile costs above.

## Checks and limits

- Replacing the optical-depth prior by Planck SimAll EE at the same coordinates gives a joint penalty of {x.SimAll_total:.2f}. The held-out ACT DR6 spectrum gives a change of {x.ACT:+.2f} after two calibration fits. The overlapping CMB modes preclude simply adding this to the main score.
- The maximum absolute difference in S₈ between production and high-resolution profiles is {a["max_abs_S8_error"]:.2g}. The maximum change in corrected D on variable-speed profiles is {a["max_abs_score_shift_variable"]:.2f}. Speed-only changes at fixed background leave BAO and the drag horizon unchanged to numerical precision.
- The DES Y6 public chain provides an additional diagnostic in Ωₘ and S₈. The result remains conditional on compressed cosmological data. A full reanalysis of the DES correlation functions, their nuisance parameters and nonlinear corrections in the new model is still needed. The same applies to tests of other pressure histories or anisotropic stress.

[Profiles]({r}/profiles.csv) · [Starts]({r}/multistart.csv) · [Breakdown]({r}/deltas.csv) · [Intervals]({r}/intervals.csv) · [Sensitivities]({r}/sensitivity.csv) · [Audit]({r}/audit.json)
"""
(root / "ede-sound-speed.md").write_text(doc, encoding="utf8")
