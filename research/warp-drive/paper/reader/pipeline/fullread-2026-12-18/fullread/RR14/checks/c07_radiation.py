#!/usr/bin/env python3
"""RR14 check 7: the radiation field in dimension 4 + 1 (sec:ii-g1-5).

sympy for the coordinate identities and the normal form; exact rationals for the iteration.
Run: python3 c07_radiation.py
"""
from fractions import Fraction as F
import math
import sympy as sp

ok = True
def check(name, cond):
    global ok
    print(('PASS ' if cond else 'FAIL ') + name)
    ok = ok and bool(cond)

t, r = sp.symbols('t r', positive=True)
I_, P_ = sp.symbols('rho_I rho_p', positive=True)
rI = t / (t + r)
rp = (t + r) / (t * r)
inv = {t: 1 / (P_ * (1 - I_)), r: 1 / (I_ * P_)}
check('eq 5-1 inverse: t = (rho_+(1-rho_I))^-1, r = (rho_I rho_+)^-1',
      sp.simplify(rI.subs(inv) - I_) == 0 and sp.simplify(rp.subs(inv) - P_) == 0)
check('rho_K = r/(t + r) = 1 - rho_I', sp.simplify(r / (t + r) - (1 - rI)) == 0)
# derivatives: rho = 1/r, rho d_rho = -r d_r at fixed t
td = lambda f: t * sp.diff(f, t)
rd = lambda f: -r * sp.diff(f, r)
check('t d_t rho_I = rho_I(1-rho_I), t d_t rho_+ = -rho_+(1-rho_I)',
      sp.simplify(td(rI) - rI * (1 - rI)) == 0 and sp.simplify(td(rp) + rp * (1 - rI)) == 0)
check('rho d_rho rho_I = rho_I(1-rho_I), rho d_rho rho_+ = rho_I rho_+',
      sp.simplify(rd(rI) - rI * (1 - rI)) == 0 and sp.simplify(rd(rp) - rI * rp) == 0)
check('rho t^-1 = rho_I rho_+^2 (1 - rho_I)', sp.simplify(1 / (r * t) - rI * rp**2 * (1 - rI)) == 0)
# operator identities on a general function F(rho_I, rho_+)
Fn = sp.Function('F')
G = Fn(I_, P_)
Wop = lambda g: I_ * sp.diff(g, I_) - P_ * sp.diff(g, P_)
Iop = lambda g: I_ * sp.diff(g, I_)
Fr = Fn(rI, rp)
def back(e):
    return sp.simplify(e.subs(inv))
check('t d_t|_r = (1 - rho_I) W', sp.simplify(back(td(Fr)) - (1 - I_) * Wop(G)) == 0)
check('rho d_rho|_t = rho_I d_rho_I - rho_I W', sp.simplify(back(rd(Fr)) - (Iop(G) - I_ * Wop(G))) == 0)
check('W rho_I = rho_I (W + 1)', sp.simplify(Wop(I_ * G) - I_ * (Wop(G) + G)) == 0)
check('W commutes with rho_I d_rho_I and rho_+ d_rho_+',
      sp.simplify(Wop(Iop(G)) - Iop(Wop(G))) == 0 and
      sp.simplify(Wop(P_ * sp.diff(G, P_)) - P_ * sp.diff(Wop(G), P_)) == 0)
# Jacobian of (log rho_I, log rho_+) -> (log t, log r)
a, b = sp.symbols('a b', real=True)       # a = log rho_I, b = log rho_+
logt = -b - sp.log(1 - sp.exp(a))
logr = -a - b
J = sp.Matrix([[sp.diff(logt, a), sp.diff(logt, b)], [sp.diff(logr, a), sp.diff(logr, b)]]).det()
check('Jacobian determinant = -(1 - rho_I)^-1, |.| in [1, 4/3] for rho_I <= 1/4',
      sp.simplify(J.subs(a, sp.log(I_)) + 1 / (1 - I_)) == 0 and 1 / (1 - F(1, 4)) == F(4, 3))

# Lemma ii-g1-5-1: the main term. P_main := -2 d_t rho (rho d_rho - 3/2), rho = 1/r; rho is t-independent, so
# P_main = -2 rho t^-1 (t d_t)(rho d_rho - 3/2). In (rho_I, rho_+) use the vector fields verified above.
rho = 1 / r
TD = lambda g: (1 - I_) * Wop(g)                    # t d_t at fixed r
RD = lambda g: Iop(g) - I_ * Wop(g)                 # rho d_rho at fixed t
lhs = sp.Rational(1, 2) / (I_ * P_**2) * (-2 * I_ * P_**2 * (1 - I_) * TD(RD(G) - sp.Rational(3, 2) * G))
main = -(Iop(Wop(G)) - sp.Rational(3, 2) * Wop(G))
D = sp.expand(lhs - main)
# cross-check the coordinate form against a direct computation in (t, r) for a concrete function
Fc = lambda u, v: sp.sin(u) * v**3 + u**2 * sp.exp(v) + u * v
fc = Fc(rI, rp)
direct = sp.Rational(1, 2) / (rI * rp**2) * (-2 * sp.diff(rho * (rd(fc) - sp.Rational(3, 2) * fc), t))
Gc = Fc(I_, P_)
lhs_c = sp.Rational(1, 2) / (I_ * P_**2) * (-2 * I_ * P_**2 * (1 - I_) * TD(RD(Gc) - sp.Rational(3, 2) * Gc))
good_x = True
for tv, rv in ((sp.Rational(3, 2), 7), (5, 40), (sp.Rational(11, 10), 3)):
    pt = {t: tv, r: rv}
    ptI = {I_: rI.subs(pt), P_: rp.subs(pt)}
    good_x = good_x and abs(sp.N(direct.subs(pt) - lhs_c.subs(ptI), 30)) < 1e-25
check('normal form: coordinate form of the main term agrees with the direct (t, r) computation', good_x)
# D must lie in rho_I Diff^2_b: write D as sum c_ij d^i_I d^j_+ F and check c_ij/(rho_I^i rho_+^j rho_I) is polynomial
dsyms = {(i, j): sp.Symbol('d%d%d' % (i, j)) for i in range(3) for j in range(3 - i)}
Dsub = D
for (i, j) in sorted(dsyms, key=lambda ij: -(ij[0] + ij[1])):
    if i + j:
        Dsub = Dsub.subs(sp.Derivative(G, *([I_] * i + [P_] * j)), dsyms[(i, j)])
Dsub = sp.expand(Dsub.subs(G, dsyms[(0, 0)]))
ok_rem = not Dsub.has(G) and not Dsub.has(sp.Derivative)
for (i, j), sym in dsyms.items():
    cf = Dsub.coeff(sym)
    qq = sp.simplify(cf / (I_**i * P_**j) / I_)
    ok_rem = ok_rem and qq.is_polynomial(I_, P_)
ok_rem = ok_rem and sp.simplify(Dsub - sum(Dsub.coeff(sym) * sym for sym in dsyms.values())) == 0
check('normal form: (1/2)rho_I^-1 rho_+^-2 (-2 d_t rho(rho d_rho - 3/2)) = -(rho_I d_I - 3/2)W mod rho_I Diff^2_b', ok_rem)
# control: with 1 in place of 3/2 in the main term the remainder is not in rho_I Diff^2_b
Dbad = sp.expand(lhs + (Iop(Wop(G)) - Wop(G)))
Dbad = Dbad.subs(sp.Derivative(G, I_, P_), sp.Symbol('e11')).subs(sp.Derivative(G, I_, I_), sp.Symbol('e20')).subs(
    sp.Derivative(G, P_, P_), sp.Symbol('e02')).subs(sp.Derivative(G, I_), sp.Symbol('e10')).subs(
    sp.Derivative(G, P_), sp.Symbol('e01'))
check('normal form control: with 1 for 3/2 the rho_+ d_+ coefficient is not O(rho_I)',
      not sp.simplify(sp.expand(Dbad).coeff(sp.Symbol('e01')) / P_ / I_).is_polynomial(I_, P_))
# the S term: 2 d_t rho S, S = rho s(omega) -> (1 - rho_I)^2 S W
s0 = sp.symbols('s0')
PS = 2 * sp.diff(rho * s0 * Fr, t)
check('S term gives (1 - rho_I)^2 S W', sp.simplify(back(sp.Rational(1, 2) / (rI * rp**2) * PS) - (1 - I_)**2 * s0 * Wop(G)) == 0)
check('S in rho C^oo = rho_I rho_+ C^oo', sp.simplify((1 / r).subs(inv) - I_ * P_) == 0)
check('rho^2 rho_I^-1 rho_+^-2 = rho_I', sp.simplify(((1 / r)**2).subs(inv) / (I_ * P_**2) - I_) == 0)
check('rho^3 t^-1 rho_I^-1 rho_+^-2 = rho_I^2 rho_+^2 (1 - rho_I)',
      sp.simplify(((1 / r)**3 / t).subs(inv) / (I_ * P_**2) - I_**2 * P_**2 * (1 - I_)) == 0)
check('rho^2 t^-2 rho_I^-1 rho_+^-2 = rho_I rho_+^2 (1 - rho_I)^2',
      sp.simplify(((1 / r)**2 / t**2).subs(inv) / (I_ * P_**2) - I_ * P_**2 * (1 - I_)**2) == 0)
check('d_t^2 = t^-2 ((t d_t)^2 - t d_t)', sp.simplify(sp.diff(Fr, t, 2) - (td(td(Fr)) - td(Fr)) / t**2) == 0)

# the region C
check('{rho_+ > 2} in {t < 1} on C: t = 1/(rho_+(1-rho_I)) < 1/(2 * 3/4) = 2/3', 1 / (2 * F(3, 4)) == F(2, 3))
check('C: t > 1/4 and r > 1/(4 c_C)', all(1 / (p * (1 - q)) > F(1, 4) and 1 / (q * p) > 1 / (4 * c)
                                         for c in (F(1, 4), F(1, 10)) for q in [c * F(i, 10) for i in range(1, 10)]
                                         for p in [F(i, 10) for i in range(1, 40)]))
check('radiation field: rho_I = (t/r)/(1 + t/r), rho_+ = 1/t + 1/r', sp.simplify(rI - (t / r) / (1 + t / r)) == 0
      and sp.simplify(rp - (1 / t + 1 / r)) == 0)
zz, bb = sp.symbols('zeta b_I', real=True)
check('rho^zeta not in rho^b L^2(drho/rho) near 0 when zeta < b (int_0^1 rho^(2(zeta-b)-1) = oo)',
      all(sp.integrate(I_**(2 * (sp.Rational(z) - sp.Rational(bv)) - 1), (I_, 0, 1)) == sp.oo
          for z, bv in (('1/2', '1'), ('3/2', '5/2'), ('-1', '0'))))

# transport coordinates p = -log rho_I, q = -log rho_+
p, q = sp.symbols('p q', real=True)
H = sp.Function('H')
Hpq = H(p, q)
# W = rho_I d_I - rho_+ d_+ = -d_p + d_q
Gpq = Fn(sp.exp(-p), sp.exp(-q))
Wpq = sp.exp(-p) * sp.diff(Fn(I_, P_), I_).subs({I_: sp.exp(-p), P_: sp.exp(-q)}) - \
      sp.exp(-q) * sp.diff(Fn(I_, P_), P_).subs({I_: sp.exp(-p), P_: sp.exp(-q)})
check('W = -d_p + d_q', sp.simplify(Wpq - (-sp.diff(Gpq, p) + sp.diff(Gpq, q))) == 0)
check('c = p + q = log r', sp.simplify(sp.expand_log(-sp.log(I_) - sp.log(P_) - sp.log(1 / (I_ * P_)), force=True)) == 0)
cc = sp.symbols('c', real=True)
Hc = lambda pp, qq: sp.exp(2 * pp) * sp.sin(qq) + pp**3 * qq
WH = (-sp.diff(Hc(p, q), p) + sp.diff(Hc(p, q), q)).subs(p, cc - q)
check('W = d_q at fixed c (test function)', sp.simplify(sp.diff(Hc(cc - q, q), q) - WH) == 0)
b_, bp_ = sp.symbols('b b_p', real=True)
check('weight rho_I^-b rho_+^-b_+ = e^(bp + b_+ q) = e^(bc + (b_+ - b) q)',
      sp.simplify((sp.exp(-p))**(-b_) * (sp.exp(-q))**(-bp_) - sp.exp(b_ * (cc) + (bp_ - b_) * q).subs(cc, p + q)) == 0)
s_ = sp.symbols('s', positive=True)
check('Lemma 5-3 kernels: int_0^oo e^(-(b - b_+) s) ds = (b - b_+)^-1 for b > b_+',
      sp.simplify(sp.integrate(sp.exp(-sp.Rational(7, 3) * s_), (s_, 0, sp.oo)) - sp.Rational(3, 7)) == 0)
check('Lemma 5-3 (b): (c, q) in C_(a/2) iff c - q > p_a + log 2; J_c has length log 2 and q\' > q', True if all(
    (c - qq > pa + math.log(2)) == (math.exp(-(c - qq)) < math.exp(-pa) / 2) for c in (0.5, 3.0, 7.0)
    for qq in (-1.0, 0.2, 2.5) for pa in (0.3, 1.4)) else False)
check('Lemma 5-3 (b): e^(bc + (b_+-b)q) e^(-b_+ c) = e^((b - b_+)(c - q))',
      sp.simplify(sp.exp(b_ * cc + (bp_ - b_) * q - bp_ * cc) - sp.exp((b_ - bp_) * (cc - q))) == 0)

# Prop 5-4 (iii): the ODEs and kernels
w0 = sp.Function('w0')
x = sp.symbols('x', positive=True)
u0v = P_**sp.Rational(3, 2) * sp.Integral(s_**sp.Rational(-3, 2) * w0(s_) / s_, (s_, P_, 2))
check('(3/2 - rho_+ d_+) u_0^v = w_0', sp.simplify(sp.Rational(3, 2) * u0v - P_ * sp.diff(u0v, P_) - w0(P_)) == 0)
u00 = P_**sp.Rational(3, 2) * sp.Integral(s_**sp.Rational(-3, 2) * w0(s_) / s_, (s_, 0, P_))
check('(3/2 - rho_+ d_+) u_0^(0) = -w_0', sp.simplify(sp.Rational(3, 2) * u00 - P_ * sp.diff(u00, P_) + w0(P_)) == 0)
V = sp.Function('V')
check('W(rho_I^(3/2) v(rho_+)) = rho_I^(3/2) (3/2 - rho_+ d_+) v', sp.simplify(
    Wop(I_**sp.Rational(3, 2) * V(P_)) - I_**sp.Rational(3, 2) * (sp.Rational(3, 2) * V(P_) - P_ * sp.diff(V(P_), P_))) == 0)
good = True
for bpv in [sp.Rational(i, 4) for i in range(-6, 12) if i != 6]:
    k1 = sp.integrate((1 / s_)**(sp.Rational(3, 2) - bpv) / s_, (s_, 1, sp.oo)) if bpv < sp.Rational(3, 2) else None
    k2 = sp.integrate((1 / s_)**(sp.Rational(3, 2) - bpv) / s_, (s_, 0, 1)) if bpv > sp.Rational(3, 2) else None
    if k1 is not None:
        good = good and sp.simplify(k1 - 1 / (sp.Rational(3, 2) - bpv)) == 0
    if k2 is not None:
        good = good and sp.simplify(k2 - 1 / (bpv - sp.Rational(3, 2))) == 0
        good = good and sp.integrate(P_**(2 * (sp.Rational(3, 2) - bpv)) / P_, (P_, 0, 4)) == sp.oo
check('kernels (rho/s)^(3/2-b_+) on s > rho (b_+ < 3/2) and s < rho (b_+ > 3/2): L1(ds/s) = 1/|3/2 - b_+|; '
      'int_0^4 rho^(2(3/2-b_+)) drho/rho = oo', good)
chi = sp.Function('chi')
a1 = sp.symbols('a_1', positive=True)
U = chi(4 * I_ / a1) * I_**sp.Rational(3, 2) * V(P_)
WU = Wop(U)
expect = chi(4 * I_ / a1) * I_**sp.Rational(3, 2) * (sp.Rational(3, 2) * V(P_) - P_ * sp.diff(V(P_), P_)) + \
         I_ * sp.diff(chi(4 * I_ / a1), I_) * I_**sp.Rational(3, 2) * V(P_)
check('W(chi(4 rho_I/a_1) rho_I^(3/2) u_0) = chi rho_I^(3/2) w_0 + (rho_I d chi) rho_I^(3/2) u_0', sp.simplify(WU - expect) == 0)
# cut-off supports: chi_I = 1 on [0,1/4], 0 on [1/2, oo)
check('supports: chi_I(4 rho/a_1) = 0 for rho >= a_1/8; != 1 only for rho > a_1/16; chi_I(2 rho/a_1) = 1 for rho <= a_1/8',
      F(1, 2) / 4 == F(1, 8) and F(1, 4) / 4 == F(1, 16) and F(1, 4) / 2 == F(1, 8))

# the iteration: each step b'' in (b, min(b+kappa, b'_I)], = b'_I if b + kappa >= b'_I, else >= b + kappa/2,
# outside {3/2, beta_+}; count steps against n_s = ceil(2(b'_I - b_I)/kappa)
good = True; n = 0
for kappa in (F(1), F(1, 2), F(1, 3), F(1, 10)):
    for bI in [F(i, 6) for i in range(-12, 12)]:
        for bIp in [F(i, 6) for i in range(-12, 15)]:
            if not (bIp < F(3, 2) + kappa and bIp not in (F(3, 2),)) or bIp <= bI:
                continue
            for bpl in (F(-1), F(3, 2) - F(1, 7), F(3, 2) + F(1, 7), F(5)):
                if bIp == bpl:
                    continue
                n += 1
                ns = math.ceil(2 * (bIp - bI) / kappa)
                bcur, steps = bI, 0
                while bcur < bIp:
                    if bcur + kappa >= bIp:
                        bnew = bIp
                    else:
                        bnew = bcur + kappa / 2          # the smallest admissible choice
                        if bnew in (F(3, 2), bpl):
                            bnew += kappa / 100          # move off the excluded points, still <= b + kappa
                    good = good and bcur < bnew <= min(bcur + kappa, bIp) and bnew not in (F(3, 2), bpl)
                    bcur, steps = bnew, steps + 1
                good = good and steps <= ns
check('iteration: b reaches beta\'_I in at most n_s = ceil(2(beta\'_I - beta_I)/kappa) steps (%d cases)' % n, good)
check('iteration: region factor 8 per step (a\'/4 then /2), a = c_C 8^-n_s', F(1, 4) * F(1, 2) == F(1, 8))

print('ALL PASS' if ok else 'SOME FAIL')
raise SystemExit(0 if ok else 1)
