"""Small independent checks and a full comparison with the published run."""
import json
import unittest
from fractions import Fraction
from itertools import product, takewhile
from math import gcd
from pathlib import Path
from random import Random

from digits import digits, layers
from experiment import run
from monitor import M, RISK_DENOMINATOR, ball, required
from predictor import Reader, decode, encode, fit, forecast


class Checks(unittest.TestCase):
    def test_normality_threshold(self):
        def difference(j):
            return 3**((j-1)**2) - 3**((j-2)**2)
        for j, grows in ((62, False), (63, True)):
            self.assertEqual(3**(9*(2*j-1)) > 7**(5*(2*j+1)), grows)
            self.assertEqual(difference(j+1)**9 > difference(j)**9 * 7**(5*(2*j+1)), grows)

    def test_jumps(self):
        # Independent term-by-term residues, including the termwise fractional
        # parts that cross an integer when added. Check inside each segment.
        for control in (False, True):
            for t in (100, 20001, 50_000_001, 10**12, 10**100):
                active = takewhile(lambda item: item[0] <= t, layers(control))
                f = sum(Fraction(pow(10, t-a, q), q) for a, q in active) % 1
                self.assertEqual(digits(t, 32, control=control), f"{int(10**32*f):032d}")
            for j in range(1, 6):
                a = 7**(j*j) if control else 3**(j*j)
                left = max(1, a-3)
                self.assertEqual(digits(left, 10, control=control),
                                 ''.join(digits(i, 1, control=control) for i in range(left, left+10)))
        self.assertEqual(digits(1, 0), '')
        with self.assertRaises(ValueError):
            digits(0, 1)

    def test_reconstruction_and_worst_case(self):
        for q in range(2, 101):
            if gcd(q, 10) != 1:
                continue
            for p in range(1, q):
                word = f"{10000*p//q:04d}"
                self.assertEqual(fit(word), Fraction(p, q))
                self.assertEqual((int(word)*q+9999)//10000, p)
        for d in (1, 4, 8, 14, 22):
            b = 10**d
            first, second = (b*b//q for q in (b-1, b-2))
            self.assertEqual(first//10, second//10)
            self.assertNotEqual(first, second)

    def test_cached_matches_fresh(self):
        rng = Random(87)
        streams = [''.join(str(rng.randrange(10)) for _ in range(1024)),
                   digits(1, 2000), digits(19620, 200), '0'*90+'9'*50]
        for mult, stream in product((4, 6), streams):
            reader = Reader(multiplier=mult)
            for i, c in enumerate(stream):
                k = mult * len(str(i+1))
                want = '0' if i < k else forecast(stream[i-k:i], 1)
                self.assertEqual(reader.guess(), int(want))
                reader.observe(int(c))
                self.assertLessEqual(len(reader.past), k+2*mult)

    def test_code(self):
        rng = Random(73)
        for n in (0, 1, 16, 17, 100, 4096, 4097):
            src = ''.join(str(rng.randrange(10)) for _ in range(n))
            self.assertEqual(decode(encode(src)), src)
        with self.assertRaises(ValueError):
            decode(encode('1234')[:-1])

    def test_monitor_budget(self):
        for h in range(3):
            w = required(h)
            budget = M * RISK_DENOMINATOR
            self.assertLessEqual(budget * ball(w, h), 10**w)
            self.assertGreater(budget * ball(w-1, h), 10**(w-1))

    def test_published_results(self):
        reference = Path(__file__).with_name('reference.json')
        self.assertEqual(run(), json.loads(reference.read_text(encoding='utf-8')))


if __name__ == '__main__':
    unittest.main()
