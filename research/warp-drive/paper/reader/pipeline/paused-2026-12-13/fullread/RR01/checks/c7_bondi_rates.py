"""Check lem:bondi-rates of Chapter 2: for the Bondi-type metric eq:bondi-type with general beta, W, U, P1, P2 of
(v, r, vartheta), the part of Ric(g) quadratic in the rates d_v P1, d_v P2 is -delta^v_a delta^v_b tr(S^2),
tr(S^2) = 2(a1^2 + a1 a2 + a2^2), and Ric has no part of degree 3 or more in the rates.
Also checks the inverse metric eq:bondi-inverse."""
import sympy as sp

v, r, th, f1, f2 = sp.symbols('v r vartheta phi1 phi2', positive=True)
X = [v, r, th, f1, f2]
n = 5
be, Wf, U, P1, P2 = [sp.Function(nm)(v, r, th) for nm in ('beta', 'W', 'U', 'P1', 'P2')]
c, s = sp.cos(th), sp.sin(th)
gP = sp.diag(sp.exp(-2*(P1 + P2)), c**2*sp.exp(2*P1), s**2*sp.exp(2*P2))
# xi^k_a : rows k = (theta, phi1, phi2), columns a = (v, r, theta, phi1, phi2)
xi = sp.Matrix([[-U, 0, 1, 0, 0], [0, 0, 0, 1, 0], [0, 0, 0, 0, 1]])
g = sp.zeros(n, n)
g[0, 0] = -sp.exp(2*be)*Wf
g[0, 1] = g[1, 0] = sp.exp(2*be)
g += r**2*xi.T*gP*xi
# inverse as stated in Step 1
ev = sp.Matrix([1, 0, U, 0, 0])
er = sp.Matrix([0, 1, 0, 0, 0])
ek = [sp.Matrix([0, 0, 1, 0, 0]), sp.Matrix([0, 0, 0, 1, 0]), sp.Matrix([0, 0, 0, 0, 1])]
gi = sp.exp(-2*be)*(ev*er.T + er*ev.T) + sp.exp(-2*be)*Wf*er*er.T
gPi = gP.inv()
for k in range(3):
    for l in range(3):
        gi += r**-2*gPi[k, l]*ek[k]*ek[l].T
print('g * g^-1 = I:', sp.simplify(g*gi - sp.eye(n)) == sp.zeros(n, n), flush=True)

dg = [[[sp.diff(g[i, j], X[a]) for a in range(n)] for j in range(n)] for i in range(n)]
Gam = [[[0]*n for _ in range(n)] for _ in range(n)]
for cc in range(n):
    for a in range(n):
        for b in range(a, n):
            e = sum(gi[cc, d]*(dg[b][d][a] + dg[a][d][b] - dg[a][b][d]) for d in range(n))/2
            Gam[cc][a][b] = Gam[cc][b][a] = sp.expand(e)
print('Christoffels done', flush=True)
a1, a2 = sp.symbols('a1 a2')
rep = {sp.Derivative(P1, v): a1, sp.Derivative(P2, v): a2}
ok = True
for a in range(n):
    for b in range(a, n):
        R = 0
        for cc in range(n):
            R += sp.diff(Gam[cc][a][b], X[cc]) - sp.diff(Gam[cc][a][cc], X[b])
            for d in range(n):
                R += Gam[cc][cc][d]*Gam[d][a][b] - Gam[cc][b][d]*Gam[d][a][cc]
        R = sp.expand(R).xreplace(rep)
        H = sp.Matrix([[sp.simplify(sp.diff(R, x, y)) for y in (a1, a2)] for x in (a1, a2)])
        third = [sp.simplify(sp.diff(R, x, y, w)) for x in (a1, a2) for y in (a1, a2) for w in (a1, a2)]
        want = -sp.Matrix([[4, 2], [2, 4]]) if (a, b) == (0, 0) else sp.zeros(2, 2)
        good = (H == want) and all(t == 0 for t in third)
        print((a, b), 'Hessian in the rates:', list(H), 'cubic parts zero:', all(t == 0 for t in third), flush=True)
        ok &= good
print('ALL OK' if ok else 'FAILURE')
