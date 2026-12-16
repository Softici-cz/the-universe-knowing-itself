"""Exploratory checks designed after scoring. Never update the primary settings."""
import argparse
import json

import numpy as np

from activation_bounds import design_sensitivity, rna_bounds
from analyze import scores
from compare_activation import BONE_DAYS, CAL, ISS_DAYS, SKY_DAYS, bone_study, roll, select, skylab
from delayed import LEVEL, crossing, fast_scale, predict
from source import load, parse


def profile(rule, grid, y, days, targets, variable):
    """Vectorize across settings and series within one forward split at a time."""
    errors = []
    for i in targets:
        t = days[:i]
        train = y[:, :i]
        fast = fast_scale(train, t, variable)
        prefix = np.tile(train, (len(grid), 1))
        tau = np.tile(fast, len(grid))
        z = np.repeat(grid, len(y))
        if rule == "clock":
            delay = z
        elif rule == "fraction":
            delay = -tau*np.log1p(-z)
        elif rule in ("level", "sample"):
            delay = crossing(prefix, t, z, interpolate=(rule == "level"))
        else:
            raise ValueError(rule)
        f, _ = predict(prefix, t, days[i], tau, [delay])
        errors.append(abs(f.reshape(len(grid), len(y)) - y[:, i]))
    return np.concatenate(errors, axis=1).mean(axis=1)


def scan(tests, variable, clock_key):
    # All settings are shared across tests. The sample rule can only change at
    # observed magnitudes. Include each positive boundary since crossing uses >=.
    observed = np.unique(np.concatenate([abs(y[:, :max(ix)]).ravel()
                                         for y, _, ix in tests.values()]))
    last = max(t[max(ix)-1] for _, t, ix in tests.values())
    grids = {"clock": np.arange(1, round(10*last))/10,
             "level": np.arange(1, int(np.ceil(200*observed[-1]))+1)/200,
             "sample": observed[observed > 0],
             "fraction": np.arange(1, 1000)/1000}
    control = {}
    for name, spec in tests.items():
        errors = roll(*spec, variable=variable)["errors"]
        control[name] = {k: float(errors[k].mean()) for k in
                         ("immediate", "never", "mean2", "mean_all", clock_key)}
    result = {}
    for rule, grid in grids.items():
        wins = np.ones(len(grid), dtype=bool)
        wins_means = wins.copy()
        summary = {"count": len(grid)}
        for name, spec in tests.items():
            error = profile(rule, grid, *spec, variable)
            base = control[name]
            bound = min(v for k, v in base.items() if rule != "clock" or k != clock_key)
            better = error < bound-1e-12
            means = error < min(base["mean2"], base["mean_all"])-1e-12
            wins &= better
            wins_means &= means
            summary[name] = {"minimum_MAE": float(error.min()),
                             "beats_controls_count": int(better.sum()),
                             "beats_both_means_count": int(means.sum())}
        summary["beats_controls_everywhere_count"] = int(wins.sum())
        summary["beats_both_means_everywhere_count"] = int(wins_means.sum())
        result[rule] = summary
    return result


def group_check():
    """Look at the most promising fixed-scale level for ISS chemistry by group."""
    run = roll(bone_study(), BONE_DAYS, (2, 3, 4))
    key = "level_" + str(LEVEL.index(.4))
    out = {}
    for j, group in enumerate(("iRED", "ARED")):
        mask = run["series"] % 2 == j
        out[group] = {"n": int(mask.sum()), "active": int(run["active"][key][mask].sum()),
                      "MAE": {k: float(run["errors"][k][mask].mean())
                              for k in (key, "mean2", "last", "never", "immediate")}}
    return out


def background(means, variable, chosen):
    """Transfer frozen settings to other RNA features. Same donors and visits."""
    pre = means[:, :3].mean(axis=1)
    keep = pre >= 1
    pre = pre[keep]
    y = np.log2((means[keep, 3:]+1)/(pre[:, None]+1))
    run = roll(y, ISS_DAYS, (3,), variable=variable)
    errors = run["errors"]
    cols = {k: k for k in ("mean2", "mean_all", "last", "immediate", "never")}
    cols.update(chosen)
    out = {}
    for floor in (1, 10, 100):
        mask = pre >= floor
        out[str(floor)] = {
            "n": int(mask.sum()),
            "MAE": {k: float(errors[v][mask].mean()) for k, v in cols.items()},
            "beats_mean2": {k: int((errors[v][mask] < errors["mean2"][mask]).sum())
                            for k, v in chosen.items()},
            "both_active": {k: int(run["all_nonzero"][v][mask].sum()) for k, v in chosen.items()}}
    return out


def diagnostics(iss, other):
    sky = skylab()
    tests = {"later_skylab": (sky, SKY_DAYS, (6, 7)),
             "iss_rna": (iss, ISS_DAYS, (3,)),
             "iss_bone": (bone_study(), BONE_DAYS, (2, 3, 4))}
    out = {"fixed_level_0.4_by_group": group_check(), "design_peak_days": design_sensitivity()}
    for mode, variable in (("fixed", False), ("variable", True)):
        chosen, info = select(roll(sky, SKY_DAYS, CAL, variable=variable))
        out[mode] = {"selected": {k: v["selected"] for k, v in info.items()},
                     "exploratory_scan": scan(tests, variable, chosen["clock"]),
                     "RNA_bounds": rna_bounds(iss, variable),
                     "RNA_by_preflight_floor": background(other, variable, chosen)}
    return out


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--download", action="store_true", help="retrieve missing pinned OSD-530 files")
    args = parser.parse_args()
    means, _, _ = load(args.download)
    other = parse(11, background=True)
    print(json.dumps(diagnostics(scores(means), other), indent=2, allow_nan=False))
