# Which Measurement Would Separate the Models?

*The Universe Knowing Itself · Research note 08 · 14 December 2026*

[Note 05](05-does-humanity-already-have-enough-data.md) proposed combining four forecast quantities, $D_H/r_d$ and $D_M/r_d$ at z = 0.51 and z = 2.33, to separate flat ΛCDM from the $w_0w_a$ model. With zero added noise the best combination scored 2.054, against 1.131 for the best single quantity.

## Reproduction

From [forecast-moments.json](../experiments/forecast-moments.json) we reproduce 1.131221, 2.054206 and the weights (1, −0.3563, 0.3356, −0.5282). With independent noise of 0.1%, 0.5% and 1% added to each quantity, re-optimised scores are 1.680, 0.952 and 0.643.

## What if we keep the original weights?

The two smallest eigenvalues of the ΛCDM forecast covariance are approximately $10^{-11}$ and $3\times10^{-7}$. In this fit, two combinations of the four distances barely vary under ΛCDM. The original projection lies close to those directions. A very precise observation could therefore test the internal consistency of this model. Measurement noise can quickly overwhelm that advantage.

| Independent error | Fixed weights from note 05 | Best single measurement | Weights optimised for this noise |
| ---: | ---: | ---: | ---: |
| 0% | 2.054 | 1.131 | 2.054 |
| 0.1% | 1.594 | 1.085 | 1.680 |
| 0.5% | 0.491 | 0.726 | 0.952 |
| 1% | 0.251 | 0.538 | 0.643 |

**At 0.5% the fixed combination loses to a single measurement. Recomputing the weights for the expected errors restores the advantage in this model.** The relevant noise model must be specified before evaluating new observations. [Run the comparison](../experiments/forecast.py) or inspect the [output](../experiments/forecast-output.txt).

## Robustness checks

New survey data overlap the earlier release, so we model only the increment over DESI DR2. For a realistic increment the best attainable score is 0.64 with four quantities and 0.72 with all 13 positions.

- A common calibration error had little effect in the scenarios tested.
- Calibration errors that differ between redshifts do hurt it.
- A max–min combination had worst-case efficiency 0.65 on a pre-specified set of scenarios and 0.62 outside it. The note 05 weights had 0.25.

## A dated forward prediction

The project recorded a prediction for the full-survey DESI BAO release on 14 December 2026. The SHA-256 digest of the archived prediction is `e3a2b1b3d695825c81ad6acdb4209edba4303a55accc69072934abb1069185d9`. It covers the increment of the 13 DESI positions over DR2 and uses predictive distributions from both models, conditioned on DR2 BAO and Pantheon+ without the CMB.

**Decision rule.** Let $\ln K$ be the log predictive density under $w_0w_a$ minus that under ΛCDM. Each model passes the absolute-fit check if its Gaussian predictive Mahalanobis distance gives a chi-square tail probability of at least 0.001. Use matching quantities with effective redshifts differing by at most 0.02. Under the nested-data assumption, subtract the old precision matrix from the new one and invert the difference to estimate the covariance of the increment. Return “undecided” if that difference is not positive definite, binning changes or the nesting assumption fails.

- If ln K ≥ ln 10 and $w_0w_a$ also fits in absolute terms, the result supports $w_0w_a$.
- If ln K ≤ −ln 10 and ΛCDM also fits in absolute terms, the result supports ΛCDM.
- If both models fail an absolute-fit test at p < 0.001, the data are incompatible with both.
- Otherwise the result is undecided.

**Calibration on simulations.** If ΛCDM is true, the rule returns "undecided" 99% of the time and wrongly supports $w_0w_a$ 0.7% of the time. If $w_0w_a$ is true, it supports $w_0w_a$ 18% of the time, or 5–28% depending on how much more precise the new data are than DR2.

The prediction is conditional on the overlap model. A file digest alone cannot establish when it was made. The public script reproduces the four-variable table. The full 13-position simulations use archived posterior samples outside this repository.

## Interpretation

Better combination of what we already have can sharpen a test. In this case, though, the apparent gain came mostly from a direction the simpler model fixes almost exactly. A new, independent measurement remains necessary. The most likely outcome of the frozen test is "undecided".

We used separate contexts of one AI model. Independent replication is still needed. None of these numbers is a measured significance or evidence of evolving dark energy.

[Research index](README.md) · The Universe Knowing Itself contributors · [CC BY-SA 4.0](../LICENSE)
