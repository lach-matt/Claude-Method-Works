# Check of eq. iii-f2-1-1: the horizon matrix K = K_0 + K_C + K_Y on symmetric 2-tensors at r_h, in the coframe
# (dv, dr, e1, e2, e3) with g = 2 dv dr + sum e_a^2 at r_h.
import sympy as sp
from itertools import combinations_with_replacement
av, ar, cv, cr, gC, gUH, eC, rh, nu = sp.symbols('a_v a_r c_v c_r gamma_C gamma_UH e_C r_h nu')
g = sp.zeros(5); g[0, 1] = g[1, 0] = 1
for i in (2, 3, 4): g[i, i] = 1
gi = g.inv()
dv = sp.Matrix([1, 0, 0, 0, 0]); dr = sp.Matrix([0, 1, 0, 0, 0])
dv_vec = sp.Matrix([1, 0, 0, 0, 0])   # the vector d_v
dr_vec = sp.Matrix([0, 1, 0, 0, 0])   # the vector d_r
def sym(a, b): return (a*b.T + b*a.T)/2
def tr(h): return (gi*h).trace()
def G(h): return h - g*tr(h)/2
def ip(a, b): return (a.T*gi*b)[0, 0]
cC = av*dv + ar*dr
cUH_vec = gi*(cv*dv + cr*dr)
W = sp.diag(1, -1, 0, 0, 0)    # K_0 on 1-forms
def K(h):
    K0 = W*h + h*W               # Leibniz extension (W is diagonal, acting on covector slots)
    w = G(h)*dv_vec              # iota_{d_v} G h
    KC = -rh*gC*(2*sym(cC, w) - sp.Rational(2, 3)*(1 - eC)*g*ip(cC, w))
    KU = 2*rh*gUH*sym(dr, h*cUH_vec)
    return K0 + KC + KU
basis = []
for (i, j) in combinations_with_replacement(range(5), 2):
    E = sp.zeros(5); E[i, j] = 1; E[j, i] = 1; basis.append(((i, j), E))
def coords(h): return [h[i, j] for (i, j), _ in basis]
M = sp.Matrix([coords(K(E)) for _, E in basis]).T
cp = sp.factor(M.charpoly(nu).as_expr())
x = av*gC*rh; y = cv*gUH*rh
expected = nu**5*(nu - 1 + x)**3*(nu - 2 + 2*x)*(nu + (1 - eC)*x)*(nu - y)*(nu + 1 - y)**3*(nu + 2 - 2*y)
print(cp)
assert sp.expand(cp - expected) == 0
print('eq. iii-f2-1-1 confirmed')
