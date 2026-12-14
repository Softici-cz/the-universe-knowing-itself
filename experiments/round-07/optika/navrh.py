import numpy as np
from math import log

def bit(t, par):
    t = np.asarray(t)
    b = ((t >= 0.55) & (t < 0.95)).astype(int)
    return int(b) if b.ndim == 0 else b

def kontrola_bit(t, par):
    b = (np.asarray(t) >= 0.5).astype(int)
    return int(b) if b.ndim == 0 else b

def kalibruj(zaznamy):
    def odhad(f, c):
        return float(np.mean([f(r['casy'], None).mean()
                              for r in zaznamy if r['druh'] == c]))
    return {name: [odhad(f,c) for c in 'PR']
            for name,f in [('okno',bit),('pulka',kontrola_bit)]}

def rozhodni(k, N, par):
    p, r = par['okno']
    return 'P' if k*log(p/r)+(N-k)*log((1-p)/(1-r)) >= 0 else 'R'

def kontrola_rozhodni(k, N, par):
    return 'P' if k >= N*sum(par['pulka'])/2 else 'R'
