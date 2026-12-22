#!/usr/bin/env python3
"""RR34 check 5 (sympy, exact): the spatial Ricci components of -ds^2 + h_s used in the proof of
lem:interior-one-spacetime (62-interior.md, lines 284-290):

    R_ij = 1/2 d_s^2 h_ij + Ric(h_s)_ij + 1/4 (h^kl d_s h_kl) d_s h_ij - 1/2 h^kl d_s h_ik d_s h_jl,

the convention R_ab = d_c Gamma^c_ab - d_b Gamma^c_ac + Gamma^c_cd Gamma^d_ab - Gamma^c_bd Gamma^d_ac.
Checked with a generic symmetric 2x2 h(s, x, y) (spacetime dimension 3); the formula is dimension independent.
Also the stated Christoffel symbols: Gamma^s_ij = 1/2 d_s h_ij, Gamma^i_sj = 1/2 h^ik d_s h_kj.
"""
import sympy as sp

s, x, y = sp.symbols('s x y', real=True)
X = [s, x, y]
a = sp.Function('a')(s, x, y)
b = sp.Function('b')(s, x, y)
c = sp.Function('c')(s, x, y)
h = sp.Matrix([[a, b], [b, c]])
g = sp.zeros(3, 3)
g[0, 0] = -1
for i in range(2):
    for j in range(2):
        g[i + 1, j + 1] = h[i, j]
gi = g.inv()


def christoffel(g, gi, X):
    n = len(X)
    return [[[sp.simplify(sum(gi[l, m] * (sp.diff(g[m, i], X[j]) + sp.diff(g[m, j], X[i]) - sp.diff(g[i, j], X[m]))
                              for m in range(n)) / 2) for j in range(n)] for i in range(n)] for l in range(n)]


def ricci(Gam, X):
    n = len(X)
    Ric = sp.zeros(n, n)
    for i in range(n):
        for j in range(n):
            Ric[i, j] = sum(sp.diff(Gam[cc][i][j], X[cc]) for cc in range(n)) \
                - sum(sp.diff(Gam[cc][i][cc], X[j]) for cc in range(n)) \
                + sum(Gam[cc][cc][d] * Gam[d][i][j] for cc in range(n) for d in range(n)) \
                - sum(Gam[cc][j][d] * Gam[d][i][cc] for cc in range(n) for d in range(n))
    return Ric


Gam = christoffel(g, gi, X)
hi = h.inv()
hs = h.diff(s)
for i in range(2):
    for j in range(2):
        assert sp.simplify(Gam[0][i + 1][j + 1] - hs[i, j] / 2) == 0
        assert sp.simplify(Gam[i + 1][0][j + 1] - (hi * hs)[i, j] / 2) == 0
Ric = ricci(Gam, X)
# Ricci of h_s alone (2-dimensional, coordinates x, y at fixed s)
Gh = christoffel(h, hi, [x, y])
Rich = ricci(Gh, [x, y])
trK = sum(hi[k, l] * hs[k, l] for k in range(2) for l in range(2))
for i in range(2):
    for j in range(2):
        formula = sp.diff(h[i, j], s, 2) / 2 + Rich[i, j] + trK * hs[i, j] / 4 - (hs * hi * hs)[i, j] / 2
        assert sp.simplify(Ric[i + 1, j + 1] - formula) == 0, (i, j)
print("R_ij of -ds^2 + h_s: formula verified; Christoffel symbols verified")
print("ALL OK")
