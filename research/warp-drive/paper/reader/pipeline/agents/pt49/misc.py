from math import isqrt, sqrt
from fractions import Fraction as Fr
e = 1/102400
tl = {130: 6.5742041189001947499e-8, 131: 2.4163875031346734177e-7, 132: 4.1352793641078428384e-7,
      133: 5.8152844998954227226e-7, 134: 7.4575475595268835715e-7, 135: 9.0631712642972779901e-7}
prev = 0
for l in range(130,136):
    K = l*(l+2)
    hm = (sqrt(96 - 0.006 + 24*e*K) - 10)/K
    hp = (sqrt(96 + 0.001 + 24*e*K) - 10)/K
    print(l, K, '%.5e %.5e' % (hm, hp), hm < tl[l] < hp, hm > prev)
    prev = hp
def cnt_le(X): return isqrt(X+1)-1 if X >= 0 else 0
tot = 0
for n in range(4, 51):
    lo = (n-3)*10**6 + n*n - 2*n
    hi = 2*(n-3)*10**10 + n*n - 2*n
    tot += cnt_le(hi) - cnt_le(lo-1)
print('vector crossings n=4..50 in [h1,1e-6]:', tot)
# largest h^v below 1e-6 for n in 4..50
best = None
for n in range(4, 51):
    k0 = (n-3)*10**6 + n*n - 2*n
    l = isqrt(k0+1)-1
    while l*(l+2) <= k0: l += 1   # first l with kappa > k0  -> h < 1e-6
    K = l*(l+2)
    hv = Fr(n-3, K - n*n + 2*n)
    if best is None or hv > best[0]: best = (hv, n, l, K)
print('max h^v below 1e-6:', best, float(best[0]))
# check whether any h^v equals exactly 1e-6
for n in range(4,51):
    k0 = (n-3)*10**6 + n*n - 2*n
    l = isqrt(k0+1)-1
    if l*(l+2) == k0: print('exact at n', n)
