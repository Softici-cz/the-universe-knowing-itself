"""Independent high-precision model checks, no network. Run from any working directory."""
from pathlib import Path
from math import ceil
import csv
import mpmath as m
m.mp.dps = 95
base=Path(__file__).resolve().parent
r2,r3=m.sqrt(2),m.sqrt(3)
l8,l12=m.asinh(1)/r2,m.log(2+r3)/r3
C=m.pi/4+l12/2
D=m.mpf(13)/8-15*l8/8
def match(x,y): assert abs(x-y)<m.mpf('1e-80'),(x,y)
match(C,m.quad(lambda x:1/(1-x*x+x**4),[0,1]))
match(D,m.mpf(6)/7*m.hyp2f1(1,4,m.mpf(9)/2,-1))
match(D,1-m.hyp2f1(1,3,m.mpf(7)/2,-1))
match(D,m.mpf(15)/8*m.quad(lambda y:(1-y*y)**3/(2-y*y),[0,1]))
match(D,6/r2*m.quad(lambda x:x**6/m.sqrt(1+x*x),[0,1]))
match((28-8*D)/45,(1+l8)/3)
match(l8,m.dirichlet(1,[0,1,0,-1,0,-1,0,1]))
match(l12,m.dirichlet(1,[0,1,0,0,0,-1,0,-1,0,0,0,1]))
# Round 10 redraw game. Integrate the switch-weighted block count from note 18.
def joint_moment(y):
    prob=(1-y*y)**2/4
    switch=(1-y*y)/(2-y*y)
    return switch*prob/(1-prob)
mixed=m.quad(joint_moment,[0,1])
match(6*C-m.mpf(58)/15+8*D/15-3*mixed,m.pi)
print("Joint duration and switch identity checked.")
root=m.findroot(lambda x:m.tan(x)-2*x,(1,1.3))
assert m.mpf('9.97634071017654e-6')<C-root<m.mpf('9.97634071017656e-6')
print('C',m.nstr(C,45),'\nD',m.nstr(D,45),'\nC-r',m.nstr(C-root,40))
# Distribution of the minimum of two iid uniform thresholds. K includes failure.
# Integral of the probability generating function of periodic terminal scores.
for values,scale,target in [([2,3,4,3],1,m.pi),([2,2,3,3,3,3,4,3,2,2,3,3],2,C),
                            ([7,4,1,7,1,4,7,4],8,D)]:
    period=len(values)
    def f(t):
        if t==1:return 0
        return 2*(1-t)**2*sum(values[j%period]*t**(j-1) for j in range(1,period+1))/(scale*(1-t**period))
    match(m.quad(f,[0,1]),target)
# Repeat an entire class of power-hit probabilities without gigantic samples.
# 4/(k(k+1)(k+2)) = 4/k^3 * sum_j (-1)^j(2^(j+1)-1)/k^j, k>=4.
def B(d):
    # For all d>=2, the absolute series tail after j=339 is less than 10^-100.
    limit=340 if d==2 else int(340/(d-1))+4
    with m.workdps(240):
        return 4*m.fsum((-1)**j*(2**(j+1)-1)*(m.zeta(d*(3+j))-1) for j in range(limit))
square=m.mpf(5)/6+m.pi**2/3-2*m.pi*m.coth(m.pi)+m.pi/r2*m.coth(r2*m.pi)
match(B(2),square)
seen=[]
for d in [2,3,4,5,7,8,11,16,24,32]:
    prob=B(d)
    need=ceil(m.log(m.mpf('0.05'))/m.log1p(-prob))
    if d in [2,3,5,7,11]:seen.append(need)
    row=[d,m.nstr(prob,25),need,m.nstr(8**d*prob,15)]
    for b in (7,8,9):
        row.append(m.nstr(-m.expm1(b**d*m.log1p(-prob)),16))
    if d==2:
        f=(base/'power-hits.csv').open('w',newline='',encoding='utf-8')
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow(['exponent','B_m','draws_95pct','scaled_8m_Bm','at_least_one_b7','at_least_one_b8','at_least_one_b9'])
    writer.writerow(row)
f.close()
assert seen==[77,520,26821,1607299,6442702926],seen
print('Power checks OK. Limit for b=8 is',m.nstr(1-m.exp(-4),16))
