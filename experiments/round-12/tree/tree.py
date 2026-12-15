"""Two branching laws, identical single-path and pair observations. Python 3.10+ and NumPy."""
from collections import Counter
import csv
from fractions import Fraction as F
from itertools import product, combinations
from pathlib import Path
import math
import numpy as np

OUT=Path(__file__).resolve().parent
N, D, EPS, SEED = 100_000, 12, 0.001, 15122026
def words(parity):
    return [t for t in product(range(2),repeat=3) if sum(t)%2==parity]

def enumerate_two(parity):
    # Draw even for inactive slots. They have no effect on a descendant.
    pool = words(parity)
    frontiers = Counter()
    for root,x,y,z in product(pool,repeat=4):
        leaves=tuple(alive*bit for alive,group in zip(root,(x,y,z)) for bit in group)
        assert sum(root)%2==parity and sum(leaves)%2==parity
        frontiers[leaves]+=1
    assert sum(frontiers.values())==256
    return frontiers

def marginal(distribution, subset):
    h=Counter()
    for x,n in distribution.items():
        h[tuple(x[i] for i in subset)]+=n
    return h

def enumerations():
    pools=[enumerate_two(p) for p in (0,1)]
    assert pools[0][(0,)*9]==76 and pools[1][(0,)*9]==0
    for degree in (1,2):
        for ij in combinations(range(9),degree):
            assert marginal(pools[0],ij)==marginal(pools[1],ij)
    assert marginal(pools[0],(0,1,2))!=marginal(pools[1],(0,1,2))
    with (OUT/'frontiers.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['depth2_bits','even_out_of_256','odd_out_of_256'])
        for t in product(range(2),repeat=9):
            w.writerow([''.join(map(str,t)),pools[0][t],pools[1][t]])

def experiment(parity):
    rng=np.random.Generator(np.random.PCG64(SEED+parity))
    noise=np.random.Generator(np.random.PCG64(SEED+2+parity))
    z=np.ones(N,dtype=np.int64)
    q=0.
    for d in range(1,D+1):
        if parity==0:
            z=2*rng.binomial(z,.75)
            q=.25+.75*q*q
        else:
            z=z+2*rng.binomial(z,.25)
            q=.75*q+.25*q**3
        assert np.all(z%2==parity)
        if parity: assert z.min()>=1
        obs=np.count_nonzero(z==0)
        slots=3**d
        errors=noise.binomial(slots,EPS,N)
        mean=1.5**d
        var=mean*(mean-1)
        acc=(1+(1-2*EPS)**slots)/2
        hit=int(np.count_nonzero((z+errors)%2==parity))
        row=['odd' if parity else 'even',d,N,slots,obs,q,obs/N,math.sqrt(q*(1-q)/N),mean,z.mean(),var,z.var(),acc,hit/N,1-EPS]
        yield [format(float(a),'.12g') if isinstance(a,(float,np.floating)) else a for a in row]

def main():
    enumerations()
    with (OUT/'tree.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('regime depth reps slots extinct_n q_exact q_observed q_se mean_exact mean_observed variance_exact variance_observed accuracy_exact accuracy_observed aggregate_accuracy_exact'.split())
        for parity in (0,1):
            w.writerows(experiment(parity))
    print('Checks passed for 512 weighted assignments, 9 single slots and 36 pairs.')
    print('At depth two extinction in the even regime is',F(76,256))
if __name__=='__main__':main()
