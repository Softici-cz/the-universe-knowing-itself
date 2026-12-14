"""Nezávislá simulace větví z poznámky 13. Zvlášť porovnáváme rekurzi a kvadraturu."""
from pathlib import Path
from math import sqrt,log1p
import hashlib
import numpy as np
from scipy.integrate import quad
from prenos import seed,write

def dvalue(d):
    assert d>=3 and d%2==1
    v=1-log1p(sqrt(2))/sqrt(2)
    for j in range(3,d,2):
        v=1-j*v/(j-1)
    return v

def primal(k):
    # Přímá integrace přes rovnoměrné u. Substituce u=1-t^2 zjemní konec.
    def f(t):
        u=(1-t)*(1+t)
        v=t*sqrt(2-t*t)
        return 2*t*(4*u*u*v*v)**(k-1),u/(u+v)
    def integral(g):
        return quad(g,0,1,epsabs=1e-14,epsrel=5e-14)[0]
    den=integral(lambda t:f(t)[0])
    return den/4**(k-1),integral(lambda t:f(t)[0]*f(t)[1])/den

def simulate(rng):
    # Pro p=u²(1−u²) musí obě první hodnoty ležet pod u a aspoň jedna z dalších nad u.
    counts=np.zeros((4,4),dtype=np.int64)
    def survive(x):
        a,b,c,d=rng.random((4,x.size))
        return (a<x)&(b<x)&~((c<x)&(d<x))
    line=1/sqrt(2)
    for _ in range(20):
        u=rng.random(100_000)
        u=u[survive(u)]
        v=np.sqrt(1-u*u)
        a,b=np.minimum(u,v),np.maximum(u,v)
        w=np.where(rng.random(u.size)<b/(a+b),a,b)
        half=np.where(rng.random(u.size)<.5,a,b)
        change=(u<line)!=(w<line)
        control=(u<line)!=(half<line)
        # Ve světě A se čtení zachová beze změny.
        copied=u.copy()
        copy_change=(u<line)!=(copied<line)
        for i in range(4):
            counts[i]+=np.array([w.size,change.sum(),control.sum(),copy_change.sum()])
            if i==3:break
            ok=survive(w)
            w,change,control,copy_change=(x[ok] for x in (w,change,control,copy_change))
            # Další přelosování už první změnu neovlivní. Zachováme původní p.
            v=np.sqrt(1-w*w)
            a,b=np.minimum(w,v),np.maximum(w,v)
            w=np.where(rng.random(w.size)<b/(a+b),a,b)
    return counts

if __name__=='__main__':
    Path('vystupy').mkdir(exist_ok=True)
    assert hashlib.sha256(Path('plan/most.md').read_bytes()).hexdigest()==Path('plan/most.sha256').read_text().split()[0]
    counts=simulate(np.random.default_rng(np.random.SeedSequence(seed()).spawn(8)[7]))
    rows=[]
    for k in range(2,8):
        d=4*k-1
        target=dvalue(d)
        tail,result=primal(k)
        assert abs(target-result)<1e-11
        row=dict(k=k,d=d,teorie=target,integrace=result,preziti=tail,
                 vybrano='',zmena='',simulace='',se='',odchylka_v_se='',pul_pul='',kopie='')
        if k<=5:
            n,x,h,c=map(int,counts[k-2])
            se=sqrt(target*(1-target)/n)
            z=(x/n-target)/se
            row.update(vybrano=n,zmena=x,simulace=x/n,se=se,odchylka_v_se=z,pul_pul=h/n,kopie=c)
            assert abs(z)<5 and c==0
        print(row)
        rows.append(row)
    write('most',rows)
