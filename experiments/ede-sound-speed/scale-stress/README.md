# Scale-dependent pressure and anisotropic stress in a smooth early component

**Exact pair.** H₀ = 73.50 km/s/Mpc and S₈ = 0.790 are feasible with D = 620.694. The free solution gives H₀ = 74.298, S₈ = 0.8378 and D = 603.234. The gap is 17.46. The exact pair is also disfavored in the separate ACT check. See the [research note](../../../research/ede-scale-stress.md) and [Czech PDF](output/pdf/Rychlost_zvuku_a_napeti.pdf).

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
