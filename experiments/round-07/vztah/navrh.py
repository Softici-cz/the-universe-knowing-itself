import numpy as np
from itertools import combinations
from math import comb

W = np.array([i.bit_count() for i in range(32)])
P = np.array([1/(6*comb(5,i)) for i in W])
GROUPS = [(np.flatnonzero(W==i),n) for i,n in enumerate([0,3,6,6,3,0])]

def _counts(a):
    v,k=a.T
    return np.array([np.bincount(v[m], minlength=32) for m in (k==1,k>=2,k>=3)])

def _support(h):
    s=(h[1]>0).astype(float)
    for g,n in GROUPS:
        u=g[(h[0,g]+h[1,g])==0]
        if len(u):
            s[u]=np.clip((n-s[g].sum())/len(u),0,1)
    return s

def _gate(h,s):
    # Average over admissible subsets, allowing two plausible gate sizes.
    out=np.zeros(32)
    for g,n in GROUPS:
        g=g[s[g]>0]
        if not len(g): continue
        yes=g[h[2,g]>0]
        rest=np.setdiff1d(g,yes)
        out[yes]=1
        sizes=[1] if n==3 else [2,3]
        probs=[]
        sets=[]
        for m in sizes:
            if not len(yes)<=m<=len(g): continue
            for subset in combinations(rest,m-len(yes)):
                ids=list(subset)
                probs.append(.56**int(h[1,ids].sum())/comb(len(g),m))
                sets.append(ids)
        for ids,p in zip(sets,probs):
            out[ids]+=p/sum(probs)
    return out

def _model(A,B):
    a,b=_counts(A),_counts(B)
    x,y=_support(a),_support(b)
    if not np.any((a[0]*b[1]+a[1]*b[0])>0):
        x=y=_support(a+b)
    if (a[2].sum()+b[2].sum()) < 50:
        r,t=_gate(a,x),_gate(b,y)
    else:
        r=t=np.ones(32)
    # Conditional continuation probability from the beta posterior of the reference.
    def joint(s,r):
        q=np.array([sum(s[g].sum()/comb(10,i+j)/11 for j,(g,_) in enumerate(GROUPS)) for i in W])
        z=q*s*r
        return np.stack((P*(1-s),P*s-z,z),axis=1)
    return joint(x,r),joint(y,t)

def zvol(A,B):
    a,b=_model(A,B)
    d=a-b
    # Candidate cuts in posterior contrast for each duration category.
    masks=[]
    for j in range(3):
        v=d[:,j]/(a[:,j]+b[:,j]+1e-14)
        masks.extend(v[None,:]>np.unique(v)[:,None])
    masks=np.asarray(masks,dtype=int)
    def split(h):
        m=masks@h
        return np.maximum(np.stack((m,h.sum(0)-m),axis=1),0)
    score=((np.sqrt(split(a))-np.sqrt(split(b)))**2).sum((1,2))
    return masks[score.argmax()].copy()

def nauc(A,B,tabulka):
    a,b=_model(A,B)
    mat=np.stack((1-np.asarray(tabulka),np.asarray(tabulka)))
    return np.log((mat@a+0.00015)/(mat@b+0.00015))

def skore(stav,X):
    return stav[X[:,:,0],np.minimum(3,X[:,:,1])-1].sum(axis=1)
