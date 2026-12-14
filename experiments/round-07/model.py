"""Fresh worlds and optical rides. No imported agent code."""
import numpy as np

L = np.array([i.bit_count() for i in range(32)])
SIZES = (3,6,6,3)

def subset(rng, allowed=None, sizes=SIZES):
    eligible = np.ones(32,bool) if allowed is None else allowed
    result = np.zeros(32,bool)
    for j, count in enumerate(sizes,1):
        result[rng.choice(np.flatnonzero((L==j)&eligible),count,replace=False)] = True
    return result

def pair(rng, family):
    common = subset(rng)
    def two(allowed=None,sizes=SIZES):
        a,b = subset(rng,allowed,sizes), subset(rng,allowed,sizes)
        while np.array_equal(a,b):
            b = subset(rng,allowed,sizes)
        return a,b
    if family=='F1':
        return [(s,s,s) for s in two()]
    if family=='F4':
        r = subset(rng)
        return [(common,m,r) for m in two(common,(1,3,3,1))]
    if family=='F4b':
        return [(common,common,r) for r in two()]
    raise ValueError(family)

def trials(rng, world, n):
    s,m,r=world
    u=rng.random(n)
    def patterns(p):
        return ((rng.random((len(p),5))<p[:,None]) @ np.array([16,8,4,2,1])).astype(int)
    v=patterns(u)
    k=1+s[v].astype(int)
    active=np.flatnonzero(m[v])
    while len(active):
        active=active[r[patterns(u[active])]]
        k[active]+=1
    return np.column_stack((v,k))

def photons(rng,kind,n=2000):
    # Rejection sampling from position, distance and inverse-square power.
    # Three quarters of peak power times the relative power is the acceptance probability.
    out=[]
    remaining=n
    while remaining>0:
        t=rng.random(int(1.3*remaining)+12)
        z=2*t-1
        y=t*t if kind=='P' else (1+z*np.sqrt(2-z*z))/2
        dist2=(y-.5)**2+.75
        kept=t[rng.random(len(t))<.75/dist2][:remaining]
        out.append(kept)
        remaining-=len(kept)
    return np.concatenate(out)
