# A time-dependent sound speed for early dark energy

Can a smooth switch of the rest-frame pressure response move the cosmological fit to **both** H₀ = 73.50 km/s/Mpc and S₈ = 0.790? This directory contains a numerical experiment, its data manifests and its checks.

**Result.** The exact pair is attainable at a cost of ΔD = 15.95. Holding only H₀ fixed costs 2.55 and leaves S₈ at 0.834. The posterior median without either target is H₀ = 69.05 and S₈ = 0.817.

- [Full results and interpretation](../../research/ede-sound-speed.md) · [Czech report with charts](output/pdf/Rychlost_zvuku_H0_S8.pdf)
- [Best profiles](profiles.csv), [candidate fits and refinements](multistart.csv), [changes by data block](deltas.csv) and [background histories](histories.csv)
- [Intervals](intervals.csv), [sensitivity](sensitivity.csv), [main draws](draws.csv.gz) and [targeted draws](focused.csv.gz)
- [ACT and low-ℓ EE](act.csv), [DES Y6 chain moments](des_moments.csv), [DES comparison](des_check.csv) and [numerical checks](audit.json)
- [Test specified before the fit](PLAN.md) and [equations](THEORY.md)
- [Data and statistical method](METHODS.md)
- [Constant-speed regression and fixed-background tests](controls.csv)
- [Reproduction script](reproduce.sh)

## Reproduction

Run in this directory on Linux with Python 3.12, a working GNU Fortran compiler (14 used here), GNU Make, and network access to the data archives. Use a fresh checkout for a new run. CAMB workers require separate processes. The default script uses six processes and one thread per process. Full execution evaluates thousands of Boltzmann spectra, so allow substantial CPU time.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
EDE_WORKERS=6 bash reproduce.sh > reproduce.log 2>&1
```

The Python and Fortran changes are applied in a private source build by [prepare_solver.py](prepare_solver.py). It pins the source archive by SHA-256. A stock CAMB wheel is used only in an isolated control process. Neither the system CAMB installation nor upstream files outside the working directory are changed. Download checksums are part of the scripts and manifests. If a data release changes, verify the release before changing the checksum. Upstream code and observations keep their original terms. Public data archives are downloaded locally.

The stages in the shell script run sequentially for clarity. This analysis also ran independent groups concurrently with the same seeds. Numerical changes in a Fortran or linear algebra stack may change a local search trajectory. The exact coordinates of the reported candidates and each randomized integration are saved for inspection. Functions that cache in-progress samples check their coordinate prefixes. Use clean caches after any change of physics, likelihood, or priors.

## File conventions

- `l`, `c` and `v` denote ΛCDM, X at constant speed and X with a variable speed. `w` is a wider-domain stress test.
- `free`, `high`, `box` and `pair` denote unrestricted, fixed H₀, within the joint rectangle, and both targets imposed exactly.
- `cs2` and `s2` are squared speed fractions. The ratio is a_s/a_c. Fixed or unused parameters retained for consistent column order have no physical significance. In particular ΛCDM has no X parameters.
- `fc` is the fraction at a_c. `fmax` and `zmax` refer to the actual maximum. `rd` is the drag horizon in Mpc, `hrd` is h times that horizon, `lnA` is ln(10¹⁰ A_s), `gain` is Planck calibration, and `age` is in Gyr.
- `points.json` and `anchors.csv` are fixed starting coordinates from the previous constant-speed calculation. They provide no additional likelihood factors. The baseline and two previously optimized constant-speed anchors are rescored in the same patched solver at the same precision as the new profiles.

## Reading the weights

The primary archive contains 1,152 rows. Use the column weight within each model. This is already normalized. The second archive holds 256 additional draws for local distances and 128 for the joint target rectangle. The w_local and w_both columns apply to the first group. The w_box column applies to the second. Blank cells indicate an inapplicable weight. No archive contains independent samples from an MCMC chain. Do not pool draws across proposals without their proposal densities.

To inspect all data summaries and plots without running the solver, use the saved CSV files and run `python audit.py` followed by `python report.py` and `python note.py`. The latter writes the research note two directories above this experiment. The five-page PDF uses IBM Plex Sans where available, with a DejaVu Sans fallback.

The reported fits used 19 stored parameter vectors from optimization or prior work, plus the four nested equal-endpoint copies. Some vectors come from successive refinements of the same start. Check individual run names in the candidate table. The stress test labelled w_pair is outside the main prior. Its ΔD references the original variable-speed minimum.
