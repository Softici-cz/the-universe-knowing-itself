"""Small independent implementation with direct dense Newton and polylogarithms.
Checks selected periods and all 4,096 words of length 12 by the C++ cycle solver
when a file of individual values is also supplied.
"""
import sys
import mpmath as mp
from fractions import Fraction
from predict import density_bounds
mp.mp.dps=55
def direct(word):
    types=''.join('H' if i=='1' else 'HN' for i in word)
    n=len(types)
    def terms(w):
        for i,k in enumerate(types):
            u,v,z=w[i-1],w[i],w[(i+1)%n]
            x=u+z if k=='N' else u+v-z
            yield x,2*v-x,mp.pi-2*v
    def gradient(*w):
        g=[0]*n
        for i,(x,y,z) in enumerate(terms(w)):
            a,b,c=[mp.log(mp.sin(q)) for q in (x,y,z)]
            g[i-1]+=b-a
            g[i]+=2*c-2*b if types[i]=='N' else 2*c-b-a
            g[(i+1)%n]+=b-a if types[i]=='N' else a-b
        return g
    x0=[mp.mpf('.94') if t=='H' else mp.mpf('1.23') for t in types]
    w=mp.findroot(gradient,x0,tol=mp.mpf('1e-48'))
    assert max(map(abs,gradient(*w)))<mp.mpf('1e-42')
    angles=[a for triple in terms(list(w)) for a in triple]
    assert min(angles)>0
    return sum(mp.im(mp.polylog(2,mp.exp(2j*a))) for a in angles)/n
for word in ['11','22','12','1122','11211222','11112222','21121211','121221221111']:
    x=direct(word)
    l,u=density_bounds(word)[2][1]
    assert l<Fraction(str(x))<u
    print(word,mp.nstr(x,42))
if len(sys.argv)>1:
    total=0
    for i,line in enumerate(open(sys.argv[1])):
        a,x=line.split()
        assert a==format(i,'012b').translate(str.maketrans('01','12'))
        l,u=density_bounds(a)[2][1]
        assert l<Fraction(x)<u
        total+=1
    assert total==4096
    print('12-block verification:',total,'passed')
