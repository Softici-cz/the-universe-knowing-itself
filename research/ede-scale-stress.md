# Does dynamical anisotropic stress help with the joint H₀ and S₈ target?

**16 December 2026** · [Czech report](../experiments/ede-sound-speed/scale-stress/output/pdf/Rychlost_zvuku_a_napeti.pdf) · [Test plan](../experiments/ede-sound-speed/scale-stress/PLAN.md) · [Equations](../experiments/ede-sound-speed/scale-stress/THEORY.md) · [Likelihood and priors](../experiments/ede-sound-speed/scale-stress/METHODS.md) · [Code and data products](../experiments/ede-sound-speed/scale-stress/README.md)

**The exact pair is feasible. It remains a worse fit.** The best candidate at H₀ = 73.50 km/s/Mpc and S₈ = 0.790 has D = 620.694. The lowest unrestricted D found in the same family is 603.234 at H₀ = 74.298 and S₈ = 0.8378. The gap is **17.46**, compared with **15.95** in the [preceding experiment](ede-sound-speed.md). The exact-target solution improves by 3.36 and the free solution by 4.87. The net change in the gap is **+1.51**.

I used the same smooth early density with a compensated constant term. The pressure response interpolates between low- and high-wavenumber squared speeds, each of which can change with time. The dynamical shear law generalizes [Sabla and Caldwell, model II](https://arxiv.org/abs/2202.08291) using A = ε s(1−s). This choice bounds two directional coefficients. It leaves the photon–baryon sound speed unchanged. A microscopic derivation is open.

## What the data require

D is the sum of squared residuals including the calibration and optical-depth terms. Smaller is better. The primary data are Planck 2018 Plik-lite plus low-T, Planck PR4 lensing, DESI DR2 BAO, WiggleZ and 6dFGS. Neither target enters the free objective. The high-H₀ column fixes only H₀. The box is [72.69,74.31] × [0.778,0.802]. The gap references each row's own free solution. All entries use the direct high-resolution calculation.

| Family | Free D | H₀ fixed D | Box D | Exact pair D | Pair gap |
|---|---:|---:|---:|---:|---:|
| ΛCDM | 612.69 | 892.74 | 868.88 | 1133.36 | 520.66 |
| X, constant speed | 608.10 | 611.10 | 619.52 | 633.47 | 25.37 |
| X, earlier time-only fit | 608.10 | 610.65 | 615.34 | 624.05 | 15.95 |
| Time only, rerun | 608.10 | 610.57 | 614.70 | 624.02 | 15.92 |
| Time plus shear | 606.72 | 608.61 | 612.69 | 622.39 | 15.67 |
| Time and scale | 607.50 | 609.53 | 612.65 | 620.72 | 13.23 |
| Time, scale and shear | 603.23 | 603.54 | 611.65 | 620.69 | 17.46 |

In the full family, fixing H₀ costs 0.31 and gives S₈ = 0.8355. Forcing S₈ down to 0.790 then costs another **17.15**. The box optimum is H₀ = 72.692, S₈ = 0.80195, ΔD = 8.41. The lowest score in the box is near the lower H₀ and upper S₈ boundaries. The exact-pair gap includes Planck spectra (+15.43) and BAO (+2.73). Lensing contributes +0.52, growth and geometry −0.88 and priors −0.35. [Full decomposition](../experiments/ede-sound-speed/scale-stress/deltas.csv).

The first unconstrained search reached H₀ = 70.884, S₈ = 0.8261 with D = 606.431. Removing the H₀ constraint from a separately fitted branch reduced D to 604.636. We then used refreshed derivatives from that branch for all four constraints. A last unrestricted fit starting at the refined H₀-only solution tests whether that point can improve. All of these trials qualify for the comparison. This dependence on initial conditions is a reason to compare the entire candidate table.

### Does the shear term earn its place?

At the exact pair the full family gains 0.029 over the scale-only fit. The first combined fit reached D = 620.874 with ε = 0.426 and k_t = 0.0216 Mpc⁻¹. A second start reached D = 620.767 with ε = 0.034. Releasing the other parameters after switching shear off in this branch reached D = 620.722. The last unconstrained-shear pass for the exact target gives ε = -0.0047. Its score gain over the best zero-shear fit is smaller than the largest difference between corrected and high-resolution scores in this experiment. Similar scores can arise with quite different parameters. The restricted profile and the marginal posterior give little reason to infer a unique shear amplitude.

| Best coordinates | H₀ | S₈ | Ωₘ | σ₈ | r_d in Mpc | F peak | z peak | ε | k_t in Mpc⁻¹ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| free | 74.298 | 0.8378 | 0.2949 | 0.8450 | 136.793 | 0.0978 | 4297 | 0.859 | 0.0397 |
| high | 73.500 | 0.8355 | 0.2955 | 0.8418 | 138.178 | 0.0861 | 4250 | 0.808 | 0.0485 |
| box | 72.692 | 0.8019 | 0.2898 | 0.8160 | 140.707 | 0.0689 | 6086 | 0.459 | 0.0787 |
| pair | 73.500 | 0.7900 | 0.2852 | 0.8102 | 139.839 | 0.0959 | 8955 | -0.005 | 0.0945 |

The target's squared endpoints are (0.4508, 0.5068) at low k and (1.0000, 0.0924) at high k, with a_s/a_c = 3.697 and m = 4.145. Its background has p = 6.0000, q = 0.6000 and z_c = 20000. Turning off shear with everything else fixed changes S₈ by -0.000010 there and by +0.000488 in the free solution. The top-hat integration of the linear power spectrum reproduces CAMB's S₈ to within 1.3e-06. [Fixed-background controls](../experiments/ede-sound-speed/scale-stress/matter.csv).

### Sensitivity to the background prior

At the exact pair p, q and z_c all reach bounds of the main search. A distinct exploratory fit allows q from 0.3 and z_c up to 60,000. It reaches D = **615.959**, q = 0.3047, z_c = 39241, p = 6.0000, F = 0.0813 and ε = 0.578. The earlier time-only test in the same wider ranges gave 622.110. Even this new target candidate is 12.72 points above the primary free fit, which is also allowed in the wider domain. This is a comparison of feasible points. We did not independently integrate or globally optimize the enlarged model. The candidate sits close to the new q floor. Its ACT score is 203.08. [Wider fit](../experiments/ede-sound-speed/scale-stress/wide.csv).

## Marginal inference and sampling limits

The best fit optimizes the joint score locally. Marginal medians integrate over the other parameters and can differ substantially. The main integration uses 512 production proposals and 102.1 effective weighted points, with largest weight 5.8%. The intervals are approximate. The separate proposal stage uses an additional 512 low-resolution spectra solely to locate support.

| Quantity | Median | 16% | 84% | 2.5% | 97.5% |
|---|---:|---:|---:|---:|---:|
| H₀ | 69.15 | 68.53 | 70.17 | 68.20 | 71.02 |
| S₈ | 0.8164 | 0.8067 | 0.8266 | 0.7986 | 0.8356 |
| Ωₘ | 0.2990 | 0.2960 | 0.3027 | 0.2929 | 0.3069 |
| F peak | 0.0174 | 0.0048 | 0.0466 | 0.0006 | 0.0606 |
| ε | -0.025 | -0.705 | 0.610 | -0.947 | 0.959 |
| k_t in Mpc⁻¹ | 0.0395 | 0.0101 | 0.2128 | 0.0059 | 0.4144 |
| A at peak, k = 0.05 | -0.005 | -0.158 | 0.124 | -0.229 | 0.202 |
| s₃ − s₁ | 0.057 | -0.400 | 0.402 | -0.796 | 0.778 |
| s₄ − s₂ | 0.038 | -0.452 | 0.434 | -0.866 | 0.803 |

The local optimizer finds a high-H₀ solution on the p = 6, q = 0.6 and m = 12 boundaries. Only 15 valid draws from the two main scrambles have H₀ above 72, and only 13 have F above 0.08. The weight of the high-H₀ region is particularly uncertain. A denser independent integration around this mode would be needed for precise model odds. In this calculation the positive-shear share of posterior weight is 48.2%. The estimate of log Z relative to the time-only fit is +0.03. The two extended-model scrambles differ in log Z by 0.309. Relative to flat ΛCDM, the log evidence difference is −1.76. The added parameter volume matters. These estimates depend on the assumed prior widths. The sample size precludes a precise odds claim. [All intervals](../experiments/ede-sound-speed/scale-stress/intervals.csv) · [Sensitivity and sampling diagnostics](../experiments/ede-sound-speed/scale-stress/sensitivity.csv).

## External checks

- **ACT DR6** uses 135 CMB-only bands. Profiling two calibration parameters at each fixed cosmology gives 184.61 at the free optimum and 238.53 at the primary exact-pair optimum, ΔD = 53.92. The first combined target candidate gives 218.56. This is a substantial out-of-fit discrepancy. Do not add it to Planck's score because the surveys partly overlap. No joint ACT–Planck fit was performed.
- **Planck SimAll EE** replaces the optical-depth prior at the frozen points. The resulting exact-pair gap is 16.37. The optical-depth prior is removed before adding low-E.
- **Local distances** at 73.50 ± 0.81 reweight a dedicated 128-draw proposal. Medians are H₀ = 72.18 and S₈ = 0.8273 with ESS 47.4. Adding the **DES Y6** compressed ΛCDM result S₈ = 0.789 ± 0.012 gives H₀ = 72.04 and S₈ = 0.8120 with ESS 22.4. Neither calculation is a reanalysis of DES galaxy and lensing data. The [two-dimensional diagnostic](../experiments/ede-sound-speed/scale-stress/des_check.csv) uses the separate fixed-mass ΛCDM chain moments.
- **Joint box**. In the 128 draws aimed specifically at the box, 42 fall inside. Their effective count is 7.0 and the largest conditional weight is 32.1%. The raw volume estimate is 3.9e-06 of the primary integral. It is conditional on a sparse shape design and too fragile for a precise tail probability.

## Numerical audit and interpretation

The [audit](../experiments/ede-sound-speed/scale-stress/audit.json) covers 38 stored candidates and 16 profile selections including nested copies. The zero-extension regression recovers earlier scores to 2.9e-10. Across candidates the maximum absolute difference between the corrected production score and the fine score is 0.0679. The maximum S₈ shift from the separate high-ℓ computation is 2.7e-05. A spline derivative check of the Weyl source has maximum relative L2 error 0.00073. CAMB's integrated-time warnings and the scope of the tests are described in [the methods](../experiments/ede-sound-speed/scale-stress/METHODS.md).

There are local minima and optima on parameter boundaries. Parameters become unidentified in nested limits. The joint likelihood uses compressed survey data and approximate nonlinear lensing. The central distinction is between fitting H₀ alone and fitting it together with S₈. The constrained D improves but its gap to the unrestricted fit grows. This analysis does not establish a detection of scale-dependent pressure or shear.
