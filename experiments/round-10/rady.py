"""Vztahy z délky a bitu. Integrační kontrola a limity bez podtečení."""
from math import exp,log1p,sqrt,pi,e,log
from scipy.integrate import quad
import numpy as np
from spolecne import C,D,L,save,dd,w,aa

def close(x,y,tol=2e-12):
    assert abs(x-y)<tol,(x,y)
def integral(g):
    return quad(g,0,1,epsabs=1e-14,epsrel=4e-14)[0]
def from_u(n):
    # Přímá integrace přes u. Odstraníme odmocninu u horního konce položením u=1-z².
    def g(z):
        u=(1-z)*(1+z)
        v=z*sqrt(2-z*z)
        return 2*z*(4*u*u*v*v)**n*u/(u+v)
    return integral(g)
def scaled(n,density2=False):
    # x=sqrt(2n)y. V oblasti x>12 je integrand shora omezen násobkem exp(-x²).
    lim=sqrt(2*n)
    def g(x):
        z=x*x/(2*n)
        if z>=1:return 0.
        return exp(2*n*log1p(-z))*(1-z)/(2-z)*(2*x/lim if density2 else 1)
    return quad(g,0,min(12.,lim),epsabs=1e-15,epsrel=5e-14)[0]/lim

def estimates(n,other):
    first=scaled(n,other)
    second=scaled(n+1,other)
    return (32*n*first**2,exp(-2*n*log(second/first)))
def series():
    # A_n = 4^n a_n lze vyčíslit i bez D_n z integrálu přes původní u.
    s0=s1=0.
    rows=[]
    for i in range(1,21):
        a=from_u(i)
        close(a,aa(i)*4**i)
        close(a,scaled(i))
        a/=4**i
        if i==1:
            d=7.5*a
            close(d,D)
            ll=(13-8*d)/15
        s0+=a
        s1+=i*a
        c=2-ll+s0-3*s1
        p=9-7*ll+3*s0-18*s1
        n=i+1
        ec=2*n/4**n
        ep=(12*n+2)/4**n
        assert -3e-14<=c-C<=ec+3e-14
        assert -3e-14<=p-pi<=ep+3e-14
        close(p,6*c-58/15+4*aa(1)-3*s0)
        rows.append(dict(clenu=i,an=a,odhad_C=c,odhad_pi=p,chyba_C=c-C,chyba_pi=p-pi,
                         mez_C=ec,mez_pi=ep))
        if i in (5,10,19):print(rows[-1])
    save('rady',rows)
def limits():
    rows=[]
    for n in (1,2,3,5,10,20,50,100,1000,10000,100000):
        p,v=estimates(n,False)
        pc,vc=estimates(n,True)
        rows.append(dict(n=n,pi=p,e=v,pi_hustota_2y=pc,e_hustota_2y=vc))
        if n in (1,5,10,100,1000,100000):print(rows[-1])
    save('limity',rows)
    close(p,pi,3e-5)
    close(v,e,4e-5)
    close(pc,0,3e-5)
    close(vc,e**2,3e-4)
def stat():
    xx=0
    z=0
    for k in range(1,65):
        mass=w(k-1)-w(k)
        hit=(aa(k-1)-aa(k)) if k>=2 else 0
        for h,weight in [(1,hit),(0,mass-hit)]:
            x=6*k-58/15+(7-3*k)*h
            xx+=(x-pi)**2*weight
            z+=(x-pi-7.5*((k>=2)-2/15))**2*weight
    print('Rozptyly',xx,z)
    for n in (5,10):
        q=aa(n+1)/aa(n)
        N=(2*n*1.96/.1)**2*(1-q)/(aa(n)*q)
        print('n',n,'odhad e',exp(-2*n*log(4*q)),'N přibližně',N)
    f=lambda y:(1-y*y)/(2-y*y)
    p=lambda y:(1-y*y)**2/4
    h=lambda y:y*y*(2-y*y)*(3/11-y*y)
    close(integral(lambda y:p(y)*f(y)*h(y)),0.)
    print('První pár podmíněně na K≥3 v alternativním Markovově modelu',
          integral(lambda y:p(y)**2*f(y)*(1+h(y)))/w(2))
    t=np.linspace(0,1,10001)
    assert np.min(1+h(t))>=0
    assert np.max((1+h(t))*(1+t/np.sqrt(2-t*t))/2)<=1+1e-12

if __name__=='__main__':
    series()
    limits()
    stat()
