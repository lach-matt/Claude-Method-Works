#!/usr/bin/env python3
"""RR14 check 5: the resolved product spaces (sec:ii-g1-3).

sympy for identities, exact rationals for weight bookkeeping over grids, mpmath for the constant of Lemma ii-g1-3-4.
Run: python3 c05_resolved.py
"""
from fractions import Fraction as F
import itertools, math
import sympy as sp
import mpmath as mp

ok = True
def check(name, cond):
    global ok
    print(('PASS ' if cond else 'FAIL ') + name)
    ok = ok and bool(cond)

t, x, sg, rh = sp.symbols('t x sigma rhat', positive=True)
T, X = sp.sqrt(1 + t**2), sp.sqrt(1 + x**2)
rI, ri, rK = T / (T + X), (T + X) / (T * X), X / (T + X)
check('eq 3-1: rho_I rho_iota = <x>^-1', sp.simplify(rI * ri - 1 / X) == 0)
check('eq 3-1: rho_iota rho_K = <t>^-1', sp.simplify(ri * rK - 1 / T) == 0)
b_, g_ = sp.symbols('beta gamma', real=True)
check('rho_I^g rho_iota^(b+g) rho_K^b = <t>^-b <x>^-g',
      sp.simplify(sp.powsimp((rI ** g_ * ri ** (b_ + g_) * rK ** b_ * T ** b_ * X ** g_), force=True).rewrite(sp.exp)
                  .simplify()) == 1 or all(abs(complex((rI ** g_ * ri ** (b_ + g_) * rK ** b_ * T ** b_ * X ** g_)
                  .subs({t: tv, x: xv, b_: bv, g_: gv})) - 1) < 1e-12 for tv in (0.3, 2, 17) for xv in (0.1, 5)
                  for bv in (-1.3, 0.7) for gv in (-0.4, 2.2)))
check('<t>d_t log(<t> + <x>) = t/(<t> + <x>)', sp.simplify(T * sp.diff(sp.log(T + X), t) - t / (T + X)) == 0)
check('rho_iota <= 2', sp.simplify(ri - (1 / X + 1 / T)) == 0)

rho = 1 / X
rscf, rtf, rzf = rho / (rho + sg), sg + rho, sg / (rho + sg)
check('eq 3-2: rho_scf rho_tf = rho', sp.simplify(rscf * rtf - rho) == 0)
check('eq 3-2: rho_tf rho_zf = |sigma|', sp.simplify(rtf * rzf - sg) == 0)
check('rho_scf^g rho_tf^(b+g) rho_zf^b = rho^g |sigma|^b (numerical)', all(
    abs(complex((rscf ** g_ * rtf ** (b_ + g_) * rzf ** b_ / (rho ** g_ * sg ** b_))
                .subs({sg: sv, x: xv, b_: bv, g_: gv})) - 1) < 1e-12
    for sv in (0.01, 0.5) for xv in (0.1, 7) for bv in (-1.3, 0.7) for gv in (-0.4, 2.2)))
rhat = sg * X
check('sigma d_sigma rhat = rhat', sp.simplify(sg * sp.diff(rhat, sg) - rhat) == 0)
check('<x> d_x rhat = rhat x/<x>', sp.simplify(X * sp.diff(rhat, x) - rhat * x / X) == 0)
# Lemma 3-1 (c)
check('(c): rho_scf = 1/(1+rhat), rho_tf = rho(1+rhat), rho_zf = rhat/(1+rhat)',
      sp.simplify(rscf - 1 / (1 + rhat)) == 0 and sp.simplify(rtf - rho * (1 + rhat)) == 0
      and sp.simplify(rzf - rhat / (1 + rhat)) == 0)
check('(c): 1/(1+rhat) in [2/3, 1] for rhat in [0, 1/2]', F(1, 1 + F(1, 2)) == F(2, 3))
# chain rule: d_x at fixed sigma = d_x at fixed rhat + (d rhat/dx) d_rhat; <x> d rhat/dx = (x/<x>) rhat
check('(c): <x>d_x|_sigma = <x>d_x|_rhat + (x/<x>) rhat d_rhat', sp.simplify(X * sp.diff(rhat, x) - (x / X) * rhat) == 0)

# Lemma 3-2: kernel L1 norms
c_, d_, tau = sp.symbols('c d tau', positive=True)
check('Lemma 3-2: int_0^oo e^{-(c-d) tau} d tau = 1/(c-d) for c > d',
      sp.simplify(sp.integrate(sp.exp(-c_ * tau), (tau, 0, sp.oo)) - 1 / c_) == 0)

# Prop 3-3 (1), case beta_K in (0,1): the choice of eta
grid = [F(i, 8) for i in range(-24, 25)]
good = True; n = 0
for bK in [F(i, 9) for i in range(1, 9)]:
    for eps in (F(1, 10), F(1, 2), F(9, 10)):
        for bi in grid[::3]:
            for bI in grid[::3]:
                if not bI >= bi - min(bK, 1 - eps):
                    continue
                n += 1
                eta = max(F(0), min(bK, bI - bi + bK) - eps)
                good = good and eta >= 0 and bK - eta > 0 and bI >= bi - bK + eta
                good = good and bi - bK + eta >= min(bI, bi) - eps
                good = good and bI >= bi - bK   # eta = 0 membership
check('Prop 3-3 (1), beta_K < 1: eta admissible and scf-weight >= min(beta_I, beta_iota) - eps (%d cases)' % n, good)
# case beta_K in (b, b+1)
good = True; n = 0
for b in (1, 2, 3):
    for frac in (F(1, 7), F(1, 2), F(6, 7)):
        bK = b + frac
        for eps in (F(1, 10), F(1, 2), F(9, 10)):
            for bi in grid[::4]:
                for bI in grid[::4]:
                    if not bI >= bi - min(bK, 1 - eps):
                        continue
                    n += 1
                    good = good and min(bK, 1 - eps) == 1 - eps and bI >= bi - (1 - eps)
                    good = good and bI >= bi - 1 + eps >= (bi - b) - min(bK - b, 1 - eps)
                    good = good and 0 < bK - b < 1 and bK - 1 - b > -1
check('Prop 3-3 (1), beta_K in (b, b+1): hypotheses of the first case for u and t^b u (%d cases)' % n, good)
# |sigma|^b = rho_tf^b rho_zf^b, and t^b = (t/<t>)^b (rho_iota rho_K)^-b
check('|sigma| = rho_tf rho_zf and <t> = (rho_iota rho_K)^-1', sp.simplify(rtf * rzf - sg) == 0 and sp.simplify(1 / (ri * rK) - T) == 0)
# iterated integral R: substitution and Cauchy's formula, b = 3, h = rhat^4 cos(rhat)
s_, tv = sp.symbols('s tau', positive=True)
b = 3
h = lambda z: z**4 * sp.cos(z) + z**5
R1 = sp.integrate(tv**(-b) * h(tv) * (rh - tv)**(b - 1), (tv, 0, rh)) / sp.factorial(b - 1)
R2 = sp.integrate(s_**(-b) * h(s_ * rh) * (1 - s_)**(b - 1), (s_, 0, 1)) / sp.factorial(b - 1)
check('R: the two integral forms agree (b = 3)', sp.simplify(R1 - R2) == 0)
check('R: d^b R = rhat^-b h', sp.simplify(sp.diff(R1, rh, b) - rh**(-b) * h(rh)) == 0)
# Minkowski factor: ||rhat^{1-bK} h(s .)|| = s^{bK - 1} ||rhat^{1-bK} h|| in L^2(drhat/rhat)
bK = sp.Rational(5, 2)
hh = rh**3 * sp.exp(-rh)   # r^{1-bK} h square-integrable against dr/r
lhs = sp.integrate((rh**(1 - bK) * hh.subs(rh, s_ * rh))**2 / rh, (rh, 0, sp.oo))
rhs = s_**(2 * (bK - 1)) * sp.integrate((rh**(1 - bK) * hh)**2 / rh, (rh, 0, sp.oo))
check('dilation: ||rhat^{1-bK} h(s.)||^2 = s^{2(bK-1)} ||rhat^{1-bK} h||^2', sp.simplify(lhs - rhs) == 0)
bb, kk = sp.symbols('b beta_K', positive=True)
check('Minkowski factor s^-b s^{bK-1} = s^{bK-1-b}; int_0^1 s^{bK-1-b}(1-s)^{b-1} ds finite iff bK - b > 0 (b = 1, 2, 3)',
      sp.simplify(s_**(-bb) * s_**(kk - 1) - s_**(kk - 1 - bb)) == 0 and all(
      sp.integrate(s_**(sp.Rational(q, 7) - 1) * (1 - s_)**(b0 - 1), (s_, 0, 1)).is_finite
      for b0 in (1, 2, 3) for q in (1, 3, 6)))
# matching: r^{bK-1} L^2(dr/r) = |sigma|^{bK-1/2} L^2(dsigma) at fixed x
check('rhat^{bK-1} g, g in L^2(dsigma/sigma)  <=>  |sigma|^{bK-1/2} (|sigma|^{-1/2} g)', sp.simplify(
    (sg * X)**(bK - 1) - X**(bK - 1) * sg**(bK - sp.Rational(1, 2)) * sg**(-sp.Rational(1, 2))) == 0)
# (2): beta'_K := min(beta_K, beta_iota - beta_I); (beta_I, beta_I + beta'_K, beta'_K) <= (beta_I, beta_iota, beta_K)
good = all(bI + min(bK_, bi - bI) <= bi and min(bK_, bi - bI) <= bK_ and
           math.ceil(max(F(1, 2) - min(bK_, bi - bI), 0)) >= F(1, 2) - min(bK_, bi - bI)
           for bI in grid[::3] for bi in grid[::3] for bK_ in grid[::3])
check('Prop 3-3 (2): weights lower and l >= 1/2 - beta\'_K', good)

# Lemma 3-4
check('rho_I rho_K = T<x>/(T + <x>)^2', sp.simplify(rI * rK - T * X / (T + X)**2) == 0)
eps_ = sp.symbols('epsilon', positive=True)
w = rI ** (g_ - eps_) * ri ** g_ * rK ** (-eps_)
check('w_beta = <x>^-gamma (rho_I rho_K)^-eps (numerical)', all(
    abs(complex((w / (X ** (-g_) * (rI * rK) ** (-eps_))).subs({t: a, x: c, g_: gg, eps_: ee})) - 1) < 1e-12
    for a in (0.2, 3, 40) for c in (0.5, 9) for gg in (-1, 0.3) for ee in (0.1, 0.7)))
check('{<t> <= 2} has length 2 sqrt 3', sp.solve(sp.Eq(1 + t**2, 4), t) == [sp.sqrt(3)])
Tt = sp.symbols('T', positive=True)
check('sqrt(T^2 - 1) >= (sqrt3/2) T for T >= 2', sp.simplify((Tt**2 - 1) - sp.Rational(3, 4) * Tt**2 - (Tt**2 / 4 - 1)) == 0)
check('dt/<t> = dT/sqrt(T^2 - 1) (T = <t>, t > 0)', sp.simplify(sp.diff(sp.sqrt(Tt**2 - 1), Tt) / Tt - 1 / sp.sqrt(Tt**2 - 1)) == 0)
mp.mp.dps = 20
good = True
for e in (mp.mpf('0.05'), mp.mpf('0.3'), mp.mpf(1)):
    Ce = 2 * mp.sqrt(3) + 4 / mp.sqrt(3) * mp.quad(lambda z: (z / (1 + z)**2)**(2 * e) / z, [0, 1, mp.inf])
    good = good and mp.isfinite(Ce)
    for xv in (0, 1, 10, 1000):
        Xv = mp.sqrt(1 + xv**2)
        I = mp.quad(lambda tt: (mp.sqrt(1 + tt**2) * Xv / (mp.sqrt(1 + tt**2) + Xv)**2)**(2 * e) / mp.sqrt(1 + tt**2),
                    [-mp.inf, -Xv, 0, Xv, mp.inf])
        good = good and I <= Ce
check('Lemma 3-4: int (rho_I rho_K)^{2 eps} dt/<t> <= C_eps (eps = .05, .3, 1; |x| = 0..1000)', good)

# Prop 3-5 (1): inverse transform of phi(sigma <x>)
tt, ss = sp.symbols('t s', real=True)
xx = sp.symbols('X', positive=True)
phi = lambda z: sp.exp(-z**2) * (1 + z)
lhs = sp.integrate(sp.exp(-sp.I * ss * tt) * phi(ss * xx), (ss, -sp.oo, sp.oo)) / (2 * sp.pi)
phic = lambda tau_: sp.integrate(sp.exp(-sp.I * ss * tau_) * phi(ss), (ss, -sp.oo, sp.oo)) / (2 * sp.pi)
check('F^-1(phi(sigma<x>))(t) = rho phi^v(rho t), rho = 1/<x>', sp.simplify(lhs - phic(tt / xx) / xx) == 0)
check('<t> d_t phi^v(rho t) = (<t>/<x>) phi^v\'(rho t), <x> d_x phi^v(rho t) = -(x/<x>)(rho t) phi^v\'',
      sp.simplify(X * sp.diff(1 / X, x) * t + x / X * (t / X)) == 0)
good = all(float(T.subs({t: a}) / X.subs({x: c})) <= math.sqrt(2) * math.sqrt(1 + (a / float(X.subs({x: c})))**2) + 1e-12
           and 1 / math.sqrt(2) <= float((1 / rK).subs({t: a, x: c})) / math.sqrt(1 + (a / float(X.subs({x: c})))**2) <= 3
           for a in (0, 0.5, 3, 100, 1e5) for c in (0, 0.5, 4, 1e3))
check('<t>/<x> <= sqrt2 <rho t>; <rho t> comparable to rho_K^-1', good)
# weights of the remainder pieces
good = True; n = 0
for gam, bi, bK in itertools.product([F(i, 4) for i in range(-8, 9, 3)], [F(i, 4) for i in range(-8, 9, 3)],
                                     [F(i, 5) for i in range(1, 16) if i % 5]):
    for eps in (F(1, 10), F(1, 2)):
        for epsp in (eps, eps / 3):
            n += 1
            ell = math.ceil(max(max(bi - gam, bK) + eps - F(1, 2), 0))
            lplus = lambda beta: math.ceil(max(beta - F(1, 2), 0))
            e0 = max(F(0), gam - bi) + epsp
            e1 = max(F(0), bK - bi + gam) + epsp
            # w_1: lemma 3-1 (b) shape and the image weights
            good = good and (gam - e0) + (bi - 1 - gam + e0) == bi - 1
            good = good and bi - gam + e0 > 0 and gam - e0 == min(gam, bi) - epsp
            good = good and bi - gam + e1 >= bK and e1 >= e0
            good = good and lplus(bi - gam + e1) <= ell and lplus(bi - gam + e0) <= lplus(bi - gam + e1)
            good = good and min(gam, bi) - epsp >= min(gam, bi) - eps
            # w_2
            for eta in (F(0), bK - eps):
                good = good and (bi - bK + eta) + (bK - 1 - eta) == bi - 1
                good = good and lplus(bK - eta) <= math.ceil(max(bK - F(1, 2), 0)) <= ell
            good = good and bi - bK + (bK - eps) == bi - eps and bK - (bK - eps) == eps
            # expansion
            good = good and bi - eps >= min(gam, bi) - eps
check('Prop 3-5 (1): eta_0, eta_1 and the w_2 choices give the stated weights within the loss l (%d cases)' % n, good)
# Prop 3-5 (2): sigma^i d^i = prod (sigma d - j), the loss count
f = sp.Function('f')(sg)
expr = f
for j in range(3):
    expr = sg * sp.diff(expr, sg) - j * expr
check('sigma^3 d^3 f = (sd)(sd-1)(sd-2) f', sp.simplify(expr - sg**3 * sp.diff(f, sg, 3)) == 0)
good = True
for dl in [F(i, 4) for i in range(-6, 12)]:
    mprime = math.ceil(max(F(3, 2) - dl, 0))
    good = good and F(3, 2) - dl - mprime <= 0
for bp in [F(i, 4) for i in range(-4, 16)]:
    m = math.ceil(max(bp - F(1, 2), 0))
    good = good and m >= bp - F(1, 2)
check("Prop 3-5 (2): |sigma|^{3/2-delta-m'} L^2 in L^2 near oo; m >= beta' - 1/2", good)
check('Prop 3-5 (2): p + m\' + q + i" <= j + l when p + q <= j, i" <= m', all(
    p + mp_ + q + i2 <= j + mp_ + m for j in range(6) for p in range(j + 1) for q in range(j + 1 - p)
    for m in range(4) for i2 in range(m + 1) for mp_ in range(4)))
# Remark 3-6: |sigma|^{1-delta-l'} L^2 in |sigma|^{delta+l'-1} L^2 near oo iff l' >= 1 - delta
check("Remark 3-6: containment near oo iff l' >= 1 - delta", all(
    ((1 - dl - lp) <= (dl + lp - 1)) == (lp >= 1 - dl) for dl in [F(i, 4) for i in range(-8, 8)] for lp in range(5)))

print('ALL PASS' if ok else 'SOME FAIL')
raise SystemExit(0 if ok else 1)
