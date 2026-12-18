"""Nezávislý pokus o nalezení jednoduchého vztahu. Spustit python3 check.py."""
import json
from pathlib import Path
from math import comb, factorial
from mpmath import mp

spec=json.loads((Path(__file__).parent.parent/'spec/F/spec.json').read_text())
dims=[m['d'] for m in spec['models']]
assert dims==list(range(2,12))
for m in spec['models']:
    vs=m['variants']
    assert len(vs)==6
    assert all(len({v[key] for v in vs})==6 for key in ('a','p','sat'))
    for v in vs:
        assert v['a']>0 and v['p']>2 and v['p']%2==0 and 1<=v['sat']<=16
        assert v['l']>=1 and all(k>0 and b>0 for k,b in v['terms'])

def value(d,precision):
    # Pro velká s nahradíme integrál na (0,1) integrálem na (0,∞).
    # Potom má L jednoduché póly a diference lze sečíst přes digamu.
    mp.dps=precision
    N=(4*precision)//d+6
    coeff=[1]
    for j in range(1,d+1):
        coeff=[a-j*b for a,b in zip(coeff+[0],[0]+coeff)]
    coeff[-1]-=factorial(d)
    poles=mp.polyroots(coeff,maxsteps=1000,extraprec=150)
    def term(s):
        def integral(a):
            if a==0: return mp.log(2)
            return (mp.power(2,a)-1)/a
        b=d*mp.fsum((-1)**(d-1-j)*comb(d-1,j)*integral(j+1-s) for j in range(d))
        return b/(1-b)
    def asympt(r):
        dp=mp.polyval(coeff,r,derivative=True)[1]
        return factorial(d)*(mp.digamma(N+1-r/d)-mp.digamma(N+(1-r)/d))/(d*dp)
    tail=mp.fsum(asympt(r) for r in poles)
    assert abs(tail.imag)<mp.power(10,-precision+10)
    total=mp.fsum(term(d*k+1)-term(d*k+d) for k in range(N))+tail.real
    return (d-1)/(d-1+d*total)

def search(r):
    basis=[1,mp.pi,mp.pi**2,mp.ln(2),mp.ln(2)**2,mp.pi*mp.ln(2),mp.catalan,mp.zeta(3)]
    def test(v):
        return mp.pslq(v,tol=mp.mpf('1e-70'),maxcoeff=10000,maxsteps=1500)
    return [test([1,r,r**2,r**3,r**4,r**5]),test([r,r*r]+basis),test([1/r]+basis)]

if __name__=='__main__':
    for d in dims:
        low=value(d,100)
        one=search(low)
        high=value(d,200)
        two=search(high)
        assert abs(low-high)<mp.mpf('1e-90')
        assert one==two
        print(d,mp.nstr(high,32),two,flush=True)
