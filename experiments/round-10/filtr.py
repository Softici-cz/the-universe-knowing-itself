"""Dvě propusti, bílý šum a počet vzestupných průchodů. Frekvence se měří v jednotkách f0."""
from math import sqrt,pi,exp,e,inf,acos
from pathlib import Path
import hashlib
import numpy as np
from scipy.integrate import quad
from scipy.special import ndtr
from spolecne import C,D,save,rng

N=2**18
Fs=64
count=32
x=np.fft.rfftfreq(N,1/Fs)
def A(x):return 1/(1-x*x+x**4)
def F(x):return 1/(1+x**4)
def integral(g,end=1):
    return quad(g,0,end,epsabs=1e-13,epsrel=1e-13)[0]
def close(u,v):assert abs(u-v)<1e-11,(u,v)

J=pi/(4*sqrt(2))+(13-8*D)/30
den=2*C-pi/2+pi/(2*sqrt(2))-J
num=C-J
nu=sqrt(num/den)
whole=sqrt(sqrt(2)-1)
h=A(x)*F(x)
cut=np.where(x<=1,h,0.)
def model(spec,a):
    # Var a korelace dvou sousedních normálních vzorků. Při rfft jsou DC a Nyquist jednou.
    wt=spec.copy()
    wt[1:-1]*=2
    v=wt.sum()/N
    rho=float((wt*np.cos(2*pi*x/Fs)).sum()/wt.sum())
    # Přímá integrace pravděpodobnosti X<a a Y>=a podmíněné na X.
    width=sqrt(1-rho*rho)
    def f(t):
        y=a-width*t
        return width*exp(-y*y/2)/sqrt(2*pi)*ndtr((rho*y-a)/width)
    prob=quad(f,0,inf,epsabs=1e-14,epsrel=1e-13)[0]
    if a==0:close(prob,acos(rho)/(2*pi))
    return sqrt(v),prob*Fs

def upward(v,z):
    y=v>=z
    return np.count_nonzero(y&~np.roll(y,1))*Fs/N

def experiment(gen,name):
    slope=15**(1/6)
    cases=[('plne_0',h,0,whole),('rez_0',cut,0,nu),('rez_1',cut,1,nu/sqrt(e)),
           ('rez_2',cut,2,nu*exp(-2)),('treti_mocnina_1',cut,slope,nu*exp(-slope**2/2))]
    preds={tag:model(s,a) for tag,s,a,_ in cases}
    runs=[]
    for j in range(count):
        raw=np.fft.rfft(gen.standard_normal(N))
        full=np.fft.irfft(raw*np.sqrt(h),n=N)
        part=np.fft.irfft(raw*np.sqrt(cut),n=N)
        sigma=preds['rez_1'][0]
        u=part/sigma
        cube=u**3
        assert upward(cube,0)==upward(u,0)
        assert upward(cube,sqrt(15))==upward(u,slope)
        runs.append(dict(id=j,plne_0=upward(full,0),rez_0=upward(part,0),rez_1=upward(part,sigma),
                         rez_2=upward(part,2*sigma),treti_mocnina_1=upward(cube,sqrt(15)),
                         podil_vykonu=np.mean(part**2)/np.mean(full**2)))
    save('filtr-'+name,runs)
    info=[]
    for tag,s,a,v0 in cases:
        vals=np.array([r[tag] for r in runs])
        se=vals.std(ddof=1)/sqrt(count)
        v=vals.mean()
        sigma,disc=preds[tag]
        info.append(dict(beh=name,pokus=tag,spojite=v0,diskretni=disc,simulace=v,se=se,z=(v-disc)/se,
                         prah_v_puvodnich_sigma=a,sigma_pred_transformaci=sigma))
        print(tag, 'teorie, diskrétní, odhad, se, z',*(round(v,8) for v in (v0,disc,v,se,(v-disc)/se)))
    print('Průměrný podíl výkonů',np.mean([r['podil_vykonu'] for r in runs]))
    if name=='novy':assert abs(info[2]['z'])<5
    return info

if __name__=='__main__':
    assert hashlib.sha256(Path('plan/prah.md').read_bytes()).hexdigest()==Path('plan/prah.sha256').read_text().split()[0]
    close(integral(A),C)
    close(integral(F),J)
    close(integral(lambda t:48*t**6*(1-t*t)*F(t)**4),D)
    close(integral(lambda t:A(t)*F(t)),den)
    close(integral(lambda t:A(t)*F(t)*t*t),num)
    close(integral(lambda t:A(t)*F(t),inf),pi/(2*sqrt(2)))
    close(integral(lambda t:t*t*A(t)*F(t),inf),pi/2-pi/(2*sqrt(2)))
    print('J, I0, I2',J,den,num)
    print('Úbytky výkonu, průchodů',1-den/(pi/(2*sqrt(2))),1-nu/whole)
    save('filtr',experiment(np.random.default_rng(20261214),'replika')+experiment(rng(2),'novy'))
