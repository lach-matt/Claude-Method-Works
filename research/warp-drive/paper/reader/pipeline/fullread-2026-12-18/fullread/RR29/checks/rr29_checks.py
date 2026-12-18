#!/usr/bin/env python3
"""RR29 checks: the constant inequalities and the algebraic identities used in
chapters 34-35 (42-s23-augmentation.md, 43-s24-tame.md) of the reader's edition.

Part A samples the admissible constants exactly (fractions) and asserts every
inequality the two chapters state between them.  Part B checks the identities
symbolically (sympy).  Exit status 0 iff every check passes.

Run:  python3 rr29_checks.py
"""
import random
import sys
from fractions import Fraction as F

import sympy as sp

FAIL = []
NCHK = 0


def check(cond, name):
    global NCHK
    NCHK += 1
    if not cond:
        FAIL.append(name)


def rnd(lo, hi, rng):
    """uniform exact rational in the open interval (lo, hi)"""
    n = rng.randint(1, 9999)
    return lo + (hi - lo) * F(n, 10000)


def frac(x):
    return x - (x.numerator // x.denominator)


# ---------------------------------------------------------------- Part A
def sample(rng):
    d_sh = rnd(F(0), F(1, 4), rng)          # delta_sharp = (1 - e_Y) gamma_Y in (0, 1/4)
    lam = F(3, 2) + d_sh                     # lambda_sharp
    e_ind = rnd(F(0), F(1), rng)             # eps_ind
    e_plus = rnd(F(0), min(d_sh, e_ind), rng)
    e_K = rnd(F(0), e_plus, rng)
    alpha = 4 + e_K * F(rng.randint(1, 10000), 10000)   # alpha in (4, 4 + eps_K]
    w_plus = 5 + e_plus
    d_plus = rnd(F(0), e_plus - e_K, rng)
    eta_E = d_plus + rnd(F(0), F(1), rng)    # eta_E = min Re E_ind >= delta_+
    eta2_0 = rnd(max(e_plus - d_plus, e_K), e_plus, rng)   # eta_2^0 of sec:iii-i12-1
    eta_2 = rnd(eta2_0, e_plus, rng)
    return dict(d_sh=d_sh, lam=lam, e_ind=e_ind, e_plus=e_plus, e_K=e_K, alpha=alpha,
                w_plus=w_plus, d_plus=d_plus, eta_E=eta_E, eta2_0=eta2_0, eta_2=eta_2)


def part_a(trials=4000, seed=29):
    rng = random.Random(seed)
    for _ in range(trials):
        c = sample(rng)
        d_sh, lam, e_ind = c['d_sh'], c['lam'], c['e_ind']
        ep, eK, a, wp = c['e_plus'], c['e_K'], c['alpha'], c['w_plus']
        dp, eE, e20, e2 = c['d_plus'], c['eta_E'], c['eta2_0'], c['eta_2']
        # a small eps, below every margin used below
        margins = [a - 4, ep - eK, d_sh - ep, ep - e20, ep - e2, e2 - (ep - dp)]
        eps = min(margins) / 20
        # 42:115-116  3 + eta_2 + eta_E > 3 + eps_+
        check(3 + e2 + eE > 3 + ep, '42:115 3+eta2+etaE>3+eps+')
        # 42:146 (G): rates > 2 + eps_K >= alpha - 2
        check(2 + eK >= a - 2, '42:146 2+epsK>=alpha-2')
        # 42:181 rotation rows: Re lam + 1 - eps > alpha - 2 for Re lam >= lambda_sharp
        check(lam + 1 - eps > a - 2, '42:181 lam+1-eps>alpha-2')
        # kappa_nu - eps > alpha with kappa_nu = Re lam + 4
        check(lam + 4 - eps > a, '42:182 kappa-eps>alpha')
        # 42:263/275: beta'_+ in (3/2-(dsh-e+), 3/2): beta'_+ + 2 + lam - eps > w_+
        bp = rnd(F(3, 2) - (d_sh - ep), F(3, 2), rng)
        epsb = min(eps, (bp - (F(3, 2) - d_sh + ep)) / 2)
        check(bp + 2 + lam - epsb > wp, '42:275 beta+ +2+lam-eps>w+')
        # 42:306 / 42:340 plain weight 2 + lam + 2 - eps > w_+
        check(2 + lam + 2 - eps > wp, '42:306 4+lam-eps>w+')
        # 2 lam + 2 > w_+  and 2 lam > 3 + eps_+  (lem:iii-j-2-1)
        check(2 * lam + 2 > wp, '2lam+2>w+')
        check(2 * lam > 3 + ep, '2lam>3+eps+')
        # 42:326 (2 alpha - 4) > alpha
        check(2 * a - 4 > a, '42:326 2a-4>a')
        # 42:344-345: conormal parts (3+eta2+etaE)- mapped by L to (5+eta2+etaE)- > w_+
        check(5 + e2 + eE - eps > wp, '42:344 5+eta2+etaE>w+')
        # 42:345: S_rem, b_rem pieces of iota+-order (alpha+1)-, image under L (alpha+3)-
        check(a + 3 - eps > wp, '42:345 image alpha+3>w+')
        check(a + 1 < wp, '42:345 alpha+1<w+ (the order before L is below w+)')
        # (A_J) range (alpha - 3 - eps_+, alpha - lambda_sharp] inside (0, 3)
        check(a - 3 - ep > 0 and a - lam < 3, '(A_J) range in (0,3)')
        # Step 4': delta' = min(eps_K, alpha-4)/2
        dpr = min(eK, a - 4) / 2
        check(a - eps > 3 + dpr, "Step4' alpha-eps>3+delta'")
        check(lam + 2 > 3 + dpr and lam + 2 > 3 + eK, "Step4' lam+2>3+delta', 3+epsK")
        # lem:iii-j1-1-1 and 43:104-114 with eta_2 := eps_+ - 3 eps
        e2e = ep - 3 * eps
        check(e20 < e2e < ep, '43:110 eta2 in (eta2_0, eps+)')
        check(2 * eps < ep - e2e, '43:110 2eps<eps+-eta2')
        tau3 = 1 + e2e - 2 * eps
        check(tau3 == 1 + ep - 5 * eps, '42:908 tau3=1+eps+-5eps')
        l3 = a - 4 - eps
        check(l3 > 0, '43:114 ell_3>0')
        check(tau3 > 1 + l3, '42:911 tau3>1+ell3')
        check(1 + ep - 5 * eps > 1 + eK, '43:112 1+eps+-5eps>1+epsK')
        check(2 + ep - 5 * eps > a - 2, '42:912 2+eps+-5eps>alpha-2')
        check(a - 2 - eps > 2, '43:113 alpha-2-eps>2')
        # lem:iii-i11-2-1 hypotheses at level 2: q = 2+eta2 in (2,3), q' = 2+eps+-eps in (q, 5]
        q, qp = 2 + e2e, 2 + ep - eps
        check(2 < q < 3 and q < qp <= 5, 'lem:iii-i11-2-1 q,q\'')
        check(0 < q - 2 < 1 and 0 < qp - 2 < 1, 'weights q-2, q\'-2 in (0,1): no root there')
        # 43:765-766: fractional part of beta-1/2 at beta = alpha, alpha-1, alpha-2
        for b in (a, a - 1, a - 2):
            th = frac(b - F(1, 2))
            check(abs(th - F(1, 2)) == a - 4, '43:766 |theta-1/2|=alpha-4')
        # prop:iii-j3-4-3 level 3: ell_3 = alpha-4, w = ell_3+1-eps_+ in (1-eps_+, 1)
        l3x = a - 4
        w3 = l3x + 1 - ep
        check(1 - ep < w3 < 1, '43 level-3 w in (1-eps+,1)')
        # lem:iii-i14-2-5: tau_i(eps) with fixed eta_2: slope -(2+i) != 0
        for i in range(0, 4):
            t0 = 1 + e2 + i * e_ind
            t1 = 1 + e2 + i * e_ind - (2 + i) * eps
            check(t1 - t0 == -(2 + i) * eps, 'tau_i affine slope')


# ---------------------------------------------------------------- Part B
def part_b():
    t, x, y, eps, R, k = sp.symbols('t x y epsilon R k', positive=True)
    # B1  Leibniz for a general second-order operator in (t, x, y): L(f(t) u) = f Lu + f' L1 u + f'' L2 u
    vars_ = (t, x, y)
    A = [[sp.Function('a%d%d' % (i, j))(t, x, y) for j in range(3)] for i in range(3)]
    Bc = [sp.Function('b%d' % i)(t, x, y) for i in range(3)]
    c0 = sp.Function('c')(t, x, y)

    def L(u):
        s = c0 * u
        for i in range(3):
            s += Bc[i] * sp.diff(u, vars_[i])
            for j in range(3):
                s += A[i][j] * sp.diff(u, vars_[i], vars_[j])
        return s

    def L1(u):
        return L(t * u) - t * L(u)

    def L2(u):
        return sp.Rational(1, 2) * (L1(t * u) - t * L1(u))

    u = sp.Function('u')(t, x, y)
    f = sp.Function('f')(t)
    lhs = L(f * u)
    rhs = f * L(u) + sp.diff(f, t) * L1(u) + sp.diff(f, t, 2) * L2(u)
    check(sp.simplify(sp.expand(lhs - rhs)) == 0, 'B1 Leibniz for 2nd-order L')

    # B2  42:251 with L h = 0, L hb = -L1 h:
    #     L(S h + S' hb) = S''(L2 h + L1 hb) + S''' L2 hb
    S = sp.Function('S')(t)
    h = sp.Function('h')(t, x, y)
    hb = sp.Function('hb')(t, x, y)
    full = L(S * h) + L(sp.diff(S, t) * hb)
    Lh, Lhb = sp.Symbol('Lh'), sp.Symbol('Lhb')
    # expand by B1 and substitute
    exp_ = (S * Lh + sp.diff(S, t) * L1(h) + sp.diff(S, t, 2) * L2(h)
            + sp.diff(S, t) * Lhb + sp.diff(S, t, 2) * L1(hb) + sp.diff(S, t, 3) * L2(hb))
    check(sp.simplify(sp.expand(full - exp_.subs({Lh: L(h), Lhb: L(hb)}))) == 0, 'B2 expansion')
    sub = exp_.subs({Lh: 0, Lhb: -L1(h)})
    target = sp.diff(S, t, 2) * (L2(h) + L1(hb)) + sp.diff(S, t, 3) * L2(hb)
    check(sp.simplify(sp.expand(sub - target)) == 0, 'B2 42:251 formula')
    # and the b_rem formula: L(b(t) g) = b' L1 g + b'' L2 g when L g = 0
    bb = sp.Function('b')(t)
    g = sp.Function('g')(t, x, y)
    e2 = sp.expand(L(bb * g) - bb * L(g) - sp.diff(bb, t) * L1(g) - sp.diff(bb, t, 2) * L2(g))
    check(sp.simplify(e2) == 0, 'B2 42:254 b_rem formula')

    # B3  Taylor form of lem:iii-i12-2-2 used at 43 (lem:iii-j3-4-4):
    #     a(t - tau) + tau a'(t - tau) = a(t) - tau^2 int_0^1 s a''(t - s tau) ds
    s, tau = sp.symbols('s tau', real=True)
    for a in (sp.exp(2 * t) * sp.sin(t), t ** 7 - 3 * t ** 2 + 1, sp.log(1 + t ** 2)):
        lhs = a.subs(t, t - tau) + tau * sp.diff(a, t).subs(t, t - tau)
        integrand = s * sp.diff(a, t, 2).subs(t, t - s * tau)
        rhs = a - tau ** 2 * sp.integrate(integrand, (s, 0, 1))
        val = sp.N((lhs - rhs).subs({t: sp.Rational(37, 10), tau: sp.Rational(-13, 10)}), 30)
        check(abs(val) < 1e-20, 'B3 Taylor form')

    # B4  rem:iii-j3-3-1: sup_{0<R<1} R^eps |log R|^k = (k/(e eps))^k, attained at R = e^{-k/eps}
    Rstar = sp.exp(-k / eps)
    fR = R ** eps * (-sp.log(R)) ** k
    dfr = sp.diff(sp.log(fR), R)
    check(sp.simplify(dfr.subs(R, Rstar)) == 0, 'B4 critical point')
    check(sp.simplify(fR.subs(R, Rstar) - (k / (sp.E * eps)) ** k) == 0, 'B4 value')
    for kk, ee in ((1, 0.1), (3, 0.05), (5, 0.3)):
        grid = [10 ** (-m / 200.0) for m in range(1, 200 * 300)]
        mx = max(r ** ee * abs(__import__('math').log(r)) ** kk for r in grid)
        check(abs(mx / (kk / (__import__('math').e * ee)) ** kk - 1) < 1e-3, 'B4 numeric sup')

    # B5  lem:iii-j3-4-2 integrals
    beta, T = sp.symbols('beta T', positive=True)
    I1 = 2 * sp.integrate(s ** beta, (s, 0, 1 / T), conds='none')
    check(sp.simplify(I1 - 2 / (beta + 1) * T ** (-beta - 1)) == 0, 'B5 inner integral')
    for bv in (sp.Rational(7, 2) + sp.Rational(1, 10), sp.Rational(5, 2) + sp.Rational(3, 40),
               sp.Rational(3, 2) + sp.Rational(1, 7)):
        m = sp.ceiling(bv) + 1
        tail = T ** (-m) * sp.integrate(s ** (bv - m), (s, 1 / T, sp.oo))
        check(sp.simplify(tail - T ** (-bv - 1) / (sp.ceiling(bv) - bv)) == 0, 'B5 outer bound')

    # B6  lem:iii-j-2-2 power-rule coefficients
    lam0 = sp.Symbol('lambda0')
    # s1 boost tower: d_s1 = 1, input t^{-(lam0-1)}, second derivative coefficient lam0(lam0-1)
    e_s1 = sp.simplify(sp.diff(t ** (1 - lam0), t, 2) / t ** (-lam0 - 1))
    check(sp.simplify(e_s1 - lam0 * (lam0 - 1)) == 0, 'B6 c_s1')
    # v1: d_v1 = 0, input t^{-lam0}, first derivative coefficient -lam0
    e_v1 = sp.simplify(sp.diff(t ** (-lam0), t) / t ** (-lam0 - 1))
    check(sp.simplify(e_v1 + lam0) == 0, 'B6 c_v1')

    # B7  lem:iii-i14-2-5: the switch min(tau(eps), 2 - delta) is not affine with nonzero slope
    #     when tau(0) > 2 - delta: it is then constant for small eps.
    d0 = sp.Rational(1, 10)
    tau0 = 2 - d0 + sp.Rational(1, 100)        # tau(0) above the switch value
    vals = [min(tau0 - 3 * sp.Rational(j, 10000), 2 - d0) for j in range(0, 20)]
    check(len(set(vals)) == 1, 'B7 switch constant for small eps (slope 0)')


def main():
    part_a()
    part_b()
    print('checks run:', NCHK)
    if FAIL:
        print('FAILED:', sorted(set(FAIL)))
        sys.exit(1)
    print('all pass')


if __name__ == '__main__':
    main()
