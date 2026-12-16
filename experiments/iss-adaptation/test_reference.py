"""Offline tests. The linear programming certificates require only NumPy."""
import json
import unittest
from itertools import permutations, product

import numpy as np

from compare_reference import (BONE_DAYS, CAL, FOLDER, SKY_DAYS, common,
                               read_new, schedule, skylab)
from moving_reference import (batches, calibrate, design, lag_fit, lag_limits, predict,
                              reference_weights, reversals, share, step_weights, weights)
from reference_bounds import bound, problem, verify
from reference_checks import precision_check, reconstruct, two_tables
from reference_order import events, gather, new_test, orders
from reference_sequence import reconstruct as all_orders
from reference_transfer import apply, frozen, okada, transfer


class ReferenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = common()
        cls.model = calibrate(design((skylab(), SKY_DAYS, CAL)))

    def test_exact_integral_on_irregular_dates(self):
        t = [4., 7., 13., 41.]
        path = [0., -.4, .11, -.2, 1.]
        u = np.linspace(0., t[-1], 410001)
        y = np.interp(u, [0., *t], path)
        for tau in (1., 5., 43., 320.):
            expected = np.trapezoid(y*np.exp((u-t[-1])/tau)/tau, u)
            self.assertAlmostEqual(reference_weights(t, tau) @ path, expected, places=8)

    def test_convexity_and_limits(self):
        for width, tau in product((1e-8, .2, 4., 100.), (.5, 5., 320.)):
            w = step_weights(width, tau)
            self.assertGreaterEqual(min(w), 0.)
            self.assertAlmostEqual(sum(w), 1.)
        for t in (BONE_DAYS[:2], SKY_DAYS[:7]):
            for tau, theta in product((.5, 2., 320.), repeat=2):
                w = weights(t, 180., tau, theta)
                self.assertGreaterEqual(min(w), 0.)
                self.assertAlmostEqual(sum(w), 1.)
                self.assertAlmostEqual(share(1e6, tau, theta), tau/(tau+theta))

    def test_joint_solution_by_numeric_integration(self):
        x, b = .8, -.3
        theta, tau, h = 2., 3., 4.
        exact = x+share(h, tau, theta)*(b-x)
        initial = theta*x+tau*b
        for _ in range(50000):
            step = h*(b-x)/50000
            x, b = x+step/theta, b-step/tau
        self.assertAlmostEqual(initial, theta*x+tau*b, places=11)
        self.assertAlmostEqual(exact, x, places=5)

    def test_prefix_and_resets(self):
        t, y = BONE_DAYS, read_new()
        original = predict(y[:, :4], t[:4], t[-1], 40., .5)
        y[:, -1] += 1000
        np.testing.assert_array_equal(original, predict(y[:, :4], t[:4], t[-1], 40., .5))
        np.testing.assert_allclose(-original, predict(-y[:, :4], t[:4], t[-1], 40., .5))
        y2 = y.copy()
        y2[:, :2] = 100
        reset = lambda a: predict(a[:, :4], t[:4], t[-1], 40., .5, "reset")
        np.testing.assert_allclose(reset(y), reset(y2))
        self.assertAlmostEqual(reference_weights(t[:4], 40., "first")[0], 0.)

    def test_reject_bad_inputs(self):
        for t in ([3.], [3., 3.], [3., 4.], [0., 1.], [1., np.nan]):
            with self.assertRaises(ValueError):
                predict([[.5, .2]], t, 4., 1., 1.)
        for tau in (0., -1., np.inf, np.nan):
            with self.assertRaises(ValueError):
                step_weights(1., tau)
        with self.assertRaises(ValueError):
            list(batches(read_new(), BONE_DAYS, (1, 2)))
        with self.assertRaises(ValueError):
            problem({"x": (read_new(), BONE_DAYS+1., (2, 3, 4))})

    def test_fitting_and_new_data(self):
        self.assertEqual(self.model["joint"], (40., .5))
        self.assertAlmostEqual(self.model["q"], .756470797366)
        self.assertEqual(read_new().shape, (39, 5))
        self.assertEqual(read_new(True, True).shape, (24, 5))
        self.assertEqual(read_new(False).shape, (3, 5))
        self.assertAlmostEqual(read_new(False, True)[0, 2], np.log2(.9/1.4))
        self.assertAlmostEqual(read_new()[3, 1], np.log2(21/25))
        self.assertEqual(sum(len(s[0])*len(s[2]) for s in self.data.values()), 396)

    def test_weighted_median_and_strict_intervals(self):
        rng = np.random.default_rng(128)
        for _ in range(50):
            x, y, z = rng.normal(size=(3, 19))
            x[0] = y[0]
            m = lag_limits(x, y, z)
            q = np.r_[0., .5, 1., np.clip((z[1:]-x[1:])/(y[1:]-x[1:]), 0., 1.)]
            e = abs(x+q[:, None]*(y-x)-z).mean(axis=1)
            self.assertAlmostEqual(m["MAE"], e.min())
            for key, threshold in (("beat_last", e[0]), ("beat_both", min(e[:2]))):
                r = m[key]
                if r is None:
                    self.assertGreaterEqual(e.min(), threshold-1e-12)
                else:
                    for side in ("lo", "hi"):
                        err = abs(x+r[side]*(y-x)-z).mean()
                        if not r["include_"+side]:
                            self.assertAlmostEqual(err, threshold)
        self.assertEqual(lag_fit(np.zeros(2), np.ones(2), np.array([.3, .7])), .3)
        self.assertIsNone(lag_limits(x, x, z)["beat_last"])

    def test_exchangeable_triples(self):
        for seq in product((1., 2., 3.), repeat=3):
            p, l, t = np.array(list(permutations(seq))).T
            out = reversals(l, p, t)
            self.assertAlmostEqual(out["observed"], out["expected_count"])
            self.assertEqual(events(p, l, t)["centered3"].sum(), 0)
            if len(set(seq)) > 1:
                self.assertAlmostEqual(out["q_least_squares"], .5)

    def test_order_multiplicity_and_missing_prefix(self):
        a = read_new(False)
        obs, vals, rep = orders(a, (4,))
        brute = [int(gather(a[:, p], (4,))["centered3"].sum()) for p in permutations(range(5))]
        self.assertEqual(obs, brute[0])
        self.assertEqual(sorted(np.repeat(vals, rep)), sorted(brute))

    def test_certificate(self):
        saved = json.loads((FOLDER/"bounds.json").read_text())
        results = verify(saved)
        self.assertAlmostEqual(results["tables/all"][0], .99217097353)
        self.assertAlmostEqual(results["table_dates/all"][0], 1.39919537630)
        with self.assertRaises(ValueError):
            bound(problem(self.data), np.ones(9), np.ones(396))

    def test_lower_bound_with_unoptimized_multipliers(self):
        rng = np.random.default_rng(9)
        for flag in (False, True):
            p = problem(self.data, by_day=flag, by_group=True)
            for _ in range(10):
                out = bound(p, np.zeros(9), rng.normal(size=len(p[1])))
                self.assertLessEqual(out["lower"], out["upper"])

    def test_two_supporting_planes(self):
        planes = two_tables(self.data)
        self.assertAlmostEqual(planes["combination"][0], 1.3991953763)
        self.assertGreater(planes["combination"][2], 0.)
        for name, (intercept, slope, pre) in planes["planes"].items():
            a, b, c = self.data[name][0][:, :3].T
            base = min(abs(b-c).sum(), abs(.5*(a+b)-c).sum())
            for u, v in product(np.linspace(0., 1., 11), repeat=2):
                ratio = abs(b+u*(a-b)-v*b-c).sum()/base
                self.assertGreaterEqual(ratio+1e-12, intercept+u*slope+v*pre)

    def test_calendar_prediction(self):
        err = transfer(self.model)
        self.assertEqual(err["all"]["n"], 60)
        self.assertAlmostEqual(err["all"]["ratio"], .99755320235)
        self.assertFalse(any(s["pass"] for s in err["day"].values()))
        v = frozen()
        a = read_new(False)
        y = apply(schedule(a), v)
        a[:, -1] = -500.
        np.testing.assert_array_equal(y, apply(schedule(a), v))
        self.assertEqual(precision_check(self.model, 10)["omissions_passed"], 5)

    def test_order_and_anchor(self):
        d = reconstruct(self.data)
        self.assertEqual(d["best_paths"], [BONE_DAYS.tolist(), BONE_DAYS[::-1].tolist()])
        a, t, _, _ = okada()
        results = all_orders(a[t < 4], block=7)
        self.assertEqual(results["free"]["orders"], 120)
        self.assertEqual(results["free"]["chronological"], results["free"]["reverse"])
        self.assertEqual(results["anchored"]["strictly_better"], 28)
        test = new_test()["primary"]
        self.assertTrue(test["criterion"])
        self.assertEqual(test["overall"]["reversed"], 38)
        self.assertEqual(test["overall"]["permutations"]["as_low_or_lower"], 36)

    def test_monotone_invariance(self):
        a, _, _, _ = okada()
        for data in (np.log2(a), -a):
            self.assertEqual(all_orders(data), all_orders(a))


if __name__ == "__main__":
    unittest.main()
