
# Check eq:tl5-cip-ricci (six frame components) and eq:tl5-cip-connection for a general
# 5D metric in double-null form, at a point, with random 2-jets.
import random, sympy as sp
random.seed(int(__import__('sys').argv[1]) if len(__import__('sys').argv) > 1 else 1)
u, v, y1, y2, y3 = X = sp.symbols('u v y1 y2 y3')
Y = [y1, y2, y3]
pt = {s: sp.Rational(random.randint(-3, 3), 7) for s in X}

def rpoly(scale=1, const=0):
    # random polynomial of degree <= 2 centred at pt
    e = sp.Integer(const)
    d = [s - pt[s] for s in X]
    e += sum(sp.Rational(random.randint(-5, 5), 10) * scale * di for di in d)
    for i in range(5):
        for j in range(i, 5):
            e += sp.Rational(random.randint(-5, 5), 10) * scale * d[i] * d[j]
    return sp.expand(e)

Wf = rpoly(1, sp.Rational(random.randint(-3, 3), 10))
b = [rpoly(1, sp.Rational(random.randint(-3, 3), 10)) for _ in range(3)]
gam = sp.zeros(3, 3)
for A in range(3):
    for B in range(A, 3):
        gam[A, B] = gam[B, A] = rpoly(sp.Rational(1, 3), 1 if A == B else sp.Rational(random.randint(-2, 2), 10))

E2W = sp.exp(2 * Wf)
# metric in coordinates (u,v,y)
g = sp.zeros(5, 5)
g[0, 1] = g[1, 0] = -2 * E2W
for A in range(3):
    for B in range(3):
        g[2 + A, 2 + B] += gam[A, B]
        g[0, 2 + B] += -gam[A, B] * b[A]
        g[2 + A, 0] += -gam[A, B] * b[B]
        g[0, 0] += gam[A, B] * b[A] * b[B]

def at(e):
    return sp.nsimplify(e.subs(pt)) if False else sp.simplify(e.subs(pt))

# jets of g at the point
g0 = g.subs(pt)
dg = [[[sp.diff(g[a, c], X[e]).subs(pt) for e in range(5)] for c in range(5)] for a in range(5)]
ddg = [[[[sp.diff(g[a, c], X[e], X[f]).subs(pt) for f in range(5)] for e in range(5)] for c in range(5)] for a in range(5)]
gi = g0.inv()
# Christoffel Gamma^a_{bc}
Gam = [[[sum(gi[a, d] * (dg[d][c][b] + dg[d][b][c] - dg[b][c][d]) for d in range(5)) / 2 for c in range(5)] for b in range(5)] for a in range(5)]
dgi = [[[-sum(gi[a, p] * dg[p][q][e] * gi[q, d] for p in range(5) for q in range(5)) for e in range(5)] for d in range(5)] for a in range(5)]
dGam = [[[[sum(dgi[a][d][e] * (dg[d][c][b] + dg[d][b][c] - dg[b][c][d]) + gi[a, d] * (ddg[d][c][b][e] + ddg[d][b][c][e] - ddg[b][c][d][e]) for d in range(5)) / 2
           for e in range(5)] for c in range(5)] for b in range(5)] for a in range(5)]
Ric = sp.zeros(5, 5)
for bb in range(5):
    for cc in range(5):
        Ric[bb, cc] = sp.simplify(sum(dGam[a][bb][cc][a] for a in range(5)) - sum(dGam[a][bb][a][cc] for a in range(5))
                                  + sum(Gam[a][a][d] * Gam[d][bb][cc] for a in range(5) for d in range(5))
                                  - sum(Gam[a][cc][d] * Gam[d][bb][a] for a in range(5) for d in range(5)))
e3 = sp.Matrix([1, 0] + [b[A].subs(pt) for A in range(3)])
e4 = sp.Matrix([0, 1, 0, 0, 0])
dA = [sp.Matrix([0, 0] + [1 if B == A else 0 for B in range(3)]) for A in range(3)]
def R(Xv, Yv):
    return sp.simplify((Xv.T * Ric * Yv)[0, 0])

# right-hand sides, symbolic then evaluated
gin = gam.inv()  # symbolic
def e3d(f):
    return sp.diff(f, u) + sum(b[C] * sp.diff(f, Y[C]) for C in range(3))
chi = sp.Matrix(3, 3, lambda A, B: sp.diff(gam[A, B], v) / 2)
chib = sp.Matrix(3, 3, lambda A, B: (e3d(gam[A, B]) + sum(gam[C, B] * sp.diff(b[C], Y[A]) + gam[A, C] * sp.diff(b[C], Y[B]) for C in range(3))) / 2)
zeta = [sp.exp(-2 * Wf) * sum(gam[A, B] * sp.diff(b[B], v) for B in range(3)) / 4 for A in range(3)]
trchi = sum(gin[A, B] * chi[A, B] for A in range(3) for B in range(3))
trchib = sum(gin[A, B] * chib[A, B] for A in range(3) for B in range(3))
def mixed(M):  # M_A^B = M_AC gin^CB
    return sp.Matrix(3, 3, lambda A, B: sum(M[A, C] * gin[C, B] for C in range(3)))
chim, chibm = mixed(chi), mixed(chib)
def pair(M, N):  # M_A^B N_B^A
    return sum(M[A, B] * N[B, A] for A in range(3) for B in range(3))
Chr = [[[sum(gin[C, D] * (sp.diff(gam[D, A], Y[B]) + sp.diff(gam[D, B], Y[A]) - sp.diff(gam[A, B], Y[D])) for D in range(3)) / 2
         for B in range(3)] for A in range(3)] for C in range(3)]  # Chr[C][A][B] = Gamma^C_AB
def cov2(T, Cc, Aa, Bb):  # nabla_C T_AB
    return sp.diff(T[Aa, Bb], Y[Cc]) - sum(Chr[D][Cc][Aa] * T[D, Bb] + Chr[D][Cc][Bb] * T[Aa, D] for D in range(3))
def div2(T, Aa):  # gin^BC nabla_B T_CA
    return sum(gin[Bb, Cc] * cov2(T, Bb, Cc, Aa) for Bb in range(3) for Cc in range(3))
def hessW(Aa, Bb, f):
    return sp.diff(f, Y[Aa], Y[Bb]) - sum(Chr[C][Aa][Bb] * sp.diff(f, Y[C]) for C in range(3))
divzeta = sum(gin[A, B] * (sp.diff(zeta[B], Y[A]) - sum(Chr[C][A][B] * zeta[C] for C in range(3))) for A in range(3) for B in range(3))
lapW = sum(gin[A, B] * hessW(A, B, Wf) for A in range(3) for B in range(3))
dW = [sp.diff(Wf, Y[A]) for A in range(3)]
dW2 = sum(gin[A, B] * dW[A] * dW[B] for A in range(3) for B in range(3))
zdW = sum(gin[A, B] * zeta[A] * dW[B] for A in range(3) for B in range(3))
z2 = sum(gin[A, B] * zeta[A] * zeta[B] for A in range(3) for B in range(3))
# Ricci of gamma (y-derivatives only)
def RicLeaf(Aa, Bb):
    return (sum(sp.diff(Chr[C][Aa][Bb], Y[C]) for C in range(3)) - sum(sp.diff(Chr[C][Aa][C], Y[Bb]) for C in range(3))
            + sum(Chr[C][C][D] * Chr[D][Aa][Bb] for C in range(3) for D in range(3))
            - sum(Chr[C][Bb][D] * Chr[D][Aa][C] for C in range(3) for D in range(3)))
L3zeta = [e3d(zeta[A]) + sum(sp.diff(b[B], Y[A]) * zeta[B] for B in range(3)) for A in range(3)]
L3chi = sp.Matrix(3, 3, lambda A, B: e3d(chi[A, B]) + sum(sp.diff(b[C], Y[A]) * chi[C, B] + sp.diff(b[C], Y[B]) * chi[A, C] for C in range(3)))

def ev(e):
    return sp.simplify(e.subs(pt))
# Riemann R^m_{n r s} at pt (R(d_r,d_s)d_n = R^m_{nrs} d_m)
Riem = [[[[dGam[m][s][nn][r] - dGam[m][r][nn][s] + sum(Gam[m][r][l] * Gam[l][s][nn] - Gam[m][s][l] * Gam[l][r][nn] for l in range(5))
           for s in range(5)] for r in range(5)] for nn in range(5)] for m in range(5)]
def Rvec(Z, Xv, Yv):  # R(Z,X)Y as column
    return sp.Matrix([sum(Riem[m][nn][r][s] * Z[r] * Xv[s] * Yv[nn] for nn in range(5) for r in range(5) for s in range(5)) for m in range(5)])
def gdot(V, Wv):
    return (V.T * g0 * Wv)[0, 0]
E2 = E2W.subs(pt)
th3 = lambda V: -gdot(V, e4) / (2 * E2)
th4 = lambda V: -gdot(V, e3) / (2 * E2)
a = [dW[A] + zeta[A] for A in range(3)]
ab = [dW[A] - zeta[A] for A in range(3)]
res = []
for A in range(3):
    # e4 component of R(e4,dA)e4
    res.append(('R(e4,A)e4', A, th4(Rvec(e4, dA[A], e4)) - ev(sum(chim[A, B] * a[B] for B in range(3)) + sp.diff(a[A], v) - 2 * sp.diff(Wf, Y[A], v))))
    con = sum(gin.subs(pt)[C, D] * gdot(Rvec(dA[C], dA[A], e4), dA[D]) for C in range(3) for D in range(3))
    res.append(('tr R(C,A)e4', A, con - ev(div2(chi, A) - sp.diff(trchi, Y[A]) + a[A] * trchi - sum(chim[A, B] * a[B] for B in range(3)))))
    res.append(('R(e3,A)e3', A, th3(Rvec(e3, dA[A], e3)) - ev(sum(chibm[A, B] * ab[B] for B in range(3)) + e3d(ab[A]) + sum(sp.diff(b[B], Y[A]) * ab[B] for B in range(3)) - 2 * sp.diff(e3d(Wf), Y[A]))))
    con = sum(gin.subs(pt)[C, D] * gdot(Rvec(dA[C], dA[A], e3), dA[D]) for C in range(3) for D in range(3))
    res.append(('tr R(C,A)e3', A, con - ev(div2(chib, A) - sp.diff(trchib, Y[A]) + ab[A] * trchib - sum(chibm[A, B] * ab[B] for B in range(3)))))
def cova(w, Aa, Bb):
    return sp.diff(w[Bb], Y[Aa]) - sum(Chr[C][Aa][Bb] * w[C] for C in range(3))
for A in range(3):
    for B in range(3):
        cb = sum(chim[B, C] * chib[A, C] for C in range(3))
        res.append(('th4 R(e4,A)B', (A, B), th4(Rvec(e4, dA[A], dA[B])) - ev(sp.exp(-2 * Wf) / 2 * (sp.diff(chib[A, B], v) - cb) - cova(a, A, B) - 2 * dW[A] * a[B] + a[B] * ab[A])))
        cb2 = sum(chibm[B, C] * chi[A, C] for C in range(3))
        res.append(('th3 R(e3,A)B', (A, B), th3(Rvec(e3, dA[A], dA[B])) - ev(sp.exp(-2 * Wf) / 2 * (L3chi[A, B] - cb2) - cova(ab, A, B) - 2 * dW[A] * ab[B] + ab[B] * a[A])))
        con = sum(gin.subs(pt)[C, D] * gdot(Rvec(dA[C], dA[A], dA[B]), dA[D]) for C in range(3) for D in range(3))
        res.append(('tr R(C,A)B', (A, B), con - ev(RicLeaf(A, B) + sp.exp(-2 * Wf) / 2 * (trchi * chib[A, B] + trchib * chi[A, B] - sum(chim[A, C] * chib[C, B] + chibm[A, C] * chi[C, B] for C in range(3))))))
# Ric(e3,e4) pieces
zu = [sum(gin[A, B] * zeta[B] for B in range(3)) for A in range(3)]
abu = [sum(gin[A, B] * ab[B] for B in range(3)) for A in range(3)]
res.append(('th4 R(e4,e3)e4', 0, th4(Rvec(e4, e3, e4)) - ev(2 * E2W * sum(abu[B] * a[B] for B in range(3)) - 2 * e3d(sp.diff(Wf, v)) - 4 * E2W * sum(zu[B] * a[B] for B in range(3)))))
divab = sum(gin[A, B] * cova(ab, A, B) for A in range(3) for B in range(3))
dWab = sum(gin[A, B] * dW[A] * ab[B] for A in range(3) for B in range(3))
aab = sum(gin[A, B] * a[A] * ab[B] for A in range(3) for B in range(3))
con = sum(gin.subs(pt)[C, D] * gdot(Rvec(dA[C], e3, e4), dA[D]) for C in range(3) for D in range(3))
res.append(('tr R(C,e3)e4', 0, con - ev(2 * E2W * (divab + 2 * dWab) - e3d(trchi) - pair(chim, chibm) - 2 * E2W * aab)))
for r in res:
    print(r[0], r[1], sp.simplify(r[2]))
