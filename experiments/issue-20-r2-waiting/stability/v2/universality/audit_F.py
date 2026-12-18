#!/usr/bin/env python3
"""Kontrola pravidel F. Pracuje pouze se specifikací, bez výpočtu amplitud."""

import hashlib
from itertools import combinations
import json
from pathlib import Path


def check_group(m, index):
    name = f"F{index:02d}"
    assert set(m) == {"id", "d", "variants"}
    assert m["id"] == name and m["d"] == index + 1
    variants = m["variants"]
    assert len(variants) == 6
    degrees, centers, saturations, profiles, jumps = (set() for _ in range(5))
    for j, v in enumerate(variants):
        assert set(v) == {"id", "p", "a", "terms", "sat", "l"}
        assert v["id"] == f"{name}.{j}"
        p, a, sat, ell = (v[k] for k in ("p", "a", "sat", "l"))
        assert all(type(x) is int and x > 0 for x in (p, a, sat, ell))
        assert p > 2 and p % 2 == 0 and sat <= 16
        terms = v["terms"]
        assert len(terms) >= 1
        assert all(type(x) is int and x > 0 for term in terms for x in term)
        profile = tuple(sorted(p * k for k, weight in terms))
        assert len(set(profile)) == len(terms)
        degrees.add(p)
        centers.add(a)
        saturations.add(sat)
        profiles.add(profile)
        jumps.add((p * ell, sat))
    assert len(degrees) == len(centers) == len(saturations) == 6
    assert len(profiles) == len(jumps) == 6
    for v, w in combinations(variants, 2):
        if v["p"] * v["l"] == w["p"] * w["l"]:
            assert v["sat"] != w["sat"]
            print("Stejný exponent skoku, odlišná saturace", v["id"], w["id"])
    print(name, "OK")


def main():
    if not __debug__:
        raise RuntimeError("Audit vyžaduje zapnuté kontroly assert. Vynechte přepínač -O.")
    folder = Path(__file__).resolve().parents[1] / "spec" / "F"
    data = (folder / "spec.json").read_bytes()
    models = json.loads(data)["models"]
    assert len(models) == 10
    for index, model in enumerate(models, 1):
        check_group(model, index)
    print("spec.json SHA-256", hashlib.sha256(data).hexdigest())


if __name__ == "__main__":
    main()
