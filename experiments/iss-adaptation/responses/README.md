# Can opposing responses predict the next measurement?

[Analysis plan recorded before fitting](https://github.com/Softici-cz/the-universe-knowing-itself/blob/1651e1dbc38da110e60c95845cc0cf2f616cf8f3/experiments/iss-adaptation/responses/PLAN.md) · [Results](results.json) · [Issue #8](https://github.com/Softici-cz/the-universe-knowing-itself/issues/8) · 16 December 2026

**The second response improved the fit to earlier observations but made the main forecasts worse.** Adding a third or fourth term also failed the planned comparison. The clearest benefit appeared in two late Skylab windows with three contributors each. On the ISS, even the best of the four fixed-scale models lost to averaging the two most recent scores.

## What was predicted?

For each Skylab marker, fit only visits earlier than the target. At each new target, add the observations now available and fit again. The main test uses 15 group means at each of three windows excluded from [our earlier experiment](../skylab/README.md). These are days 20–21, 38 and 45–48. Each has six samples. The historical records were visible before model comparison. This is a retrospective test.

For the ISS, use the [same three RNA panels](../README.md) at nominal days 5, 30 and 60 to forecast the last in-flight visit, modeled as day 120. Keep the two studies separate. Each table entry below is a mean absolute error in log₂ units, with equal weight per forecast. Lower is better. Counts refer to forecasts, and observations within each study are dependent.

| Predictor | Skylab primary (45) | ISS (3) | All Skylab (118) | Late Skylab (28) |
|---|---:|---:|---:|---:|
| One term | 0.2656 | 0.2242 | 0.2584 | 0.2875 |
| Two opposing terms | 0.2808 | 0.4190 | 0.2545 | 0.2223 |
| Three alternating terms | 0.2799 | 0.4970 | 0.2562 | 0.2211 |
| Four alternating terms | 0.2815 | 0.7608 | 0.2556 | **0.2123** |
| Two terms in the same direction | 0.2696 | 0.3501 | 0.2587 | 0.2540 |
| Single exponential with fitted time scale | 0.2783 | 0.2558 | 0.2717 | 0.2490 |
| Repeat last | 0.3267 | 0.7736 | 0.2809 | 0.2247 |
| Mean of last two | 0.2728 | **0.1883** | **0.2416** | 0.2196 |
| Mean of all earlier flight scores | **0.2638** | 0.3418 | 0.2512 | 0.3058 |
| No change from preflight | 0.2916 | 1.6904 | 0.2729 | 0.3748 |

The primary and late windows are subsets of the full Skylab column. The full run starts with the forecast for days 13–14, after two early observations. It uses window midpoints. The two late targets are days 73 and 82. The original RNA comparison used a stretched exponential. Here each component is an ordinary exponential with a fixed time scale unless explicitly labeled otherwise.

### What changed when we added terms?

- **Fit versus forecast.** Mean training absolute error across the 45 primary fits fell from 0.1626 to 0.1445 with the opposing pair. Forecast error rose by 5.7%. The pair lost to one term after every single-marker deletion. Dropping a whole visit could reverse that ranking. On days 45–48 the pair won (0.174 versus 0.227), while on day 38 it lost (0.304 versus 0.222).
- **Direction.** The pair got 27 of 44 nonzero next changes right, versus 29 for one term. It got 23 of 26 observed reversals right, leaving only 4 correct calls among the other 18 changes. Averaging the last two mechanically predicts a reversal whenever those scores differ. A high reversal count alone is weak evidence.
- **How many terms contributed?** The two-term fit used both amplitudes in 32 of 45 forecasts. It had a turning point before the target in 28, but only two fell between the last observation and the target. Only one of the 45 three-term fits used all three amplitudes. Across all 118 Skylab forecasts the four-term model never used all four. An extra available time scale can change the selected curve even if a coefficient vanishes.
- **Different crews.** A sensitivity analysis used only windows scheduled for both Skylab 3 and 4 (20–21, 38, 45–48 and 58–59). Starting with two of them yielded 30 forecasts. One term scored 0.1750, two opposing terms 0.2202, and the mean of all earlier scores 0.1753. The preflight reference still pools the full study.

## Model and sensitivity

Work with changes from preflight. The [Skylab transformation](../skylab/README.md) uses log ratios of positive group means. The ISS transformation retains the original count offset and panel medians. A positive or negative fast response can be followed by a slower response of opposite sign.

$$
D(t)=s\sum_{j=1}^K(-1)^{j-1}a_j(1-e^{-t/\tau_j}),
\qquad a_j\ge0,\quad s\in\{-1,1\}.
$$

Take the first $K$ entries of $(5,30,60,120)$ days. Per series, minimize the training mean squared residual plus $0.01\sum_j a_j^2$. The [solver](../opposing.py) tests both signs and all active subsets of columns. Both orientations can collapse to one effective term. We count coefficients with absolute value above $10^{-9}$. The parallel control uses the same first two scales with both coefficients of the same sign.

These time scales come from the sampling schedule and have no prior biological calibration. Doubling or halving them preserves the pair's loss to one term in both main comparisons. Without the penalty, two terms score 0.3173 on Skylab and 0.5192 on ISS. With a stronger penalty of 0.1, the pair narrowly beats one term on Skylab (0.2602 versus 0.2647) but ties it on ISS to four decimals and loses to the two-visit mean there. The primary ranking is therefore sensitive to regularization.

The single fitted exponential uses the original unpenalized 121-point grid. A second check searches the same candidate bank for one or two terms with the main penalty, selecting by training loss only. The bank contains 2, 4, 5, 8, 16, 30, 32, 64 and 128 days. Allowing a second term increases error from 0.2678 to 0.2786 on the main Skylab comparison and from 0.2166 to 0.7624 on the ISS. More freedom to choose the times did not rescue the pair.

## A test independent of the chosen time scales

This exploratory diagnostic was added after the forecast comparison. A pair with positive amplitudes and $\tau_1<\tau_2$ can have at most one turn at positive time. Its derivative vanishes only at

$$
t_*=\frac{\log(a_1\tau_2/(a_2\tau_1))}{1/\tau_1-1/\tau_2}.
$$

If the ratio inside the logarithm is at most one, the turn is outside the positive-time interval. A zero amplitude also precludes an interior turn.

More generally, a nonconstant sum of $K$ distinct exponential responses has at most $K-1$ turns. Divide its derivative by one of its nonzero exponential factors. The resulting function has the same zeros and consists of a constant and at most $K-1$ exponentials. Its derivative contains at most $K-1$ exponential terms. Induction from the one-term case and Rolle's theorem give the bound. Each reversal in the signs of successive nonzero observed differences forces at least one turn for any smooth exact interpolant. This gives a necessary shape condition. Passing it does not guarantee a fit.

### How many turns survive uncertainty?

Allow each published Skylab mean, including the preflight reference, to move independently within a band of zero, one or two reported standard errors (SE). These bands are sensitivity choices, with no simultaneous confidence interpretation. Logarithms and subtraction of a common reference preserve the ordering. The [interval algorithm](../turns.py) minimizes sign changes over the allowed values, ignoring ties. Rounding each feasible value down to the closest endpoint in the union of all interval endpoints preserves feasibility and cannot add turns. This reduces the problem to a finite search over the current endpoint and the last nonzero direction.

| Allowed displacement | Series requiring at least two turns, out of 15 | Series requiring at least three turns |
|---|---:|---:|
| Exact displayed means | 15 | 15 |
| ±1 SE | 8 | 3 |
| ±2 SE | 1 | 0 |

The same counts hold in both NASA editions. Only **insulin** still forces two turns at ±2 SE.

![Insulin group means and two-SE bands for different combinations of Skylab missions](insulin.svg)

In source units the four bands on the left are [15.8, 18.2], [6, 10], [14, 26] and [8, 12]. Every choice goes down, up and down. This rules out the opposing pair as an exact description inside those bands. The middle high point pools Skylab 2 and 3, while the two neighboring points pool Skylab 3 and 4. In the four in-flight windows with that latter pair, a constant value of 9 fits all four insulin bands. This restriction also removes the day 27–30 measurement, so it cannot distinguish a crew effect from a missed peak. The pooled result does not identify a third biological process.

A useful next observation would be a measurement around day 28 in the **same people** measured near days 20 and 38, with a matching preflight reference. Paired trajectories could test whether the reversal occurs within people.

## Data provenance and edition check

We added [73 published means](additional_means.csv) and [their standard errors](additional_se.csv) to the [earlier table](../skylab/measurements.csv), preserving marker order and units. See [the NASA schedule, Table II](https://ntrs.nasa.gov/api/citations/19750006310/downloads/19750006310.pdf#page=3), [1974 Tables V and VI](https://ntrs.nasa.gov/api/citations/19750006310/downloads/19750006310.pdf#page=5) and [the 1989 reproduction of Tables 23-V and 23-VI](https://ntrs.nasa.gov/api/citations/19890010705/downloads/19890010705.pdf#page=9). The editions cover the same missions. They differ in a few entries.

The recorded plan follows the 1989 table, where ACTH is blank on days 73 and 82. The 1974 table instead reports ACTH and omits insulin there. It also prints a different ACTH SE at 45–48. The [1974 overrides](edition_1974.csv) preserve those differences. No missing value is imputed. The primary forecast inputs and targets agree in both editions.

| Late windows only | One term | Two | Three | Four | Mean of last two |
|---|---:|---:|---:|---:|---:|
| 1989 table, 14 markers | 0.2875 | 0.2223 | 0.2211 | 0.2123 | 0.2196 |
| 1974 table, 14 markers | 0.3648 | 0.2927 | 0.2929 | 0.2850 | 0.2929 |
| Common 13 markers | 0.2917 | 0.2268 | 0.2256 | 0.2161 | 0.2254 |

The modest late advantage of the four-term basis persists. Those two targets represent a changing subset of the original crew, with no independent replication. The secondary analysis cannot establish a need for four processes.

## Reproduce

From the repository root with the [existing dependencies](../requirements.txt) installed, use the commands below. The [analysis](../compare_responses.py) reuses the two checksum-verified NASA OSD-530 workbooks from the original study. Omit `--download` when those files are already cached. The [figure](../response_figure.py) and [tests](../test_opposing.py) require no network access.

```sh
cd experiments/iss-adaptation
python3 -m unittest -v test_model test_skylab test_opposing
OPENBLAS_NUM_THREADS=1 python3 compare_responses.py --download > responses/results.json
python3 response_figure.py
```

OpenAI Codex (GPT-6, 16 December 2026) assisted with model design, source checks, code, tests, results, graphics and writing. This is exploratory group-level work pending independent review.
