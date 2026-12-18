"""R2-AF c03: N-S04-M1 by a route of my own.

A. The Minkowski field over iota+ from canonical coordinates.  T*(t_*, r) with momenta (tau, rho) and the angular
   momentum Q = |eta|^2 (a constant of motion), gbar^-1 = -2 d_t (x)_s d_r + d_r^2 + r^-2 g_S^-1, so
   G = -2 tau rho + rho^2 + Q/r^2.  3b variables: sigma_3b = r tau, xi_3b = r rho, rho_K = r/t, varrho = 1/r,
   xi^ = rho/tau, Gbar_3b = r^2 G, Hbar = -sigma_3b^-1 H_{r^2 G}.  The identities of eq:ii-b-3-4 and Hbar p, p :=
   sigma_3b^-2 Gbar_3b, are derived here from the canonical Hamilton equations, not from the paper's 3b formula.
B. The gap, generically: for ANY metric function G and any degree-0 h, H_G(G h) = G H_G h.  So s_k := s_0 + k G h has
   H s_k = H s_0 on Sigma and H s_0 + k G H h off it: a slab order (sign on Sigma only) that is not monotone on any
   neighbourhood of a point where H h != 0.  Instance over M (interior point, Minkowski, h = c(varrho)/tau^2).
C. Rescaling as the edition uses it near iota+: the e3b symbol is G_e3b = t_* r G and the 3b symbol is G_3b = r^2 G,
   so G_e3b = rho_K^-1 G_3b.  F := Q/tau^2 is constant along H_{G_3b} (monotone on every neighbourhood), but
   H_{G_e3b} F = 2 G_3b Q/(r tau^3) changes sign across Sigma.
D. Route (b) covers B's order: Hbar s_k = k p (Hbar c - 4(1 - xi^) c) has the Hadamard form f_- + g~ p with f_- = 0.
E. The order of q_eps in route (b): with a ~ rho_inf^-k, k = s - (m-1)/2, mu = rho_inf^-(m-1), l^ = rho_inf^m l,
   q = 2 mu a^2 g~ rho_inf^m log rho_inf^-1 has order 2s - m (+delta), and T = Re Op(q) L order 2s (+delta); the
   pairing |<T v, v>| <= |L v|_{s-m+1} |Op(q)^* v|_{-s+m-1} needs |v|_{s-1+delta}.  Control: the order 2k - m.
F. Ch71's box (lem:fwd-box parameters) with the route-(b) symbols added: exact integers.
"""
import sympy as sp
from fractions import Fraction as Fr

fails = 0


def check(name, cond):
    global fails
    print(('PASS ' if cond else 'FAIL ') + name)
    fails += (not bool(cond))


t, r, tau, rho, Q = sp.symbols('t r tau rho Q', real=True)
G = -2*tau*rho + rho**2 + Q/r**2


def Ham(a, F):
    """Canonical Hamilton field of a on T*(t, r) (Q is a constant of motion of every symbol used here)."""
    return sp.diff(a, tau)*sp.diff(F, t) + sp.diff(a, rho)*sp.diff(F, r) - sp.diff(a, t)*sp.diff(F, tau) \
        - sp.diff(a, r)*sp.diff(F, rho)


sig3 = r*tau
xi3 = r*rho
rK = r/t
vr = 1/r
xh = xi3/sig3
G3 = sp.expand(r**2*G)
check('A0 Gbar_3b = -2 sigma xi + xi^2 + |eta|^2 (eq:ii-b-3-2)', sp.simplify(G3 - (-2*sig3*xi3 + xi3**2 + Q)) == 0)


def Hbar(F):
    return sp.simplify(-Ham(G3, F)/sig3)


check('A1 Hbar xi^ = -2(2 - xi^) xi^ (identically)', sp.simplify(Hbar(xh) + 2*(2 - xh)*xh) == 0)
check('A2 Hbar rho_K = 2(1 - xi^) rho_K - 2 xi^ rho_K^2', sp.simplify(Hbar(rK) - (2*(1 - xh)*rK - 2*xh*rK**2)) == 0)
check('A3 Hbar varrho = -2(1 - xi^) varrho', sp.simplify(Hbar(vr) + 2*(1 - xh)*vr) == 0)
fT = (1 - xh)/vr
check('A4 Hbar f_T = 2/varrho', sp.simplify(Hbar(fT) - 2/vr) == 0)
p = G3/sig3**2
check('A5 Hbar p = -4(1 - xi^) p (Sigma invariant, off Sigma too)', sp.simplify(Hbar(p) + 4*(1 - xh)*p) == 0)
etah2 = Q/sig3**2
check('A6 Hbar |eta^|^2 = -4(1 - xi^)|eta^|^2', sp.simplify(Hbar(etah2) + 4*(1 - xh)*etah2) == 0)

# B. the generic gap
h = sp.Function('h')(t, r, tau, rho)
check('B1 H_G (G h) = G H_G h for every h', sp.simplify(Ham(G, G*h) - G*Ham(G, h)) == 0)
c = sp.Function('c')
k = sp.symbols('k', positive=True)
s_k = 7 + k*c(vr)*G/tau**2
Hs = sp.simplify(Ham(G, s_k))
check('B2 on Sigma (G = 0) H_G s_k = 0', sp.simplify(Hs.subs(Q, -r**2*(rho**2 - 2*tau*rho))) == 0)
# interior point t = 3, r = 50 (varrho = 1/50), tau = -1 (future component for this sign convention is immaterial:
# the sign of G H_G(c/tau^2) changes across Sigma at fixed (t, r, tau, rho) and both components are covered by +-)
cc = sp.Lambda(sp.Symbol('v'), 1 + sp.Symbol('v'))      # any c with c' != 0 near the point; also c == const below
pt = {t: 3, r: 50, tau: -1, rho: sp.Rational(1, 5)}
Q0 = sp.solve(G.subs(pt), Q)[0]
vals = []
for j in (3, 6, 12):
    for sgn in (1, -1):
        v = Ham(G, 7 + k*cc(vr)*G/tau**2).subs(pt).subs(Q, Q0 + sgn*sp.Rational(1, 10**j)).subs(k, 1)
        vals.append((j, sgn, sp.nsimplify(v)))
pos = [v for v in vals if v[2] > 0]
neg = [v for v in vals if v[2] < 0]
check(f'B3 off Sigma at distance 1e-3,1e-6,1e-12: H s_k takes both signs ({len(pos)} > 0, {len(neg)} < 0)',
      len(pos) == 3 and len(neg) == 3)
check('B4 control: c constant gives H s_k = 0 identically in Minkowski (tau and Q conserved)',
      sp.simplify(Ham(G, 7 + k*G/tau**2)) == 0)
check('B5 control: k = 0 gives 0', sp.simplify(Ham(G, 7 + 0*cc(vr)*G/tau**2)) == 0)

# C. rescaling by rho_K
Ge3 = t*r*G
check('C0 G_e3b = rho_K^-1 G_3b', sp.simplify(Ge3 - G3/rK) == 0)
F = Q/tau**2
check('C1 H_{G_3b} F = 0 identically', sp.simplify(Ham(G3, F)) == 0)
HF = sp.simplify(Ham(Ge3, F))
check('C2 H_{G_e3b} F = 2 G_3b Q/(r tau^3)', sp.simplify(HF - 2*G3*Q/(r*tau**3)) == 0)
pt2 = {t: 3, r: 50, tau: -1, rho: sp.Rational(1, 5)}
Q2 = sp.solve(G.subs(pt2), Q)[0]
vp = HF.subs(pt2).subs(Q, Q2 + sp.Rational(1, 10**6))
vm = HF.subs(pt2).subs(Q, Q2 - sp.Rational(1, 10**6))
check(f'C3 the sign of H_(G_e3b) F differs on the two sides of Sigma ({sp.N(vp, 3)}, {sp.N(vm, 3)})', vp*vm < 0)
check('C4 on Sigma the two fields agree up to the factor rho_K^-1 (H_{G_e3b} F = 0 there)',
      sp.simplify(HF.subs(Q, sp.solve(G, Q)[0])) == 0)

# D. route (b) covers the order of c01 (s_k = 7 + k rho_K^2 p): Hadamard form with f_- = 0
cfun = rK**2
s_c01 = 7 + k*cfun*p
lhs = Hbar(s_c01)
gt = k*(Hbar(cfun) - 4*(1 - xh)*cfun)
check('D1 Hbar s = 0 + g~ p, g~ = k(Hbar c - 4(1 - xi^)c) smooth: the second form of (B) holds with f_- = 0',
      sp.simplify(lhs - gt*p) == 0)

# E. orders in route (b)
s_, m_, dl = sp.symbols('s m delta', real=True)
kk = s_ - (m_ - 1)/2
ord_q = (m_ - 1) + 2*kk + (-m_)            # mu, a^2, rho_inf^m
check(f'E1 order of q_eps = {sp.simplify(ord_q)} (= 2s - m), i.e. 2k - 1, not 2k - m', sp.simplify(ord_q - (2*s_ - m_)) == 0
      and sp.simplify(ord_q - (2*kk - 1)) == 0)
check('E2 control: 2k - m equals 2s - m only at m = 1', sp.solve(sp.Eq(2*kk - m_, 2*s_ - m_), m_) == [1])
check('E3 T_eps = Re Op(q)L has order 2s (the order of Op(H_l(a^2)))', sp.simplify(ord_q + m_ - 2*s_) == 0)
src = sp.symbols('x')
# Op(q)^* : H^x -> H^(x - (2s - m)) must land in H^(-s+m-1)
xsol = sp.solve(sp.Eq(src - (2*s_ - m_), -s_ + m_ - 1), src)[0]
check(f'E4 the pairing needs |v| at order {xsol} = s - 1 (+delta), below s - 1/2 + delta_0 for every m',
      sp.simplify(xsol - (s_ - 1)) == 0)

# F. Ch71 box at its own largest site: (2, s + 1, 13) with s+ = 12, s- = -9, tau = 25, sigma_* = 34 (lem:fwd-box proof)
m, N, sp_, sm = 2, 13, 12, -9
tau_ = max(1, sp_ + N)
sj_lo, sj_hi = sm - tau_, sp_
sigma = max(abs(sj_lo), abs(sj_hi))
Kp = sigma + m + 2
sym_lo, sym_hi = -2*sigma - m - 1, 2*sigma + m + 1
sob_lo, sob_hi = -sigma - N - m - 2, Kp
dlt = Fr(1, 100)
q_lo, q_hi = 2*sj_lo - m, 2*sj_hi - m + dlt
T_lo, T_hi = 2*sj_lo, 2*sj_hi + dlt
check(f'F0 Ch71 site reproduced: tau = {tau_}, s_j in [{sj_lo}, {sj_hi}], sigma_* = {sigma}', tau_ == 25 and sigma == 34)
check(f'F1 q_eps orders [{q_lo}, {q_hi}] inside the (D5) symbol range [{sym_lo}, {sym_hi}]',
      sym_lo <= q_lo and q_hi <= sym_hi)
check(f'F2 T_eps orders [{T_lo}, {T_hi}] inside [{sym_lo}, {sym_hi}]', sym_lo <= T_lo and T_hi <= sym_hi)
so = [(-sj_hi + m - 1), (-sj_lo + m - 1), sj_lo - 1, sj_hi - 1 + dlt]
check(f'F3 new Sobolev orders {[str(x) for x in so]} inside [{sob_lo}, {sob_hi}]', all(sob_lo <= x <= sob_hi for x in so))
check(f'F4 the printed totals: symbol [{sym_lo}, {sym_hi}] = [-71, 71], Sobolev [{sob_lo}, {sob_hi}] = [-51, 38]',
      (sym_lo, sym_hi, sob_lo, sob_hi) == (-71, 71, -51, 38))
# negative control: the test can fail.  A pairing that needed |v| at s_j - N - m - 3 would leave the Sobolev range.
check('F5 control: an order s_j - N - m - 3 at s_j = s- - tau leaves [-51, 38]', not (sob_lo <= sj_lo - N - m - 3))

print('ALL PASS' if fails == 0 else f'{fails} FAIL')
