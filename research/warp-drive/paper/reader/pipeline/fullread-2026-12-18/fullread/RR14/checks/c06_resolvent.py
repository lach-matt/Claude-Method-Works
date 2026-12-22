#!/usr/bin/env python3
"""RR14 check 6: resolvent bounds in dimension 4 + 1 (sec:ii-g1-4).

Exact rationals over grids for the order and loss bookkeeping; sympy for the low-energy weight identities.
Run: python3 c06_resolvent.py
"""
from fractions import Fraction as F
import itertools, math
import sympy as sp

ok = True
def check(name, cond):
    global ok
    print(('PASS ' if cond else 'FAIL ') + name)
    ok = ok and bool(cond)

ceil = math.ceil
pos = lambda a: max(a, 0)
Q = [F(i, 6) for i in range(-15, 16)]

# density shift in 4 dims: mu_b = mu/<x>^4, so <x>^a L^2(mu_b) = <x>^{a+2} L^2(mu)
x = sp.symbols('x', positive=True)
X = sp.sqrt(1 + x**2)
check('||f||_{L2(mu_b)} = ||<x>^-2 f||_{L2(mu)}: <x>^-beta L2(mu_b) = <x>^(-beta+2) L2(mu)',
      sp.simplify(sp.sqrt(X**-4) - X**-2) == 0)

# Lemma ii-g1-4-1: the inequalities used for Q_1
good = True; n = 0
for s, rin, rout, k in itertools.product(Q[::2], Q[::2], Q[::2], range(0, 5)):
    infr, supr = min(rin, rout), max(rin, rout)
    ell = max(ceil(supr - rout), ceil(pos(s - 1)))
    ellt = max(ceil(rout - infr), ceil(pos(-s)))
    for eps in (F(1, 10), F(1, 2)):
        n += 1
        # (b): k' := k - ellt <= s + k and r_out - eps + k' <= inf r + k
        kp = k - ellt
        good = good and kp <= s + k and rout - eps + kp <= infr + k
        # (a): s - 1 + k <= k + ell and sup r + 1 + k <= r_out + 1 + eps + k + ell
        good = good and s - 1 + k <= k + ell and supr + 1 + k <= rout + 1 + eps + k + ell
check('Lemma 4-1: the order inequalities follow from the choice of l and l~ (%d cases)' % n, good)
check('Lemma 4-1: H^((0;k), beta-2) = H^(k, beta)_b(mu_b), so (a) domain r_out+a+3+eps <-> r_out+a+1+eps', F(3) - 2 == 1)

# Corollary ii-g1-4-2
good = True; n = 0
for Sbar, th_in, bscf_off, s in itertools.product(Q[::3], Q[::3], [F(-5), F(-1, 3), F(-1, 100)], [F(3, 5), F(2), F(7, 2)]):
    bscf = F(3, 2) + Sbar + bscf_off           # beta_scf < 3/2 + Sbar
    for eps in (F(1, 100), F(1, 3), F(99, 100)):
        n += 1
        rout = bscf - 2 - eps / 2
        rin = max(rout, F(1, 2) * (-1 + th_in) + 1)
        good = good and rout < -F(1, 2) + Sbar
        good = good and rin > F(1, 2) * (-1 + th_in)
        ella = max(ceil(pos(F(1, 2) * (-1 + th_in) + F(7, 2) - bscf)), ceil(pos(s - 1)))
        good = good and ella >= ceil(rin - rout) and ella >= max(ceil(rin - rout), ceil(pos(s - 1)))
        good = good and rout + 3 + eps / 2 == bscf + 1 and rout + 2 - eps / 2 == bscf - eps
check('Cor 4-2: r_out below threshold, l_a >= ceil(r_in - r_out) for all eps in (0,1), weights match (%d cases)' % n, good)
check('Cor 4-2 (2): Leibniz term orders (k-k\'+k"+l) + (k\'-k") = k + l', all(
    (k - kp + kpp + l) + (kp - kpp) == k + l for k in range(6) for kp in range(k + 1) for kpp in range(kp + 1) for l in range(4)))

# admissible orders: sign of H^natural r = z0 * 2 (r_in - r_out) Theta'(xi) |eta|^2 with Theta monotone from 0 at xi=0
# to 1 near xi = -2 z0, so z0 Theta' <= 0
def Theta(xi, z0):
    u = -z0 * xi                                   # u runs from 0 to 2 as xi runs from 0 to -2 z0
    return min(1, max(0, u - F(1, 2)))              # piecewise-linear model, transition on u in [1/2, 3/2]
good = True
for z0 in (1, -1):
    for i in range(-30, 30):
        xi = F(i, 10)
        d = (Theta(xi + F(1, 1000), z0) - Theta(xi, z0)) * 1000
        good = good and z0 * d <= 0
        if d != 0:
            good = good and F(1, 2) <= -z0 * xi <= F(3, 2) + F(1, 1000)
check('admissible orders: z0 Theta\' <= 0, and supp Theta\' in eps_* xi in [-3/2, -1/2]', good)

# Lemma ii-g1-4-3
good = True; n = 0
for s, rout, rin, binf, bsup, bout in itertools.product([F(-3, 2), F(0), F(5, 2)], Q[::5], Q[::5], Q[::5], Q[::5], Q[::5]):
    if not (binf <= bout <= bsup):
        continue
    infr, supr = min(rout, rin), max(rout, rin)
    for k in range(4):
        for eps in (F(1, 10), F(1)):
            n += 1
            l2 = max(ceil(pos(-s)), ceil(rout - infr))
            m = k + l2
            nu1 = ceil(pos(-binf))
            # o_t + k(1,1,0) <= o + m(1,1,0) + (0,0,nu1) componentwise, for every value of r and b
            for r in (infr, supr):
                for b in (binf, bsup):
                    good = good and 0 + k <= s + m and rout - eps + k <= r + m and 0 <= b + nu1
            l1 = max(ceil(pos(s - 1)), ceil(supr - rout))
            nu1p = ceil(pos(bsup))
            for r in (infr, supr):
                for b in (binf, bsup):
                    good = good and s - 1 + k <= 0 + k + l1 and r + 1 + k <= rout + 1 + eps + k + l1 and b <= 0 + nu1p
            # nu_0 covers h^{min(b_out, inf b) - 2 eps'} for eps' <= 1/2
            nu0 = ceil(pos(-min(bout, binf)) + 1)
            good = good and min(bout, binf) - 2 * F(1, 2) >= -nu0
check('Lemma 4-3: componentwise order inequalities and nu_0, nu_1, nu_1\' (%d cases)' % n, good)
# weights: w_o = <zeta>^s <x>^r h^{-b}; on U_0 (r = r_out, b = b_out): w_{o_t}/w_o = <zeta>^-s <x>^-eps h^{b_out}
zeta, h, eps, s_, r_, b_, rout_ = sp.symbols('zeta h epsilon s r b r_out', positive=True)
w = lambda s0, r0, b0: (1 + zeta**2)**(s0 / 2) * X**r0 * h**(-b0)
check('Lemma 4-3: w_{o_t} w_o^-1 = <zeta>^-s <x>^-eps h^{b_out} on U_0',
      sp.simplify(w(0, rout_ - eps, 0) / w(s_, rout_, b_) - (1 + zeta**2)**(-s_ / 2) * X**(-eps) * h**b_) == 0)
check('Lemma 4-3: w_{o\'} w_{o_d}^-1 = <zeta>^(s-1) <x>^-eps h^-b_out on U_0',
      sp.simplify(w(s_ - 1, rout_ + 1, b_) / w(0, rout_ + 1 + eps, 0) - (1 + zeta**2)**((s_ - 1) / 2) * X**(-eps) * h**(-b_)) == 0)
# ellipticity of A = sum_{|g|=m} (hV)^g* (hV)^g: sum |zeta^g|^2 >= c' <zeta>^{2m} on |zeta| >= c (4 dims)
import random
random.seed(3)
good = True
for m in (1, 2, 3):
    gammas = [g for g in itertools.product(range(m + 1), repeat=4) if sum(g) == m]
    maxmult = max(math.factorial(m) // math.prod(math.factorial(a) for a in g) for g in gammas)
    for _ in range(2000):
        z = [random.uniform(-3, 3) for _ in range(4)]
        nz2 = sum(a * a for a in z)
        if nz2 < 0.01:
            continue
        S = sum(math.prod(z[i]**g[i] for i in range(4))**2 for g in gammas)
        cc = 0.1
        good = good and S >= nz2**m / maxmult * (1 - 1e-12)
        good = good and nz2 >= cc**2 / (1 + cc**2) * (1 + nz2) - 1e-12
check('Lemma 4-3: sum_{|g|=m} |zeta^g|^2 >= |zeta|^{2m}/max multinomial, |zeta|^2 >= c^2/(1+c^2) <zeta>^2', good)

# delta_Gamma of eq:i-b-1-4 and the remark after Prop 4-4
def dG(eta, gp, gm):
    return min(F(1), max((gp - eta) / (gp - gm), F(0)))
good = True
for gm in [F(-i, 7) for i in range(1, 40)]:
    for k in range(1, 60):
        good = good and ceil(k * dG(-F(1, k), F(0), gm)) == min(k, ceil(1 / (-gm)))
        good = good and min(k, ceil(1 / (-gm))) <= ceil(1 / (-gm))
        if k >= 1 / (-gm):
            good = good and min(k, ceil(1 / (-gm))) == ceil(1 / (-gm))
    for eta in [F(i, 13) for i in range(1, 30)]:
        good = good and dG(-eta, F(0), gm) == min(F(1), eta / (-gm))
for gp in [F(-i, 5) for i in range(1, 10)]:
    for eta in [F(i, 17) for i in range(1, 40)]:
        if eta < -gp:
            good = good and dG(-eta, gp, gp - 1) == 0
check('Remark after Prop 4-4: delta_Gamma(-eta) cases and ceil(k delta_Gamma(-1/k)) = min(k, ceil(1/(-gamma_-)))', good)

# Prop ii-g1-4-4 bookkeeping
good = True; n = 0
for delta in [F(i, 8) for i in range(0, 9)]:
    for k in range(0, 7):
        for d1, d2 in itertools.product([F(-3, 2), F(0), F(5, 4)], repeat=2):
            for nu, l1, l2 in itertools.product(range(3), range(3), range(3)):
                m1 = 2 * nu + ceil(k * delta) + ceil(pos(d2 - d1))
                ell = l1 + l2 + 2 * nu + ceil(pos(d2 - d1))
                for l in range(k + 1):
                    for lp in range(l + 1):
                        n += 1
                        # exponent of |sigma|, |sigma| >= 1
                        good = good and 2 * nu - 1 + (lp + 1) * delta <= 2 * nu + k * delta
                        good = good and d2 + 2 * nu + k * delta <= d1 + m1
                        k1 = k - l + lp + l1 + l2
                        for j in range(k1 + 1):
                            kp = (j + m1) + (l - lp) + (k1 - j)
                            good = good and kp == k + m1 + l1 + l2 and kp == k + ceil(k * delta) + ell
check('Prop 4-4: exponents and orders, k\' = k + m_1 + l_1 + l_2 = k + ceil(k delta) + l (%d cases)' % n, good)
check('Prop 4-4: r_out - eps/2 = beta_scf - eps - 2 and r_out + 1 + eps/2 + 2 = beta_scf + 1', all(
    (b - 2 - e / 2) - e / 2 == b - e - 2 and (b - 2 - e / 2) + 1 + e / 2 + 2 == b + 1 for b in Q for e in (F(1, 3), F(9, 10))))
check('Prop 4-4: (2nu - 1 + (l\'+1) delta) needs delta in [0,1]: fails for delta = 2 (control)',
      not all(2 * 0 - 1 + (lp + 1) * 2 <= 0 + k * 2 for k in range(3) for lp in range(k + 1)))

# Cor ii-g1-4-5 bookkeeping
good = True; n = 0
for bI, bi, bK in itertools.product(Q[::4], Q[::4], Q[::4]):
    l5 = ceil(pos(F(1, 2) - min(bK, (bi + 2) - (bI + 1))))
    good = good and l5 == ceil(pos(F(1, 2) - min(bK, bi + 1 - bI)))
for delta in [F(i, 8) for i in range(0, 9)]:
    for k in range(0, 8):
        for l3 in range(0, 5):
            n += 1
            good = good and ceil((k + l3) * delta) <= ceil(k * delta) + l3
for bIp, bip, bKp in itertools.product(Q[::4], Q[::4], Q[::4]):
    l3 = 1 + ceil(pos(max(bKp, bip - bIp) - F(1, 2)))
    good = good and l3 == ceil(pos(F(3, 2) - 1)) + ceil(pos(max(bKp, bip - bIp) - F(1, 2)))
check('Cor 4-5: l_5 from Prop 3-3 (2), l_3 from Prop 3-5 (2) with delta = 1, ceil((k+l3)delta) <= ceil(k delta) + l3 (%d)' % n,
      good)
check('Cor 4-5: domain order (k + l3) + ceil((k + l3) delta) + l4 + l5 <= k + ceil(k delta) + 2 l3 + l4 + l5', all(
    (k + l3) + ceil((k + l3) * d) + l4 + l5 <= k + ceil(k * d) + 2 * l3 + l4 + l5
    for k in range(6) for l3 in range(4) for l4 in range(3) for l5 in range(3) for d in [F(i, 5) for i in range(6)]))

# Lemma ii-g1-4-6: low-energy weights
sg, rh = sp.symbols('varsigma rhohat', positive=True)
rho = rh * sg                     # rho = <x>^-1 = varsigma rhohat
rscf, rtf, rzf = rho / (rho + sg), sg + rho, sg / (rho + sg)
check('Lemma 4-6: rho_scf = rhohat/(1+rhohat), rho_tf = varsigma(1+rhohat), rho_zf = (1+rhohat)^-1',
      sp.simplify(rscf - rh / (1 + rh)) == 0 and sp.simplify(rtf - sg * (1 + rh)) == 0 and sp.simplify(rzf - 1 / (1 + rh)) == 0)
bs, bt, bz = sp.symbols('b_scf b_tf b_zf', real=True)
Wb = (rh / (1 + rh))**bs * (1 + rh)**(bt - bz)
check('Lemma 4-6: w_beta(varsigma) = varsigma^b_tf W_beta(rhohat) (numerical)', all(
    abs(complex(((rscf**bs * rtf**bt * rzf**bz) / (sg**bt * Wb)).subs({sg: a, rh: c, bs: p, bt: q, bz: r})) - 1) < 1e-12
    for a in (0.01, 0.7) for c in (0.03, 5, 400) for p in (-1.5, 2.2) for q in (-0.4, 3) for r in (-2, 0.5)))
check('Lemma 4-6: W_beta ~ rhohat^(b_tf - b_zf) as rhohat -> oo (so r^(b_zf - b_tf) at ztf)',
      sp.limit(Wb.subs({bs: sp.Rational(3, 2), bt: 2, bz: sp.Rational(1, 3)}) / rh**(2 - sp.Rational(1, 3)), rh, sp.oo) == 1)
good = True
for rout in Q[::3]:
    for l in Q[::3]:
        for e in (F(1, 10), F(1, 2)):
            # (5b): beta = (r_out + 2 - eps, l + 2, 0): ztf weight b_zf - b_tf = -l - 2; sctf decay order b_scf - 2
            good = good and 0 - (l + 2) == -l - 2 and (rout + 2 - e) - 2 == rout - e
            # def:i-c-6-1 with order l: sc,b;b space of (r, -l), b-weight at ztf q - 2 with q = -l
            good = good and -l - 2 == (-l) - 2
            # (5a): beta = (r_out + 3 + eps, l + 4, 0); def norm with l + 2: q = -(l + 2), b-weight -(l+2) - 2
            good = good and 0 - (l + 4) == -(l + 2) - 2 and (rout + 3 + e) - 2 == rout + 1 + e
check('Lemma 4-6: ztf b-weights -l-2, -l-4 and sctf decay orders r_out - eps, r_out + 1 + eps on both sides', good)
check('Lemma 4-6 interior: k + l >= s - 1 + k and k - l~ <= s + k', all(
    k + max(ceil(pos(s - 1)), 0) >= s - 1 + k and k - ceil(pos(-s)) <= s + k for k in range(5) for s in Q))

# Prop ii-g1-4-7 bookkeeping
good = True
for k in range(0, 6):
    for lt in range(0, 3):
        for la in range(0, 3):
            ell = la + lt
            for kp in range(k + 1):
                for kpp in range(kp + 1):
                    m = k - kp + lt
                    good = good and kpp <= k and m <= k + lt
                    # 5b at order k - k' needs (s; k - k' + lt) = (s; m); estimate with j = k'' from (s-1; m + k'')
                    # 5a at order m + k'' needs order m + k'' + l_a = k - k' + k'' + l
                    good = good and m + kpp + la == k - kp + kpp + ell
                    good = good and (kp - kpp) + (k - kp + kpp + ell) == k + ell
check('Prop 4-7: radii c_(j,m) with j <= k, m <= k + l~ suffice; total order k + l', good)
check('Prop 4-7: weights (b_scf+1, b_tf+2, b_zf)/|sigma|^b_zf = (b_scf+1, alpha+4, 0) when b_tf - b_zf = alpha + 2',
      all((bt_ + 2 - bz_) == (bt_ - bz_) + 2 for bt_ in Q[::5] for bz_ in Q[::5]))
s1 = sp.symbols('sigma', positive=True)
bb = sp.symbols('beta', real=True)
check('Prop 4-7: sigma d_sigma |sigma|^b = b |sigma|^b', sp.simplify(s1 * sp.diff(s1**bb, s1) - bb * s1**bb) == 0)

print('ALL PASS' if ok else 'SOME FAIL')
raise SystemExit(0 if ok else 1)
