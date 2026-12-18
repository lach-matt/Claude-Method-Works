"""RR04 check 2 (sympy, exact): the scattering Hamilton field over dX (ch. 11, Lemma 4-4 (c), eq. 4-4, 4-5,
Lemma 4-5, eq. 4-11) on a model with one boundary-defining variable x = rho and two tangential variables y
(flat; the S^3 part of eq. 4-4 is the canonical (y, mu) part, which acts trivially on functions of (rho, xi, |eta|^2)
when p depends on eta only through |eta|^2).

1. For a generic p(x, y, tau, mu) with covector tau dx/x^2 + mu.dy/x, the field H_p of [Mel94 (5.22)] in canonical
   coordinates (x, y, xi', eta') equals the displayed formula of the proof of Lemma 4-4 (c).
2. Dividing by x and setting x = 0 with tau = -xi, mu = eta gives eq. 4-4.
3. eq. 4-5:  rho^-1 H rho = -2(s0 + xi), H g = 0;  H q = 4 s0 |eta|^2 for q = (xi + 2 s0)^2 + |eta|^2.
4. Lemma 4-5: eps0 H xi = -2 eps0 xi (xi + 2 s0) on the characteristic set; eps0 rho^-1 H rho = +2|s0| at R_in,
   -2|s0| at R_out.
5. eq. 4-11 for g~ = 2 xi + k (xi^2 + |eta|^2): rho^-1 H~ rho = -2(1 + k xi), H~(xi^2+|eta|^2) = -4|eta|^2, H~ g~ = 0.
6. Lemma 7-1: on the characteristic set xi^2 + |eta|^2 = -2 s0 xi <= 4 s0^2.
"""
import sympy as sp

x, y1, y2, xp, e1, e2 = sp.symbols('x y1 y2 xip etap1 etap2', real=True)
tau, mu1, mu2 = sp.symbols('tau mu1 mu2', real=True)
# a generic polynomial of total degree <= 3 in (x, y1, y2, tau, mu1, mu2), symbolic coefficients
from itertools import combinations_with_replacement
V6 = (x, y1, y2, tau, mu1, mu2)
monos = [sp.Integer(1)]
for d in (1, 2, 3):
    for c in combinations_with_replacement(V6, d):
        monos.append(sp.Mul(*c))
coef = sp.symbols('c0:%d' % len(monos))
P = sum(ci*m for ci, m in zip(coef, monos))
pc = P.subs({tau: x**2*xp, mu1: x*e1, mu2: x*e2}, simultaneous=True)
def Hcanon(f):
    return (sp.diff(pc, xp)*sp.diff(f, x) - sp.diff(pc, x)*sp.diff(f, xp)
            + sp.diff(pc, e1)*sp.diff(f, y1) - sp.diff(pc, y1)*sp.diff(f, e1)
            + sp.diff(pc, e2)*sp.diff(f, y2) - sp.diff(pc, y2)*sp.diff(f, e2))
Pt, Px = sp.diff(P, tau), sp.diff(P, x)
Pm = [sp.diff(P, mu1), sp.diff(P, mu2)]
Py = [sp.diff(P, y1), sp.diff(P, y2)]
mus = [mu1, mu2]
claimed = {
    'x': Pt*x**2,
    'y1': Pm[0]*x, 'y2': Pm[1]*x,
    'tau': -(x**2*Px + x*(mus[0]*Pm[0] + mus[1]*Pm[1])),
    'mu1': -(x*Py[0] - x*Pt*mus[0]), 'mu2': -(x*Py[1] - x*Pt*mus[1]),
}
back = {tau: x**2*xp, mu1: x*e1, mu2: x*e2}
coords_canon = {'x': x, 'y1': y1, 'y2': y2, 'tau': x**2*xp, 'mu1': x*e1, 'mu2': x*e2}
for name, fcanon in coords_canon.items():
    lhs = sp.expand(Hcanon(fcanon))
    rhs = sp.expand(claimed[name].subs(back, simultaneous=True))
    assert sp.expand(lhs - rhs) == 0, name
print('OK 1: H_p in (x, y, tau, mu) coordinates is the displayed formula of the proof of Lemma 4-4 (c)')

# --- 2. eq. 4-4 at the face: V_p = H_p / x at x = 0, tau = -xi, mu = eta ---
rho, xi, s0, k = sp.symbols('rho xi sigma0 kappa', real=True)
eta1, eta2 = sp.symbols('eta1 eta2', real=True)
def Vp(p, f):
    """eq. 4-4 for p(xi, eta) (no y dependence), flat tangential part, acting on f(rho, xi, eta)."""
    eta_d_eta = lambda h: eta1*sp.diff(h, eta1) + eta2*sp.diff(h, eta2)
    ham_y = 0   # f and p independent of y; the canonical (y, eta) part P_eta d_y - P_y d_eta vanishes on such f
    return (-sp.diff(p, xi)*(rho*sp.diff(f, rho) + eta_d_eta(f)) + eta_d_eta(p)*sp.diff(f, xi) + ham_y)
# compare with H_p/x from step 1 for p = P(tau, mu) independent of x, y, at x = 0, on f(x, tau, mu)
Q = sp.Function('Q')
pt = Q(tau, mu1, mu2)
ff = sp.Function('F')(x, tau, mu1, mu2)
Hf = (sp.diff(pt, tau)*x**2*sp.diff(ff, x) + 0
      - (x*(mu1*sp.diff(pt, mu1) + mu2*sp.diff(pt, mu2)))*sp.diff(ff, tau)
      - (-x*sp.diff(pt, tau)*mu1)*sp.diff(ff, mu1) - (-x*sp.diff(pt, tau)*mu2)*sp.diff(ff, mu2))
Vf = sp.simplify(Hf/x)
# now substitute tau = -xi: d/dtau = -d/dxi
xi_, m1_, m2_ = sp.symbols('xi_ m1_ m2_', real=True)
pq = Q(-xi_, m1_, m2_)
fq = sp.Function('F')(x, -xi_, m1_, m2_)
eta_d = lambda h: m1_*sp.diff(h, m1_) + m2_*sp.diff(h, m2_)
V44 = -sp.diff(pq, xi_)*(x*sp.diff(fq, x) + eta_d(fq)) + eta_d(pq)*sp.diff(fq, xi_)
V_from_H = Vf.subs({tau: -xi_, mu1: m1_, mu2: m2_})
assert sp.simplify((V44 - V_from_H).doit()) == 0
print('OK 2: dividing by rho and setting tau = -xi, mu = eta gives eq. 4-4 (rho d_rho kept, eta.d_eta, d_xi terms)')

# --- 3. eq. 4-5 ---
e2s = eta1**2 + eta2**2
g = 2*s0*xi + xi**2 + e2s
assert sp.simplify(Vp(g, rho)/rho - (-2*(s0 + xi))) == 0
assert sp.simplify(Vp(g, g)) == 0
q = (xi + 2*s0)**2 + e2s
assert sp.expand(Vp(g, q) - 4*s0*e2s) == 0
print('OK 3: rho^-1 H rho = -2(s0 + xi), H g = 0, H q = 4 s0 |eta|^2 (eq. 4-5 and the R_in computation)')

# --- 4. Lemma 4-5 ---
for eps0 in (1, -1):
    s = sp.symbols('s', positive=True)
    sv = eps0*s
    Hxi = Vp(g, xi).subs(s0, sv)
    on_char = sp.expand(Hxi.subs(eta1**2, -xi*(xi + 2*sv) - eta2**2))
    assert sp.simplify(eps0*on_char - (-2*eps0*xi*(xi + 2*sv))) == 0
    r_in = (eps0*Vp(g, rho)/rho).subs(s0, sv).subs(xi, -2*sv)
    r_out = (eps0*Vp(g, rho)/rho).subs(s0, sv).subs(xi, 0)
    assert sp.simplify(r_in - 2*s) == 0 and sp.simplify(r_out + 2*s) == 0
print('OK 4: logistic equation, eps0 rho^-1 H rho = 2|s0| at R_in and -2|s0| at R_out')

# --- 5. eq. 4-11 ---
gt = 2*xi + k*(xi**2 + e2s)
assert sp.simplify(Vp(gt, rho)/rho - (-2*(1 + k*xi))) == 0
assert sp.expand(Vp(gt, xi**2 + e2s) + 4*e2s) == 0
assert sp.simplify(Vp(gt, gt)) == 0
print('OK 5: eq. 4-11: rho^-1 H~ rho = -2(1 + k xi), H~(xi^2 + |eta|^2) = -4|eta|^2, H~ g~ = 0')

# --- 6. Lemma 7-1 bound on the characteristic set ---
s = sp.symbols('s', positive=True)
for sv in (s, -s):
    # on Sigma: |eta|^2 = -xi(xi + 2 sv) >= 0 forces xi between -2 sv and 0; xi^2 + |eta|^2 = -2 sv xi
    expr = -2*sv*xi
    # maximum over the closed interval between -2 sv and 0 is at xi = -2 sv
    assert sp.simplify(expr.subs(xi, -2*sv) - 4*s**2) == 0 and sp.simplify(expr.subs(xi, 0)) == 0
print('OK 6: on the characteristic set xi^2 + |eta|^2 = -2 s0 xi <= 4 s0^2')
