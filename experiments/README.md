# Reproduce the experiments

Run the commands below from the repository root with Python 3.10 or later. Each experiment has a saved example output. The curve, ordered-event and missing-bit checks use only the standard library.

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
