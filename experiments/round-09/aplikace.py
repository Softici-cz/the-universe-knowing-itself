"""Simulace z protokolu, rozšíření na sudé dimenze a citlivost na chybu čtení."""
from pathlib import Path
import math as m
import numpy as np
from scipy.integrate import quad
from prenos import critical, reject, seed, write
from over_D import LO, HI

def check(x,y,tol=2e-13):
    assert abs(x-y)<tol,(x,y)

def integral(f,b=1):
    return quad(f,0,b,epsabs=1e-14,epsrel=5e-14)[0]

def tabulka():
    # Podíl S v d-1 složkách z d. Po substituci x=cos(t) odpadne singularita d=2.
    v={2:1-1/r,3:1-a}
    rows=[]
    for d in range(2,33):
        if d>=4:
            v[d]=1-(d-2)/(d-3)*v[d-2]
        i=integral(lambda t:m.sin(t)**(d-2),m.pi/2)
        j=integral(lambda t:m.sin(t)**d/(1+m.sin(t)**2),m.pi/2)
        check(j/i,v[d])
        assert v.get(d-1,0)<v[d]<(d-1)/(2*d-1)
        rows.append(dict(d=d,rekurze=v[d],integrace=j/i,podil_prumeru=(d-1)/(2*d-1)))
    check(v[7],D)
    write('rodina-D',rows)

def mc(rng,d):
    sq=rng.standard_normal((N,d))**2
    z=sq[:,-1]
    y=sq[:,:-1].sum(axis=1)
    S=y/(y+z)
    noisy=y/(y+4*z)
    target=D if d==7 else 1-a
    summarize(f'D{d}',S/(1+S),target,True)
    summarize(f'D{d}_posledni_krat_2',noisy/(1+noisy),target,False)
    print('Poměr průměrů pro d',d,S.mean()/(1+S.mean()),'limit',(d-1)/(2*d-1))

def summarize(name,values,target,match):
    estimate=float(np.mean(values))
    se=float(np.std(values,ddof=1)/m.sqrt(N))
    z=(estimate-target)/se
    assert (abs(z)<5)==match
    row=dict(uloha=name,n=N,prumer=estimate,se=se,reference=target,z=z)
    print(row)
    rows.append(row)

def sklad(rng):
    R=(1+a)/3
    check(R,(28-8*D)/45)
    check(R,2*integral(lambda t:1/m.cos(t)**3,m.pi/4)/(3*r))
    x,y=rng.uniform(-1,1,size=(N,2)).T
    summarize('sklad_primy',np.hypot(x,y)/r,R,True)
    summarize('sklad_mrizka',(np.abs(x)+np.abs(y))/2,.5,True)
    check(integral(lambda t:m.sqrt(1+t*t)),(r+L)/2)
    check(6/r*integral(lambda t:t**6/m.sqrt(1+t*t)),D)
    check(integral(lambda t:1/m.sqrt(1+t*t)),L)
    check(integral(lambda t:1/(1+t*t)),m.pi/4)
    print('L',L,'R',R,'1/sqrt(2)',1/r,'pi/4',m.pi/4)

def chyby():
    # Pod H je korelace bez čtecí chyby 1-2p. Prostřední měření může být přesnější.
    # Pro sousední neshodu q a krajní z je P(J) = q - z/2, P(M)=q + z/2.
    c=critical(256)
    out=[]
    for outer,mid in [(.05,.05),(.06,.03),(.075,0),(.1,.05),(.15,.05),(.05,.1)]:
        q=(1-.8*(1-2*outer)*(1-2*mid))/2
        z=(1-.8*(1-2*outer)**2)/2
        out.append(dict(okraje=outer,stred=mid,q=q,z=z,zamitnuti=reject(256,q,z,c)))
    print('Různé chyby pod zdrojem H',out)
    write('ruzne-chyby',out)

if __name__=='__main__':
    Path('vystupy').mkdir(exist_ok=True)
    N=500_000
    r=m.sqrt(2)
    L=m.log1p(r)
    a=L/r
    D=float(HI)
    for x in [m.asinh(1),m.acosh(r),m.atanh(1/r)]:check(x,L)
    check(D,13/8-15*a/8)
    check(D,13/8-15*r*L/16)
    assert HI-LO<1/10**30
    rows=[]
    rr=list(map(np.random.default_rng,np.random.SeedSequence(seed()).spawn(6)[3:]))
    mc(rr[0],7)
    mc(rr[1],3)
    sklad(rr[2])
    write('monte-carlo-D',rows)
    tabulka()
    chyby()
