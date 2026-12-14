# Reproduce the experiments

Run the commands below from the repository root with Python 3.10 or later. Each experiment has a saved example output. The first two use only the standard library.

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
