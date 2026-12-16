"""Prediction from the past alone, and a simple lossless correction code."""
import struct
from fractions import Fraction


def fit(past):
    """Closest fraction to the midpoint, with denominator at most 10^floor(k/2)."""
    k = len(past)
    return Fraction(2*int(past) + 1, 2 * 10**k).limit_denominator(10**(k//2))


def forecast(past, count, *, skip=0):
    """Freeze a single fit. Skip digits without consuming any further observations."""
    f = fit(past)
    q = f.denominator
    r = f.numerator * pow(10, len(past) + skip, q) % q
    out = bytearray()
    for _ in range(count):
        d, r = divmod(10*r, q)
        out.append(48 + d)
    return out.decode("ascii")


class Reader:
    """One-based clock and logarithmic history. Only observe() receives a digit."""

    def __init__(self, start=1, multiplier=6):
        self.multiplier = multiplier
        self.t = start
        self.past = bytearray()
        self.p, self.q = 0, 1

    def guess(self):
        k = self.multiplier * len(str(self.t))
        if len(self.past) < k:
            return 0
        # The previous fraction, shifted by one digit, often still fits. Its
        # denominator stays below the nondecreasing cap. Use it only strictly
        # inside the new interval, where it is provably the unique best fit.
        scale = 10**k
        word = self.past[-k:]
        r = scale*self.p - int(word)*self.q
        if not 0 < r < self.q:
            f = fit(word)
            self.p, self.q = f.numerator, f.denominator
            r = scale*self.p % self.q
        return 10*r // self.q

    def observe(self, digit):
        self.p = 10*self.p % self.q
        self.past.append(48 + digit)
        self.t += 1
        # Keep enough history for the next increase in the width of the clock.
        reserve = self.multiplier * (len(str(self.t)) + 1)
        del self.past[:-reserve]


def errors(data, start=1, multiplier=6):
    """Report one-based positions and corrections."""
    reader = Reader(start, multiplier)
    for char in data:
        guess = reader.guess()
        actual = int(char)
        if actual != guess:
            yield reader.t, actual
        reader.observe(actual)


# Format PD01 covers up to 2^32 - 1 digits. Corrections are byte-aligned.
HEADER = struct.Struct(">4sII")


def width(n):
    return ((n-1).bit_length() + 4 + 7) // 8


def encode(data):
    if data and not (data.isascii() and data.isdigit()):
        raise ValueError("Expected decimal digits")
    n = len(data)
    size = width(n)
    payload = b"".join((16*(t-1)+d).to_bytes(size, "big") for t, d in errors(data))
    return HEADER.pack(b"PD01", n, len(payload)//size) + payload


def decode(blob):
    """Reconstruct using the clock, previously decoded digits and corrections."""
    magic, n, count = HEADER.unpack_from(blob)
    size = width(n)
    if magic != b"PD01" or len(blob) != HEADER.size + size*count:
        raise ValueError("Invalid correction header or length")
    reader = Reader()
    result = bytearray()

    def fill(stop):
        while len(result) < stop:
            guess = reader.guess()
            reader.observe(guess)
            result.append(48 + guess)

    for offset in range(HEADER.size, len(blob), size):
        pos, digit = divmod(int.from_bytes(blob[offset:offset+size], "big"), 16)
        if not len(result) <= pos < n or digit > 9:
            raise ValueError("Invalid correction")
        fill(pos)
        reader.observe(digit)
        result.append(48 + digit)
    fill(n)
    return result.decode("ascii")
