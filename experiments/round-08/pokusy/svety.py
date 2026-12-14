"""First two readings conditional on reaching the second block."""
import numpy as np
from math import sqrt, atanh

def param(rng, family):
    g = float(np.exp(rng.uniform(np.log(.45), np.log(3.8))))
    e = float(rng.uniform(.10,.40))
    switch = bool(rng.integers(2))
    rates = (.3,.7) if family=='slaba' else (0.,1.)
    return (g,e,*(rates[::-1] if switch else rates),family=='slozena')

def sample(rng,par,n=48):
    g,e,ra,rb,fold=par
    def main(r):
        # Given survival, U² ~ Beta(3/2, 2).
        u=np.sqrt(rng.beta(1.5,2.,n))
        v=np.sqrt(1-u*u)
        a,b=np.minimum(u,v),np.maximum(u,v)
        fresh=np.where(rng.random(n)<b/(a+b),a,b)
        w=np.where(rng.random(n)<r,fresh,u)
        z=np.column_stack([u,w])
        if fold:
            p=4*u*u*(1-u*u)
            z=np.column_stack([p,p])
        sensor=np.minimum(31,(32*z**g).astype(int))
        return np.where(rng.random((n,2))<e,rng.integers(0,32,(n,2)),sensor)
    return main(ra),main(rb)

def integral(x):
    return (x-x**3/3+x**5/5-atanh(x/sqrt(2))/sqrt(2))/4

def probs(par,t):
    g,e,ra,rb,fold=par
    h=(t/32)**(1/g)
    cdf=lambda x: (5*x**3-3*x**5)/2
    if fold:
        left=sqrt((1-sqrt(1-h))/2)
        right=sqrt((1+sqrt(1-h))/2)
        s=cdf(right)-cdf(left)
        d=0.
    else:
        s=1-cdf(h)
        x=abs(sqrt(1-h*h)-h)
        d=(integral(1)-integral(x))*7.5
    w=1-t/32
    noise=2*e*(1-e)*(s*(1-w)+w*(1-s))+2*e*e*w*(1-w)
    return tuple(noise+(1-e)**2*r*d for r in (ra,rb))
