"""Offline regression and numerical checks for the cumulative analysis."""
import itertools
import unittest

import numpy as np

from compare_exposure import (BONE_DAYS, CAL, ISS_DAYS, SKY_DAYS, bone_study, cytokines,
                              event_fit, event_report, rna_bound, roll, skylab,
                              value_fit, value_report)
from delayed import fast_scale, predict
from exposure import DOSE, EXPOSURE, GRIDS, Path, forecasts, split_rule
from exposure_checks import (calendar, cut_check, fading, order_diagnostic, permute_history,
                             within_visit)


class ExposureTest(unittest.TestCase):
    def test_exact_crossing_with_sign_change(self):
        y = [[1., -1.], [-1., 1.], [1., 1.], [0., 0.]]
        p = Path(y, [2., 6.])
        np.testing.assert_equal(p.total, [3., 3., 5., 0.])
        h = [0., .25, 1., 1.75, 2., 2.25, 3., 5., np.inf]
        d = p.starts(h)
        np.testing.assert_allclose(d[:, 0], [0., 1., 2., 3., 4., 5., 6., np.inf, np.inf])
        np.testing.assert_equal(d[:, 0], d[:, 1])
        np.testing.assert_allclose(d[:, 2], [0., 1., 2., 2.75, 3., 3.25, 4., 6., np.inf])
        np.testing.assert_equal(d[1:, 3], np.inf)
        np.testing.assert_equal(p.starts([.25, 1., 2., 3.], True)[:, 0], [2., 2., 6., 6.])

    def test_hold_and_first_hit_during_plateau(self):
        p = Path([[1., 0., 0., 2.]], [2., 4., 6., 8.])
        np.testing.assert_allclose(p.starts([2., 2.5, 4.])[:, 0], [4., 7., 8.])
        h = Path([[1., 0., 0., 2.]], [2., 4., 6., 8.], hold=True)
        self.assertEqual(h.total[0], 2.)
        np.testing.assert_allclose(h.starts([1., 2., 2.5])[:, 0], [3., 4., np.inf])

    def test_random_inverse_by_independent_quadrature(self):
        rng = np.random.default_rng(815)
        for _ in range(12):
            t = np.cumsum(rng.uniform(.25, 14., 6))
            y = rng.normal(size=(1, 6))
            path = Path(y, t)
            # Integrate numerically to each returned onset without using the
            # path's piece decomposition or its closed form for the inverse.
            h = np.array([.02, .25, .6, .95, 1.])*path.total[0]
            for day, expected in zip(path.starts(h)[:, 0], h):
                u = np.linspace(0., day, 40001)
                z = np.interp(u, np.r_[0., t], np.r_[0., y[0]])
                self.assertAlmostEqual(np.trapezoid(abs(z), u), expected, delta=5e-6)

    def test_rescaling_and_invalid_parameters(self):
        t = [2., 8., 21.]
        y = np.array([[.4, -.5, .15]])
        np.testing.assert_allclose(Path(y, t).starts(DOSE),
                                   Path(-4*y, t).starts(4*np.array(DOSE)))
        for h in ([-1.], [np.nan]):
            with self.assertRaises(ValueError):
                Path(y, t).starts(h)
        with self.assertRaises(ValueError):
            Path(y, [2., 2., 21.])
        with self.assertRaises(ValueError):
            forecasts(y, t, 21.)
        with self.assertRaises(ValueError):
            fading(Path(y, t), 0.)

    def test_batched_predictions_and_limits(self):
        y, t = skylab()[:, :5], SKY_DAYS[:5]
        for variable in (False, True):
            pred, state = forecasts(y, t, 38., variable)
            for name in GRIDS:
                np.testing.assert_allclose(pred[name][0], pred["immediate"][0])
                np.testing.assert_allclose(pred[name][-1], pred["never"][0])
            for name in EXPOSURE:
                self.assertFalse((state[name]["slow"] & ~state[name]["supported"]).any())
            tau = fast_scale(y, t, variable)
            for j, d in enumerate(Path(y, t).starts(DOSE)):
                expected, _ = predict(y, t, 38., tau, [d])
                np.testing.assert_allclose(pred["area"][j], expected, atol=1e-12)

    def test_information_flow_and_omissions(self):
        y = skylab()
        cal = roll(y, SKY_DAYS, CAL)
        future = y.copy()
        future[:, 6:] = 9999.
        other = roll(future, SKY_DAYS, CAL)
        self.assertEqual(value_fit(cal), value_fit(other))
        self.assertEqual(event_fit(cal), event_fit(other))
        chosen, info = value_fit(cal)
        self.assertEqual(info["area"]["threshold"], 0.)
        self.assertEqual(info["area"]["omissions"]["series"]["0.0"], 13)
        self.assertEqual(event_fit(cal)["area"]["threshold"], 2**.5)
        self.assertEqual(value_report(cal, chosen)["n"], 60)
        # Replacing a target changes its error but leaves its trigger untouched.
        test = roll(future, SKY_DAYS, (6,))
        orig = roll(y, SKY_DAYS, (6,))
        np.testing.assert_equal(test["features"]["area"], orig["features"]["area"])
        for key in test["counts"]["area"]:
            np.testing.assert_equal(test["counts"]["area"][key], orig["counts"]["area"][key])

    def test_probability_rule_smoothing_support_and_ties(self):
        v = np.r_[np.zeros(10), np.ones(10)]
        event = v.astype(bool)
        rule = split_rule(v, event, [.25, .5, 1.])
        self.assertEqual(rule["threshold"], .25)
        self.assertAlmostEqual(rule["low"], 1/12)
        self.assertAlmostEqual(rule["high"], 11/12)
        self.assertIsNone(split_rule(v, ~event, [.5])["threshold"])
        self.assertIsNone(split_rule(v[:-1], event[:-1], [.5])["threshold"])
        same = roll(np.ones((4, 5)), BONE_DAYS, (2, 3, 4))
        self.assertFalse(same["event"].any())

    def test_cytokine_and_chemistry_coverage(self):
        cy = cytokines()
        self.assertEqual(cy.shape, (10, 5))
        self.assertAlmostEqual(cy[0, 0], np.log2(556/379))
        self.assertAlmostEqual(cytokines(True)[-1, 4], np.log2(1841/np.mean([239, 348, 898])))
        self.assertEqual(len(roll(bone_study(), BONE_DAYS, (2, 3, 4))["event"]), 36)
        cal = roll(skylab(), SKY_DAYS, CAL)
        r = event_report(roll(cy, BONE_DAYS, (2, 3, 4)), event_fit(cal))
        self.assertEqual(r["counts"]["area"], dict(high=30, high_closer=13, low=0, low_closer=0))

    def test_exact_fading_integral(self):
        t = np.array([4., 11., 13., 28.])
        y = np.array([[-.7, .3, -.5, -.8]])
        p = Path(y, t)
        u = np.linspace(0., t[-1], 120001)
        z = np.interp(u, np.r_[0., t], np.r_[0., y[0]])
        for tau in (.25, .5, 10., 160., np.inf):
            numeric = np.trapezoid(abs(z)*np.exp((u-t[-1])/tau), u)
            self.assertAlmostEqual(numeric, fading(p, tau)[0], delta=2e-7)

    def test_interval_floor_covers_arbitrary_common_thresholds(self):
        y = np.array([[.3, -.5, .1, .2], [0., 0., .9, -.3], [1., 0., 0., .1]])
        train, t = y[:, :-1], ISS_DAYS[:-1]
        tau = fast_scale(train, t, True)
        b = rna_bound(y, True, bins=300, tol=.005)
        self.assertLessEqual(b["lower_MAE"], b["attained_MAE"])
        for d in Path(train, t).starts(DOSE):
            f, _ = predict(train, t, ISS_DAYS[-1], tau, [d])
            self.assertLessEqual(b["lower_MAE"], abs(f-y[:, -1]).mean()+1e-10)

    def test_cut_enumeration_and_concordance(self):
        s = np.array([1., 1., 2., 3.])
        run = dict(features={"area": s}, event=np.array([0, 1, 1, 1], dtype=bool), day=np.ones(4))
        other = dict(features={"area": s+2}, event=run["event"])
        self.assertEqual(cut_check({"a": run, "b": other}, ("a", "b"), "area")[
            "both_groups_everywhere"], 0)
        self.assertAlmostEqual(within_visit(run, s)["concordance"], 2.5/3)

    def test_order_diagnostics_by_enumeration(self):
        y = np.array([[.12, .5, -.1, .2], [.4, .2, .5, .3]])
        rate = {"threshold": .25, "low": .25, "high": .7}
        brute = []
        for perm in itertools.permutations(range(4)):
            x = abs(y[:, perm])
            event = x[:, 3] < x[:, 2]
            p = np.where(x[:, 2] >= .25, .7, .25)
            brute.append(np.mean((.4-event)**2-(p-event)**2))
        self.assertAlmostEqual(order_diagnostic(y, (3,), rate, .4), np.mean(brute))
        result = permute_history(y, ISS_DAYS, (2, 3), rate)
        self.assertEqual(result["orders_per_target"], [1, 2])
        self.assertAlmostEqual(result["mean_flip_fraction"], 0.)

    def test_calendar_keeps_values_fixed(self):
        y = np.array([[.2, .4, .6, .3], [-.1, .2, -.3, -.9]])
        repeated = {"event": np.array([True, False]), "features": {"area": np.array([2., 1.])}}
        runs = {k: repeated for k in ("iss_rna", "iss_bone", "iss_cytokines", "later_skylab")}
        check = calendar(runs, y, .5)
        self.assertEqual(check["scenarios"], 27)
        self.assertEqual(check["all_RNA_above_calibrated_cut"], 27)
        self.assertEqual(check["possible_to_split_all_tests"], 0)
        np.testing.assert_equal(runs["iss_rna"]["features"]["area"], [2., 1.])


if __name__ == "__main__":
    unittest.main()
