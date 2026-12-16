"""Reproduce the measurements in note 25. Writes JSON to standard output."""
import hashlib
import json
from collections import Counter
from decimal import Decimal
from fractions import Fraction
from math import log2
from random import Random

from digits import digits, partial_sum
from monitor import run as monitor
from predictor import HEADER, decode, encode, errors, fit, forecast

N = 1_000_000


def digest(s):
    return hashlib.sha256(s.encode('ascii')).hexdigest()


def independent_prefix():
    """Factor a single common denominator, then divide one digit at a time."""
    partial = partial_sum(3)
    whole, r = divmod(partial.numerator, 7**16)
    if partial.denominator != 7**16 * 10**19682:
        raise ArithmeticError("Unexpected reduced denominator")
    # Decimal formats the exact integer without changing Python's int string limit.
    text = bytearray(format(Decimal(whole), '019682f'), 'ascii')
    for _ in range(N - len(text)):
        d, r = divmod(10*r, 7**16)
        text.append(48+d)
    return text.decode('ascii')


def blocks(x):
    word = '2357'
    while len(word)**2 + 4 < N:
        word = word * len(word) + '7532'
    # The last step fills the prefix before its trailing 7532.
    other = (word * (N//len(word)+1) + '7532')[:N]
    results = []
    for k in range(1, 6):
        first = [0] * 10**k
        code = 0
        for end, d in enumerate(x.encode('ascii'), 1):
            code = (code*10 + d-48) % len(first)
            if end >= k and not first[code]:
                first[code] = end
        missing = [str(i).zfill(k) for i, t in enumerate(first) if not t]
        end = None if missing else max(first)
        results.append(dict(length=k, x=len(first)-len(missing), missing=missing,
                            coverage=end, last=None if missing else str(first.index(end)).zfill(k),
                            comparison=len({other[i:i+k] for i in range(N-k+1)})))
    return dict(sha256=digest(x), first_100=x[:100], blocks=results,
                distinct_fours_first_100=[len({s[i:i+4] for i in range(97)}) for s in (x, other)])


def entropy(hist):
    total = sum(hist.values())
    return round(-sum(n/total * log2(n/total) for n in hist.values()), 9)


def by_base(x):
    # S_3 times 70^19682 is an integer. The omitted tail is below 70^-N.
    s = partial_sum(3)
    z, rest = divmod(s.numerator * 70**19682, s.denominator)
    if rest or 2*N >= 3**16-1:
        raise ArithmeticError("Invalid base-70 cutoff")
    hist = Counter({0: N-19682})
    for _ in range(19682):
        z, d = divmod(z, 70)
        hist[d] += 1
    return dict(decimal_zeros=x.count('0'), decimal_bits=entropy(Counter(x)),
                base70_zeros=hist[0], base70_bits=entropy(hist))


def trained_table(train, test):
    """Freeze a modal three-digit context table. Break ties toward zero."""
    counts = [[0]*10 for _ in range(1000)]
    context = int(train[:3])
    for c in train[3:]:
        counts[context][int(c)] += 1
        context = (10*context + int(c)) % 1000
    table = [row.index(max(row)) for row in counts]
    hits = 0
    for c in test:
        hits += table[context] == int(c)
        context = (10*context + int(c)) % 1000
    return hits


def frozen():
    train = digits(1, 20028)
    seed = train[-28:]
    guess = forecast(seed, N)
    test = digits(20029, N)
    shuffled = list(test)
    Random(37).shuffle(shuffled)
    if Counter(shuffled) != Counter(test):
        raise ArithmeticError("Permutation changed histogram")
    # The interval argument covers all positions before the new term.
    change = 3**16
    old = forecast(seed, 50, skip=change-20029)
    new = digits(change, 50)
    first = next(i for i, (a, b) in enumerate(zip(old, new)) if a != b)
    return dict(seed=seed, fraction=str(fit(seed)), test_sha256=digest(test),
                correct=sum(a == b for a, b in zip(guess, test)),
                shuffled=sum(a == b for a, b in zip(guess, shuffled)),
                trained_table=trained_table(train, test),
                first_error=change+first, expected_actual=[old[first], new[first]])


def coding(data):
    blob = encode(data)
    if decode(blob) != data:
        raise ArithmeticError("Round trip failed")
    return dict(errors_4d=sum(1 for _ in errors(data, multiplier=4)),
                errors_6d=HEADER.unpack_from(blob)[2], bytes_6d=len(blob),
                encoded_sha256=hashlib.sha256(blob).hexdigest())


def recovery():
    rows = []
    for j in (3, 4, 5):
        pos = 3**(j*j)
        word = digits(pos-100, 1200)
        misses = [t for t, _ in errors(word, pos-100) if t >= pos]
        rows.append(dict(start=pos, errors_in_1100=len(misses), first=misses[0], last=misses[-1]))
    return rows


def sectors():
    # Bound X between S_2 and S_2 + 10^-120. Both endpoints give the same bins.
    lo = partial_sum(2)
    hi = lo + Fraction(1, 10**120)
    def bins(f):
        return [14*t*f.numerator // f.denominator % 14 for t in range(34301)]
    fine = bins(lo)
    if bins(hi) != fine:
        raise ArithmeticError("A sector boundary is unresolved")
    coarse = [v//2 for v in fine]
    return dict(first_sector_change=next(t for t, v in enumerate(coarse) if v != t%7),
                first_half_change=next(t for t, v in enumerate(fine) if v%2),
                visits=[coarse[:17150].count(i) for i in range(7)],
                upper_first=sum(v%2 for v in fine[:17150]),
                upper_second=sum(v%2 for v in fine[17150:34300]))


def sweep():
    rows = {}
    for start in (1001, 20029, 50000001):
        word = digits(start-52, 1052)
        scores = []
        for k in range(2, 53, 2):
            pred = forecast(word[52-k:52], 1000)
            scores.append(sum(a == b for a, b in zip(pred, word[52:])))
        rows[str(start)] = dict(scores=scores, sample_sha256=digest(word))
    return rows


def run():
    x = digits(1, N)
    if independent_prefix() != x:
        raise ArithmeticError("Million-digit cross-check failed")
    return dict(issue7=blocks(x), marginal=by_base(x), frozen=frozen(), sweep=sweep(),
                coding_x=coding(x), coding_y=coding(digits(1, N, control=True)),
                boundaries=recovery(), monitor=monitor(x), observation=sectors(),
                distant={str(pos): digits(pos, 32) for pos in (10**12, 10**100)})


if __name__ == '__main__':
    print(json.dumps(run(), indent=2))
