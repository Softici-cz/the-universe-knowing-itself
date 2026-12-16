"""Offline checks for orientation experiments and the published group summaries."""
import json
import unittest
from math import log
from pathlib import Path

import numpy as np

import arrow_data as ad
import arrow_flight as af
import arrow_general as ag
import arrow_models as am
import arrow_scale as sc
from arrow_controls import column_orders
from arrow_trials import accuracy, orient

DATA = Path(__file__).resolve().parent / "arrow"


class Blinding(unittest.TestCase):
    def test_only_flight_columns(self):
        row = dict(marker="a", **dict.fromkeys(ad.DAYS, "3"))
        a, _ = ad.clips([row])
        b, _ = ad.clips([{**row, "pre": "forbidden", "baseline": None, "subject": object()}])
        np.testing.assert_array_equal(a, b)
        self.assertEqual(a.shape, (1, 5))

    def test_reversal_shift_scale_and_sign(self):
        y = np.random.default_rng(349).normal(size=(30, 5))
        for fn in (af.direction, af.feature):
            np.testing.assert_allclose(fn(y), -fn(y[:, ::-1]), atol=1e-14)
            np.testing.assert_allclose(fn(y), fn(123-7*y), atol=1e-14)
        np.testing.assert_array_equal(af.vote(af.direction(y[:, :3])),
                                      np.sign(am.slowing(y[:, :3])))
        np.testing.assert_allclose(af.feature(np.ones((5, 5))), 0.)

    def test_ties_and_reversals(self):
        y = np.array([[1., 1., 1.], [0., 1., 2.], [0., 2., 1.], [4., 3., 1.]])
        s = af.pair(y)
        self.assertEqual((s["correct"], s["wrong"], s["tie"], s["accuracy"]), (1, 1, 2, .5))
        label = np.array([1., -1., -1., 1.])
        self.assertEqual(accuracy(am.slowing(orient(y, label)), label)["estimate"], .5)
        self.assertRaises(ValueError, af.direction, [[1., 2., np.nan]])
        self.assertRaises(ValueError, am.slowing, [[1., 2.]])

    def test_training_exclusions(self):
        keys = list(ad.ISS_FILES)
        self.assertEqual(len(af.folds(keys, "smith_urine", False)), 6)
        self.assertFalse(any(k.startswith("smith") for k in af.folds(keys, "smith_blood", False)))
        self.assertFalse(any(k.startswith("zwart") for k in af.folds(keys, "zwart_k", True)))

    def test_published_tables(self):
        data = json.loads((DATA / "flight.json").read_text())
        self.assertEqual(af.clinical(), data["ISS"])
        self.assertEqual(sum(len(x[0]) for x in ad.iss().values()), 152)
        for k, y in ad.skylab().items():
            self.assertEqual(af.describe(np.log2(y)), data["Skylab"][k])

    def test_four_frame_symmetries(self):
        y = np.tile([0., 4., 3., 2.], (24, 1))
        self.assertEqual(column_orders(y)["selected"]["at_least_as_high"], 12)
        # Permuting the two endpoints of either gap leaves its magnitude unchanged.
        np.testing.assert_array_equal(af.vote(af.direction(y)), af.vote(af.direction(y[:, [1, 0, 3, 2]])))


class Relaxation(unittest.TestCase):
    def test_two_and_three_frames(self):
        y = np.random.default_rng(30).normal(size=(100, 3))
        for r in (0., .2, .5, .99):
            self.assertAlmostEqual(am.matched_probability(r, 4., 2), .5)
            self.assertAlmostEqual(am.matched_probability(r, 4., 3, 2), am.relaxation(r, -4., 2))
            np.testing.assert_array_equal(np.sign(am.matched(y, r)), np.sign(am.slowing(y)))
        self.assertEqual(am.relaxation(1., 4.), .5)
        self.assertEqual(am.relaxation(0., 4., 1), .5)
        self.assertRaises(ValueError, am.relaxation, 1.1, 2.)

    def test_signed_contrasts(self):
        for m in ag.PATHS.values():
            a, b = ag.signed(m)
            d, e = np.diff(m)
            self.assertAlmostEqual(a*b, d**2-e**2)
            self.assertAlmostEqual(ag.gaussian(m), -ag.gaussian(m[::-1]))
            self.assertAlmostEqual(ag.gaussian(m), ag.gaussian(321-np.array(m)))
        self.assertLess(ag.gaussian(ag.PATHS["acceleration"]), 0.)

    def test_limits(self):
        for key in ("nonlinear", "acceleration", "damped"):
            x = ag.local(key, 10000)
            self.assertAlmostEqual(x["first_scaled"]/x["first_limit"], 1., delta=.002)
            self.assertAlmostEqual(x["sum_scaled"]/x["sum_limit"], 1., delta=.0003)

    def test_scale_and_stable_contrasts(self):
        for shape in sc.SHAPES:
            f, d, _ = sc.curve(0., shape)
            self.assertAlmostEqual(f, 1.)
            self.assertAlmostEqual(d, 1.)
            vals = sc.curve(1.3*(1+.25*np.arange(3)), shape)[0]
            np.testing.assert_allclose(sc.contrasts(1.3, .25, shape), ag.signed(vals))
            z = sc.maximize(lambda x: sc.leading(x, shape))[1]
            if shape == "mixture":
                self.assertGreater(sc.leading(z, shape), sc.leading(1.5, shape))
            else:
                self.assertAlmostEqual(z, 1.5, places=6)
        self.assertAlmostEqual(am.weak_optimum(10000)**10000, np.exp(-1.5), places=4)

    def test_integrals(self):
        for law in sc.NOISE:
            if law in ("uniform", "laplace"):
                self.assertAlmostEqual(sc.density(0., 0., law), sc.density_at_zero(law))
            self.assertAlmostEqual(sc.advantage(1., .5, law), sc.advantage(1., .5, law, 24))
            self.assertAlmostEqual(sc.advantage(.0002, .0001, law)/4e-8,
                                   sc.density_at_zero(law), delta=1e-5)
        self.assertAlmostEqual(sc.advantage(3., 1., "normal")+.5, am.relaxation(.5, 4.))


class Tracking(unittest.TestCase):
    def test_covariance_and_likelihood(self):
        n = 5
        r, beta, noise = .75, .8, .4
        c = am.stationary_covariance(n, r, beta, noise)
        reverse = np.arange(2*n).reshape(2, n)[:, ::-1].ravel()
        p = np.linalg.inv(c)
        q = .5*(p[np.ix_(reverse, reverse)]-p)
        self.assertAlmostEqual(np.trace(q@c), (n-1)*(beta/noise)**2)
        y = np.random.default_rng(906).normal(size=(100, 2*n))
        x, b = np.hsplit(y, 2)
        np.testing.assert_allclose(am.full_score(x, b, r, beta, noise), ((y@q)*y).sum(axis=1))
        vector = np.hstack((2*np.eye(n), -3*np.eye(n)))
        projected = vector@c@vector.T
        np.testing.assert_allclose(projected, projected[::-1, ::-1])

    def test_hidden_levels(self):
        rng = np.random.default_rng(42)
        for n in (2, 3, 9):
            q, kl = am.contrast_precision(n, .5, 1., 1.)
            x, b = rng.normal(size=(2, 50, n))
            s = am.contrast_score(x, b, q)
            np.testing.assert_allclose(s, -am.contrast_score(x[:, ::-1]+21, b[:, ::-1]-12, q),
                                       atol=1e-12)
            self.assertLess(kl, n-1)
            if n == 2:
                self.assertAlmostEqual(kl, 0.)
            else:
                self.assertGreater(kl, 0.)
            if n == 3:
                np.testing.assert_allclose(am.lag_score(x, b), -am.lag_score(x[:, ::-1]+4, b[:, ::-1]))

    def test_stride_matches_submatrix(self):
        for r in (0., .5, .99):
            for m in (1, 2, 4):
                n = 1+2*m
                c = am.stationary_covariance(n, r, 2*(1-r), 1.)
                indices = np.r_[0:n:m, n:2*n:m]
                small = am.stationary_covariance(3, *am.tracking_parameters(r, 2., 1., m))
                np.testing.assert_allclose(c[np.ix_(indices, indices)], small, atol=1e-13)
        self.assertRaises(ValueError, am.tracking_parameters, 1., 1., 1.)

    def test_divergence_bound(self):
        self.assertEqual(am.ceiling(0.), .5)
        for d in (.001, .2, .5, .99):
            self.assertAlmostEqual(am.ceiling(d*log((1+d)/(1-d))), (1+d)/2)
        self.assertRaises(ValueError, am.ceiling, -1.)


if __name__ == "__main__":
    unittest.main()
