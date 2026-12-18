"""Numerical recognition checks, with explicit scale and precision."""
from mpmath import mp
mp.dps=75
x=mp.mpf('1.85778317566894661409216933')
pi=mp.pi
v=mp.im(mp.polylog(2,mp.exp(1j*pi/3)))
r=mp.exp((pi+(2-1/(2+pi))/pi)/6)
print("RIES last candidate",mp.nstr(r,42),"difference",mp.nstr(r-x,19))
for k in range(2,6):
    print("degree",k,mp.pslq([x**i for i in range(k+1)],tol=mp.mpf('1e-21'),maxcoeff=500,maxsteps=1000))
for desc,basis in [('v3,G,pi',[v,mp.catalan,pi]),('pi,e,log 2',[pi,mp.e,mp.log(2)]),
                   ('pi^2,G,v3',[pi**2,mp.catalan,v])]:
    print("1,D,"+desc,mp.pslq([1,x]+basis,tol=mp.mpf('1e-21'),maxcoeff=500,maxsteps=1000))
print("control",mp.pslq([1,mp.mpf('1.83193118835443803010920703'),mp.catalan],tol=mp.mpf('1e-21'),maxcoeff=500))
