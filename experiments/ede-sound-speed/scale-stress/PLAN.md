# Does a scale-dependent pressure response plus scalar shear help?

Primary test registered before computing new spectra. Reuse the [previous likelihood](../METHODS.md), CAMB version, background, geometry, optical-depth prior, calibration and target definitions. We will not include the local H₀ measurement or a DES summary in D. No merger with the main branch is needed for this experiment.

## Model

Use comoving k in inverse Mpc. Let T = 1/[1+(a_s/a)^m], K = k²/(k²+k_t²).

- s_L = (1−T)s₁ + T s₂, s_H = (1−T)s₃ + T s₄.
- s = (1−K)s_L + K s_H is the squared rest-frame sound speed in units of c².
- A = ε s(1−s). Adapt the dynamical shear law (model II of [Sabla and Caldwell](https://arxiv.org/abs/2202.08291)) to these coefficients. Evolve Q = (1+w)σ with the metric source retained.
- Uniform squared endpoints in [0,1], log-uniform k_t in [0.005,0.5] Mpc⁻¹, uniform ε in [−1,1]. This bounds both s−A and s+A/2 in [0,1]. All other ranges follow the previous analysis. No change to the photon-baryon sound speed.
- Compare the original time-only model, scale dependence alone, shear alone and both extensions. Equal endpoint pairs remove the scale dependence. Setting ε = 0 removes the shear. Nonzero ε does not require resolving an independent stochastic initial mode.

## Tests

1. Reproduce the zero-extension profiles. Test whether varying pressure or shear at fixed background preserves distances and changes the spectra. Include direct and derivative contributions of shear to gravitational sources.
2. Fit the free solution, H₀ fixed at 73.50, the joint box [72.69,74.31] × [0.778,0.802] and the exact joint target (73.50,0.790). Repeat selected searches from different starts. Recompute the final comparisons at higher accuracy.
3. Compare both the absolute target score with 624.04996 and its gap from the free solution with 15.94764. Report both differences. A smaller gap alone does not establish a resolution. Include ACT DR6 separately, and replace the optical-depth prior with Planck SimAll EE at the fitted coordinates as a sensitivity check.
4. Quantify prior-volume effects, numerical errors, parameter bounds and finite sampling. Keep the two signal summaries out of the primary posterior. Local optima and weakly identified parameters do not justify a universal significance conversion.
