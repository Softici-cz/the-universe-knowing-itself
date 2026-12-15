"""Exploratory design comparison on the exact depth-two distribution. Python 3.10+."""
from pathlib import Path
from functools import lru_cache
from collections import defaultdict
from itertools import combinations
import csv
here=Path(__file__).resolve().parent
with (here/'frontiers.csv').open(encoding='utf-8') as src:
    weights={row[0]:tuple(map(int,row[1:])) for row in list(csv.reader(src))[1:]}
assert len(weights)==512 and sum(x+y for x,y in weights.values())==512

def fixed(addresses):
    seen=defaultdict(lambda:[0,0])
    for pattern,(even,odd) in weights.items():
        state=seen[tuple(pattern[i] for i in addresses)]
        state[0]+=even
        state[1]+=odd
    return sum(max(w) for w in seen.values())

def child(s,i,x):return s[:i]+x+s[i+1:]

@lru_cache(None)
def totals(s):
    if '?' not in s:return weights[s]
    i=s.index('?')
    a=totals(child(s,i,'0'))
    b=totals(child(s,i,'1'))
    return (a[0]+b[0],a[1]+b[1])

@lru_cache(None)
def optimum(s,remaining):
    # Return unnormalised mass correctly classified over histories consistent with s.
    e,o=totals(s)
    if not remaining or e*o==0:return max(e,o)
    return max(sum(optimum(child(s,i,x),remaining-1) for x in '01')
               for i,ch in enumerate(s) if ch=='?')

with (here/'panels.csv').open('w',newline='',encoding='utf-8') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['reads','panels','worst_fixed_hits_512','best_fixed_hits_512','best_adaptive_hits_512','one_best_fixed_panel'])
    for k in range(10):
        choices={p:fixed(p) for p in combinations(range(9),k)}
        lo,hi=min(choices.values()),max(choices.values())
        dyn=optimum('?'*9,k)
        assert 256<=lo<=hi<=dyn<=512
        assert (k==9)==(dyn==512)
        if k<=2:assert dyn==256
        panel=''.join('ABCDEFGHI'[j] for j in max(choices,key=choices.get))
        w.writerow([k,len(choices),lo,hi,dyn,panel])
print("All 512 fixed panels and the optimal adaptive scores verified by recursion.")
