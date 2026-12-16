# Does accumulated deviation predict compensation?

[Plan recorded before fitting](https://github.com/Softici-cz/the-universe-knowing-itself/blob/b75dc2c00391a54e88111599d7e8a399ca1ef2e8/experiments/iss-adaptation/cumulative/PLAN.md) · [Planned results](results.json) · [Exploratory checks](checks.json) · [Issue #8](https://github.com/Softici-cz/the-universe-knowing-itself/issues/8) · 16 December 2026

**A common cumulative trigger failed both tests.** To predict the next value, early Skylab data selected immediate activation. To predict whether the next observation would move closer to preflight, they selected a positive threshold. That threshold put every RNA and cytokine forecast on the same side. At later Skylab visits, the observed relationship even reversed.

The [previous study](../activation/README.md) tested elapsed time, the first observed change beyond a fixed magnitude, and a fraction of a modeled response. Here we asked whether a modest deviation lasting a long time could have the same predictive effect as a large deviation lasting briefly.

## What accumulates?

Let $D(t)$ be the signed log₂ change from preflight. At the last available visit $L$ we know only the trajectory up to $L$. Define

$$
C(L)=\int_0^L |D(u)|\,du,\qquad d_\Theta=\inf\{t\leq L:C(t)\geq\Theta\}.
$$

The unit is log₂ change times days. For example, an absolute change of 0.1 sustained for ten days adds the same area as 0.5 sustained for two days. The integral can only increase or stay flat, so a resolved deviation still counts in full.

The [integrator](../exposure.py) starts at zero at launch, joins the signed observations by straight lines and splits each interval at a change of sign. Integrating a line from +1 to −1 over four days gives two units of area. Interpolating the magnitudes directly would give four. We invert each linear piece's area analytically to find the crossing day. The next measurement never enters this calculation. A crossing at or after the last training visit gives no information to estimate the slow amplitude.

## Calibration and transfer

We selected one shared setting per rule using 60 forward forecasts on 15 Skylab plasma markers at days 13.5, 20.5, 28.5 and 38. We then held the chosen settings fixed across four tests. The quantitative forecast refits its amplitudes and fast time scale as earlier visits become available. The probability forecast keeps both group probabilities fixed. All analyses are retrospective. The papers and results of earlier experiments were visible during planning.

| Test | Target days | Unit of prediction | Forecasts |
|---|---|---|---:|
| Later Skylab | 46.5, 58.5 | Same 15 markers | 30 |
| ISS plasma RNA | Nominal day 120 | Three panel medians | 3 |
| ISS chemistry | 60, 120, 180 | Six blood markers in two exercise groups | 36 |
| ISS cytokines | 60, 120, 180 | Ten plasma markers from a further study | 30 |

Each forecast receives equal weight within a test. Markers, repeated visits and overlapping histories are dependent. These 99 forecasts do not represent 99 people. We do not assume that different ISS studies have disjoint crews.

### 1. Predicting the next value

We reused the [two opposing terms](../delayed.py). The faster response begins at launch. The slower response starts at $d_\Theta$ if the integral crosses the threshold. We fit both orientations, allowing either amplitude to vanish. The slow time scale is 30 days. Each series selects its own fast time scale from 2, 5, 10 and 20 days using a one-term penalized fit on earlier observations. The objective adds 0.01 times the sum of squared amplitudes to the mean squared residual.

**The best calibration threshold was zero.** Waiting for a positive accumulation increased error. The zero choice persisted in 13 of 15 single-marker omissions and only one of four target-day omissions. Omissions remove terms from the selection score and preserve earlier measurements for later forecasts. The same zero won when delaying activation until the first visit that confirmed a crossing.

Mean absolute errors in log₂ units are shown below. Lower is better. The selected common clock and observed-level rules also started immediately, so their scores equal the first row.

| Rule | Calibration | Later Skylab | RNA | Chemistry | Cytokines |
|---|---:|---:|---:|---:|---:|
| Integrated change, threshold 0 | 0.2779 | 0.1883 | 0.4186 | 0.1576 | 0.2361 |
| Hold previous measurement, threshold 5.657 | 0.2764 | 0.2212 | 0.4373 | **0.1361** | 0.2276 |
| 95% of fast response | 0.2753 | 0.1894 | 0.5370 | 0.1518 | 0.2313 |
| Fast term only | 0.2802 | **0.1859** | 0.3004 | 0.1763 | 0.2383 |
| Last two visits averaged | 0.2551 | 0.2350 | **0.1883** | 0.1415 | 0.2253 |
| All earlier flight visits averaged | **0.2489** | 0.2046 | 0.3418 | 0.1625 | **0.2034** |
| Repeat last visit | 0.3318 | 0.2318 | 0.7736 | 0.1386 | 0.2461 |

Both terms contributed in 17/30, 1/3, 20/36 and 9/30 test forecasts under the primary rule. The alternative that carries the last value forward assumes zero change up to the first sample. Its chemistry improvement depends on a few observations, as examined below.

- **Other assumptions.** Fixing the fast scale at five days selected 22.627, the first grid point above all calibration exposures. Its calibration score tied disabling compensation entirely. With either fast-scale strategy the weaker penalty 0.001 selected 22.627 and the stronger penalty 0.1 selected zero. No choice transferred across all tests.
- **Between grid points.** With the nominal RNA dates and primary penalty, even the lowest possible error for a common threshold exceeds 0.3003 for variable fast scales and 0.2241 for a five-day scale. Averaging the two most recent measurements scores 0.1883. For each threshold interval, monotonic crossing times bound the slow design column. We applied the [earlier numerical bounds](../activation/README.md#could-we-have-missed-a-threshold-between-grid-points) to all feasible coefficient signs, refining intervals near possible minima. The remaining distance between the lower bound and an attained error is below 0.00005. These numerical bounds apply only to this family of fits and the specified inputs.

### 2. Predicting movement toward baseline

This second question requires no exponential model. We count a return toward preflight when $|D_{\rm next}|<|D_L|$. Ties count as no return. A return can result from measurement variation alone. It gives no direct observation of compensation.

The selected cutoff was **1.414 log₂ units × days**. The grid consists of half-integer powers of two plus zero and never. Every cutoff from just above 1.38690 through about 1.53954 gives the same calibration split. The numerical resemblance to $\sqrt{2}$ follows from the grid.

![Exposure ranges at the last available observation and counts on either side of the early Skylab threshold. Every RNA and cytokine forecast was above the cutoff.](coverage.svg)

| Set | Closer below cutoff | Closer at or above cutoff | Cumulative Brier | Current magnitude Brier | Constant Brier |
|---|---:|---:|---:|---:|---:|
| Calibration | 7/32 | 15/28 | 0.2074 | 0.1877 | 0.2322 |
| Later Skylab | 4/5 | 8/25 | 0.2991 | 0.2251 | 0.2408 |
| ISS RNA | No cases | 2/3 | 0.2400 | 0.2238 | 0.3097 |
| ISS chemistry | 2/8 | 11/28 | 0.2426 | 0.2101 | 0.2308 |
| ISS cytokines | No cases | 13/30 | 0.2556 | 0.2644 | 0.2494 |

The Brier score averages squared differences between predicted probabilities and binary outcomes. Lower is better. We used one pseudo-success and one pseudo-failure per group. Calibration supplied probabilities of 23.5% below and 53.3% at or above the cutoff, versus 37.1% for the constant prediction. Only increasing rules with at least ten calibration forecasts on each side were eligible. The [full scores](results.json) include elapsed time, latest magnitude times elapsed time, average magnitude over time and the held-value variant.

The cutoff survived 10/15 marker omissions and 3/4 day omissions. The plan required at least 12 and 3. It beat the constant prediction on RNA alone, where it assigned all three panels the same probability. Referencing the cytokines to the mean of three preflight visits instead moved one of 30 forecasts below the cutoff. The resulting score of 0.2656 still exceeded the constant score of 0.2580.

## Exploratory diagnostics after scoring

**Could a different cutoff separate all four tests?** At nominal dates the largest later Skylab exposure was 35.40 and the smallest RNA exposure was 38.87. The sets do not overlap. None of the 95 distinct nontrivial divisions of the combined test exposures leaves both groups represented in every test. This limits the available test of a shared threshold. It cannot rule out a biological trigger outside the observed ranges.

We also tried the 27 combinations of early RNA visit dates in the [original timing check](../README.md#sensitivity-checks). Nine schedules allowed some common cutoff to split all four sets. None supported a cutoff with a higher observed return rate above it in every test. The calibrated 1.414 threshold put all three RNA panels above the cutoff in every schedule. These scenarios hold values fixed and vary the dates.

**How much does history contribute?** Holding the last observation and target fixed, we tried every permutation of the earlier visit columns per forecast date. The fraction changing sides averaged 3.35% for later Skylab, 1.39% for chemistry and zero for RNA and cytokines. At the first chemistry and cytokine target there is just one possible earlier ordering. Each series contributes far fewer visits than would be needed to identify a detailed time course.

**What if older deviations fade?** For the probability question we tried

$$
C_\tau(L)=\int_0^L e^{-(L-u)/\tau}|D(u)|\,du
$$

with ten decay times from 0.25 to 160 days. Only the original calibration set selected the time and cutoff. Its best finite choice was 0.5 day with a cutoff of 0.0884. The resulting high/low assignments agreed with the simple current magnitude cutoff of 0.2 in **97 of 99** test forecasts. For a smooth interpolant and a short time scale, $C_\tau(L)/\tau$ approaches $|D_L|$. These widely spaced visits cannot resolve a 12-hour response.

| Probability rule | Later Skylab | RNA | Chemistry | Cytokines |
|---|---:|---:|---:|---:|
| Cumulative | 0.2991 | 0.2400 | 0.2426 | 0.2556 |
| Fading | 0.2303 | 0.2271 | 0.2132 | 0.2747 |
| Current magnitude | 0.2251 | 0.2238 | 0.2101 | 0.2644 |

Current magnitude also ranked returns above other outcomes more frequently than the full integral within the same target day in later Skylab, chemistry and cytokines. However, the current observation also defines the return event. Even after scrambling the entire time order, large deviations have more room to shrink. Averaging over all ordered pairs of distinct visits, the magnitude rule's expected Brier gain over the constant was 0.0167, 0.0522 and 0.0328 respectively, compared with observed gains of 0.0158, 0.0207 and −0.0150. This diagnostic keeps the predictions' calibration parameters fixed. It is descriptive and supplies no significance test.

**Is the chemistry gain robust?** Carrying the previous observation forward beat the two-visit mean in ARED (0.1468 vs 0.1887) and lost in iRED (0.1254 vs 0.0942). Removing bone-specific alkaline phosphatase reversed the overall comparison (0.1260 vs 0.1183), as did excluding day 120 from scoring (0.1507 vs 0.1316). The same study supplied the group difference in the [earlier level analysis](../activation/README.md#a-signal-confined-to-one-exercise-group). The two findings share data and cannot establish an exercise effect.

## Data and reproduction

The [earlier files](../activation/README.md#data-and-scope) describe Skylab, NASA OSD-530 v3 and Smith et al. chemistry. We added [80 published group means](crucian2014.csv) in pg/mL from [Crucian et al. (2014), Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4186776/). The [publisher's table](https://doi.org/10.1089/jir.2013.0129) agrees on these entries. Of the 22 markers, ten had a numerical L−180 reference and numerical means on all five flight days. We excluded censored series without replacing below-limit values. We use the paper's L−180 baseline for log₂ ratios. There were 28 participants, with varying numbers per marker and visit. The first two nominal flight days were 15 and 30. A group can change composition between samples.

A more informative test would compare trajectories with similar current deviations but different exposure histories at the same flight day, using repeated measurements from the same people. A separate outcome or independent replicate of the current measurement could reduce the mechanical association with the return definition.

From the repository root with Python 3.12 and the [pinned packages](../requirements.txt), run the commands below. The [planned analysis](../compare_exposure.py) and [additional checks](../exposure_checks.py) use the existing checksum-verified group workbooks. Omit `--download` when cached. The [tests](../test_exposure.py) and [figure](../exposure_figure.py) work offline.

```sh
cd experiments/iss-adaptation
python3 -m unittest -v test_model test_skylab test_opposing test_delayed test_exposure
OPENBLAS_NUM_THREADS=1 python3 compare_exposure.py --download > cumulative/results.json
OPENBLAS_NUM_THREADS=1 python3 exposure_checks.py > cumulative/checks.json
python3 exposure_figure.py
```

OpenAI Codex (GPT-6, 16 December 2026) assisted with study selection, data checks, model design, code, testing, visualization and writing. The analysis awaits independent review.
