"""Intervalový důkaz pro všechny polynomy celkového stupně nejvýše 2, výška nejvýše 2."""
from itertools import combinations_with_replacement
from relace import bounds
from fractions import Fraction
from decimal import Decimal, getcontext

def weights():
    e,p,c,d=bounds()
    v=[p,e,c,d]
    # Všechny meze jsou kladné. Každý monom je monotónní v argumentech.
    mon=[(Fraction(1),Fraction(1)),*v]+[(a*b,x*y) for (a,x),(b,y) in combinations_with_replacement(v,2)]
    assert len(mon)==15 and all(0<a<=b for a,b in mon)
    return mon

def partial(k):
    # Vyjádření kódu základem 5. Každá cifra je koeficient zvětšený o 2.
    r=[(0,0)]
    for x in k:
        r=[(v+f*x,5*code+f+2) for v,code in r for f in range(-2,3)]
    r.sort()
    assert all(x[0]<y[0] for x,y in zip(r,r[1:]))
    assert r[len(r)//2]==(0,len(r)//2)
    return r[len(r)//2:]

def decode(c,n):
    out=[]
    for i in range(n):
        c,d=divmod(c,5)
        out.append(d-2)
    assert c==0
    return tuple(reversed(out))

def solve():
    m=weights()
    scale=10**36
    iv=[(int(l*scale//1),-int(-h*scale//1)) for l,h in m]
    # Celá čísla ve škále 2*scale a jednotná horní mez chyby.
    x=[l+h for l,h in iv]
    err=2*sum(h-l for l,h in iv)
    # Obě poloviny rozsahu koeficientů jsou symetrické kolem nuly.
    # Pro dané velikosti stačí hledat rozdíl. Nenulový součet stejných
    # znamének je alespoň tak velký jako menší kladný člen s druhou částí 0.
    left=partial(x[:8])
    right=partial(x[8:])
    # Nejmenší absolutní rozdíl dvou hodnot v barevně rozlišených
    # setříděných seznamech nastane mezi sousedy, případně proti nule.
    # Kontrolujeme také druhou nejmenší vzdálenost pomocí dvou sousedů
    # v každém směru (včetně okolí společné nuly).
    i=0
    best=[]
    for val,code in left:
        while i<len(right) and right[i][0]<val:i+=1
        for other,c in right[max(i-2,0):i+3]:
            if val==other==0:continue
            val0=abs(val-other)
            if len(best)<2 or val0<best[-1][0]:
                best=sorted(best+[(val0,code,c,val-other)])[:2]
    first,second=best
    assert first[0]>err
    assert min(second[0],left[1][0]+right[1][0])>first[0]+2*err
    z=decode(first[1],8)+tuple(-q for q in decode(first[2],7))
    if first[3]<0:z=tuple(-q for q in z)
    assert first[0]==sum(a*b for a,b in zip(z,x))
    assert z==(2,0,0,-2,2,-2,1,0,2,1,1,-1,-1,0,-1)
    getcontext().prec=60
    low=Decimal(first[0]-err)/(2*scale)
    high=Decimal(first[0]+err)/(2*scale)
    print('Počet nenulových polynomů',5**15-1)
    print('Pořadí 1 π e C D π² πe πC πD e² eC eD C² CD D²')
    print('Koeficienty nejbližšího, kladné znaménko',z)
    print('Meze pro minimum absolutní hodnoty',low,high)
    print('Dolní mez pro ostatní až na znaménko',Decimal(min(second[0],left[1][0]+right[1][0])-err)/(2*scale))
    return z

if __name__=='__main__':solve()
