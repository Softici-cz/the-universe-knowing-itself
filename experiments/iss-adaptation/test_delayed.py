"""Offline checks for delayed responses and chronological threshold selection."""
import unittest

import numpy as np

import opposing
from activation_bounds import error_bounds, leverage_peak, onset_boxes, rna_bounds
from activation_checks import background, profile
from compare_activation import (BONE_DAYS, CAL, ISS_DAYS, SKY_DAYS, bone_study,
                                report, roll, select, skylab)
from delayed import (FAST, FRACTION, RULES, candidates, crossing, fast_scale,
                     onset, predict)


class DelayedTest(unittest.TestCase):
    def test_signed_crossings_and_boundaries(self):
        y = np.array([[.25, -1.25], [-.25, 1.25], [-1., .8], [.1, -.4], [0., .5]])
        t = np.array([4., 10.])
        np.testing.assert_allclose(crossing(y, t, .5), [7, 7, 2, np.inf, 10])
        np.testing.assert_allclose(crossing(y, t, .5, False), [10, 10, 4, np.inf, 10])
        np.testing.assert_allclose(crossing(y, t, [0, .5, 1, .2, np.inf]), [0, 7, 4, 7.6, np.inf])
        for h in (-1, np.nan):
            with self.assertRaises(ValueError):
                crossing(y, t, h)

    def test_previous_model_at_zero_and_infinite_delay(self):
        y = np.random.default_rng(530).normal(size=(30, 5))
        t = SKY_DAYS[:5]
        forecasts, details = opposing.predict(y, t, 38., extras=False)
        for k in range(1, 5):
            out, b = predict(y, t, 38., 5., [0.]*(k-1) if k > 1 else [np.inf])
            np.testing.assert_allclose(out, forecasts[f"k{k}"], atol=1e-12)
            np.testing.assert_allclose(b[:, :k], details[f"k{k}"][0], atol=1e-12)

    def test_no_support_no_slow_amplitude(self):
        y = skylab()[:, :3]
        zero, _ = predict(y, SKY_DAYS[:3], 20.5, 5., [np.inf])
        for d in (13.5, 15., 25., np.inf):
            f, b = predict(y, SKY_DAYS[:3], 20.5, 5., [d])
            np.testing.assert_array_equal(b[:, 1], 0.)
            np.testing.assert_allclose(f, zero)

    def test_fraction_clock_identity_and_sign_symmetry(self):
        t = SKY_DAYS[:5]
        y = skylab()[:, :5]
        fast = np.full(len(y), 5.)
        for q in FRACTION[:-1]:
            d = onset("fraction", q, y, t, fast)
            np.testing.assert_allclose(1-np.exp(-d/5.), q, atol=1e-14)
            f, b = predict(y, t, 38., fast, [d])
            other, mirror = predict(-y, t, 38., fast, [-5*np.log(1-q)])
            np.testing.assert_allclose(mirror, -b, atol=1e-12)
            np.testing.assert_allclose(other, -f, atol=1e-12)

    def test_fast_choice_matches_single_basis_loss(self):
        y = skylab()[:, :4]
        t = SKY_DAYS[:4]
        for penalty in (.001, .01, .1):
            loss = [opposing.solve(y, t, [scale], penalty)[1] for scale in FAST]
            np.testing.assert_equal(fast_scale(y, t, True, penalty),
                                    np.array(FAST)[np.argmin(loss, axis=0)])

    def test_chronological_calibration_and_limits(self):
        y = skylab()
        for variable in (False, True):
            cal = roll(y, SKY_DAYS, CAL, variable=variable)
            chosen, info = select(cal)
            changed = y.copy()
            changed[:, 6:] = 999.
            self.assertEqual(select(roll(changed, SKY_DAYS, CAL, variable=variable)), (chosen, info))
            self.assertEqual(len(cal["day"]), 60)
            for rule, grid in RULES.items():
                for j, control in ((0, "immediate"), (len(grid)-1, "never")):
                    np.testing.assert_allclose(cal["errors"][f"{rule}_{j}"], cal["errors"][control])
            summary = report(cal, chosen, detail=True)
            if variable:
                self.assertEqual(info["fraction"]["selected"], .95)
                self.assertEqual(summary["all_nonzero"]["fraction"], 23)
            else:
                self.assertEqual(info["clock"]["selected"], "never")
                self.assertEqual(info["level"]["selected"], 1.6)
                self.assertEqual(summary["supported"]["level"], 0)
                self.assertEqual(summary["MAE"]["level"], summary["MAE"]["never"])

    def test_future_changes_do_not_affect_earlier_predictions(self):
        y = bone_study()
        self.assertEqual(y.shape, (12, 5))
        self.assertAlmostEqual(y[1, 1], np.log2(15/21))
        for i in (2, 3, 4):
            expected = candidates(y[:, :i], BONE_DAYS[:i], BONE_DAYS[i], variable=True)[0]
            modified = y.copy()
            modified[:, i:] += 30.
            out = roll(modified, BONE_DAYS, (i,), variable=True)
            for key, f in expected.items():
                np.testing.assert_allclose(out["errors"][key], abs(f-modified[:, i]))

    def test_grid_matches_single_setting_evaluations(self):
        y = bone_study()
        for variable in (False, True):
            errors = roll(y, BONE_DAYS, (2, 3, 4), variable=variable)["errors"]
            for name, grid in RULES.items():
                actual = profile(name, np.array(grid[1:-1]), y, BONE_DAYS, (2, 3, 4), variable)
                expected = [errors[f"{name}_{j}"].mean() for j in range(1, len(grid)-1)]
                np.testing.assert_allclose(actual, expected, atol=1e-12)

    def test_background_floor_uses_preflight_only(self):
        x = np.arange(7., dtype=float)[None, :]+np.array([0., 1., 10., 100.])[:, None]
        x[0, :3] = 0.
        x[0, 3:] = 1.e6
        check = background(x, True, {"fraction": "fraction_6"})
        self.assertEqual([row["n"] for row in check.values()], [3, 2, 1])

    def test_bounds_cover_both_orientations_and_single_term_fits(self):
        rng = np.random.default_rng(16)
        y = rng.normal(size=(100, 4))
        y[0] = 0.
        fast = rng.choice(FAST, len(y))
        left = rng.uniform(0., 60., (32, len(y)))
        right = np.minimum(60., left+rng.choice([0., .001, .2, 10.], left.shape))
        floor = error_bounds(y, ISS_DAYS, fast, left, right)
        for weight in (0., .25, .75, 1.):
            delay = left+weight*(right-left)
            pred, _ = predict(np.tile(y[:, :-1], (len(left), 1)), ISS_DAYS[:-1], ISS_DAYS[-1],
                              np.tile(fast, len(left)), [delay.ravel()])
            self.assertTrue(np.all(floor <= abs(pred.reshape(left.shape)-y[:, -1])+1e-12))

    def test_level_boxes_at_jumps_and_reversals(self):
        train = np.array([[.25, -.75, .5], [-1., .25, 2.], [0., 0., 1.]])
        times = ISS_DAYS[:-1]
        left, right = onset_boxes(train, times, np.full(3, 5.), "level", 10)
        for h in np.linspace(0., 2.2, 221):
            d = np.minimum(times[-1], crossing(train, times, h))
            self.assertTrue(((left <= d+1e-12) & (right >= d-1e-12)).all(axis=1).any())
        y = np.column_stack([train, [-1., .3, -.5]])
        result = rna_bounds(y, False, bins=600)
        self.assertLessEqual(result["separate_delay_MAE_floor"],
                             result["separate_delay_oracle_grid_MAE"])
        self.assertAlmostEqual(result["clock"]["shared_MAE_floor"],
                               result["fraction"]["shared_MAE_floor"])

    def test_leverage_peak_matches_direct_ridge_calculation(self):
        # A unit impulse on the last visit gives the biggest positive
        # correction at the predicted peak of the unconstrained fit.
        for tau in FAST:
            for lam in (.001, .01, .1):
                peak = leverage_peak(ISS_DAYS, tau, lam)
                days = np.r_[np.linspace(30., 60., 1001), peak]
                x = -np.expm1(-ISS_DAYS/tau)
                z = -np.expm1(-np.maximum(0., ISS_DAYS-days[:, None])/30.)
                basis = np.stack([np.broadcast_to(x, z.shape), z], axis=2)
                train = basis[:, :-1]
                b = np.linalg.solve(train.swapaxes(1, 2) @ train+3*lam*np.eye(2),
                                    train[:, -1, :, None])[..., 0]
                forecasts = (basis[:, -1]*b).sum(axis=1)
                self.assertAlmostEqual(forecasts.max(), forecasts[-1], places=12)

    def test_invalid_times_and_penalty(self):
        y = np.ones((3, 2))
        for t, target, fast, d, lam in [([1, 1], 4, 2, [1], .1), ([1, 2], 2, 2, [1], .1),
                                        ([1, 2], 4, 0, [1], .1), ([1, 2], 4, 2, [3, 1], .1),
                                        ([1, 2], 4, 2, [1], 0), ([1, 2], 4, 2, [np.nan], .1)]:
            with self.assertRaises(ValueError):
                predict(y, t, target, fast, d, lam)


if __name__ == "__main__":
    unittest.main()
