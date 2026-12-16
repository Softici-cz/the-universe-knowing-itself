"""Note 26. Autonomous finite-state tests of equal-sized heat transfers.

Run with Python 3.12. All decisions here use exact rational arithmetic.
The working rows of a rule specify the next state for each input (- then +).
A stochastic branch lists (destination, probability) pairs. The last three
indices stand for negative, neutral and positive in the three-way tests.
"""
from fractions import Fraction as F
from itertools import accumulate
from math import comb


def require(condition, label):
    if not condition:
        raise AssertionError(label)


def gate(go, stay, chance):
    return [(go, chance), (stay, 1-chance)]


def sure(j):
    return [(j, F(1))]


def line(m, c, e, t):
    """Reflecting counter with a neutral gate at the middle. State indices 0..m-1."""
    rows = []
    for i in range(m):
        pos = 2*i-(m-1)
        pair = []
        for sign in (-1, 1):
            j = i+sign
            if pos == 0:
                branch = gate(m+1, j, t)
            elif not 0 <= j < m:
                branch = gate(m+1+sign, i, e)
            elif pos*sign > 0:
                branch = gate(j, i, c)
            elif pos*(pos+2*sign) < 0:
                branch = gate(m+1, j, t)
            else:
                branch = sure(j)
            pair.append(branch)
        rows.append(pair)
    start = [m//2] if m%2 else [m//2-1, m//2]
    return rows, start, 3


SMALL = (12, F(9,16), F(1,8192), F(137,2**20))
FAST = (13, F(1,2), F(1,128), F(19,4096))
WEAK = (27, F(3,4), F(1,64), F(5,512))


def binary():
    """Only asks whether the previously specified positive direction wins."""
    rows = []
    for i in range(6):
        down = sure(i-1) if i else gate(6, i, F(1,32))
        up = gate(i+1, i, F(1,2)) if i < 5 else gate(7, i, F(1,32))
        rows.append((down, up))
    return rows, [3], 2


# Deterministic witnesses found by searching monotone downward steps.
# They are given explicitly so the search is not needed to verify the result.
DOWN11 = [0,1,2,3,4,4,4,5,5,6,8]
DOWN13 = [0,1,2,3,4,4,5,6,7,7,8,8,8]


def deterministic(three):
    # Local labels 1..n. A positive input advances by one. Label 0 means no.
    down = DOWN13 if three else DOWN11
    n = len(down)
    start = 5 if three else 4
    m = 2*n if three else n
    rows = []
    for stage in range(1+int(three)):
        if not three:
            no, yes = m, m+1
        elif stage == 0:
            no, yes = n+start-1, m+2
        else:
            no, yes = m+1, m
        for i, d in enumerate(down):
            lower = sure(stage*n+d-1 if d else no)
            upper = sure(stage*n+i+1 if i+1 < n else yes)
            rows.append((upper, lower) if stage else (lower, upper))
    return rows, [start-1], 3 if three else 2


def solve(rule, p):
    """Solve (I-T) [H E] = [B 1] for absorption probabilities and mean duration."""
    rows, start, labels = rule
    m = len(rows)
    matrix = []
    for i, pair in enumerate(rows):
        row = [F(0)]*(m+labels+1)
        row[i] = row[-1] = F(1)
        for prob, branch in zip((1-p,p),pair):
            require(sum(w for _,w in branch) == 1, "gate sum")
            for j, weight in branch:
                require(0 <= j < m+labels and 0 <= weight <= 1, "invalid transition")
                row[j] += (1 if j >= m else -1)*prob*weight
        matrix.append(row)
    for i in range(m):
        pivot = matrix[i][i]
        require(pivot != 0, "nonabsorbing subchain")
        matrix[i] = [v/pivot for v in matrix[i]]
        for k, row in enumerate(matrix):
            if k != i and row[i]:
                matrix[k] = [a-row[i]*b for a,b in zip(row, matrix[i])]
    out = [sum(matrix[i][j] for i in start)/len(start) for j in range(m,m+labels+1)]
    require(min(out)>=0 and sum(out[:-1])==1, "total mass")
    return out


def odds_from_excursions(config, p):
    """Independent derivation by summing attempts between returns to the centre."""
    m,c,e,t = config
    k = m//2

    def g(x):
        return 1/(sum((x*c)**(-j) for j in range(1,k)) + 1/(x**k*c**(k-1)*e))

    r = p/(1-p)
    a,b = g(r),g(1/r)
    if m%2:
        weights = [(1-p)*b/(1+b), t/(1-t), p*a/(1+a)]
    else:
        weights = [b*(2-t+a), t*(4-2*t+a+b), a*(2-t+b)]
    return [w/sum(weights) for w in weights]


def passes(m, r, h=19):
    """Exact strict test for existence of an autonomous randomised three-way test."""
    return r**m-h > h*h*(r**(m//2) + r**((m+1)//2))


def minimum(r, h=19):
    require(r > 1 and h>1, "odds and error target")
    lo, hi = 0, 1
    while not passes(hi, r, h):
        lo, hi = hi, 2*hi
    while hi-lo > 1:
        mid = (lo+hi)//2
        if passes(mid, r, h):
            hi = mid
        else:
            lo = mid
    return hi


def bounds():
    # alpha, beta <= 1/20 require an odds multiplier of at least 19^2.
    require(3**5 < 19**2 < 3**6, "two labels")
    # Deterministic, two labels. Most favourable acyclic assignments at the two biases.
    for m in (6,7):
        weights = [3**j for j in range(m+1) for _ in range(comb(m,j))]
        lo = [0]+list(accumulate(weights))
        hi = [0]+list(accumulate(reversed(weights)))
        cap = max(F(hi[a], lo[19*a]) for a in range(1, len(weights)//20+1))
        require(cap < 19, "deterministic binary")
        print(f"Two decisions, deterministic. m={m}, best possible relaxed odds <= {cap} < 19")
    require(minimum(F(3)) == 12, "three labels")
    # Deterministic, three labels. C = number of directional forests and
    # E = number of directional forests at the correct extreme input.
    for m in (12,13):
        b = 19**2*(3**(m//2)+3**((m+1)//2))
        w = 3**(m-1)
        feasible = [(c,e) for c in range(2, 2**m//20+1) for e in range(3)
                    if c*b <= (c+2*e)*w]
        require(all(c<=4 and e>=1 and (e==2 or c==2) for c,e in feasible), "counts")
        require(19*3**(m-2)>6*w, "near extremes forced")
        require(2*b>3**m+3**(m-2), "second orientation near extreme")
        print(f"Three decisions, deterministic. m={m}, counts (C,E) before edge flips: {feasible}")
    print("Three decisions, randomised. Bias p, active states, total states, bits.")
    for p in [F(9,10), F(4,5), F(3,4), F(7,10), F(3,5), F(11,20), F(51,100), F(501,1000)]:
        m = minimum(p/(1-p))
        print(f"  {float(p):.3f} {m:6} {m+3:6} {(m+2).bit_length():5}")


def main():
    bounds()
    for name, rule in [
        ("Binary, randomised", binary()), ("Binary, deterministic", deterministic(False)),
        ("Three, randomised small", line(*SMALL)), ("Three, randomised fast", line(*FAST)),
        ("Three, deterministic", deterministic(True)),
    ]:
        rows, _, labels = rule
        total = len(rows)+labels
        print(f"{name}. {len(rows)}+{labels} states, {(total-1).bit_length()} bits.")
        print("    p        decision probabilities in order                  mean events")
        for p in [F(1,4), F(1,2), F(3,4)]:
            out = solve(rule,p)
            index = (0 if p < F(3,4) else 1) if labels == 2 else int(4*p-1)
            require(out[index] >= F(19,20), "confidence")
            print(f"  {str(p):>3}   "+' '.join(f"{float(v):15.10f}" for v in out[:-1])
                  +f"    {float(out[-1]):15.6f}")
    print('Weaker 2:1 test, 27+3 states, 5 bits.')
    for i, p in enumerate([F(1,3), F(1,2), F(2,3)]):
        out = solve(line(*WEAK),p)
        require(out[i] >= F(19,20), 'weaker signal')
        print(f'  {p} correct {float(out[i]):.10f}, mean events {float(out[-1]):.6f}')
    for config in (SMALL, FAST, WEAK):
        for p in (F(1,10),F(1,4),F(2,5),F(1,2),F(3,5),F(3,4),F(9,10)):
            require(solve(line(*config),p)[:-1]==odds_from_excursions(config,p), "excursions")
    print("Excursion formula and elimination agree for all three lines at seven biases.")


if __name__ == "__main__":
    main()
