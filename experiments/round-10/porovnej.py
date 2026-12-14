"""Nezávislá numerická kontrola. Spuštění: python porovnej.py (mpmath)."""
from itertools import product, combinations_with_replacement
from bisect import bisect_left
from mpmath import mp

def basis():
    p, e = +mp.pi, +mp.e
    c = p/4 + mp.log(2+mp.sqrt(3))/(2*mp.sqrt(3))
    d = mp.mpf(13)/8 - 15*mp.log(1+mp.sqrt(2))/(8*mp.sqrt(2))
    x = p, e, c, d
    return (mp.mpf(1), *x, *(a*b for a,b in combinations_with_replacement(x,2)))

def sums(w):
    for coeff in product(range(-2,3), repeat=len(w)):
        yield sum(a*b for a,b in zip(w,coeff)), coeff

def check():
    mp.dps = 65
    scale = 10**55
    w = [int(mp.nint(x*scale)) for x in basis()]
    left = sorted(sums(w[:7]))
    assert all(x[0]<y[0] for x,y in zip(left,left[1:]))
    values = [v for v,_ in left]
    best = None
    winners = []
    count = 0
    for s,b in sums(w[7:]):
        count += 1
        i = bisect_left(values,-s)
        for j in (i-1,i,i+1):
            if not 0 <= j < len(left):
                continue
            t,a = left[j]
            if not s+t and not any(a+b):
                continue
            r = abs(s+t)
            if best is None or r<best:
                best = r
                winners = []
            if r==best:
                winners.append((s+t,a+b))
    assert count*len(left)==5**15
    print('1 π e C D π² πe πC πD e² eC eD C² CD D²')
    mp.dps = 100
    for v,z in sorted(winners,reverse=True):
        direct = mp.fdot(z,basis())
        assert abs(scale*direct-v) <= 15
        print(z,v,mp.nstr(direct,80),sep='\n')

if __name__ == '__main__':
    check()
