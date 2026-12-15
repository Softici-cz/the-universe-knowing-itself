"""Check the cost of verifying an untrusted address. Run after tree.py."""
import csv
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from pathlib import Path
from itertools import combinations

base = Path(__file__).resolve().parent
with (base/'frontiers.csv').open(encoding='utf-8') as f:
    rows = [(p, int(e), int(o)) for p, e, o in list(csv.reader(f))[1:] if int(e)+int(o)]
assert sum(e+o for p,e,o in rows)==512
assert all(bool(e)^bool(o) for p,e,o in rows)

# Enumerate the histories matched by every partial record.
def record(bits, indexes):
    return ''.join(x if i in indexes else '?' for i,x in enumerate(bits))

subsets = [s for n in range(10) for s in combinations(range(9), n)]
E,O = Counter(),Counter()
for p,e,o in rows:
    for s in subsets:
        key=record(p,s)
        E[key]+=e
        O[key]+=o

def inspect(bits,group):
    # A bad recommendation cannot force a wrong conclusion.
    triple = bits[group*3:group*3+3]
    if '1' in triple:
        return triple.count('1')%2,3
    return bits.count('1')%2,9

costs=Counter()
for p,e,o in rows:
    sizes = [len(s) for s in subsets if not E[record(p,s)]*O[record(p,s)]]
    assert min(sizes)==(9 if '1' not in p else 3)
    for address in range(3):
        assert inspect(p,address)[0]==int(bool(o))
    guide = p.index('1')//3 if '1' in p else 0
    used = inspect(p,guide)[1]
    assert used==min(sizes)
    costs[used]+=e+o

@lru_cache(None)
def total_cost(s):
    if E[s]*O[s]==0:
        return 0
    return E[s]+O[s]+min(sum(total_cost(s[:i]+b+s[i+1:]) for b in '01')
                         for i,x in enumerate(s) if x=='?')

a=Fraction(total_cost('?'*9),512)
b=Fraction(sum(k*v for k,v in costs.items()),512)
assert (a,b)==(Fraction(1369,256),Fraction(249,64))
assert costs=={3:436,9:76}
print("Zero-error reads, optimal unaided",a,float(a),"helpful address",b,float(b))
print("All recommendations robust. Shortest verifiable records by assignment",costs)
