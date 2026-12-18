"""R2-T check 1 (finding RR42-m1), independent of the referee's c07.

P_l is built from the printed split  P_l = U + eF  (lem:tr-split), with exact rationals:
  Q(i) = 2i^2 - (3x+10)i + (4+x)(3+x) + (3-2w)y,  U = (2+x-i)Q,  F = F1 + hF2 + h^2F3,
  e = 1/102400, w = h/e, kappa = l(l+2), x = h kappa, y = e kappa.
Sanity: P_1(2) = 0 (prop:np-10-12 (iii)).

1. The exact failure set of the printed chain  min(2 + x/2, 2 + x - 1/100) >= 2 + 7687h:
   it fails iff kappa < 1/(100h) + 7687; the largest failing l at several h.
2. At sample (l, h), including failing ones, the real root iota_B is located by bisection of P_l on
   [2 + x - 1/100, 2 + x + 1/100] (exact rational sign evaluations); it is checked to exceed
   max(2 + x/2, 2 + x - 1/100) and 2 + 7687h, and, for x <= 1/2, to lie in (2 + x/2, 2 + 3x/2).
   This is orientation for lem:tr-large (a), whose proof is the Rouche argument, not evidence for it.
"""
from fractions import Fraction as Fr
from math import isqrt

e = Fr(1, 102400)
hm = Fr(476, 10**13)


def P(i, l, h):
    k = l * (l + 2)
    x, y, w = h * k, e * k, h / e
    Q = 2 * i**2 - (3 * x + 10) * i + (4 + x) * (3 + x) + (3 - 2 * w) * y
    U = (2 + x - i) * Q
    F1 = (5 * i**3 - 20 * i**2 + 5 * i + 30 + x * (-9 * i**2 + 15 * i - 3) + x**2 * (i - 1)
          + w * (-5 * i**4 + 33 * i**3 - 71 * i**2 + 45 * i + 10 + x * (8 * i**3 - 32 * i**2 + 33 * i + 1)
                 + x**2 * (-3 * i**2 + 6 * i - 2)))
    F2 = (6 * i**4 - 19 * i**3 + 6 * i**2 + 21 * i - 10 + x * (-2 * i**3 + 4 * i**2 - i - 1)
          + w * (-4 * i**5 + 25 * i**4 - 49 * i**3 + 21 * i**2 + 21 * i - 6 + x * (3 * i**4 - 12 * i**3 + 12 * i**2 - 3)))
    F3 = -i * (i - 2) * (i - 1)**2 * (i + 1) * (w * i - 3 * w - 1)
    return U + e * (F1 + h * F2 + h * h * F3)


for h in (Fr(1, 10**6), Fr(1, 10**7), hm):
    assert P(Fr(2), 1, h) == 0
print("P_1(2) = 0 at h = 1e-6, 1e-7, h_m: transcription consistent")

# 1. failure set of the printed chain
print("\n1. printed chain fails iff kappa < 1/(100h) + 7687; largest failing l:")
for h in (Fr(1, 10**6), Fr(5, 10**7), Fr(1, 10**7), hm):
    bound = 1 / (100 * h) + 7687
    l = 123
    # largest l with l(l+2) < bound
    L = isqrt(int(bound) + 1) + 2
    while L * (L + 2) >= bound:
        L -= 1
    # verify directly at L and L+1
    def fails(l):
        x = h * l * (l + 2)
        return min(2 + x / 2, 2 + x - Fr(1, 100)) < 2 + 7687 * h
    assert fails(L) and not fails(L + 1) and fails(123)
    print(f"  h = {float(h):.3e}: fails for 123 <= l <= {L} (l = {L+1} holds)")

# 2. the root iota_B at sample points
def bisect(l, h, a, b, n=80):
    pa, pb = P(a, l, h), P(b, l, h)
    assert pa * pb < 0, (l, float(h))
    for _ in range(n):
        m = (a + b) / 2
        pm = P(m, l, h)
        if pm == 0:
            return m, m
        if (pm < 0) == (pa < 0):
            a, pa = m, pm
        else:
            b, pb = m, pm
    return a, b

print("\n2. iota_B located by bisection (exact signs):")
nfail = 0
for h in (Fr(1, 10**6), Fr(5, 10**7), Fr(1, 10**7), Fr(1, 10**9), hm):
    for l in (123, 125, 131, 132, 142, 143, 200, 1000, 5000, 14493, 14494, 100000):
        k = l * (l + 2)
        x = h * k
        if x > 70:
            continue
        lo, hi = bisect(l, h, 2 + x - Fr(1, 100), 2 + x + Fr(1, 100))
        mn = min(2 + x / 2, 2 + x - Fr(1, 100))
        mx = max(2 + x / 2, 2 + x - Fr(1, 100))
        assert lo > mx and lo > 2 + 7687 * h
        if x <= Fr(1, 2):
            assert 2 + x / 2 < lo and hi < 2 + 3 * x / 2
        printed = mn >= 2 + 7687 * h
        nfail += not printed
        print(f"  h={float(h):.2e} l={l:6d} x={float(x):.3e} iota_B-2={float(lo-2):.6e} "
              f"max-2={float(mx-2):.3e} 7687h={float(7687*h):.3e} printed chain {'holds' if printed else 'FAILS'}")
print(f"\nall sampled iota_B exceed max(2+x/2, 2+x-1/100) and 2+7687h; printed chain fails at {nfail} samples")
