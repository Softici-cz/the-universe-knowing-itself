"""Post hoc exact checks and oracle scores for F4. Run after evaluate.py."""
import csv
from fractions import Fraction as F
from math import comb
from pathlib import Path
import numpy as np
from evaluate import experiment_seed, OUT, save, model

def h(i):
    return int(i).bit_count()

def mass(v):
    return F(1,6*comb(5,h(v)))

def long_mass(v,R):
    return sum(F(1,11*comb(10,h(v)+h(j))) for j in np.flatnonzero(R))

def histogram(w,tab):
    return np.bincount([h(v) for v in np.flatnonzero(w[1]&tab.astype(bool))],minlength=6)

def law(w,tab,n):
    # Exact law of (tab[v],min(K,3)) given all rules.
    S,M,R=w
    out=[[F(0),F(0),F(0)] for _ in range(n)]
    for v in range(32):
        p=mass(v)
        q=long_mass(v,R) if M[v] else F(0)
        out[tab[v]][int(S[v])]+=p-q
        out[tab[v]][2]+=q
    assert sum(map(sum,out))==1
    return np.array(out,dtype=object)

def oracle(w,tab,n,X,Y):
    # Likelihood ratio with zero cells handled separately.
    a,b=[law(world,tab,n) for world in w]
    va=tab[X[...,0]]
    j=np.minimum(X[...,1],3)-1
    a,b=a[va,j],b[va,j]
    # Exact products including ties.
    pa,pb=a.prod(1),b.prod(1)
    assert np.all((pa>0)|(pb>0))
    sign=(pa>pb).astype(int)-(pb>pa).astype(int)
    return (1+float(sign@Y)/len(Y))/2

def main():
    seed=experiment_seed()
    # Replay the same worlds. Advance past calibration in the original order.
    rng=np.random.default_rng(np.random.SeedSequence(seed).spawn(8)[2])
    with (OUT/'F4.csv').open() as f:
        rows=list(csv.DictReader(f))
    answers=[]
    assert len(rows)==120
    for i,rec in enumerate(rows):
        assert int(rec['par'])==i
        worlds=model.pair(rng,'F4')
        a,b=worlds
        for w in worlds:
            assert np.array_equal(w[0],a[0]) and np.array_equal(w[2],a[2])
            assert histogram(w,np.ones(32,int)).tolist()==[0,1,3,3,1,0]
            vals=[long_mass(v,w[2]) for v in (1,3,7,15)]
            assert vals==[F(1,70),F(1,120),F(1,120),F(1,70)]
            model.trials(rng,w,200)
        order=rng.permutation(200)
        X=np.vstack([model.trials(rng,w,2900) for w in worlds]).reshape(200,29,2)[order]
        Y=np.where(order<100,1,-1)
        outcome=dict(par=i)
        for key in ['bez','s','pevne']:
            t=np.arange(32)>>4 if key=='pevne' else np.array(list(map(int,rec[key+'_tab'])))
            delta=histogram(a,t)-histogram(b,t)
            D=int(delta[1]+delta[4])
            E=int(delta[2]+delta[3])
            assert abs(D)<=2 and abs(E)<=6
            val=F(12*D+7*E,840)
            assert val==F(rec[key+'_delta'])
            assert (val==0)==(D==E==0)
            outcome[key+'_vrstvy']=' '.join(map(str,delta[1:5]))
            outcome[key+'_ztrata']=int(val==0)
            outcome[key+'_BA_pravidla']=oracle(worlds,t,2,X,Y)
        outcome['vzor_BA_pravidla']=oracle(worlds,np.arange(32),32,X,Y)
        answers.append(outcome)
    save(answers,'dodatek.csv')
    for key in answers[0]:
        if key.endswith('ztrata'):
            print(key,sum(r[key] for r in answers))
        if key.endswith('pravidla'):
            print(key,round(float(np.mean([r[key] for r in answers])),8))
    print('Resolved cases',[(r['par'],r['pevne_vrstvy']) for r,oldrow in zip(answers,rows)
                               if oldrow['pevne_dukaz']=='nerozhodnuto'])

if __name__=='__main__':
    main()
