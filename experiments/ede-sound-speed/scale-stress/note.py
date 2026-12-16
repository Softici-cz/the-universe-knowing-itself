"""Write the research note and short experiment index from audited CSVs."""

from pathlib import Path
import pandas as pd, numpy as np, json

out = Path("../../../research/ede-scale-stress.md")
out.parent.mkdir(exist_ok=True, parents=True)
base = "../experiments/ede-sound-speed/scale-stress"
p = pd.read_csv("profiles.csv").set_index(["family", "mode"])
c = pd.read_csv("comparison.csv").set_index("model")
b = p.loc["both"]
u, h, x, t = [b.loc[k] for k in ["free", "high", "box", "pair"]]
s = pd.read_csv("sensitivity.csv").set_index("case")
v = s.loc["primary"]
r = pd.read_csv("intervals.csv")
q = r[r.case == "primary"].set_index("par")
e = pd.read_csv("evidence.csv").set_index("model")
d = (
    pd.read_csv("deltas.csv")
    .set_index(["family", "trial", "reference"])
    .loc["both", "pair", "free"]
)
w = pd.read_csv("wide.csv").iloc[0]
g = json.loads(Path("audit.json").read_text())
m = pd.read_csv("matter.csv").set_index("name")
f = pd.read_csv("first_pass.csv").set_index("kind").loc["both"]
a = pd.read_csv("candidates.csv").set_index("tag")
o = pd.read_csv("../profiles.csv").set_index("model")


def quantiles(param, digits):
    a = q.loc[param]
    return " | ".join(
        f"{a[z]:.{digits}f}" for z in ["median", "lo68", "hi68", "lo95", "hi95"]
    )


def signed(v):
    return f"{v:+.2f}".replace("-", "−")


names = {
    "LCDM": "ΛCDM",
    "constant": "X, constant speed",
    "previous": "X, earlier time-only fit",
    "time": "Time only, rerun",
    "stress": "Time plus shear",
    "scale": "Time and scale",
    "both": "Time, scale and shear",
}
result = f"""# Does dynamical anisotropic stress help with the joint H₀ and S₈ target?

**16 December 2026** · [Czech report]({base}/output/pdf/Rychlost_zvuku_a_napeti.pdf) · [Test plan]({base}/PLAN.md) · [Equations]({base}/THEORY.md) · [Likelihood and priors]({base}/METHODS.md) · [Code and data products]({base}/README.md)

**The exact pair is feasible. It remains a worse fit.** The best candidate at H₀ = 73.50 km/s/Mpc and S₈ = 0.790 has D = {t.D:.3f}. The lowest unrestricted D found in the same family is {u.D:.3f} at H₀ = {u.h0:.3f} and S₈ = {u.S8:.4f}. The gap is **{t.gap:.2f}**, compared with **{c.loc["previous", "gap_pair"]:.2f}** in the [preceding experiment](ede-sound-speed.md). The exact-target solution improves by {c.loc["previous", "pair"] - t.D:.2f} and the free solution by {c.loc["previous", "free"] - u.D:.2f}. The net change in the gap is **{signed(t.gap - c.loc["previous", "gap_pair"])}**.

I used the same smooth early density with a compensated constant term. The pressure response interpolates between low- and high-wavenumber squared speeds, each of which can change with time. The dynamical shear law generalizes [Sabla and Caldwell, model II](https://arxiv.org/abs/2202.08291) using A = ε s(1−s). This choice bounds two directional coefficients. It leaves the photon–baryon sound speed unchanged. A microscopic derivation is open.

## What the data require

D is the sum of squared residuals including the calibration and optical-depth terms. Smaller is better. The primary data are Planck 2018 Plik-lite plus low-T, Planck PR4 lensing, DESI DR2 BAO, WiggleZ and 6dFGS. Neither target enters the free objective. The high-H₀ column fixes only H₀. The box is [72.69,74.31] × [0.778,0.802]. The gap references each row's own free solution. All entries use the direct high-resolution calculation.

| Family | Free D | H₀ fixed D | Box D | Exact pair D | Pair gap |
|---|---:|---:|---:|---:|---:|
"""
for k, label in names.items():
    z = c.loc[k]
    result += f"| {label} | {z.free:.2f} | {z.high:.2f} | {z.box:.2f} | {z.pair:.2f} | {z.gap_pair:.2f} |\n"
result += f"""
In the full family, fixing H₀ costs {h.gap:.2f} and gives S₈ = {h.S8:.4f}. Forcing S₈ down to 0.790 then costs another **{t.D - h.D:.2f}**. The box optimum is H₀ = {x.h0:.3f}, S₈ = {x.S8:.5f}, ΔD = {x.gap:.2f}. The lowest score in the box is near the lower H₀ and upper S₈ boundaries. The exact-pair gap includes Planck spectra ({signed(d.cmb)}) and BAO ({signed(d.bao)}). Lensing contributes {signed(d.lens)}, growth and geometry {signed(d.growth)} and priors {signed(d.pri)}. [Full decomposition]({base}/deltas.csv).

The first unconstrained search reached H₀ = {a.loc["full_both_free", "h0"]:.3f}, S₈ = {a.loc["full_both_free", "S8"]:.4f} with D = {a.loc["full_both_free", "D"]:.3f}. Removing the H₀ constraint from a separately fitted branch reduced D to {a.loc["release_both_free", "D"]:.3f}. We then used refreshed derivatives from that branch for all four constraints. A last unrestricted fit starting at the refined H₀-only solution tests whether that point can improve. All of these trials qualify for the comparison. This dependence on initial conditions is a reason to compare the entire candidate table.

### Does the shear term earn its place?

At the exact pair the full family gains {p.loc[("scale", "pair"), "D"] - t.D:.3f} over the scale-only fit. The first combined fit reached D = {f.D:.3f} with ε = {f.eps:.3f} and k_t = {f.kt:.4f} Mpc⁻¹. A second start reached D = {a.loc["lift_both_pair", "D"]:.3f} with ε = {a.loc["lift_both_pair", "eps"]:.3f}. Releasing the other parameters after switching shear off in this branch reached D = {a.loc["matched_scale_pair", "D"]:.3f}. The last unconstrained-shear pass for the exact target gives ε = {t.eps:.4f}. Its score gain over the best zero-shear fit is smaller than the largest difference between corrected and high-resolution scores in this experiment. Similar scores can arise with quite different parameters. The restricted profile and the marginal posterior give little reason to infer a unique shear amplitude.

| Best coordinates | H₀ | S₈ | Ωₘ | σ₈ | r_d in Mpc | F peak | z peak | ε | k_t in Mpc⁻¹ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
"""
for k, z in b.iterrows():
    result += f"| {k} | {z.h0:.3f} | {z.S8:.4f} | {z.Om:.4f} | {z.sig8:.4f} | {z.rd:.3f} | {z.fmax:.4f} | {z.zmax:.0f} | {z.eps:.3f} | {z.kt:.4f} |\n"
result += f"""
The target's squared endpoints are ({t.cs2:.4f}, {t.s2:.4f}) at low k and ({t.s3:.4f}, {t.s4:.4f}) at high k, with a_s/a_c = {t.ratio:.3f} and m = {t.m:.3f}. Its background has p = {t.p:.4f}, q = {t.q:.4f} and z_c = {t.zc:.0f}. Turning off shear with everything else fixed changes S₈ by {m.loc["pair_zero_shear", "S8"] - m.loc["pair", "S8"]:+.6f} there and by {m.loc["free_zero_shear", "S8"] - m.loc["free", "S8"]:+.6f} in the free solution. The top-hat integration of the linear power spectrum reproduces CAMB's S₈ to within {g["max_abs_S8_from_integral"]:.2g}. [Fixed-background controls]({base}/matter.csv).

### Sensitivity to the background prior

At the exact pair p, q and z_c all reach bounds of the main search. A distinct exploratory fit allows q from 0.3 and z_c up to 60,000. It reaches D = **{w.D:.3f}**, q = {w.q:.4f}, z_c = {w.zc:.0f}, p = {w.p:.4f}, F = {w.fmax:.4f} and ε = {w.eps:.3f}. The earlier time-only test in the same wider ranges gave {o.loc["w_pair", "D"]:.3f}. Even this new target candidate is {w.D - u.D:.2f} points above the primary free fit, which is also allowed in the wider domain. This is a comparison of feasible points. We did not independently integrate or globally optimize the enlarged model. The candidate sits close to the new q floor. Its ACT score is {w.chiACT:.2f}. [Wider fit]({base}/wide.csv).

## Marginal inference and sampling limits

The best fit optimizes the joint score locally. Marginal medians integrate over the other parameters and can differ substantially. The main integration uses {int(v.N)} production proposals and {v.ESS:.1f} effective weighted points, with largest weight {v.maxwt:.1%}. The intervals are approximate. The separate proposal stage uses an additional 512 low-resolution spectra solely to locate support.

| Quantity | Median | 16% | 84% | 2.5% | 97.5% |
|---|---:|---:|---:|---:|---:|
"""
for label, key, n in [
    ("H₀", "h0", 2),
    ("S₈", "S8", 4),
    ("Ωₘ", "Om", 4),
    ("F peak", "fmax", 4),
    ("ε", "eps", 3),
    ("k_t in Mpc⁻¹", "kt", 4),
    ("A at peak, k = 0.05", "A_peak", 3),
    ("s₃ − s₁", "contrast_early", 3),
    ("s₄ − s₂", "contrast_late", 3),
]:
    result += f"| {label} | {quantiles(key, n)} |\n"
result += f"""
The local optimizer finds a high-H₀ solution on the p = 6, q = 0.6 and m = 12 boundaries. Only 15 valid draws from the two main scrambles have H₀ above 72, and only 13 have F above 0.08. The weight of the high-H₀ region is particularly uncertain. A denser independent integration around this mode would be needed for precise model odds. In this calculation the positive-shear share of posterior weight is {v.P_eps_pos:.1%}. The estimate of log Z relative to the time-only fit is {signed(e.loc["both", "dlogZ_vs_time"])}. The two extended-model scrambles differ in log Z by {g["split_logZ_spread"]:.3f}. Relative to flat ΛCDM, the log evidence difference is {signed(e.loc["both", "dlogZ_vs_LCDM"])}. The added parameter volume matters. These estimates depend on the assumed prior widths. The sample size precludes a precise odds claim. [All intervals]({base}/intervals.csv) · [Sensitivity and sampling diagnostics]({base}/sensitivity.csv).

## External checks

- **ACT DR6** uses 135 CMB-only bands. Profiling two calibration parameters at each fixed cosmology gives {u.chiACT:.2f} at the free optimum and {t.chiACT:.2f} at the primary exact-pair optimum, ΔD = {t.chiACT - u.chiACT:.2f}. The first combined target candidate gives {f.chiACT:.2f}. This is a substantial out-of-fit discrepancy. Do not add it to Planck's score because the surveys partly overlap. No joint ACT–Planck fit was performed.
- **Planck SimAll EE** replaces the optical-depth prior at the frozen points. The resulting exact-pair gap is {t.DwithEE - u.DwithEE:.2f}. The optical-depth prior is removed before adding low-E.
- **Local distances** at 73.50 ± 0.81 reweight a dedicated 128-draw proposal. Medians are H₀ = {s.loc["targeted_local", "h0_med"]:.2f} and S₈ = {s.loc["targeted_local", "S8_med"]:.4f} with ESS {s.loc["targeted_local", "ESS"]:.1f}. Adding the **DES Y6** compressed ΛCDM result S₈ = 0.789 ± 0.012 gives H₀ = {s.loc["targeted_joint", "h0_med"]:.2f} and S₈ = {s.loc["targeted_joint", "S8_med"]:.4f} with ESS {s.loc["targeted_joint", "ESS"]:.1f}. Neither calculation is a reanalysis of DES galaxy and lensing data. The [two-dimensional diagnostic]({base}/des_check.csv) uses the separate fixed-mass ΛCDM chain moments.
"""
if "targeted_box" in s.index:
    rbox = s.loc["targeted_box"]
    result += f"""- **Joint box**. In the 128 draws aimed specifically at the box, {int(rbox.Nbox)} fall inside. Their effective count is {rbox.ESS:.1f} and the largest conditional weight is {rbox.maxwt:.1%}. The raw volume estimate is {rbox.mass_vs_primary:.2g} of the primary integral. It is conditional on a sparse shape design and too fragile for a precise tail probability.\n"""
result += f"""
## Numerical audit and interpretation

The [audit]({base}/audit.json) covers {g["n_candidates"]} stored candidates and 16 profile selections including nested copies. The zero-extension regression recovers earlier scores to {g["max_repeat_D"]:.2g}. Across candidates the maximum absolute difference between the corrected production score and the fine score is {g["max_abs_D_corrected_vs_fine"]:.3g}. The maximum S₈ shift from the separate high-ℓ computation is {g["max_abs_S8_6500_vs_fine"]:.2g}. A spline derivative check of the Weyl source has maximum relative L2 error {g["max_weyl_rel_L2"]:.2g}. CAMB's integrated-time warnings and the scope of the tests are described in [the methods]({base}/METHODS.md).

There are local minima and optima on parameter boundaries. Parameters become unidentified in nested limits. The joint likelihood uses compressed survey data and approximate nonlinear lensing. The central distinction is between fitting H₀ alone and fitting it together with S₈. The constrained D improves but its gap to the unrestricted fit grows. This analysis does not establish a detection of scale-dependent pressure or shear.
"""
out.write_text(result)
Path(
    "README.md"
).write_text(f"""# Scale-dependent pressure and anisotropic stress in a smooth early component

**Exact pair.** H₀ = 73.50 km/s/Mpc and S₈ = 0.790 are feasible with D = {t.D:.3f}. The free solution gives H₀ = {u.h0:.3f}, S₈ = {u.S8:.4f} and D = {u.D:.3f}. The gap is {t.gap:.2f}. The exact pair is also disfavored in the separate ACT check. See the [research note](../../../research/ede-scale-stress.md) and [Czech PDF](output/pdf/Rychlost_zvuku_a_napeti.pdf).

- [Plan](PLAN.md) · [Theory and CAMB changes](THEORY.md) · [Data, priors and methods](METHODS.md) · [Earlier experiment](../README.md)
- [Comparison](comparison.csv) · [Profiles with ACT and low-E](profiles.csv) · [Best primary coordinates](best.csv) · [Candidates](candidates.csv) · [Differences](deltas.csv) · [First pass](first_pass.csv) · [Wider prior](wide.csv)
- [Marginal intervals](intervals.csv) · [Relative evidence](evidence.csv) · [Sensitivity](sensitivity.csv) · [DES diagnostic](des_check.csv) · [Main draws](draws.csv.gz) · [Additional draws](focused.csv.gz)
- [Weyl derivative](gravity.csv) · [Nested checks](repeat.csv) · [Perturbation switches](switch.csv) · [Matter integral](matter.csv) · [Linear spectra](power.csv.gz) · [Histories](histories.csv.gz) · [Audit](audit.json)

## Reproduction

Run in this directory of a fresh checkout. The parent experiment provides the shared likelihood, starting coordinates, prior results and data manifests. Its saved results are sufficient. Python 3.12, GNU Fortran, GNU Make and network access to the data archives are needed for a new fit. Use a fresh environment. The shell script runs the stages sequentially. The original run processed independent groups concurrently with the same seeds. The full calculation involves thousands of Boltzmann spectra. Reduce EDE_WORKERS on memory-limited machines. The ACT stage uses one worker.

~~~bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
EDE_WORKERS=6 bash reproduce.sh > reproduce.log 2>&1
~~~

For an offline check of the exported tables use the same Python dependencies and run these commands without compiling CAMB or downloading likelihoods.

~~~bash
python audit.py
python report.py
python note.py
~~~

The last command regenerates the note in the repository's research folder. Recompute from clean caches whenever changing a model, prior, likelihood or numerical setting. Caches are local. Raw input data and compiled CAMB are outside version control. The original authors retain their terms. Search trajectories and results can vary slightly across compilers and linear-algebra libraries.

The mode column distinguishes free, high (H₀ fixed), box and pair. The family column identifies the allowed model, and kind identifies the selected nested candidate. When scale dependence is off, the stored k_t is a placeholder. F is the peak fractional density (fmax), fc the value at a_c. Units for H₀, k_t, r_d and the age are km/s/Mpc, Mpc⁻¹, Mpc and Gyr, respectively. All squared speeds are relative to c². The ACT and SimAll columns remain separate from D. For archive weights and the distinction between the requested S₈ = 0.790 and the measured 0.789, consult [METHODS.md](METHODS.md).
""")
print(out, len(result))
