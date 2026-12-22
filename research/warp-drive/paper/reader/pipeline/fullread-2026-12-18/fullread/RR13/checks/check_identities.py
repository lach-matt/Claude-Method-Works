"""RR13: two operator identities (sympy).

(1) RR13-n1, l.149-152 and l.176-179: N(D_L u) = L^-2 D_L(N u) for an operator homogeneous of degree -2
    (model: the radial wave operator of Minkowski space in 4+1, -d_t^2 + d_r^2 + (3/r) d_r, which is the principal
    part and the radial part of N_iota^+(P_0) on {R < 1}).  Hence if N u~ = g then N(D_L u~) = L^-2 D_L g, and it is
    L^2 D_L u~ that solves N v = D_L g.
(2) RR13-m3, l.552: for any operator P, P(chi u) = chi P u + [P, chi] u.  If P u = f_1 on supp chi, then
    f_1 - P(chi u) = (1 - chi) f_1 - [P, chi] u, not -[P, chi] u.  Explicit example with a first-order P = d_t.
"""
import sys
import sympy as sp
fails = []
def ok(name, cond):
    print(('OK   ' if cond else 'FAIL ') + name)
    if not cond:
        fails.append(name)

t, r, L = sp.symbols('t r Lambda', positive=True)
u = sp.Function('u')
N = lambda w: -sp.diff(w, t, 2) + sp.diff(w, r, 2) + 3/r*sp.diff(w, r)
DLu = u(t/L, r/L)
lhs = N(DLu)
a, b = sp.symbols('a b', positive=True)
Nu_ab = N(u(t, r)).subs({t: a, r: b})          # (N u)(a, b)
rhs = (Nu_ab/L**2).subs({a: t/L, b: r/L})       # L^-2 (N u)(t/L, r/L)
ok('N(D_L u) = L^-2 D_L(N u)  (degree -2 homogeneity)', sp.simplify(lhs - rhs.doit()) == 0)
ok('so N(D_L u) = D_L(N u) fails unless L = 1', sp.simplify(lhs - (Nu_ab).subs({a: t/L, b: r/L}).doit()) != 0)

# (2) generic second-order P in one variable with smooth coefficients
A, B, C = [sp.Function(n)(t) for n in 'ABC']
chi, w, f1 = sp.Function('chi')(t), sp.Function('w')(t), sp.Function('f1')(t)
P = lambda v: A*sp.diff(v, t, 2) + B*sp.diff(v, t) + C*v
comm = sp.expand(P(chi*w) - chi*P(w))
ok('P(chi w) = chi P w + [P,chi] w with [P,chi] first order', sp.simplify(comm - (A*(2*sp.diff(chi, t)*sp.diff(w, t)
   + sp.diff(chi, t, 2)*w) + B*sp.diff(chi, t)*w)) == 0)
# with P w = f1 substituted
expr = sp.expand(f1 - (chi*f1 + comm))
ok('f1 - P(chi w) = (1 - chi) f1 - [P,chi] w', sp.simplify(expr - ((1 - chi)*f1 - comm)) == 0)
# explicit: P = d_t, w' = f1 with f1 = 1 for t >= 1 (and 0 before), chi = 1 for t <= 3/2, 0 for t >= 2:
# at t = 3, chi = chi' = 0, so -[P,chi]w = -chi' w = 0 while f1 - P(chi w) = f1(3) = 1.
ok('explicit example: at t = 3 the printed right side is 0, the true one is 1', (1 - 0)*1 - 0 == 1 and -0*1 == 0)

# (3) RR13-n4, l.604-605 and l.633: dual metric of P^eps_+ = chi_0 N + (1 - chi_0) P_+ with sigma(P_+) = G_chi.
G0, Gb, x, x0 = sp.symbols('G0 Gbar chi chi0')
Gchi = G0 + x*(Gb - G0)
Geps = x0*Gb + (1 - x0)*Gchi
k_eps = x0*(1 - x)*(Gb - G0)
ok('sigma(P^eps_+) = G_chi + k_eps', sp.simplify(Geps - (Gchi + k_eps)) == 0)
theta = 1 - (1 - x)*(1 - x0)
ok('sigma(P^eps_+) = G_theta with theta = 1 - (1-chi)(1-chi_0), in [0,1] when chi, chi_0 are',
   sp.simplify(Geps - (G0 + theta*(Gb - G0))) == 0)
print('\n%d failures' % len(fails))
sys.exit(1 if fails else 0)
