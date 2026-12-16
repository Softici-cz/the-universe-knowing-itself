"""Offline regression checks for competing responses and shape bounds."""
import itertools
import unittest

import numpy as np

from compare_responses import (MATCHED, PRIMARY, SKY_DAYS, extended_table, forecast,
                               log_change, skylab)
from opposing import SCALES, basis, pair_turns, predict, solve
from turns import min_turns, summarize_turns


class ResponseTest(unittest.TestCase):
    def test_exact_signal_and_mirror(self):
        for k in range(1, 5):
            tau = SCALES[:k]
            t = SKY_DAYS[:7]
            b = np.array([1.3, -1.5, .6, -.2])[:k]
            y = np.outer([1., -1.], basis(t, tau) @ b)
            estimates, loss = solve(y, t, tau, penalty=0)
            np.testing.assert_allclose(estimates, np.outer([1., -1.], b), atol=1e-8)
            self.assertLess(loss.max(), 1e-20)
            np.testing.assert_allclose(estimates @ basis(58.5, tau),
                                       np.array([1., -1.])*np.dot(b, basis(58.5, tau)), atol=1e-9)

    def test_two_term_solution_vs_explicit_boundaries(self):
        t = [4., 7., 13., 28.]
        tau = [5., 30.]
        x = basis(t, tau)
        reg = .01
        y = np.random.default_rng(42).normal(size=(30, 4))
        for same in (True, False):
            b, loss = solve(y, t, tau, penalty=reg, same=same)
            for i, row in enumerate(y):
                h = x.T @ x + reg*len(t)*np.eye(2)
                rhs = x.T @ row
                candidates = [np.zeros(2), np.array([rhs[0]/h[0, 0], 0]),
                              np.array([0, rhs[1]/h[1, 1]])]
                free = np.linalg.solve(h, rhs)
                if (free[0]*free[1] >= 0) == same:
                    candidates.append(free)
                expected = min(np.mean((x @ c-row)**2)+reg*c@c for c in candidates)
                self.assertAlmostEqual(loss[i], expected, places=11)
                self.assertGreaterEqual((1 if same else -1)*np.prod(b[i]), 0.)

    def test_pair_turn_and_zero_limit(self):
        b = np.array([[1., -1.], [-1., 1.], [1., 0.], [0., 1.], [.01, -1.]])
        turns = pair_turns(b, np.array([5., 30.]))
        np.testing.assert_allclose(turns[:2], 6*np.log(6.))
        self.assertTrue(np.isnan(turns[2:]).all())
        p, _ = predict(np.zeros((2, 2)), [5., 30.], 60.)
        for values in p.values():
            np.testing.assert_array_equal(values, [0., 0.])

    def test_solver_validation(self):
        y = np.ones((3, 2))
        for t, tau, lam in [([1, 1], [1], 0.), ([1, 2], [2, 1], 0.),
                            ([1, 2], [0], .01), ([1, 2], [1], -.1)]:
            with self.assertRaises(ValueError):
                solve(y, t, tau, lam)
        with self.assertRaises(ValueError):
            predict(y, [1, 2], 2)

    def test_rolling_temporal_separation(self):
        y = skylab()
        for index in PRIMARY:
            original = forecast(y, SKY_DAYS, index)
            changed = y.copy()
            changed[:, index:] += 1000.
            other = forecast(changed, SKY_DAYS, index)
            for name, p in original["predictions"].items():
                np.testing.assert_array_equal(p, other["predictions"][name])
            self.assertEqual(len(original["actual"]), 15)
        with self.assertRaises(ValueError):
            forecast(y, SKY_DAYS, 5, [3, 5])
        matched = forecast(y, SKY_DAYS, 6, MATCHED[:2])
        np.testing.assert_array_equal(matched["times"], [20.5, 38.])

    def test_editions(self):
        names, mu, se = extended_table("1989")
        other, old, err = extended_table("1974")
        self.assertEqual(names, other)
        np.testing.assert_array_equal(mu[:, :9], old[:, :9])
        self.assertEqual(np.isfinite(mu[:, 1:]).sum(), 148)
        self.assertEqual(np.isfinite(old[:, 1:]).sum(), 148)
        self.assertTrue(np.isnan(mu[names.index("ACTH"), -2:]).all())
        self.assertTrue(np.isnan(old[names.index("Insulin"), -2:]).all())
        self.assertEqual(se[names.index("ACTH"), 7], 5.8)
        self.assertEqual(err[names.index("ACTH"), 7], 5.3)
        common = [n not in ("ACTH", "Insulin") for n in names]
        np.testing.assert_array_equal(log_change(mu[common]), log_change(old[common]))

    def test_interval_algorithm_vs_enumeration(self):
        g = np.random.default_rng(71)
        for _ in range(40):
            lo = g.integers(0, 6, size=6)
            hi = lo + g.integers(0, 3, size=6)
            def count(seq):
                diffs = np.sign(np.diff(seq))
                return np.count_nonzero(np.diff(diffs[diffs != 0]))
            brute = min(count(v) for v in itertools.product(
                *(range(a, b+1) for a, b in zip(lo, hi))))
            self.assertEqual(min_turns(lo, hi), brute)
        with self.assertRaises(ValueError):
            min_turns([1], [0])

    def test_turn_cost_and_crew_restriction(self):
        for year in ("1974", "1989"):
            names, m, se = extended_table(year)
            i = names.index("Insulin")
            bounds = summarize_turns(m, se, 2)["minimum_turns_in_table_order"]
            self.assertEqual(bounds[i], 2)
            self.assertEqual(sum(bounds), 2)
            cols = np.array(MATCHED)+1
            keep = summarize_turns(m[:, cols], se[:, cols], 2)
            self.assertEqual(sum(keep["minimum_turns_in_table_order"]), 0)


if __name__ == "__main__":
    unittest.main()
