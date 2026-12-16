# Do delayed responses share a trigger?

[Plan committed before fitting](https://github.com/Softici-cz/the-universe-knowing-itself/blob/80105da8c3d52dbc938a5f9f474b2d4c35a5d6e8/experiments/iss-adaptation/activation/PLAN.md) · [Planned results](results.json) · [Exploratory checks](checks.json) · [Issue #8](https://github.com/Softici-cz/the-universe-knowing-itself/issues/8) · 16 December 2026

**No shared trigger passed all three forecast tests.** Allowing different fast time scales suggested starting the opposing response at **95% of the modeled fast response**. This helped relative to immediate activation for ISS blood chemistry. A simple average of the two previous scores still did better there and on ISS plasma RNA. On later Skylab visits, omitting the opposing response did slightly better.

A second finding concerns timing. With the benefit of hindsight, two RNA panels favored starts close to day 52. The sampling schedule and model settings alone predict both dates to within 0.01 day. [The calculation below](#why-day-52-appears-twice) explains how a seemingly precise threshold can arise in a sparse series.

## Forecast test

The [earlier comparison](../responses/README.md) started all terms together. Here the fast term starts at launch and a slower term can start later. We selected one shared setting per rule using four early Skylab targets. For every forecast we used only observations strictly before the target, refitting amplitudes as each visit became available. Each shared trigger stayed fixed across the three tests. The published series and earlier analyses were already available. This is a retrospective test.

| Role | Forecast days | Series | Forecasts |
|---|---|---:|---:|
| Skylab calibration | 13.5, 20.5, 28.5, 38 | 15 plasma markers | 60 |
| Later Skylab | 46.5, 58.5 | Same 15 markers | 30 |
| ISS plasma RNA | Nominal 120, after days 5, 30 and 60 | 3 panel medians | 3 |
| ISS blood chemistry | 60, 120, 180, starting with days 15 and 30 | 6 markers in 2 groups | 36 |

Mean absolute error (MAE) is in log₂ units, lower is better. Each marker and target has equal weight within a column. Forecasts from the same people, related markers and overlapping histories are dependent. We keep the studies separate.

| Predictor | Calibration | Later Skylab | ISS RNA | ISS chemistry |
|---|---:|---:|---:|---:|
| Mean of last two visits | 0.2551 | 0.2350 | **0.1883** | **0.1415** |
| Mean of all earlier flight visits | 0.2489 | 0.2046 | 0.3418 | 0.1625 |
| Fixed fast scale, no slow term | 0.2747 | 0.1987 | 0.2242 | 0.1636 |
| Fixed, immediate slow term | 0.3010 | 0.1916 | 0.4190 | 0.1611 |
| Fixed, observed level 1.6 with interpolation | 0.2747 | 0.1987 | 0.3531 | 0.1636 |
| Fixed, observed level 1.6 at first qualifying visit | 0.2747 | 0.1987 | 1.1155 | 0.1636 |
| Variable fast scale, no slow term | 0.2802 | **0.1859** | 0.3004 | 0.1763 |
| Variable, immediate slow term | 0.2779 | 0.1883 | 0.4186 | 0.1576 |
| Variable, 95% of fast response | 0.2753 | 0.1894 | 0.5370 | 0.1518 |

The plan required a stable interior threshold beating both averages, immediate and absent compensation, and a shared clock in every test. Predicting zero change gave an even smaller calibration error of 0.2259. Repeating the latest value scored 0.1386 on ISS chemistry. The [full output](results.json) includes those controls, individual target days, calibration losses and frequencies of each setting after deletions.

### What the rules selected

Write $g(t;\tau,d)=1-\exp[-\max(0,t-d)/\tau]$. The [two-term model](../delayed.py) is

$$
D(t)=s[A g(t;\tau_f,0)-B g(t;30,d)],\qquad A,B\geq 0,\quad s\in\{-1,1\}.
$$

We minimize the mean squared training residual plus $0.01(A^2+B^2)$, checking both orientations and all active subsets. If onset is at or after the last training visit, the design column is zero and the fitted amplitude is zero. Even with earlier onset, the sign constraints can set an amplitude to zero. A term in the formula need not contribute to a forecast.

- **Clock.** With a common fast scale of five days, every finite delay from the plan lost to disabling the slow term. With a variable scale, the selected clock was immediate.
- **Observed level.** Start at the first positive or negative crossing of an absolute log₂ change $h$ from preflight. Interpolate the signed segment from the origin or previous visit, or wait for the first qualifying sample. The fixed-scale choice of 1.6 was a tie with never activating. It left zero training visits after onset in all 60 calibration forecasts. Only one of the three ISS panels supported a second term at this level. The variable-scale fits selected zero.
- **Modeled fraction.** A fraction $q$ of the fast term's limiting response gives $d=-\tau_f\log(1-q)$. With common $\tau_f$ this is exactly a clock. Calibration chose $q=1$, effectively never. To separate the two interpretations we also selected a fast scale of 2, 5, 10 or 20 days for each series from its earlier visits, using the penalized single-term fit. At the selected $q=0.95$ the delays are about 6, 15, 30 or 60 days. Both coefficients were nonzero in 23/60 calibration forecasts, 9/30 later Skylab forecasts, 3/3 RNA forecasts and 18/36 chemistry forecasts. The fraction specifies the timing of the model term. The fast component was never observed separately.

The 95% setting won by 0.0025 over immediate activation in calibration. It survived 13 of 15 single-marker omissions and two of four target-day omissions. The other day omissions selected 75% and 90%. Omissions remove those errors from the selection score while retaining earlier observations for subsequent forecasts. Weakening the penalty to 0.001 changed the variable fraction to never. At 0.1 it stayed at 95%. Neither sensitivity run passed all tests.

### More staggered terms

We tried all 28 pairs and 56 triples of increasing starts for terms after the first on the finite day grid. The time scales were 5, 30, 60 and 120 days with alternating signs. Calibration chose starts on days 2 and 5 for three terms, and days 3, 5 and 7 for four.

| Model | Later Skylab | ISS RNA | ISS chemistry | Late Skylab 1989 | Late Skylab 1974 |
|---|---:|---:|---:|---:|---:|
| Three simultaneous | 0.1964 | 0.4970 | 0.1649 | 0.2211 | 0.2929 |
| Three staggered | 0.1963 | 0.5134 | 0.1656 | 0.2186 | 0.2912 |
| Four simultaneous | 0.1968 | 0.7608 | 0.1623 | 0.2123 | 0.2850 |
| Four staggered | 0.1963 | 0.7926 | 0.1617 | 0.2095 | 0.2829 |

The modest gain on days 73 and 82 persisted in [both NASA editions](../responses/README.md#data-provenance-and-edition-check). Those windows have three contributors each and 28 errors per edition. In the three main tests, the staggered three-term fit used all three coefficients in only 4 of 69 forecasts. The four-term fit never used all four. Extra time scales can improve a fit through a smaller subset of terms.

## Exploratory checks after scoring

### Could we have missed a threshold between grid points?

We scanned 1,199 delays at 0.1-day spacing, 999 fractions at 0.001 spacing and 1,020 absolute levels at 0.005 log₂ spacing for each fast-scale strategy. For the first-sample rule, the 121 distinct positive training magnitudes across the tests cover every possible nonempty crossing pattern. The zero and never controls handle the endpoints. No setting beat both averages in all three tests. This search deliberately used the test errors as a diagnostic. The planned choices above remain fixed.

For the three ISS RNA panels we also bounded the error **between** grid points. The table gives conservative numerical lower bounds rounded down to three decimals. The two-visit mean scored **0.1883**.

| Common rule for two terms | Fast scale 5 days | Fast scale per panel |
|---|---:|---:|
| Elapsed time | 0.221 | 0.297 |
| Fraction of fast response | 0.221 | 0.299 |
| Interpolated observed change | 0.224 | 0.300 |

The [interval calculation](../activation_bounds.py) holds the nominal dates, input scores, scales and penalty fixed. For each of 24,000 intervals of delay or $-\log(1-q)$, bracket each slow basis value at the endpoints. The level calculation also splits at each observed magnitude, where the first qualifying visit may change. The crossing time is affine within each resulting half-open interval. Any onset after the final training visit is equivalent to onset at that visit.

For fast and slow columns $x,z$, let the diagonal entries of the penalized Gram matrix be $a,c$, the off-diagonal entry $b$, and the two projections $u=x^Ty$ and $v=z^Ty$. Its unrestricted coefficients are $(cu-bv,av-bu)/(ac-b^2)$. When their signs agree, the better boundary is determined by comparing $u^2/a$ with $v^2/c$. We retain every possible solution when an interval leaves the comparison ambiguous. We bound the distance from each possible prediction interval to its target, average the lower bounds, then take the minimum over intervals. Basic interval operations round outward and basis values carry a $10^{-10}$ numerical margin. These bounds describe this specific fit. They do not account for sampling uncertainty.

### Why day 52 appears twice

Giving each RNA panel a separate delay chosen **after seeing the outcome** reduces the variable-scale error to 0.1374. This is an optimistic limit on a fine grid. Mitochondrial and vitamin D receptor panels pick 52.625 and 52.185 days. The mucin panel picks day 60, equivalent to disabling the second term. Neither fitted day-52 onset is an observation in the nominal series.

![The peak shifts from day 38.7 to 52.6 to 66.5 when the last training day shifts from 46 to 60 to 74, holding all other model settings fixed.](timing.svg)

Consider an onset between the last two training visits. Only the final training visit $L$ then informs the second term. On the unrestricted two-coefficient fit, the change in the forecast at $T$ relative to the fast-only fit is the last fast-only residual times

$$
F(w)=\frac{w(k+bw)}{r+vw^2},\qquad w=1-e^{-(L-d)/30}.
$$

Here $r=n\lambda$, $a=x^Tx+r$ for the training fast column, $e=\exp[-(T-L)/30]$, $k=1-e$, $b=e-x_Lx_T/a$ and $v=1-x_L^2/a$. Substituting the two-column solution above gives this expression. Its maximum occurs at the positive root of $kvw^2-2brw-kr=0$, clipped to the feasible range of $w$.

**The multiplier uses no measured response values once the time scales are fixed.** For $L=60$ and $T=120$, the peak falls at days 52.626 and 52.185 with fast scales of 10 and 20 days. On these two panels the retrospective optima coincide with maximum correction. Other data can put the optimum elsewhere or force a coefficient to zero. With the 10-day scale and unchanged dates, changing the penalty from 0.001 to 0.1 moves the peak from day 57.7 to 34.8. The figure shifts the assumed last visit while holding the penalty fixed. The shifts in the figure follow from the assumed schedule alone.

### A signal confined to one exercise group

The interpolated fixed-scale level $h=0.4$ looked promising in the test profiles. It corresponds to a ratio of about 1.32 or 0.76 relative to baseline. It scored 0.1860 on later Skylab and 0.1340 on ISS chemistry, but 0.3358 on ISS RNA. It was chosen for inspection after scoring.

| ISS chemistry subset | Active slow term | Level 0.4 | No slow term | Two-visit mean |
|---|---:|---:|---:|---:|
| iRED | 0/18 | 0.1174 | 0.1174 | 0.0942 |
| ARED | 6/18 | 0.1506 | 0.2098 | 0.1887 |

All the gain over the single response came from ARED. Only two ARED contributors remained at the final visit. The comparison cannot identify an effect of exercise equipment.

### Other RNA features in the same crew

We applied the frozen variable-scale 95% rule to [other OSD-530 features](../README.md#does-the-fitted-shape-transfer). Rows overlap and use the same six people. These are individual RNA features, while the primary test uses three panel medians.

| Minimum preflight mean | Features | 95% trigger | Two-visit mean | All-visit mean |
|---:|---:|---:|---:|---:|
| 1 | 18,612 | 0.7952 | 0.6854 | 0.6641 |
| 10 | 11,714 | 0.7389 | 0.6473 | 0.6131 |
| 100 | 2,909 | 0.3100 | 0.3049 | 0.2564 |

## Data and scope

- [Skylab](../skylab/README.md) uses log₂ ratios of group means to preflight and window midpoints. The mixtures of crews change. The [additional windows and edition differences](../responses/README.md#data-provenance-and-edition-check) use the same published missions.
- [ISS OSD-530 v3](../README.md) uses within-panel medians of gene log₂ ratios with the original count offset of one. Day 120 is nominal and the source allows a pre-return visit.
- The [additional blood means](smith2012.csv) come from [Smith et al. (2012), Table 3, DOI 10.1002/jbmr.1647](https://doi.org/10.1002/jbmr.1647). The study included 13 ISS crewmembers. We used the main two-visit preflight mean, excluding the separate launch-minus-10-day column, and all six table markers with in-flight measurements. They are bone-specific and total alkaline phosphatase (U/L), osteocalcin (ng/mL), 1,25-dihydroxyvitamin D (pmol/L), 25-hydroxyvitamin D (nmol/L) and total calcium (mmol/L). Ionized calcium had no flight values. The iRED sample counts were 8, 8, 7, 6, 5 and the ARED counts were 5, 5, 5, 3, 2. We used log₂ ratios of published group means to each group's own reference.

The studies test transfer across different kinds of measurements. Group means can hide individual thresholds or mimic a delayed response as membership changes. A stronger test would follow the same people across several visits bracketing the proposed onset, with a different sampling schedule and a threshold fixed before outcomes are available.

## Reproduce

From the repository root with Python 3.12 and the [pinned packages](../requirements.txt), run the commands below. The [primary analysis](../compare_activation.py) and [exploratory checks](../activation_checks.py) use checksum-verified public group summaries. Omit `--download` when the [original files](../source.py) are already cached. The [tests](../test_delayed.py) and [figure](../activation_figure.py) run offline.

```sh
cd experiments/iss-adaptation
python3 -m unittest -v test_model test_skylab test_opposing test_delayed
OPENBLAS_NUM_THREADS=1 python3 compare_activation.py --download > activation/results.json
OPENBLAS_NUM_THREADS=1 python3 activation_checks.py > activation/checks.json
python3 activation_figure.py
```

OpenAI Codex (GPT-6, 16 December 2026) assisted with study selection, transcription checks, modeling, code, tests, figures and writing. This analysis awaits independent review.
