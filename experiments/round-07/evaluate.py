"""Round 07 held-out evaluation. Run from this directory."""
from fractions import Fraction
from math import comb
from pathlib import Path
import csv, json
import numpy as np
from scipy.integrate import quad
from scipy.stats import binom

def experiment_seed():
    return 0xe36c562a29ddcdab8de6702c9801c8f8

if __name__=='__main__':
    seed=experiment_seed()

import model
from optika import navrh as opt
from pozorovatel import navrh as nohint
from vztah import navrh as hint
OUT=Path('vystupy')
REPS=10000

def save(rows,fn):
    with (OUT/fn).open('w',newline='',encoding='utf-8') as f:
        writer=csv.DictWriter(f, fieldnames=rows[0],lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)

def ci(sample,reps):
    return [round(float(x),10) for x in (sample.mean(),*np.quantile(reps,[.025,.975]))]

def rides(rng,boot):
    par=json.loads(Path('optika/par.json').read_text())
    N=2000
    rules=['okno','po625','kontrola','pulka962']
    thresholds=[841,759,1038,1038]
    for k in range(N+1):
        assert (opt.rozhodni(k,N,par)=='P')==(k>=841)
        assert (opt.kontrola_rozhodni(k,N,par)=='P')==(k>=1038)
    rows=[]
    for kind in 'PR':
        for i in range(2000):
            t=model.photons(rng,kind,N)
            a=int(opt.bit(t,par).sum())
            b=int((t>.625).sum())
            c=int(opt.kontrola_bit(t,par).sum())
            d=int((t<.5).sum())
            assert c+d==N
            pred=[opt.rozhodni(a,N,par),'P' if b>=759 else 'R',opt.kontrola_rozhodni(c,N,par),'P' if d<=962 else 'R']
            rows.append(dict(druh=kind,id=i,uvnitr=a,po_625=b,pred_pulkou=d,**dict(zip(rules,pred))))
    save(rows,'jizdy.csv')
    def prob(kind,lo,hi):
        def power(t):
            z=2*t-1
            y=t*t if kind=='P' else (1+z*np.sqrt(2-z*z))/2
            return 1/(1-y+y*y)
        return quad(power,lo,hi,epsabs=1e-13)[0]/quad(power,0,1,epsabs=1e-13)[0]
    correct=np.array([[int(row[r]==row['druh']) for row in rows] for r in rules]).reshape(4,2,2000)
    assert np.array_equal(correct[2],correct[3])
    ans={}
    for name,T,window,x in zip(rules,thresholds,[(.55,.95),(.625,1),(.5,1),(.5,1)],correct):
        p,r=[prob(c,*window) for c in 'PR']
        ba=(binom.sf(T-1,N,p)+binom.cdf(T-1,N,r))/2
        ans[name]=dict(spravne_PR=x.sum(1).tolist(),BA=float(x.mean()),p_PR=[float(p),float(r)],model_BA=float(ba))
    for j in (1,3):
        diff=correct[0]-correct[j]
        draws=np.zeros(REPS)
        for group in diff:
            counts=np.bincount(group+1,minlength=3)
            draws+=boot.multinomial(2000,counts/2000,size=REPS)@np.array([-1,0,1])
        ans['okno_minus_'+rules[j]]=dict(BA_ci=ci(diff,draws/4000),vyhry=int((diff>0).sum()),prohry=int((diff<0).sum()))
    return ans

def exact_info(pair,tab):
    # Within an F4 layer the pattern mass and continuation law are constant.
    # Equal selected counts are sufficient.
    a,b=pair
    assert np.array_equal(a[0],b[0]) and np.array_equal(a[2],b[2])
    def hist(m):
        return np.bincount(model.L[m & tab.astype(bool)],minlength=6).tolist()
    h,j=hist(a[1]),hist(b[1])
    if h==j:
        return 'shoda','0'
    r=np.bincount(model.L[a[2]],minlength=6).tolist()
    delta=sum(Fraction((h[u]-j[u])*r[v],11*comb(10,u+v)) for u in range(6) for v in range(6))
    return ('rozdil' if delta else 'nerozhodnuto'),str(delta)

def evaluate(agent,tab,cal,X,Y,cut):
    a,b=[d.copy() for d in cal]
    x=X.copy()
    if cut:
        for d in (a,b,x):
            d[...,1]=np.minimum(d[...,1],2)
    state=agent.nauc(a,b,tab.copy())
    x[...,0]=tab[x[...,0]]
    scores=np.asarray(agent.skore(state,x))
    assert scores.shape==(200,) and np.all(np.isfinite(scores))
    return float((1+np.sign(scores)@Y/200)/2)

def family_test(kind,n,rng,boot):
    rows=[]
    names=['bez','s']
    variants=['plne','zkracene','pevne']
    for i in range(n):
        worlds=model.pair(rng,kind)
        cal=[model.trials(rng,w,200) for w in worlds]
        order=rng.permutation(200)
        X=np.vstack([model.trials(rng,w,2900) for w in worlds]).reshape(200,29,2)[order]
        Y=np.where(order<100,1,-1)
        row=dict(par=i)
        fixed=np.arange(32)>>4
        for name,agent in zip(names,[nohint,hint]):
            tab=np.asarray(agent.zvol(*(d.copy() for d in cal)))
            assert tab.shape==(32,) and np.isin(tab,[0,1]).all()
            row[name+'_tab']=''.join(map(str,tab))
            for variant in variants:
                row[name+'_'+variant]=evaluate(agent,fixed if variant=='pevne' else tab,cal,X,Y,variant=='zkracene')
            if kind=='F4':
                row[name+'_dukaz'],row[name+'_delta']=exact_info(worlds,tab)
        if kind=='F4':
            row['pevne_dukaz'],row['pevne_delta']=exact_info(worlds,fixed)
        if kind=='F4b':
            row['znalost']=.5
        else:
            d=int(kind=='F4')
            bit=worlds[0][d] & ~worlds[1][d]
            event=(bit[X[...,0]] & (X[...,1]>=2+d)).any(1)
            assert not event[Y<0].any()
            row['znalost']=float(np.mean(event==(Y>0)))
        rows.append(row)
    save(rows,kind+'.csv')
    counts=boot.integers(0,n,size=(REPS,n))
    def get(col):
        return np.array([row[col] for row in rows])
    def summary(v):
        return ci(v,v[counts].mean(1))
    output={}
    for name in names:
        for variant in variants:
            key=name+'_'+variant
            v=get(key)
            output[key]=summary(v)
            if variant!='plne':
                output[name+'_plne_minus_'+variant]=summary(get(name+'_plne')-v)
        v=get(name+'_plne')
        output[name+'_pod_50']=int((v<.5).sum())
        output[name+'_rovno_50']=int((v==.5).sum())
    output['s_minus_bez']=summary(get('s_plne')-get('bez_plne'))
    output['znalost']=summary(get('znalost'))
    if kind=='F4':
        for name in names+['pevne']:
            mask=get(name+'_dukaz')
            tally={label:int((mask==label).sum()) for label in ('shoda','rozdil','nerozhodnuto')}
            output[name+'_dukaz']=dict(**tally,horni_mez=1-tally['shoda']/(2*n))
    return output

if __name__=='__main__':
    OUT.mkdir(exist_ok=True)
    streams=iter(map(np.random.default_rng,np.random.SeedSequence(seed).spawn(8)))
    out={'optika':rides(next(streams),next(streams))}
    for f,n in [('F4',120),('F1',120),('F4b',60)]:
        out[f]=family_test(f,n,next(streams),next(streams))
    (OUT/'souhrn.json').write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
    print('Results in vystupy/souhrn.json')
