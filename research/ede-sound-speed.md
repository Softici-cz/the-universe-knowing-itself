# Can pressure perturbations in early dark energy reconcile H₀ and S₈?

**16 December 2026** · Exploratory numerical result. [Test plan](../experiments/ede-sound-speed/PLAN.md) · [Reproduction](../experiments/ede-sound-speed/README.md) · [Czech report](../experiments/ede-sound-speed/output/pdf/Rychlost_zvuku_H0_S8.pdf)

The fluid can reach **73.50 km/s/Mpc and 0.790** simultaneously. The best such candidate has a score penalty of **15.95** against the best unconstrained point in the same family. Allowing both targets to move within one quoted error reduces this penalty to **7.24**. The data used here favor a lower H₀. A time-dependent pressure response improves the forced joint solution over constant speed by 9.42 points but gives essentially no improvement at the free optimum.

## What was changed

Let $s=(c_{s,X}/c)^2=s_1+(s_2-s_1)/[1+(a_s/a)^m]$ be the squared rest-frame sound speed of a shear-free component X. The speed of the baryon–photon plasma is unchanged. X alters the expansion rate through its density and modifies the perturbations through its pressure. [Equations and CAMB implementation](../experiments/ede-sound-speed/THEORY.md) explain the distinction.

We use Planck 2018 Plik-lite and compressed low-ℓ temperature data, DESI DR2 BAO, Planck PR4 lensing, WiggleZ, 6dFGS and Gaussian constraints on optical depth and calibration. Neither the local H₀ nor the DES Y6 S₈ summary enters the primary score. [Likelihoods, bounds and assumptions](../experiments/ede-sound-speed/METHODS.md) are specified separately.

## Best points found

| Model and constraint | H₀ | S₈ | Ωₘ | r_d, Mpc | D | ΔD within family |
|---|---:|---:|---:|---:|---:|---:|
| ΛCDM free | 68.467 | 0.81084 | 0.3001 | 147.57 | 612.69 | +0.00 |
| Constant speed, free | 70.836 | 0.82584 | 0.2967 | 143.20 | 608.10 | +0.00 |
| Constant speed, H₀ fixed | 73.500 | 0.83789 | 0.2928 | 138.63 | 611.10 | +3.00 |
| Constant speed, box | 72.692 | 0.80195 | 0.2868 | 141.34 | 619.52 | +11.42 |
| Constant speed, exact pair | 73.500 | 0.79000 | 0.2819 | 140.70 | 633.47 | +25.37 |
| Variable speed, free | 70.836 | 0.82584 | 0.2967 | 143.20 | 608.10 | +0.00 |
| Variable speed, H₀ fixed | 73.500 | 0.83390 | 0.2924 | 138.69 | 610.65 | +2.55 |
| Variable speed, box | 72.694 | 0.80193 | 0.2878 | 141.06 | 615.34 | +7.24 |
| Variable speed, exact pair | 73.500 | 0.79000 | 0.2837 | 140.19 | 624.05 | +15.95 |

H₀ is in km/s/Mpc. Lower D indicates better agreement. The box is [72.69, 74.31] × [0.778, 0.802]. The matched constant-speed solution is available to the variable family at equal endpoints. A ridge of equivalent transition times and widths then exists. The optimized points are local candidates. There is no proof of global optimality and no universal chi-square significance for extensions with these boundaries.

The best joint candidate has $s_1=0.8706$, $s_2=0.4440$, $a_s/a_c=2.321$ and $m=4.197$. Its physical speed falls from 0.933 c to 0.666 c. X reaches 8.63% of the energy density near z = 7453. The background parameters are p = 5.702, q = 0.600 and z_c = 20000. Both q and z_c reach prior bounds. A separate, wider search at the exact pair gives D = 622.11 at q = 0.382 and z_c = 23891. This is 14.01 above the original free solution. No wider-domain evidence is inferred.

The joint change in D consists of +11.01 in primary Planck, +4.30 in BAO, +1.76 in PR4 lensing, -0.55 in growth and geometry and -0.58 in the two constraints. The move reduces σ₈ from 0.8304 to 0.8124 and Ωₘ from 0.2967 to 0.2837. At fixed H₀ alone the preferred S₈ is 0.8339. The additional cost of imposing the low amplitude is 13.40.

## Marginal results and prior dependence

| Model | H₀, median [68%] | S₈, median [68%] | ESS | Z / Z(ΛCDM) |
|---|---:|---:|---:|---:|
| ΛCDM | 68.47 [68.18, 68.76] | 0.810 [0.803, 0.819] | 126 | 1.00 |
| Constant speed | 69.05 [68.55, 70.37] | 0.819 [0.806, 0.826] | 95 | 0.15 |
| Variable speed | 69.05 [68.54, 70.13] | 0.817 [0.807, 0.828] | 259 | 0.17 |

The ratio Z(variable)/Z(constant) is about **1.08**. Three 256-point scrambles give H₀ medians between 69.01 and 69.16. The small difference in evidence is comparable to the numerical scatter. The prior for each squared speed is uniform between zero and one. For that choice, 55.0% of posterior weight favors a decreasing speed, against 50% before observing the data. The signed change has median and central interval -0.0359 [-0.443, 0.354]. The peak energy fraction gives 0.0168 [0.00442, 0.04]. Marginal results include small X fractions where the extra parameters are weakly constrained.

Two additional 128-draw proposals focused on local distances give H₀ ≈ 72.60 and S₈ ≈ 0.831 when adding 73.50 ± 0.81 (ESS 30). Including the DES ΛCDM summary 0.789 ± 0.012 as well gives 72.10 and 0.813 (ESS 50). This is a sensitivity check. A dedicated 128-draw proposal places 38 points inside the requested box. Their ESS is only 6.4, so the tail is too sparsely sampled to report a reliable joint probability. Use the profile costs above.

## Checks and limits

- Replacing the optical-depth prior by Planck SimAll EE at the same coordinates gives a joint penalty of 14.57. The held-out ACT DR6 spectrum gives a change of +43.64 after two calibration fits. The overlapping CMB modes preclude simply adding this to the main score.
- The maximum absolute difference in S₈ between production and high-resolution profiles is 2.5e-05. The maximum change in corrected D on variable-speed profiles is 0.06. Speed-only changes at fixed background leave BAO and the drag horizon unchanged to numerical precision.
- The DES Y6 public chain provides an additional diagnostic in Ωₘ and S₈. The result remains conditional on compressed cosmological data. A full reanalysis of the DES correlation functions, their nuisance parameters and nonlinear corrections in the new model is still needed. The same applies to tests of other pressure histories or anisotropic stress.

[Profiles](../experiments/ede-sound-speed/profiles.csv) · [Starts](../experiments/ede-sound-speed/multistart.csv) · [Breakdown](../experiments/ede-sound-speed/deltas.csv) · [Intervals](../experiments/ede-sound-speed/intervals.csv) · [Sensitivities](../experiments/ede-sound-speed/sensitivity.csv) · [Audit](../experiments/ede-sound-speed/audit.json)
