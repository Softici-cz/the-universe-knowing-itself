"""Finite-scale envelope for RMS and mean absolute relative error. Paired bootstrap."""
from stats import np,read,write,DIR,const,R,json,load
d=read('efficiency')
assert len(d)==1000 and d.n.sum()==100000000
check=load('checks')['queue']
lo=check['finite_lo'];hi=check['finite_hi']
center=.5*(lo+hi)
y={'total':3*d.S/(2*d['T']), 'R2':3*d.D/(2*d['T']*R), 'point30':3*d.D/(2*d['T']*.30),
   'missed10':3*d.M/(2*d['T']*R),'corrected10':3*d.M/(2*d['T']*const['R10']),
   'known_beta':np.full(len(d),3/(10*R))}
# max and min of each loss over target interval. Index by inverse target.
rows=[]
for method,v in y.items():
    u=np.array(v)
    def score(w):
        rel=u*w-1
        return float(100*np.sqrt(np.mean(rel**2))),float(100*np.abs(rel).mean())
    low,high=score(1/lo),score(1/hi);rm,ma=score(1/center)
    best=np.clip(u.sum()/(u@u),1/hi,1/lo)
    # Minimum piecewise linear loss is attained at a boundary or breakpoint.
    bestma=min([low[1],high[1]]+[score(1/a)[1] for a in u if lo<a<hi])
    rows.append(dict(method=method,mean=np.mean(u),sd=np.std(u,ddof=1),rms=rm,rms_min=score(best)[0],rms_max=max(low[0],high[0]),
        mape=ma,mape_min=bestma,mape_max=max(low[1],high[1]),bias_percent=100*(np.mean(u)/center-1)))
t=write(rows,'efficiency_summary').set_index('method')
print(t.round(5).to_string())
rng=np.random.default_rng(180023)
a=np.array(y['total'])/center-1;b=np.array(y['R2'])/center-1
z=np.array(y['point30'])/center-1
# RMS reduction, MAPE reduction, difference of RMS in percentage points R2 minus 0.30.
def metrics(i):
    f=np.mean(a[i]**2,axis=-1)**.5;g=np.mean(b[i]**2,axis=-1)**.5;h=np.mean(z[i]**2,axis=-1)**.5
    return np.stack([100*(1-g/f),100*(1-np.mean(np.abs(b[i]),axis=-1)/np.mean(np.abs(a[i]),axis=-1)),100*(g-h)],axis=-1)
reps=np.concatenate([metrics(rng.integers(0,len(d),size=(500,len(d)))) for j in range(40)])
obs=metrics(np.arange(len(d)))
fields=['reduction_rms','reduction_mape','difference_vs_point30_pp']
data={k:dict(value=obs[j],lo=np.quantile(reps[:,j],.025),hi=np.quantile(reps[:,j],.975)) for j,k in enumerate(fields)}
data['paired']={'batches':len(d),'boot':len(reps),'center_s':center,'lo_s':lo,'hi_s':hi,
   'improvement_min':100*(1-t.loc['R2','rms_max']/t.loc['total','rms_min']),
   'improvement_max':100*(1-t.loc['R2','rms_min']/t.loc['total','rms_max']),
   'wins':int((np.abs(b)<np.abs(a)).sum()),'events':int(d.total_steps.sum()),'logged':int(d.logged_steps.sum())}
print(data)
(DIR/'paired.json').write_text(json.dumps(data,indent=2,default=float)+'\n')
