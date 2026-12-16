# Can a moving reference predict the next flight measurement?

[Issue #8](https://github.com/Softici-cz/the-universe-knowing-itself/issues/8) · 16 December 2026 · [Initial plan](https://github.com/Softici-cz/the-universe-knowing-itself/blob/3cb23187b408522f6a46cf4ef04b808f427014da/experiments/iss-adaptation/reference/PLAN.md) · [Order test](https://github.com/Softici-cz/the-universe-knowing-itself/blob/17587253806b61e284d3ce1eab10a7ff76e3c152/experiments/iss-adaptation/reference/ORDER_PLAN.md) · [Transfer test](https://github.com/Softici-cz/the-universe-knowing-itself/blob/ec255690784f1796fc86a232cfeb766ae5b70b4c/experiments/iss-adaptation/reference/WEIGHTS_PLAN.md) · [Reproduction](#reproduction)

**The moving reference beat every planned control in two of nine tests.** We then allowed any nonnegative weights on the available visits, shared by all series on the same calendar. With hindsight the best weights improved the weakest table by only 0.78% against the better of two simple forecasts. Requiring improvement on every date made even this much broader problem impossible.

A weaker pattern concerns **the order of samples**. Across seven ISS tables, counting reversals identified the chronological order and its reverse among all 120 possible orderings. With a known preflight starting point, the real order ranked first alone. This was exploratory. Applied separately to another study, the same procedure put the real order 29th.

![The day-60 disagreement and the difference between combined and per-date prediction errors](weights.svg)

## A reference that follows the observed change

The [previous ranking](../combined/README.md) sometimes favored a fresh departure over a persistent one of the same size. We asked whether adaptation of the reference itself could explain that difference. Let $D$ be the signed log₂ departure relative to preflight and $B$ a moving reference in the same units. At the last measured flight day $L$ we start a coupled model for the remaining time $h=T-L$.

$$
\theta \dot D = B-D,\qquad \tau \dot B=D-B.
$$

While forecasting, $\theta D+\tau B$ stays constant and $D-B$ decays at rate $1/\theta+1/\tau$. The exact prediction is

$$
\widehat D_T=(1-r) D_L+rB_L,\qquad
r=\frac{\tau}{\theta+\tau}\left(1-e^{-h(1/\theta+1/\tau)}\right).
$$

Before the forecast, we drive the second equation with linearly interpolated measurements from zero at launch. Over an interval of length $s$ from $P$ to $L$, write $z=s/\tau$, $a=e^{-z}$ and $m=(1-a)/z$. Integrating gives

$$
B_L=aB_P+(m-a)D_P+(1-m)D_L.
$$

Since $a\le m\le 1$, every reference update is a convex average. So is the final prediction. This leads to a test of the **whole family** of such averages, including models we never fit. An additional consequence is that the two states cannot cross one another during an unforced forecast. New input between visits could change that conclusion.

## Frozen predictions on nine tests

We chose the two time constants by mean absolute error (MAE) on 60 early Skylab forecasts. All nine tests then used the same $\tau=40$ days and $\theta=0.5$ days. The latter is the shortest time tried. These are parameters of a smoother applied to sparse data. The samples cannot resolve a half-day response.

Each error below compares the **signed** predicted and observed departures, in log₂ units. Lower is better. The two middle averaging columns use the signed measurements. The [full results](results.json) include the fixed preflight model, a fitted two-visit weight, magnitude errors, and the accuracy of predictions of a move closer to preflight. Bold marks the smallest of the four errors shown.

| Test | Forecasts | Last | Last two mean | All flight mean | Moving reference |
|---|---:|---:|---:|---:|---:|
| Later Skylab | 30 | 0.23178 | 0.23496 | **0.20463** | 0.21749 |
| ISS plasma RNA | 3 | 0.77363 | **0.18835** | 0.34181 | 0.39583 |
| Smith, blood chemistry | 36 | **0.13863** | 0.14146 | 0.16255 | 0.14385 |
| Crucian, cytokines | 30 | 0.24615 | 0.22528 | **0.20344** | 0.34267 |
| Zwart, iron study | 66 | 0.13009 | 0.12851 | 0.13734 | **0.12404** |
| Gabel, bone metabolism | 60 | 0.13962 | **0.13934** | 0.14603 | 0.18159 |
| Smith, urine | 78 | **0.17789** | 0.18919 | 0.18694 | 0.33681 |
| Zwart, serum chemistry (added) | 117 | 0.14919 | 0.15795 | 0.15800 | **0.14585** |
| Zwart, vitamin K (added) | 9 | **0.21566** | 0.36544 | 0.25701 | 0.28196 |

The model beat all five planned controls on iron and serum chemistry, by 3.5% and 2.2% relative to the strongest control. Both wins survived 14 of 15 calibration marker omissions and three of four target-date omissions. However, the two tables share measurements of related quantities. After excluding five overlapping markers, serum MAE rose to 0.09430 against 0.08655 for the all-flight mean. The alternative vitamin K mean also left the moving reference behind the best control. The transfer criterion still failed after excluding the two smallest tests.

**Older history.** Resetting $B_P$ to $D_P$ at the penultimate visit raised the iron and serum errors to 0.13927 and 0.16636. The same reset lowered the urine error from 0.33681 to 0.19996. For cytokines, initializing at the first flight measurement instead of launch cut the error from 0.34267 to 0.20034. Replacing days with visit numbers produced no common improvement. Thus the starting condition and measurement history both matter.

**NASA OSD-530.** On the three panels, the model beat persistence in all 783 calendar scenarios and the two-visit average in none. On the other 18,612 RNA features with a preflight mean of at least one, error was 0.70603, against 0.66409 for the all-flight mean. At a floor of 100, the moving reference won among the planned methods (0.24386 versus 0.25641 for the all-flight mean). These overlapping subsets share the same six contributors.

## How far can any common average go?

Even the continuous two-visit family $D_L+q(D_P-D_L)$ already shows disagreement. To improve on the last value **and** the two-visit mean, cytokines need $0.5000<q<0.5049$ approximately, while the serum study needs $0<q<0.1768$. For Smith's urine measurements the smallest MAE over $0\le q\le 1$ occurs at zero. The [calculation](../moving_reference.py) uses a weighted median of the target ratios and finds both edges of the convex loss sublevel set.

For all seven tables with the same five flight dates we allowed **every convex combination** of preflight and the earlier visits, with a different vector of weights for each target day. Each vector must be common to all series. In each comparison group $g$, let $b_g$ be the smaller sum of absolute errors from persistence and the two-visit mean. We minimized the worst ratio of summed error to $b_g$. A ratio below one means improvement. All 396 target values were visible to the optimizer.

| Definition of comparison group | Lowest possible worst ratio | Meaning |
|---|---:|---|
| One per table, pooling dates | 0.992171 | At most 0.78% improvement in the weakest table |
| One per published stratum within table, pooling dates | 1.06136 | At least one stratum loses by 6.14% or more |
| One per table and date | 1.399195 | At least one comparison loses by 39.92% or more |
| One per table and date, first five tables only | 1.177219 | At least one loses by 17.72% or more |

The [numerical bounds](bounds.json) include all single-table omissions, the two additional tables separately and the alternative data definitions. The date-specific obstruction remains after **every** single-table omission. The 39.92% figure depends on the small vitamin K table. The bounds apply to these observations, weights and benchmarks. They leave open nonlinear, history-dependent or marker-specific coefficients.

### A short proof using only two tables

Consider day 60. Put weight $u$ on day 15, $v$ on the zero preflight departure, and $1-u-v$ on day 30. Each absolute residual is bounded below by the residual times either sign. Pick its sign at $u=0.1059921554$ and $v=0$. Summing within each table and dividing by its benchmark gives the following supporting planes, with coefficients rounded here.

$$
R_{\rm cytokines}\ge 1.510825-1.053188u+0.101640v,
$$

$$
R_{\rm vitamin\ K}\ge 1+3.766273u-0.247827v.
$$

The maximum of these ratios is at least their weighted average. Giving the first plane weight 0.78147186 cancels the $u$ term. The lower bound becomes $1.399195+0.025272v$, hence at least 1.399195 since $v\ge 0$. The stated day-15 weight at $v=0$ attains this bound in both tables. The [calculation](../reference_checks.py) uses full precision.

For the other bounds, the [verifier](../reference_bounds.py) accepts feasible weights $w$ and signed multipliers $s$. If $X$ contains each prefix in its own date block and $y$ contains the targets, then for any weights

$$
s^\top(Xw-y)\ \le\ \max_g R_g(w)\ \sum_g b_g \max_{i\in g}|s_i|.
$$

Minimizing the left side over the simplexes requires just the smallest coefficient in each block, including zero for preflight. Dividing by the positive sum gives a lower bound. Evaluating feasible weights gives an upper bound. The two agree to within $10^{-8}$ for the four saved certificates. This verification needs no optimizer.

## A further study with the weights held fixed

We [froze the best table-level weights](WEIGHTS_PLAN.md) before scoring the Okada tables. Each row below sums to one before rounding. The [full-precision weights](bounds.json) determined all primary comparisons.

| Predict day | Preflight | Day 15 | Day 30 | Day 60 | Day 120 |
|---|---:|---:|---:|---:|---:|
| 60 | 0.03386 | 0.20029 | 0.76585 | — | — |
| 120 | 0 | 0.15404 | 0.03203 | 0.81392 | — |
| 180 | 0 | 0.09350 | 0 | 0.06800 | 0.83850 |

The frozen weights passed the combined comparison on 60 forecasts by a narrow margin. At each individual date one of the two simple forecasts won. The identity of that forecast changed over time, which explains how pooling reversed the result.

| Okada et al. | Last | Two-visit mean | Frozen weights | Moving reference |
|---|---:|---:|---:|---:|
| Day 60 | 0.25518 | 0.17352 | 0.21576 | 0.17672 |
| Day 120 | 0.09669 | 0.15661 | 0.10143 | 0.13505 |
| Day 180 | 0.12109 | 0.09967 | 0.11157 | 0.10521 |
| All days | 0.15765 | 0.14327 | 0.14292 | 0.13899 |

- **Transfer.** Relative to the two-visit mean the full-precision gain was 0.245%. Rounding the weights to hundredths yielded 0.14314 MAE. The full weights won within Table 2 and lost within Table 3. They won in one published group and lost in the other. On the five additional quantities in Table 3 other than calcium, the error was 7.23% above the better control. These are forecasting comparisons with no treatment interpretation.
- **Stability.** In [leave-one-table-out comparisons](transfer.json), learning weights on six of the original seven tables beat both controls in just two held-out tables. Holding out both Smith tables together lost in both. The [exploratory checks](checks.json) on Okada retained the gain after five of ten single-marker omissions. Perturbing group means independently and uniformly by up to half their last reported decimal unit preserved the gain in 1,512 of 2,000 scenarios. This describes sensitivity to rounding alone.

## A weaker relationship about reversals

A change of direction is a local maximum or minimum among three successive observations. With three distinct numbers, ordering them randomly makes the middle observation an extreme in four of six orders. This is the familiar [turning point test](https://userhome.brooklyn.cuny.edu/cbenes/S15M4506LectureNotes.pdf#page=86). With exactly two distinct values the probability of a **strict** reversal is one third. With all equal it is zero.

There is also a scale-dependent pitfall. For an exchangeable triple $(P,L,T)$ with finite second moments, set $x=L-P$ and $y=T-L$. Then $E[x^2]=E[y^2]=E[(x+y)^2]$. Expanding gives $-E[xy]/E[x^2]=1/2$ whenever the denominator is positive. The least-squares forecast $L-qx$ therefore assigns the previous visit weight one half even when the order carries no temporal information. This fact alone says nothing about physiological correction or which weight minimizes absolute error.

Across the initial nine tests, 204 of 429 triples reversed, 140 continued and 85 had a tie between adjacent visits. Permuting within each triple gives an expectation of 240 reversals. Eight tests were below their own expectation and the three RNA panels were exactly at theirs. The same eight showed a deficit after excluding every tied triple. Only one test had more continuations than reversals. **Fewer reversals than shuffled data can coexist with more reversals than continuations.**

We then [fixed this weaker claim](ORDER_PLAN.md) and tested the two further Okada tables. This analysis includes pH and uses 66 triples. The [order results](order.json) support the direction of the claim, with limited separation from other orders.

| Okada series | Triples | Reversals | Expected | Reversals / triples with three distinct values |
|---|---:|---:|---:|---:|
| ARED+ALN | 33 | 18 | 19.33 | 18 / 28 |
| ARED | 33 | 20 | 21.33 | 19 / 31 |
| Combined | 66 | 38 | 40.67 | 37 / 59 |

The combined deficit survived every single-marker omission. All of it came from Table 2. Table 3 had exactly 24 reversals against 24 expected. Separate derived indices in Table 4 had 20 against 20. Shuffling all five columns together produced a deficit at least as large in 36 of 120 orders. The early Skylab calibration data and the broadest RNA subset showed a surplus. The two late Skylab windows together showed a small deficit in both source editions. Comparisons here reuse trajectories, so the counts cannot be interpreted as independent trials.

### Can we reconstruct time order?

For each ordering of the five flight visits, we counted reversals minus the expectation after allowing for ties in the resulting triples. We kept each visit's measurements together across the seven tables. There were 186 reversals against 220.67 expected in the true order. **Only days 15, 30, 60, 120, 180 and their exact reverse minimized the score.** Reversing any sequence preserves this statistic. It cannot determine the direction of time without additional information.

The following [reconstruction checks](sequence.json) are exploratory. We looked at them after seeing the two winning orders. A known preflight value allows a further triple at the start of each series. On the seven tables together, this made the true direction the unique winner. The ranking lists how many orders scored strictly better and how many tied the true order, including the true order itself.

| Data with preflight first | Orders | Better | Equal |
|---|---:|---:|---:|
| Seven ISS tables together | 120 | 0 | 1 |
| Same set excluding Smith urine | 120 | 2 | 1 |
| Okada, Tables 2 and 3 | 120 | 28 | 1 |
| Three ISS RNA panels | 24 | 5 | 2 |
| First eight Skylab visits | 40,320 | 19,092 | 964 |

The anchored result held in six of seven single-table omissions. Without the anchor the two winning orders survived four omissions. No single table alone recovered just those two orders. Equal table weighting, the unadjusted number of turns and total absolute change each found the same pair on the combined data. The [subset checks](checks.json) show sensitivity to the available measurements. For the RNA and Skylab sequence checks we use all consecutive triples, while the earlier reversal test uses only triples ending on the designated forecast dates.

## Data and scope

The [earlier studies](../combined/README.md#data-and-limits) describe the Skylab summaries, NASA OSD-530 v3, the preflight references and all seven existing tests. The new tables were located and inspected before their numerical tests. All data are published group summaries. The ISS studies can include the same people, have unequal gaps and differing numbers of contributors, and include correlated markers. Forecast counts and feature counts are not crew sizes.

- [Zwart et al. (2022), Table 1](https://doi.org/10.1152/japplphysiol.00024.2022) reports data from up to 65 astronauts. [Thirteen serum measures](zwart2022.csv) have preflight and five in-flight means in all three groups. We omitted hematocrit, hemoglobin and fibrinogen because flight means were unavailable. The sensitivity check removes transthyretin, iron, ferritin, ceruloplasmin and hsCRP.
- [Zwart et al. (2011), Table 1](https://doi.org/10.1002/jbmr.289) gives [three vitamin K measures](zwart2011.csv) from up to 15 astronauts. We used the reported day-60 phylloquinone mean of 1.7 and separately checked 0.9, the source's value after excluding an outlier.
- [Okada et al. (2022)](https://doi.org/10.1002/jbm4.10550) compared two groups of seven and ten astronauts. The [additional group means](okada2022.csv) come from [Table 2](https://academic.oup.com/view-large/433527339), [Table 3](https://academic.oup.com/view-large/433527342) and [Table 4](https://academic.oup.com/view-large/433527347). Creatinine appears once, in mg/d. We use pH for order comparisons only and keep the five derived indices separate.

The new columns retain the published units. Primary forecasts use each row's own log₂ ratio to its preflight value. A strict reversal is invariant under a strictly monotone transformation of an entire series. Aggregate measurements do not identify a response within an individual. These tests establish limits on common weights, with no claim of an underlying biological time scale.

## Reproduction

Use Python 3.12 and the [pinned packages](../requirements.txt). The saved solutions can be checked with NumPy alone alongside the existing project dependencies. Generating new optimization solutions and the table omissions also uses [SciPy](requirements.txt). The solver can choose a different optimal point in a nonunique solution. Use the committed weights for the frozen test. From the repository root run

```sh
cd experiments/iss-adaptation
export OPENBLAS_NUM_THREADS=1
python3 -m unittest -v test_model test_skylab test_opposing test_delayed test_exposure test_combined test_reference
python3 compare_reference.py --download > reference/results.json
python3 reference_bounds.py --verify
python3 reference_transfer.py --omissions > reference/transfer.json
python3 reference_order.py > reference/order.json
python3 reference_checks.py > reference/checks.json
python3 reference_sequence.py > reference/sequence.json
python3 reference_figure.py
```

Omit `--download` when the [verified group workbooks](../source.py) are already cached. To regenerate the linear program separately, run `python3 reference_bounds.py > /tmp/iss-bounds.json` or choose another output outside the working tree. Running `python3 reference_transfer.py` alone checks the new study without SciPy. The [tests](../test_reference.py) run offline. No participant records or source workbooks are committed.

OpenAI Codex (GPT-6, 16 December 2026) assisted with study selection, data checks, derivations, programming, testing, visualization and writing. Independent review remains open.
