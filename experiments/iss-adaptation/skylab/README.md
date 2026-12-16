# Can we predict the second week in a different crew?

[ISS experiment](../README.md) · [Issue #8](https://github.com/Softici-cz/the-universe-knowing-itself/issues/8) · [Data](measurements.csv) · [Results by marker](results.json) · 16 December 2026

**The ISS shape did poorly at forecasting the Skylab measurement around day 14.** Across 15 plasma markers the mean absolute error was 0.570 log₂ units. Averaging the two early scores gave 0.175. With observations on both sides of the gap, the curve and a simple average performed similarly.

This tests a specific transfer claim. Can the dimensionless shape estimated for plasma RNA on the ISS describe a different set of plasma measurements in another crew? Skylab measured chemistry and hormones. A direct replication of the RNA result remains open.

![Forecast and reconstruction errors. The angiotensin I example shows how an early rise led to an excessive prediction.](skylab.svg)

## An independent historical measurement

C. S. Leach and P. C. Rambaut reported nine Skylab crew members in [NASA's 1974 proceedings](https://ntrs.nasa.gov/citations/19750006310). We used all eight chemistry markers in [Table V](https://ntrs.nasa.gov/api/citations/19750006310/downloads/19750006310.pdf#page=5) and seven endocrine markers in [Table VI](https://ntrs.nasa.gov/api/citations/19750006310/downloads/19750006310.pdf#page=6). Tables VII and VIII contain no in-flight series.

[Table II](https://ntrs.nasa.gov/api/citations/19750006310/downloads/19750006310.pdf#page=3) places the target draws on day 13 of Skylab 2 and day 14 of Skylab 3. **There is one pooled target per marker**, based on six samples. The other windows combine different crews. The group means cannot separate changes over time from changes in who contributed.

| Published window | Preflight | 3–4 | 5–6 | 13–14 | 27–30 | 58–59 |
|---|---:|---:|---:|---:|---:|---:|
| Samples, Tables V / VI | 36 / 39 | 9 / 9 | 8 / 8 | 6 / 6 | 6 / 6 | 6 / 6 |
| Nominal flight day | — | 3.5 | 5.5 | 13.5 | 28.5 | 58.5 |

The nominal days are midpoints of the table labels. Only the two early windows, the target and the two later windows closest to ISS days 30 and 60 enter these tests. The sodium values include the source's Na-EDTA correction.

The CSV transcribes published means and standard errors (columns ending in `_se`). We checked all 180 numerical entries against [NASA's 1989 reprint, page 9](https://ntrs.nasa.gov/api/citations/19890010705/downloads/19890010705.pdf#page=9). The reprint contains the same observations. No individual records are used. The [MARROW study](https://pmc.ncbi.nlm.nih.gov/articles/PMC10324659/) also has early flight measurements, but its second visit was days 8–12 and its assay was leukocyte RNA. Its days 12–15 after return are a separate phase.

## Two different questions about the same target

The [ISS analysis](https://github.com/Softici-cz/the-universe-knowing-itself/tree/1a5a3efdd0f5810a049a535f520ed76f31760376/experiments/iss-adaptation) suggested that two fitted curves diverge most near day 14 within the gap between days 5 and 30. We froze $\beta=1.70$ from that work. Each new marker gets its own signed amplitude $A$ and time scale $\tau$ on the same 121-point grid from 2 to 240 days. We reuse [the original response function](../model.py).

$$
y(t) = \log_2\left(\frac{x(t)}{x_{\rm pre}}\right), \qquad
\widehat y(t) = A\left[1-\exp\left(-\left(t/\tau\right)^{1.70}\right)\right].
$$

All concentrations and other reported means here are positive. Omitting the RNA count offset makes the ratio invariant to units. Each marker has equal weight. The scores use ratios of group means. The published table was visible during study selection, so this is a retrospective test with the target excluded from fitting.

1. **Forward forecast.** Fit days 3.5 and 5.5 only. Predict day 13.5. The simple average uses those two early scores.
2. **Gap reconstruction.** Match the ISS sampling pattern with days 5.5, 28.5 and 58.5. Estimate day 13.5. The simple average now uses the bracketing scores at 5.5 and 28.5. A straight line between those visits also accounts for the time intervals.

| Prediction | Forward MAE | Reconstruction MAE |
|---|---:|---:|
| Frozen shape 1.70 | 0.5697 | 0.1030 |
| Ordinary exponential, shape 1 | 0.3282 | 0.1108 |
| No change from preflight | 0.1363 | 0.1363 |
| Repeat day 5.5 | 0.1832 | 0.1832 |
| Two-visit mean on log scale | 0.1748 | 0.1002 |
| Linear interpolation | — | 0.1090 |

### Why the forecast failed

Two early scores constrain two parameters per marker. The fitted time scale reached a grid limit for **13 of 15** markers (eight at 2 days and five at 240). When $\tau$ is large, the early response is approximately proportional to $t^{1.70}$. From day 5.5 to 13.5 this can multiply the fitted log change by about 4.60. For angiotensin I the fit forecast 5.35 log₂ units, while the observed change was 0.24.

- Angiotensin I accounts for 59.8% of the total absolute forecast error. Without it, the frozen shape still loses to averaging (0.2455 versus 0.1442). The same conclusion holds after each of 15 single-marker deletions.
- Median absolute errors are 0.0776 for the frozen curve and 0.0432 for the mean. The curve wins on six of 15 markers. Its MAE exceeds the mean's within each source table as well.
- As an exploratory constraint, we fixed $\tau$ to each of the three ISS values in turn and fitted only amplitude. The resulting forecast errors span 0.381–0.650. No ISS time scale beats averaging.
- With later measurements available, the frozen shape beats the ordinary exponential on average. Its 0.0028 disadvantage against the two-visit mean is small and sensitive to perturbations.

### How stable are these results?

We vary each window over its start, midpoint and end. The frozen shape beats averaging in **0 of 27** forecast scenarios and **3 of 81** reconstructions. A tenfold denser time-scale grid changes each primary MAE by less than 0.001.

We also perturb each group mean with positive lognormal draws matched to its reported mean and standard error. Latent Gaussian noise is either independent or correlated by 0.25 for entries sharing a visit or a marker. Each draw uses one common preflight reference per marker and repeats the fit. Under the two assumptions, the curve beats averaging in 3 and 1 of 2,000 forward scenarios respectively. Reconstruction changes rank much more often (1,206 and 1,113 wins). These stress tests cannot recover within-crew covariance, sampling bias or the probability of success in a new crew.

## Does observing the second week help later?

For a separate forecast of days 58–59 we included or removed the 13–14 measurement while retaining days 5–6 and 27–30. Adding the measurement reduced the frozen curve's MAE by 8.3%, from 0.6432 to 0.5897. Repeating the 27–30 value scored 0.3068. The extra observation helps this particular fit but leaves it behind a simpler forecast.

## Reproduce

From the repository root with the [existing dependencies](../requirements.txt) installed, run the following commands. The inputs are local. Python 3.12 and NumPy 2.3.5 were used for this run.

```sh
cd experiments/iss-adaptation
python3 -m unittest -v test_model test_skylab
OPENBLAS_NUM_THREADS=1 python3 skylab_transfer.py > skylab/results.json
python3 skylab_figure.py
```

The [tests](../test_skylab.py) recompute both curves by direct least squares, change the target and unused visits to check that predictions stay fixed, and check unit invariance. [The analysis](../skylab_transfer.py) records every prediction, error summary and sensitivity check. Stochastic checks alone use the fixed seed 20261216. The [chart](../skylab_figure.py) is generated from these results and the two early group means.

OpenAI Codex (GPT-6, 16 December 2026) assisted with the literature search, table checks, analysis, tests, chart and writing. Independent scientific review remains open.
