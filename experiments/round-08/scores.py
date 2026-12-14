#!/usr/bin/env python3
"""Check all scores without importing the generator or reading calibration sets."""
import csv
import numpy as np
from scipy.stats import binom
from scipy.special import roots_legendre

metody = ['pulka', 'rozdil', 'solo', 'dvojice', 'vedouci', 'ideal']
t = np.arange(1, 32)
x, vahy = roots_legendre(32)


def integrace(g, e, ra, rb, slozena):
    # Split at every sensor jump and refine near one to resolve
    # the square root in the transition probability.
    h = (t / 32)**(1/g)
    if slozena:
        skoky = np.sqrt((1 + np.array([[-1], [1]]) * np.sqrt(1-h))/2)
    else:
        skoky = np.array([h, np.sqrt(1-h*h)])
    body = np.unique(np.r_[0., skoky.ravel(), 1.-0.1**np.arange(1, 12), 1.])
    du = np.diff(body)[:, None]/2
    u = body[:-1, None]+du*(1+x)
    v = np.sqrt(1-u*u)
    p = u*u*(1-u*u)
    hmota = p*du*vahy
    hmota /= hmota.sum()
    # Chance of a reading >= t on the original and opposite branches.
    def vysoko(z):
        return (1-e)*(32*z.ravel()[:, None]**g >= t)+e*(32-t)/32
    a = vysoko(4*p if slozena else u)
    b = a if slozena else vysoko(v)
    def svet(r):
        druhe = a + (r*u/(u+v)).reshape(-1, 1)*(b-a)
        return np.sum(hmota.reshape(-1, 1)*(a*(1-druhe)+(1-a)*druhe), axis=0)
    return np.array([svet(ra), svet(rb)])


def skore(radek):
    par = [float(radek[k]) for k in ('g','chyba','rA','rB','slozena')]
    q = integrace(*par)
    # Sum all 30 count probabilities directly.
    pmf = binom.pmf(np.arange(30), 29, q[:, :, None])
    pod = np.pad(pmf.cumsum(-1), ((0,0),(0,0),(1,0)))
    nad = np.pad(pmf[:, :, ::-1].cumsum(-1)[:, :, ::-1], ((0,0),(0,0),(0,1)))
    tab = (nad+pod[::-1])/2
    hodnoty = []
    for jmeno in metody:
        prah, mez, tip = radek[jmeno+'_volba'].split('/')
        i, k = int(prah), int(mez)
        assert 1 <= i <= 31 and 0 <= k <= 30 and tip in ('A','B')
        assert jmeno != 'pulka' or i == 16
        s = tab[int(tip == 'B'), i-1, k]
        if jmeno == 'ideal':
            assert tab.max()-s < 1e-12
        if par[-1]:
            assert np.array_equal(q[0], q[1]) and float(radek[jmeno]) == .5
            assert np.max(np.abs(tab-.5)) < 1e-12
        hodnoty.append(s)
    return hodnoty


if __name__ == '__main__':
    rng = np.random.default_rng(81564)
    for skupina, n in [('hlavni',160), ('slaba',120), ('slozena',80)]:
        with open('vystupy/'+skupina+'.csv') as f:
            data = list(csv.DictReader(f))
        assert len(data) == n
        for i, r in enumerate(data):
            assert int(r['id']) == i and int(r['slozena']) == (skupina == 'slozena')
            assert sorted(map(float,(r['rA'],r['rB']))) == ([.3,.7] if skupina == 'slaba' else [0.,1.])
        v = np.array([skore(r) for r in data])
        ref = np.array([[float(r[m]) for m in metody] for r in data])
        chyba = abs(v-ref).max()
        print(skupina, v.size, chyba, v.mean(0))
        assert chyba < 1e-12
        if skupina == 'hlavni':
            idx = rng.integers(n, size=(10000,n))
            for z in [v[:,2], v[:,2]-v[:,0], v[:,2]-v[:,1], v[:,3]-v[:,2], v[:,4]-v[:,2]]:
                print(z.mean(), np.percentile(z[idx].mean(1), [2.5,97.5]))
