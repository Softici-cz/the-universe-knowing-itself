# Do magnitude, speed and history predict a return toward preflight?

[Issue #8](https://github.com/Softici-cz/the-universe-knowing-itself/issues/8) · 16 December 2026 · [Initial plan](https://github.com/Softici-cz/the-universe-knowing-itself/blob/3c2ede18f4f7e5146d341c66cb36c4884bf3b24d/experiments/iss-adaptation/combined/PLAN.md) · [Second plan](https://github.com/Softici-cz/the-universe-knowing-itself/blob/040809c94a5914564afb1a97acebbc0f8bfb2157/experiments/iss-adaptation/combined/RANK_PLAN.md) · [Reproduction](#reproduction)

**We found no three-term rule that transferred across all the tested measurements.** The probability model beat the planned simpler alternatives in one of five tests, the ISS iron study. Removing all history before the last two measurements left every yes/no prediction unchanged. For the size of the next deviation, averaging the last two magnitudes gave smaller errors on all five tests.

We also tried a weaker claim. Could one score **rank** markers by how likely they were to move closer to preflight? A rule selected using the first five tests did well on a further table of bone metabolism markers. Dropping speed made it even better there. On a further table of urine measurements the full score ordered only 47.4% of comparable pairs correctly.

## What we predicted

The [previous experiment](../cumulative/README.md) asked if accumulated deviation alone predicts a return. This time we combined the current magnitude, the speed of the most recent change and a history that gives greater weight to recent deviations. For signed log₂ deviation $D$ and the last two observed flight days $P<L$, the inputs are

$$
M=|D_L|,\qquad V=\frac{|D_L-D_P|}{L-P},\qquad
H_\tau(L)=\int_0^L e^{-(L-u)/\tau}|D(u)|\,du.
$$

We start at zero at launch, connect the signed observations by straight lines and integrate each piece exactly, splitting at zero. Speed uses the change in signed departure. A move from −0.5 to +0.5 has speed $1/(L-P)$ even though magnitude stays constant at the two visits. Time is in days. Only visits through $L$ enter the inputs.

1. **Probability of a return.** Predict whether the next measured magnitude will be strictly smaller than $M$. A tie counts as no return. A large current deviation leaves more room for a decrease, even under random variation.
2. **Size of the next deviation.** Predict the next absolute deviation directly. This target avoids using the current observation in the outcome definition.

[Model fitting](../combined_model.py) used 15 Skylab markers at four target days (13.5, 20.5, 28.5 and 38). Within these 60 forecasts we chose a decay time for each model and outcome by predicting the last three dates in order using only earlier target dates. We tried ten times from half a day through infinite memory. Standardization used each training fold's means and population standard deviations. The slope penalty was $0.05\|w\|^2/2$ with a free intercept. We refit once on all 60, then held the entire model fixed. Later forecasts use earlier observed visits as they become available.

A shared three-term relationship had to beat the intercept alone and all six one- and two-term alternatives in **every** test. For probability it also had to beat the previous split at $M=0.2$. Both outcomes failed this criterion even when we omitted the three RNA forecasts. These are retrospective comparisons of dependent group summaries. The five tests contain 165 forecasts, with many repeated observations of the same markers and people.

## Probability of a return

The selected logistic model in the original units was

$$
\operatorname{logit}(p)=-1.190151+2.005786M-2.680034V+4.824899H_{0.5}.
$$

Lower Brier scores mean smaller squared probability errors. The last column compares the actual number of returns with the number called at $p\geq 0.5$.

| Test and target days | Forecasts | Magnitude | Previous split | Three terms | Observed / called |
|---|---:|---:|---:|---:|---:|
| Later Skylab, 46.5 and 58.5 | 30 | 0.24065 | 0.22507 | 0.25281 | 12 / 7 |
| ISS plasma RNA, nominal 120 | 3 | 0.31323 | 0.22376 | 0.32861 | 2 / 3 |
| ISS blood chemistry, 60, 120, 180 | 36 | 0.19202 | 0.21007 | 0.19343 | 13 / 12 |
| ISS cytokines, 60, 120, 180 | 30 | 0.25986 | 0.26443 | 0.28410 | 13 / 21 |
| ISS iron study, 60, 120, 180 | 66 | 0.23595 | 0.22868 | **0.22584** | 33 / 17 |

[Full results](results.json) include every subset, per-date errors, concordance, an independently fitted last-interval model (`MVR`) and a directional comparison (`MWH`) using $(|D_L|-|D_P|)/(L-P)$. Direction helped in chemistry and cytokines but lost to the original three terms in iron. Across 27 plausible early RNA calendars, the original three terms never beat magnitude alone.

### How much of the past actually mattered?

For any path and exponential time constant, splitting the integral at the penultimate visit gives

$$
H_\tau(L)=H_{\tau,[P,L]}(L)+e^{-(L-P)/\tau}H_\tau(P).
$$

This identity gives a useful bound independent of the fitted data. Since the logistic function has derivative at most $1/4$, deleting the older part while holding all coefficients fixed changes its probability by at most

$$
|\Delta p|\leq \frac{|\gamma|}{4} e^{-(L-P)/\tau} H_\tau(P),
$$

where $\gamma$ is the raw history coefficient. At the selected half-day time constant and a minimum test gap of 8.5 days, the carryover factor is at most $e^{-17}$, about $4.14\times10^{-8}$. Using the actual histories gives an upper bound of $2.42\times10^{-8}$ across the tests. The largest observed probability change was $1.36\times10^{-8}$ or less. **Zero of 165 calls changed.**

Half a day was the lower edge of the grid. It cannot establish a 12-hour biological time scale with these sampling intervals. The calibration correlation between $M$ and $H_{0.5}$ was 0.9924. In an exploratory check, replacing $H_\tau$ by $\tau M$ without refitting slightly improved the iron Brier score to 0.22527. Giving magnitude a second copy alongside speed and refitting yielded 0.22745. Under a squared penalty, duplicate predictors can share a coefficient and reduce the penalty. A gain from an extra term can therefore occur with no extra historical information.

### Where the iron result holds

- In the [planned checks](checks.json), the full model still beat magnitude on iron after each of 15 single-marker and four single-target omissions from calibration. It beat every planned control in 14 of 15 and three of four runs respectively. Increasing the penalty from 0.05 to 0.5 reversed the speed coefficient. Neither alternative penalty produced a shared winner.
- In the [exploratory checks](diagnostics.json), dropping each iron marker in turn from evaluation preserved the gain over magnitude in 11 of 11 cases and over all planned controls in seven. The gain over magnitude was 0.00594 in women and 0.01427 in men. The earlier magnitude split won in men.
- We reordered entire flight columns together, held dates and model parameters fixed, and recomputed inputs and outcomes. Only 2 of 120 orders in the iron study matched or exceeded the chronological gain over magnitude. The respective counts were 39,624/40,320 in later Skylab, 9/24 in RNA, 104/120 in chemistry and 108/120 in cytokines. These counts describe sensitivity to time order. Repeated observations, changing groups and nonexchangeable dates preclude treating them as significance tests.

## Size of the next deviation

The second model selected ten days of memory. Its fitted magnitude was

$$
\widehat{|D_{\mathrm{next}}|}=\max(0,0.132778-0.341089M+0.122488V+0.128636H_{10}).
$$

Mean absolute error is in log₂ units. Lower is better. Removing older history keeps the fitted coefficients fixed.

| Test | Magnitude regression | Three terms | Remove history before P | Repeat last | Mean of last two magnitudes |
|---|---:|---:|---:|---:|---:|
| Later Skylab | 0.23210 | 0.21676 | 0.21707 | **0.16682** | 0.16877 |
| ISS plasma RNA | 1.38177 | 0.33784 | 0.37800 | 0.77363 | **0.18835** |
| ISS blood chemistry | 0.15751 | 0.13730 | 0.12890 | 0.13292 | **0.11843** |
| ISS cytokines | 0.54806 | 0.18975 | 0.21182 | 0.22966 | **0.16496** |
| ISS iron study | 0.19423 | 0.16781 | 0.15102 | 0.11849 | **0.11339** |

The full model beat all fitted subsets in the four ISS tests. History alone did better on later Skylab (0.21195). Removing older history hurt in RNA and cytokines but helped in chemistry and iron. Ten days survived 14 of 15 calibration marker omissions. Omitting each calibration target day in turn selected 2, 1, 5 and 0.5 days. The two-visit mean remains a useful benchmark for this outcome.

## A counterexample for rules that increase in all three inputs

In [NASA OSD-530](https://osdr.nasa.gov/bio/repo/data/studies/OSD-530), the mucin panel had the largest magnitude and speed through nominal day 60. At the next visit only this panel moved farther away.

| Panel | Magnitude on day 60 | Speed from day 30 to 60 | Magnitude on day 120 |
|---|---:|---:|---:|
| Mitochondrial | 1.3123 | 0.00905 | 0.9836 |
| Mucins | 1.3815 | 0.12391 | 3.2752 |
| Vitamin D receptor pathway | 0.9110 | 0.00220 | 0.8125 |

Under our interpolation, the mucin magnitude also stayed at least as large as each other magnitude **throughout** the observed prefix. The [path check](../combined_diagnostics.py) compares endpoints and all internal zeros of the two curves, their sum and their difference. Between successive points the difference of magnitudes is linear. The ordering held in all 27 calendar variants.

Consequently any integral of magnitude with a common nonnegative time weight gives mucins at least as much history. A score nondecreasing in all three inputs cannot rank either returning panel strictly above mucins here. This rules out perfect ordering by that family on this example. The example has just two comparable pairs, relies on interpolation and allows other explanations. In particular the fitted logistic model allows a negative speed coefficient.

## Can one score at least order the markers?

For each target date we paired each returning series with each series that did not return. A pair scores one if the returning series ranks higher, half for a tie and zero otherwise. We give each pair equal weight within a table. Individual series appear in many pairs. The measure assesses ordering only and supplies no common probability threshold.

**Exploratory search.** We reused early Skylab and **all five** previous tests. The [search](diagnostics.json) evaluated 11,540 settings from coprime integer weights between −5 and 5 and ten decay times. Of these, 392 scored above half on every set. Maximizing the worst concordance, with ties broken by average concordance, shorter decay, smaller absolute weight sum and lexicographic order, selected

$$
R=2z_M+z_V-z_{H_5}.
$$

Each $z$ uses the early Skylab mean and population SD. For ordering, this is equivalent to approximately $M+1.78534V-0.16691H_5$ with time in days. At equal current magnitude and speed the score favors a smaller recent history. It gives a higher rank to a fresh departure than to a persistent one. Leaving one of the five tests out of the search recovered the same setting three times. In the other two runs the speed coefficient changed sign.

**Two further tables.** We [recorded the score and decision rule](RANK_PLAN.md) before calculating results on the two additional tables. Each table had to score above half and beat magnitude and every one-term deletion, retaining the original weights. Both tests failed. No further weights were chosen.

![Pairwise ordering for magnitude and the selected three-term score, with the two further tables separated from the five used to choose the score](ranking.svg)

| Further table | Forecasts | Pairs | Magnitude | Drop history | Drop speed | Drop magnitude | All three | Earlier logistic |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Gabel, bone metabolism | 60 | 283 | 64.7% | 65.0% | **69.6%** | 34.3% | 68.2% | 65.0% |
| Smith, urine | 78 | 458 | 52.0% | 51.7% | 46.9% | 46.7% | 47.4% | **52.4%** |

In Gabel the score earned 193 of 283 points, ten more than magnitude alone. Dropping speed raised this to 197. In Smith it earned 217 of 458, 21 fewer than magnitude. The score lost to magnitude on all three urine dates. The two tables come from published work and were located before we fixed the score. Smith's urine measurements share participants with an earlier test.

In the [further checks](rank.json), no single-marker omission changed either decision. Gains at least as large as the chronological gain over magnitude appeared in 56 of 120 visit orders in Gabel and 118 of 120 in Smith. Exploratory removal of ratios also left both decisions unchanged. These results give little support for a common ordering beyond the data used to choose it.

## Data and limits

The [earlier analysis](../activation/README.md#data-and-scope) details Skylab, ISS plasma RNA and blood chemistry. We kept the [cytokine data and baseline](../cumulative/README.md#data-and-reproduction). The RNA scores use panel medians of gene-wise log₂ changes from the original three-visit preflight reference with a pseudocount of one. The new CSVs contain published group summaries in their original units. We use log₂ ratios to each series' own reference. The five nominal flight days in all three new tables are 15, 30, 60, 120 and 180. Forecasts begin at day 60.

- **[Zwart, Morgan and Smith (2013), Table 1](https://doi.org/10.3945/ajcn.112.056465).** [Eleven iron and related markers](zwart2013.csv) with flight measurements, separately for women and men. The study involved 23 people on ISS expeditions 14–27. We used the L−10 means. Using the average of L−180 and L−45 instead preserved the gain over magnitude for probability (0.24494 vs 0.26107) and reversed it for size (0.18539 vs 0.16142). We followed the publisher's HTML for day-180 iron, 25 for women and 26 for men. A PDF text extraction interchanged the entries. Swapping them left the Brier score unchanged and shifted size error from 0.16781 to 0.16696.
- **[Gabel et al. (2022), Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC8862023/).** [Twenty series](gabel2022.csv) of medians from 17 astronauts, with 14, 13, 14, 13 and 15 contributors at the five flight visits. We used 86 for preflight 25-hydroxyvitamin D in the HTML table. Using 76 from a PDF text rendering gave 69.1% for the score and 70.6% without speed.
- **[Smith et al. (2012), Table 4](https://doi.org/10.1002/jbmr.1647).** [Thirteen urine measures](smith2012_urine.csv) in each of the iRED and ARED groups. The same 13 participants contributed to the earlier blood chemistry study. Only four and two, respectively, contributed urine data at day 180. Each exercise group uses its own preflight mean.

Group composition changes and some markers are derived from others. Published means and medians can move even if no individual follows their trajectory. Some expeditions overlap across studies. These retrospective forecasts cannot identify a physiological trigger, estimate individual responses or establish that a history effect is absent. To distinguish an older-history effect from recent movement, the most informative comparison would match current magnitude, speed and sampling gaps within the same visit, then contrast different earlier trajectories measured in the same participants over time.

## Reproduction

Use Python 3.12 with the [pinned packages](../requirements.txt). From the repository root run the following. Omit `--download` when the [checksum-verified group workbooks](../source.py) are already cached.

```sh
cd experiments/iss-adaptation
export OPENBLAS_NUM_THREADS=1
python3 -m unittest -v test_model test_skylab test_opposing test_delayed test_exposure test_combined
python3 compare_combined.py --download > combined/results.json
python3 combined_checks.py > combined/checks.json
python3 combined_diagnostics.py > combined/diagnostics.json
python3 combined_rank.py > combined/rank.json
python3 combined_figure.py
```

The [planned forecasts](../compare_combined.py) and [sensitivity runs](../combined_checks.py) precede the [exploratory analysis](../combined_diagnostics.py). The [further ranking tests](../combined_rank.py), [figure](../combined_figure.py) and [unit tests](../test_combined.py) run offline with the committed summaries. The original source workbooks remain outside the repository.

OpenAI Codex (GPT-6, 16 December 2026) assisted with study selection, data checks, model design, code, testing, visualization and writing. The analysis awaits independent review.
