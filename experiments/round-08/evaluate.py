"""Round 08 held-out evaluation. Run from this directory."""
from pathlib import Path
import csv, json
from math import ceil
import numpy as np
from scipy.special import bdtr
from pokusy import svety
from pokusy.solo.navrh import volba as solo
from pokusy.dvojice.navrh import volba as dvojice
from pokusy.vedouci.navrh import volba as vedouci

def experiment_seed():
    return 0x0095ee8cdc008eaea2d6af22949b54a5

def control(a,b,opt):
    t = np.arange(1,32)
    count=lambda v: ((v[:,0,None]>=t)!=(v[:,1,None]>=t)).sum(0)
    x,y=count(a),count(b)
    j=int(np.abs(x-y).argmax()) if opt else 15
    if x[j]==y[j]:
        return j+1,0,'A'
    return j+1,ceil(29*(int(x[j])+int(y[j]))/96),'A' if x[j]>y[j] else 'B'

def evaluate(params,a,b,index):
    # For 1 <= k <= 29 the gain from A on at least k hits is
    # (CDF_B(k-1)-CDF_A(k-1))/2. Both constant choices score 1/2.
    probs=np.array([svety.probs(params,t) for t in range(1,32)])
    assert np.min(probs)>=0 and np.max(probs)<=1
    cdf=bdtr(np.arange(29,dtype=np.int32),29,probs[:,:,None])
    gap=np.pad(cdf[:,1]-cdf[:,0],((0,0),(1,1)))
    i,j=np.unravel_index(abs(gap).argmax(),gap.shape)
    top=(int(i+1),int(j),'A' if gap[i,j]>=0 else 'B')
    choices=dict(pulka=control(a,b,False),rozdil=control(a,b,True))
    for name,method in [('solo',solo),('dvojice',dvojice),('vedouci',vedouci)]:
        choices[name]=method(a.copy(),b.copy())
    choices['ideal']=top
    row=dict(id=index,g=params[0],chyba=params[1],rA=params[2],rB=params[3],slozena=int(params[4]))
    for key,(t,k,h) in choices.items():
        assert type(t)==int and type(k)==int and 1<=t<=31 and 0<=k<=30 and h in ['A','B']
        value=.5+(.5 if h=='A' else -.5)*float(gap[t-1,k])
        row[key+'_volba']=f'{t}/{k}/{h}'
        row[key]=value
        assert value<=.5+.5*abs(gap[i,j])+1e-14
        if params[-1]:
            assert value==.5
    return row

def main():
    seed=experiment_seed()
    rng=np.random.default_rng(seed)
    boot=np.random.default_rng(np.random.SeedSequence(seed).spawn(1)[0])
    output={}
    Path('vystupy').mkdir(exist_ok=True)
    for family,n in [('hlavni',160),('slaba',120),('slozena',80)]:
        rows=[]
        for i in range(n):
            params=svety.param(rng,family)
            a,b=svety.sample(rng,params)
            rows.append(evaluate(params,a,b,i))
        with open('vystupy/'+family+'.csv','w',newline='') as f:
            writer=csv.DictWriter(f, fieldnames=rows[0],lineterminator='\n')
            writer.writeheader()
            writer.writerows(rows)
        idx=boot.integers(0,n,(10000,n))
        def stat(v):
            lo,hi=np.quantile(v[idx].mean(1),[.025,.975])
            return [round(float(s),10) for s in (v.mean(),lo,hi)]
        v={k:np.array([r[k] for r in rows]) for k in ('pulka','rozdil','solo','dvojice','vedouci','ideal')}
        out={k:stat(col) for k,col in v.items()}
        for k in ('solo','dvojice','vedouci'):
            out[k+'_pod_polovinou']=int((v[k]<.5).sum())
        for x,y in [('solo','pulka'),('solo','rozdil'),('dvojice','solo'),('vedouci','solo'),('vedouci','dvojice'),('ideal','solo')]:
            out[x+'_minus_'+y]=stat(v[x]-v[y])
        output[family]=out
        print(family,{k:[round(100*y,3) for y in x] if type(x)==list else x for k,x in out.items()})
    s=output['hlavni']['solo']
    output['hlavni_test']=bool(s[0]>=.7 and s[1]>.5)
    Path('vystupy/vysledek.json').write_text(json.dumps(output,indent=2,ensure_ascii=False)+'\n')
    print('Primary test',output['hlavni_test'])

if __name__=='__main__':
    main()
