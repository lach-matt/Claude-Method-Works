"""Chapter 9, lem:past-commutator: the radial commutator identity [box_rad, C] g, and the formula for psi_tau.
Coordinates (tau, v), r = v - tau, L0 = d/dtau at fixed v, d_r = d/dv at fixed tau,
box_rad = -(1 + mu(v)/r^2) L0^2 - 2 d_r L0 + (3/r) d_r,  (C g)(tau, v) = g(tau, psi(tau, v)).  sympy, exact."""
import sympy as sp
tau, v, w, vs = sp.symbols('tau v w v_s', real=True)
mu = sp.Function('mu')
psi = sp.Function('psi')(tau, v)
a = sp.symbols('a0:6')
# the identity involves only the 2-jet of g at (tau, psi); a quadratic with free coefficients realises every 2-jet
g = lambda T, Wv: a[0] + a[1] * T + a[2] * Wv + a[3] * T**2 + a[4] * T * Wv + a[5] * Wv**2
r = v - tau

def box(F, vv):
    """box_rad applied to an expression F(tau, vv); mu evaluated at vv, r = vv - tau"""
    rr = vv - tau
    return -(1 + mu(vv) / rr**2) * sp.diff(F, tau, 2) - 2 * sp.diff(F, tau, vv) + 3 / rr * sp.diff(F, vv)

lhs = box(g(tau, psi), v) - box(g(tau, w), w).subs(w, psi)
# C applied to derivatives of g: derivatives of g(tau, w) at w = psi
Cg = lambda i, j: sp.diff(g(tau, w), tau, i, w, j).subs(w, psi) if (i or j) else g(tau, psi)
Cr = Cg(0, 1)
L0 = lambda F: sp.diff(F, tau)
pv, pt, ptt = sp.diff(psi, v), sp.diff(psi, tau), sp.diff(psi, tau, 2)
rhs = (-L0(2 * (pv - 1) * Cr) + (3 * pv / r - 3 / (psi - tau)) * Cr
       - mu(v) * (1 / r**2 - 1 / (psi - tau)**2) * Cg(2, 0)
       + (mu(psi) - mu(v)) / (psi - tau)**2 * Cg(2, 0)
       - (1 + mu(v) / r**2) * (2 * pt * Cg(1, 1) + pt**2 * Cg(0, 2) + ptt * Cr) - 2 * pt * Cg(0, 2))
d = sp.simplify(sp.expand(lhs.doit() - rhs.doit()))
print('commutator identity residual:', d)
ok = d == 0
# psi_tau with psi = v + 2 lam sigma0((v - v_s)/Delta(tau)), Delta' = -h'
lam = sp.symbols('lam', positive=True)
s0 = sp.Function('sigma0')
Dl = sp.Function('Delta')(tau)
hp = sp.Function('hP')
ps = v + 2 * lam * s0((v - vs) / Dl)
pst = sp.diff(ps, tau).subs(sp.diff(Dl, tau), -sp.diff(hp(tau), tau))
stated = 2 * lam * sp.Subs(sp.diff(s0(w), w), w, (v - vs) / Dl).doit() * (v - vs) * sp.diff(hp(tau), tau) / Dl**2
d2 = sp.simplify(pst - stated)
print('psi_tau residual:', d2)
ok &= d2 == 0
# 2(psi_v - 1) = 4 lam sigma_r
d3 = sp.simplify(2 * (sp.diff(ps, v) - 1) - 4 * lam * sp.Subs(sp.diff(s0(w), w), w, (v - vs) / Dl).doit() / Dl)
print('2(psi_v-1) - 4 lam sigma_r:', d3)
ok &= d3 == 0
# negative control: drop the last term (-2 psi_tau C d_r^2 g) -> must fail
d4 = sp.simplify(sp.expand(lhs.doit() - (rhs + 2 * pt * Cg(0, 2)).doit()))
print('control (last term dropped) residual nonzero:', d4 != 0)
ok &= d4 != 0
print('PASS' if ok else 'FAIL')
