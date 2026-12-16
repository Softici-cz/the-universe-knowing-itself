"""Offline checks for prediction, historical support and frozen ranking."""
from itertools import permutations
import unittest

import numpy as np

from combined_checks import gain, order_check
from combined_diagnostics import path_dominance, rank_grid
from combined_model import (ENDPOINTS, MODELS, PENALTY, TAUS, estimate, fit, matrix,
                            samples, sigmoid, signals, subset)
from combined_rank import INDEX, concordance, measurements, rank_scores
from compare_activation import BONE_DAYS, CAL, SKY_DAYS, skylab
from compare_combined import iron, train
from exposure import Path
from exposure_checks import fading


class CombinedTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cal = samples(skylab(), SKY_DAYS, CAL)
        cls.models, _ = train(cls.cal, "return")

    def test_signed_speed_is_distinct_from_magnitude_rate(self):
        d = signals([[.5, -.5], [1., .2], [-.3, -.7]], [5., 9.])
        np.testing.assert_allclose(d["V"], [.25, .2, .1])
        np.testing.assert_allclose(d["W"], [0., -.2, .1])
        y = skylab()[:, :5]
        for k, v in signals(y, SKY_DAYS[:5]).items():
            np.testing.assert_allclose(v, signals(-y, SKY_DAYS[:5])[k])

    def test_history_decomposition_through_sign_changes(self):
        y = np.array([[.2, -.3, .7, -.5], [.1, -.4, .6, .2]])
        t = np.array([3., 6., 14., 18.])
        d = signals(y, t)
        p = Path(y[:, :-1], t[:-1])
        u = np.linspace(t[-2], t[-1], 50001)
        z = np.array([np.interp(u, t, row) for row in y])
        for j, tau in enumerate(TAUS):
            expected = np.trapezoid(abs(z)*np.exp((u-t[-1])/tau), u, axis=1)
            np.testing.assert_allclose(d["O"][:, j], np.exp(-4/tau)*fading(p, tau), atol=1e-12)
            np.testing.assert_allclose(d["R"][:, j], expected, atol=1e-8)
            np.testing.assert_allclose(d["H"][:, j], d["O"][:, j]+d["R"][:, j])

    def test_no_access_to_later_visits(self):
        y = skylab()
        changed = y.copy()
        changed[:, 6:] = 1234.
        other = samples(changed, SKY_DAYS, CAL)
        for k, v in self.cal.items():
            np.testing.assert_array_equal(other[k], v)
        for yy in (y, changed):
            d = samples(yy, SKY_DAYS, (6,))
            expected = self.models["MVH"].predict(signals(y[:, :6], SKY_DAYS[:6]))
            np.testing.assert_array_equal(self.models["MVH"].predict(d), expected)
        self.assertFalse(samples(np.ones((4, 3)), [1, 2, 3], (2,))["return"].any())

    def test_invalid_folds(self):
        for ix in ((1,), (2, 2), (3, 2), (10,)):
            with self.assertRaises(ValueError):
                samples(skylab(), SKY_DAYS, ix)
        with self.assertRaises(ValueError):
            estimate(np.ones((3, 1)), np.ones(3), "return", .05)
        with self.assertRaises(ValueError):
            fit(subset(self.cal, self.cal["day"] == 38.), "M", "size")

    def test_gradient_and_raw_coefficients(self):
        for ep in ENDPOINTS:
            for name in MODELS:
                model = fit(self.cal, name, ep)
                x = matrix(self.cal, name, model.index)
                design = np.column_stack([np.ones(len(x)), (x-model.center)/model.scale])
                expected = design @ model.weights
                parms = model.summary()
                np.testing.assert_allclose(expected, parms["raw_intercept"]+x @ parms["raw_slopes"],
                                           atol=1e-12)
                pred = sigmoid(expected) if ep == "return" else expected
                grad = design.T @ (pred-self.cal[ep])/len(x)
                grad[1:] += PENALTY*model.weights[1:]
                np.testing.assert_allclose(grad, 0., atol=2e-10)
                np.testing.assert_allclose(np.maximum(pred, 0.), model.predict(self.cal), atol=1e-12)

    def test_standardization_and_constant_column(self):
        x = self.cal["V"][:, None]
        y = self.cal["return"]
        first = estimate(x, y, "return", .05)[2]
        other = estimate(np.column_stack([2.+4.*x, np.ones(len(x))]), y, "return", .05)[2]
        np.testing.assert_allclose(other, np.r_[first, 0.], atol=1e-12)
        np.testing.assert_allclose(sigmoid(np.array([-1000., 0., 1000.])), [0., .5, 1.])

    def test_forward_score_excludes_future(self):
        m = self.models["MVH"]
        for j in (0, 4, len(TAUS)-1):
            x = matrix(self.cal, "MVH", j)
            y = self.cal["return"]
            scores = []
            for n in (15, 30, 45):
                mu, sd, w = estimate(x[:n], y[:n], "return", PENALTY)
                p = sigmoid(w[0]+((x[n:n+15]-mu)/sd) @ w[1:])
                scores.extend((p-y[n:n+15])**2)
            self.assertAlmostEqual(m.profile[j], np.mean(scores))
        self.assertEqual(TAUS[m.index], .5)
        self.assertEqual(TAUS[fit(self.cal, "MVH", "size").index], 10.)

    def test_complete_order_check_vs_direct_enumeration(self):
        y = iron()[:5, :4]
        days = BONE_DAYS[:4]
        actual = order_check(self.models, y, days, (2, 3), block=7)
        brute = [gain(self.models, samples(y[:, p], days, (2, 3))).mean()
                 for p in permutations(range(4))]
        self.assertEqual(actual["orders"], 24)
        self.assertAlmostEqual(actual["observed_gain"], brute[0])
        self.assertAlmostEqual(actual["mean_gain"], np.mean(brute))

    def test_iron_rows_and_reference(self):
        y = iron()
        self.assertEqual(y.shape, (22, 5))
        self.assertAlmostEqual(y[0, 0], np.log2(95/30))
        self.assertAlmostEqual(iron(earlier=True)[0, 0], np.log2(95/42))
        changed = iron(swap=True)
        self.assertEqual(np.count_nonzero(y != changed), 2)
        np.testing.assert_allclose(changed[:,:-1], y[:,:-1])
        m = self.models["MVH"]
        d = samples(y, BONE_DAYS, (2, 3, 4))
        bound = abs(m.summary()["raw_slopes"][-1])*d["O"][:, m.index]/4
        self.assertTrue((abs(m.predict(d)-m.predict(d, truncate=True)) <= bound+1e-15).all())

    def test_path_comparison_catches_hidden_crossing(self):
        # The first absolute curve is larger at both visits but vanishes between them.
        r = path_dominance([2., -2.], [1., 1.], [1., 3.])
        self.assertFalse(r["pointwise"])
        r = path_dominance([1., -2.], [.4, -.8], [2., 5.])
        self.assertTrue(all(r.values()))

    def test_frozen_rank_and_pair_ties(self):
        data = {"return": np.array([1., 0., 1., 0.]), "day": np.array([1., 1., 2., 2.])}
        v = np.array([.5, .5, .8, .2])
        result = concordance(data, {k: v for k in ("R", "M", "MV", "MH", "VH")})
        self.assertEqual(result["pairs"], 2)
        self.assertAlmostEqual(result["concordance"]["R"], .75)
        self.assertFalse(result["pass"])
        scale = matrix(self.cal, "MVH", INDEX).std(axis=0)
        for name, n, pairs in (("gabel2022", 20, 283), ("smith2012_urine", 26, 458)):
            y, labels = measurements(name)
            self.assertEqual(y.shape, (n, 5))
            d = samples(y, BONE_DAYS, (2, 3, 4))
            scores = rank_scores(d, scale, self.models["MVH"])
            np.testing.assert_allclose(scores["R"], matrix(d, "MVH", INDEX) @ ([2., 1., -1.]/scale))
            self.assertEqual(concordance(d, scores)["pairs"], pairs)

    def test_excluded_rank_selector_is_blind_to_left_out_events(self):
        a = samples(iron(), BONE_DAYS, (2, 3, 4))
        b = {**a, "return": 1-a["return"]}
        def excluded(run):
            return rank_grid(self.cal, {"test": run}, limit=2)["excluded"]["test"]
        original, flipped = excluded(a), excluded(b)
        for field in ("weights", "tau_days"):
            self.assertEqual(original[field], flipped[field])
        self.assertAlmostEqual(original["concordance"]["test"]+flipped["concordance"]["test"], 1.)


if __name__ == "__main__":
    unittest.main()
