"""Check lem:leading-coefficient and lem:stage-zero (b) of Chapter 4 by a direct two-scale computation.

The metric is g = g0 + lam W(X, T) with T the phase, and every coordinate derivative is the two-scale one,
d^v_a = d_a + lam^{-1} (d_a v) d_T. Ric(g) is computed from the Christoffel symbols of g, the gauge field
D = g^{ab}(Gamma[g] - Gamma[g0]) and S = (1/2)(g D-hat D + ...) with the connection of g0, all as Laurent series in lam
truncated where they can no longer reach order lam^0. Coordinates (v, r, z, p1, p2) with z = cos 2 vartheta, so that the
round metric is rational: d vartheta^2 = dz^2/(4(1 - z^2)), c^2 = (1 + z)/2, s^2 = (1 - z)/2. The wave is taken in the
form of the text with general angular functions: y_i = r^{-3/2} Y_i(v, z, T), W = W_TT + chi dv dv, chi(v, r, z, T)
general. The claim: R^(-1) = 0 and R^(0) = (3 mu'/(2 r^3) - 2 r^{-3}(Y1'^2 + Y1' Y2' + Y2'^2) - (d_r + 3/(2r)) d_T chi) dv dv.
"""
import sympy as sp

v, r, z, p1, p2, T, lam = sp.symbols('v r z p1 p2 T lambda', positive=True)
X = [v, r, z, p1, p2]
n = 5
mu = sp.Function('mu')(v)
Y1 = sp.Function('Y1')(v, z, T)
Y2 = sp.Function('Y2')(v, z, T)
chi = sp.Function('chi')(v, r, z, T)
c2, s2 = (1 + z)/2, (1 - z)/2

g0 = sp.zeros(n, n)
g0[0, 0] = -(1 - mu/r**2)
g0[0, 1] = g0[1, 0] = 1
g0[2, 2] = r**2/(4*(1 - z**2))
g0[3, 3] = r**2*c2
g0[4, 4] = r**2*s2
g0i = sp.simplify(g0.inv())

y1, y2 = r**sp.Rational(-3, 2)*Y1, r**sp.Rational(-3, 2)*Y2
W = sp.zeros(n, n)
W[2, 2] = -2*r**2*(y1 + y2)/(4*(1 - z**2))
W[3, 3] = 2*r**2*c2*y1
W[4, 4] = 2*r**2*s2*y2
W[0, 0] = chi

# Laurent series in lam: dict power -> expression; keep powers <= KEEP[name]


def add(*ss):
    out = {}
    for s in ss:
        for k, e in s.items():
            out[k] = out.get(k, 0) + e
    return out


def mul(a, b, top):
    out = {}
    for i, x in a.items():
        for j, y in b.items():
            if i + j <= top and x != 0 and y != 0:
                out[i + j] = out.get(i + j, 0) + x*y
    return out


def scal(c, s):
    return {k: c*e for k, e in s.items()}


def dv(s, a):
    """two-scale derivative d^v_a of a series"""
    out = {}
    for k, e in s.items():
        out[k] = out.get(k, 0) + sp.diff(e, X[a])
        if a == 0:
            out[k - 1] = out.get(k - 1, 0) + sp.diff(e, T)
    return out


def simp(s):
    return {k: sp.simplify(e) for k, e in s.items() if sp.simplify(e) != 0}


g = [[{0: g0[i, j], 1: W[i, j]} for j in range(n)] for i in range(n)]
Wsharp = g0i*W*g0i
gi = [[{0: g0i[i, j], 1: -Wsharp[i, j]} for j in range(n)] for i in range(n)]

# Christoffel symbols of g, to order lam^1
dg = [[[dv(g[i][j], a) for a in range(n)] for j in range(n)] for i in range(n)]   # dg[i][j][a] = d_a g_ij
Gam = [[[None]*n for _ in range(n)] for _ in range(n)]
for cc in range(n):
    for a in range(n):
        for b in range(a, n):
            acc = {}
            for d in range(n):
                t = add(dg[b][d][a], dg[a][d][b], scal(-1, dg[a][b][d]))
                acc = add(acc, mul(gi[cc][d], t, 1))
            Gam[cc][a][b] = Gam[cc][b][a] = simp(scal(sp.Rational(1, 2), acc))
print('Christoffels done', flush=True)
# Christoffel symbols of g0
Gam0 = [[[sp.simplify(sum(g0i[cc, d]*(sp.diff(g0[b, d], X[a]) + sp.diff(g0[a, d], X[b]) - sp.diff(g0[a, b], X[d]))
                          for d in range(n))/2) for b in range(n)] for a in range(n)] for cc in range(n)]

# Ricci of g to order lam^0
Ric = [[None]*n for _ in range(n)]
for a in range(n):
    for b in range(a, n):
        acc = {}
        for cc in range(n):
            acc = add(acc, dv(Gam[cc][a][b], cc), scal(-1, dv(Gam[cc][a][cc], b)))
            for d in range(n):
                acc = add(acc, mul(Gam[cc][cc][d], Gam[d][a][b], 0), scal(-1, mul(Gam[cc][b][d], Gam[d][a][cc], 0)))
        acc = {k: e for k, e in acc.items() if k <= 0}
        Ric[a][b] = Ric[b][a] = simp(acc)
print('Ricci done', flush=True)

# gauge field to order lam^1
Dg = []
for rho in range(n):
    acc = {}
    for a in range(n):
        for b in range(n):
            diffG = add(Gam[rho][a][b], {0: -Gam0[rho][a][b]})
            acc = add(acc, mul(gi[a][b], diffG, 1))
    Dg.append(simp(acc))
print('D order 0 vanishes:', all(sp.simplify(Dg[rho].get(0, 0)) == 0 for rho in range(n)), flush=True)
# nabla-hat^v_n D^rho
nD = [[add(dv(Dg[rho], m), *[scal(Gam0[rho][m][s_], Dg[s_]) for s_ in range(n)]) for m in range(n)]
      for rho in range(n)]
ok = True
for a in range(n):
    for b in range(a, n):
        S = {}
        for rho in range(n):
            S = add(S, mul(g[a][rho], nD[rho][b], 0), mul(g[b][rho], nD[rho][a], 0))
        S = scal(sp.Rational(1, 2), S)
        RH = add(Ric[a][b], scal(-1, S))
        m1 = sp.simplify(RH.get(-1, 0))
        r0 = sp.simplify(RH.get(0, 0))
        if a == 0 and b == 0:
            dY1, dY2 = sp.diff(Y1, T), sp.diff(Y2, T)
            exp = (3*sp.diff(mu, v)/(2*r**3) - 2*r**-3*(dY1**2 + dY1*dY2 + dY2**2)
                   - (sp.diff(chi, r, T) + 3/(2*r)*sp.diff(chi, T)))
        else:
            exp = 0
        d0 = sp.simplify(r0 - exp)
        print((a, b), 'R^(-1):', m1, ' R^(0) - claim:', d0, flush=True)
        ok &= (m1 == 0 and d0 == 0)
print('ALL OK' if ok else 'FAILURE')
