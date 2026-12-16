"""Offline unit tests. No network or NASA data required."""
import unittest

import numpy as np

from analyze import entropy, scores
from checks import fixed_shape, monotone_floor
from model import BETAS, DAYS, METHODS, TAUS, evaluate, fit, predict, pulse, step


class ModelTest(unittest.TestCase):
    def test_exact_signed_curves(self):
        amplitude = np.array([1., -.8, .6])
        tau = TAUS[[28, 63, 90]]
        for beta in (.7, 1., 1.5):
            y = amplitude[:, None] * step(DAYS, tau[:, None], beta)
            s = fit(y)
            self.assertAlmostEqual(s["shared"][2].item(), beta)
            self.assertLess(s["profile"].min(), 1e-10)
            pred = predict(s)
            np.testing.assert_allclose(pred[0, 2], amplitude*step(120., tau, beta), atol=1e-10)
            np.testing.assert_allclose(pred[0, 2], fixed_shape(y, beta)[0], atol=1e-10)

    def test_pulse_and_means(self):
        y = np.array([1., -2., 0.])[:, None] * pulse(DAYS)
        p = predict(fit(y))[0]
        np.testing.assert_allclose(p[4], pulse(120.)*np.array([1., -2., 0.]))
        np.testing.assert_allclose(p[5], y[:, 1:].mean(axis=1))
        np.testing.assert_allclose(p[0], y[:, 2])

    def test_holdout_and_invalid_dates(self):
        y = np.zeros((3, 3))
        for bad in (np.zeros((3, 4)), np.ones((2, 3)), y+np.nan):
            with self.assertRaises(ValueError):
                fit(bad)
        with self.assertRaises(ValueError):
            fit(y, (5, 5, 60))
        with self.assertRaises(ValueError):
            predict(fit(y), 60)
        with self.assertRaises(ValueError):
            evaluate(predict(fit(y)), [1, 2])
        self.assertFalse(evaluate(predict(fit(y)), [0, 0, 0])[3][0])

    def test_rule_uses_two_wins_and_both_mean_comparisons(self):
        p = np.ones((4, len(METHODS), 3))
        p[0, 2] = [0., 0., 1.5]  # passes
        p[1, 2] = [0., 1., 1.]  # one win
        p[2, 2] = [0., 0., 3.]  # tied MAE
        p[3, 2] = 0.1
        p[3, 1] = 0.            # fixed exponential wins
        self.assertEqual(evaluate(p, np.zeros((4, 3)))[3].tolist(), [True, False, False, False])

    def test_independent_lstsq_profile(self):
        # Direct regression for every time scale at three fixed shape values.
        y = np.random.default_rng(42).normal(size=(3, 3))
        fitted = fit(y)
        for k in (0, 10, 30):
            total = 0.
            for row in y:
                losses = []
                for tau in TAUS:
                    x = step(DAYS, tau, BETAS[k])[:, None]
                    a = np.linalg.lstsq(x, row, rcond=None)[0]
                    losses.append(np.sum((x @ a - row)**2))
                total += min(losses)
            self.assertAlmostEqual(fitted["profile"][0, k], total, places=10)

    def test_batch_and_separate_fits(self):
        y = np.random.default_rng(123).normal(size=(5, 3, 3))
        pred = predict(fit(y))
        for j, a in enumerate(y):
            np.testing.assert_allclose(predict(fit(a))[0], pred[j])
            np.testing.assert_allclose(fixed_shape(a, 1.)[0], pred[j, 1])

    def test_monotone_floor(self):
        y = np.array([[1., 3., 2.], [-1., -3., -2.], [1., 2., 3.]])
        self.assertAlmostEqual(monotone_floor(y), 1.)
        self.assertLessEqual(monotone_floor(y), fit(y)["profile"].min())
        self.assertEqual(monotone_floor(np.zeros((3, 3))), 0.)

    def test_summary_conventions(self):
        a = np.ones((19, 7))
        a[:, :3] = [0., 2., 4.]
        a[13, 3:] = 11.
        a[14, 3:] = 2.
        a[15:, 3:] = 2.
        s = scores(a)
        np.testing.assert_allclose(s[1], 1.)  # median of log changes 0 and 2
        np.testing.assert_allclose(scores(a, drop=13)[1], 0.)
        np.testing.assert_allclose(entropy(a), 1.)
        a[:, -1] *= 7
        np.testing.assert_allclose(scores(a)[:, :3], s[:, :3])
        np.testing.assert_allclose(entropy(a), 1.)
        with self.assertRaises(ValueError):
            scores(a[:-1])


if __name__ == "__main__":
    unittest.main()
