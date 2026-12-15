from fractions import Fraction as F
m = 420
upper = F(13, 8) - F(15, 16)*sum(F(1, 2**j*(2*j+1)) for j in range(m))
lower = upper - F(15, 8*(2*m+1)*2**m)
scale = 10**110
assert int(lower*scale) == int(upper*scale)
print("0." + str(int(lower*scale)))
