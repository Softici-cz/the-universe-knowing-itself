"""Verify the sharp switch bounds and all equality cases using integers.

See Sections 2, 3 and 6 of Note 27. No floating-point decisions are made.
The edge arrays are also used by predict.py for individual words.
"""
from fractions import Fraction as F
from pathlib import Path
from coefficients import Q as U, pi as PI, CS, BS

if not __debug__:
    raise RuntimeError("Run with Python assertions enabled")


def mul(a, b):
    return a*b // U


def atanh2(x):
    y = mul(x, x)
    t = 0
    for j in range(47, 0, -2):
        t = U//j + mul(t, y)
    return 2*mul(x, t)


def evaluate(a):
    """Fixed-point Lobachevsky function and log(2 sin a)."""
    sign = 1
    if 2*a > PI:
        sign = -1
        a = PI - a
    assert 2*U < 5*a < 8*U
    log_2a = atanh2(U//3) + atanh2((a-U)*U//(a+U))
    y = mul(a//2, a//2)
    c = b = 0
    for j in range(32, 0, -1):
        c = mul(y, c + CS[j])
        b = mul(y, b + BS[j])
    return sign*mul(a, U-log_2a+b), log_2a-c


def layer(a, b, c, extra):
    """Volume and partial derivatives with respect to left, center and right."""
    x = a+c if extra else a+b-c
    y, z = 2*b-x, PI-2*b

    def inside(t, lo, hi):
        assert lo*U < t*1000 < hi*U

    if extra:
        inside(x, 1460, 1940)
        inside(y, 480, 870)
        inside(z, 710, 820)
        inside(z+1, 710, 820)
    else:
        inside(x, 640, 1250)
        inside(y, 640, 1250)
        inside(z, 890, 1850)
        inside(z+1, 890, 1850)
    A, X = evaluate(x)
    B, Y = evaluate(y)
    C, Z = evaluate(2*b)
    return (A+B-C, Y-X, 2*(Z-Y) if extra else 2*Z-X-Y, Y-X if extra else X-Y)


h = 4
D = 1 << (2*h)
m = 2*h + 4
M = 1 << m
w = [int(x) << 18 for x in Path("rule4.txt").read_text().split()]
assert len(w) == 2*D and all(0 < 2*a < PI for a in w)


def code(t):
    # N table index, removing the central 1 bit from the nine-bit window.
    return D + (t % 16) + ((t >> 5) % 16)*16


def dbl(t):
    return bool(t & 16)


def window(a, i, length):
    return sum((int(a[(j+i) % len(a)])-1) << j for j in range(length))


def cycles(a):
    return [window(a, i, m) for i in range(len(a))]


# H followed by N (if present) for each block of the reference periods.
periods = {
    '1': '1.047197551196598',
    '2': '.7853981633974483 1.1780972450961724',
    '12': '.9660817253508022 .9660817253508022 1.2094292028881888',
    '1122': ('.9144748948498901 1.1078795419997958 .9144748948498901 '
             '1.1810481898824581 .7210702476999845 1.1810481898824581'),
}
seen = set()
for a, values in periods.items():
    params = iter(values.split())
    for i in range(len(a)):
        t = window(a, i-h, 2*h+1)
        for j in [t % D] + ([code(t)] if dbl(t) else []):
            assert j not in seen
            seen.add(j)
            w[j] = int(F(next(params))*U)
            assert 0 < 2*w[j] < PI
    assert next(params, None) is None

# Precompute each hinge (10 bits) and non-hinge (8 free bits).
H, N = [], []
for t in range(4*D):
    A = w[code(t) if dbl(t) else t % D]
    B = w[(t >> 1) % D]
    C = w[code(t >> 1) if dbl(t >> 1) else t >> 2]
    H.append(layer(A, B, C, False))
for j in range(D):
    t = j % 16 + 16 + (j >> 4)*32
    N.append(layer(w[t % D], w[code(t)], w[t >> 1], True))


def item(t):
    """Return one block's volume, gradients, double flag and switch flag."""
    a, b, c = H[t % (4*D)], H[(t >> 1) % (4*D)], H[t >> 2]
    left = N[code(t >> 1)-D] if dbl(t >> 1) else a
    right = N[code(t >> 2)-D] if dbl(t >> 2) else c
    extra = int(dbl(t >> 2))
    switch = int(dbl(t >> 1) != dbl(t >> 2))
    return (b[0]+extra*right[0], left[3]+b[2]+right[1],
            extra*(b[3]+right[2]+c[1]), extra, switch)


V, g, n, e, change = map(list, zip(*(item(t) for t in range(M))))
assert (max(map(abs, g+n))+200000)*10 < U
for a in periods:
    assert all((abs(g[t])+abs(n[t])+400000)*10**12 < U for t in cycles(a))


def check(a):
    """Certify reduced costs in units of 1/(4 U^2) on every directed edge."""
    diff = [(V[-1] if e[t] else V[0])-V[t] for t in range(M)]
    c2 = sum(diff[t] for t in cycles(a))  # Both periods have two switches.
    sign = 1 if a == '1122' else -1
    good = {t for b in ('1', '2', a) for t in cycles(b)}
    assert len({t % (M//2) for t in good}) == len(good) == 2+len(a)

    def cost(t):
        val = sign*2*U*(2*diff[t]-c2*change[t])
        if sign > 0 and t not in good:
            val -= 3*(g[t]**2+n[t]**2)
        return val - (0 if t in good else 4*U**2//10000)

    costs = list(map(cost, range(M)))
    d = [0]*(M//2)
    for it in range(100):
        z = d[:]
        for t, wt in enumerate(costs):
            z[t >> 1] = min(z[t >> 1], d[t % (M//2)]+wt)
        if z == d:
            break
        d = z

    # These final checks suffice independently of the relaxation procedure.
    assert all(wt+d[t % (M//2)] >= d[t >> 1] for t, wt in enumerate(costs))
    assert all(costs[t]+d[t % (M//2)] == d[t >> 1] for t in good)
    print(a, 'defect/switch ~', c2/(2*U), 'rounds', it, 'critical edges', len(good))


def period_interval(word):
    edges = cycles(word)
    layers = sum(map(int, word))
    v = F(sum(V[t] for t in edges), U)
    err = F(layers*60000, U)
    return v-err, v+err+F(3*layers, 4*10**24)


# Outward constants used by predict.py, from the period residuals.
a0, a1 = period_interval('1')
b0, b1 = period_interval('2')
assert F('1.014941606409') < a0 <= a1 < F('1.014941606410')
assert F('1.831931188354') < b0 <= b1 < F('1.831931188355')
assert (2*a0+2*b0-period_interval('1122')[1])/2 > F('0.034183669980')
assert (a1+b1-period_interval('12')[0])/2 < F('0.090064005659')

if __name__ == '__main__':
    check('1122')
    check('12')
