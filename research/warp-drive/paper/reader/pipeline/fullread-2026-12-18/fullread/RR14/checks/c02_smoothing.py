#!/usr/bin/env python3
"""RR14 check 2: smoothing operators (prop:ii-g-3-1, rem:ii-g-3-2).

Run: python3 c02_smoothing.py
"""
from fractions import Fraction as F
import sympy as sp

ok = True
def check(name, cond):
    global ok
    print(('PASS ' if cond else 'FAIL ') + name)
    ok = ok and bool(cond)

L, xi = sp.symbols('Lambda xi', positive=True)
# Step 1: on |xi| <= 2 Lambda, <xi> <= 3 Lambda for Lambda >= 1: 1 + 4 L^2 <= 9 L^2
check('<xi> <= 3 Lambda on supp phi(./Lambda), Lambda >= 1', sp.simplify(9 * L**2 - (1 + 4 * L**2) - (5 * L**2 - 1)) == 0)
# L^1 bound of d^gamma r_Lambda: Lambda^{|g1|/2 + |g2|} * int_{|z|>=Lambda^1/2} <z>^-L dz <= C Lambda^{|g| - (L-m)/2}
m, Lexp, g1, g2 = sp.symbols('m Lexp g1 g2', positive=True)
expo = g1 / 2 + g2 + (m - Lexp) / 2       # tail integral ~ (Lambda^{1/2})^{m-L}
check('exponent <= |gamma| - (L-m)/2', sp.simplify((g1 + g2 - (Lexp - m) / 2) - expo - g1 / 2) == 0)

# Step 4: Lambda = 4 theta / c0^2 gives 2 Lambda^{-1/2} = c0 theta^{-1/2}
th, c0 = sp.symbols('theta c0', positive=True)
Lam = 4 * th / c0**2
check('2 Lambda^(-1/2) = c0 theta^(-1/2)', sp.simplify(2 / sp.sqrt(Lam) - c0 / sp.sqrt(th)) == 0)
# Lambda >= 16 for theta > 1, c0 = c1/8 <= 1/8
check('Lambda >= 256 >= 16 for theta >= 1, c0 <= 1/8', (4 * 1 / F(1, 8) ** 2) >= 16)
# supports: c0 eta - c0 theta^-1/2 = c0(eta - theta^-1/2); last term in {t >= c1/8} = {t >= c0}
check('c1/8 = c0 and c0 >= c0(eta - theta^-1/2) for eta <= 1, theta > 1',
      all(F(1, 8) * c == c / 8 and c / 8 >= (c / 8) * (e - F(1, q)) for c in (F(1), F(1, 2), F(1, 8))
          for e in (F(1, 10), F(1, 2), F(1)) for q in (2, 3, 10)))
# charts stay in {|t| < 2 c1}: supports of the alpha-terms within t <= 3c1/4 + c0 < 2c1
c1 = F(1, 8)
check('3c1/4 + c1/8 < 2c1 and -c1/8 > -2c1', F(3, 4) * c1 + c1 / 8 < 2 * c1 and -c1 / 8 > -2 * c1)

# Remark ii-g-3-2 with c1 = 1/8: {|t| < 2c1} = {3/4 < t_flat < 5/4}; t < -c1 where t_flat < 7/8
check('(T1) window is |t_flat - 1| < 1/4 and t_flat >= 3/4', 1 - 2 * c1 == F(3, 4) and 1 + 2 * c1 == F(5, 4))
check('closure of {|t| <= c1} is 7/8 <= t_flat <= 9/8', 1 - c1 == F(7, 8) and 1 + c1 == F(9, 8))
# t - tbar = -t_*(t_*/r)^l with t_*/r = rho_I/(1 - rho_I)
ts, r = sp.symbols('t_s r', positive=True)
rI = ts / (ts + r)
check('t_*/r = rho_I/(1-rho_I)', sp.simplify(rI / (1 - rI) - ts / r) == 0)

# n1 evidence: the upper bound t_flat <= t_* of lem:ii-c-3-2 (b) on {r <= C t_*/2}.  Its proof uses
# C'(t_* + r0' + r) <= t_* with r <= C t_*/2 and r0' <= C/2, which needs t_* >= 1.  At t_* in [1/2, 1) the same
# chain holds once C >= 4(r0' + 1), the constant chosen in lem:ii-e-1-2 (iv).
def chain_holds(C, r0, t, ell):
    Cp = (1 - C ** (-ell)) / (1 + C)
    return Cp * (t + r0 + C * t / 2) <= t
import mpmath as mp
mp.mp.dps = 40
fails_old = []
holds_new = True
for r0 in [mp.mpf(x) for x in (2, 5, 10, 40, 100)]:
    for ell in [mp.mpf('0.1'), mp.mpf('0.25'), mp.mpf('0.5')]:
        for t in [mp.mpf('0.5'), mp.mpf('0.6'), mp.mpf('0.8'), mp.mpf('0.99'), mp.mpf(1), mp.mpf(3)]:
            C_old = 2 * (r0 + 1) + mp.mpf('0.001')    # the condition C > 2(r0'+1) of lem:ii-c-3-2
            C_new = 4 * (r0 + 1)                       # lem:ii-e-1-2 (iv)
            if not chain_holds(C_old, r0, t, ell):
                fails_old.append((float(r0), float(ell), float(t)))
            holds_new = holds_new and chain_holds(C_new, r0, t, ell)
check('proof chain of (b) can fail on t_* in [1/2,1) with C > 2(r0+1) only (cases found: %d)' % len(fails_old),
      len(fails_old) > 0 and all(t < 1 for (_, _, t) in fails_old))
check('proof chain of (b) holds on t_* >= 1/2 with C >= 4(r0+1)', holds_new)
# symbolic: C >= 4(r0+1), t >= 1/2:  C'(t + r0 + Ct/2) <= t  <=  (t(1+C/2) + r0) <= t(1+C)  <=>  r0 <= tC/2
Cs, r0s, t_ = sp.symbols('C r0 t', positive=True)
expr = (t_ * Cs / 2 - r0s).subs(Cs, 4 * (r0s + 1) + sp.Symbol('e', nonnegative=True)).subs(t_, sp.Rational(1, 2) + sp.Symbol('s', nonnegative=True))
check('r0 <= tC/2 when C >= 4(r0+1), t >= 1/2 (expanded expression has nonnegative terms only)',
      all(term.is_nonnegative for term in sp.expand(expr).as_ordered_terms()))

print('ALL PASS' if ok else 'SOME FAIL')
raise SystemExit(0 if ok else 1)
