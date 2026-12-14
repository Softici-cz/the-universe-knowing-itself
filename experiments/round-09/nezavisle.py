"""Nezávislá kontrola hlavního testu. Spusťte python nezavisle.py v kolo-09."""
import csv
from fractions import Fraction
from math import comb, lcm, sqrt
import numpy as np

N, R, SEED = 256, 1_000_000, 9172026

def hranice(m):
    s = 0
    for j in range(m + 1):
        s += comb(m, j) * 2**(m-j)
        if 20*s > 3**m:
            return j-1

k = np.array([hranice(m) for m in range(N+1)])
assert k[0] == -1

def presne(a, b, c):
    # Kategorie J, M-J a N-M. Společný jmenovatel pro všechny členy.
    d = lcm(a.denominator, b.denominator, c.denominator)
    x, y, z = (int(d*p) for p in (a,b,c))
    s = sum(comb(N,m) * z**(N-m) *
            sum(comb(m,j)*x**j*y**(m-j) for j in range(t+1))
            for m,t in enumerate(k.tolist()))
    return Fraction(s, d**N)

def porovnej(n, pocet, q):
    delta = pocet/n-q
    print(n, pocet, pocet/n, 'rozdíl', delta, 'v SE', delta/sqrt(q*(1-q)/n))

with open('vystupy/osm-vysledku.csv') as f:
    data = list(csv.DictReader(f))
with open('vystupy/simulace.csv') as f:
    tab = {r['model']:r for r in csv.DictReader(f)}
assert len(data)==len({r['vzor'] for r in data})==8
rng = np.random.default_rng(SEED)
for model in ('P','H'):
    p = [Fraction(r[model]) for r in data]
    assert sum(p)==1
    skupiny = [0 if r['vzor'] in ('010','101') else
               2 if r['vzor'] in ('000','111') else 1 for r in data]
    abc = [sum(v for v,g in zip(p,skupiny) if g==i) for i in range(3)]
    q = float(presne(*abc))
    r = tab[model]
    print(model, *abc, q, 'odchylka teorie', q-float(r['teorie']))
    porovnej(int(r['replikace']), int(r['odmitnuti']), q)
    j,b,_ = rng.multinomial(N, list(map(float, abc)), size=R).T
    porovnej(R, np.count_nonzero(j<=k[j+b]), q)
