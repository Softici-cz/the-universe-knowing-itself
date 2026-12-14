"""Kolo 09 · symetrie tří záznamů, přesná síla a simulace."""
from pathlib import Path
import math,csv,hashlib
from itertools import product
from fractions import Fraction as F
import numpy as np
from scipy.stats import binom

def seed():
    for line in Path('plan/pred-testem.sha256').read_text().splitlines():
        checksum,path=line.split('  ')
        assert hashlib.sha256(Path(path).read_bytes()).hexdigest()==checksum
    return int(Path('test/seed.txt').read_text(),16)

def write(name,rows):
    with open('vystupy/'+name+'.csv','w',encoding='utf-8',newline='') as f:
        out=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
        out.writeheader()
        out.writerows(rows)

def critical(N):
    m=np.arange(N+1)
    c=binom.ppf(.05,m,1/3).astype(int)
    c-=(binom.cdf(c,m,1/3)>.05)
    assert np.all(binom.cdf(c,m,1/3)<=.05)
    assert np.all(binom.cdf(c+1,m,1/3)>.05)
    return c

def reject(N,adj,far,crit):
    mass=adj+far/2
    if mass==0:return 0.
    theta=max(0.,1-far/mass)
    m=np.arange(N+1)
    return float(binom.pmf(m,N,mass) @ binom.cdf(crit,m,theta))

def rate(N,p,e):
    c=critical(N)
    q=(1-(1-2*p)*(1-2*e)**2)/2
    z=(1-(1-2*p)**2*(1-2*e)**2)/2
    assert reject(N,q,q,c)<=.05+1e-12
    return dict(N=N,p=p,e=e,q=q,z=z,H=reject(N,q,q,c),P=reject(N,q,z,c),H2=reject(N,q,z,c))

def verify_joint():
    def prob(bits,p):
        return math.prod(p if b else 1-p for b in bits)
    p,e=F(1,10),F(1,20)
    outcomes=list(product(range(2),repeat=3))
    def dist(mode):
        table={out:F(0) for out in outcomes}
        for z,u,v in outcomes:
            if mode=='P':w=(z,z^u,z^u^v)
            else:w=(z^u,z,z^v)
            for err in outcomes:
                out=tuple(z^q for z,q in zip(w,err))
                table[out]+=prob([u,v],p)*prob(err,e)/2
        return table
    a,b=dist('P'),dist('H2')
    assert a==b and sum(a.values())==1
    assert a=={key[::-1]:val for key,val in a.items()}
    y=(1-2*p)*(1-2*e)**2
    def h_prob(key):
        return (1+3*y)/8 if len(set(key))==1 else (1-y)/8
    for i in [0,1]:
        for pair in product(range(2),repeat=2):
            assert sum(a[k] for k in a if k[i:i+2]==pair)==sum(h_prob(k) for k in a if k[i:i+2]==pair)
    write('osm-vysledku',[dict(vzor=''.join(map(str,k)),P=str(a[k]),H=str(h_prob(k)),H2=str(b[k])) for k in a])

def simulate(rng,mode,N=256,p=.10,e=.05,trials=50000):
    c=critical(N)
    exceed=0
    def bits(p):return rng.random((500,N))<p
    for _ in range(trials//500):
        hidden=bits(.5)
        if mode=='P':
            a=hidden
            b=a^bits(p)
            h=b^bits(p)
        elif mode=='H':
            j=(1-math.sqrt(1-2*p))/2
            a,b,h=(hidden^bits(j) for _ in range(3))
        elif mode=='H2':a,b,h=hidden^bits(p),hidden,hidden^bits(p)
        else:raise ValueError(mode)
        a,b,h=a^bits(e),b^bits(e),h^bits(e)
        m=((a!=b)|(b!=h)).sum(1)
        hits=((a==h)&(b!=h)).sum(1)
        exceed+=int(np.sum(hits<=c[m]))
    r=rate(N,p,e)[mode]
    return dict(model=mode,replikace=trials,odmitnuti=exceed,simulace=exceed/trials,teorie=r,se=math.sqrt(r*(1-r)/trials))

if __name__=='__main__':
    Path('vystupy').mkdir(exist_ok=True)
    s=seed()
    verify_joint()
    vals=[rate(n,p,e) for n,p,e in product([32,64,128,256,512,1024,2048],[0,.01,.05,.1,.2,.3,.5],[0,.05,.15,.25,.5])]
    write('sila',vals)
    print(rate(256,.1,.05))
    sim=[simulate(np.random.default_rng(r),m) for r,m in zip(np.random.SeedSequence(s).spawn(3),['P','H','H2'])]
    write('simulace',sim)
    print(sim)
    for n in (32,64,128,256,512,1024,2048):
        print('N',n,round(rate(n,.1,.05)['P'],5))
