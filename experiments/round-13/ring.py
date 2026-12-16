"""Note 26. Exact finite path laws of biased walks, using integer weights."""
from collections import Counter, defaultdict
from itertools import product
from math import comb, fsum, gcd, isclose, log


def require(condition, label):
    if not condition:
        raise AssertionError(label)


def paths(m, n):
    # Under F and R, weights share denominator m * 4**n.
    for start in range(m):
        for steps in product((1, -1), repeat=n):
            x = [start]
            for step in steps:
                x.append((x[-1] + step) % m)
            yield tuple(x), steps.count(-1)


def observe(x, m):
    """The probe at tick t covers target t, plus t+1 for an even ring."""
    return tuple(int((site - t) % m < gcd(m, 2)) for t, site in enumerate(x))


def phase(x, t, m):
    # Position in the reachable phase class. Its value advances only on a minus step.
    g = gcd(2, m)
    size = m // g
    offset = (x - t) % g
    return ((t + offset - x) // g * pow(2 // g, -1, size)) % size


def decode(bits, left, right, size):
    hits = [t for t, bit in enumerate(bits) if bit]
    if not hits:
        return right - left
    excursions = sum(b > a + 1 for a, b in zip(hits, hits[1:]))
    return size * excursions + (-left) % size + right


def add(law, word, weights):
    law[word][0] += weights[0]
    law[word][1] += weights[1]


def stats(law, total):
    require(sum(v[0] for v in law.values()) == total, "forward mass")
    require(sum(v[1] for v in law.values()) == total, "reverse mass")
    best = sum(max(a, b) for a, b in law.values())
    divergence = fsum(a * log(a / b) for a, b in law.values()) / total
    return best / (2 * total), divergence


def noisy_records(law, total, length):
    """Two separate error models. A 1/10 chance of tracking in the wrong
    direction once per movie, or independent 1/10 flips of the recorded bits.
    Keep integer weights with denominator 10 or 10**length times the original.
    """
    wrong_way = {w: (9*f+r, f+9*r) for w,(f,r) in law.items()}
    direction, _ = stats(wrong_way, 10*total)
    base, _ = stats(law, total)
    require(isclose(direction, 0.5+0.8*(base-0.5)), "clock direction")
    # Apply one binary channel at a time to the complete distribution.
    noisy = dict(law)
    for j in range(length):
        out = defaultdict(lambda: [0,0])
        for word,(f,r) in noisy.items():
            flipped = word[:j]+(1-word[j],)+word[j+1:]
            add(out, word, (9*f, 9*r))
            add(out, flipped, (f,r))
        noisy = out
    read, _ = stats(noisy, 10**length * total)
    require(len(noisy) == 2**length, "support under independent flips")
    require(0.5 < read < base, "read errors")
    return direction, read


def enumerate_laws(m, n, noise=False):
    total = m * 4**n
    size = m // gcd(m, 2)
    laws = {key: defaultdict(lambda: [0, 0]) for key in ("fixed", "moving", "edges")}
    if m == 3:
        for i in range(8):
            laws[i] = defaultdict(lambda: [0, 0])
    groups = defaultdict(set)
    neg_clock = defaultdict(lambda: [0, 0])
    for x, k in paths(m, n):
        weights = 3**(n-k), 3**k
        add(laws["fixed"], tuple(i == 0 for i in x), weights)
        if m == 3:
            add(neg_clock, tuple(int((site+t)%3 == 0) for t, site in enumerate(x)), weights)
            for i in range(8):
                add(laws[i], tuple((i >> site) & 1 for site in x), weights)
        bits = observe(x, m)
        add(laws["moving"], bits, weights)
        # A change in the schedule does not change the underlying path.
        left, right = phase(x[0], 0, m), phase(x[-1], n, m)
        require(bits[0] == (left == 0) and bits[-1] == (right == 0), "endpoint observation")
        require(decode(bits, left, right, size) == k, "lost a step")
        groups[bits].add(k)
        add(laws["edges"], (bits, left, right), weights)
    fixed, moving, edges = (stats(laws[key], total) for key in ("fixed", "moving", "edges"))
    for i, law in laws.items():
        if isinstance(i, int) or i == "fixed":
            require(all(a == b for a, b in law.values()), "fixed probe distinguishes directions")
    require(fixed == (0.5, 0.0), "fixed probe")
    # Reversing the saved bits differs from scanning a reversed movie.
    for word, masses in laws["moving"].items():
        require(laws["moving"].get(word[::-1]) == masses, "bit tape reversal")
    require(all(max(v)-min(v) <= 2*(size-1) for v in groups.values()), "boundary gap")
    full = n * log(3) / 2
    exact = sum(comb(n, k)*max(3**k, 3**(n-k)) for k in range(n+1)) / (2*4**n)
    require(isclose(edges[1], full, abs_tol=1e-12) and edges[0] == exact, "endpoint decoder")
    require(-1e-12 <= full-moving[1] <= 4*(size-1)*log(3)+1e-12, "KL loss")
    require(0.5 <= moving[0] <= exact, "accuracy bound")
    if (m, n) == (3, 4):
        require(groups[(0, 0, 1, 0, 0)] == {2, 3, 4}, "two-bit lower bound")
    if m == 3:
        # A hidden fair coin selects the clock direction once for the whole movie.
        # Reflection gives the other schedule at the opposite path weight.
        for word, (fwd, rev) in laws["moving"].items():
            neg_fwd, neg_rev = neg_clock[word]
            require((fwd, rev) == (neg_rev, neg_fwd), "reflected clock law")
            require(fwd+neg_fwd == rev+neg_rev, "hidden schedule")
    if noise:
        require(m == 3, "direction mixture assumes three sites")
        return noisy_records(laws["moving"], total, n+1)
    return moving[0], exact, moving[1], full


def long_records(m, n):
    """Dynamic programming with no pruning.

    A prefix stores the two unnormalized state-weight vectors. Proportional
    pairs have identical likelihood ratios for any continuation. Pull out a
    common integer factor and carry it in the aggregate weight.
    """
    g = gcd(2, m)
    frontier = Counter({((1,)*m, (1,)*m): 1})
    for t in range(n+1):
        nxt = Counter()
        for (f, r), multiplicity in frontier.items():
            if t:
                f = tuple(3*f[i-1]+f[(i+1) % m] for i in range(m))
                r = tuple(r[i-1]+3*r[(i+1) % m] for i in range(m))
            for bit in (0, 1):
                mask = [((i-t) % m < g) == bit for i in range(m)]
                u = tuple(a*b for a, b in zip(f, mask))
                if any(u):
                    v = tuple(a*b for a, b in zip(r, mask))
                    factor = gcd(*u, *v)
                    pair = (tuple(x//factor for x in u), tuple(x//factor for x in v))
                    nxt[pair] += multiplicity * factor
        frontier = nxt
    law = {key: (mult*sum(key[0]), mult*sum(key[1])) for key, mult in frontier.items()}
    return stats(law, m*4**n)


def main():
    print("Three states. Fixed probe: accuracy 0.5 and path KL 0 for all eight maps.")
    print(" steps   moving acc.   full acc.    moving KL    full KL    KL/step")
    for n in range(13):
        acc, full_acc, kl, full = enumerate_laws(3, n)
        a, b = long_records(3, n)
        require(a == acc and isclose(kl, b, abs_tol=1e-12), "independent recursion")
        if n in (1, 2, 4, 5, 9, 12):
            print(f"{n:6}    {acc:.8f}  {full_acc:.8f}   {kl:9.6f}  {full:9.6f}  {kl/n:.7f}")
    direction, read = enumerate_laws(3, 12, noise=True)
    print(f"12 steps, 10% wrong probe direction per film: {direction:.8f}")
    print(f"12 steps, 10% independent bit errors:         {read:.8f}")
    print("Reversing the moving bit tape alone preserves each law.")
    print("Word 00100 allows exactly 2, 3 or 4 minus steps.")
    for m in range(4, 10):
        for n in range(9):
            acc, _, kl, _ = enumerate_laws(m, n)
            a, b = long_records(m, n)
            require(acc == a and isclose(kl, b, abs_tol=1e-12), "larger ring")
    print("Endpoint reconstruction passed on rings of size 3..9, up to 12/8 steps.")
    print("Longer three-state records. KL is in nats.")
    for n in (24, 48, 96):
        acc, kl = long_records(3, n)
        best = sum(comb(n,k)*max(3**k, 3**(n-k)) for k in range(n+1)) / (2*4**n)
        loss = n * log(3)/2 - kl
        require(0 <= loss <= 8*log(3), "rate")
        print(f"n={n:2}  acc={acc:.10f}  full acc={best:.10f}  KL/step={kl/n:.7f}  full/step={log(3)/2:.7f}  total loss={loss:.7f}")


if __name__ == "__main__":
    main()
