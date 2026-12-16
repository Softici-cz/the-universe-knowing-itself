"""A forecast check for 20,000 fixed trials. No third-party dependencies."""
from math import comb
from random import Random

from predictor import forecast

STRIDE = 50
K = 28
M = 20_000
RISK_DENOMINATOR = 10**6
P = 0.01


def ball(w, h):
    """Number of decimal words within h substitutions of one w-digit word."""
    return sum(comb(w, i)*9**i for i in range(h+1))


def required(h):
    w = h
    while M * ball(w, h) * RISK_DENOMINATOR > 10**w:
        w += 1
    return w


def count_hits(data, widths):
    hits = [0] * len(widths)
    if len(data) != M*STRIDE or K + max(widths) > STRIDE:
        raise ValueError("Trial layout does not fit the data")
    for pos in range(0, len(data), STRIDE):
        guess = forecast(data[pos:pos+K], max(widths))
        target = data[pos+K:pos+K+max(widths)]
        for h, w in enumerate(widths):
            hits[h] += sum(a != b for a, b in zip(guess[:w], target[:w])) <= h
    return hits


def run(x):
    widths = [required(h) for h in range(3)]
    noise = Random(107)
    noisy = "".join(str((int(c) + noise.randrange(1, 10)) % 10)
                    if noise.random() < P else c for c in x)
    control = Random(20261216)
    uniform = "".join(str(control.randrange(10)) for _ in x)
    columns = {name: count_hits(data, widths) for name, data in
               [('clean', x), ('noisy', noisy), ('seeded', uniform)]}
    rows = []
    for h, w in enumerate(widths):
        # A sufficient route to success on windows inside one rational segment.
        lower = (1-P)**K * sum(comb(w, i)*P**i*(1-P)**(w-i) for i in range(h+1))
        rows.append(dict(h=h, w=w, trials=M, iid_bound=M*ball(w, h)/10**w,
                         clean_seed_lower=round(lower, 8),
                         **{name: hits[h] for name, hits in columns.items()}))
    return rows
