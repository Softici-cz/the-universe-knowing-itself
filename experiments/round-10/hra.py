"""Nové běhy modelu B. Srovnání s procesem, který někdy převezme předminulou větev."""
from math import pi,sqrt
import numpy as np
from scipy.stats import t
from spolecne import C,D,T,B,D11,aa,w,save,rng

N=20_000
batches=100

def one(g):
    u=g.random(N)
    v=np.sqrt(1-u*u)
    lo,hi=np.minimum(u,v),np.maximum(u,v)
    first=u>=1/sqrt(2)
    branch=first.copy()
    last=first.copy()
    older=first.copy()
    length=np.ones(N,dtype=np.int32)
    bit=np.zeros(N,dtype=bool)
    altbit=np.zeros_like(bit)
    total=np.zeros(N,dtype=np.int32)
    total_alt=total.copy()
    z13,z13alt=np.zeros_like(bit),np.zeros_like(bit)
    ix=np.arange(N)
    j=1
    while ix.size:
        # Pro podmínku pokračování používáme přímo čtyři nezávislá porovnání.
        # Oba modely sdílejí los úspěchu. Pravděpodobnost p je na obou větvích stejná.
        a,b,c,d=g.random((4,ix.size))
        ref=u[ix]
        go=(a<ref)&(b<ref)&~((c<ref)&(d<ref))
        ix=ix[go]
        if not ix.size:break
        j+=1
        length[ix]+=1
        fresh=g.random(ix.size)>=hi[ix]/(lo[ix]+hi[ix])
        alt=fresh if j==2 else np.where(g.random(ix.size)<.5,older[ix],fresh)
        total[ix]+=(branch[ix]!=fresh)
        total_alt[ix]+=(last[ix]!=alt)
        older[ix]=last[ix]
        last[ix]=alt
        branch[ix]=fresh
        u[ix]=np.where(fresh,hi[ix],lo[ix])
        if j==2:
            bit[ix]=(first[ix]!=fresh)
            altbit[ix]=(first[ix]!=alt)
        if j==3:
            z13[ix]=(first[ix]!=fresh)
            z13alt[ix]=(first[ix]!=alt)
    assert np.array_equal(bit,altbit)
    assert np.all(~z13alt|z13)
    # Při K=1 jsou oba bity nulové. Kontrola Z vychází z jednotlivých měření.
    hist=np.zeros((int(length.max())+1,2),dtype=np.int64)
    np.add.at(hist,(length,bit.astype(int)),1)
    return dict(pocet=N,soucet_K=int(length.sum()),druhy=int(sum(hist[2:].sum(axis=1))),
                treti=int(hist[3:].sum()),Z=int(bit.sum()),vazene_Z=int((bit*(length-1)).sum()),
                vsechny=int(total.sum()),vsechny_pamet=int(total_alt.sum()),
                z13=int(z13.sum()),z13_pamet=int(z13alt.sum())),hist

def scores(rec):
    n,k,z,wz=rec['pocet'],rec['soucet_K'],rec['Z'],rec['vazene_Z']
    rate=rec['druhy']/n
    pi0=(6*k+4*z-3*wz)/n-58/15
    return dict(C=k/n,mu=rate,D=z/rec['druhy'],a1=z/n,
                pi=pi0,pi_kontrola=pi0-7.5*(rate-2/15),
                T=rec['vsechny']/(k-n),T_pamet=rec['vsechny_pamet']/(k-n),
                T_minus_D=rec['vsechny']/(k-n)-z/rec['druhy'],
                prvni_treti=rec['z13']/rec['treti'],pamet=rec['z13_pamet']/rec['treti'],
                rozdil=(rec['z13']-rec['z13_pamet'])/rec['treti'])

def run():
    g=rng(0)
    rows=[]
    hist=np.zeros((1,2),int)
    for j in range(batches):
        rec,h=one(g)
        rows.append(rec)
        if len(h)>len(hist):hist=np.pad(hist,((0,len(h)-len(hist)),(0,0)))
        hist[:len(h)]+=h
    save('davky',rows)
    save('cetnosti',[dict(K=i,Z0=hist[i,0],Z1=hist[i,1]) for i in range(1,len(hist))])
    sums={k:sum(r[k] for r in rows) for k in rows[0]}
    print('Součty',sums)
    ob=scores(sums)
    by=[scores(r) for r in rows]
    targets=dict(C=C,mu=2/15,D=D,a1=2*D/15,pi=pi,pi_kontrola=pi,T=T,T_pamet=T,T_minus_D=T-D,
                 prvni_treti=D11,pamet=D11/2,rozdil=D11/2)
    out=[]
    for key,ref in targets.items():
        val=ob[key]
        se=np.std([r[key] for r in by],ddof=1)/sqrt(batches)
        crit=t.ppf(.975,batches-1)
        z=(val-ref)/se
        out.append(dict(velicina=key,teorie=ref,odhad=val,se=se,odchylka_v_se=z,
                        dolni95=val-crit*se,horni95=val+crit*se))
        print(key,round(val,8),round(se,8),round(z,3))
    save('hra',out)
    # Počet výběrů a třída >=4 byly předem určeny v plánu.
    obs=[hist[1,0]]
    prob=[1-w(1)]
    for i in (2,3,4):
        h=hist[i] if i<4 else hist[i:].sum(axis=0)
        obs.extend(h.tolist())
        joint=aa(i-1)-(aa(i) if i<4 else 0)
        mass=w(i-1)-(w(i) if i<4 else 0)
        prob.extend([mass-joint,joint])
    assert abs(sum(prob)-1)<1e-14 and sum(obs)==batches*N
    exp=np.array(prob)*sum(obs)
    stat=lambda a: (((a-exp)**2)/exp).sum(axis=-1)
    score=stat(np.array(obs))
    ref=rng(1).multinomial(sum(obs),prob,size=50_000)
    pval=(1+np.sum(stat(ref)>=score))/(1+len(ref))
    print('Pearson',score,'Monte Carlo p',pval)
    save('pearson',[dict(K=k,Z=z,pocet=a,ocekavani=b) for (k,z),a,b in zip(
        [(1,0),(2,0),(2,1),(3,0),(3,1),('4+',0),('4+',1)],obs,exp)])
    save('pearson-test',[dict(X2=score,p=pval,simulace=len(ref))])
    assert all(abs(row['odchylka_v_se'])<5 for row in out if row['velicina'] in ('prvni_treti','pamet'))
    assert ob['rozdil']>.20
if __name__=='__main__':run()
