"""Compare relative and fixed comparators on paired records from note 20."""
import argparse
import csv
from concurrent.futures import ProcessPoolExecutor
from math import acos, cos, exp, pi, sqrt
from pathlib import Path

import numpy as np
from scipy.integrate import quad

import filtr as f
from spolecne import rng, save

F0 = 1000
FS = f.Fs * F0
POWER_RATIO = f.den / (pi / (2 * sqrt(2)))
# Calibrate on the model spectrum once, before drawing any records.
SIGMA = f.model(f.h, 0)[0]
CUT_SIGMA = f.model(f.cut, 0)[0]
LEVELS = (0, 1, 2)


def sampled(spec, level):
    """Check the adjacent-sample prediction by a second, angular integral."""
    rate = F0 * f.model(spec, level)[1]
    weights = spec.copy()
    weights[1:-1] *= 2
    rho = np.average(np.cos(2 * pi * f.x / f.Fs), weights=weights)
    angle = quad(lambda t: exp(-level**2 / (1 + cos(t))), 0, acos(rho))[0]
    np.testing.assert_allclose(rate, FS * angle / (2 * pi), rtol=1e-11)
    return rate


def loss(before, after):
    return 100 * (1 - after / before)


def predict(h, mode):
    fixed = mode == 'fixed'
    # Convert the same absolute level to cut-output units in each model.
    continuous_h = h / sqrt(POWER_RATIO) if fixed else h
    sampled_h = h * SIGMA / CUT_SIGMA if fixed else h
    full = F0 * f.whole * exp(-h**2 / 2)
    cut = F0 * f.nu * exp(-continuous_h**2 / 2)
    a = sampled(f.h, h)
    b = sampled(f.cut, sampled_h)
    return dict(continuous_full=full, continuous_cut=cut, continuous_loss_pct=loss(full, cut),
                sampled_full=a, sampled_cut=b, sampled_loss_pct=loss(a, b))


def time_pair(gen):
    # Same draw and two filters as filtr.experiment.
    raw = np.fft.rfft(gen.standard_normal(f.N))
    return (np.fft.irfft(raw * np.sqrt(f.h), n=f.N),
            np.fft.irfft(raw * np.sqrt(f.cut), n=f.N))


def spectral_pair(gen):
    # Independent synthesis. DC and Nyquist are real, interior bins have unit mean power.
    draws = gen.standard_normal(f.N)
    z = np.empty(len(f.h), dtype=complex)
    z[0], z[-1] = draws[:2]
    z[1:-1] = draws[2:].view(complex) / sqrt(2)
    z *= np.sqrt(f.h)
    full = np.fft.irfft(z, n=f.N, norm='ortho')
    z[f.x > 1] = 0
    return full, np.fft.irfft(z, n=f.N, norm='ortho')


def counts(gen, size, pair=time_pair):
    def crossings(signal, threshold):
        return round(f.upward(signal, threshold) * f.N / f.Fs)

    records = []
    for _ in range(size):
        full, cut = pair(gen)
        row = {}
        for h in LEVELS:
            threshold = h * SIGMA
            row[f'full_{h}'] = crossings(full, threshold)
            row[f'fixed_{h}'] = crossings(cut, threshold)
            row[f'relative_{h}'] = crossings(cut, h * CUT_SIGMA)
        records.append(row)
    return records


def follow_up(key):
    seed = int(Path('test/seed.txt').read_text(), 16)
    gen = np.random.default_rng(np.random.SeedSequence(seed, spawn_key=key))
    if key == (4,):
        return counts(gen, 1024)
    return counts(gen, 512, spectral_pair)


def summarize(run, records):
    def rates(column):
        return np.array([r[column] for r in records]) * (FS / f.N)

    def se(x):
        return x.std(ddof=1) / sqrt(len(x))

    for h in LEVELS:
        a = rates(f'full_{h}')
        for mode in ('relative', 'fixed'):
            b = rates(f'{mode}_{h}')
            model = predict(h, mode)
            drop = loss(a.mean(), b.mean())
            # Delta method for the ratio of means, preserving within-record covariance.
            error = 100 * se(b - (b.mean() / a.mean()) * a) / a.mean()
            yield dict(run=run, records=len(a), mode=mode, h=h, **model,
                       sim_full=a.mean(), se_full=se(a), sim_cut=b.mean(), se_cut=se(b),
                       sim_loss_pct=drop, se_loss_pp=error, z=(drop - model['sampled_loss_pct']) / error)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--extended', action='store_true', help='also run both fresh ensembles')
    args = parser.parse_args()
    runs = {'original': counts(rng(2), f.count)}
    if args.extended:
        keys = [(4,)] + [(5, i) for i in range(8)]
        with ProcessPoolExecutor(max_workers=4) as pool:
            fresh, *batches = pool.map(follow_up, keys)
        runs['fresh'] = fresh
        runs['spectral'] = [row for batch in batches for row in batch]

    save('threshold-counts', [dict(run=name, id=i, **r) for name, run in runs.items()
                              for i, r in enumerate(run)])
    rows = [row for name, run in runs.items() for row in summarize(name, run)]
    save('thresholds', rows)
    with Path('test/thresholds.csv').open(encoding='utf-8') as file:
        reference = [row for row in csv.DictReader(file) if row['run'] in runs]
    for row, ref in zip(rows, reference, strict=True):
        for key, value in row.items():
            if key in ('run', 'records', 'mode', 'h'):
                if str(value) != ref[key]:
                    raise ValueError(f'Unexpected {key} in reference for {row["run"]}')
            else:
                np.testing.assert_allclose(value, float(ref[key]), rtol=1e-8, atol=1e-8, err_msg=key)
        print(f'{row["run"]:9} {row["mode"]:8} h={row["h"]}  loss (%)  '
              f'continuous {row["continuous_loss_pct"]:.4f}  sampled {row["sampled_loss_pct"]:.4f}  '
              f'simulated {row["sim_loss_pct"]:.4f} ± {row["se_loss_pp"]:.4f}')


if __name__ == '__main__':
    main()
