"""GN4-3 sanity check (scratch, not for the edition).

Metric of eq:loc-double-null (chapter 83):
  g = -2 Om^2 (du dv + dv du) + gam (dth - b du)^2 + e^{2A} dp1^2 + e^{2B} dp2^2,
all functions of (u, v, th).  Adapted null dusts T = qin dv^2 + qout du^2 have
T_uv = T_uth = T_thth = T_pp = 0, so on C_out = {u = 0} the 'evolution' equations
Ric_uv, Ric_uth, Ric_thth, Ric_p1p1, Ric_p2p2 are source-free.

Question: restricted to u = 0, are these equations free of second transverse
derivatives d_u^2 f and LINEAR in the first transverse jets d_u f (and their
tangential derivatives)?  If yes, the first jets solve a linear ODE system along
the generators (v-direction), hence exist on the whole of C_out (no Riccati
blow-up as in Luk 2012, section 7.2).
"""
import sympy as sp

u, v, th, p1, p2 = sp.symbols('u v th p1 p2')
X = [u, v, th, p1, p2]
names = ['Om', 'gam', 'b', 'A', 'B']
F = {n: sp.Function(n)(u, v, th) for n in names}
Om, gam, b, A, B = (F[n] for n in names)

g = sp.zeros(5, 5)
g[0, 1] = g[1, 0] = -2 * Om**2
g[0, 0] = gam * b**2
g[0, 2] = g[2, 0] = -gam * b
g[2, 2] = gam
g[3, 3] = sp.exp(2 * A)
g[4, 4] = sp.exp(2 * B)
gi = sp.simplify(g.inv())

Gam = [[[sp.simplify(sum(gi[a, d] * (sp.diff(g[d, bb], X[c]) + sp.diff(g[d, c], X[bb])
                                     - sp.diff(g[bb, c], X[d])) for d in range(5)) / 2)
          for c in range(5)] for bb in range(5)] for a in range(5)]


def ric(i, j):
    r = 0
    for a in range(5):
        r += sp.diff(Gam[a][i][j], X[a]) - sp.diff(Gam[a][i][a], X[j])
        for d in range(5):
            r += Gam[a][a][d] * Gam[d][i][j] - Gam[a][j][d] * Gam[d][i][a]
    return sp.expand(r)


# jets on u = 0: f -> f0 + u f1 + u^2 f2 / 2
J0 = {n: sp.Function(n + '0')(v, th) for n in names}
J1 = {n: sp.Function(n + '1')(v, th) for n in names}
J2 = {n: sp.Function(n + '2')(v, th) for n in names}
eps = sp.Symbol('eps')
eta = sp.Symbol('eta')
taylor = {F[n]: J0[n] + eps * u * J1[n] + eta * u**2 * J2[n] / 2 for n in names}


pairs = {'uv': (0, 1), 'uth': (0, 2), 'thth': (2, 2), 'p1p1': (3, 3), 'p2p2': (4, 4),
         'vv': (1, 1), 'vth': (1, 2), 'uu': (0, 0)}
for key, (i, j) in pairs.items():
    R = ric(i, j)
    R0 = sp.expand(R.subs(taylor).doit().subs(u, 0))
    Rm = R0
    P = sp.Poly(Rm, eps, eta)
    degs = sorted(set(P.monoms()))
    print(f'{key:5s} monomials in (first jet, second jet): {degs}')
