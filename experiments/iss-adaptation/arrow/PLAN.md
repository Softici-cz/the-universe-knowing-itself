# Can we orient a recording without a known starting state?

16 December 2026 · [Issue #8](https://github.com/Softici-cz/the-universe-knowing-itself/issues/8) · [Earlier order reconstruction](../reference/README.md) · [Related observer experiment](https://github.com/Softici-cz/the-universe-knowing-itself/blob/832ed2368dad156fe1552977a05aeb4d6e854840/research/26-arrow-of-time.md)

## Question and blinding

This plan records the hypotheses before their numerical tests. The earlier order analysis used most of the same observations. It selected a sequence up to reversal and then used preflight to orient it. Here the observer receives a sequence or its exact reverse, with equal prior odds. Order within the supplied film is preserved. No timestamps, sampling gaps, subject identifiers, baseline measurements, level offsets or labels of the ends enter the decision. For paired processes the channel identities and expected direction of coupling are known. Test both orientations with ties worth half a point. A pair of orientations is one experiment.

The distinction matters. The state before recording can be unknown even when we know how a system usually adapts. Without a physical convention or reference ensemble to distinguish a law from its reverse, the labels can be swapped.

## Analytic and simulated experiments

1. **Transient relaxation.** Observe three equally spaced scalar values $Y_j=\mu+A r^{k+j}+\sigma Z_j$ with unknown offset, amplitude and sign, $r=\exp(-\Delta/\tau)$, a delay $k$ in sampling intervals and independent standard normal errors. Count the orientation with the larger first absolute change as forward. Derive and check the exact accuracy, the two-frame limit with an unknown sign and level, and the dependence on memory, adaptation fraction $1-r$, noise and delay. Vary $r$ from fast to slow, $k=0,1,3$ and $|A|/\sigma=0,1,4,10$. Check a longer known-shape matched filter, controls with equal increments and unequal sampling, and symmetric non-Gaussian noise.
2. **Stationary tracking.** Let $X$ be independent standard Gaussian inputs and $B_{t+1}=rB_t+g(1-r)X_t+\sigma Z_{t+1}$ with independent Gaussian noise. Draw the unobserved starting state from the stationary law. Compare a scalar channel, the pair after removing both levels, and the full two-channel likelihood with the stationary start integrated into the law. For three frames orient by the sign of $(2X_1-X_0-X_2)(B_2-B_0)$ for positive gain. Derive its accuracy and the divergence between path distributions. Check different sampling strides, equal noise and equal gain-to-noise ratios of the innovation. Include a reversible control and a sparse-input counterexample. Compare the same physical system under different observations.
3. **General limit.** Relate the optimal equal-prior decision to total variation of the observed path law and its reverse. Check a bound in terms of relative entropy and exhibit cases where memory or a mean divergence alone is insufficient. Report assumptions about noise, symmetry and time-reversal parity. No conversion to heat or physiological entropy is assumed.

Use at least 50,000 independent trials per principal simulated setting with fixed random seeds. Compare analytic and empirical values using Monte Carlo standard errors. Model parameters enter theoretical predictions and model-aware controls. The three-frame direction rules require only observed contrasts.

## Flight data

The fixed rule uses the signed log₂ scale of published measures. In a three-frame clip it selects the end with the larger adjacent absolute change as earlier. For a full length-$n$ film define

$$
S(y)=\frac{\sum_{i=1}^{n-1}(n-2i)|y_i-y_{i-1}|}{(n-2)\sum_{i=1}^{n-1}|y_i-y_{i-1}|}.
$$

Zero variation or $|S|\le 10^{-12}$ gives a tie. Positive means forward. Treat row outcomes as dependent, report each table separately and use an unweighted mean of table accuracies. A shared improvement requires an accuracy strictly above half in every table. Also report raw-unit sensitivity, the score of the whole table by majority vote, and a shared order shuffle across aligned tables. Ordinary rates of reversal cannot decide orientation.

- **Primary.** Use the last three nominally equally spaced in-flight dates (60, 120 and 180) of the seven previously aligned ISS tables plus Okada Tables 2 and 3 together, keeping the same 20 non-pH series as the earlier forecast. Hide the first two flight measurements and everything before launch. Give each group series one vote. Also compare the five-visit rule, every adjacent triple, dropping markers, and common shuffles. These analyses are retrospective.
- **Learned comparison.** On five visits let each signed increment vector have unit Euclidean norm unless constant. Form the outer product minus its reversal in both axes. Classify by its inner product with the mean forward feature from the other tables. Weight training tables equally. Hold the two Smith tables out together. Also hold all Zwart tables out together as a sensitivity check. No tuneable threshold.
- **Other calendars.** Check the first eight Skylab visits, both complete ten-visit editions, and OSD-530 flight measurements. For the latter use all 19 previously selected rows and all remaining rows separately, with no inclusion threshold based on preflight. Use log₂ of the group mean plus one. For each of the three panels take the median signed change across genes per interval. As a sensitivity check, split background rows by their within-clip mean on the original scale (below 1, 1 to below 10, 10 to below 100, at least 100). These are not independent participants.
- **New phase.** Apply the same frozen rule to the four OSD-530 postflight group means, without preflight or flight information. Compare the full film and both triples. Results were not computed on these columns for the earlier experiments. This is another phase of the same cohort. Check both workbooks against their pinned checksums. No individual data will be read or published.

Separate any follow-ups selected after the results. Sampling times, changing contributors and shared processing could all leave directional traces. The object of inference is the orientation of a supplied recording.
