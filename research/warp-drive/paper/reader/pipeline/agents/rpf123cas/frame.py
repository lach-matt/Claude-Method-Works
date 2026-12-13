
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

out = []
lhs = R(e4, e4); rhs = ev(-sp.diff(trchi, v) + 2 * sp.diff(Wf, v) * trchi - pair(chim, chim)); out.append(('44', sp.simplify(lhs - rhs)))
lhs = R(e3, e3); rhs = ev(-e3d(trchib) + 2 * e3d(Wf) * trchib - pair(chibm, chibm)); out.append(('33', sp.simplify(lhs - rhs)))
for A in range(3):
    lhs = R(e4, dA[A])
    rhs = ev(sp.diff(zeta[A], v) + trchi * zeta[A] - sp.diff(Wf, Y[A], v) + trchi * dW[A] + div2(chi, A) - sp.diff(trchi, Y[A]))
    out.append(('4%d' % A, sp.simplify(lhs - rhs)))
    lhs = R(e3, dA[A])
    rhs = ev(-L3zeta[A] - trchib * zeta[A] - sp.diff(e3d(Wf), Y[A]) + trchib * dW[A] + div2(chib, A) - sp.diff(trchib, Y[A]))
    out.append(('3%d' % A, sp.simplify(lhs - rhs)))
for A in range(3):
    for B in range(A, 3):
        lhs = R(dA[A], dA[B])
        cc = sum(chim[A, C] * chib[C, B] for C in range(3))
        cc2 = sum(chibm[A, C] * chi[C, B] for C in range(3))
        rhs = ev(sp.exp(-2 * Wf) / 2 * (sp.diff(chib[A, B], v) + L3chi[A, B] + trchi * chib[A, B] + trchib * chi[A, B] - 2 * cc - 2 * cc2)
                 - 2 * hessW(A, B, Wf) - 2 * dW[A] * dW[B] - 2 * zeta[A] * zeta[B] + RicLeaf(A, B))
        out.append(('%d%d' % (A, B), sp.simplify(lhs - rhs)))
lhs = R(e3, e4)
rhs = ev(-2 * e3d(sp.diff(Wf, v)) - e3d(trchi) - pair(chim, chibm) + 2 * E2W * (lapW - divzeta + 2 * dW2 - 4 * zdW - 2 * z2))
out.append(('34', sp.simplify(lhs - rhs)))
for k, d in out:
    print(k, d, float(d))
