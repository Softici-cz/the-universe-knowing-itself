"""Chronological model selection on Skylab followed by frozen transfer tests."""
import argparse
import csv
import json

import numpy as np

from analyze import scores
from combined_model import BASE, ENDPOINTS, MODELS, PENALTY, TAUS, errors, fit, samples
from compare_activation import BONE_DAYS, HERE
from compare_exposure import MAIN, splits
from delayed import LEVEL
from exposure import split_rule
from exposure_checks import within_visit
from source import load

TESTS = (*MAIN, "iss_iron")
MARKERS = ("ferritin", "transferrin", "sTfR", "heme", "hepcidin", "iron",
           "body_iron", "Tf_index", "CRP", "ceruloplasmin", "prealbumin")


def iron(earlier=False, swap=False):
    """Table 1 of Zwart et al. (2013). Only rows with in-flight measurements."""
    with (HERE/"combined"/"zwart2013.csv").open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if [(r["marker"], r["group"]) for r in rows] != [
            (m, g) for m in MARKERS for g in ("women", "men")]:
        raise ValueError("Check markers and group order against the published table")
    cols = ("pre180", "pre45", "pre10", "d15", "d30", "d60", "d120", "d180")
    a = np.array([[float(r[k]) for k in cols] for r in rows])
    if not np.isfinite(a).all() or (a <= 0).any():
        raise ValueError("Expected finite positive group means")
    if swap:
        # The PDF text extraction interchanges the two FD180 iron means.
        i = 2*MARKERS.index("iron")
        a[[i, i+1], -1] = a[[i+1, i], -1]
    ref = a[:, :2].mean(axis=1) if earlier else a[:, 2]
    return np.log2(a[:, 3:]/ref[:, None])


def studies(iss):
    return {**splits(iss), "iss_iron": (iron(), BONE_DAYS, (2, 3, 4)),
            "iron_alt": (iron(earlier=True), BONE_DAYS, (2, 3, 4)),
            "iron_swap": (iron(swap=True), BONE_DAYS, (2, 3, 4))}


def train(cal, endpoint, penalty=PENALTY):
    models = {k: fit(cal, k, endpoint, penalty) for k in MODELS}
    rule = split_rule(cal["M"], cal["return"], LEVEL) if endpoint == "return" else None
    return models, rule


def predict_all(data, models, rule):
    preds = {k: model.predict(data) for k, model in models.items()}
    preds["truncate"] = models["MVH"].predict(data, truncate=True)
    if rule is not None:
        cutoff = rule["threshold"] if rule["threshold"] is not None else np.inf
        preds["split"] = np.where(data["M"] >= cutoff, rule["high"], rule["low"])
    else:
        preds["last"] = data["M"]
        preds["mean2"] = data["mean2"]
    return preds


def losses(data, endpoint, models, rule):
    pred = predict_all(data, models, rule)
    return {k: float(errors(endpoint, p, data[endpoint]).mean()) for k, p in pred.items()}


def comparators(endpoint):
    return (*BASE, "split") if endpoint == "return" else BASE


def beats_subsets(loss, endpoint):
    return loss["MVH"] < min(loss[k] for k in comparators(endpoint))-1e-12


def report(data, endpoint, models, rule):
    pred = predict_all(data, models, rule)
    score = {k: errors(endpoint, v, data[endpoint]) for k, v in pred.items()}
    average = {k: float(v.mean()) for k, v in score.items()}
    out = {"n": len(data["day"]), "loss": average, "beats_subsets": beats_subsets(average, endpoint)}
    index = models["MVH"].index
    older, full = data["O"][:, index], data["H"][:, index]
    share = np.divide(older, full, out=np.zeros_like(older), where=full > 0)
    change = abs(pred["MVH"]-pred["truncate"])
    out["history"] = {
        "positive_integrals": int((full > 0).sum()),
        "median_older_fraction_if_positive": float(np.median(share[full > 0])) if (full > 0).any() else None,
        "max_older_fraction": float(share.max()),
        "mean_change_when_removed": float(change.mean()), "max_change_when_removed": float(change.max()),
        "min_gap_days": float(data["gap"].min())}
    out["by_target"] = {str(day): {k: float(score[k][data["day"] == day].mean())
                                  for k in ("M", "MV", "MH", "MVH", "MVR", "truncate")}
                        for day in np.unique(data["day"])}
    if endpoint == "return":
        event = data[endpoint].astype(bool)
        label = pred["MVH"] >= .5
        out["at_half"] = {"observed": int(event.sum()), "predicted": int(label.sum()),
                          "true_positive": int((label & event).sum()),
                          "true_negative": int((~label & ~event).sum()),
                          "changed_without_older": int((label != (pred["truncate"] >= .5)).sum())}
        d = {"day": data["day"], "event": event}
        out["within_target"] = {k: within_visit(d, v) for k, v in pred.items()}
        out["average_probability"] = float(pred["MVH"].mean())
    return out


def evaluate(cal, tests, endpoint):
    models, rule = train(cal, endpoint)
    scored = {name: report(data, endpoint, models, rule) for name, data in tests.items()}
    wins = [k for k in TESTS if scored[k]["beats_subsets"]]
    return {"fit": {k: v.summary() for k, v in models.items()}, "magnitude_split": rule,
            "evaluation": scored, "decision": {"wins": wins, "pass": len(wins) == len(TESTS),
            "pass_excluding_RNA": all(k in wins for k in TESTS if k != "iss_rna")}}


def analysis(iss):
    specs = studies(iss)
    cal = samples(*specs.pop("calibration"))
    tests = {name: samples(*spec) for name, spec in specs.items()}
    return {"decay_grid": [t if np.isfinite(t) else "infinite" for t in TAUS],
            "n_calibration": len(cal["day"]),
            **{endpoint: evaluate(cal, tests, endpoint) for endpoint in ENDPOINTS}}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--download", action="store_true", help="retrieve missing pinned OSD-530 files")
    args = parser.parse_args()
    means, _, _ = load(args.download)
    print(json.dumps(analysis(scores(means)), indent=2, allow_nan=False))
