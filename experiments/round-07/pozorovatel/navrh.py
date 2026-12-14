"""First stop and conditional continuation."""
import numpy as np
from math import comb

_M = np.array([1/(6*comb(5,i.bit_count())) for i in range(32)])

def _model(A,B):
    c = np.array([np.bincount(3*d[:,0].astype(int)+np.minimum(d[:,1],3)-1,
                              minlength=96).reshape(32,3) for d in (A,B)])
    n = c.sum(2)
    s = c[:,:,0]
    t = c[:,:,2]
    common = not np.any((s>0) & ((n-s)[::-1]>0))
    p = (s+.005)/(n+.01)
    if common:
        p[:] = (s.sum(0)+.002)/(n.sum(0)+.004)
    else:
        p = np.where(n>0,p,np.where(n[::-1]>0,.16+.68*p[::-1],.45))
    # Model sparse continuation beyond K=2 by a mixture of two transition types.
    m = n-s
    rho = (t.sum()+1)/(m.sum()+2)
    if rho < .29:
        grid = np.array([.008,.07,.29,.56,.81])
        prior = np.array([.55,.11,.14,.15,.05])
        w = prior*grid**t[...,None]*(1-grid)**(m-t)[...,None]
        q = (w@grid)/w.sum(2)
    else:
        q = (t+8*rho)/(m+8)
    return _M[None,:,None]*np.stack((p,(1-p)*(1-q),(1-p)*q),2)

def _loss(P,T):
    x = T@P.reshape(32,6)
    y = P.sum(0).ravel()-x
    return sum(np.sqrt(np.maximum(0,z[:,:3]*z[:,3:])).sum(1) for z in (x,y))

def zvol(A,B):
    P = _model(A,B).transpose(1,0,2)
    # Try all likelihood ratio thresholds for each duration category.
    r = P[:,0]/P[:,1]
    T = np.vstack([np.argsort(np.argsort(v))[None,:]<np.arange(1,32)[:,None]
                   for v in r.T]).astype(int)
    a = T[_loss(P,T).argmin()]
    for _ in range(32):
        T = np.vstack((a, a ^ np.eye(32,dtype=int)))
        j = _loss(P,T).argmin()
        if j==0:
            break
        a = T[j]
    return a.copy()

def nauc(A,B,tabulka):
    P = _model(A,B)
    h = np.stack([P[:,np.asarray(tabulka)==b].sum(1) for b in (0,1)],1)
    return np.log((h[0]+1e-6)/(h[1]+1e-6))

def skore(stav,X):
    return stav[X[...,0].astype(int),np.minimum(X[...,1],3)-1].sum(1)
