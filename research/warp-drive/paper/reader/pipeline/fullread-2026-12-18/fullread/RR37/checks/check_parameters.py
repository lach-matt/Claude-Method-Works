#!/usr/bin/env python3
"""Ch 47 (RR37): the parameter chains, checked in exact rationals over random admissible inputs.

  cor:gd-r5-3   beta, eta, b_+, gamma_+, alpha_K from kappa < delta_sharp < 1/4;
  cor:gd-r7-6   delta, gamma_+, b_+, b_I, p_slab, beta, alpha_I from alpha_K in [1/2, p) minus {1}, p in (1/2, 3/2);
  cor:gd-r8-11  gamma_+, beta, eta from alpha_K in (1, 3/2 + delta_sharp);
  thm:gd-r6-4   the epsilon constraints of Steps 2-3.3;
  thm:gd-r7-1   the epsilon constraints of Steps 2-3.2;
  thm:gd-r8-10  the density step b_+, b_I.
Every inequality the text states is asserted; a failure prints the sample.   python3 check_parameters.py
"""
from fractions import Fraction as Fr
import random

random.seed(37)
N = 20000
half, quarter = Fr(1, 2), Fr(1, 4)


def rnd(a, b):
    """random rational strictly inside (a, b)"""
    x = Fr(random.randint(1, 10**6 - 1), 10**6)
    return a + (b - a) * x


fails = 0


def need(cond, name, **kw):
    global fails
    if not cond:
        fails += 1
        if fails < 20:
            print('FAIL', name, kw)


for _ in range(N):
    # ------------------------------------------------ cor:gd-r5-3
    ds = rnd(0, quarter)
    ka = rnd(0, ds)
    beta = (ka + ds) / 2
    eta = (ds - beta) / 2
    bp = half + beta
    gp = half + (ka + beta) / 2
    aK = half + ka
    need(ka < beta < ds < quarter, 'r5-3 order')
    need(half <= aK < 1, 'r5-3 aK')
    need(gp - aK == (ds - ka) / 4 and gp - aK > 0 and gp < Fr(3, 2), 'r5-3 window')
    need(ds - eta == (ds + beta) / 2 and gp + 2 < Fr(5, 2) + ds - eta, 'r5-3 iota order')
    need(bp - gp == (beta - ka) / 2 and gp < bp, 'r5-3 b_+')
    need(0 < eta < ds - beta, 'r5-3 eta for prop:gd-r3-2')

    # ------------------------------------------------ cor:gd-r7-6
    p = rnd(half, Fr(3, 2))
    aK = rnd(half, p)
    if aK == 1:
        continue
    d = (p - aK) / 5
    gp, bp, bI, ps = aK + d, aK + 2 * d, aK + 3 * d, aK + 4 * d
    b = bp - half
    aI = ps - Fr(3, 2)
    need(aK < gp < bp < bI < ps < p < Fr(3, 2), 'r7-6 chain')
    need(0 < b < 1 and aI < 0, 'r7-6 beta, alpha_I')
    need(bI + 1 < ps + 1, 'r7-6 slab I-order')
    need(gp - aK < 1 and gp > aK, 'r7-6 window')
    if aK > 1:
        need(gp < 2, 'r7-6 gamma_+ < 2')
    else:
        need(gp < Fr(3, 2), 'r7-6 gamma_+ < 3/2')

    # ------------------------------------------------ cor:gd-r8-11
    ds = rnd(0, quarter)
    aK = rnd(1, Fr(3, 2) + ds)
    lo = max(half, aK - 1)
    gp = rnd(lo, half + ds)
    beta = rnd(gp - half, ds)
    eta = rnd(0, half + ds - gp)
    need(gp < Fr(3, 4) < 1 and beta > 0, 'r8-11 gamma_+, beta')
    need(Fr(5, 2) + ds - eta > gp + 2, 'r8-11 iota order of chi\' J_h')
    need(eta < ds, 'r8-11 eta < delta_sharp (beta\' exists)')
    w = 2 + rnd(0, 1)                       # w > 2 + eps_t
    need(w - eta > 2 - quarter > Fr(3, 2) + ds > aK, 'r8-11 K-order')
    need(half + beta > gp, 'r8-11 b_+ > gamma_+')
    need(gp > aK - 1 and gp < 1 and gp > half, 'r8-11 hypotheses of thm:gd-r8-10')

    # ------------------------------------------------ thm:gd-r6-4
    aK = rnd(1, 2)
    gp = rnd(aK, 2)
    e1 = rnd(0, half)
    eps = rnd(0, (2 - gp) / 5)
    wI = max(Fr(5, 2), gp + 1 + e1)
    ePP = min(eps, e1)
    need(wI >= gp + 2 - min(aK, 1 - ePP), 'r6-4 prop:ii-g1-3-3 condition')
    need(wI - 1 >= Fr(3, 2) and wI >= gp + 2 - min(aK, 1 - e1), 'r6-4 lem:iii-i2-4-1')
    need(min(wI, gp + 2) - ePP >= Fr(5, 2) - eps, 'r6-4 scf-weight 5/2 - eps')
    need(0 < gp - 1 < 1, 'r6-4 alpha + 2 in (0, 1)')
    need(gp + 1 <= 3 - eps and aK - 1 < 1 - eps, 'r6-4 Step 3.1 lowering')
    need(2 - eps >= gp, 'r6-4 tf-weight 2 - eps >= gamma_+')
    bI_, bi_, bK_ = 1 + gp - aK, gp, aK - 1
    need(bi_ > bI_ and bK_ <= bi_ - bI_ and -1 < bK_ < 1 and bK_ != 0, 'r6-4 lem:iii-i2-3-1')
    need(1 + gp - aK < gp, 'r6-4 (iii)')
    need(aK + 1 - eps > 2 - eps, 'r6-4 Step 3.3 tf-weight of the remainder')
    # density step of thm:gd-r6-4
    need(half < 1 < Fr(5, 4) < Fr(3, 2) and 1 <= gp and Fr(9, 4) <= wI and aK >= half, 'r6-4 density')

    # ------------------------------------------------ thm:gd-r7-1
    aK = rnd(2, 3)
    gp = rnd(aK, 3)
    e1 = rnd(0, 3 - gp)
    eps = rnd(0, e1 / 3)
    wI = gp + 1 + e1
    btf = gp - 1
    need(1 < btf < 2, 'r7-1 beta_tf in (1, 2)')
    need(0 < btf - 1 < 1, 'r7-1 alpha + 2 = gamma_+ - 2 in (0, 1)')
    need(gp < 3, 'r7-1 Y_0 mu_b-weight gamma_+ < 3')
    need(aK - 1 < 2 - eps and btf + 2 <= 4 - eps, 'r7-1 lowering of f_2 terms')
    need(0 < gp - aK < 1, 'r7-1 window')
    need(wI - 1 >= Fr(3, 2), 'r7-1 lem:iii-i2-4-1')
    need(min(wI, gp + 2) - min(eps, e1) >= Fr(5, 2) - eps, 'r7-1 scf-weight')
    need(gp > Fr(3, 2), 'r7-1 min(3/2, gamma_+) = 3/2')
    need(1 < aK - 1, 'r7-1 polynomial part b_1 sigma of degree 1 < alpha_K - 1')

    # ------------------------------------------------ thm:gd-r8-10 density step
    aK = rnd(1, 2)
    gp = rnd(max(half, aK - 1), 1)
    bp = (half + gp) / 2
    bI = (bp + Fr(3, 2)) / 2
    need(half < bp < bI < Fr(3, 2) and bp <= gp and bI + 1 < Fr(5, 2), 'r8-10 density')
    need(0 < bp - half < 1, 'r8-10 sf-weight')
    need(-1 < gp - aK < 0 or gp - aK >= 0, 'r8-10 window')
    need(-1 < gp - 1 < 0, 'r8-10 alpha + 2 in (-1, 0)')

print(f'{N} samples per chain;', 'ALL PASS' if fails == 0 else f'{fails} FAILURES')
