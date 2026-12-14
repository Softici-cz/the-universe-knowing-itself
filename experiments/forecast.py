"""Recompute the post hoc linear separation from the published forecast moments.

Python 3.10+ and NumPy. No remote data requests or fitting of cosmological models.
"""
import json
from pathlib import Path

import numpy as np


def main():
    dataset = json.loads(Path(__file__).with_name("forecast-moments.json").read_text())
    baseline, alternate = dataset["lcdm"], dataset["w0wacdm"]
    mu = np.array(baseline["mean"])
    d = np.array(alternate["mean"]) - mu
    c = np.zeros((4, 4))
    for model in (baseline, alternate):
        cov = np.array(model["covariance"])
        if not np.allclose(cov, cov.T) or np.linalg.eigvalsh(cov).min() <= 0:
            raise ValueError("Invalid covariance")
        c += cov
    print("Individual separations before adding measurement error")
    for label, score in zip(dataset["order"], abs(d)/np.sqrt(c.diagonal())):
        print(f"{label}: {score:.6f}")
    fixed = np.linalg.solve(c, d)
    for fraction in (0, 0.001, 0.005, 0.01):
        # Both competing predictive distributions include the same measurement noise.
        s = c + 2*np.diag((fraction*mu)**2)
        w = np.linalg.solve(s, d)
        separation = np.sqrt(d @ w)
        w /= w[0]
        if not np.isclose(abs(d @ w)/np.sqrt(w @ s @ w), separation):
            raise ArithmeticError("Projection check failed")
        fixed_score = abs(fixed @ d) / np.sqrt(fixed @ s @ fixed)
        best_single = max(abs(d) / np.sqrt(s.diagonal()))
        if separation + 1e-10 < max(fixed_score, best_single):
            raise ArithmeticError("Optimisation check failed")
        print(f"Fixed {fixed_score:.6f}   best single {best_single:.6f}")
        print(f"Error {fraction:.1%}   separation {separation:.6f}   weights",
              " ".join(f"{weight:+.6f}" for weight in w))


if __name__ == "__main__":
    main()
