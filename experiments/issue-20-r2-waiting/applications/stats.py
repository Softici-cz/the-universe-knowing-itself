"""Recompute all summary tables. No stochastic resampling except the explicitly declared time rescaling diagnostic."""
import json, csv, sys
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats
BASE=Path(__file__).resolve().parent
DIR=BASE/'results'
def read(name):return pd.read_csv(DIR/(name+'.csv'),float_precision='round_trip')
def write(data,key):
    frame=pd.DataFrame(data)
    frame.to_csv(DIR/(key+'.csv'),float_format='%.10g',index=False)
    return frame
def load(s):return json.loads((DIR/(s+'.json')).read_text())
const={k:float(v) for k,v in load('numbers').items()}
R=const['R']
def wilson(k,n):
    z=stats.norm.ppf(.975)
    a=k/n
    v=1+z*z/n
    b=(a+.5*z*z/n)/v
    w=z*np.sqrt(a*(1-a)/n+z*z/(4*n*n))/v
    return max(0,b-w),min(1,b+w)
def limits(v):
    assert len(v)>1
    y=stats.t.ppf(.975,len(v)-1)*np.std(v,ddof=1)/np.sqrt(len(v))
    return np.mean(v)-y,np.mean(v)+y
def basic_series():
    raw=read('synthetic')
    assert len(raw)==60000 and (raw.D<=raw.S).all()
    assert (raw.groupby(['law','alpha','rep','sub']).S.nunique()==1).all()
    assert raw.n.sum()/4==150000000
    out=[]
    for blocks in [1,10,100]:
        x=raw.assign(batch=(10*raw.rep+raw['sub'])//blocks)
        t=x.groupby(['law','alpha','p','batch'],as_index=False)[['T','S','D','n','steps','sumH','SS','DD','DS']].sum()
        t['R']=t.D/t.S
        t['N']=t.steps/t.n
        t['ratehat']=t['T']/(R*t.S)
        t['flag_R']=t.R>const['threshold_R']
        t['flag_N']=t.N<const['threshold_count']
        t['eff']=t.S*t.S/t.SS
        t['se']=np.sqrt((t.DD-2*t.R*t.DS+t.R*t.R*t.SS)*(t.n/(t.n-1)))/t.S
        # F01 aggregate is prespecified. Tests are paired across observation errors, independent across replications.
        fg=t[t.law.str.startswith('F01.')].copy()
        fg['law']='six'
        t=pd.concat([t,fg],ignore_index=True)
        for (model,alpha,p),g in t.groupby(['law','alpha','p']):
            n=len(g);assert (g.n==blocks*10000).all()
            r=g.D.sum()/g.S.sum()
            beta=g['T'].sum()/(R*g.S.sum())
            row=dict(model=model,alpha=alpha,p=p,batch=blocks*10000,batches=n,pooled_R=r,
                     mean_R=g.R.mean(),sd_R=g.R.std(),mean_SE=g.se.mean(),effective_median=g.eff.median(),
                     raw_avg=(g.sumH/g.n).mean(),mean_N=g.N.mean(),pooled_beta_ratio=beta,sd_beta_ratio=g.ratehat.std(),
                     mape_beta=100*(g.ratehat-1).abs().mean(),mae_R2=100*(R/g.R-1).abs().mean(),
                     mae_030=100*(.30/g.R-1).abs().mean(),mae_N=100*(1/(g.N*g.R)-1).abs().mean(),
                     pred_R2=R*g.S.sum()/(2*g['T'].sum()),residual_next=g.D.sum()/(2*g['T'].sum()),residual_end=g.S.sum()/(2*g['T'].sum()))
            for field in ['flag_R','flag_N']:
                k=int(g[field].sum());row[field]=k
                row[field+'_lo'],row[field+'_hi']=wilson(k,n)
            out.append(row)
    data=write(out,'synthetic_summary')
    print(data.query("model=='six' and (p==0 or p==.1)")[['p','batch','batches','pooled_R','sd_R','effective_median','pooled_beta_ratio','mape_beta','flag_R','flag_N']].to_string(index=False))
def check_clock():
    d=read('clock')
    d['R']=d.D/d.S
    d['R_round']=d.R.round(2)
    d['count']=d.steps/d.n
    d['avg_wait']=d['T']/d.steps
    d['avg_H']=d.sumH/d.n
    d['CV']=np.sqrt(d.S*d.n/d['T']**2-1)
    # Sensitivity of the timing baseline to an unobserved, independent multiplicative scale
    rng=np.random.default_rng(35810)
    d['random_unit']=10**rng.uniform(-1,1,len(d))
    d['wait_rescaled']=d.avg_wait*d.random_unit
    d['R_rescaled']=(d.D*(d.random_unit**2))/(d.S*(d.random_unit**2))
    assert np.max(np.abs(d.R-d.R_rescaled))<3e-16
    train=d[d.part=='train']
    test=d[d.part=='test']
    assert len(train)==240 and len(test)==1200 and set(train.seed).isdisjoint(test.seed)
    rows=[]
    for tag,key,level in [('analytic','R',const['threshold_clock']),('approx','R',const['threshold_clock_rough']),
        ('rounded','R_round',const['threshold_clock']),('count','count',None),('wait','avg_wait',None),
        ('wait_rescaled','wait_rescaled',None),('analytic_rescaled','R_rescaled',const['threshold_clock']),
        ('unweighted','avg_H',None),('cv','CV',None)]:
        m=train.groupby('maxclock')[key].mean()
        order=1 if level or m[1]>=m[0] else -1
        cut=m.mean() if level is None else level
        y=test.maxclock.astype(bool)
        v=test[key]
        guess=order*(v-cut)>0
        fp=int((guess&~y).sum());fn=int((~guess&y).sum())
        assert len(y)==1200 and y.sum()==600
        auc=stats.mannwhitneyu(order*v[y],order*v[~y]).statistic/(600*600)
        lo,hi=wilson(1200-fp-fn,1200)
        rows.append(dict(method=tag,threshold=cut,direction=order,FP=fp,FN=fn,TN=600-fp,TP=600-fn,
            accuracy=1-(fp+fn)/1200,acc_lo=lo,acc_hi=hi,auc=auc,
            mean_ok=v[~y].mean(),mean_bad=v[y].mean(),sd_ok=v[~y].std(),sd_bad=v[y].std()))
    print(write(rows,'clock_summary')[['method','threshold','FP','FN','accuracy','auc']].to_string(index=False))
def replay():
    raw=pd.concat([read(row['name']) for row in load('sources')],ignore_index=True)
    assert len(raw)==1080
    assert (raw.diag_ns2<=raw.sum_sq_ns2).all() and (raw.cycles>0).all()
    raw['R']=raw.diag_ns2/raw.sum_sq_ns2
    raw['end_ms']=1e-6*raw.sum_sq_ns2/(2*raw.sum_ns)
    raw['next_ms']=1e-6*raw.diag_ns2/(2*raw.sum_ns)
    raw['H']=raw.sum_ratio_positive/(raw.cycles-raw.zero_cycles)
    raw['N']=raw.jumps/raw.cycles
    raw['pred_ms']=R*raw.end_ms
    raw['beta_hat']=1e3/(2*R*raw.end_ms)
    summary=[];test=[]
    for (name,alpha,sc),g in raw.groupby(['sequence','alpha','scenario']):
        z=g[g.part=='all'];assert len(z)==12
        h=g.pivot(index='rep',columns='part',values='R')
        u=g.pivot(index='rep',columns='part',values='N')
        # All quantities below are computed separately on each run.
        w=dict(sequence=name,alpha=alpha,scenario=sc,beta_hz=z.beta_hz.iloc[0],mean_R=z.R.mean(),sd_R=z.R.std(),
         min_R=z.R.min(),max_R=z.R.max(),n_mean=z.cycles.mean(),n_min=z.cycles.min(),n_max=z.cycles.max(),max_tail=z.tail_fraction.max(),
         end_ms=z.end_ms.mean(),next_ms=z.next_ms.mean(),predicted_ms=z.pred_ms.mean(),avg_H=z.H.mean(),mean_steps=z.N.mean(),
         mae_R2=100*(R/z.R-1).abs().mean(),pct_mean_error=100*(R/z.R-1).mean(),
         mean_beta_hat=z.beta_hat.mean(),mean_rel_beta_error=100*(z.beta_hat/z.beta_hz-1).mean(),
         naive_loss_flags=int((z.R>const['threshold_R']).sum()),naive_clock_flags=int((z.R>const['threshold_clock']).sum()))
        summary.append(w)
        evals=dict(sequence=name,alpha=alpha,scenario=sc,train_mean_R=h.train.mean(),test_mean_R=h.test.mean())
        for field,pred in [('theory',R),('point30',.30),('calibrated',h.train),('mean_steps',1/u.train)]:
            rel=100*(pred/h.test-1).abs()
            evals[field]=rel.mean();evals[field+'_sd']=rel.std()
        evals['calibrated_wins']=int(((h.train/h.test-1).abs()<(R/h.test-1).abs()).sum())
        test.append(evals)
    s=write(summary,'replay_summary')
    tr=write(test,'transfer')
    print(s.query("alpha==0.001 and scenario in ['real','permuted']")[['sequence','scenario','mean_R','sd_R','predicted_ms','next_ms','pct_mean_error','naive_clock_flags']].to_string(index=False))
    print(tr.query("alpha==0.001 and scenario=='real'")[['sequence','theory','point30','calibrated','mean_steps','calibrated_wins']].to_string(index=False))
def checks():
    q=read('queue')
    b=read('finite_bounds').query('alpha==.0001').iloc[0]
    assert len(q)==40 and q.n.sum()==40_000_000 and np.max(np.abs(q.ET_model-(b.ET_beta_hi+b.ET_beta_lo)/10))<1e-13
    interval=limits(q.wait_s)
    que=dict(reps=len(q),jobs=int(q.n.sum()),mu=q.ET_model.mean(),arrivals=q['lambda'].mean(),exp_wait=3*q.ET_model.mean(),
        test_wait=q.wait_s.mean(),sd=q.wait_s.std(),ci_lo=interval[0],ci_hi=interval[1],mean_rho=q.rho_sample.mean(),
        finite_lo=3*b.residual_end_beta_lo/5,finite_hi=3*b.residual_end_beta_hi/5,
        prediction=3/(2*R*5),rough=3/(2*.30*5),prediction_next=3*q.ED.mean()/(2*q.ET.mean()*R),
        empirical_PK=3*q.ET2.mean()/(2*q.ET.mean()),relative_to_exp=3/(2*R*5)/(3*q.ET_model.mean()))
    assert interval[0]<que['finite_lo']<que['finite_hi']<interval[1]
    d=read('simpy')
    sim={'cycles':int(d.n.sum()),'blocks':len(d),'jumps':int(d.k.sum())}
    for name,num,den,div in [('R','D','S',1),('R10','M','S',1),('end','S','T',2),('next','D','T',2),('beta','T','S',R)]:
        x=d[num];y=d[den]*div
        est=x.sum()/y.sum()
        # linearized interval across 20 independent blocks
        lo,hi=limits((x-est*y)/y.mean())
        sim[name]=dict(est=est,lo=est+lo,hi=est+hi)
    rec={'queue':que,'simpy':sim}
    (DIR/'checks.json').write_text(json.dumps(rec,indent=2)+'\n')
    print(rec)
if __name__=='__main__':
    basic_series();check_clock();replay();checks()
