# Can accumulated deviation predict compensation?

16 December 2026 · [Issue #8](https://github.com/Softici-cz/the-universe-knowing-itself/issues/8) · [Previous experiment](../activation/README.md)

This is a retrospective extension. We have seen the papers and earlier results, including the limits of the two-term model on ISS RNA. This plan precedes fitting the cumulative rules. The two questions below separate the predictive value of an exposure threshold from the choice of a particular response curve.

## Exposure and forecasts

Let $D$ be the original signed log₂ change from preflight. From a zero at launch, interpolate linearly between **signed** observations through the last training day $L$. Define

$$
C(t)=\int_0^t |D(u)|\,du,\qquad d_\Theta=\inf\{t:C(t)\geq\Theta\}.
$$

Split sign-changing segments at zero and integrate exactly. Use log₂ units times days. Once crossed, the threshold stays crossed. A threshold of zero means immediate onset. No crossing in the training prefix leaves the slow term inactive. Never infer a crossing from the held-out measurement.

1. **Forecast the next value.** Reuse the [opposing response](../delayed.py) with fast scale selected per prefix from 2, 5, 10 and 20 days and slow scale 30 days. The earlier fixed five-day variant already has an RNA error floor above the two-visit mean even for arbitrary panel delays. Keep it as a sensitivity check. Fit both orientations with mean squared error plus 0.01 times the sum of squared amplitudes. Recheck at 0.001 and 0.1. Compare mean absolute log₂ error (MAE) against simultaneous onset, fast term alone, common clock, absolute level, fraction of fast response, and the last-two and all-history flight means. Reuse earlier comparison grids, extending the clock with days 21, 28, 42, 56, 84 and 112. Report persistence too.
2. **Predict whether the next measurement is closer to baseline.** Use the observable event $|D_{\rm next}|<|D_L|$ with ties counted as no improvement. This is a proxy for compensation. Learn two probabilities below and above the threshold, with one pseudo-success and one pseudo-failure per group. Require at least 10 calibration examples on each side and a higher estimated probability above the threshold. Include the pooled smoothed rate as the no-split option. Choose by mean squared probability error (Brier score), breaking ties in favor of no split and then the smallest threshold. Compare to the same rule with $L$, $|D_L|$, $L|D_L|$ and $C(L)/L$ as inputs. Use the clock, level, cumulative and level grids respectively. Freeze thresholds and probabilities before testing. Report how many forecasts fall on either side. A rule with all observations on one side cannot demonstrate discrimination there.

For cumulative thresholds use zero, $2^{j/2}$ for integer $j=-12,\ldots,16$, and never. Choose a single shared threshold per rule on calibration forecasts alone. Break MAE ties within $10^{-12}$ by selecting the smallest setting. Report whether a finite choice receives support, how often both terms are active, and selection after deleting one marker or one target day from the calibration score. Check if waiting until the first observed crossing visit changes the result. Also compare carrying the previous observed value forward between visits, starting at zero. For RNA apply the previous interval error calculation to the entire range of common cumulative thresholds.

## Data and decision

Use the [previous definitions](../activation/PLAN.md) and add a separate ISS cytokine study. At each target use only strictly earlier visits, adding a completed visit to history for the next forecast. Weight series and targets equally inside each set. Never pool studies for scoring.

- Calibration uses Skylab windows centered on days 13.5, 20.5, 28.5 and 38 (60 forecasts).
- Tests use later Skylab days 46.5 and 58.5, OSD-530 RNA at nominal day 120, Smith et al. blood chemistry on days 60, 120 and 180 and [Crucian et al. (2014), Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4186776/) on days 60, 120 and 180. For the latter use the paper's L−180 reference and all markers with numerical reference and flight means, without imputing values below detection. Check the arithmetic mean of three preflight means as an alternative reference with the original rules frozen.
- A portable trigger must be finite and positive, improve on all main comparators in every test for its question, and give the same choice in at least 12 of 15 marker omissions and 3 of 4 target-day omissions. For probability forecasts require both sides represented in each test. A small or one-sided sample limits what can be learned even if errors improve.

The studies contain group averages and repeated measurements. They cannot establish an individual biological trigger. Label additional diagnostics after scoring as exploratory.
