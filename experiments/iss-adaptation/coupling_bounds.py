"""Exact integer checks of sharp role-cue bounds on stationary pulse cycles."""
import json
from collections import Counter
from fractions import Fraction


# Three frames contain a complete period. Both channels are periodic pulse trains.
BASE = ((0, 0), (1, 0), (0, 2))
NULL = ((0, 0),)*3


def transform(z, role, direction):
    if role:
        z = tuple((y, x) for x, y in z)
    return z[::-1] if direction else z


def phases(z):
    return [z[i:]+z[:i] for i in range(3)]


def forward(l, h, units):
    """Integer masses on 13 films. Total mass 6*units. 0 <= h <= l <= units."""
    if not 0 <= h <= l <= units or units <= 0:
        raise ValueError("Check grid")
    law = Counter({NULL: 6*(units-l)})
    for z in phases(BASE):
        law[z] += l+h
        law[transform(z, 1, 1)] += l-h
    return law


def cue(mode, r, units):
    """Integer rows for the two possible roles, each summing to 2*units."""
    if mode == "flip":
        return ((units+r, units-r), (units-r, units+r))
    if mode == "erase":
        return ((2*r, 0, 2*(units-r)), (0, 2*r, 2*(units-r)))
    raise ValueError(mode)


def credit(law, clue):
    """Enumerate both equally likely directions and roles. Maximize over decisions."""
    delta = Counter()
    total = sum(law.values())*sum(clue[0])*2
    for role, row in enumerate(clue):
        for z, w in law.items():
            f, b = transform(z, role, 0), transform(z, role, 1)
            for report, count in enumerate(row):
                delta[f, report] += w*count
                delta[b, report] -= w*count
    return Fraction(sum(abs(v) for v in delta.values()), 2*total)


def counterexample():
    """A clue about latent circulation, independent of time and role, shares film noise."""
    # The latent circulation is equally likely in both directions. The heights identify
    # channels. Knowing that circulation discloses playback by comparing it to the film.
    out = {}
    for reveal in (False, True):
        delta = Counter()
        for role in (0, 1):
            for latent in (0, 1):
                for z in phases(BASE):
                    for direction in (0, 1):
                        key = (transform(z, role, latent ^ direction), latent if reveal else None)
                        delta[key] += 1-2*direction
        out["assisted" if reveal else "hidden"] = .5+sum(map(abs, delta.values()))/48
    return {**out, "role_accuracy": .5, "time_from_clue_alone": .5}


def study(units=20):
    count, best, witness = 0, Fraction(-1), None
    for l in range(units+1):
        for h in range(l+1):
            law = forward(l, h, units)
            if credit(law, ((1, 0), (0, 1))) != Fraction(l, units):
                raise ArithmeticError("Labeled advantage")
            if credit(law, ((1,), (1,))) != Fraction(h, units):
                raise ArithmeticError("Hidden advantage")
            for r in range(units+1):
                lo = credit(law, cue("flip", r, units))
                hi = credit(law, cue("erase", r, units))
                if lo != Fraction(max(h*units, l*r), units*units):
                    raise ArithmeticError("Lower bound")
                if hi != Fraction(h*(units-r)+l*r, units*units):
                    raise ArithmeticError("Upper bound")
                spread = (hi-lo)/2
                if spread > best:
                    best = spread
                    witness = {"labeled": (1+l/units)/2, "hidden": (1+h/units)/2, "role": (1+r/units)/2,
                               "flip": float((1+lo)/2), "erase": float((1+hi)/2)}
                count += 1
    return {"grid_denominator": units, "exact_grid_cases": count, "max_spread": str(best),
            "witness": witness, "shared_latent_counterexample": counterexample()}


if __name__ == "__main__":
    print(json.dumps(study(), indent=2, allow_nan=False))
