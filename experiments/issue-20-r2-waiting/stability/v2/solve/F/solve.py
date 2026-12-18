"""Kritické amplitudy rodiny F. Intervalové vyčíslení řady pomocí digammy."""
import csv
import json
from fractions import Fraction
from math import comb, factorial, prod
from pathlib import Path

from flint import acb, acb_poly, arb, ctx, fmpz_poly

HERE = Path(__file__).resolve().parent
SPEC = HERE.parents[1] / "spec" / "F" / "spec.json"
LEVELS = ((800, 1280), (850, 1920), (900, 2560))  # desetinná přesnost, minimální dK
DIGITS = 330


def check_model(model):
    """Ověříme předpoklady limitní redukce a spočteme meze pro každý los."""
    d = model["d"]
    rows = model["variants"]
    assert d >= 2 and len(rows) == 6
    for field in ("a", "p", "sat"):
        assert len({v[field] for v in rows}) == 6
    checks = {}
    for j, v in enumerate(rows):
        name = v["id"]
        assert name == f"{model['id']}.{j}"
        p, a, l, sat = (v[x] for x in ("p", "a", "l", "sat"))
        assert all(type(x) is int for x in (p, a, l, sat))
        assert p > 2 and p % 2 == 0 and a > 0 and l > 0 and 0 < sat <= 16
        profile = v["terms"]
        assert profile and len({k for k, _ in profile}) == len(profile)
        assert all(type(k) is type(b) is int and min(k, b) > 0 for k, b in profile)
        q = min(p * k for k, _ in profile)
        C = sum(Fraction(b, a * (1 + p*k)) for k, b in profile)
        assert q > 0 and C > 0
        checks[name] = dict(id=name, d=d, a=a, p=p, sat=sat, l=l,
                            terms=json.dumps(profile, separators=(",", ":")),
                            q=q, C=str(C), pl=p*l, c=str(Fraction(sat, 16)))
    return checks


def prefix(d, K):
    # Po substituci y=1+z je každý integrál elementární.
    weights = [d * (-1)**(d-1-j) * comb(d-1, j) for j in range(d)]
    log2 = arb.const_log2()

    def moment(s):
        val = arb(0)
        for j, coeff in enumerate(weights):
            e = j + 1 - s
            val += coeff * (log2 if e == 0 else (arb((1, e)) - 1) / e)
        assert 0 < val < 1
        return val

    total = arb(0)
    B = moment(1)
    for k in range(K):
        u, v = (B if k == 0 else moment(d*k+1)), moment(d*k+d)
        assert u > v
        total += u / (1 - u) - v / (1 - v)
    return B, total


def tail(d, K):
    # Prodloužení integračního oboru na [0, nekonečno) dává d! / P(s)
    # až po složení s transformací b -> b/(1-b).
    fact = factorial(d)
    m = d*K + 1
    assert m > d and 2*fact < prod(m-j for j in range(1, d+1))
    poly = prod(fmpz_poly([-j, 1]) for j in range(1, d+1)) - fact
    dp = poly.derivative()
    assert poly.gcd(dp) == 1
    roots = poly.complex_roots()
    assert len(roots) == d
    p, derivative = acb_poly(poly), acb_poly(dp)
    result = acb(0)
    for i, (z, mult) in enumerate(roots):
        assert mult == 1 and p(z).contains(0) and not derivative(z).contains(0)
        assert not any(z.overlaps(w) for w, _ in roots[:i])
        x, y = K + (1 - z)/d, K + (d - z)/d
        assert x.real > 0 and y.real > 0
        result += fact / (d*derivative(z)) * (y.digamma() - x.digamma())
    assert result.imag.contains(0) and result.real > 0
    # Součet absolutních chyb přes všechny celočíselné exponenty od m.
    err = arb((8*d, d-m)) / (m-d)
    return result.real, err


def rounded(x):
    """Jednoznačné zaokrouhlení celého intervalu na 330 platných číslic."""
    assert arb("0.1") < x < 100
    before = 0 if x < 1 else 1 if x < 10 else 2
    assert before == 0 or x >= 10**(before-1)
    places = DIGITS - before
    scaled = x * 10**places
    half = arb((1, -1))
    n = (scaled + half).floor().unique_fmpz()
    assert n is not None and abs(scaled - n) < half
    s = str(n)
    assert len(s) == DIGITS
    return (s[:before] or "0") + "." + s[before:]


def upper(x):
    """Desetinná horní mez bez zaokrouhlení dolů."""
    m, r, e = x.mid_rad_10exp(6)
    return f"{m+r}e{e}"


def save_csv(name, rows):
    with (HERE/name).open("w", encoding="utf-8", newline="") as out:
        writer = csv.DictWriter(out, fieldnames=rows[0].keys(), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main():
    if not __debug__:
        raise RuntimeError("Je nutno zapnout kontroly assert.")
    spec = json.loads(SPEC.read_text(encoding="utf-8"))
    models = spec["models"]
    assert [(m["id"], m["d"]) for m in models] == [(f"F{i:02}", i+1) for i in range(1,11)]
    checked = {m["id"]: check_model(m) for m in models}
    convergence, amplitudes, values = [], [], {}
    prior = {}
    for level, (dps, cutoff) in enumerate(LEVELS, 1):
        ctx.dps = dps
        for model in models:
            d = model["d"]
            K = (cutoff + d - 1) // d
            B, head = prefix(d, K)
            rational, err = tail(d, K)
            series = head + rational + arb(0, err.upper())
            pi = arb.pi()
            I = pi / (d * (pi/d).sin())
            h = arb(d-1) / d
            pairs = {}
            rows = checked[model["id"]]
            for name, row in rows.items():
                prefactor = 2*I / (arb(row["a"]).root(d) * (1-B))
                AD, AS = prefactor*h, prefactor*(h+series)
                assert 0 < AD < AS
                pairs[name] = (AD, AS)
            for name, (AD, AS) in pairs.items():
                R = AD / AS
                assert 0 < R < 1
                triple = (AD, AS, R)
                strings = tuple(rounded(x) for x in triple)
                if name in prior:
                    for current, previous in zip(triple, prior[name]):
                        assert current.overlaps(previous)
                        assert current.rad() < previous.rad()
                        assert rounded(current) == rounded(previous)
                prior[name] = triple
                convergence.append(dict(id=name, level=level, dps=dps, bits=ctx.prec,
                    K=K, m=d*K+1, head_rad_max=upper(head.rad()),
                    digamma_rad_max=upper(rational.rad()), tail_error_max=upper(err),
                    AD_rad_max=upper(AD.rad()), AS_rad_max=upper(AS.rad()),
                    R_rad_max=upper(R.rad()), R_ball=R.str(dps, more=True)))
                if level == len(LEVELS):
                    amplitudes.append(dict(**rows[name], A_D=strings[0], A_S=strings[1],
                        A_D_ball=AD.str(dps, more=True), A_S_ball=AS.str(dps, more=True)))
                    values[name] = strings[2]
    assert len(convergence) == 180 and len(amplitudes) == len(values) == 60
    save_csv("amplitudes.csv", amplitudes)
    save_csv("convergence.csv", convergence)
    (HERE/"values.json").write_text(json.dumps(values, indent=2) + "\n", encoding="utf-8")
    print("Ověřeno 60 variant při třech rozlišeních.")


if __name__ == "__main__":
    main()
