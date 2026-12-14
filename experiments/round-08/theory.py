"""Check moments, crossing probabilities and parity without importing a simulator."""
from fractions import Fraction as F
from math import comb, factorial, sqrt, pi, log, isclose
from itertools import combinations, product
from collections import Counter
from scipy.integrate import quad

def integral(f):
    return quad(f,0,1,epsabs=1e-13,epsrel=1e-13)[0]

def close(a,b):
    if not isclose(a,b,abs_tol=1e-12,rel_tol=1e-12):
        raise ValueError((a,b))

p=lambda u:u*u*(1-u*u)
mu=integral(p)
close(mu,2/15)
close(integral(lambda u:p(u)**2),8/315)
C=pi/4+log(2+sqrt(3))/(2*sqrt(3))
close(C,integral(lambda u:1/(1-p(u))))
for q in (0,.5,1.):
    A=integral(lambda u:p(u)/(1-(1-q)*p(u)))
    M=1+A/(1-q*A)
    close(M,integral(lambda u:(1+q*p(u)*M)/(1-(1-q)*p(u))))
    if q==1:close(M,15/13)
    if q==0:close(M,C)
    print(f'q={q:.1f} M={M:.12f} P(K>=3)={mu**2+(1-q)*4/525:.12f}')
# Probability of a switch at the optimal threshold.
t=1/sqrt(2)
v=lambda u:sqrt(1-u*u)
D=13/8-15/(8*sqrt(2))*log(1+sqrt(2))
close(D,integral(lambda u:p(u)*u/(u+v(u)))/mu)
# After a full refresh the second value is uniform and the first weighted by p.
H=15/(8*sqrt(2))-7/8
first=quad(p,0,t)[0]/mu
close(H,first*(1-t)+(1-first)*t)
maxflip=2-7/(4*sqrt(2))
close(maxflip,quad(lambda u:p(u)*u/v(u),0,t)[0]/mu+quad(p,t,1)[0]/mu)
print('D, H, maximum',D,H,maxflip)
print('Accuracy for four pairs and expected cost',1-(1-D)**4/2,4/mu)
# Two mechanisms with equal crossing rates.
assert 0 < H/D < 1
for q,r in product((0,.1,.4,.9),(.0,.2,.6,1.)):
    tail=mu**2+(1-q)*4/525
    crossing=(1-q)*r*D+q*H
    qhat=1-(tail-mu**2)*525/4
    rhat=(crossing-qhat*H)/((1-qhat)*D)
    close(q,qhat)
    close(r,rhat)
# Matching moments and the first discrepancy.
for h in range(1,26):
    for k in range(h+1):
        gap=sum((-1)**i*comb(h,i)*F(i+1,h+2)**k for i in range(h+1))/2**(h-1)
        assert gap==(F((-1)**h*factorial(h),2**(h-1)*(h+2)**h) if k==h else 0)
# All coordinate subsets up to length eight.
for n in range(3,9):
    words=list(product((0,1),repeat=n))
    for k in range(1,n):
        for js in combinations(range(n),k):
            counts=[Counter(tuple(w[j] for j in js) for w in words if sum(w)%2==i) for i in range(2)]
            assert counts[0]==counts[1]
print('Moments through h=25 and parity examples through n=8 verified.')
