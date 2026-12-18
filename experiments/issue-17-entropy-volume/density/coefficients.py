"""Generate verified coefficients shared by the two integer checks."""
from fractions import Fraction
from math import factorial

Q = 1 << 60


def atan(z):
    """Lower and upper partial sums for arctan on (0, 1)."""
    lower = sum((-1)**i * z**(2*i+1) / (2*i+1) for i in range(24))
    return lower, lower + z**49/49


a, b = atan(Fraction(1, 5))
c, d = atan(Fraction(1, 239))
pi = int(Q*(16*a - 4*d))
assert pi == int(Q*(16*b - 4*c))

# S(y) = sinc(2 sqrt(y)). Use -S' = S * (-log S)'.
s = [Fraction((-4)**j, factorial(2*j+1)) for j in range(33)]
u = [0]
for k in range(1, len(s)):
    u.append(-s[k] - sum(j*u[j]*s[k-j] for j in range(1, k))/k)
    assert 0 < u[-1] < 1

CS = [int(t*Q) for t in u]
BS = [int(t*Q/(2*j+1)) for j, t in enumerate(u)]

if __name__ == '__main__':
    print('constexpr I PI = %dLL;' % pi)
    for name, array in [('C', CS), ('B', BS)]:
        values = ','.join(str(v)+'LL' for v in array)
        print('constexpr I %s[] = {%s};' % (name, values))
