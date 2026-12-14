"""Dodatečný test po oponentuře. Srovnává přenos s jedinou společnou příčinou."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import math
import numpy as np
from scipy.stats import binom
from prenos import write, seed

SIGNS = list(product((1,-1),repeat=4))

def flip(x,p):
    return p if x<0 else 1-p

def law(model,p,e):
    # Přímý součet přes všechny latentní řetězce (případ P) nebo jeden společný bit.
    dist={}
    for x in SIGNS:
        if model=='P':
            def mass(z):
                trans=math.prod(flip(u*v,p) for u,v in zip(z,z[1:]))
                return trans*math.prod(flip(u*v,t) for u,v,t in zip(x,z,e))/2
            dist[x]=sum(mass(z) for z in SIGNS)
        else:
            errors=(p,0,p,2*p*(1-p)) if model=='H2+' else (p,0,p,p)
            eta=[u+v-2*u*v for u,v in zip(errors,e)]
            dist[x]=sum(math.prod(flip(u*z,t) for u,t in zip(x,eta))/2 for z in (1,-1))
    assert sum(dist.values())==1
    return dist

def triple(dist):
    return {s:dist[s+(1,)]+dist[s+(-1,)] for s in product((1,-1),repeat=3)}

def joint(dist):
    def rho(i,j):
        return sum(x[i-1]*x[j-1]*w for x,w in dist.items())
    t=rho(1,2)*rho(3,4)
    u=rho(1,3)*rho(2,4)
    blank={j:F(0) for j in (-1,0,1)}
    for x,px in dist.items():
        for y,py in dist.items():
            a=x[0]*x[1]*y[2]*y[3]
            b=x[0]*x[2]*y[1]*y[3]
            blank[(a-b)//2]+=px*py
    assert 2*(blank[1]-blank[-1])==t-u
    assert blank[1]+blank[-1]==(1-rho(2,3)**2)/2
    return t,u,blank

def chance(n,pair):
    mass=pair[1]+pair[-1]
    if not mass:return 0.
    m=np.arange(n//2+1)
    # Při H počítáme dolní ocas počtu záporných znamének.
    c=binom.ppf(.05,m,.5).astype(int)
    c-=(binom.cdf(c,m,.5)>.05)
    assert np.all(binom.cdf(c,m,.5)<=.05)
    assert np.all(binom.cdf(c+1,m,.5)>.05)
    return float(binom.pmf(m,n//2,float(mass))@binom.cdf(c,m,float(pair[-1]/mass)))

if __name__=='__main__':
    Path('vystupy').mkdir(exist_ok=True)
    rng=np.random.default_rng(np.random.SeedSequence(seed()).spawn(7)[6])
    p=F(1,10)
    es=(F(1,20),)*4
    rows=[]
    for err in [es,(F(1,10),F(1,30),F(1,7),F(1,16))]:
        pd=law('P',p,err)
        for model in ['P','H2+','H2b']:
            dist=law(model,p,err)
            assert triple(dist)==triple(pd)
            t,u,b=joint(dist)
            if model=='P':
                assert u/t==(1-2*p)**2
                assert t-u==math.prod(1-2*x for x in err)*(1-2*p)**2*(1-(1-2*p)**2)
            else:
                assert t==u and b[1]==b[-1]
            print(model,'rovné chyby',err==es,'T',float(t-u),'poměr',float(u/t),'znaménka',b)
            for n in (128,256,512,1024,2048):
                prob=chance(n,b)
                if model!='P':assert prob<=.05+1e-12
                rows.append(dict(model=model,chyby=' '.join(map(str,err)),historie=n,
                                 rozdil=float(t-u),pomer=float(u/t),odmitnuti=prob))
            if err==es and model!='H2b':
                rep=50000
                sim=rng.multinomial(128,[float(b[i]) for i in (-1,1,0)],size=rep)
                test=binom.cdf(sim[:,0],sim[:,0]+sim[:,1],.5)<=.05
                print('N 256, teorie',chance(256,b),'simulace',test.mean())
    write('ctyri',rows)
    # Párový zásah do druhého stavu při stejných chybách a zachování zdroje.
    # H2 má stejné pozorované trojice, ale odpověď na zásah se liší.
    for x,a,b,n1,n2,n3 in product((1,-1),repeat=6):
        z=x*a
        P=(x*n1,z*n2,z*b*n3)
        H2=(z*a*n1,z*n2,z*b*n3)
        assert P==H2
        doP=(x*n1,-z*n2,-z*b*n3)
        doH2=(z*a*n1,-z*n2,z*b*n3)
        assert P[2]==-doP[2] and H2[2]==doH2[2]
    print('64 kombinací s obrácením skutečného druhého stavu ověřeno.')
