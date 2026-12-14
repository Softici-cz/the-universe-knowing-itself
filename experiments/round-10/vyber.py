"""Selekce, přenos a výběr podle délky. Kvadratura a řešení stacionární rovnice."""
from math import log,exp,sqrt,e
import numpy as np
from scipy.special import roots_legendre
from scipy.optimize import brentq
from scipy.integrate import quad
from spolecne import C,D,L,B,save

def close(x,y,tol=4e-11):
    assert abs(x-y)<tol,(x,y)
def func(y):return (1-y*y)**2/4
def lam(r):
    if r==1:return .25
    if r==0:return 2/15
    def eq(z):
        return (1-r)*quad(lambda y: func(y)/(z-r*func(y)),0,1,epsabs=1e-13,epsrel=1e-13)[0]-1
    # Pro zde testované hodnoty nejvýše 0,95 leží kořen uvnitř této závorky.
    return brentq(eq,r/4+1e-5,.25,xtol=1e-15)
def discrete():
    rows=[]
    for h in [0,.5,1.]:
        x=.5
        for n in range(61):
            y=2*x/(1+x)
            rows.append(dict(h=h,n=n,pred=x,po=y))
            x=(1-h)/2+h*y
        if h==.5:close(x,(1+sqrt(17))/8)
    save('dva-typy',rows)
def test():
    z,wt=roots_legendre(320)
    y=(1+z)/2
    wt=wt/2
    p=func(y)
    f=(1-y*y)/(2-y*y)
    time=1/((1-p)*C)
    special=1-1/C
    locked2=float(wt@(time*p*p))
    close(locked2,1-(1+2/15)/C)
    print('r*',special,'dva úspěchy',locked2,special**2,'podmíněně',locked2/special,special)
    print('vážený průměr f',wt@(time*f),'teorie',(B+1-L)/C)
    close(wt@(time*f),(B+1-L)/C)
    rows=[]
    limits=[]
    for r in [0,special,.5,.9,.95,1]:
        equilibrium=lam(r)
        density=np.ones_like(y)
        if r==special:
            close(equilibrium,special)
            assert np.max(abs((1-r)*equilibrium/(equilibrium-r*p)-time))<1e-10
        q=[]
        log_mass=0.
        for n in range(4097):
            v=float(wt@(density*p))
            q.append(v)
            if n in [0,1,2,4,8,16,32,64,128,256,512,1024,2048,4096]:
                close(wt@density,1.)
                rows.append(dict(r=r,n=n,prumer_y2=float(wt@(density*y**2)),
                                 nad_polovinou_rozsahu=float(wt@(density*(y>.5))),
                                 log_preziti=log_mass,q=v,limita=equilibrium))
                if r==1:
                    close(v,(2*n+1)*(2*n+2)/((4*n+3)*(4*n+5)))
                    close(wt@(density*y*y),1/(4*n+3))
            density=(1-r)+r*p*density/v
            log_mass+=log(v)
        if r<1:close(q[-1],equilibrium,1e-8)
        print('r',round(r,8),'q_limit',equilibrium,'q4096',q[-1])
        for n in [1,2,4,8,16,32,64,128,256,512,1024,2048]:
            ratio=exp(4*n*log(q[2*n]/q[n]))
            limits.append(dict(r=r,n=n,q_n=q[n],q_2n=q[2*n],diagnostika=ratio,cil=e if r==1 else 1))
            if n in (16,128,2048):print(n,ratio)
    save('selekce',rows)
    save('diagnostika',limits)
    return rows

if __name__=='__main__':
    discrete()
    test()
