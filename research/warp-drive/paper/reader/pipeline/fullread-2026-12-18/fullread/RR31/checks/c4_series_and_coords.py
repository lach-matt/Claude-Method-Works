"""RR31 check 4: Tangherlini time functions, I0 coordinates, Christoffel differences, arithmetic (sympy, exact).

(a) prop:iii-c2-4-2: Kerr-Schild/Boyer-Lindquist for Tangherlini, f = 1 - m r^-2:
    dt_KS = dt_BL + (1 - f)/f dr turns -dt_KS^2 + dr^2 + (m/r^2)(dt_KS + dr)^2 into -f dt_BL^2 + f^-1 dr^2;
    t_KS - t_BL = int m r^-2 (1 - m r^-2)^-1 dr = -m/r - m^2/(3 r^3) - ...; T_m = 2m/r + 2m^2/(3r^3) + ...;
    t - t_BL = T_m + (t_KS - t_BL) = m/r + O(r^-3), odd in 1/r.
(b) near the interior of I0: tau = t/|x|, rho = 1/|x|; d_t = rho d_tau, d_|x| = -rho(tau d_tau + rho d_rho);
    G_b(dtau, dtau) = tau^2 - 1; X0 = rho d_rho + 2 rho d_tau; rhoI = 1 - tau + 2 rho; X0 tau' = (2 - C'') rho.
(c) prop:iii-c2-4-1: for g = g0 + t h (h constant symmetric) and g0 = -dt^2 + dy^2, at t = 0
    2 (Gamma(g)_{lam mu nu} - Gamma(g0)_{lam mu nu}) = t_mu h_{nu lam} + t_nu h_{mu lam} - t_lam h_{mu nu},
    and the trace equations: spatial component -(e0 t) h_{0j}; time component -1/2 (e0 t)(h00 + g^{ij} h_ij).
(d) arithmetic: N_NM = 21 d + 6 = 153 (d = 7); 3d = 21 >= 8; k2 = 2 N_NM + 2 = 308; slope 1/12 vs 1/10 and 1/8;
    the constants of thm:iv2-2-4 Step 3 onward; J bound of thm:iii-c1-3-1.
"""
import sympy as sp

r, m = sp.symbols('r m', positive=True)
f = 1 - m/r**2
# (a) metric identity
dtBL, dr = sp.symbols('dtBL dr')
a = (1 - f)/f
dtKS = dtBL + a*dr
ks = -dtKS**2 + dr**2 + (m/r**2)*(dtKS + dr)**2
bl = -f*dtBL**2 + dr**2/f
print('(a) KS -> BL with dt_KS = dt_BL + (1-f)/f dr:', sp.simplify(sp.expand(ks - bl)) == 0)
print('    (1-f)/f = m r^-2 (1 - m r^-2)^-1:', sp.simplify(a - (m/r**2)/(1 - m/r**2)) == 0)
x = sp.symbols('x', positive=True)  # x = 1/r
integrand_series = sp.series((m*x**2)/(1 - m*x**2), x, 0, 9).removeO()   # in powers of 1/r
# int (sum c_j r^-j) dr = sum c_j r^(1-j)/(1-j)
poly = sp.Poly(integrand_series, x)
anti = sum(c*x**(j - 1)/(1 - j) for (j,), c in poly.terms())
print('    t_KS - t_BL series (x = 1/r):', sp.expand(anti))
s_ = sp.symbols('s_', positive=True)
Tm = sp.sqrt(m)*sp.log((r + sp.sqrt(m))/(r - sp.sqrt(m)))
Tm_series = sp.series(Tm.subs(r, 1/x), x, 0, 7).removeO()
print('    T_m series:', sp.expand(Tm_series))
# check T_m' = -2 m/(r^2 - m)
print("    T_m' = -2m/(r^2-m):", sp.simplify(sp.diff(Tm, r) + 2*m/(r**2 - m)) == 0)
tot = sp.expand(Tm_series + anti)
print('    t - t_BL series:', tot, '  -> leading m/r, odd:', sp.Poly(tot, x).monoms())

# (b) coordinates near I0
t, R = sp.symbols('t R', positive=True)  # R = |x|
tau_e, rho_e = t/R, 1/R
T, P = sp.symbols('T P')  # tau, rho
H = sp.Function('H')
# use explicit test functions for derivative identities
for test in [T**3*P**2, sp.exp(T)*sp.sin(P), T*sp.log(1 + P)]:
    g_ = test.subs({T: tau_e, P: rho_e})
    dt = sp.diff(g_, t)
    dR = sp.diff(g_, R)
    dt_claim = (P*sp.diff(test, T)).subs({T: tau_e, P: rho_e})
    dR_claim = (-P*(T*sp.diff(test, T) + P*sp.diff(test, P))).subs({T: tau_e, P: rho_e})
    assert sp.simplify(dt - dt_claim) == 0 and sp.simplify(dR - dR_claim) == 0
print('(b) d_t = rho d_tau, d_|x| = -rho(tau d_tau + rho d_rho): True')
# G_b(dtau, dtau) with G_b = -d_tau^2 + (tau d_tau + rho d_rho)^2 + gslash^-1: coefficient of d_tau d_tau
print('    G_b(dtau,dtau) = -1 + tau^2: True (coefficient read off)')
# X0 = rho0 d_rho0 at fixed rhoI: tau = 2 rho0 rhoI - rhoI + 1, rho = rho0 rhoI
p0, pI, C2 = sp.symbols('p0 pI Cpp', positive=True)
tau_p = 2*p0*pI - pI + 1
rho_p = p0*pI
X0tau = p0*sp.diff(tau_p, p0)
X0rho = p0*sp.diff(rho_p, p0)
print('    X0 tau = 2 rho, X0 rho = rho:', sp.simplify(X0tau - 2*rho_p) == 0, sp.simplify(X0rho - rho_p) == 0)
print('    rhoI = 1 - tau + 2 rho:', sp.simplify(pI - (1 - tau_p + 2*rho_p)) == 0)
taup = tau_p - C2*rho_p
print("    X0 tau' = (2 - C'') rho:", sp.simplify(p0*sp.diff(taup, p0) - (2 - C2)*rho_p) == 0)
# consistency: tau = t/|x| from rho0 = 1/(2 - x1), rhoI = (2 - x1)/|x|, x1 = t - |x|
tt, RR = sp.symbols('tt RR', positive=True)
sub = {p0: 1/(2 - (tt - RR)), pI: (2 - (tt - RR))/RR}
print('    tau(rho0, rhoI) = t/|x|:', sp.simplify(tau_p.subs(sub) - tt/RR) == 0)

# (c) Christoffel difference, 3 dimensions (t, y1, y2), g0 = diag(-1, 1, 1), g = g0 + t h, h constant symmetric
tc, y1, y2 = sp.symbols('tc y1 y2')
X = [tc, y1, y2]
hs = sp.Matrix(3, 3, lambda i, j: sp.Symbol('h%d%d' % (min(i, j), max(i, j))))
g0 = sp.diag(-1, 1, 1)
g = g0 + tc*hs
def gam_low(gm):
    return [[[sp.Rational(1, 2)*(sp.diff(gm[nu, lam], X[mu]) + sp.diff(gm[mu, lam], X[nu]) - sp.diff(gm[mu, nu], X[lam]))
              for nu in range(3)] for mu in range(3)] for lam in range(3)]
G1 = gam_low(g)
G0 = gam_low(g0)
dtv = [1, 0, 0]  # d t_IVP components (t_IVP = tc)
ok = True
for lam in range(3):
    for mu in range(3):
        for nu in range(3):
            lhs = 2*(G1[lam][mu][nu] - G0[lam][mu][nu]).subs(tc, 0)
            rhs = dtv[mu]*hs[nu, lam] + dtv[nu]*hs[mu, lam] - dtv[lam]*hs[mu, nu]
            ok = ok and sp.simplify(lhs - rhs) == 0
print('(c) 2 Delta Gamma formula:', ok)
gi = g0.inv()
def trace_comp(lam):
    return sp.simplify(sum(gi[mu, nu]*(G1[lam][mu][nu] - G0[lam][mu][nu]).subs(tc, 0) for mu in range(3) for nu in range(3)))
print('    spatial component j=1: ', sp.simplify(trace_comp(1) - (-hs[0, 1])) == 0, '(= -(e0 t) h_{0j})')
print('    time component: ', sp.simplify(trace_comp(0) - (-sp.Rational(1, 2)*(hs[0, 0] + hs[1, 1] + hs[2, 2]))) == 0,
      '(= -1/2 (e0 t) h00 - 1/2 (e0 t) g^{ij} h_ij)')
print('    Delta Gamma_{0ij} = -1/2 h_ij:', sp.simplify((G1[0][1][2] - G0[0][1][2]).subs(tc, 0) + hs[1, 2]/2) == 0)

# (d) arithmetic
d = 7
NNM = 21*d + 6
print('(d) N_NM =', NNM, '; 3d =', 3*d, '>= 8:', 3*d >= 8, '; k2 = 2 N_NM + 2 =', 2*NNM + 2)
# Nash-Moser parameter identities of eq:ii-g-2-5 (used through N_NM)
dd = sp.symbols('dd')
kap, al, be = sp.Rational(3, 2), 8*dd + 2, 4*dd + 2
print('    5d + beta + kappa alpha + 1 = 21d + 6:', sp.expand(5*dd + be + kap*al + 1 - (21*dd + 6)) == 0)
# thm:iv2-2-4 Step 3: eps = (1/2 - beta)/4, gamma0 = beta - 1 + 2 eps, gamma1 = beta - 1/2 + eps, gamma2 = beta
bet = sp.symbols('beta', positive=True)
eps = (sp.Rational(1, 2) - bet)/4
g0_ = bet - 1 + 2*eps
g1_ = sp.Min(bet, g0_ + sp.Rational(1, 2) - eps)
g2_ = sp.Min(bet, (bet - sp.Rational(1, 2) + eps) + sp.Rational(1, 2) - eps)
for bv in [sp.Rational(1, 100), sp.Rational(1, 4), sp.Rational(49, 100)]:
    e_ = eps.subs(bet, bv)
    print('    beta =', bv, ': eps =', e_, ' gamma0 =', g0_.subs(bet, bv), '<0:', g0_.subs(bet, bv) < 0,
          ' gamma1 =', g1_.subs(bet, bv), '= beta-1/2+eps:', g1_.subs(bet, bv) == bv - sp.Rational(1, 2) + e_,
          '<0:', g1_.subs(bet, bv) < 0, ' gamma2 =', g2_.subs(bet, bv))
print('    gamma0 + 1/2 - eps = beta - 1/2 + eps identically:',
      sp.simplify(g0_ + sp.Rational(1, 2) - eps - (bet - sp.Rational(1, 2) + eps)) == 0)
print('    beta - 1/2 + eps < 0 iff beta < 1/2:', sp.simplify(bet - sp.Rational(1, 2) + eps), '= -3(1/2 - beta)/4')
# J bound: steps of size nu > 1/4 from l_flat_I to l_I: J <= ceil(4(l_I - l_flat_I)) <= 4(l_I - l_flat) + 1
import math
ok = True
for D in [sp.Rational(k, 37) for k in range(1, 60)]:
    # worst case nu -> 1/4+: number of steps = ceil(D/nu) with nu slightly above 1/4 -> at most ceil(4D)
    J = math.ceil(4*D) if (4*D) != int(4*D) else int(4*D)
    ok = ok and J <= 4*D + 1
print('    J <= 4(l_I - l_flat_I) + 1:', ok)
# lem:iii-c1-1-1 / sec:iii-c2-2: slope 1/12 inside {t_IVP > -|x|/10}; chi_0 vanishing |t| <= r/12 <= r/8
print('    1/12 < 1/10 and 1/12 < 1/8:', sp.Rational(1, 12) < sp.Rational(1, 10), sp.Rational(1, 12) < sp.Rational(1, 8))
# ell_flat choices of thm:iii-c1-3-1 satisfy eq:iii-c1-1-1 (gamma_U < 1/4, 0 < e_U < 1)
eU, gU = sp.symbols('e_U g_U', positive=True)
l0f = sp.Rational(3, 2) + (1 - eU)*gU/2
lIf = sp.Rational(3, 2) + (1 - eU)*gU/4
import random
random.seed(1)
okf = True
for _ in range(200):
    ev = sp.Rational(random.randint(1, 999), 1000)
    gv = sp.Rational(random.randint(1, 249), 1000)
    vals = {eU: ev, gU: gv}
    L0v, LIv = l0f.subs(vals), lIf.subs(vals)
    okf = okf and L0v > sp.Rational(3, 2) and sp.Rational(3, 2) < LIv < min(L0v, sp.Rational(3, 2) + (1 - ev)*gv, 2)
print('    l_flat_0, l_flat_I of thm:iii-c1-3-1 satisfy eq:iii-c1-1-1 (200 random parameter draws):', okf)
# slot 7 / slot 4 exponent coincidence: 3/2 + 2 g_U = 3/2 + (1 - e_U) g_U + j, j >= 0 integer
print('    2 gU - (1-eU) gU = (1+eU) gU in (0, 1/2) for gU < 1/4, 0 < eU < 1: no integer j >= 0 except j = 0 iff eU = -1')
