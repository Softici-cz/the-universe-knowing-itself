"""Checks for notes 09–11. Standard library only, no network or randomness."""
import csv
from fractions import Fraction
from math import acos, acosh, comb, fsum, isclose, pi, sqrt
from pathlib import Path


def area(f, a=0, b=1, n=16384):
    """Composite Simpson rule with an even number of subintervals."""
    h = (b-a)/n
    middle = fsum((2 if i % 2 == 0 else 4) * f(a+i*h) for i in range(1, n))
    return h/3 * (f(a)+middle+f(b))


def share(q):
    if q == 0.5:
        return 0.5 + 1/pi
    x = 2*q
    angle = acosh(x) if x > 1 else acos(x)
    return 0.5 + angle/(pi*sqrt(abs((x-1)*(x+1))))


def check_curve():
    def integral(q):
        return area(lambda x: 1/((1-x*x)**2+(x/q)**2))

    for q in (0.25, sqrt(3)/4, 0.5, 1, 3.5, 13):
        i = integral(q)
        assert isclose(i, share(q)*pi*q/2, rel_tol=1e-11)
        print(f'Q={q:10.7f}   I={i:.10f}   B={share(q):.10f}')
    assert isclose(share(sqrt(3)/4), 5/6, abs_tol=1e-14)
    assert isclose(share(0.25), 0.5+2*sqrt(3)/9, abs_tol=1e-14)
    assert abs(273*integral(1)-208*integral(3.5)+35*integral(13)) < 1e-8


def binomial_tail(n, p, k):
    """P(X >= k) from weights relative to the mode, avoiding underflow at 0."""
    m = int((n+1)*p)
    w = [0.]*(n+1)
    w[m] = 1.
    for j in range(m, n):
        w[j+1] = w[j]*(n-j)/(j+1)*p/(1-p)
    for j in range(m, 0, -1):
        w[j-1] = w[j]*j/(n-j+1)*(1-p)/p
    return fsum(w[k:])/fsum(w)


def check_rides():
    curves = (lambda u: 1/(1-u*u+u**4), lambda u: 1/(1-4*u*u*(1-u)**2))
    for split, k, goal in [(0.5, 1038, .948280), (.625, 759, .970088), (.62, 770, .970106)]:
        # Count late arrivals even for the half rule. Times have a continuous density.
        p = [area(f, split, 1)/area(f) for f in curves]
        for e in (0., .05, .1):
            hit, false = [binomial_tail(2000, e+(1-2*e)*v, k) for v in p]
            ba = (1+hit-false)/2
            if e == 0:
                assert round(ba, 6) == goal
            print(f'{split:5.1%}  flips {e:3.0%}  hit {hit:.6f}  false alarm {false:.6f}  BA {ba:.6f}')


def check_archive():
    same = different = unknown = 0

    def event(selected, r):
        return sum(Fraction(a*b, 11*comb(10, i+j))
                   for i, a in enumerate(selected) for j, b in enumerate(r))

    with Path(__file__).with_name('archive-profiles.csv').open() as source:
        for row in csv.DictReader(source):
            a, b, r = (list(map(int, row[s].split())) for s in ('A_selected', 'B_selected', 'R'))
            assert len(a) == len(b) == len(r) == 6
            count = int(row['pairs'])
            if a == b:
                same += count
            elif event(a, r) != event(b, r):
                different += count
            else:
                unknown += count
    assert (same, different, unknown) == (131, 19, 0)
    print(f'Archive pairs with equal laws {same}, different {different}, unresolved {unknown}')
    print(f'Expected accuracy bound {(same/2+different)/(same+different):.4%}')


if __name__ == '__main__':
    check_curve()
    check_rides()
    check_archive()
