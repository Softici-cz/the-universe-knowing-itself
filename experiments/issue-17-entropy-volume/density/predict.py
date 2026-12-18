"""Enclose twice the bundle volume divided by total block length.

Use an even cyclic word, for instance python3 predict.py 11211222.
With no argument, read a single word from standard input.
"""
from fractions import Fraction as F
import sys
import short as s


def density_bounds(a):
    n = len(a)
    if not n or n % 2:
        raise ValueError("use a nonempty even number of blocks")
    if any(x not in "12" for x in a[:s.m]):
        raise ValueError("block lengths must be 1 or 2")

    doubles = switches = volume = gradient_sq = 0
    edge = s.window(a, 0, s.m)
    for i, block in enumerate(a):
        doubles += block == "2"
        switches += block != a[i - 1]
        volume += s.V[edge]
        gradient_sq += (abs(s.g[edge]) + 200000)**2
        if s.e[edge]:
            gradient_sq += (abs(s.n[edge]) + 200000)**2
        incoming = a[(i + s.m) % n]
        if incoming not in "12":
            raise ValueError("block lengths must be 1 or 2")
        edge = (edge >> 1) | ((incoming == "2") << (s.m - 1))

    length = n + doubles
    base_lo = F('1.014941606409') * (n - doubles) + F('1.831931188354') * doubles
    base_hi = F('1.014941606410') * (n - doubles) + F('1.831931188355') * doubles
    coarse = (base_lo - F('0.090064005659') * switches,
              base_hi - F('0.034183669980') * switches)

    v = F(volume, s.U)
    err = F(60000 * length, s.U)
    local = (v - err, v + err + F(3 * gradient_sq, 4 * s.U**2))
    ans = (max(coarse[0], local[0]), min(coarse[1], local[1]))
    assert ans[0] <= ans[1]
    return doubles, switches, tuple(tuple(2*y/length for y in z) for z in (coarse, ans))


def out(v):
    return '%d.%012d' % divmod(v, 10**12)


if __name__ == '__main__':
    word = sys.argv[1] if len(sys.argv) > 1 else sys.stdin.read().strip()
    k, r, bounds = density_bounds(word)
    print("blocks", len(word), "doubles", k, "changes", r)
    for title, (x, y) in zip(['counts', 'intersection'], bounds):
        print(title, out((x*10**12)//1), out(-((-y*10**12)//1)))
