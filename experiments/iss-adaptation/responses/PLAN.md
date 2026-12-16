# Can opposing responses improve a forecast?

Analysis plan · 16 December 2026 · [Issue #8](https://github.com/Softici-cz/the-universe-knowing-itself/issues/8)

## Question and chronology

The single monotone response missed reversals in [OSD-530](../README.md) and extrapolated poorly in [Skylab](../skylab/README.md). We have already seen the historical tables and the earlier scores. This plan records the comparisons before computing the new fits. It is an exploratory reanalysis.

1. **Main comparison.** Use the three previously unscored six-sample Skylab windows 20–21, 38 and 45–48. Forecast all 15 reported markers at each, then average the 45 absolute errors on the log₂ change scale. Use every earlier flight window and the preflight reference. Never use a later visit to predict an earlier one.
2. **Stress tests.** Report all forecasts from the third flight window onward. Separate the last two windows (three samples, missing ACTH). Also perform a restricted analysis using only in-flight windows with the same scheduled pair of missions, Skylab 3 and 4, once two such windows are available. The only two eligible forecasts in this restricted series are 45–48 and 58–59. The pooled preflight reference remains unchanged.
3. **ISS comparison.** Repeat the original day 5, 30 and 60 to nominal day 120 task with the same three RNA panels. Keep its three dependent targets separate from Skylab. Reuse the preflight transformation for each study. No comparison treats markers as independent participants.

## Models

Use up to four saturating exponential responses. Two terms give exactly the proposed pair, plus its sign-reversed version. For $K$ terms,

$$
D(t)=s\sum_{j=1}^K(-1)^{j-1}a_j(1-e^{-t/\tau_j}),\qquad a_j\ge0,\quad s\in\{-1,1\}.
$$

Use the first $K$ of 5, 30, 60 and 120 days as the primary time scales, anchored to the nominal ISS sampling schedule. Fit signs and amplitudes per series using mean squared residual plus $0.01\sum_j a_j^2$. The penalty limits cancellation in these short series. A zero amplitude is allowed. Report actual component use, as a second term need not produce a turn.

Compare with the last value, mean of the last two, mean of all earlier values, no change from preflight, one ordinary exponential with a fitted time scale, and two terms constrained to the same direction. Repeat with halved and doubled time scales, penalties 0, 0.001 and 0.1, and a training-only search over one or two time scales. Include the two-term formula with no penalty explicitly. Inspect sensitivity to deleting single markers or windows.

Prefer two opposing terms for forecasting only if they improve on one term, the same-direction pair and both simple averages in the main comparison and on ISS. For three or four, require improvement over the smaller models and those controls. Compare the direction of the next change separately from its size. These checks evaluate predictive utility. They cannot identify biological pathways or establish a universal number of processes.
