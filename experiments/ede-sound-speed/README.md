# A time-dependent sound speed for early dark energy

Can a smooth switch of the rest-frame pressure response move the cosmological fit to **both** H₀ = 73.50 km/s/Mpc and S₈ = 0.790? This directory contains a numerical experiment, its data manifests and its checks.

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
