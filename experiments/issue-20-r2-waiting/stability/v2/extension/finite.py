"""Finite-distance error (not simulation), plus asymptotic in dimension. Run at package root."""
from pathlib import Path
import json,csv
from flint import arb, ctx
from math import comb
ctx.dps=850
def load(p):return json.loads(Path(p).read_text())
def save(name,rows):
    with open('v2/extension/'+name+'.csv','w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
def up(x):
    k=int(x.upper().log_base(10).ceil().unique_fmpz())
    assert x < arb(10)**k
    return k
def minute(a,b=17):return a.mid().str(b,radius=False)
spec=load('v2/spec/F/spec.json')
A,B=[load('v2/'+s+'/F/values.json') for s in ('solve','check')]
assert A==B
rows=[]
for N,J,H,L in [(1600,17,24,530),(16000,123,130,5100)]:
    M=arb(10)**J;eta=arb(10)**(-H);z=arb(93)/100
    assert (arb(10)**-L)*M*2**N < eta and z**2>arb(85)/100
    tail=arb(32)/3*z**N/(1-z)**2
    for model in spec['models']:
        d=model['d']
        for v in model['variants']:
            assert v['a']>=1 and 0<v['sat']<=16
            Hrate=sum(arb(b)/(v['a']*(v['p']*k+1))*eta**(v['p']*k) for k,b in v['terms'])
            eps=arb(v['sat'])/16*eta**(v['p']*v['l'])
            assert d*N*eps<1
            near=2*M*N*N*(2*(Hrate+d*N*eps/(1-d*N*eps))+N*Hrate)
            far=4*N*N*M**(1-2*d)/(2*d-1)
            err=4*(tail+near+far)
            x=arb(A[v['id']],'1e-330')
            assert 0<x<1
            # Verify same rounded and unrounded leading digits for all finite t in the stated range.
            digits=30 if N==1600 else 300
            box=(x+arb(0,err))*10**digits
            assert box.floor().unique_fmpz()!=None
            assert (box+arb(1)/2).floor().unique_fmpz()!=None
            rows.append(dict(id=v['id'],d=d,N=N,log10_M=J,log10_eta=-H,log10_t_max=-d*L,near_lt_10pow=up(near),
                             large_u_lt_10pow=up(far),many_jumps_lt_10pow=up(tail),ratio_error_lt_10pow=up(err),digits=digits))
    print(N,max(r['ratio_error_lt_10pow'] for r in rows if r['N']==N))
save('finite_F',rows)
def power_ratio(d):
    # A finite check of the asymptotic bound, avoiding large-degree polynomial root finding.
    # Rigorous endpoints using L_1 - L_d <= T <= L_1.
    x=arb(1)/d
    b=(arb(d)/2)*(((arb(d)+1)/2).digamma()-(arb(d)/2).digamma())
    e=arb(1)/2**d
    bdub=2*e/(1-2*e)
    L1=b/(1-b)
    lo=(1-x)/(1-x+L1)
    hi=(1-x)/(1-x+L1-bdub)
    return lo.union(hi)
trend=[]
for d in [2,3,4,5,6,7,8,9,10,11,32,64,128,256,512,1024]:
    if d<=11:
        x=arb(A['F%02d.0'%(d-1)],'1e-330')
        assert x.overlaps(power_ratio(d))
    else:x=power_ratio(d)
    row={'d':d, 'ratio':x.str(17),'d_times_gap':(d*(arb(1)/2-x)).str(15),
         'second_coefficient':(d*d*(arb(1)/2-arb(1)/(2*d)-x)).str(15)}
    trend.append(row)
save('dimension_F',trend)
print(trend[-1])
