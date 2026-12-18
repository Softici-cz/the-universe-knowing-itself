"""Rigorous interval evaluation of loss response and finite-scale bounds for homogeneous F01."""
import csv, json
from pathlib import Path
from flint import arb,ctx
ROOT=Path(__file__).resolve().parent
OUT=ROOT/'results'
def rho(p,K):
    # p is independent probability of missing each interior step.
    m=2*K+1
    assert 0<=p<=1 and K>=10
    if p==0:return arb(1)
    def b(s):
        def J(a):return arb(2).log() if not a else (arb((1,a))-1)/a
        return 2*(J(2-s)-J(1-s))
    def L(s):
        v=b(s)*p
        return v/(1-v)
    head=sum(L(s)-L(s+1) for s in range(1,m,2))
    t=(1+8*p).sqrt()
    def series(z):
        return ((m+1-z)/2).digamma()-((m-z)/2).digamma()
    tail=p/t*(series((3+t)/2)-series((3-t)/2))
    # |b*_s-b_s|<=2^(3-s)/(s-2); derivative <= 4. Sum both subsequences.
    err=arb((1,6-m))/(m-2)
    return 1+2*(head+tail+arb(0,err.upper()))
def fmt(x,n=26):
    assert x>=0
    q=10**n
    k=(x.mid()*q+arb(1)/2).floor().unique_fmpz()
    assert k is not None and abs(x*q-int(k))<arb(1)/2
    return str(int(k)//q)+'.'+str(int(k)%q).zfill(n)
def safe(x,out,n=14):
    s=10**n
    a=x.upper() if out else x.lower()
    k=int(((a*s).ceil() if out else (a*s).floor()).unique_fmpz())
    assert (x<arb(k+1)/s) if out else (x>arb(k-1)/s)
    return str(k//s)+'.'+str(k%s).zfill(n)
def write(fn,rows):
    with (OUT/fn).open('w',newline='') as f:
        c=csv.DictWriter(f,fieldnames=list(rows[0]));c.writeheader();c.writerows(rows)
def main():
    Rold=json.loads((ROOT/'reference/F_targets.json').read_text())['F01']
    previous=[];converg=[]
    for digits,K in [(110,74),(150,102),(185,160)]:
        ctx.dps=digits
        A=arb.pi()/4
        B=2*(1-arb.const_log2())
        C=1/(1-B)
        Z=[rho(arb(i)/200,K) for i in range(201)]
        R=1/Z[-1]
        assert R.overlaps(arb(Rold,'5e-331'))
        response=[v*R for v in Z]
        assert all(y>x for x,y in zip(response,response[1:]))
        current=[fmt(k) for k in response]
        if previous:assert current==previous
        previous=current
        for i in [0,10,20,40,100,200]:
            converg.append(dict(precision=digits,K=K,p=fmt(arb(i)/200,3),R=fmt(response[i]),interval=response[i].str(36)))
    write('convergence.csv',converg)
    write('loss_curve.csv',[dict(p=fmt(arb(i)/200,3),R=fmt(response[i]),mean_steps=fmt(1+(1-arb(i)/200)*(C-1))) for i in range(201)])
    q=A/R
    par={'R':R,'B':B,'C':C,'residual_factor':1/(2*R),'mean_scaled':2*A*C,'R10':response[20],
       'R05':response[10],'R20':response[40],'threshold_R':(R+response[20])/2,'threshold_count':1+(C-1)*arb(19)/20,
       'ratio_vs_point30':(arb(3)/10/R-1)*100,
       'example_beta':arb(5),'example_residual_end':1/(10*R),'example_residual_next':arb(1)/10,
       'example_rho75_wait':3/(10*R)}
    b2=2*arb(2).log()-1
    Rmax=1/(1+(3*B/(1-B)-b2/(1-b2))/2)
    par.update(Rmax=Rmax,threshold_clock=(R+Rmax)/2,threshold_clock_rough=(arb(3)/10+Rmax)/2)
    constants={k:fmt(x) for k,x in par.items()}
    (OUT/'numbers.json').write_text(json.dumps(constants,indent=2)+'\n')
    print(constants,flush=True)
    records=[]
    for m in [1,2,3,4,5,6,8]:
        L=arb(10)**m;L=L.sqrt()
        M=L.atan()
        D=(M+L/(1+L*L))/2
        scale=arb(5)/3
        def eps(p):
            # For n<N bound through E W, for n>=N use E(1/W)
            return sum((p*scale)**n for n in range(N))/(3*L**3)+(p*B)**N/(L*(1-p*B))
        N=1
        while scale**N/(3*L**3)<B**N/L:N+=1
        Qlow=q-eps(arb(1))
        assert Qlow>0
        record={'alpha':'1e-'+str(m),'split_at':N}
        def put(name,lo,hi):
            record[name+'_lo']=safe(lo,False);record[name+'_hi']=safe(hi,True)
        put('R',D/q,D/Qlow)
        for i in [10,20,40]:
            p=arb(i)/200
            put('R_loss_'+str(i//2),(q*response[i]-eps(p))/q,q*response[i]/Qlow)
        put('beta_hat_over_beta',M/(2*R*q),M/(2*R*Qlow))
        put('residual_end_beta',Qlow/M,q/M)
        put('residual_next_beta',D/M,D/M)
        put('ET_beta',C*M/L,C*M/L)
        if m==4:
            assert D/q<R and D/Qlow<par['threshold_R']<(q*response[20]-eps(arb(1)/10))/q
            print(record)
        records.append(record)
    write('finite_bounds.csv',records)
if __name__=='__main__':main()
