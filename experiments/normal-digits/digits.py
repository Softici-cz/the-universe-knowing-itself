"""Exact decimal blocks for note 25. Positions start at 1 after the point."""
from fractions import Fraction


def layers(control=False):
    """Yield the position and residual denominator of each new summand.

    X uses (3^(j²), 7^((j+1)²)), j >= 0. The comparison Y is ten times
    Bailey and Crandall's Corollary 4.9(v), with b=10, c=7 and f(i)=i².
    """
    j = 0
    while True:
        q = 7**((j+1)**2)
        yield (q if control else 3**(j*j)), q
        j += 1


def expand(remainder, q, count):
    """Long division in chunks, preserving leading zeros."""
    words = []
    while count:
        width = min(count, 18)
        block, remainder = divmod(remainder * 10**width, q)
        words.append(f"{block:0{width}d}")
        count -= width
    return "".join(words)


def digits(start, count, *, control=False):
    """Jump directly to a block, splitting at every new term."""
    if start < 1 or count < 0:
        raise ValueError("Use a positive position and a nonnegative length")
    end = start + count
    active = []
    result = []
    for pos, q in layers(control):
        if pos > start:
            stop = min(pos, end)
            # Just before digit start, use the common residual denominator.
            den = active[-1][1] if active else 1
            r = sum(den // d * pow(10, start - a, den) for a, d in active) % den
            result.append(expand(r, den, stop - start))
            start = stop
            if start == end:
                break
        active.append((pos, q))
    return "".join(result)


def partial_sum(index):
    """Exact prefix through summand index, for moderate indices of X."""
    return sum(Fraction(1, 7**((j+1)**2) * 10**(3**(j*j)-1))
               for j in range(index+1))


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("start", type=int)
    parser.add_argument("count", type=int)
    print(digits(**vars(parser.parse_args())))
