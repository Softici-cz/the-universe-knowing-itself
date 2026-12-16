"""Offline checks for the external test, including an independent grid fit."""
import json
import unittest

import numpy as np

from model import TAUS
from skylab_transfer import (BETA, DAYS, HERE, TASKS, calendar, changes, curve,
                             fixed_time_check, mae, read_table, run)


class SkylabTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.labels, cls.values, cls.sem = read_table()
        cls.y = changes(cls.values)

    def test_upstream_version_and_data(self):
        old = json.loads((HERE / "results.json").read_text())
        self.assertAlmostEqual(BETA, old["shared"]["beta"])
        self.assertEqual(self.values.shape, (15, 6))
        self.assertEqual(self.sem.shape, self.values.shape)
        np.testing.assert_array_equal(self.values[self.labels.index("Angiotensin I")],
                                      [.77, 1.09, 1.75, .91, .45, 1.11])
        self.assertEqual(self.values[self.labels.index("Insulin"), -1], 9.)
        np.testing.assert_allclose(DAYS, [3.5, 5.5, 13.5, 28.5, 58.5])

    def test_unit_invariance(self):
        scaled = self.values * np.linspace(.1, 200., len(self.labels))[:, None]
        np.testing.assert_allclose(changes(scaled), self.y, atol=1e-14)
        for task in TASKS:
            a = run(self.y, task)[0]
            b = run(changes(scaled), task)[0]
            for k in a:
                np.testing.assert_allclose(a[k], b[k], atol=1e-11)

    def test_forecast_does_not_read_late_values(self):
        for task, (train, test) in TASKS.items():
            self.assertNotIn(test, train)
            if task.startswith("forecast"):
                self.assertLess(max(train), test)
            perturbed = self.y.copy()
            perturbed[:, [k for k in range(5) if k not in train]] += 999.
            original = run(self.y, task)[0]
            changed = run(perturbed, task)[0]
            for k in original:
                np.testing.assert_array_equal(original[k], changed[k])
            for entry in fixed_time_check(self.y, task).values():
                tau = [entry["tau_days"]]
                predicted = run(self.y, task, taus=tau)[0]["beta_1.70"]
                other = run(perturbed, task, taus=tau)[0]["beta_1.70"]
                np.testing.assert_array_equal(predicted, other)
                self.assertAlmostEqual(abs(predicted-self.y[:, test]).mean(), entry["MAE"])

    def test_known_signal_and_invalid_dates(self):
        t = np.array([3.5, 5.5])
        x = -2. * (1.-np.exp(-(t / TAUS[40])**BETA))
        p, tau = curve(x, t, 13.5, BETA)
        self.assertAlmostEqual(tau, TAUS[40])
        self.assertAlmostEqual(p, -2.*(1.-np.exp(-(13.5/tau)**BETA)))
        for times in ((3.5, 13.5), (5.5, 5.5), (5.5, 3.5), (np.nan, 5.5)):
            with self.assertRaises(ValueError):
                curve(x, times, 13.5, BETA)

    def test_against_lstsq_at_every_time_scale(self):
        # Direct residual minimization, independent of the gain formula.
        for task, (train, test) in TASKS.items():
            computed = run(self.y, task)[0]
            for name, beta in (("beta_1.70", 1.7), ("beta_1", 1.)):
                truth = self.y[:, list(train)].T
                losses, predicted = [], []
                for tau in TAUS:
                    x = (1 - np.exp(-(DAYS[list(train)]/tau)**beta))[:, None]
                    a = np.linalg.lstsq(x, truth, rcond=None)[0]
                    losses.append(np.sum((truth - x @ a)**2, axis=0))
                    predicted.append(a[0]*(1.-np.exp(-(DAYS[test]/tau)**beta)))
                i = np.argmin(losses, axis=0)
                brute = np.array(predicted)[i, np.arange(len(i))]
                np.testing.assert_allclose(computed[name], brute, atol=1e-10)

    def test_controls_and_date_grid(self):
        direct = run(self.y, "forecast_13_14")[0]
        np.testing.assert_array_equal(direct["last"], self.y[:, 1])
        np.testing.assert_allclose(direct["mean_last_two"], self.y[:, :2].mean(axis=1))
        gap = run(self.y, "reconstruct_13_14")[0]
        np.testing.assert_allclose(gap["bracket_mean"], (self.y[:, 1]+self.y[:, 3])/2.)
        np.testing.assert_allclose(gap["linear"], self.y[:, 1]*15/23 + self.y[:, 3]*8/23)
        self.assertEqual(calendar(self.y, "forecast_13_14")["scenarios"], 27)
        self.assertEqual(calendar(self.y, "reconstruct_13_14")["scenarios"], 81)

    def test_reported_scores(self):
        saved = json.loads((HERE / "skylab" / "results.json").read_text())
        for task in TASKS:
            for k, v in mae(run(self.y, task)[1]).items():
                self.assertAlmostEqual(v, saved[task]["MAE"][k], places=10)


if __name__ == "__main__":
    unittest.main()
