"""RR55 helpers: Ricci tensor of a metric given by sympy expressions, evaluated at a point.

ricci_at(g, X, pt): g a sympy Matrix of expressions in the coordinate symbols X, pt a dict of numbers.
The first and second partial derivatives of g are taken symbolically and evaluated at pt; the
Christoffel symbols and their first derivatives, and then Ric, are formed numerically (mpmath).
"""
import sympy as sp
import mpmath as mp

mp.mp.dps = 40


def ev(e, pt):
    return mp.mpf(sp.N(e.subs(pt), 50)) if e != 0 else mp.mpf(0)


def ricci_at(g, X, pt):
    n = len(X)
    G = mp.matrix(n, n)
    dG = [[[mp.mpf(0)] * n for _ in range(n)] for _ in range(n)]       # dG[k][i][j] = d_k g_ij
    ddG = [[[[mp.mpf(0)] * n for _ in range(n)] for _ in range(n)] for _ in range(n)]  # ddG[k][l][i][j]
    for i in range(n):
        for j in range(i, n):
            e = g[i, j]
            G[i, j] = G[j, i] = ev(e, pt)
            for k in range(n):
                ek = sp.diff(e, X[k])
                dG[k][i][j] = dG[k][j][i] = ev(ek, pt)
                for l in range(k, n):
                    ekl = sp.diff(ek, X[l])
                    val = ev(ekl, pt)
                    ddG[k][l][i][j] = ddG[k][l][j][i] = ddG[l][k][i][j] = ddG[l][k][j][i] = val
    Gi = G ** -1
    # d_k g^{ij} = - g^{ia} d_k g_ab g^{bj}
    dGi = [mp.matrix(n, n) for _ in range(n)]
    for k in range(n):
        Dk = mp.matrix(n, n)
        for i in range(n):
            for j in range(n):
                Dk[i, j] = dG[k][i][j]
        dGi[k] = -Gi * Dk * Gi
    # Gamma_{l,ij} lowered: (d_i g_lj + d_j g_li - d_l g_ij)/2
    def low(l, i, j):
        return (dG[i][l][j] + dG[j][l][i] - dG[l][i][j]) / 2

    def dlow(m, l, i, j):
        return (ddG[m][i][l][j] + ddG[m][j][l][i] - ddG[m][l][i][j]) / 2
    Gam = [[[sum(Gi[a, l] * low(l, i, j) for l in range(n)) for j in range(n)] for i in range(n)] for a in range(n)]
    dGam = [[[[sum(dGi[m][a, l] * low(l, i, j) + Gi[a, l] * dlow(m, l, i, j) for l in range(n))
               for j in range(n)] for i in range(n)] for a in range(n)] for m in range(n)]
    Ric = mp.matrix(n, n)
    for i in range(n):
        for j in range(n):
            s = mp.mpf(0)
            for a in range(n):
                s += dGam[a][a][i][j] - dGam[j][a][i][a]
                for b in range(n):
                    s += Gam[a][a][b] * Gam[b][i][j] - Gam[a][j][b] * Gam[b][i][a]
            Ric[i, j] = s
    return G, Gi, Gam, Ric


def contract(T, U, V):
    n = len(U)
    return sum(T[i, j] * U[i] * V[j] for i in range(n) for j in range(n))


def riemann_at(g, X, pt):
    """Returns (G, Gi, Gam, dGam-free Riemann R[a][b][c][d]) with
    R(X,Z)V = R[a][b][c][d] V^b X^c Z^d e_a, R(X,Z) = [nabla_X, nabla_Z] - nabla_[X,Z]."""
    n = len(X)
    G = mp.matrix(n, n)
    dG = [[[mp.mpf(0)] * n for _ in range(n)] for _ in range(n)]
    ddG = [[[[mp.mpf(0)] * n for _ in range(n)] for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(i, n):
            e = g[i, j]
            G[i, j] = G[j, i] = ev(e, pt)
            for k in range(n):
                ek = sp.diff(e, X[k])
                dG[k][i][j] = dG[k][j][i] = ev(ek, pt)
                for l in range(k, n):
                    val = ev(sp.diff(ek, X[l]), pt)
                    ddG[k][l][i][j] = ddG[k][l][j][i] = ddG[l][k][i][j] = ddG[l][k][j][i] = val
    Gi = G ** -1
    dGi = []
    for k in range(n):
        Dk = mp.matrix(n, n)
        for i in range(n):
            for j in range(n):
                Dk[i, j] = dG[k][i][j]
        dGi.append(-Gi * Dk * Gi)

    def low(l, i, j):
        return (dG[i][l][j] + dG[j][l][i] - dG[l][i][j]) / 2

    def dlow(m, l, i, j):
        return (ddG[m][i][l][j] + ddG[m][j][l][i] - ddG[m][l][i][j]) / 2
    Gam = [[[sum(Gi[a, l] * low(l, i, j) for l in range(n)) for j in range(n)] for i in range(n)] for a in range(n)]
    dGam = [[[[sum(dGi[m][a, l] * low(l, i, j) + Gi[a, l] * dlow(m, l, i, j) for l in range(n))
               for j in range(n)] for i in range(n)] for a in range(n)] for m in range(n)]
    Rm = [[[[dGam[c][a][d][b] - dGam[d][a][c][b]
             + sum(Gam[a][c][e] * Gam[e][d][b] - Gam[a][d][e] * Gam[e][c][b] for e in range(n))
             for d in range(n)] for c in range(n)] for b in range(n)] for a in range(n)]
    return G, Gi, Gam, Rm
