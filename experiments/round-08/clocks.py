"""Exhaust all 24 possibilities in Two Universes."""
from itertools import combinations
from functools import lru_cache
from collections import Counter
import json
from pathlib import Path

n=12
a,b={0,1,4,6},{0,1,3,7}
# 0..11 is A, 12..23 is B. The residue mod 12 is the phase.
all_states=tuple(range(24))

def lamp(h,k):
    return int((h+k)%n in (a if h<n else b))

def pattern(h,positions):
    return ''.join(str(lamp(h,k)) for k in positions)

def hist(positions,world):
    return Counter(pattern(h,positions) for h in all_states if h//n==world)

def certain(positions):
    return not (hist(positions,0).keys() & hist(positions,1).keys())

def solved(states):
    return not states or states[0]//12==states[-1]//12

def select(states,k,val):
    return tuple(h for h in states if lamp(h,k)==val)

@lru_cache(None)
def adaptive(states,first=0):
    # Minimise worst-case cost under increasing times in a single period.
    if solved(states):
        return 0,None
    best=(99,None)
    for k in range(first,n):
        off,on=[select(states,k,v) for v in (0,1)]
        if not off or not on:
            continue
        d=1+max(adaptive(off,k+1)[0],adaptive(on,k+1)[0])
        if d<best[0]:
            best=(d,k)
    return best

@lru_cache(None)
def free(states):
    # Waiting another period lets us query in any order.
    if solved(states):
        return 0
    return 1+min(max(free(x),free(y)) for k in range(n)
                 for x,y in [(select(states,k,0),select(states,k,1))] if x and y)

def path(h):
    left=all_states
    out=[]
    k=-1
    while not solved(left):
        _,k=adaptive(left,k+1)
        v=lamp(h,k)
        out.append([k,v])
        left=select(left,k,v)
    assert h in left and left[0]//12==h//12
    return out

def main():
    Path("vystupy").mkdir(exist_ok=True)
    for k in range(12):
        assert hist([0,k],0)==hist([0,k],1)
    assert hist([0,1,4],0)['111']==1 and hist([0,1,4],1)['111']==0
    cons=next(k for k in range(1,13) if certain(range(k)))
    fixed=[]
    for k in range(1,13):
        fixed=[u for u in combinations(range(n),k) if certain(u)]
        if fixed:break
    paths=[path(h) for h in all_states]
    assert (cons,len(fixed[0]),adaptive(all_states)[0],free(all_states))==(8,6,5,5)
    assert max(map(len,paths))==5 and fixed[0]==(0,1,2,3,6,7)
    obj=dict(A=sorted(a),B=sorted(b),dvojice_11=[hist([0,k],0)['11'] for k in range(n)],
             trojice_014=[dict(sorted(hist([0,1,4],j).items())) for j in (0,1)],
             po_sobe=cons,pevny_plan=fixed[0],pocet_minimalnich_planu=len(fixed),
             adaptivni=adaptive(all_states)[0],libovolne_poradi=free(all_states),
             cesty=paths)
    Path('vystupy/cykly.json').write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
    print({k:v for k,v in obj.items() if k!='cesty'},Counter(map(len,paths)))

if __name__=='__main__':
    main()
