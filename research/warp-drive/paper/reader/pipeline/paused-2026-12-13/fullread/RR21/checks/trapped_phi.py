# Check of the map Phi in the proof of prop. iii-f-4-1: values on the monomials, triangularity for the grading
# W = 2 wt + s, and the scalars on the seven pieces.
import sympy as sp
from itertools import combinations_with_replacement
eC = sp.symbols('e_C')
# coframe e0..e4; metric in this coframe: g = -2 e0 e2 + e1^2 + e3^2 + e4^2
g = sp.zeros(5); g[0, 2] = g[2, 0] = -1
for i in (1, 3, 4): g[i, i] = 1
gi = g.inv()                         # g^{-1} on covectors, in the dual frame E_mu
def sym(a, b): return (a*b.T + b*a.T)/2
def tr(h): return (gi*h).trace()
def G(h): return h - g*tr(h)/2
E2 = sp.Matrix([0, 0, 1, 0, 0])     # the vector E_2 (components in the frame E_mu)
e = [sp.Matrix([1 if i == k else 0 for i in range(5)]) for k in range(5)]
assert g*E2 == -e[0]                # iota_{E_2} g = -e_0
def iota_(h): return -G(h)*E2       # iota h := -iota_{E_2} G h
def ip(a, b): return (a.T*gi*b)[0, 0]
def Phi(h):
    w = iota_(h)
    return 2*sym(e[2], w) - sp.Rational(2, 3)*(1 - eC)*g*ip(e[2], w)
wt = [0, 1, 2, 1, 1]
mons = {}
for (i, j) in combinations_with_replacement(range(5), 2):
    mons[(i, j)] = e[i]*e[j].T if i == j else sym(e[i], e[j])*2   # e_i e_j as symmetric product (e_i e_j = e_i (x)_s e_j)
for k in mons: mons[k] = mons[k] if k[0] == k[1] else mons[k]/2
# pieces in the basis: T, the five trace-free spatial monomials, and the rest
T = mons[(1, 1)] + mons[(3, 3)] + mons[(4, 4)]
assert sp.simplify(Phi(mons[(0, 0)])) == sp.zeros(5)
for k in [(0, 1), (0, 3), (0, 4), (0, 2)]:
    assert sp.simplify(Phi(mons[k])) == sp.zeros(5), k
assert sp.simplify(Phi(T) - (-(1 + 2*eC)*mons[(0, 2)] - (1 - eC)*T)) == sp.zeros(5)
tf = [mons[(1, 3)], mons[(1, 4)], mons[(3, 4)], mons[(1, 1)] - mons[(3, 3)], mons[(1, 1)] - mons[(4, 4)]]
for h in tf:
    assert sp.simplify(Phi(h)) == sp.zeros(5)
for k in [(1, 2), (2, 3), (2, 4)]:
    assert sp.simplify(Phi(mons[k]) + mons[k]) == sp.zeros(5), k
assert sp.simplify(Phi(mons[(2, 2)]) + 2*mons[(2, 2)]) == sp.zeros(5)
print('Phi on all monomials as stated: 0 on weights 0, 1, e0e2 and trace-free spatial; Phi(T) as stated;')
print('-1 on e1e2, e2e3, e2e4; -2 on e2^2')
