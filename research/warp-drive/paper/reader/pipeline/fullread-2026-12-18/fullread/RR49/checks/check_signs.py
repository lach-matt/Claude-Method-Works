"""RR49 sign checks for the findings on lines 3402, 3416, 3511, 3513, 3629 of 83-localised-data.md.

(a) For a function u and P := -g^{-1} du (so p := -du, P = g^{-1} p, the convention p_A = -du_A):
      grad^2 u (P, .) = -1/2 d( g^{-1}(du, du) )        [the text prints +1/2]
      nabla_P p      = +1/2 d( g^{-1}(p, p) )           [as printed at line 4467, correct]
    exact check for a random polynomial metric (3 dimensions, Lorentzian at the point) and a
    random polynomial u, at a rational point.
(b) If H := grad^2 u has H(P, .) = 0, P null, and TS is a screen ({P, Lbar}^perp with Lbar null,
    g(P, Lbar) = -1), then box u = tr_g H = tr_TS H.  With p = -du and e_i an orthonormal frame of TS,
    theta_S := -sum p(nabla_{e_i} e_i) = -tr_TS H = box(-u).  The printed middle term
    -tr_TS grad^2(-u) equals +tr_TS H = -box(-u): it has the wrong sign (whenever box u != 0).
    Checked with exact random data in 4 dimensions.
(c) In the double-null form, g^{uu} = g^{ua} = 0, so for p_A = -du_A,
      P_A^u = g^{u mu} (p_A)_mu = -g^{uv} d_v u_A        [the text prints g^(uv) d_v U_A].
(d) On N_o, dv(d_v) = 1 (the text prints dv(d_v) = 0 while using the value 1).
Run: python3 check_signs.py
"""
import random
import sympy as sp

random.seed(49)
R = lambda: sp.Rational(random.randint(-6, 6), random.randint(1, 4))

# (a)
X = sp.symbols('t x z')
pt = {X[0]: sp.Rational(1, 3), X[1]: sp.Rational(-1, 2), X[2]: sp.Rational(1, 5)}


def rpoly():
    return R() + sum(R() * X[i] for i in range(3)) + sum(R() * X[i] * X[j] for i in range(3) for j in range(i, 3))


g = sp.Matrix([[-2 + rpoly() / 20, rpoly() / 20, rpoly() / 20],
               [0, 1 + rpoly() / 20, rpoly() / 20],
               [0, 0, 1 + rpoly() / 20]])
g = sp.Matrix(3, 3, lambda i, j: g[min(i, j), max(i, j)])
gi = g.inv()
u = rpoly() + X[0] ** 3 * R()
du = sp.Matrix([sp.diff(u, a) for a in X])
Gam = [[[sum(gi[l, r] * (sp.diff(g[r, m], X[k]) + sp.diff(g[r, k], X[m]) - sp.diff(g[m, k], X[r]))
             for r in range(3)) / 2 for k in range(3)] for m in range(3)] for l in range(3)]
hess = sp.Matrix(3, 3, lambda m, k: sp.diff(u, X[m], X[k]) - sum(Gam[l][m][k] * du[l] for l in range(3)))
P = -gi * du
norm2 = (du.T * gi * du)[0]
lhs = [sum(P[m] * hess[m, k] for m in range(3)) for k in range(3)]
rhs = [-sp.diff(norm2, X[k]) / 2 for k in range(3)]
for k in range(3):
    assert sp.simplify((lhs[k] - rhs[k]).subs(pt)) == 0
    assert sp.simplify((lhs[k] + rhs[k]).subs(pt)) != 0  # the printed +1/2 sign fails
p = -du
nabPp = [sum(P[m] * (sp.diff(p[k], X[m]) - sum(Gam[l][m][k] * p[l] for l in range(3))) for m in range(3))
         for k in range(3)]
for k in range(3):
    assert sp.simplify((nabPp[k] - sp.diff((p.T * gi * p)[0], X[k]) / 2).subs(pt)) == 0
print('(a) grad^2 u(P,.) = -1/2 d g^-1(du,du) for P = -g^-1 du; nabla_P p = +1/2 d g^-1(p,p): OK')

# (b) Minkowski-type frame at a point, exact: g = diag(-1,1,1,1) in an orthonormal basis.
eta = sp.diag(-1, 1, 1, 1)
# null P and Lbar with eta(P, Lbar) = -1, screen spanned by e2, e3 after a random boost/rotation
Pn = sp.Matrix([1, 1, 0, 0]) / sp.sqrt(2)
Lb = sp.Matrix([1, -1, 0, 0]) / sp.sqrt(2)
assert (Pn.T * eta * Lb)[0] == -1 and (Pn.T * eta * Pn)[0] == 0
# random symmetric H with H(P, .) = 0: H = Q^T M Q where Q kills P
M = sp.Matrix(4, 4, lambda i, j: 0)
for i in range(4):
    for j in range(i, 4):
        M[i, j] = M[j, i] = R()
# projector-like map killing P: v -> v + eta(v, Lbar) P ... we want H(P, w) = 0 for all w
# take H := A^T M A with A v := v + (eta(v, Lb)) P  ->  A P = P + eta(P,Lb) P = 0
A = sp.eye(4) + Pn * (Lb.T * eta)
assert A * Pn == sp.zeros(4, 1)
H = A.T * M * A
assert H * Pn == sp.zeros(4, 1)
trg = (eta.inv() * H).trace()
e2, e3 = sp.Matrix([0, 0, 1, 0]), sp.Matrix([0, 0, 0, 1])
trTS = (e2.T * H * e2)[0] + (e3.T * H * e3)[0]
assert sp.simplify(trg - trTS) == 0
theta_S = -trTS   # = -sum p(nabla_e e) with p = -du: -p(nabla_e e) = du(nabla_e e) = -H(e, e)
box_minus_u = -trg
printed_middle = -(-trTS)   # -tr_TS grad^2(-u)
assert sp.simplify(theta_S - box_minus_u) == 0
assert trTS != 0 and sp.simplify(printed_middle - box_minus_u) != 0
print('(b) theta_S = -tr_TS grad^2 u = box(-u); the printed -tr_TS grad^2(-u) has the opposite sign: OK')

# (c)
guv, gva, dvu, dau = sp.symbols('guv gva dvu dau')
# inverse metric components (u, v, a): g^uu = g^ua = 0
ginv = sp.Matrix([[0, guv, 0], [guv, 0, gva], [0, gva, 1]])
pA = -sp.Matrix([0, dvu, dau])  # on N_o: du_A = d_v U_A dv + d_a U_A dth^a (d_u u_A not needed for P^u)
pA = -sp.Matrix([sp.Symbol('duu'), dvu, dau])
PA = ginv * pA
assert sp.simplify(PA[0] + guv * dvu) == 0
print('(c) P_A^u = -g^(uv) d_v u_A: OK')
# (d) trivially dv(d_v) = 1; Ric(d_v,d_v) - q_in dv(d_v)^2 is what eq:loc-axis-cone uses.
print('(d) dv(d_v) = 1 (coordinate identity)')
print('ALL OK')
