# Reproduce the experiments

Run from the repository root. Earlier rounds use Python 3.10 or later unless otherwise indicated. For round 13 use Python 3.12 with the versions below. Round 13 prints results to the terminal. Check the instructions for earlier rounds before regenerating files. Earlier checks have saved examples below. The curve, ordered-event and missing-bit checks use only the standard library.

## Block order and hyperbolic volume

[Research note 27](../research/27-block-order.md) · [Reproduction guide](issue-17-entropy-volume/density/) · [English PDF](../research/block-order-en.pdf) · [České PDF](../research/block-order-cs.pdf)

The quick checks use the Python 3.12 standard library. The first two words below have the same counts and number of switches. Their certified density intervals are disjoint.

```sh
cd experiments/issue-17-entropy-volume/density
make quick
python3 predict.py 11221122
python3 predict.py 11211222
```

See the guide for the full check over all 28-block windows and the two numerical extrapolations.

## Round 13

[Research note 26](../research/26-arrow-of-time.md) · [Expansion and BAO](../research/arrow-of-time-cosmology.md) · [Physical scope and experimental rates](../research/arrow-of-time-physics.md) · [Memory and the second law](../research/arrow-of-time-memory.md) · [Download One Bit and the Arrow of Time](https://github.com/Softici-cz/the-universe-knowing-itself/raw/refs/heads/main/experiments/round-13/arrow-of-time.html) · [HTML source](round-13/arrow-of-time.html)

Open the downloaded HTML file in a browser. It works offline in English and Czech. Use the same film to compare a fixed probe with a moving one. Switch the reversal from the original film to the saved bits. The probability for the displayed record and the best accuracy over all records answer different questions.

Run from the repository root with assertions enabled. We used Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0 and Node.js 24.24.0. The ring enumeration, heat memory bounds and quadratic waiting-time check use only the Python standard library. The other scripts use the packages below. The optional Node.js check has no dependencies.

~~~sh
python3 -m pip install numpy==2.3.5 scipy==1.17.0
python3 -B experiments/round-13/heat.py
python3 -B experiments/round-13/phase.py
python3 -B experiments/round-13/ring.py
python3 -B experiments/round-13/policies.py
python3 -B experiments/round-13/sampling.py
python3 -B experiments/round-13/double_dot.py
python3 -B experiments/round-13/check_quadratic.py
python3 -B experiments/round-13/heat_memory.py
python3 -B experiments/round-13/memory_trials.py
node experiments/round-13/check-demo.cjs
~~~

| Check | Expected result |
| --- | --- |
| [Two gases](round-13/heat.py) · [Output](round-13/heat-output.txt) | First crossing of 95% at 20 comparisons per snapshot. Twenty thermal models, unequal capacities, feedback, two million trials on matched endpoints and a further 32 histories. |
| [Reversible mixer](round-13/phase.py) · [Output](round-13/phase-output.txt) | Exact 95% thresholds of 23 pairs for one cross term, 9 for the combined sign and 5 for full records. Includes 300,000 simulated pairs and a read-error check. |
| [Film](round-13/ring.py) · [Output](round-13/ring-output.txt) | At twelve steps 50% vs 96.08%. Checks all fixed binary questions, both reversals, two error models and endpoint decoding. A second integer method extends the calculation to 96 steps. |
| [Choosing questions](round-13/policies.py) · [Output](round-13/policies-output.txt) | At nine steps a preassigned sequence reaches at most 94.03% and an adaptive one at most 94.39%. At ten steps simple rotation already reaches 95.11%. Checks the optimal decisions on every path of both lengths. |
| [Physical checks](round-13/sampling.py) · [Output](round-13/sampling-output.txt) | Compare a jump clock with periodic observations, check the bound for adaptive questions, test continuous diffusion and perform a two-qubit calculation. |
| [Double dot](round-13/double_dot.py) · [Experimental rates](round-13/singh-rates.csv) · [Output](round-13/double-dot-output.txt) | Reconstruct jump frequencies at five biases. At +90 µV a left-charge question followed by parity gives 52.60% accuracy for a single jump. Includes sensitivity to rate rounding and finite records. |
| [Quadratic waiting time](round-13/check_quadratic.py) · [Output](round-13/quadratic-waiting-output.txt) | Solves the 12-state equations for one vote with exact fractions for 25 refresh probabilities, three biases and two starting signs. All 150 cases agree with the formulas in the [preprint](../research/quadratic-waiting/). |
| [Memory bounds](round-13/heat_memory.py) · [Output](round-13/heat-memory-output.txt) | Three decisions at 95% reliability with independent transfers favouring either direction by at least three to one, or equal odds. Four bits with fresh randomness, five without it. Includes the two-decision problem, exact absorption probabilities and mean durations. |
| [Memory trials](round-13/memory_trials.py) · [Output](round-13/memory-trials-output.txt) | 1.3 million simulated decisions, one million bounded heat samples, correlated inputs, hidden temperature labels and forecasts from published spin and electronic measurements. Uses the local double-dot code and CSV above. |
| [HTML logic](round-13/check-demo.cjs) | Both languages and the controls on a simulated document. Compares every word of thirteen bits in four settings against independent movie counts. This check does not render the layout. |
| [Cosmological backgrounds](round-13/background.py) · [Output](round-13/background-output.txt) | Retrospective minimum chi-squared values of 10.2710, 96.9655 and 10.1014 with the full covariance. The best bouncing fit cannot reach standard last scattering. |

The double-dot script reads the included CSV and imports functions from the sampling script. The numbers are from Tables I and II of [Singh et al. (2019)](https://doi.org/10.1103/PhysRevB.99.115422). They describe observed transition rates and consistency checks. No raw current traces are included. The [physical follow-up](../research/arrow-of-time-physics.md#one-jump-in-an-electronic-double-dot) distinguishes the two-frame count result from the predictions that assume a stationary Markov chain.

For the last check, put the two unmodified files from [Fit the public BAO data](#fit-the-public-bao-data) in `bao-inputs`. The script reuses the SHA-256 checks from note 05. The scripts print results without changing tracked files. Small differences in the last digits can occur across numerical libraries.

~~~sh
python3 -B experiments/round-13/background.py bao-inputs
~~~

## Predicting a normal decimal

[Note 25](../research/25-when-randomness-depends-on-the-observer.md) compares fixed and growing memory on $X_{3,7}$. [Download the bilingual experiment](https://github.com/Softici-cz/the-universe-knowing-itself/raw/refs/heads/main/experiments/normal-digits/observer.html) and open it offline. Try 16, 28 and 44 digits. The [six experiments and literature check](normal-digits/README.md) include all commands and assumptions.

~~~sh
python3 -B experiments/normal-digits/test_note25.py -v
node experiments/normal-digits/check-demo.cjs
~~~

## Round 11

[One counter](../research/21-one-counter.md) gives three scores with periods 4, 12 and 8. The [rational check](round-11/counter.py) uses only the Python standard library. Clearing denominators leaves a polynomial of degree at most 26 in each case. Testing 27 distinct rational inputs proves its coefficients vanish. The proof of the minimum number of states is in the note.

~~~sh
python3 -B experiments/round-11/counter.py
~~~

## Round 12

[Download Nine Places](https://github.com/Softici-cz/the-universe-knowing-itself/raw/refs/heads/main/experiments/round-12/tree/branches.html) and open it locally in English or Czech. [Source](round-12/tree/branches.html) · [Branching proof](../research/23-branching-worlds.md) · [Choosing questions](round-12/tree/panels.md) · [Verifying a hint](round-12/tree/verify-hint.md)

Run in a fresh checkout. We used Python 3.12.16 with the pinned dependencies and Node.js 24.24.0. The Python scripts rewrite their corresponding CSV files in place. The Node.js check exercises the arithmetic, both languages and the controls with a simulated document interface. It does not check the visual layout.

~~~sh
python3 -m pip install -r experiments/round-12/requirements.txt
(
  set -e
  cd experiments/round-12
  python3 -B checks/c-bound.py
  python3 -B checks/d-bound.py
  python3 -B checks/crosscheck.py
  python3 -B context/experiment.py
  python3 -B context/sensitivity.py
  python3 -B tree/tree.py
  python3 -B tree/independent.py
  python3 -B tree/panels.py
  python3 -B tree/verify-hint.py
  node tree/check-figure.cjs
)
~~~

| Check | Expected result |
| --- | --- |
| [τ](../research/constants/C.md) and [σ](../research/constants/D.md) | The two rational checks give a minimum possible denominator of 4,830,424,031,951,299 for a rational tangent slope and 110 verified decimal places of σ. |
| [Numerical identities](round-12/checks/crosscheck.py) | Independent quadrature for both constants and the three score tables, plus [rare-power probabilities](round-12/checks/power-hits.csv) from [note 22](../research/22-questions-over-time.md). |
| [Inherited advice](round-12/context/README.md) | [Exact conditional scores](round-12/context/scores.csv) and [sensitivity to earlier experience](round-12/context/sensitivity.csv). |
| [Branching](round-12/tree/tree.py) | [All depth-two patterns](round-12/tree/frontiers.csv) and [100,000 histories per rule](round-12/tree/tree.csv). The [separate integer calculation](round-12/tree/independent.py) checks moments and a noisy count test. |
| [Adaptive choices](round-12/tree/panels.py) | [Five readings](round-12/tree/panels.csv) give 400 correct assignments out of 512 for the best fixed choice and 448 for adaptive choice. |
| [Helpful messages](round-12/tree/verify-hint.py) | The verifier's mean number of readings for certainty falls from 1369/256 to 249/64 with a helpful pointer. |

## Round 09

Open **Memory of Cycles** locally in [English](https://github.com/Softici-cz/the-universe-knowing-itself/raw/refs/heads/main/experiments/memory-of-cycles.html) or [Czech](https://github.com/Softici-cz/the-universe-knowing-itself/raw/refs/heads/main/experiments/round-09/Pamet-cyklu-09.html). Source files are [here](memory-of-cycles.html) and [here](round-09/Pamet-cyklu-09.html). The slider panels compare synthetic histories. The lower panel selects games from a separate experiment.

Run from the repository root in a fresh checkout. For rounds 09 and 10 the working scripts, local plans and seeds are preserved in their original form, including Czech comments, labels and some filenames. We used Python 3.12.16 and the pinned dependencies. Each run replaces generated files under its own `vystupy` directory. Keep assertions enabled. Both optional Node.js tests use stand-ins for the document interface and check calculations and controls. They do not render screenshots.

~~~sh
python3 -m pip install -r experiments/round-09/requirements.txt
(
  set -e
  cd experiments/round-09
  python3 -B prenos.py
  python3 -B nezavisle.py
  python3 -B over_D.py
  python3 -B aplikace.py
  python3 -B ctyri.py
  python3 -B most.py
  node test-en.cjs
  node test-cs.cjs
)
~~~

| Script | What to compare in the generated files |
| --- | --- |
| [prenos.py](round-09/prenos.py) | In `osm-vysledku.csv`, the P and H₂ columns agree exactly. See `sila.csv` for power, `simulace.csv` for rejection counts and `ruzne-chyby.csv` for sensitivity to unequal read errors. |
| [nezavisle.py](round-09/nezavisle.py) | Exact cutoffs and a million extra draws per mechanism from the same triple table. |
| [ctyri.py](round-09/ctyri.py) | `ctyri.csv` tests pairs of four-reading histories. The H2+ column uses the extra copy error in [note 16](../research/16-memory-or-a-common-source.md). |
| [over_D.py](round-09/over_D.py) and [aplikace.py](round-09/aplikace.py) | Rational bounds, geometric recurrence, quadrature and the square floor experiment. See `rodina-D.csv` and `monte-carlo-D.csv`. |
| [most.py](round-09/most.py) | `most.csv` contains the two-million-start comparison with the predictions of [note 17](../research/17-why-seven.md). The last two rows compare theory only. |

## Round 10

Download **Four Constants** in [English](https://github.com/Softici-cz/the-universe-knowing-itself/raw/refs/heads/main/experiments/four-constants.html) or [Czech](https://github.com/Softici-cz/the-universe-knowing-itself/raw/refs/heads/main/experiments/round-10/Ctyri-konstanty-10.html) and open it offline. View the [English](four-constants.html) and [Czech](round-10/Ctyri-konstanty-10.html) sources. In **Cycle memory**, select the matching retention rate. In **Filtered noise**, keep 1 kHz and switch between **Relative threshold** and **Fixed threshold** at 1σ and 2σ. The full-band rate stays the same when you switch. At zero the two settings agree. The bars, graph and loss show continuous predictions. At 1 kHz and 0, 1 or 2σ, the panel below the plot compares the 64 kHz prediction with saved results from 32 paired simulations.

~~~sh
python3 -m pip install -r experiments/round-10/requirements.txt
(
  set -e
  cd experiments/round-10
  python3 -B spustit.py
  python3 -B thresholds.py
  node test-en.cjs
  node test-cs.cjs
)
~~~

The [driver](round-10/spustit.py) runs the original eight checks. The separate threshold follow-up replays the original 32 noise pairs. The output names below refer to `experiments/round-10/vystupy`.

| Script | What to compare |
| --- | --- |
| [hra.py](round-10/hra.py) | `hra.csv` gives model values, estimates, standard errors and intervals for two million paired games. `davky.csv` holds the 100 batch summaries. `prvni_treti` and `pamet` are the first versus third comparisons. |
| [rady.py](round-10/rady.py) | `rady.csv` and `limity.csv` compare the series and limits in [note 18](../research/18-four-constants.md). |
| [vyber.py](round-10/vyber.py) | `selekce.csv`, `dva-typy.csv` and `diagnostika.csv` show selection, a two-state example and convergence in [note 19](../research/19-matching-snapshots.md). |
| [relace.py](round-10/relace.py) and [kvadraticke.py](round-10/kvadraticke.py) | `relace.txt` and `kvadraticke.txt` certify minima in the specified linear and quadratic searches with rational bounds. |
| [porovnej.py](round-10/porovnej.py) | `porovnej.txt` reports the separate high-precision check. |
| [filtr.py](round-10/filtr.py) and [druhy_filtr.py](round-10/druhy_filtr.py) | `filtr.csv` and `druhy-filtr-souhrn.csv` report the initial and follow-up simulations in [note 20](../research/20-counting-crossings.md). The original cubic discrepancy is retained. |
| [thresholds.py](round-10/thresholds.py) | `threshold-counts.csv` holds integer upcrossing counts for each record. `thresholds.csv` compares the continuous, sampled and simulated rates per second and checks them against the [reference results](round-10/test/thresholds.csv). |

To reproduce the two larger checks, run `python3 -B thresholds.py --extended` in `experiments/round-10`. This writes both CSVs with all three runs. Seed child 2 replays the original inputs, child 4 gives 1,024 fresh time-domain pairs and children (5, 0) through (5, 7) give 4,096 pairs generated in the frequency domain. In the summary, `h` counts standard deviations, `se_loss_pp` is the paired standard error in percentage points and `z` compares the simulated loss with the sampled prediction in those units.

Each round has a local `plan` directory. The hash files check integrity and have no external timestamp. The fourth reading in round 09, the second noise experiment in round 10 and the fixed-threshold comparison are follow-ups. No observations of a previous cosmic cycle or bench measurements enter these tests.

## Two universes

[Download the bilingual HTML file](https://github.com/Softici-cz/the-universe-knowing-itself/raw/refs/heads/main/experiments/two-universes.html) or [view its source](two-universes.html). Open the downloaded file locally. Choose **Česky** or **English** at any point to keep playing in the other language. To hear the two reference patterns, expand the sound panel and press a rhythm button. The app uses no network resources.

Try a pair of different ticks. The phase counts on the two rows will agree. Undo both choices and follow the green suggestions from the first look. Even the hardest secret will be identified in five looks. See [note 15](../research/15-two-skies-and-the-limits-of-waiting.md) for what counts as a look.

## Round 07

The next two rounds use Python, NumPy and SciPy. We reproduced them with Python 3.12.16, NumPy 2.3.5 and SciPy 1.17.0. Run in a fresh checkout. Each evaluation creates or replaces files in its own `vystupy` (outputs) folder. The scripts need no model calls or downloads after dependency installation.

~~~sh
python3 -m pip install numpy scipy
(
  cd experiments/round-07
  python3 -B evaluate.py
  python3 -B diagnostics.py
)
~~~

[Evaluation](round-07/evaluate.py) regenerates all four ride classifications and the F4, F1 and F4b tables in [note 12](../research/12-the-third-block.md). [Diagnostics](round-07/diagnostics.py) repeats the F4 run to check cancellation and score the model-aware controls. Expect 96.075% versus 97.625% on the rides and 0, 1, 18 uninformative F4 tables for the unhinted, hinted and fixed bits.

The release starts from the [frozen optical fit](round-07/optika/par.json) and the two fixed rules. It regenerates test rides, without repeating the original design session or fitting on the 60 development rides. The pattern solvers retrain on each new calibration set. The CSV and JSON keys retain the working labels. `bez` and `s` mean without and with a hint. `plne`, `zkracene` and `pevne` refer to full duration, capped duration and fixed bit. `souhrn.json` is the summary.

## Round 08

~~~sh
(
  cd experiments/round-08
  python3 -B evaluate.py
  python3 -B choices.py
  python3 -B scores.py
  python3 -B theory.py
  python3 -B clocks.py
)
~~~

- [Evaluation](round-08/evaluate.py) calculates the results in [note 14](../research/14-can-agents-find-the-threshold.md). [Choices](round-08/choices.py) regenerates 360 labelled calibrations and checks the 1,800 decisions made without the true generator. [Scores](round-08/scores.py) independently integrates the sensor response and checks all 2,160 scores including the model-aware upper bound. Its secondary bootstrap uses a different seed. See `vystupy/vysledek.json` for the reported intervals.
- The three groups are `hlavni` (main), `slaba` (weaker) and `slozena` (folded sensor). The six columns correspond to the rows of the published table in order. The main means should begin 71.02%, 84.97%, 83.96%. Check that all six final control means equal 50%.
- [Theory](round-08/theory.py) checks the integrals and inversion in [note 13](../research/13-what-survives-a-redraw.md), finite differences through horizon 25 and parity through length 8. [Clocks](round-08/clocks.py) checks all phases and returns worst-case minima of 8, 6 and 5 in [note 15](../research/15-two-skies-and-the-limits-of-waiting.md).
- Optionally run `node test-app.cjs` from [round-08](round-08/) after running `clocks.py`. The [test](round-08/test-app.cjs) uses a minimal document and audio mock. It covers both languages, all 24 starts, repeated and distinct pairs, the two fixed schedules, recommendations, undo, reset and timing of both rhythms. It does not test browser rendering or audible output.

The original working files used local checksums to lock the submissions before evaluation. These public scripts contain the evaluation seeds directly. They reproduce computations from fixed programs. They do not authenticate the time at which those programs were chosen.

## Physical examples

Run the [numerical checks](physical_examples.py) with the Python standard library.

~~~sh
python3 -B experiments/physical_examples.py
~~~

Compare the [saved output](physical-examples-output.txt) with the [seven oscillator examples](../research/oscillator-examples.md). The script integrates the spectra on both sides of critical damping, checks the [light formula](../research/09-one-curve-in-three-worlds.md#how-much-light-does-the-sensor-collect) including the 180° limit and computes the [two cosmic ages](../research/05-does-humanity-already-have-enough-data.md#two-times-in-the-flat-model) from the expansion equation. It uses no observational data. The separate [BAO fit](#fit-the-public-bao-data) requires the two public files listed below.

## Two rides, one bit

[Download the bilingual HTML file](https://github.com/Softici-cz/the-universe-knowing-itself/raw/refs/heads/main/experiments/two-rides-one-bit.html) or [read its source](two-rides-one-bit.html). Open the downloaded file locally. It works offline. The language switch preserves the selected view and slider position.

1. View **Power over time**. The two peaks have equal height and occur at different times.
2. Select **Sorted values**. Both rides have the same theoretical power quantiles when time is sampled uniformly. Sorting removes the timing.
3. Set **Energy share** to 50%. Ride A has collected 46.36% of its total energy. Ride B has collected 50%. At 100% the gap vanishes.
4. Compare the halfway rule with the agent’s 62.5% rule. Simulate a batch, then raise the bit flip probability to 10% and simulate again. Both rules use the same photons and the same flip per photon. A simulation fluctuates around the model prediction.

[Note 11](../research/11-two-rides-one-bit.md) explains the assumptions. The demo generates its own samples locally and makes no network requests.

~~~sh
python3 experiments/curve_and_rides.py
~~~

Compare the [saved output](curve-and-rides-output.txt) with the [calculation](curve_and_rides.py). It integrates the curve from [note 09](../research/09-one-curve-in-three-worlds.md), computes binomial accuracy under three noise levels and checks the archive bound using exact fractions. It covers the ideal share formula in [note 10](../research/10-can-the-noise-share-estimate-q.md), without rerunning that estimator benchmark.

The [grouped archive counts](archive-profiles.csv) are sufficient for the two tests in note 11. Each of the first three columns gives six counts ordered by the number of ones from zero through five. A_selected and B_selected count gate patterns with bit 1. R counts all allowed later patterns. The last column is multiplicity. These are aggregate statistics for the 150 fresh pairs from round 06, separate from the earlier 400-pair benchmark below.

## Watch the two observers

Download [two-observers.html](two-observers.html) using GitHub’s **Download raw file** button and open the saved file in your browser. The page works offline. GitHub’s file view shows the HTML source.

**Draw a new sequence** changes the worked example. **+10,000** adds independent trials to the chart. The horizontal guides show the two theoretical means. They play no role in generating the observations. **Reset** clears the accumulated sample.

## Count events and check exact bounds

~~~sh
python3 experiments/ordered_events.py --trials 100000 --seed 1401
python3 experiments/missing_bit.py
~~~

- [ordered_events.py](ordered_events.py) checks a random walk, a waiting time and the first drop in an ordered stream. Its [sample output](example-output.txt) includes exact bounds and simulation errors. Browser and Python samples use different pseudorandom generators.
- [missing_bit.py](missing_bit.py) enumerates 120 orders, counts the rule profiles, checks 45 tail probabilities with exact fractions and bounds the gap between the shared mean and the first positive root of tan x = 2x. Compare the [exact results](missing-bit-output.txt). The proof for every waiting time is in [note 03](../research/03-two-universes-identical-observations.md).

## Check the published results

Run with Python and NumPy from the repository root.

~~~sh
python3 -m pip install numpy
python3 experiments/check_results.py
~~~

Compare [the output](check-results-output.txt) with the following sources.

- [Note 06](../research/06-choosing-what-to-record.md) uses [400 pair-level scores](pair-scores.csv). Each row is one synthetic pair, evaluated on 100 sets per world. Each set contains 29 trials. Ties count as half a success. The six columns after the family give balanced accuracy for each method. The script resamples entire pairs using 50,000 draws and a new seed, so the interval can differ slightly from the original 10,000-draw interval. The CSV supports aggregation, not retraining or reconstruction of individual test observations.
- [Note 07](../research/07-a-near-miss-and-transcendental-waiting-times.md) uses finite profiles at lengths four and five, including shorter rules. The script numerically groups means rounded to 12 places, checks 45 slopes, and computes single-target coverage by merging intervals on the log scale. This is a numerical cross-check. The proof and the higher-order catalogue claims have different scopes.
- For the optical model, the script integrates the power calculated from both positions using Gauss–Legendre quadrature. The browser independently uses a trapezoidal sum.

## Inspect the forecast comparison

[forecast.py](forecast.py) requires NumPy. [bao_fit.py](bao_fit.py) also requires SciPy. We tested the numerical scripts with NumPy 2.3.5 and SciPy 1.17.0. Use a virtual environment of your choice.

~~~sh
python3 -m pip install numpy scipy
python3 experiments/forecast.py
~~~

The [forecast input](forecast-moments.json) contains project estimates for two models, including all correlations between the four quantities within each model. The script reproduces the [linear separation and sensitivity table](forecast-output.txt) without sampling the original posterior distributions.

## Fit the public BAO data

Download the two original files at the pinned [CobayaSampler/bao_data revision](https://github.com/CobayaSampler/bao_data/tree/bb0c1c9009dc76d1391300e169e8df38fd1096db/desi_bao_dr2). Save both files without changing their names or line endings in a folder named bao-inputs at the project root.

- [desi_gaussian_bao_ALL_GCcomb_mean.txt](https://raw.githubusercontent.com/CobayaSampler/bao_data/bb0c1c9009dc76d1391300e169e8df38fd1096db/desi_bao_dr2/desi_gaussian_bao_ALL_GCcomb_mean.txt)
- [desi_gaussian_bao_ALL_GCcomb_cov.txt](https://raw.githubusercontent.com/CobayaSampler/bao_data/bb0c1c9009dc76d1391300e169e8df38fd1096db/desi_bao_dr2/desi_gaussian_bao_ALL_GCcomb_cov.txt)

~~~sh
python3 experiments/bao_fit.py bao-inputs
~~~

The script verifies both SHA-256 digests and performs a covariance-weighted least-squares fit to all 13 measurements. Compare the [baseline result](bao-output.txt). Small differences in the last few digits are possible across numerical libraries. See [note 05](../research/05-does-humanity-already-have-enough-data.md) for the model assumptions, the separate retrospective test and the limits of this reproduction.

[Research index](../research/README.md) · [Project home](../README.md)
