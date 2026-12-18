"""Independent checks for hidden-role and reference experiments. Offline."""
import unittest
from fractions import Fraction
from itertools import permutations
from math import sqrt

import numpy as np

import coupling_binary as bits
import coupling_bounds as bounds
import coupling_cue as cue
import coupling_flight as flight
import coupling_models as cm
import coupling_trials as runs
from arrow_data import skylab
from coupling_grid import hidden_steps


class Estimators(unittest.TestCase):
    def setUp(self):
        self.rng = np.random.default_rng(692)

    def test_projected_likelihood_against_direct_covariance(self):
        for model in (cm.network(), cm.pair(.5, .3, .9), cm.cycle(runs.RINGS[0])):
            k, n = len(model.a), 6
            z = self.rng.normal(size=(30, n, k))
            y = cm.moments(z)
            d = np.kron(np.eye(k), np.diff(np.eye(n), axis=0))
            c = d@cm.film_cov(model, n, centered=False)@d.T
            w = np.linalg.inv(c)
            def full(x):
                v = np.diff(x, axis=1).transpose(0, 2, 1).reshape(len(x), -1)
                return -.5*((v@w)*v).sum(axis=1)
            f = np.stack([full(z[:, :, p]) for p in permutations(range(k))])
            b = np.stack([full(z[:, ::-1, p]) for p in permutations(range(k))])
            known, hidden = cm.likelihoods(y, model)
            np.testing.assert_allclose(known, f[0]-b[0], atol=1e-10)
            np.testing.assert_allclose(hidden, np.logaddexp.reduce(f)-np.logaddexp.reduce(b),
                                       atol=1e-10)

    def test_fitted_against_lstsq(self):
        z = self.rng.normal(size=(16, 20, 3))
        q = cm.residual(cm.moments(z))
        for seq, got in zip(z, q):
            x = np.column_stack((np.ones(len(seq)-1), seq[:-1]))
            b = np.linalg.lstsq(x, seq[1:], rcond=None)[0]
            residual = seq[1:]-x@b
            np.testing.assert_allclose(got, residual.T@residual/(len(seq)-1), atol=1e-12)

    def test_shift_order_and_time(self):
        z = self.rng.normal(size=(22, 16, 3))
        m = cm.moments(z)
        labels = self.rng.choice([-1, 1], size=len(z))
        perm = self.rng.random((len(z), 3)).argsort(axis=1)
        shuffled = m.relabel(perm).playback(labels)
        shown = np.array([a[::int(l)][:, p] for a, l, p in zip(z, labels, perm)])
        direct = cm.moments(shown+np.array([3., 1., -8.]))
        for a, b in zip(shuffled, direct):
            np.testing.assert_allclose(a, b, atol=1e-12)
        _, blind = cm.likelihoods(m, cm.network())
        _, moved = cm.likelihoods(direct, cm.network())
        np.testing.assert_allclose(moved, labels*blind, atol=1e-11)
        new = runs.scores(cm.moments(shown*[1., -2., 4.]+7))
        for name, old in runs.scores(m).items():
            np.testing.assert_allclose(new[name], labels*old, atol=1e-12)

    def test_short_record(self):
        for n in (4, 5):
            z = self.rng.normal(size=(20, n, 2))
            self.assertRaises(ValueError, cm.residual, cm.moments(z))
            self.assertRaises(ValueError, flight.votes, z)
        z = np.ones((5, 10, 2))
        self.assertTrue(np.isnan(flight.votes(z)["independent"]).all())

    def test_sky_pairs(self):
        for name, y in skylab().items():
            self.assertEqual(len(flight.labels(name)), len(y))
            z = np.log2(y)[np.array(list(permutations(range(len(y)), 2)))].transpose(0, 2, 1)
            a, b = flight.votes(z), flight.votes(z[:, ::-1, ::-1])
            for key, s in a.items():
                np.testing.assert_equal(s, -b[key])
                self.assertEqual(flight.describe(s)["excluded"], 0)


class Stationary(unittest.TestCase):
    def test_hidden_orbit(self):
        for d in (.1, 1., 10., 1000.):
            a, b = .6, .6/(1+d)
            m = cm.pair(a, b, sqrt(d*(1-a*b)))
            back = cm.reverse(m)
            self.assertAlmostEqual(cm.population(m)["D"], d, places=9)
            np.testing.assert_allclose(m.a, back.a[::-1, ::-1], atol=1e-11)
            np.testing.assert_allclose(m.q, back.q[::-1, ::-1], atol=1e-11)
            for n in (3, 5, 9):
                self.assertLess(cm.distance(m, n), 1e-11)
                self.assertLess(cm.distance(m, n, False), 1e-11)
        self.assertGreater(cm.distance(cm.pair(.7, .3, sqrt(.79)), 3), .01)
        self.assertLess(cm.distance(cm.pair(.7, .3, sqrt(.79)), 2), 1e-12)

    def test_reversal_and_power(self):
        for m in (cm.network(), cm.cycle(runs.RINGS[0]), cm.pair(.2, .4, -1.)):
            np.testing.assert_allclose(cm.reverse(cm.reverse(m)).a, m.a, atol=1e-12)
            for j in (1, 2, 5):
                obs = cm.subsample(m, j)
                np.testing.assert_allclose(hidden_steps(m, j), obs.q, atol=1e-12)
                r = runs.profile(obs)
                self.assertAlmostEqual(sum(r["improvement_fwd"])-sum(r["improvement_rev"]), r["gap"])

    def test_undersampling(self):
        m = cm.pair(.35, .3, sqrt(.895))
        self.assertGreater(runs.profile(m)["gap"], 0.)
        obs = runs.profile(cm.subsample(m, 2))
        self.assertLess(obs["gap"], 0.)
        self.assertGreater(obs["min_gap"], 0.)
        self.assertAlmostEqual(cm.population(cm.subsample(cm.pair(-.3, .3, 1.), 2))["D"], 0.)

    def test_cycle(self):
        for i, weights in enumerate(runs.RINGS):
            model = cm.cycle(weights)
            c = cm.film_cov(model, 8)
            for j in (8, 16):
                np.testing.assert_allclose(c[:8, :8], c[j:j+8, j:j+8])
            self.assertEqual(cm.distance(model, 5) > 1e-10, i == 0)
            self.assertAlmostEqual(cm.population(model)["gap"], 0.)
            self.assertGreater(cm.population(model)["D"], 0.)

    def test_conditions(self):
        self.assertRaises(ValueError, cm.pair, 1., .3, .1)
        self.assertRaises(ValueError, cm.stationary, np.eye(2)/2, -np.eye(2))
        self.assertRaises(ValueError, cm.subsample, cm.network(), 0)


class FiniteProcesses(unittest.TestCase):
    def test_binary(self):
        k = bits.transition()
        np.testing.assert_allclose(k.sum(axis=0), 1.)
        np.testing.assert_allclose(k.sum(axis=1), 1.)
        np.testing.assert_allclose(k@k, (k@k).T)
        p = bits.population(k)
        self.assertAlmostEqual(p["tc_fwd"], 0.)
        self.assertGreater(p["tc_rev"], 0.)
        self.assertGreater(p["D"], p["tc_rev"])
        for n in (2, 4, 6):
            e = bits.enumerate_films(k, n)
            self.assertAlmostEqual(e["probability_sum"], 1.)
            self.assertLess(max(e["scalar_tv"]), 1e-12)
            self.assertGreater(e["hidden"], .5)
            self.assertAlmostEqual(bits.enumerate_films(k@k, n)["known"], .5)

    def test_lag_copy_product(self):
        law = cue.films(cue.copy_kernel(.1), 5)
        np.testing.assert_allclose(law[1], law[2])
        for q in cue.QUALITIES:
            for c in cue.clues(q).values():
                out = cue.exact(law, c)
                self.assertAlmostEqual(out["hidden"], .5)
                self.assertAlmostEqual(out["assisted"], .5+(out["labeled"]-.5)*(2*q-1))

    def test_dependent_clue(self):
        r = bounds.counterexample()
        self.assertEqual(r["hidden"], .5)
        self.assertEqual(r["role_accuracy"], .5)
        self.assertEqual(r["assisted"], 1.)

    def test_sharpness(self):
        z = bounds.forward(2, 1, 2)
        self.assertEqual(bounds.credit(z, bounds.cue("flip", 1, 2)), Fraction(1, 2))
        self.assertEqual(bounds.credit(z, bounds.cue("erase", 1, 2)), Fraction(3, 4))
        self.assertEqual(bounds.study(6)["max_spread"], "1/8")

    def test_stationary_witness(self):
        z = bounds.forward(2, 1, 2)
        for clip, count in z.items():
            self.assertEqual(z[clip[1:]+clip[:1]], count)
        for channel in (0, 1):
            scalar = {}
            for clip, count in z.items():
                key = tuple(t[channel] for t in clip)
                scalar[key] = scalar.get(key, 0)+count
            for key, n in scalar.items():
                self.assertEqual(scalar[key[::-1]], n)

    def test_asymmetric_clues(self):
        r = cue.finite(np.random.default_rng(382), 80)
        self.assertLess(max(r["worst_errors"].values()), 1e-12)
        self.assertLessEqual(r["largest_observed_spread"], 1/8+1e-12)


if __name__ == "__main__":
    unittest.main()
