# Data, priors and diagnostics

## Primary objective

Minimize $D=\boldsymbol r^T\boldsymbol r$ for a vector of 646 residuals. The data blocks have their own covariance. Inter-block covariance is neglected. This approximation includes possible overlap among sky surveys and residual CMB four-point versus two-point correlations. Constant terms in the log likelihood cancel in score differences on identical data.

| Block | Count | Construction |
|---|---:|---|
| CMB | 615 | Planck 2018 Plik-lite v22 foreground-marginalized TT/TE/EE, 613 bins with joint covariance and two low-ℓ temperature bins from [Prince & Dunkley](https://github.com/heatherprince/planck-lite-py) |
| BAO | 13 | [DESI DR2](https://arxiv.org/abs/2503.14738) Gaussian distance vector with covariance. The sound horizon is calculated for each cosmology. |
| Lensing | 9 | [Planck PR4](https://arxiv.org/abs/2206.07773) lensing, $8\le L\le400$. [Windows and linear response](https://github.com/carronj/planck_PR4_lensing) to TT, EE, TE and lensing spectra with the fiducial subtraction |
| Growth and geometry | 7 | [WiggleZ](https://arxiv.org/abs/1204.3674) correlated $F_{\rm AP}$ and $f\sigma_8$ at $z=0.44,0.60,0.73$ using the submatrix of Tables 1 and 2, plus [6dFGS](https://arxiv.org/abs/1204.4725) at $z=0.067$ with $0.423\pm0.055$ |
| Constraints | 2 | Optical depth $\tau=0.055\pm0.009$ as an approximation to large-angle polarization, and calibration $1.0000\pm0.0025$ |

The standard model uses a flat background, a summed neutrino mass of 0.06 eV, CAMB default standard radiation, recombination and primordial helium treatment. Linear matter statistics are evaluated from the transfer functions. Lensing uses CAMB's nonlinear lensing option. Its nonlinear prescription has no dedicated recalibration for the new fluid. The standard BAO and growth compression also assumes standard survey templates. The experiment is conditional on those approximations.

## Priors

| Coordinates | Density |
|---|---|
| H₀, ω_c, ω_b | Uniform on [51,95], [0.08,0.20], [0.017,0.030] |
| n_s, ln(10¹⁰ A_s) | Uniform on [0.85,1.15], [2.7,3.4] |
| τ and gain | Gaussians above, τ truncated to [0.02,0.12] |
| F, p | Uniform on [0,0.18] and [4,6] |
| q, z_c | Log-uniform on [0.6,25] and [1500,20000] |
| Squared speeds | Uniform on [0,1] independently, with one parameter for the constant-speed case |
| a_s/a_c, m | Log-uniform on [0.1,10] and [0.5,12] |

A secondary prior requires both endpoints at or above 0.25, including the normalization change. Other diagnostics vary the optical depth prior and omit individual likelihood blocks. A separate local optimization extends q down to 0.3 and z_c up to 60000. This changes neither the primary model bounds nor its evidence estimate.

## Integration and profiles

1. Scrambled Sobol designs propose four or seven shape coordinates from a normalized mixture of uniform and truncated distributions. A cheap CAMB evaluation with $F=0.035$ in each shape gives an initial proposal direction. There are 256 constant and 3 × 256 variable shapes. Low-resolution scores are discarded.
2. A mixture of three truncated normals proposes F. The remaining seven coordinates use a conditional Gaussian proposal built from finite differences. The sampler uses $100\theta_*$ internally, solves for H₀ in the background and retains the change-of-variable Jacobian for a flat H₀ prior. The F transformation is exact to the numerical precision tested in the saved draws. ΛCDM uses 128 proposals in the seven shared coordinates.
3. Every nonzero weight uses a CAMB spectrum with nonlinear lensing. At production resolution an additive residual correction is interpolated between two high-precision fiducials as a function of F. The raw score is retained. The highest-resolution profiles use direct recalculation. The sensitivity table includes raw production weights. Some CAMB runs issue an integrated-time warning at the final transfer time in CalcScalarSources. Compare the speed controls, the S₈ columns at two resolutions and the independent high-ℓ recalculation in the ACT check.
4. For X the log weight is $-D/2+\ln J-\ln q_{\rm proposal}-\ln 0.18$, up to constants common to all models. For ΛCDM omit the final term. The log mean weight has an arbitrary common additive constant. Only differences with identical data and normalized priors give evidence ratios. ESS is $(\sum w)^2/\sum w^2$. The intervals are weighted marginal 16–84% and 2.5–97.5% quantiles. The spread between scrambles helps diagnose sampling noise. The ESS is a weight concentration statistic and cannot certify convergence.
5. The local distance and joint-box studies draw new proposals with known densities from the original variable-shape design. Shape i has quadrature mass $1/(N q_i)$ and is resampled with probability $p_i$. The new weight corrects for $N p_i$. Scores are recomputed. These draws are kept separate from the main comparison. A sparse or weight-dominated tail should be interpreted qualitatively.
6. Profile searches use regularized local least squares with a bounded step, refreshed derivatives, trial CAMB evaluations and multiple starts. Repeated searches are detailed in the candidate table. For the box a tiny inward offset of 0.002 in H₀ and 0.00005 in S₈ avoids rounding across a boundary. The final fixed-H₀ coordinates are imposed explicitly. For exact S₈, rescale $A_s$ by $(S_{8,\mathrm{target}}/S_{8,\mathrm{computed}})^2$ and rerun the full spectra. Reported profiles are the best points found. A lower score may exist. Boundary optima, the unidentified parameters when $F=0$ and the unidentified transition for equal endpoints preclude a simple universal conversion of $\Delta D$ to Gaussian significance.

## Separate cross-checks

- Local distances from the [H₀ Distance Network](https://www.cfa.harvard.edu/news/scientists-report-most-precise-measurement-yet-universes-expansion) supply a Gaussian $73.50\pm0.81$. The [DES Y6](https://arxiv.org/abs/2601.14559) ΛCDM constraint is $S_8=0.789\pm0.012$. The requested target is 0.790. Only the sensitivity weights use either observation directly.
- The [DES Y6 chain release](https://desdr-server.ncsa.illinois.edu/despublic/y6a2_files/y6_key/chains_release/) also permits a bivariate comparison in Ωₘ and S₈. The fixed-mass chain uses three massive neutrinos with total mass 0.0773062 eV. The mean, covariance and quadratic distances describe a ΛCDM posterior. They do not enter D. A full likelihood treatment for X would require predicting galaxy correlations, bias, shear, nonlinear effects and nuisance parameters for the extended model.
- [Planck SimAll EE](https://github.com/CobayaSampler/cobaya/blob/master/cobaya/likelihoods/planck_2018_lowl/EE.py) uses the released probability table at ℓ = 2…29. At frozen cosmologies the score replaces the optical-depth prior, retaining the calibration penalty. Compare differences only within each scoring rule.
- [ACT DR6](https://arxiv.org/abs/2503.14452) uses the [NASA CMB-only SACC data](https://lambda.gsfc.nasa.gov/data/act/pspipe/sacc_files/dr6_data_cmbonly.tar.gz) with 135 bandpowers and their covariance. At each frozen cosmology we profile two map calibration factors. ACT and Planck partially share sky modes, so the ACT check stays outside the primary likelihood.

Each constant-speed candidate is also included in the variable-speed profile as the exact equal-endpoint limit. The time and width of this transition are then unidentifiable. The ΛCDM constrained fits share the derivative from the zero-fraction reference for initialization and update it after the first step. The main and secondary local searches use different starts, with extra refinement near the most competitive joint solution.
