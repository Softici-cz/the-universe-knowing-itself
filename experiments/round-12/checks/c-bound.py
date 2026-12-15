from fractions import Fraction as F
from math import factorial

def atan_sum(q, n):
    return sum(F((-1)**j, (2*j+1)*q**(2*j+1)) for j in range(n))

n = 80
lo = atan_sum(2,n) + atan_sum(3,n)
lo += sum(F(1, (2*j+1)*3**(j+1)) for j in range(n))
hi = lo + sum(F(1,(2*n+1)*q**(2*n+1)) for q in (2,3))
hi += F(1, 2*(2*n+1)*3**n)
step = F(1, 10**35)
cl = 116557116154792148338120797326007863 * step
rl = 116556118520721130683391797795856066 * step
assert 1 < rl < rl+step < cl < lo < hi < cl+step < F(6,5)

def trig(x, shift, n):
    return sum((-1)**j * x**(2*j+shift)/factorial(2*j+shift)
               for j in range(n))

def slope(x):
    sl, su = (trig(x,1,j) for j in (20,21))
    dl, du = (trig(x,0,j) for j in (20,21))
    assert 0 < dl < du and 0 < sl < su
    return sl/(x*du), su/(x*dl)

assert slope(rl)[1] < 2 < slope(rl+step)[0]
a, b = 1181052357217856, 590514972454017
c, d = 8479979039817729, 4239909059497282
assert c*b - a*d == 1
assert F(a,b) < slope(cl)[0] < slope(cl+step)[1] < F(c,d)
print("Minimum possible denominator:", b+d)
