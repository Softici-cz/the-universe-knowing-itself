"""Research note 26. Which observations let a finite controller recognise time reversal?

Run python3 -B arrow_capacity.py in this directory. Uses the published Note 26
controllers without retuning. No trajectory files or internet access needed.
"""
from fractions import Fraction as F
from itertools import product
from math import atanh, exp, isclose, log, log2, sqrt, tanh
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import ndtr, ndtri
from scipy.stats import beta

from double_dot import generator
from heat_memory import FAST, deterministic, line, minimum, require, solve
from memory_trials import law, operators

NAMES = ("exchange", "drift", "rotor", "ring")
D0 = log(3)/2
HIGH = 8.0
TINY = (2, F(1), F(1,512), F(5,128))
EPS = .05
DEADLINE = 2000


def phi(v):
    """Information about a uniform direction label, in bits, for a sign of contrast v."""
    if v>=1:
        return 1.
    return ((1+v)*log2(1+v)+(1-v)*log2(1-v))/2


def klbits(p, q):
    return p*log2(p/q)+(1-p)*log2((1-p)/(1-q))


PRICE = klbits(1-EPS, EPS/2)


def capacity(v):
    """Strict three-verdict criterion, evaluated in log odds to avoid overflows."""
    if v<=0:
        return None, None
    if v>=1:
        return 2, 3
    a = 2*atanh(v)
    def ok(m):
        return 19*exp(-m*a)+361*(exp(-(m//2)*a)+exp(-((m+1)//2)*a)) < 1.
    lo, hi = 1, 2
    while not ok(hi):
        lo,hi = hi,2*hi
    while hi>lo+1:
        mid=(lo+hi)//2
        if ok(mid):
            hi=mid
        else:
            lo=mid
    return hi,(hi+2).bit_length()


def at_tv(name,v):
    """Parameter setting for prescribed TV. No outcome fitting."""
    if name=="exchange":
        return 2*atanh(v)
    if name=="drift":
        return ndtri((1+v)/2)
    if name=="rotor":
        return v/sqrt(1-v*v)
    if name=="ring":
        require(v<tanh(HIGH/2),"ring contrast")
        return v/tanh(HIGH/2)
    raise ValueError(name)


def parameters(name, same_v):
    if same_v:
        return at_tv(name,.5)
    return dict(exchange=log(3),drift=sqrt(D0/2),rotor=sqrt(D0)/2,
                ring=D0/HIGH/tanh(HIGH/2))[name]


def draw(name, a, direction, n, rng):
    """Generate laboratory coordinates first. Return a direction bit and the score magnitude.

    Direction 0 uses an undriven physical control. In the thermal experiment one
    record is a nonzero exchange. The other three use all sampled records.
    """
    if name=="exchange":
        p = .2 if direction==0 else exp(a)/(4+exp(a))
        sign = np.empty(n, dtype=bool)
        i=0
        while i<n:
            left,right = rng.random((2,n-i))
            l,r = left<p,right<.2
            useful=l[l!=r]
            sign[i:i+len(useful)]=useful
            i+=len(useful)
        return (~sign if direction<0 else sign), np.full(n,a)
    if name=="drift":
        x=rng.standard_normal(n)+direction*a
        return x>0, 2*a*np.abs(x)
    if name=="rotor":
        # X and Y are two stationary samples of a driven planar OU process.
        # rho/sqrt(1-rho^2)=a. The physical null keeps rho but drops the rotation.
        x,y,u,v = rng.standard_normal((4,n))
        noise=1/sqrt(1+a*a)
        rho=a*noise
        if direction==0:
            x2,y2 = rho*x+noise*u,rho*y+noise*v
        else:
            x2,y2 = -direction*rho*y+noise*u,direction*rho*x+noise*v
        area=x*y2-y*x2
        return area>0, (2*a/noise)*np.abs(area)
    if name=="ring":
        # Independent jumps from two competing channels on a homogeneous ring.
        active = rng.random(n)<a
        right = rng.random(n)<(.5+direction*active*(tanh(HIGH/2)/2))
        return right, active*HIGH
    raise ValueError(name)


def cohort(name,a,d,n,rng):
    """Direct sensor-to-controller runs. The observer sees one bit per record."""
    rule=line(*FAST)
    _,ops=operators(rule)
    cutoff=np.zeros((2,13))
    dest=np.empty((2,13,2),dtype=int)
    for k,j in product(range(2),range(13)):
        ix=np.flatnonzero(ops[k,j])
        dest[k,j]=ix[0],ix[-1]
        cutoff[k,j]=ops[k,j,ix[0]]
    s=np.full(n,6,dtype=np.int16)
    total=forward=tick=correct=timely=0
    while len(s):
        tick+=1
        total+=len(s)
        bit,_=draw(name,a,d,len(s),rng)
        forward+=int(bit.sum())
        k=bit.astype(np.int8)
        branch=(rng.random(len(s))>=cutoff[k,s]).astype(np.int8)
        s=dest[k,s,branch]
        wins=int(np.count_nonzero(s==14+d))
        correct+=wins
        if tick<=DEADLINE:
            timely+=wins
        s=s[s<13]
    return forward/total,correct/n,total/n,timely/n


def simulate():
    n=20_000
    rng=np.random.default_rng(260316)
    rule=line(*FAST)
    print(f"Matched V=0.5. Seed 260316, {n:,} full decisions per cell. States 13+3.")
    print("model      dir    fraction+ observed   exact       mean N    exact N    success by 2000")
    for name in NAMES:
        a=parameters(name,True)
        for d in (-1,0,1):
            p=F(2+d,4)
            exact=solve(rule,p)
            target=float(exact[1+d])
            mean=float(exact[-1])
            share,win,duration,timely=cohort(name,a,d,n,rng)
            require(abs(share-float(p)) < 6*sqrt(float(p*(1-p))/(duration*n)),"observed signs")
            require(abs(win-target)<6*sqrt(target*(1-target)/n),"observer")
            require(abs(duration-mean)<.04*mean,"duration")
            print(f"{name:9s} {d:+3d}   {share:10.6f} {win:.6f}   {target:.6f}  "
                  f"{duration:9.2f} {mean:10.2f}     {timely:.6f}")


def sweep():
    n=5_000
    rng=np.random.default_rng(260319)
    rule=line(*FAST)
    print(f"Forward only, {n:,} decisions per cell. Seed 260319. No retuning.")
    print("V, theory, exchange, drift, rotor, ring")
    residuals=[]
    for v in (.05,.10,.20,.30,.40,.50,.60,.80):
        expected=law(rule,(1+v)/2)[0][-1]
        scores=[]
        for name in NAMES:
            a=at_tv(name,v)
            require(isclose(statistics(name,a)[1],v,abs_tol=1e-12),"contrast")
            score=cohort(name,a,1,n,rng)[1]
            scores.append(score)
            residuals.append(abs(score-expected)/sqrt(expected*(1-expected)/n))
        print(", ".join(f"{z:.6f}" for z in [v,expected,*scores]))
    print(f"Largest absolute binomial residual: {max(residuals):.3f} standard errors")
    require(max(residuals)<6,"sweep")


def tail(name, a, t):
    """Joint probabilities for passing |L| >= t and the two signs under P+.
    Third component is the acceptance probability in the physical null.
    Continuous models only. In the rotor Z = cross(X,Y)/sqrt(1-rho^2).
    """
    if name=="drift":
        z=t/(2*a)
        return ndtr(a-z),ndtr(-a-z),2*ndtr(-z)
    if name=="rotor":
        v=a/sqrt(1+a*a)
        rate=(1/v-1)/2
        return (1+v)/2*exp(-rate*t),(1-v)/2*exp(-(rate+1)*t),exp(-t/(2*a))
    raise ValueError(name)


def statistics(name,a):
    """Return observed KL in nats, TV, strongest contrast, JS in bits."""
    if name=="exchange":
        v=tanh(a/2)
        return a*v,v,v,phi(v)
    if name=="ring":
        u=tanh(HIGH/2)
        return HIGH*u*a,a*u,u,a*phi(u)
    d = 2*a*a if name=="drift" else 4*a*a
    def integrand(t):
        plus,minus,_=tail(name,a,t)
        # Integration by parts with derivative of phi(tanh(t/2)).
        return (plus+minus)*t*exp(-t)/(1+exp(-t))**2/log(2)
    j=quad(integrand,0,100,epsabs=1e-13)[0]
    pos,neg,_=tail(name,a,0)
    return d,pos-neg,1.,j


def keep(name,a,r):
    """Threshold, tie acceptance and optimal contrast at fixed accepted fraction r."""
    if name=="exchange":
        return a,r,tanh(a/2)
    if name=="ring":
        if r<=a:
            return HIGH,r/a,tanh(HIGH/2)
        return 0.,(r-a)/(1-a),a*tanh(HIGH/2)/r
    if r==1:
        t=0.
    else:
        t=brentq(lambda z:sum(tail(name,a,z)[:2])-r,0.,200.)
    plus,minus,_=tail(name,a,t)
    return t,1.,(plus-minus)/(plus+minus)


def check_moments():
    n=500_000
    rng=np.random.default_rng(260317)
    print(f"Matched observed D={D0:.8f} nats. Seed 260317, {n:,} observations per source.")
    print("model        D_sim      TV     TV_sim    U     JS_bits  JS_sim  N_bound  m_sign bits  m_raw bits")
    for name in NAMES:
        a=parameters(name,False)
        d,v,u,j=statistics(name,a)
        sign,mag=draw(name,a,1,n,rng)
        score=mag*np.where(sign,1,-1)
        js=1-np.logaddexp(0.,-score)/log(2)
        vs=2*sign.mean()-1
        require(isclose(d,D0,abs_tol=1e-12),"matched D")
        require(isclose(statistics(name,parameters(name,True))[1],.5,abs_tol=1e-12),"matched V")
        for values,truth in [(score,d),(js,j),(2.*sign-1,v)]:
            require(abs(values.mean()-truth)<6*values.std()/sqrt(n),"moment")
        require(j>=phi(v)-1e-12 and d>=2*v*atanh(v)-1e-12,"divergence bound")
        m,k=capacity(v)
        m2,k2=capacity(u)
        print(f"{name:9s}  {score.mean():8.5f} {v:8.5f} {vs:8.5f} {u:7.5f} {j:8.5f} "
              f"{js.mean():8.5f} {PRICE/j:8.2f} {m:6d} {k:4d} {m2:6d} {k2:4d}")
    print("Top fraction. Fixed D. Independent check on new records.")
    print("model        r   cutoff   kept_sim   V_kept  V_sim   m   bits    FAST P(+)   mean raw N")
    for name in NAMES:
        a=parameters(name,False)
        sign,mag=draw(name,a,1,n,rng)
        tie=rng.random(n)
        for r in (1.,.5,.1,.01):
            t,z,v=keep(name,a,r)
            kept=(mag>t)|((mag==t)&(tie<z))
            vs=2*sign[kept].mean()-1
            require(abs(kept.mean()-r)<=6*sqrt(r*(1-r)/n)+1/n,"keep")
            require(abs(vs-v)<6*sqrt((1-v*v)/kept.sum())+6/kept.sum(),"tail sign")
            m,k=capacity(v)
            prob,mean,_=law(line(*FAST),(1+v)/2)
            print(f"{name:9s} {r:5.2f}  {t:7.4f}  {kept.mean():8.5f} {v:8.5f} {vs:8.5f} "
                  f"{m:4d} {k:4d}     {prob[2]:8.5f} {mean/r:12.1f}")

# Two explicit three-bit examples. These are witnesses, not speed optima.
PRACTICAL = (5,F(1,16),F(1,100),F(3,256))



def design():
    print("B   V threshold    D threshold for signs    r upper bound at matched D")
    for bits in range(3,10):
        m=2**bits-3
        def error(a):
            return 19*exp(-m*a)+361*(exp(-(m//2)*a)+exp(-((m+1)//2)*a))-1
        a=brentq(error,0,10)
        v=tanh(a/2)
        print(f"{bits}    {v:.7f}       {v*a:12.8f}               {min(1.,D0/(v*a)):.6f}")
    print("Drift, fixed D. Clip at the given number of noise SDs. Zero denotes the sign alone.")
    a=parameters("drift",False)
    for z in (0.,.5,1.,2.,3.):
        f,b=ndtr(a-z),ndtr(-a-z)
        u=(f-b)/(f+b)
        print(f"  {z:4.1f}  U={u:.6f}    m,bits={capacity(u)}")
    print("Two-channel rings with fixed D. Active affinity, active weight, V, sign bits, full bits, lower bound on mean N")
    for h in (log(3),2.,4.,8.,16.,32.,64.):
        u=tanh(h/2)
        w=D0/(h*u)
        print(f" {h:6.3f} {w:9.6f} {w*u:9.6f} {capacity(w*u)[1]:4d}  {capacity(u)[1]:4d}   {PRICE/(w*phi(u)):9.2f}")

def three_bits():
    print("Three-bit controllers, D fixed. q is the accepted fraction under the drive.")
    print("model      m  cutoff     q       success  neutral    mean raw+   mean raw0   correct+ by 2000")
    for config in (PRACTICAL,TINY):
        rule=line(*config)
        neutral=solve(rule,F(1,2))
        require(neutral[1]>=F(19,20),"three bit equilibrium")
        for name in NAMES[1:]:
            a=parameters(name,False)
            if config==PRACTICAL:
                t,_,v=keep(name,a,.01)
                q=.01
                q0=q if name=="ring" else tail(name,a,t)[2]
            else:
                t=HIGH
                if name=="ring":
                    q=q0=a
                    v=tanh(HIGH/2)
                else:
                    pos,neg,q0=tail(name,a,t)
                    q=pos+neg
                    v=(pos-neg)/q
            # A tiny uniform baseline ensures absorption for any symmetric null.
            delta=1e-6
            q0=(1-delta)*q0+delta*q
            p=(1+(1-delta)*v)/2
            prob,mean,_=law(rule,p)
            require(prob[2]>.95,"three-bit witness")
            init,op=operators(rule)
            kernel=(1-p)*op[0]+p*op[1]
            raw=np.eye(len(kernel))+q*(kernel-np.eye(len(kernel)))
            finite=init@np.linalg.matrix_power(raw,DEADLINE)[:len(init),-1]
            require(mean/q * statistics(name,a)[3]>=PRICE,"stopping inequality")
            print(f"{name:9s} {config[0]:2d} {t:7.3f} {q:10.3g}  {prob[2]:.5f}  "
                  f"{float(neutral[1]):.5f}   {mean/q:11.4g} {float(neutral[-1])/q0:11.4g}   {finite:12.5g}")



def weak_limit():
    c=log(361+sqrt(361**2+19))/sqrt(2*log(2))
    print("Weak sign limit. v, states, bits, sign information, states * sqrt(I), mean N lower bound.")
    for v in (.50,.20,.10,.05,.025,.01,.005,.002,.001,.0005):
        m,k=capacity(v)
        info=phi(v)
        print(f"{v:7.4f}  {m:6d}  {k:2d}  {info:12.9f}   {m*sqrt(info):8.5f}  {PRICE/info:12.2f}")
    require(abs(m*sqrt(info)-c)<.001,"weak contrast limit")
    print(f"Predicted limiting constant {c:.8f}")


def correlated():
    """Fair signs with a persistent direction are still reversible after sign reversal."""
    rule=line(*FAST)
    init,ops=operators(rule)
    m=len(init)
    print("Reversible two-state source. Repeat probability and false direction.")
    for stay in (.5,.55,.60,.75,.9,.98):
        transition=np.array([[stay,1-stay],[1-stay,stay]])
        # Current sign is applied first, then the source draws its next sign.
        tt=np.block([[transition[i,j]*ops[i,:m,:m] for j in range(2)] for i in range(2)])
        exits=np.vstack([op[:m,m:] for op in ops])
        verdict=np.tile(init,2)/2 @ np.linalg.solve(np.eye(2*m)-tt,exits)
        require(isclose(sum(verdict),1),"markov")
        if stay==.5:
            require(isclose(verdict[1],float(solve(rule,F(1,2))[1])),"iid law")
        print(f"{stay:.2f}  {1-verdict[1]:.6f}")


def check_projection():
    """Check the binary simulation kernel, and optimise selection independently by LP."""
    from scipy.optimize import linprog
    rng=np.random.default_rng(260318)
    print("50 random finite channels with 2..12 pairs. Seed 260318.")
    worst=0.
    for j in range(50):
        k=2+j%11
        p=rng.dirichlet(np.ones(2*k))
        q=p[::-1]
        c=(p+q)/2
        a=(p-q)/(p+q)
        u=max(abs(a))
        kp,km=c*(1+a/u), c*(1-a/u)
        for t,goal in ((1,p),(-1,q),(0,c)):
            mixture=(1+t*u)/2*kp+(1-t*u)/2*km
            worst=max(worst,max(abs(mixture-goal)))
        for r in (.01,.1,.25,.5,.9,1.):
            # Variable b_i is accepted probability mass at outcome i.
            opt=linprog(-abs(a), A_eq=np.ones((1,2*k)), b_eq=[r],
                        bounds=[(0,v) for v in c], method='highs')
            require(opt.success,"linear program")
            left=r
            chosen=0
            for i in np.argsort(-abs(a)):
                use=min(left,c[i])
                chosen+=use*abs(a[i])
                left-=use
            worst=max(worst,abs(chosen+opt.fun))
    require(worst<2e-10,"projection or acceptance")
    for i in range(1,100):
        v=F(i,100)
        require(capacity(float(v))[0]==minimum((1+v)/(1-v)),"exact minimum")
    print("Binary kernels and 300 retention optima verified to 2e-10. 99 rational thresholds checked.")


def conditional_counts(forward,back,rule):
    """Average over all orders with those totals. Do not invent a measured ordering."""
    init,ops=operators(rule)
    m=len(init)
    length=m+3
    table=np.zeros((forward+1,back+1,length))
    table[0,0,:m]=init
    for i,j in product(range(forward+1),range(back+1)):
        if i:
            table[i,j]+=i/(i+j)*(table[i-1,j]@ops[1])
        if j:
            table[i,j]+=j/(i+j)*(table[i,j-1]@ops[0])
    out=table[-1,-1]
    require(isclose(out.sum(),1),"finite order replay")
    return np.r_[out[m:],out[:m].sum()]


def myosin():
    # Buonocore et al., arXiv:q-bio/0504023, p. 7, Table 2, rows in load order.
    print("Myosin II step totals by load. IID 95% Clopper-Pearson intervals, and random-order replay.")
    print("pN         +   -   p_hat  lower   upper  m bits  rule   P(-)     P(0)    P(+)     pending")
    for label,f,b in [("0-0.5",54,9),("0.5-1",40,9),("1-2",29,19)]:
        lo,hi=beta.ppf(.025,f,b+1),beta.ppf(.975,f+1,b)
        m=minimum(F(f,b))
        for tag,rule in [("4r",line(*FAST)),("5d",deterministic(True))]:
            ans=conditional_counts(f,b,rule)
            print(f"{label:8s} {f:3d} {b:3d} {f/(f+b):7.4f} {lo:7.4f} {hi:7.4f}"
                  f" {m:3d} {(m+2).bit_length():3d}    {tag}   "+" ".join(f"{z:8.5f}" for z in ans))
    # Enumeration control for a small unordered multiset.
    rule=line(*FAST)
    init,ops=operators(rule)
    out=[]
    for word in product((0,1),repeat=9):
        if sum(word)!=5:
            continue
        row=np.r_[init,0.,0.,0.]
        for k in word:
            row=row@ops[k]
        out.append(np.r_[row[-3:],row[:-3].sum()])
    np.testing.assert_allclose(np.mean(out,axis=0),conditional_counts(5,4,rule),atol=1e-14)
    require(minimum(F(54,9))==capacity(45/63)[0],"myosin odds")


def dot_metrics(rates):
    # Excursions 00 -> i -> j -> 00. All six three-jump returns are included.
    q=generator(rates)
    jump=q/(-np.diag(q)[:,None])
    weights=[]
    for i,j in ((1,2),(1,3),(2,3)):
        weights.append([jump[0,i]*jump[i,j]*jump[j,0],jump[0,j]*jump[j,i]*jump[i,0]])
    p=np.asarray(weights)/np.sum(weights)
    q=p[:,::-1]
    v=np.abs(p-q).sum()/2
    u=np.max(np.abs(p-q)/(p+q))
    d=np.sum(p*np.log(p/q))
    js=np.sum(p*np.log2(2*p/(p+q)))
    return d,v,u,js


def dots():
    print("Singh et al., Table I. Three-jump returns, six possible paths.")
    print("uV    D       TV      max      JS    sign(m,b)   raw(m,b)  corner bits (sign,raw)")
    for row in np.loadtxt(Path(__file__).with_name("singh-rates.csv"),delimiter=",",skiprows=1):
        rates=row[1:13]
        d,v,u,j=dot_metrics(rates)
        require(v<=u and 2*v*atanh(v)<=d+1e-12,"dot")
        signs,full=set(),set()
        for delta in product((-.005,.005),repeat=12):
            _,a,b,_=dot_metrics(rates+delta)
            signs.add(capacity(a)[1])
            full.add(capacity(b)[1])
        print(f"{int(row[0]):+3d} {d:7.5f} {v:7.5f} {u:7.5f} {j:8.6f}  "
              f"{str(capacity(v)):10s} {str(capacity(u)):10s}  {sorted(signs)}, {sorted(full)}")


if __name__=="__main__":
    print(f"Lower bound on worst directional mean sample count times JS bits: {PRICE:.8f}")
    check_projection()
    design()
    check_moments()
    simulate()
    sweep()
    three_bits()
    correlated()
    myosin()
    dots()
    weak_limit()
