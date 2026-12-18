"""Nezávislé intervalové vyčíslení rodiny F. Spustit bez přepínače -O."""
import csv
import json
from math import factorial
from pathlib import Path

from flint import arb, ctx

HERE = Path(__file__).resolve().parent
INPUT = HERE.parents[1] / 'spec' / 'F' / 'spec.json'
DIGITS = 330
LEVELS = [(820, 608, 157), (860, 1024, 230), (920, 1536, 316)]


def validate(data):
    assert not data['rejected'] and len(data['models']) == 10
    for d, group in enumerate(data['models'], 2):
        assert group['d'] == d and group['id'] == f'F{d-1:02d}'
        variants = group['variants']
        assert len(variants) == 6
        for key in ('p', 'a', 'sat'):
            assert len({v[key] for v in variants}) == 6
        for i, v in enumerate(variants):
            assert v['id'] == group['id'] + '.' + str(i)
            assert all(type(v[k]) is int for k in ('a', 'p', 'sat', 'l'))
            assert v['a'] > 0 and v['p'] > 2 and v['p'] % 2 == 0
            assert 0 < v['sat'] <= 16 and v['l'] > 0
            terms = v['terms']
            assert len({k for k, _ in terms}) == len(terms) > 0
            assert all(type(k) is int and k > 0 and type(b) is int and b > 0
                       for k, b in terms)


def moment(d, s, log2):
    # J(m,r) = integral z^(m-1) (1+z)^(-r) dz od 0 do 1.
    steps = min(s, d) - 1
    m, r = d - steps, s - steps
    power = arb((1, 1-r))
    if r == 1:
        val = log2
        for i in range(1, m):
            val = arb(1) / i - val
    else:
        assert m == 1
        val = (1 - power) / (r - 1)
    for i in range(steps):
        power = power / 2
        val = ((m+i)*val - power) / (r+i)
    b = d * val
    assert 0 < b < 1
    return b


def coefficients(d, j, M):
    # Mocniny x = 1/(dk), přesné celočíselné dělení formálních řad.
    den = [1]
    for i in range(1, d + 1):
        den.append(0)
        for h in range(i, 0, -1):
            den[h] += (j-i) * den[h-1]
    den[d] -= factorial(d)
    co = [0]*d + [factorial(d)]
    for m in range(d+1, M+1):
        co.append(-sum(den[h] * co[m-h] for h in range(1, d+1)))
    return co


def summation(d, N, M, hurwitz):
    assert N >= 4 and d >= 2 and M >= d
    log2 = arb(2).log()
    B = moment(d, 1, log2)
    partial = arb(0)
    for k in range(N):
        b = moment(d, d*k+1, log2)
        c = moment(d, d*k+d, log2)
        assert b > c
        partial += (b-c)/((1-b)*(1-c))
    plus = coefficients(d, 1, M)
    minus = coefficients(d, d, M)
    rest = sum(hurwitz[m]*(plus[m]-minus[m]) / (d**m)
               for m in range(d, M+1))
    # Horní meze po sečtení přes obě posloupnosti a všechna k >= N.
    zerr = 8*d*arb((1, d-d*N-1)) / ((d*N+1-d)*(1-arb((1,-d))))
    q = arb(2)/N
    merr = 2*(q**(M+1))*(1+arb(N)/M)/(1-q)
    pad = arb(0, (zerr+merr).upper())
    assert rest+pad > 0
    return B, partial+rest+pad, (zerr, merr, (partial+rest).rad())


def power_bound(radius):
    # Pouze horní mez. Ověření přímo ve výpočtové přesnosti.
    assert radius > 0
    e = int(radius.log_base(10).upper().ceil().unique_fmpz())
    while not radius < arb(10)**e:
        e += 1
    return f'1e{e}'


def rounded(x):
    assert x > 0
    e = int(x.log_base(10).floor().unique_fmpz())
    places = DIGITS-1-e
    assert places > 0
    y = x * (10**places)
    n = (y + arb(1)/2).floor().unique_fmpz()
    assert n is not None and abs(y-n) < arb(1)/2
    assert len(str(n)) == DIGITS
    s = str(n).zfill(places+1)
    return s[:-places] + '.' + s[-places:]


def write_csv(name, fields, rows):
    with (HERE/name).open('w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f, lineterminator='\n')
        writer.writerow(fields.split())
        writer.writerows(rows)


def main():
    if not __debug__:
        raise RuntimeError('Spusťte bez -O, jinak by neproběhly kontroly.')
    data = json.loads(INPUT.read_text(encoding='utf-8'))
    validate(data)
    checks, values, previous = [], {}, {}
    for dps, N, M in LEVELS:
        ctx.dps = dps
        hurwitz = {m: arb(m).zeta(N) for m in range(2, M+1)}
        amps = []
        for group in data['models']:
            d = group['d']
            B, T, errors = summation(d, N, M, hurwitz)
            error_bounds = [power_bound(x) for x in errors]
            I = arb.pi() / (d * (arb.pi()/d).sin())
            diag = I*(d-1)/d
            assert T > 0 and diag > 0
            for v in group['variants']:
                key, a = v['id'], v['a']
                scale = 2 / (arb(a).root(d) * (1-B))
                AD = scale * diag
                AS = scale * (diag + I*T)
                R = AD / AS
                assert 0 < AD < AS and 0 < R < 1
                triple = (AD, AS, R)
                fmt = tuple(rounded(x) for x in triple)
                if key in previous:
                    for x, y in zip(triple, previous[key]):
                        assert x.overlaps(y) and rounded(y) == rounded(x)
                previous[key] = triple
                values[key] = fmt[-1]
                checks.append([key, d, dps, ctx.prec, N, M, *error_bounds,
                               *(power_bound(x.rad()) for x in triple), *fmt])
                amps.append([key, d, a, v['p'], v['sat'], v['l'],
                             min(k*v['p'] for k, _ in v['terms']),
                             v['l']*v['p'], *fmt])
        print(f'{dps} míst, N={N}, M={M}, ověřeno {len(amps)} trojic', flush=True)
    assert len(values) == len(amps) == 60 and len(set(values.values())) == 10
    assert len(checks) == 180
    write_csv('convergence.csv', 'id d dps bits N M err_z_lt err_series_lt '
              'rad_T_arith_lt rad_AD_lt rad_AS_lt rad_R_lt AD AS R', checks)
    write_csv('amplitudes.csv', 'id d a p sat l min_pk pl AD AS R', amps)
    (HERE/'values.json').write_text(json.dumps(values, indent=2)+'\n', encoding='utf-8')


if __name__ == '__main__':
    main()
