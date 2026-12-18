"""Periodic words, Wynn acceleration and comparisons to rational bounds."""
from mpmath import mp
from fractions import Fraction
import sys
import csv
mp.dps=55
def periods(filename):
    t=[l.strip().split() for l in open(filename)]
    assert [(int(k),int(j)) for k,j,s in t]==[(n,i) for n in range(1,26) for i in range(n+1)]
    def poly(n):
        a=[mp.mpf(s)*2/n for k,j,s in t if int(k)==n]
        # a[j] already includes all binomial multiplicities
        return [mp.fsum(a[j]*(-1)**(i-j)*mp.binomial(n-j,i-j) for j in range(i+1)) for i in range(n+1)]
    return [poly(n) for n in range(1,26)]
def estimate(ps,p,n=24,r=3):
    assert 0< n-4*r<=n<=len(ps)
    v=[mp.polyval(q[::-1],p) for q in ps[n-1-4*r:n:2]]
    b=[0]*len(v)
    for j in range(2*r):
        v,b=[b[i+1]+1/(v[i+1]-v[i]) for i in range(len(v)-1)],v
    return v[0]/(1+p)
if __name__=='__main__':
    filename=sys.argv[1] if len(sys.argv)>1 else 'cycles.txt'
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled")
    ps=periods(filename)
    for n, r in [(24, 5), (25, 5), (25, 6)]:
        assert mp.nstr(estimate(ps, mp.mpf('0.5'), n, r), 27) == "1.85778317566894661409216933"
    v3=mp.im(mp.polylog(2,mp.exp(1j*mp.pi/3)))
    for n in range(1,26):
        assert abs(estimate(ps,0,n,0)-2*v3)<mp.mpf('1e-25')
        assert abs(estimate(ps,1,n,0)-2*mp.catalan)<mp.mpf('1e-25')
    for n,r in [(20,0),(24,0),(22,3),(24,3),(24,5),(25,3),(25,5),(25,6)]:
        print(n,r,mp.nstr(estimate(ps,mp.mpf('0.5'),n,r),33))
    for n,r in [(22,3),(24,3),(25,4)]:
        fn=lambda p:estimate(ps,p,n,r)
        x=mp.findroot(lambda p:mp.diff(fn,p),(.8,.95))
        c=mp.findroot(lambda p:fn(p)-2*mp.catalan,(.75,.85))
        print('n, order, p, D, second point, slope at 1/2, curvature at min')
        print(n,r,*(mp.nstr(v,24) for v in [x,fn(x),c,mp.diff(fn,.5),mp.diff(fn,x,2)]))
    import check_curve as cert
    cert.check()
    with open('curve.csv','w',newline='') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow(['p','D_estimate','D_lower','D_upper'])
        for j in range(1001):
            p=mp.mpf(j)/1000
            x=estimate(ps,p) if j not in (0,1000) else (2*v3 if j==0 else 2*mp.catalan)
            a,b=cert.density(Fraction(j,1000))
            assert a<Fraction(str(x))<b
            def fmt(z):return '%d.%015d'%divmod(z,10**15)
            out.writerow([str(p),mp.nstr(x,19),fmt((a*10**15)//1),fmt(-((-b*10**15)//1))])
