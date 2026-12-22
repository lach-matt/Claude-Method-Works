#!/usr/bin/env python3
"""RR59 checks for sec:tl5-hfd and lem:tl5-hfe-rho (mpmath at 40 digits, exact integers where possible).

1. lem:tl5-hfd-leaf: S_j(y) <= S_0(y) = C_(E,0)(y)^2 for j = 0..6 and several weights y, with an
   elementary tail bound; e_j(r) of (2[0]+[1])^(x r) from the character (3 + z + 1/z)^r, with
   sum_j e_j (2j+1) = 5^r and e_0 >= 1; C_(E,r)^2 = sum_j e_j (2j+1) S_j between S_0 and 5^r S_0;
   C_(E,0)(1,2)^2 = 1/12 as a sanity value.
2. rem:tl5-hfd-what / lem:tl5-hfe-rho at Lambda = 0: c^D_n = 80 2^n, 7^2 80 16 = 49 1280,
   c^(D,7)_4 = 80 (2 + 8 sqrt7) for N = 4, c^rho_n + 1 = 2^n and c^(2nat)_n + 1 = 81 2^n.
3. For random Lambda >= 0, s_flat in (0, 1/8], nu' in (0, 1]:  c^D <= c^(2nat), c^(D,7) <= 7^(n/2) c^D,
   0 <= c^rho <= c^nat - c^D  (lem:tl5-hfd-words, lem:tl5-hfe-rho).
Run: python3 check_hfd_leaf_counts.py ; exits 1 on a failure."""
import sys
import random
import itertools
from functools import lru_cache
from math import comb, factorial
import mpmath as mp

mp.mp.dps = 40
fails = []


def ok(name, cond):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond:
        fails.append(name)


# ---------------------------------------------------------------- 1. the leaf constant
def S_trunc(j, y0, y1, K):
    """(1/(2 pi^2 (2j+1))) sum over (j1, j2) in (N/2)^2, j1+j2-j in N, |j1-j2| <= j <= j1+j2, 2(j1+j2) <= 2K."""
    tot = mp.mpf(0)
    # n1 = 2 j1, n2 = 2 j2 ; j1 + j2 = j + m, m >= 0 ; j1 - j2 = d in {-j..j}
    for m in range(0, K + 1):
        s = j + m                      # j1 + j2
        for d in range(-j, j + 1):
            n1, n2 = s + d, s - d      # 2 j1, 2 j2
            if n1 < 0 or n2 < 0:
                continue
            j1, j2 = mp.mpf(n1) / 2, mp.mpf(n2) / 2
            c = 2 * j1 * (j1 + 1) + 2 * j2 * (j2 + 1)
            tot += (n1 + 1) * (n2 + 1) / (y0 + y1 * c + c * c)
    return tot / (2 * mp.pi ** 2 * (2 * j + 1))


def C0_sq(y0, y1, K):
    return mp.fsum((n + 1) ** 2 / (y0 + y1 * n * (n + 2) + (n * (n + 2)) ** 2) for n in range(0, K + 1)) / (2 * mp.pi ** 2)


K = 1500
tail = 1 / (2 * mp.pi ** 2 * K)       # elementary: each fixed-d tail <= sum_{n > 2K'} 1/n^2
weights = [(1, 1), (1, 2), (mp.mpf('1e4'), 100), (mp.mpf('0.01'), mp.mpf('0.01')), (mp.mpf(25), 5)]
Svals = {}
for (y0, y1) in weights:
    y0, y1 = mp.mpf(y0), mp.mpf(y1)
    S = [S_trunc(j, y0, y1, K) for j in range(0, 7)]
    c0 = C0_sq(y0, y1, 2 * K)
    Svals[(y0, y1)] = S
    ok("hfd-leaf: S_0 = C_(E,0)^2 formula at y=(%s,%s) [%s vs %s]" % (mp.nstr(y0, 4), mp.nstr(y1, 4),
       mp.nstr(S[0], 12), mp.nstr(c0, 12)), abs(S[0] - c0) < 2 * tail)
    ok("hfd-leaf: S_j + tail < S_0(trunc) for j=1..6 at y=(%s,%s); S_j/S_0 = %s" % (
        mp.nstr(y0, 4), mp.nstr(y1, 4), [mp.nstr(S[j] / S[0], 4) for j in range(1, 7)]),
        all(S[j] + tail < S[0] for j in range(1, 7)))

ok("hfd-leaf: C_(E,0)(1,2)^2 = 1/12 (truncated, tail < 1e-4)",
   abs(C0_sq(mp.mpf(1), mp.mpf(2), 20000) - mp.mpf(1) / 12) < mp.mpf('1e-4'))


def e_mult(r):
    """multiplicities e_j(r) of spin j in (2[0] + [1])^(x r): coefficients of (3 + z + 1/z)^r."""
    poly = {0: 1}
    for _ in range(r):
        new = {}
        for k, v in poly.items():
            for dk, w in ((0, 3), (1, 1), (-1, 1)):
                new[k + dk] = new.get(k + dk, 0) + v * w
        poly = new
    top = max(poly)
    return {j: poly.get(j, 0) - poly.get(j + 1, 0) for j in range(0, top + 1)}


for r in range(0, 6):
    e = e_mult(r)
    ok("hfd-leaf: r=%d e_j=%s, sum e_j(2j+1) = 5^r, e_0 >= 1" % (r, [e[j] for j in sorted(e)]),
       sum(e[j] * (2 * j + 1) for j in e) == 5 ** r and e[0] >= 1 and all(v >= 0 for v in e.values()))

for (y0, y1), S in Svals.items():
    for r in range(0, 4):
        e = e_mult(r)
        if max(e) > 6:
            continue
        CEr = mp.fsum(e[j] * (2 * j + 1) * S[j] for j in e)
        ok("hfd-leaf: S_0 <= C_(E,%d)^2 <= 5^%d S_0 at y=(%s,%s), ratio %s" % (r, r, mp.nstr(y0, 4), mp.nstr(y1, 4),
           mp.nstr(CEr / S[0], 6)), S[0] <= CEr * (1 + mp.mpf('1e-30')) and CEr <= 5 ** r * S[0] * (1 + mp.mpf('1e-30')))

# ---------------------------------------------------------------- 2./3. the counts
def weak_compositions(n, m):
    if m == 1:
        yield (n,)
        return
    for first in range(n + 1):
        for rest in weak_compositions(n - first, m - 1):
            yield (first,) + rest


def multisum(m, n, f):
    tot = mp.mpf(0)
    for k in weak_compositions(n, m):
        coef = factorial(n)
        for ki in k:
            coef //= factorial(ki)
        tot += coef * f(k)
    return tot


def compositions(k):
    if k == 0:
        yield ()
        return
    for first in range(1, k + 1):
        for rest in compositions(k - first):
            yield (first,) + rest


def make(L, LR, sflat, nu):
    """numbers of def:tl5-hfs-bounds formed with nu^(a/2) L_a, nu^(a/2) LR_a."""
    La = [mp.mpf(0)] + [nu ** (mp.mpf(a) / 2) * L[a] for a in range(1, len(L))]
    LRa = [nu ** (mp.mpf(a) / 2) * LR[a] for a in range(len(LR))]
    g1 = 1 + 2 * sflat
    g0 = mp.sqrt(5) + mp.mpf(1) / 4

    @lru_cache(maxsize=None)
    def lam(k):
        if k == 0:
            return mp.mpf(1)
        tot = mp.mpf(0)
        for a in compositions(k):
            coef = factorial(k)
            for ai in a:
                coef //= factorial(ai)
            p = mp.mpf(coef)
            for ai in a:
                p *= La[ai]
            tot += p
        return tot

    def lamhat(k):
        return mp.sqrt(5) if k == 0 else lam(k)

    @lru_cache(maxsize=None)
    def bg(k):
        if k == 0:
            return g0
        tot = mp.mpf(0)
        for a in compositions(k):
            coef = factorial(k)
            for ai in a:
                coef //= factorial(ai)
            p = mp.mpf(coef) * g1 ** (len(a) + 1)
            for ai in a:
                p *= (La[ai] + 1)
            tot += p
        return tot

    @lru_cache(maxsize=None)
    def b1(k):
        return 1 + 2 * mp.fsum(comb(k, j) * La[j] for j in range(1, k + 1))

    @lru_cache(maxsize=None)
    def b2(k):
        tot = mp.mpf(1)
        for l in range(1, k + 1):
            for j in range(1, l + 1):
                tot += comb(l - 1, j - 1) * La[j] * (7 + 10 * mp.fsum(comb(l - j, i) * La[i] for i in range(1, l - j + 1)))
        return tot

    return lam, lamhat, bg, b1, b2, LRa, g0


def counts(n, L, LR, sflat, nu, N):
    lam, lamhat, bg, b1, b2, LRa, g0 = make(L, LR, sflat, nu)
    c2 = (multisum(4, n, lambda k: lam(k[0]) * lam(k[2]) * b2(k[3])) - 1
          + 5 * multisum(5, n, lambda k: lam(k[0]) * lam(k[2]) * LRa[k[3]])
          + 16 * multisum(4, n, lambda k: lamhat(k[0]) * lamhat(k[1]) * b1(k[2]) * b1(k[3])))
    c3 = (multisum(6, n, lambda k: bg(k[0]) * lam(k[2]) * lam(k[4]) * b2(k[5])) - g0
          + 5 * multisum(7, n, lambda k: bg(k[0]) * lam(k[2]) * lam(k[4]) * LRa[k[5]])
          + 16 * multisum(6, n, lambda k: bg(k[0]) * lam(k[2]) * (bg(k[3]) + lamhat(k[3])) * b1(k[4]) * b1(k[5])))
    cnat = c2 + sflat * c3
    cD = 16 * multisum(4, n, lambda k: lamhat(k[0]) * lamhat(k[1]))
    lam7, lamhat7, *_ = make(L, LR, sflat, 7 * nu)
    chi = lambda k: 0 if (N == 4 and tuple(k) == (0, 0, 2, 2)) else 1
    cD7 = 16 * multisum(4, n, lambda k: lamhat7(k[0]) * lamhat7(k[1]) * mp.mpf(7) ** (mp.mpf(min(k[2], k[3])) / 2) * chi(k))
    crho = (multisum(4, n, lambda k: lam(k[0]) * lam(k[2])) - 1
            + sflat * (multisum(6, n, lambda k: bg(k[0]) * lam(k[2]) * lam(k[4])) - g0))
    return c2, c3, cnat, cD, cD7, crho


Nmax = 4
zeroL = [mp.mpf(0)] * (Nmax + 1)
for n in range(0, Nmax + 1):
    c2, c3, cnat, cD, cD7, crho = counts(n, zeroL, zeroL, mp.mpf(1) / 8, mp.mpf(1), 4)
    ok("Lambda=0, n=%d: c^D = 80 2^n, c^(2nat)+1 = 81 2^n, (c^rho - s_flat*part)+1 = 2^n" % n,
       abs(cD - 80 * 2 ** n) < 1e-30 and abs(c2 + 1 - 81 * 2 ** n) < 1e-30
       and abs((multisum(4, n, lambda k: 1 if (k[0] == 0 and k[2] == 0) else 0) - 1) + 1 - 2 ** n) < 1e-30)
c2, c3, cnat, cD, cD7, crho = counts(4, zeroL, zeroL, mp.mpf(1) / 8, mp.mpf(1), 4)
ok("rem-hfd-what: 7^2 * 80 * 2^4 = 49 * 1280", 7 ** 2 * 80 * 16 == 49 * 1280 and abs(49 * cD - 49 * 1280) < 1e-30)
ok("rem-hfd-what: c^(D,7)_4 at Lambda=0, N=4 = 80 (2 + 8 sqrt7) [%s]" % mp.nstr(cD7, 15),
   abs(cD7 - 80 * (2 + 8 * mp.sqrt(7))) < 1e-30)

random.seed(5959)
allok = True
for trial in range(25):
    L = [mp.mpf(0)] + [mp.mpf(random.choice([0, random.random(), 3 * random.random()])) for _ in range(Nmax)]
    L = [L[0]] + sorted(L[1:])         # 0 = L_0 <= L_1 <= ... <= L_N
    LR = [mp.mpf(random.random()) for _ in range(Nmax + 1)]
    sflat = mp.mpf(random.uniform(1e-3, 1 / 8))
    nu = mp.mpf(random.uniform(1e-3, 1))
    N = random.choice([4, 6])
    for n in range(0, Nmax + 1):
        c2, c3, cnat, cD, cD7, crho = counts(n, L, LR, sflat, nu, N)
        tol = mp.mpf('1e-25') * (1 + abs(cnat))
        allok &= cD <= c2 + tol and cD7 <= mp.mpf(7) ** (mp.mpf(n) / 2) * cD + tol
        allok &= -tol <= crho and crho <= cnat - cD + tol
ok("hfd-words / hfe-rho: c^D <= c^(2nat), c^(D,7) <= 7^(n/2) c^D, 0 <= c^rho <= c^nat - c^D (25 random sets, n<=4)",
   allok)

print("\n%d failures" % len(fails))
sys.exit(1 if fails else 0)
