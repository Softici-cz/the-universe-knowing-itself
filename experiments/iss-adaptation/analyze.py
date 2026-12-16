"""Reproduce the OSD-530 group forecast and stress tests. Emits summaries only."""
import argparse
import itertools
import json

import numpy as np

from model import BETAS, METHODS, TAUS, evaluate, fit, predict
from source import GENES, GROUPS, INDICES, load, parse
from checks import background_test, grid_check, monotone_floor, separation

SEED = 20261216
TRIALS = 2000


def scores(means, baseline=None, drop=None, offset=1.):
    """Take the within-panel median of gene-wise log2 changes at each visit."""
    a = np.asarray(means, dtype=float)
    if a.shape[-2:] != (len(GENES), 7) or not np.isfinite(a).all() or np.any(a < 0):
        raise ValueError("Expected 19 nonnegative series for three pre- and four in-flight visits")
    base = a[..., :3].mean(axis=-1) if baseline is None else np.asarray(baseline)
    delta = np.log2((a[..., 3:] + offset) / (base[..., None] + offset))
    return np.stack([np.median(delta[..., ix[ix != drop], :], axis=-2)
                     for ix in INDICES], axis=-2)


def assess(y, days=(5, 30, 60), late=120):
    fitted = fit(y[..., :3], days)
    pred = predict(fitted, late)
    return evaluate(pred, y[..., 3])


def summarize(mae, passed):
    gap = mae[:, 2] - mae[:, 0]
    return {"runs": len(mae), "passes": int(passed.sum()),
            "shared_minus_last": [float(gap.min()), float(gap.max())],
            "winners": {name: int(n) for name, n in zip(
                METHODS, np.bincount(mae.argmin(axis=1), minlength=len(METHODS)))}}


def calendar(y):
    # All 29 late dates with nominal early times, then a 3 x 3 x 3 early grid.
    nominal, expanded = [], []
    for days in itertools.product((4, 5, 6), (23, 30, 37), (46, 60, 74)):
        trained = fit(y[:, :3], days)
        for day in range(106, 135):
            pred = predict(trained, day)
            if days == (5, 30, 60):
                nominal.append(pred)
            expanded.append(pred)

    def evaluate_dates(sequence):
        _, mae, _, passed = evaluate(np.concatenate(sequence), np.tile(y[:, 3], (len(sequence), 1)))
        return summarize(mae, passed)

    return {"late_only": evaluate_dates(nominal), "early_and_late": evaluate_dates(expanded)}


def sem_scenarios(means, sem, rho):
    """Moment-matched lognormal stress test. Dependence is on the latent noise scale."""
    if np.any((means == 0) & (sem != 0)):
        raise ValueError("Cannot perturb a zero mean with positive SEM")
    cv = np.divide(sem, means, out=np.zeros_like(sem), where=means > 0)
    sigma = np.sqrt(np.log1p(cv * cv))
    rng = np.random.default_rng(SEED)
    gaps, passed = [], 0
    for start in range(0, TRIALS, 50):
        b = min(50, TRIALS - start)
        noise = rng.normal(size=(b, *means.shape))
        gene = rng.normal(size=(b, len(GENES), 1))
        visit = rng.normal(size=(b, 1, means.shape[1]))
        z = np.sqrt(1 - 2*rho) * noise + np.sqrt(rho) * (gene + visit)
        draw = means * np.exp(z * sigma - 0.5 * sigma**2)
        _, mae, _, ok = assess(scores(draw))
        passed += int(ok.sum())
        gaps.extend(mae[:, 2] - mae[:, 0])
    return {"runs": TRIALS, "passes": passed,
            "gap_p05_median_p95": np.quantile(gaps, [.05, .50, .95]).tolist()}


def entropy(means):
    """Descriptive entropy of relative expression within the fixed 13-gene set."""
    x = means[INDICES[0]]
    x = np.column_stack((x[:, :3].mean(axis=1), x[:, 3:]))
    if (x.sum(axis=0) <= 0).any():
        raise ValueError("Empty mitochondrial panel")
    p = x / x.sum(axis=0)
    return -(p*np.log(np.where(p > 0, p, 1))).sum(axis=0) / np.log(len(x))


def main(means, sem, pooled):
    y = scores(means)
    trained = fit(y[:, :3])
    forecasts = predict(trained)
    err, mae, wins, passed = evaluate(forecasts, y[:, 3])
    _, tau, beta = trained["shared"]
    out = {
        "dataset": "OSD-530 v3",
        "seed": SEED,
        "forecast": {name: {"MAE": float(mae[0, j]),
                            "panel_absolute_errors": dict(zip(GROUPS, err[0, j].tolist()))}
                     for j, name in enumerate(METHODS)},
        "shared": {"beta": float(beta[0, 0]), "tau_days": dict(zip(GROUPS, tau[0].tolist())),
                   "beta_boundary": bool(beta[0, 0] in BETAS[[0, -1]]),
                   "tau_boundary": bool(np.isin(tau, TAUS[[0, -1]]).any()),
                   "wins_against_last": int(wins[0]), "pass": bool(passed[0]),
                   "training_sse": {f"{b:.2f}": float(r)
                                    for b, r in zip(BETAS, trained["profile"][0])}},
        "direction_after_day60": dict(zip(GROUPS, np.sign(y[:, 3]-y[:, 2]).astype(int).tolist())),
        "observed_reversals": dict(zip(GROUPS, ((np.diff(y, axis=1).min(axis=1) < 0)
                                  & (np.diff(y, axis=1).max(axis=1) > 0)).tolist())),
        "dates": calendar(y),
        "alternative_reference": {},
        "pseudocount": {},
        "SEM_independent": sem_scenarios(means, sem, 0.),
        "SEM_correlated": sem_scenarios(means, sem, .25),
        "mt_normalized_entropy": dict(zip(("baseline", "F1", "F2", "F3", "F4"), entropy(means).tolist())),
    }
    for k, base in zip(("pre1", "pre2", "pre3", "pooled"), [*means[:, :3].T, pooled]):
        _, e, _, ok = assess(scores(means, baseline=base))
        out["alternative_reference"][k] = {"MAE": dict(zip(METHODS, e[0].tolist())), "pass": bool(ok[0])}
    for eps in (.1, 10.):
        _, e, _, ok = assess(scores(means, offset=eps))
        out["pseudocount"][str(eps)] = {"MAE": dict(zip(METHODS, e[0].tolist())), "pass": bool(ok[0])}
    omitted = np.stack([scores(means, drop=j) for j in range(len(GENES))])
    _, e, _, ok = assess(omitted)
    out["omit_one_gene"] = summarize(e, ok)
    out["omit_one_gene"]["passing_omissions"] = [g for g, passed in zip(GENES, ok) if passed]
    out["exploratory"] = {
        "refined_grid": grid_check(y),
        "monotone_sse_floor": monotone_floor(y[:, :3]),
        "predicted_curve_separation": separation(trained),
        "other_features": background_test(parse(11, background=True), float(beta[0, 0])),
        "MAE_excluding_mucin_from_scoring": dict(zip(METHODS, err[0][:, [0, 2]].mean(axis=1).tolist())),
        "max_gap_shared_vs_mean": float(abs(forecasts[0, 2] - forecasts[0, 5]).max()),
    }
    return out


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--download", action="store_true", help="download missing NASA group files")
    args = parser.parse_args()
    print(json.dumps(main(*load(args.download)), indent=2, allow_nan=False))
