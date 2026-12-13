"""Check lem:warped-ricci, lem:conformal (m = 3) and prop:reduction of Chapter 2 symbolically.

Orbit metric g3 on (t, x, y): a non-diagonal Lorentzian metric with generic functions.
g5 = g3 + e^{2A} dphi1^2 + e^{2B} dphi2^2, A, B generic functions of (t, x, y).
"""
import sympy as sp

t, x, y, p1, p2 = sp.symbols('t x y p1 p2')
X3 = [t, x, y]
X5 = [t, x, y, p1, p2]
a = sp.Function('a')(t, x, y)
b = sp.Function('b')(t, x, y)
c = sp.Function('c')(t, x, y)
k = sp.Function('k')(t, x, y)   # off-diagonal t-x term
A = sp.Function('A')(t, x, y)
B = sp.Function('B')(t, x, y)

g3 = sp.Matrix([[-sp.exp(2*a), k, 0], [k, sp.exp(2*b), 0], [0, 0, sp.exp(2*c)]])


def christoffel(g, X):
    n = len(X)
    gi = sp.simplify(g.inv())
    G = [[[0]*n for _ in range(n)] for _ in range(n)]
    for r in range(n):
        for i in range(n):
            for j in range(i, n):
                s = 0
                for d in range(n):
                    s += gi[r, d]*(sp.diff(g[d, i], X[j]) + sp.diff(g[d, j], X[i]) - sp.diff(g[i, j], X[d]))
                G[r][i][j] = G[r][j][i] = s/2
    return gi, G


def ricci(g, X):
    n = len(X)
    gi, G = christoffel(g, X)
    R = sp.zeros(n, n)
    for i in range(n):
        for j in range(i, n):
            s = 0
            for m in range(n):
                s += sp.diff(G[m][i][j], X[m]) - sp.diff(G[m][i][m], X[j])
                for l in range(n):
                    s += G[m][m][l]*G[l][i][j] - G[m][j][l]*G[l][i][m]
            R[i, j] = R[j, i] = s
    return gi, G, R


def cov_hess(f, G, X):
    n = len(X)
    H = sp.zeros(n, n)
    for i in range(n):
        for j in range(n):
            H[i, j] = sp.diff(f, X[i], X[j]) - sum(G[l][i][j]*sp.diff(f, X[l]) for l in range(n))
    return H


def box(f, gi, G, X):
    H = cov_hess(f, G, X)
    return sum(gi[i, j]*H[i, j] for i in range(len(X)) for j in range(len(X)))


def ip(f1, f2, gi, X):
    return sum(gi[i, j]*sp.diff(f1, X[i])*sp.diff(f2, X[j]) for i in range(len(X)) for j in range(len(X)))


g5 = sp.zeros(5, 5)
g5[:3, :3] = g3
g5[3, 3] = sp.exp(2*A)
g5[4, 4] = sp.exp(2*B)

gi3, G3, Ric3 = ricci(g3, X3)
gi5, G5, Ric5 = ricci(g5, X5)

ok = True
# Lemma warped-ricci
H_A = cov_hess(A, G3, X3)
H_B = cov_hess(B, G3, X3)
for i in range(3):
    for j in range(3):
        rhs = Ric3[i, j] - H_A[i, j] - sp.diff(A, X3[i])*sp.diff(A, X3[j]) - H_B[i, j] - sp.diff(B, X3[i])*sp.diff(B, X3[j])
        d = sp.simplify(Ric5[i, j] - rhs)
        if d != 0:
            ok = False
            print('warped-ricci ab mismatch', i, j, d)
boxA = box(A, gi3, G3, X3)
boxB = box(B, gi3, G3, X3)
dA2 = ip(A, A, gi3, X3)
dB2 = ip(B, B, gi3, X3)
dAB = ip(A, B, gi3, X3)
r11 = -sp.exp(2*A)*(boxA + dA2 + dAB)
r22 = -sp.exp(2*B)*(boxB + dB2 + dAB)
d11 = sp.simplify(Ric5[3, 3] - r11)
d22 = sp.simplify(Ric5[4, 4] - r22)
print('R11 diff', d11, ' R22 diff', d22)
ok &= (d11 == 0 and d22 == 0)
mixed = [sp.simplify(Ric5[i, j]) for i in range(5) for j in range(5) if (i >= 3 or j >= 3) and i != j]
print('mixed components all zero:', all(m == 0 for m in mixed))
ok &= all(m == 0 for m in mixed)

# Lemma conformal with m = 3 and Proposition reduction
psi = A + B
om = (B - A)/2
h = sp.exp(2*psi)*g3
gih, Gh, Rich = ricci(h, X3)
H_psi = cov_hess(psi, G3, X3)
boxpsi = box(psi, gi3, G3, X3)
dpsi2 = ip(psi, psi, gi3, X3)
for i in range(3):
    for j in range(3):
        conf = Ric3[i, j] - H_psi[i, j] + sp.diff(psi, X3[i])*sp.diff(psi, X3[j]) - (boxpsi + dpsi2)*g3[i, j]
        d = sp.simplify(Rich[i, j] - conf)
        if d != 0:
            ok = False
            print('conformal mismatch', i, j, d)
# wave operator under conformal change
u = sp.Function('u')(t, x, y)
d = sp.simplify(box(u, gih, Gh, X3) - sp.exp(-2*psi)*(box(u, gi3, G3, X3) + ip(psi, u, gi3, X3)))
print('conformal wave operator diff', d)
ok &= d == 0
# reduction formulas
S = sp.exp(-2*A)*Ric5[3, 3] + sp.exp(-2*B)*Ric5[4, 4]
Dm = sp.exp(-2*A)*Ric5[3, 3] - sp.exp(-2*B)*Ric5[4, 4]
for i in range(3):
    for j in range(3):
        rhs = Ric5[i, j] + sp.Rational(3, 2)*sp.diff(psi, X3[i])*sp.diff(psi, X3[j]) + 2*sp.diff(om, X3[i])*sp.diff(om, X3[j]) + S*g3[i, j]
        d = sp.simplify(Rich[i, j] - rhs)
        if d != 0:
            ok = False
            print('reduction Ric[h] mismatch', i, j, d)
d1 = sp.simplify(sp.exp(2*psi)*box(psi, gih, Gh, X3) + S)
d2 = sp.simplify(sp.exp(2*psi)*box(om, gih, Gh, X3) - Dm/2)
print('reduction wave diffs', d1, d2)
ok &= (d1 == 0 and d2 == 0)
print('ALL OK' if ok else 'FAILURE')
