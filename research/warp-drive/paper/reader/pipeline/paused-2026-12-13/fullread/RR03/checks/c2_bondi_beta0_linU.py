# Check of eq:bondi-gamma-0, eq:bondi-ric-0 (beta = U = 0, exact) and of
# eq:bondi-gamma-u, eq:bondi-ric-u (parts linear in U at the flat Bondi metric).
import sympy as sp

v, r, th, f1, f2, eps = sp.symbols('v r theta phi1 phi2 epsilon', real=True)
X = [v, r, th, f1, f2]
c, s = sp.cos(th), sp.sin(th)

def christoffel(g, gi):
    return [[[sp.simplify(sum(gi[a, d]*(sp.diff(g[d, b], X[cc]) + sp.diff(g[d, cc], X[b]) - sp.diff(g[b, cc], X[d]))
                              for d in range(5))/2) for cc in range(5)] for b in range(5)] for a in range(5)]

def ricci(Gam):
    def ric(a, b):
        e = 0
        for cc in range(5):
            e += sp.diff(Gam[cc][a][b], X[cc]) - sp.diff(Gam[cc][a][cc], X[b])
            for d in range(5):
                e += Gam[cc][cc][d]*Gam[d][a][b] - Gam[cc][b][d]*Gam[d][a][cc]
        return e
    return ric

def chk(name, expr, target):
    d = sp.simplify(sp.expand(expr - target))
    if d != 0:
        d = sp.simplify(sp.expand_trig(sp.trigsimp(d.rewrite(sp.sin))))
    print(f'{name}: {"OK" if d == 0 else "DIFF " + str(d)}')

# ---------- beta = U = 0 ----------
W = sp.Function('W')(v, r, th)
P1 = sp.Function('P1')(v, r, th)
P2 = sp.Function('P2')(v, r, th)
S = sp.exp(-2*(P1 + P2))
q = sp.diag(r**2*S, r**2*c**2*sp.exp(2*P1), r**2*s**2*sp.exp(2*P2))
g = sp.zeros(5, 5)
g[0, 0] = -W
g[0, 1] = g[1, 0] = 1
g[2:, 2:] = q
gi = g.inv()
Gam = christoffel(g, gi)
qi = q.inv()
A = [2, 3, 4]
V, R = 0, 1
# eq:bondi-gamma-0
chk('G^v_vv', Gam[V][V][V], sp.diff(W, r)/2)
chk('G^r_vv', Gam[R][V][V], (W*sp.diff(W, r) - sp.diff(W, v))/2)
chk('G^r_vr', Gam[R][V][R], -sp.diff(W, r)/2)
ok = True
for i, a in enumerate(A):
    ok &= sp.simplify(Gam[R][V][a] - (-sp.diff(W, X[a])/2)) == 0
    ok &= sp.simplify(Gam[a][V][V] - sum(qi[i, j]*sp.diff(W, X[A[j]]) for j in range(3))/2) == 0
    for j, b in enumerate(A):
        ok &= sp.simplify(Gam[V][a][b] + sp.diff(q[i, j], r)/2) == 0
        ok &= sp.simplify(Gam[R][a][b] + (sp.diff(q[i, j], v) + W*sp.diff(q[i, j], r))/2) == 0
        ok &= sp.simplify(Gam[a][V][b] - sum(qi[i, k]*sp.diff(q[k, j], v) for k in range(3))/2) == 0
        ok &= sp.simplify(Gam[a][R][b] - sum(qi[i, k]*sp.diff(q[k, j], r) for k in range(3))/2) == 0
print('angular Christoffels of eq:bondi-gamma-0:', 'OK' if ok else 'DIFF')
# the symbols not listed vanish
listed = {(V, V, V), (R, V, V), (R, V, R), (R, R, V)}
for a in A:
    listed |= {(R, V, a), (R, a, V), (a, V, V), (V, a, a), (R, a, a)}
    for b in A:
        listed |= {(V, a, b), (R, a, b), (a, V, b), (a, b, V), (a, R, b), (a, b, R), (a, b, b)}
        for cc in A:
            listed |= {(a, b, cc)}
extra = [(a, b, cc) for a in range(5) for b in range(5) for cc in range(5)
         if (a, b, cc) not in listed and sp.simplify(Gam[a][b][cc]) != 0]
print('nonzero symbols outside eq:bondi-gamma-0:', extra)

ric = ricci(Gam)
dvP1, dvP2, drP1, drP2 = sp.diff(P1, v), sp.diff(P2, v), sp.diff(P1, r), sp.diff(P2, r)
chk('R_vr (eq:bondi-ric-0)', ric(V, R), -sp.diff(W, r, 2)/2 - 3/(2*r)*sp.diff(W, r)
    - (2*drP1*dvP1 + drP1*dvP2 + dvP1*drP2 + 2*drP2*dvP2))
# Laplacian of gamma_P on a function of theta
gP = sp.diag(S, c**2*sp.exp(2*P1), s**2*sp.exp(2*P2))
sq = c*s  # sqrt det gamma_P
LapW = sp.diff(sq*sp.diff(W, th)/S, th)/sq
chk('det gamma_P = c^2 s^2', gP.det(), c**2*s**2)
chk('R_vv (eq:bondi-ric-0)', ric(V, V), W*sp.diff(W, r, 2)/2 + 3/(2*r)*(W*sp.diff(W, r) - sp.diff(W, v))
    + LapW/(2*r**2) - 2*(dvP1**2 + dvP1*dvP2 + dvP2**2))
# R[q] on the spheres: metric q in (th, phi1, phi2) with v, r as parameters
Y = [th, f1, f2]
Gq = [[[sp.simplify(sum(qi[a, d]*(sp.diff(q[d, b], Y[cc]) + sp.diff(q[d, cc], Y[b]) - sp.diff(q[b, cc], Y[d]))
                        for d in range(3))/2) for cc in range(3)] for b in range(3)] for a in range(3)]
def ricq(a, b):
    e = 0
    for cc in range(3):
        e += sp.diff(Gq[cc][a][b], Y[cc]) - sp.diff(Gq[cc][a][cc], Y[b])
        for d in range(3):
            e += Gq[cc][cc][d]*Gq[d][a][b] - Gq[cc][b][d]*Gq[d][a][cc]
    return e
dq_r, dq_v = q.diff(r), q.diff(v)
M = dq_r*qi*dq_v + dq_v*qi*dq_r + W*dq_r*qi*dq_r
for i, a in enumerate(A):
    for j, b in enumerate(A):
        if j < i:
            continue
        tgt = (ricq(i, j) - sp.diff(q[i, j], v, r) - sp.diff(W*sp.diff(q[i, j], r), r)/2
               - 3/(2*r)*(dq_v[i, j] + W*dq_r[i, j]) + M[i, j]/2)
        chk(f'R_{a}{b} (eq:bondi-ric-0)', ric(a, b), tgt)
# Vaidya check
mu = sp.Function('mu')(v)
sub = {W: 1 - mu/r**2, P1: 0, P2: 0}
print('Vaidya: R_vr =', sp.simplify(ric(V, R).subs(sub).doit()), ' R_vv =', sp.simplify(ric(V, V).subs(sub).doit()))

# ---------- linear in U at eta_B ----------
Uf = sp.Function('U')(v, r, th)
g = sp.zeros(5, 5)
g[0, 0] = -1 + r**2*(eps*Uf)**2
g[0, 1] = g[1, 0] = 1
g[0, 2] = g[2, 0] = -r**2*eps*Uf
g[2, 2] = r**2
g[3, 3] = r**2*c**2
g[4, 4] = r**2*s**2
gi = g.inv()
Gam = christoffel(g, gi)
dG = [[[sp.simplify(sp.diff(Gam[a][b][cc], eps).subs(eps, 0)) for cc in range(5)] for b in range(5)] for a in range(5)]
T = 2
gam = sp.diag(1, c**2, s**2)
Ulow = [Uf, 0, 0]  # U_A = gamma_AB U^B, U^A = (U, 0, 0)
chk('dG^v_vth', dG[V][V][T], sp.diff(r**2*Uf, r)/2)
chk('dG^r_vth', dG[R][V][T], sp.diff(r**2*Uf, r)/2)
chk('dG^r_rth', dG[R][R][T], -r**2*sp.diff(Uf, r)/2)
# D_A U_B on unit S^3
Gg = [[[sp.simplify(sum(gam.inv()[a, d]*(sp.diff(gam[d, b], Y[cc]) + sp.diff(gam[d, cc], Y[b]) - sp.diff(gam[b, cc], Y[d]))
                        for d in range(3))/2) for cc in range(3)] for b in range(3)] for a in range(3)]
DU = sp.Matrix(3, 3, lambda i, j: sp.diff(Ulow[j], Y[i]) - sum(Gg[k][i][j]*Ulow[k] for k in range(3)))
divU = sp.simplify(sp.diff(c*s*Uf, th)/(c*s))
ok = True
for i in range(3):
    for j in range(3):
        ok &= sp.simplify(dG[R][A[i]][A[j]] + r**2*(DU[i, j] + DU[j, i])/2) == 0
        ok &= sp.simplify(dG[A[i]][A[j]][A[0]]*0 + 0) == 0
print('dG^r_AB = -r^2 (D_A U_B + D_B U_A)/2:', 'OK' if ok else 'DIFF')
chk('dG^th_vv', dG[T][V][V], -sp.diff(Uf, v))
chk('dG^th_vr', dG[T][V][R], -sp.diff(r**2*Uf, r)/(2*r**2))
ok = True
for i in range(3):
    for j in range(3):
        for k in range(3):
            tgt = -r*[Uf, 0, 0][k]*gam[i, j]
            ok &= sp.simplify(dG[A[k]][A[i]][A[j]] - tgt) == 0
print('dG^C_AB = -r U^C gamma_AB:', 'OK' if ok else 'DIFF')
# others vanish
listed = {(V, V, T), (V, T, V), (R, V, T), (R, T, V), (R, R, T), (R, T, R), (T, V, V), (T, V, R), (T, R, V)}
for a in A:
    for b in A:
        listed |= {(R, a, b)}
        for cc in A:
            listed |= {(cc, a, b)}
extra = [(a, b, cc) for a in range(5) for b in range(5) for cc in range(5)
         if (a, b, cc) not in listed and dG[a][b][cc] != 0]
print('nonzero linear symbols outside eq:bondi-gamma-u:', extra)
ric = ricci(Gam)
def lin(e):
    return sp.simplify(sp.diff(e, eps).subs(eps, 0))
chk('dR_vr', lin(ric(V, R)), -sp.diff(r**2*divU, r)/(2*r**2))
chk('dR_vv', lin(ric(V, V)), -sp.diff(divU, v))
for i in range(3):
    for j in range(i, 3):
        tgt = -sp.diff(r**3*(DU[i, j] + DU[j, i]), r)/(2*r) - r*gam[i, j]*divU
        chk(f'dR_{A[i]}{A[j]}', lin(ric(A[i], A[j])), tgt)
