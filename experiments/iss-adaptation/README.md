# Can three early ISS visits predict the fourth?

[Issue #8](https://github.com/Softici-cz/the-universe-knowing-itself/issues/8) · 16 December 2026 · [Reproduce the analysis](#reproduce-the-analysis) · [Numerical results](results.json)

**[Can a longer recording replace a bit of memory?](calibration/README.md)** · 18 December 2026. A five-channel cycle needs five bits to preserve the full decision accuracy at any finite length of at least five frames. One bit reached 99.4% in 16 frames. We derive [worst-case guarantees](calibration/THEORY.md) and a [time scale for finding a hidden drive](calibration/TIME.md).

**[Can we find the arrow without knowing which signal drives which?](coupling/README.md)** · 18 December 2026. A hidden exchange of roles can make an arbitrarily strong time asymmetry undetectable. We derive [sharp bounds](coupling/THEORY.md) for what an independent clue can restore and test them on continuous and discrete systems.

**[Can we tell which way time runs without a baseline?](arrow/README.md)** · A stationary model gave 50% accuracy from the response alone and 70.9% from changes in both input and response. The fixed rule for slowing changes scored 50.8% across eight ISS tables. The [derivation](arrow/DERIVATION.md) relates the effect to adaptation speed and local memory under explicit assumptions.

**[Can a moving reference predict the next flight measurement?](reference/README.md)** · The model beat the controls in two of nine tests. On seven ISS tables we bounded the best possible gain from common weights. The combined data recovered the order of the visits, with preflight fixing the direction. Results varied across studies.

**[Do magnitude, speed and history predict a return toward preflight?](combined/README.md)** · The three-term probability model beat the simpler alternatives only in the iron study. Removing older history changed none of 165 yes/no predictions. A separate ranking rule failed its transfer test on two further ISS tables.

**[Does cumulative deviation predict compensation?](cumulative/README.md)** · The value forecast selected immediate onset. A separate threshold for moving closer to baseline put all RNA and cytokine forecasts above the cutoff. The follow-up adds another ISS study and checks how much earlier observations contribute.

**[Delayed activation and the search for a common threshold](activation/README.md)** · No shared trigger passed all three forecast tests. An apparent day-52 onset on the ISS can be explained by the sampling schedule and model settings alone.

**[One to four competing responses](responses/README.md)** · Opposing terms improved the fit to previous measurements but missed the main forecast criterion. The follow-up tests five additional Skylab windows and derives a bound on how many turns an exponential model can make.

**[Independent check on Skylab, days 13–14](skylab/README.md)** · The ISS shape transferred poorly to 15 plasma chemistry and hormone markers when only the first two visits were available. The follow-up separates early forecasts from reconstruction with later samples. Direct validation on another plasma RNA cohort remains open.

**A common curve passed the proposed test. Averaging the two most recent scores worked slightly better.** In six astronauts, a model with a shared shape cut the mean absolute forecast error from 0.774 to 0.195 versus repeating the day-60 score. Almost all that gain came from one panel. After seeing this result we tried a simpler control, the mean of days 30 and 60. Its error was 0.188. Three dependent outcomes from one late visit give little basis for ranking such close predictions.

## The fourth visit

We used the group means and standard errors released in [NASA OSD-530 v3](https://osdr.nasa.gov/bio/repo/data/studies/OSD-530), JAXA's Cell-Free Epigenome study. The 64 retained plasma samples include four in-flight visits with six contributors each. [Husna et al.](https://doi.org/10.1038/s41467-023-41995-z) describe the trajectories in Figures 1 and 2. That paper informed panel selection. We kept the fourth visit out of model fitting, but the analysis is retrospective and the source normalization predates this split.

The table reports **absolute errors in log₂ units**. Each panel has equal weight. Lower is better.

| Prediction | Mitochondrial | Mucins | Vitamin D receptor pathway | Mean |
|---|---:|---:|---:|---:|
| Repeat day 60 | 0.329 | 1.894 | 0.099 | 0.774 |
| Ordinary exponential | 0.479 | 0.113 | 0.175 | 0.256 |
| Shared shape | 0.462 | 0.033 | 0.091 | **0.195** |
| Separate shapes | 0.465 | 0.036 | 0.103 | 0.201 |
| Pulse peaking on day 30 | 0.659 | 2.495 | 0.628 | 1.261 |
| Mean of days 30 and 60, added after scoring | 0.465 | 0.035 | 0.066 | **0.188** |

The rule in the issue requires a lower mean error than both day 60 and the ordinary exponential, plus wins over day 60 in at least two panels. The shared fit wins for mucins and narrowly for the vitamin D receptor panel. Keeping the fits fixed and dropping mucins from scoring reverses the comparison with day 60 (0.277 versus 0.214).

## Why a simple average comes close

Each gene's reference is the arithmetic mean of its three preflight visit means. At each visit we take the median across genes of $\log_2[(x+1)/(x_{\rm pre}+1)]$. The [fixed groups](source.py) contain 13 mitochondrial protein-coding genes, MUC4 and MUC16, and KANK2, MN1, RXRA and TRIM24. All 19 were present once in both workbooks. Flight means and standard errors agree, and weighting preflight means by 6, 5 and 6 reproduces the pooled reference. The column labels distinguish the two files even though their worksheet titles look alike.

The response for panel $j$ is

$$
D_j(t)=A_j\left[1-\exp\left(-\left(t/\tau_j\right)^\beta\right)\right].
$$

We minimize unweighted squared error on nominal days 5, 30 and 60. For each shape from 0.50 to 2.00 in steps of 0.05, each panel chooses one of 121 log-spaced time scales from 2 to 240 days. Given the unit response $x$ and scores $y$, the signed amplitude is $(x^\top y)/(x^\top x)$. The ordinary exponential fixes $\beta=1$. The pulse fits a signed multiple of $(t/30)\exp(1-t/30)$.

The shared fit uses seven parameters for nine training scores. It selects $\beta=1.70$ and time scales of 7.76, 7.46 and 15.92 days in table order. Even the slowest fitted panel has reached 94.7% of its limiting amplitude by day 30. The two later training visits therefore have nearly equal weight. Each shared forecast lies within 0.026 log₂ units of the simple two-visit average.

![The loss curve is shallow beyond beta 1.5. The shared and ordinary fitted responses differ most near day 14 between the first two visits.](diagnostics.svg)

**What does a different curve buy us?** Over the first three visits, the shared fit has a residual sum of squares of 6.94733. Even allowing any monotone sequence from zero, separately increasing or decreasing for each panel, the minimum is 6.94643. To compute this lower bound, enumerate all four contiguous partitions of three points, fit each block by its mean subject to the zero bound, and retain ordered solutions in either direction. A more flexible monotone curve can remove at most 0.013% of the shared fit's training error. The observed reversals could reflect noise or a transient response.

A finer grid of 301 shapes and 1,201 time scales gives $\beta=1.705$. Shapes from 1.49 up to the search limit of 2.00 fit within 0.1% of the minimum squared error. This is a descriptive tolerance. The data give no compelling evidence for a universal constant.

**Which observation could distinguish the curves?** Between days 5 and 30, the root mean square difference across panels between the shared and ordinary fits peaks near day 14 (0.224 log₂ units). Days 13 and 15 are close. This is a model comparison for planning an independent test. There was no day-14 observation here.

## Sensitivity checks

- **Timing.** [Cope et al.](https://doi.org/10.1038/s43856-024-00532-9) describe day 120 ± 14 or a visit shortly before return. Holding the fourth measurement fixed, the primary rule passes on all 29 nominal target days from 106 through 134. Crossing those days with the lower, central and upper dates of the three early windows gives 638 passes in 783 scenarios. The two-visit mean has the lowest average error in all 783. These scenarios do not reconstruct individual schedules or resolve return-relative timing.
- **Reference and membership.** The rule holds with the pooled reference, one of three single-visit references, both alternative pseudocounts (0.1 and 10), and 16 of 19 single-gene omissions. Changing the reference can change which panels favor the model.
- **Measurement uncertainty.** We perturbed the group means using lognormal draws matched to the published means and standard errors. At each draw we recomputed the reference, training fit and late score. The rule passes in 606 of 2,000 independent draws and 725 of 2,000 draws with latent Gaussian correlation 0.25 for entries sharing a gene or visit. These are sensitivity scenarios with assumed covariance. The aggregates cannot identify the covariance of repeated measures or the probability of success on another crew.

## Does the fitted shape transfer?

This exploratory check uses the remaining 26,826 feature rows from the same workbook. We fixed $\beta=1.70$ and fitted each feature's own amplitude and time scale from the first three flight visits. Inclusion uses only the mean preflight level on the source's normalized scale. The rows below overlap. The unit of scoring here is a **single feature**, in contrast to the three panel medians above.

| Preflight floor | Features | Repeat day 60 | Ordinary exponential | Fixed shape 1.70 | Two-visit mean |
|---|---:|---:|---:|---:|---:|
| 1 | 18,612 | 0.813 | 0.792 | 0.890 | **0.685** |
| 10 | 11,714 | 0.748 | 0.756 | 0.851 | **0.647** |
| 100 | 2,909 | **0.297** | 0.362 | 0.386 | 0.305 |

At a floor of 10 the transferred shape beats the two-visit mean for 5,214 of 11,714 features (44.5%). The same six donors contributed to all of these measurements. The check weakens the case for broad transfer and leaves independent replication open.

### A separate question about entropy

Within the 13 mitochondrial genes, define $p_i$ as each gene's share of the sum of group means. Normalized Shannon entropy $-\sum_i p_i\ln(p_i)/\ln(13)$ is 0.889 before flight and 0.893, 0.880, 0.890, 0.891 across the flight visits. This describes diversity of the selected RNA mixture. Multiplying every abundance by the same factor leaves it unchanged. It cannot establish a relationship to thermodynamic entropy, an individual adaptation rate or constants in the wider journal.

## Reproduce the analysis

From the repository root, use a fresh Python 3.12 environment. The optional download reads the two public normalized SEM workbooks directly from NASA and verifies the SHA-256 digests in [source.py](source.py). The original workbooks stay in the ignored `data/` directory. For an offline run, place the pinned 11- and 9-group files there as `11.xlsx` and `9.xlsx` and omit `--download`.

```sh
cd experiments/iss-adaptation
python3 -m pip install -r requirements.txt
python3 -m unittest -v test_model
OPENBLAS_NUM_THREADS=1 python3 analyze.py --download > reproduced.json
diff -u results.json reproduced.json
python3 figure.py
```

The chart reads `results.json`. Small floating-point differences can occur across numerical libraries. The [tests](test_model.py) use synthetic fixtures and run without NASA data. The [main script](analyze.py) calculates the empirical results and uses seed 20261216 only for the perturbations. [Model fitting](model.py) takes exactly three training columns. [Exploratory checks](checks.py) include the monotone bound, refined grid, curve separation and transfer to other features.

**Source and credit.** M. Muratani, *Cell-free RNA analysis of plasma samples collected from six astronauts in JAXA Cell-Free Epigenome (CFE) Study*, [NASA Open Science Data Repository, OSD-530, version 3](https://doi.org/10.26030/r2xr-h714), accessed 16 December 2026. We acknowledge JAXA, the study contributors and NASA OSDR. See the [OSDR terms](https://science.nasa.gov/reference/osdr-help-terms-and-conditions/). The repository contains original code and derived diagnostics. Workbooks and participant records are excluded.

This is an exploratory research note. OpenAI Codex (GPT-6, 16 December 2026) assisted with study design, code, testing, numerical checks, figure and writing. Human review and independent validation remain open.
