"""Finite exact comparison of inherited advice, cue removal, and recalibration.

Python 3.10+ standard library only. Run with python3 -B experiment.py.
All outputs are written next to this file.
"""
from collections import Counter
import csv
from fractions import Fraction as F
from itertools import combinations, product
from math import comb
from pathlib import Path

OUT = Path(__file__).resolve().parent
MASKS = range(32)
WORDS = range(1, 32)
V = (F(1, 4), F(1, 2), F(3, 4))
POLICIES = ("follow", "ignore", "calibrate")


def family(mask):
    return int(mask.bit_count() >= 3)


def label(x, mask):
    return (x & mask).bit_count() % 2


def group_by_evidence():
    # A cell is the set of laws with exactly the same three observed labels.
    # Record sizes for both possible cue orientations, omitting impossible labels.
    hist = Counter()
    table = {x: [label(x, w) for w in MASKS] for x in WORDS}
    families = [family(w) for w in MASKS]
    assert sum(families) == 16
    for row in table.values():
        assert row != families and row != [1 - f for f in families]
    for x, y, z in combinations(WORDS, 3):
        groups = [[0, 0] for _ in range(8)]
        for w in MASKS:
            sig = table[x][w] + 2 * table[y][w] + 4 * table[z][w]
            groups[sig][families[w]] += 1
        for sparse, dense in groups:
            if sparse + dense:
                assert sparse + dense in (4, 8)
                hist[sparse, dense] += 1
                hist[dense, sparse] += 1
    assert sum((a + b) * n for (a, b), n in hist.items()) == 64 * comb(31, 3)
    return hist


def learned_follow_rate(v):
    rate = sum(F(comb(5, i)) * v**i * (1 - v)**(5 - i) for i in range(3, 6))
    # Independently integrate the five-bit packet without binomial grouping.
    brute = F(0)
    for packet in product((False, True), repeat=5):
        prob = F(1)
        for flag in packet:
            prob *= v if flag else 1 - v
        if sum(packet) >= 3:
            brute += prob
    assert rate == brute
    return rate


def hit_mass(a, b, v, policy, trust):
    # a and b are the numbers of consistent laws matching or opposing the cue.
    # Law weights within a cell are v and 1-v, excluding shared normalizers.
    if not a + b:
        return F(0)
    follow = v if a else 1 - v
    reverse = 1 - v if b else v
    if policy == "follow":
        return follow
    if policy == "ignore":
        return (a * v + b * (1 - v)) / (a + b)
    assert policy == "calibrate"
    return trust * follow + (1 - trust) * reverse


def explicit(a, b, v, policy, trust):
    # Separate audit. Enumerate individual possible truths, uniform parent guesses,
    # first attempts and second attempts for each distinct evidence-cell type.
    candidates = tuple(range(a + b))
    weights = {i: (v if i < a else 1 - v) for i in candidates}

    def choose(pool, rule):
        preference = [i for i in pool if (i < a) == (rule == "follow")]
        chosen = pool if rule == "ignore" or not preference else preference
        return [(i, F(1, len(chosen))) for i in chosen]

    plans = (("follow", trust), ("reverse", 1-trust)) if policy == "calibrate" else ((policy, F(1)),)
    first, rescue = F(0), F(0)
    for truth, weight in weights.items():
        for rule, prob in plans:
            for guess, share in choose(candidates, rule):
                if guess == truth:
                    first += weight * share * prob
            for old, s1 in choose(candidates, "follow"):
                if old == truth:
                    continue
                rest = [i for i in candidates if i != old]
                for new, s2 in choose(rest, rule):
                    if new == truth:
                        rescue += weight * prob * s1 * s2
    return first, rescue


def evaluate(hist):
    total = 2 * 16 * comb(31, 3)
    rows = []
    summary = {}
    for v in V:
        trust = learned_follow_rate(v)
        denom = sum(n * (a*v + b*(1 - v)) for (a,b),n in hist.items())
        assert denom == total
        parent = sum(n * hit_mass(a, b, v, "follow", trust)
                     for (a,b),n in hist.items()) / total
        for pol in POLICIES:
            first, rescue = F(0), F(0)
            for (a, b), n in hist.items():
                direct = hit_mass(a, b, v, pol, trust)
                # The predecessor always follows the explicit cue if possible.
                a1, b1 = (a - 1, b) if a else (a, b - 1)
                extra = hit_mass(a1, b1, v, pol, trust)
                assert (direct, extra) == explicit(a, b, v, pol, trust)
                first += n * direct / total
                rescue += n * extra / total
            conditional = rescue / (1 - parent)
            both = parent + rescue
            assert 0 < first < 1 and 0 < conditional < 1 and 0 < both < 1
            if pol == "follow":
                assert first == parent
            summary[v, pol] = first, conditional, both
            vals = (parent, first, conditional, both)
            rows.append([str(v), pol, *(str(x) for x in vals),
                         *(f"{float(x)*100:.6f}" for x in vals)])
        if v == F(1, 2):
            assert len({summary[v, p] for p in POLICIES}) == 1
    return rows, summary


def controls():
    coordinates = (1, 2, 4, 8, 16)
    for truth in MASKS:
        observed = [label(x, truth) for x in coordinates]
        pool = [w for w in MASKS if [label(x, w) for x in coordinates] == observed]
        assert pool == [truth]
    for v in V:
        for pol in POLICIES:
            for a, b in ((1, 0), (0, 1)):
                d, r = explicit(a, b, v, pol, learned_follow_rate(v))
                assert d == a*v + b*(1-v) and r == 0


def save(name, top, rows):
    with (OUT/name).open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(top)
        writer.writerows(rows)


def main():
    controls()
    hist = group_by_evidence()
    rows, summary = evaluate(hist)
    save("evidence.csv", ["favoured", "other", "cells"],
         ((a,b,n) for (a,b),n in sorted(hist.items())))
    fields = ("predecessor", "standalone", "success_given_failure", "combined")
    save("scores.csv", ["validity", "policy", *fields, *(f + "_pct" for f in fields)], rows)
    print("All checks passed.")
    print("v    policy        standalone  after failure   combined")
    for (v, pol), scores in summary.items():
        print(str(v).ljust(5)+pol.ljust(12)+"".join(f"{float(x)*100:11.5f}%" for x in scores))


if __name__ == "__main__":
    main()
