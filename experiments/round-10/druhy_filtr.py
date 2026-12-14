"""Doplňková simulace po odchylce v transformovaném signálu v původním běhu."""
import hashlib
from pathlib import Path
from math import sqrt,pi,exp,cos,acos
import numpy as np
from scipy.integrate import quad
from spolecne import save

assert hashlib.sha256(Path('plan/dodatek.md').read_bytes()).hexdigest()==Path('plan/dodatek.sha256').read_text().split()[0]
g=np.random.default_rng(np.random.SeedSequence(int(Path('test/seed.txt').read_text(),16)).spawn(4)[3])
N=2**18
Fs=64
x=np.arange(N//Fs+1)*(Fs/N)
weights=1/((1+x**4)*(1+x**4-x*x))
weights[1:]*=2
weights/=weights.sum()
rho=sum(weights*np.cos(x*2*pi/Fs))
def expect(a):
    # Úhlová integrace rozdílu dvou bivariátních pravděpodobností.
    return Fs/(2*pi)*quad(lambda t:exp(-a*a/(1+cos(t))),0,acos(rho))[0]
def rate(sig,threshold):
    return float(np.mean((sig[1:]>=threshold)&(sig[:-1]<threshold))*Fs)
rows=[]
for j in range(128):
    z=(g.standard_normal(x.size)+1j*g.standard_normal(x.size))*np.sqrt(weights)/2
    z[0]=z[0].real*2
    signal=np.fft.irfft(z,n=N,norm='forward')
    rows.append(dict(id=j,prvni=rate(signal,1.),treti=rate(signal*signal*signal,sqrt(15.))))
save('druhy-filtr',rows)
stats=[]
for key,thr in [('prvni',1.),('treti',15**(1/6))]:
    v=np.array([r[key] for r in rows])
    ref=expect(thr)
    se=v.std(ddof=1)/sqrt(len(rows))
    row=dict(pokus=key,diskretni=ref,simulace=v.mean(),se=se,z=(v.mean()-ref)/se)
    print(row)
    stats.append(row)
save('druhy-filtr-souhrn',stats)
