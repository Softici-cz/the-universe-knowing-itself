# Can magnitude, speed and history predict the next flight visit?

16 December 2026 · [Issue #8](https://github.com/Softici-cz/the-universe-knowing-itself/issues/8) · [Previous cumulative analysis](../cumulative/README.md)

This plan precedes fitting the combined models. This is retrospective research. We have seen the publications and earlier experiments. We will keep a newly added iron panel entirely out of training and model selection.

## Proposed relationship

For the last two available flight days $P<L$, let $D$ be the signed log₂ deviation from the original preflight reference. Compute only from the prefix through $L$.

$$
M=|D_L|,\quad V=\frac{|D_L-D_P|}{L-P},\quad
H_\tau=\int_0^L e^{-(L-u)/\tau}|D(u)|\,du,\quad
S=\alpha M+\beta V+\gamma H_\tau.
$$

Use the previous exact signed linear interpolation from zero at launch. Examine decay times 0.5, 1, 2, 5, 10, 20, 40, 80 and 160 days, plus the undecayed integral. These predictors have different units. Standardize each by the training mean and population SD, setting constant columns to zero. Provide raw coefficients too. Allow either sign.

- **Primary.** Predict $|D_{\rm next}|<M$ by logistic regression with an intercept and the score. Ties count as no return. Use Brier score, with lower values preferred. Report within-target concordance and what a fixed probability cutoff of 0.5 would do. A closer measurement can arise from variability alone.
- **Secondary.** Predict the size $|D_{\rm next}|$ directly by a separate linear regression with an intercept, clipping predictions below zero. Score mean absolute error in log₂ units. This target does not subtract or compare against the input $M$. Also report persistence and the mean of the last two magnitudes.

Fit the intercept and every subset of the three predictors. Minimize mean logistic loss or half the mean squared residual plus $0.05\|w\|^2/2$ on the standardized slopes. Include an intercept-only control. Choose a decay time separately for each model and endpoint by forward prediction inside early Skylab. Fit on all earlier calibration target dates and predict the next date at days 20.5, 28.5 and 38 (45 forecasts). Minimize Brier score or MAE over those forecasts. Use the shortest time within $10^{-12}$ of the minimum. Refit on all 60 calibration forecasts. Freeze means, scales, coefficients, decay times and scoring rules for transfer.

## Data

Use the [existing splits](../compare_exposure.py) and preflight definitions. The calibration targets are 15 Skylab markers at days 13.5, 20.5, 28.5 and 38. Score each test separately with equal weight per forecast. At each new visit the earlier measured values are available.

| Test | Target days | Forecasts |
|---|---|---:|
| Later Skylab | 46.5 and 58.5 | 30 |
| OSD-530 ISS plasma RNA | Nominal day 120 | 3 |
| Smith et al. ISS blood chemistry | 60, 120 and 180 | 36 |
| Crucian et al. ISS cytokines | 60, 120 and 180 | 30 |
| Zwart et al. ISS iron study | 60, 120 and 180 | 66 |

The new test uses all 11 markers with in-flight means from [Zwart, Morgan and Smith (2013), Table 1](https://doi.org/10.3945/ajcn.112.056465) by sex. Use the paper's L−10 reference, plus the mean of L−180 and L−45 as a sensitivity check. Include the prior alternative cytokine baseline. Group membership varies. Crews can overlap and several markers are derived from others.

## Transfer and controls

A transferable three-term relationship must improve on **each** strict subset, including the intercept alone, on every test for the endpoint in question. Also show the comparison without the three RNA outcomes. For the primary question compare the previously used simple magnitude split and require the full model to beat it too. Inspect which coefficients and rankings survive omitting single calibration markers or target days and moving the ridge penalty to 0.005 or 0.5. Refit all selection steps in each sensitivity run.

- To test actual memory, zero out the contribution to $H_\tau$ from before $P$ with coefficients fixed. Also train a model using only the integral from $P$ to $L$, selecting its own decay time. Report how much of the integral came from the earlier history. A gain explained entirely by the last interval cannot identify a need for older visits.
- Replace unsigned speed by $(|D_L|-|D_P|)/(L-P)$ in a direction-sensitive comparison. Recheck the primary full and magnitude models on the 27 early RNA date scenarios from the previous work.
- Compare the primary full model's Brier advantage over magnitude with its advantage after permuting the flight visits within each test. Keep all markers together, fix the visit dates, use every ordering through the last test day and keep all models frozen. This diagnostic measures how much gain can arise even when time order is removed. It has no sampling or significance interpretation.

Conclusions apply to predictive transfer between these aggregate series. They cannot establish a universal physiological mechanism. Label checks added after scoring as exploratory.
