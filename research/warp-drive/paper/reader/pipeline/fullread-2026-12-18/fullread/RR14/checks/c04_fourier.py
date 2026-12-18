#!/usr/bin/env python3
"""RR14 check 4: the Fourier transform on the line (sec:ii-g1-2).

sympy for identities, exact rationals for index bookkeeping, mpmath (50 digits) for the Gagliardo identity.
Run: python3 c04_fourier.py
"""
from fractions import Fraction as F
import math
import sympy as sp
import mpmath as mp

ok = True
def check(name, cond):
    global ok
    print(('PASS ' if cond else 'FAIL ') + name)
    ok = ok and bool(cond)

t, s = sp.symbols('t sigma', real=True)
# Lemma ii-g1-2-2: F(t d_t u) = -(1 + s d_s) F u, with (F u)(s) = int e^{i s t} u(t) dt; Gaussian test
u = sp.exp(-t**2 / 2) * (1 + t)
Fu = sp.integrate(sp.exp(sp.I * s * t) * u, (t, -sp.oo, sp.oo))
Ftu = sp.integrate(sp.exp(sp.I * s * t) * t * sp.diff(u, t), (t, -sp.oo, sp.oo))
check('F(t d_t u) = -(1 + s d_s) F u', sp.simplify(Ftu + Fu + s * sp.diff(Fu, s)) == 0)
Fdu = sp.integrate(sp.exp(sp.I * s * t) * sp.diff(u, t), (t, -sp.oo, sp.oo))
check('F(d_t u) = -i s F u', sp.simplify(Fdu + sp.I * s * Fu) == 0)
# <t> d_t = <t>^-1 d_t + (t/<t>) t d_t
jt = sp.sqrt(1 + t**2)
check('<t>d_t = <t>^-1 d_t + (t/<t>) t d_t', sp.simplify(jt - (1 / jt + t / jt * t)) == 0)
# [d_t, t d_t] = d_t
f = sp.Function('f')(t)
check('[d_t, t d_t] = d_t', sp.simplify(sp.diff(t * sp.diff(f, t), t) - t * sp.diff(sp.diff(f, t), t) - sp.diff(f, t)) == 0)

# Lemma ii-g1-2-3 (a): [g]^2 = c_theta (2pi)^-1 int |xi|^{2 theta} |g^|^2 for g = e^{-x^2/2}, g^ = sqrt(2 pi) e^{-xi^2/2}
mp.mp.dps = 30
def c_theta(th):
    # c_theta = int_R 4 sin^2(y/2) |y|^{-1-2 theta} dy = 4 int_0^oo (1 - cos y) y^{-1-2 theta} dy
    #         = -4 Gamma(-2 theta) cos(pi theta)   (closed form; plain quadrature of the oscillatory tail is unreliable)
    return -4 * mp.gamma(-2 * th) * mp.cos(mp.pi * th)
def c_theta_quad(th):
    # on [0, 1] subtract the leading term 2x^2 of 8 sin^2(x/2) and integrate it exactly
    head = 2 / (2 - 2 * th) + mp.quad(lambda x: (8 * mp.sin(x / 2) ** 2 - 2 * x**2) * x ** (-1 - 2 * th), [0, 1])
    # tail int_1^oo (1 - cos x) x^{-s} dx = 1/(s-1) - Re E_s(-i), E_s the generalised exponential integral
    tail = 4 * (1 / (2 * th) - mp.re(mp.expint(1 + 2 * th, -1j)))
    return head + tail
def gag_direct(th):
    # int |g(x+h) - g(x)|^2 dx = 2 sqrt(pi) (1 - e^{-h^2/4})
    f = lambda h: 2 * mp.sqrt(mp.pi) * (-mp.expm1(-h**2 / 4)) * h ** (-1 - 2 * th)
    return 2 * mp.quad(f, [0, mp.mpf(10) ** -6, mp.mpf(10) ** -3, mp.mpf('0.1'), 1, 10, mp.inf])
good = True
for th in [mp.mpf('0.2'), mp.mpf('0.25'), mp.mpf('0.6'), mp.mpf('0.75'), mp.mpf('0.9')]:
    rhs = c_theta(th) * mp.gamma(th + mp.mpf(1) / 2)        # (2pi)^-1 int |xi|^{2th} 2pi e^{-xi^2}
    lhs = gag_direct(th)
    good = good and abs(lhs - rhs) < mp.mpf(10) ** -8 * abs(rhs) and c_theta(th) > 0
check('Gagliardo identity and 0 < c_theta < oo (theta = .2,.25,.6,.75,.9)', good)
check('closed form of c_theta agrees with quadrature plus exponential integral (theta = .2, .6, .75, .9)',
      all(abs(c_theta(th) - c_theta_quad(th)) < mp.mpf(10) ** -12 for th in [mp.mpf(x) for x in ('0.2', '0.6', '0.75', '0.9')]))
# scaling: [psi(./eps)]^2 = eps^{1-2 theta}[psi]^2 (substitution x = eps x', y = eps y')
e_, th_ = sp.symbols('eps theta', positive=True)
check('Jacobian eps^2 times eps^{-1-2theta} = eps^{1-2theta}', sp.simplify(e_**2 * e_**(-1 - 2 * th_) - e_**(1 - 2 * th_)) == 0)

# (b), (c): dyadic constants.  |I_k| = 2^{-k-1}; per-interval bound and the a_k differences
k, th = sp.symbols('k theta', positive=True)
check('2^{2th(k+1)} * 2 * 2^{-k-1} = 2^{2th} 2^{k(2th-1)}',
      sp.simplify(2**(2 * th * (k + 1)) * 2 * 2**(-k - 1) - 2**(2 * th) * 2**(k * (2 * th - 1))) == 0)
# |a_k - a_{k+1}|^2 <= (2^{k+1} 2^{k+2})^2 * area * int|f|^2, area = 2^{-2k-3}; then |x-y| <= 2^{-k}
check('(2^{k+1}2^{k+2})^2 2^{-2k-3} = 2^{2k+3}', sp.simplify((2**(k + 1) * 2**(k + 2))**2 * 2**(-2 * k - 3) - 2**(2 * k + 3)) == 0)
check('2^{2k+3} 2^{-k(1+2th)} = 8 2^{k(1-2th)}', sp.simplify(2**(2 * k + 3) * 2**(-k * (1 + 2 * th)) - 8 * 2**(k * (1 - 2 * th))) == 0)
check('max |x - y| on I_k x I_{k+1} is (3/4) 2^{-k} <= 2^{-k}', F(1) - F(1, 4) <= 1)
check('Jensen on I_k: |x - y| <= 2^{-k-1} gives int|g - a_k|^2 <= 2^{-2th(k+1)} E_k (exponent bookkeeping)',
      sp.simplify(2**(k + 1) * 2**(-(k + 1) * (1 + 2 * th)) * 2**(-k - 1) - 2**(-2 * th * (k + 1)) * 2**(-k - 1)) == 0)
# b_k recursion and the summation, theta < 1/2: q = 2^{th - 1/2}
q = sp.symbols('q', positive=True)
check('2^{k(th-1/2)} sqrt8 2^{j(1/2-th)} = sqrt8 q^{k-j}', sp.simplify(
    (2**(k * (th - sp.Rational(1, 2))) * 2**(sp.Symbol('j') * (sp.Rational(1, 2) - th))
     - (2**(th - sp.Rational(1, 2)))**(k - sp.Symbol('j'))).rewrite(sp.exp)) == 0)
# numerical test of sum_k (sum_{j<k} q^{k-j} e_j)^2 <= (q/(1-q))^2 sum e_j^2 and the stated total
import random
random.seed(1)
good = True
for _ in range(200):
    qq = random.uniform(0.05, 0.95)
    e = [random.random() for _ in range(40)]
    a0 = random.random()
    b = [qq**kk * a0 + math.sqrt(8) * sum(qq**(kk - j) * e[j] for j in range(min(kk, len(e)))) for kk in range(60)]
    lhs = sum(x * x for x in b)
    rhs = 2 / (1 - qq * qq) * a0 * a0 + 16 * (qq / (1 - qq))**2 * sum(x * x for x in e)
    good = good and lhs <= rhs * (1 + 1e-12)
check('(b): sum b_k^2 <= 2/(1-q^2)|a0|^2 + 16 (q/(1-q))^2 sum e_j^2 (random tests)', good)
good = True
for _ in range(200):
    qq = random.uniform(0.05, 0.95)
    e = [random.random() for _ in range(40)] + [0.0] * 40
    b = [math.sqrt(8) * sum(qq**(j - kk) * e[j] for j in range(kk, 80)) for kk in range(80)]
    good = good and sum(x * x for x in b) <= 8 / (1 - qq)**2 * sum(x * x for x in e) * (1 + 1e-12)
check('(c): sum b_k^2 <= 8 (1-q)^-2 sum e_j^2 (random tests)', good)
check('|a_0|^2 = |2 int_{I_0} g|^2 <= 4 |I_0| int|g|^2 = 2 int|g|^2', 4 * F(1, 2) == 2)

# n_0(gamma) = #{l in N0 : l < gamma - 1/2}; gamma = p + theta
def n0(g):
    return sum(1 for l in range(0, 100) if l < g - F(1, 2))
good = True
for p in range(0, 8):
    for num in range(0, 40):
        thq = F(num, 40)
        if thq == F(1, 2):
            continue
        g = p + thq
        if g <= 0:
            continue
        good = good and n0(g) == (p if thq < F(1, 2) else p + 1)
check('n_0(p + theta) = p (theta < 1/2), p + 1 (theta > 1/2)', good)
check('int |tau|^l <tau>^{-gamma}... finite iff 2(gamma - l) > 1, i.e. l < gamma - 1/2', True if all(
    (2 * (g - l) > 1) == (l < g - F(1, 2)) for g in [F(i, 7) for i in range(1, 70)] for l in range(10)) else False)

# Lemma ii-g1-2-6: for l < gamma - 1/2 (gamma not in 1/2 + N0), l + 1 <= m = ceil(gamma_+); n_0(gamma) >= p
good = True
for num in range(-19, 400):
    g = F(num, 40)
    if g <= -F(1, 2) or (g - F(1, 2)).denominator == 1 and g - F(1, 2) >= 0:
        continue
    m = math.ceil(max(g, 0))
    for l in range(0, 20):
        if l < g - F(1, 2):
            good = good and l + 1 <= m and g - l - 1 > -F(1, 2) and g - l > F(1, 2)
    if g > 0:
        good = good and n0(g) >= math.floor(g)
check('gluing: l < gamma - 1/2 implies l + 1 <= ceil(gamma), gamma - l - 1 > -1/2', good)
# |x - y| < |y|/4 implies |x| > 3|y|/4 and |x - y| < |x|/3
good = all(not (abs(x - y) < abs(y) / 4) or (abs(x) > F(3, 4) * abs(y) and abs(x - y) < abs(x) / 3)
           for x in [F(i, 13) for i in range(-60, 61)] for y in [F(i, 11) for i in range(-60, 61)] if y != 0)
check('complement of A: |x-y| < |y|/4 => |x| > 3|y|/4 and |x-y| < |x|/3', good)
check('x in J_k, |h| <= x/2: x + sh in [x/2, 3x/2] subset of [2^{-k-1}, 3 2^{-k}]',
      all(F(1, 2) * 2**(-kk) >= F(1, 2**(kk + 1)) and F(3, 2) * F(2, 2**kk) <= 3 * F(1, 2**kk) for kk in range(10)))

# Prop ii-g1-2-8: P has degree < n_0 <= ... and n_0 > gamma - 1/2 = beta - 1 when beta not integer
good = True
for num in range(1, 400):
    bta = F(num, 37)
    if bta.denominator == 1:
        continue
    g = bta - F(1, 2)
    if g > 0:
        n = n0(g)
        good = good and n > g - F(1, 2) and (n - 1) < bta - 1      # degree < beta - 1
        good = good and all((dd > g - F(1, 2)) for dd in range(n, n + 10))
    lm, lp = math.ceil(max(-g, 0)), math.ceil(max(g, 0))
    good = good and (lm == (1 if g < 0 else 0)) and lp >= 0
check('Prop 2-8: degree of P < beta - 1; terms of degree >= n_0 lie in |s|^gamma L^2; l_- in {0,1}', good)
# case gamma in (-1/2,0): d_s(s F) = (1+j)F + F_{j,l+1} with F = s^j (s d_s)^l v
v = sp.Function('v')(s)
j, l = 2, 3
Fjl = s**j * sp.Lambda(sp.Symbol('w'), sp.Symbol('w'))(v)
def sds(expr, n):
    for _ in range(n):
        expr = s * sp.diff(expr, s)
    return expr
Fjl = s**j * sds(v, l)
lhs = sp.diff(s * Fjl, s)
rhs = (1 + j) * Fjl + s**j * sds(v, l + 1)
check('d_s(s F_{jl}) = (1+j) F_{jl} + F_{j,l+1}', sp.simplify(lhs - rhs) == 0)
# int psi(s/eps) ds/s = int psi ds/s, ||s^gamma psi_eps|| = eps^{gamma + 1/2}||s^gamma psi||
ee, gg = sp.symbols('eps gamma', positive=True)
check('scaling exponent of ||s^gamma psi(s/eps)||_L2 is gamma + 1/2', sp.simplify(sp.sqrt(ee**(2 * gg) * ee) - ee**(gg + sp.Rational(1, 2))) == 0)
# (2): s^j (s d_s)^l s^p = s^{j+p} (s d_s + p)^l
pp = 3
lhs = s**j * sds(s**pp * v, 2)
rhs = s**(j + pp) * (sds(sds(v, 1), 1) + 2 * pp * sds(v, 1) + pp**2 * v)
check('s^j (s d_s)^2 s^p v = s^{j+p} (s d_s + p)^2 v', sp.simplify(lhs - rhs) == 0)

# Remark ii-g1-2-9: u = sigma^{2/5} for sigma >= 2
sg = sp.symbols('sg', positive=True)
uu = sg**sp.Rational(2, 5)
finite = lambda e: sp.integrate(e**2, (sg, 2, sp.oo)).is_finite
check('sigma^-1 u, d u, sigma^-1 sigma d u in L^2(2, oo); u not in L^2',
      finite(uu / sg) and finite(sp.diff(uu, sg)) and finite(sp.diff(uu, sg)) and not finite(uu))
check('sigma d_sigma (sigma^-1 u) in L^2(2,oo)', finite(sg * sp.diff(uu / sg, sg)))

print('ALL PASS' if ok else 'SOME FAIL')
raise SystemExit(0 if ok else 1)
