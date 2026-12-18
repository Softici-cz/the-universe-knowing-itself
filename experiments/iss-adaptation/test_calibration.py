"""Independent offline checks of assignment bounds and observation models."""
import json
import unittest
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial, log
from xml.etree import ElementTree

import numpy as np

import calibration_codes as codes
import calibration_cycles as cycles
import calibration_demo as demo
import calibration_figure as figure
import calibration_general as general
import calibration_scaling as scaling
import calibration_sensor as sensor
import calibration_trials as trials
from calibration_limit import binomial_weights, envelope
from coupling_models import cycle, film_cov, logweight, moments


class Presentation(unittest.TestCase):
    def test_interactive_data(self):
        page = demo.PAGE.read_text(encoding="utf-8")
        self.assertEqual(demo.refresh(page), page)
        p = demo.payload()
        self.assertEqual(p["guarantee"][6][2], "12/35")
        for series in p["models"].values():
            self.assertEqual(set(map(int, series)), set(trials.STEPS))
            for step in series.values():
                self.assertEqual(set(map(int, step)), set(trials.COUNTS))

    def test_plot(self):
        chart = figure.draw()
        self.assertEqual(chart, (general.HERE/"memory.svg").read_text(encoding="utf-8"))
        root = ElementTree.fromstring(chart)
        self.assertEqual(len(root.findall(".//{*}circle")), 3*len(trials.STEPS))


class Guarantees(unittest.TestCase):
    def test_walk(self):
        for d in range(1, 10):
            direct = sum(abs(sum(row)) for row in product((-1, 1), repeat=d))
            self.assertEqual(codes.walk(d), F(direct, 2**d))
        self.assertEqual(codes.fraction(4, 2), F(3, 8))
        self.assertEqual(codes.fraction(4, 4), F(5, 8))

    def test_encoder(self):
        for q in range(1, 35):
            for k in (2, 4, 6, 8, 16, 32, 64):
                v = codes.encoder(q, k)
                counts = Counter(j for pair in v for j in pair)
                self.assertEqual(len(v), q)
                self.assertTrue(all(i != j and min(i, j) >= 0 and max(i, j) < k for i, j in v))
                self.assertEqual(sum(codes.walk(d) for d in counts.values())/(2*q), codes.fraction(q, k))

    def test_count_encoders(self):
        # Restricted growth sequences enumerate the Bell number of set partitions.
        for n, b in enumerate((1, 2, 5, 15, 52, 203, 877, 4140), start=1):
            self.assertEqual(sum(1 for _ in codes.partitions(n, n)), b)

    def test_paired_bound(self):
        for q in range(1, 4):
            for k in range(1, 2*q+1):
                best, _ = codes.exhaustive(codes.paired(codes.signs(q)), k)
                self.assertEqual(best, codes.fraction(q, k))

    def test_unpaired_counterexample(self):
        z = codes.signs(6)
        ratio, _ = codes.exhaustive(z[:, z.sum(axis=0) == 0], 2)
        self.assertEqual(ratio, F(2, 5))
        self.assertLess(ratio, codes.fraction(3, 2))

    def test_all_certificates(self):
        items = json.loads((general.HERE/"general.json").read_text())
        self.assertEqual([(c["n"], c["k"], F(c["hidden_ratio"])) for c in items], list(general.settings()))
        for c in items:
            self.assertEqual(general.verify(c), F(c["retained"]))
            if c["n"] <= 6:
                self.assertEqual(general.pulse_check(c), c["direct"])
        example = next(c for c in items if c["n"] == 6 and c["k"] == 2 and c["hidden_ratio"] == "0")
        self.assertEqual(general.verify(example), F(12, 35))
        self.assertRaises(ArithmeticError, general.verify, {**example, "retained": "2/5"})

    def test_hypergeometric(self):
        for n in range(2, 12):
            for d in range(1, n+1):
                for r in range(1, n):
                    via_sum = general.cell(n, d, r, F(0))
                    self.assertEqual(via_sum, scaling.term(n, d, r))
        for r, s in general.types(6):
            vector = [(1+s)/(2*r)]*r+[-(1-s)/(2*(6-r))]*(6-r)
            for d in range(1, 7):
                brute = sum(abs(sum(v)) for v in combinations(vector, d))/comb(6, d)
                self.assertEqual(brute, general.cell(6, d, r, s))

    def test_brackets(self):
        for n in (6, 7, 9, 10):
            k = (2, 4)
            upper = scaling.balanced_upper(n, k)
            certs = json.loads((general.HERE/"general.json").read_text())
            for c in certs:
                if c["n"] == n and c["k"] in k and c["hidden_ratio"] == "0":
                    self.assertLessEqual(scaling.balanced_lower(n, c["k"]), general.verify(c))
                    self.assertLessEqual(general.verify(c), upper[c["k"]])


class Cycles(unittest.TestCase):
    def test_projected_covariance(self):
        rng = np.random.default_rng(515)
        for d in (3, 4, 5):
            n, m = 5, cycle([.6]*d)
            paths = rng.normal(size=(8, n, d))
            delta = np.kron(np.eye(d), np.diff(np.eye(n), axis=0))
            c = delta@film_cov(m, n, centered=False)@delta.T
            w = np.linalg.inv(c)
            def energy(a):
                v = np.diff(a, axis=1).transpose(0, 2, 1).reshape(len(a), -1)
                return -.5*((v@w)*v).sum(axis=1)
            y = moments(paths)
            np.testing.assert_allclose(logweight(y, m)-logweight(y.flipped(), m),
                                       energy(paths)-energy(paths[:, ::-1]), atol=1e-10)
            tags = np.zeros(len(paths), dtype=int)
            out = cycles.evaluate(y, tags, m)
            np.testing.assert_allclose(out["hidden"], 0., atol=1e-11)
            np.testing.assert_allclose(out["full"], energy(paths)-energy(paths[:, ::-1]), atol=1e-10)

    def test_every_strict_witness(self):
        for d in (3, 4, 5):
            orders = cycles.orders(d)
            self.assertEqual(len(orders), factorial(d-1))
            m = cycle([.6]*d)
            for x, y in combinations(orders, 2):
                z = cycles.witness(cycles.skew(x), cycles.skew(y))
                self.assertTrue(np.all(z.sum(axis=0) == 0))
                films = moments(np.stack([z[:, x], z[:, y]]))
                scores = logweight(films, m)-logweight(films.flipped(), m)
                self.assertTrue(scores[0] > 0 > scores[1])

    def test_offsets_and_direction(self):
        z = np.random.default_rng(190).normal(size=(20, 10, 4))
        labels = np.arange(len(z)) % 6
        m = cycle([.6]*4)
        one = cycles.evaluate(moments(z), labels, m)
        two = cycles.evaluate(moments(z[:, ::-1]+[2., 4., -13., 7.]), labels, m)
        for key in one:
            np.testing.assert_allclose(one[key], -two[key], atol=1e-11)


class HiddenModule(unittest.TestCase):
    def test_rotating_filter_all_words(self):
        for n in range(1, 10):
            table = sensor.archive(n, "rotating")
            for word, (f, r, w, low, high) in table.items():
                hits = np.flatnonzero([int(c) for c in format(word, f"0{n+1}b")])
                self.assertLessEqual(high-low, 2)
                first, last = (hits[0], hits[-1]) if len(hits) else (-1, -1)
                a, b = trials.rotating_logs(n, first, last, np.count_nonzero(np.diff(hits) > 1))
                self.assertAlmostEqual(a, log(f/(2**n*w)))
                self.assertAlmostEqual(b, log(r/(2**n*w)))
            self.assertTrue(all(x == y for x, y, *_ in sensor.archive(n, "fixed").values()))

    def test_exact_convolution(self):
        x, y = {-3: 4, 1: 2, 5: 1}, {-5: 2, -2: 3, 0: 6}
        direct = sum(w*v*abs(a+b) for a, w in x.items() for b, v in y.items())
        self.assertEqual(sensor.absolute_sum(x, y), direct)
        case = sensor.sensor_case(1, "full")
        self.assertEqual(case["one_bit"]["4"]["accuracy"], .59375)
        self.assertAlmostEqual(sensor.sensor_case(12, "rotating")["one_bit"]["1"]["accuracy"],
                               .9608, delta=.0001)

    def test_gaussian_reference(self):
        rng = np.random.default_rng(4)
        for n in (3, 7):
            x, y = rng.normal(size=(2, 15, n))
            a, b = trials.gaussian_logs(x, y)
            c = np.eye(2*n)
            for i in range(n-1):
                c[i, n+i+1] = c[n+i+1, i] = trials.RHO
            def reference(x, y):
                z = np.hstack((x, y))
                return -.5*(np.linalg.slogdet(c)[1]+((z@(np.linalg.inv(c)-np.eye(2*n)))*z).sum(axis=1))
            np.testing.assert_allclose(a, reference(x, y), atol=1e-12)
            np.testing.assert_allclose(b, reference(x[:, ::-1], y[:, ::-1]), atol=1e-12)

    def test_decoder_is_symmetric(self):
        f, b = np.random.default_rng(66).normal(size=(2, 12, 8))
        x = trials.margins(f, b, (8,))
        p = [4, 3, 0, 2, 7, 6, 5, 1]
        np.testing.assert_allclose(x, trials.margins(f[:, p], b[:, p], (8,)), atol=1e-14)
        np.testing.assert_allclose(x, -trials.margins(b, f, (8,)))

    def test_converse_in_small_games(self):
        for sensor_name in ("full", "rotating"):
            for n in (1, 3, 5, 7):
                weights = binomial_weights(n)
                np.testing.assert_allclose(weights, [comb(n, i)*3**i/4**n for i in range(n+1)])
                exact = sensor.sensor_case(n, sensor_name, groups=(1, 2, 4))
                for power in (0, 1, 2):
                    z = (power*log(2)-n*trials.D)/(n*trials.VAR)**.5
                    bound = envelope(n, z, sensor_name == "rotating", weights)
                    v = exact["one_bit"][str(2**power)]["accuracy"]
                    self.assertTrue(bound["lower_accuracy"] <= v <= bound["upper_accuracy"])

    def test_matched_rates(self):
        self.assertAlmostEqual(-.5*log(1-trials.RHO**2), trials.D)
        self.assertAlmostEqual(trials.MOVE*trials.walk_rate(.9), trials.D)


if __name__ == "__main__":
    unittest.main()
