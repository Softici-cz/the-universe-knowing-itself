"""Regenerate calibration sets and verify all 1,800 choices."""
import csv, json
from pathlib import Path
import numpy as np
from evaluate import experiment_seed, solo, dvojice, vedouci
from pokusy import svety

def check(write=False):
    rng=np.random.default_rng(experiment_seed())
    lines=[]
    n=0
    for family in ('hlavni','slaba','slozena'):
        with open('vystupy/'+family+'.csv',encoding='utf-8') as f:
            rows=list(csv.DictReader(f))
        for r in rows:
            par=svety.param(rng,family)
            assert par==tuple(float(r[k]) for k in ('g','chyba','rA','rB','slozena'))
            a,b=svety.sample(rng,par)
            lines.append(json.dumps(dict(skupina=family,id=int(r['id']),A=a.tolist(),B=b.tolist()),separators=(',',':')))
            def scores(t):
                return [sum(int(min(x,y)<t<=max(x,y)) for x,y in inputs) for inputs in (a,b)]
            def control(t):
                x,y=scores(t)
                if x==y:
                    return (t,0,'A')
                return (t,(29*(x+y)+95)//96,'A' if x>y else 'B')
            t=max(range(1,32),key=lambda j:abs(scores(j)[0]-scores(j)[1]))
            choices={'pulka':control(16),'rozdil':control(t),'solo':solo(a,b),
                     'dvojice':dvojice(a,b),'vedouci':vedouci(a,b)}
            for name,c in choices.items():
                assert '/'.join(map(str,c))==r[name+'_volba']
                n+=1
    data=('\n'.join(lines)+'\n').encode()
    file=Path('vystupy/kalibrace.jsonl')
    if write:
        file.write_bytes(data)
    assert file.read_bytes()==data
    assert n==1800
    print(len(lines),'calibration sets and',n,'choices verified.')

if __name__=='__main__':
    check(write=True)
