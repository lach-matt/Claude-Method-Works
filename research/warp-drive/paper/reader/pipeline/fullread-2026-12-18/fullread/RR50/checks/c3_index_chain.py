"""RR50 check 3: the index chain of thm:loc-shells (d) and the band halving, exact integers/rationals.

k_(N-1) = 6, k_(i-1) = 6 k_i + 23, m_* = 6 k_0 + 21 (line 5474);
thm:loc-cone-development needs k >= 6 and m = 6k + 21 (line 647); def:loc-cone-data needs m_0 = 6k + 18 (line 796).
Claims checked, for N = 1..12:
  m_* - 3 = 6 k_0 + 18 >= 6 k_k + 18 (extended data of depth k serve the index k_k),
  k_(k-1) - 5 = 6 k_k + 18 (transformed edge data, one derivative lost to the change of angle),
  k_(k-1) - 5 >= k_k - 4 (the change back loses no derivative),
  k_(j-1) - 4 >= 6 k_j + 18 (C_in side),
  k_i - 4 >= k_(N-1) - 4 = 2, every k_i >= 6.
Bands: w_i = min(a_i, pi/2 - b_i)/2, a_(i+1) = a_i - w_i, b_(i+1) = b_i + w_i, giving a_N >= 2^-N a_0 and
pi/2 - b_N >= 2^-N (pi/2 - b_0) (checked on random rationals, with pi/2 replaced by 1).
"""
from fractions import Fraction as Fr
import random

for N in range(1, 13):
    k = [None] * N
    k[N - 1] = 6
    for i in range(N - 1, 0, -1):
        k[i - 1] = 6 * k[i] + 23
    mstar = 6 * k[0] + 21
    assert mstar == 6 * k[0] + 21 and mstar - 3 == 6 * k[0] + 18
    for kk in range(1, N):
        assert mstar - 3 >= 6 * k[kk] + 18
        assert k[kk - 1] - 5 == 6 * k[kk] + 18
        assert k[kk - 1] - 5 >= k[kk] - 4
        assert k[kk - 1] - 4 >= 6 * k[kk] + 18
    assert all(x >= 6 for x in k) and min(x - 4 for x in k) == 2
print("index chain: all assertions hold for N = 1..12; e.g. N = 3:", end=" ")
k = [None] * 3; k[2] = 6; k[1] = 6 * 6 + 23; k[0] = 6 * k[1] + 23
print("k =", k, "m_* =", 6 * k[0] + 21)

random.seed(1)
for _ in range(2000):
    a = Fr(random.randint(1, 999), 1000); b = a + Fr(random.randint(1, 999), 1000) * (1 - a)
    if b >= 1:
        continue
    a0, c0 = a, 1 - b
    N = random.randint(1, 10)
    for i in range(N):
        w = min(a, 1 - b) / 2
        a, b = a - w, b + w
        assert a > 0 and b < 1 and a < b
    assert a >= a0 / 2**N and 1 - b >= c0 / 2**N
print("band halving: a_N >= 2^-N a_0 and 1 - b_N >= 2^-N (1 - b_0) on 2000 random rational bands")
