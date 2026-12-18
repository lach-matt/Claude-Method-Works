"""RR47 check: the double-null gauge formulas of Chapter 53 (lem:loc-cone-equations,
lem:loc-cone-in, lem:loc-cone-frame, lem:loc-cone-ricci (a), (b)) by sympy.

Metric (eq:loc-double-null):
  g = -2 Om^2 (du dv + dv du) + gam (dth - b du)^2 + e^{2Ac} dphi1^2 + e^{2As} dphi2^2
with Om = e^w, gam = e^{2 k1}, Ac = k2, As = k3, all functions of (u, v, th).
"""
import sympy as sp

u, v, th, p1, p2 = sp.symbols('u v theta phi1 phi2')
X = [u, v, th, p1, p2]
w = sp.Function('w')(u, v, th)
k1 = sp.Function('k1')(u, v, th)
k2 = sp.Function('k2')(u, v, th)
k3 = sp.Function('k3')(u, v, th)
b = sp.Function('b')(u, v, th)
Om = sp.exp(w)
gam = sp.exp(2 * k1)

g = sp.zeros(5, 5)
g[0, 1] = g[1, 0] = -2 * Om**2
g[0, 0] = gam * b**2
g[0, 2] = g[2, 0] = -gam * b
g[2, 2] = gam
g[3, 3] = sp.exp(2 * k2)
g[4, 4] = sp.exp(2 * k3)

# stated inverse
gi = sp.zeros(5, 5)
gi[0, 1] = gi[1, 0] = -1 / (2 * Om**2)
gi[1, 2] = gi[2, 1] = -b / (2 * Om**2)
gi[2, 2] = 1 / gam
gi[3, 3] = sp.exp(-2 * k2)
gi[4, 4] = sp.exp(-2 * k3)
assert sp.simplify(g * gi - sp.eye(5)) == sp.zeros(5, 5), 'inverse'
print('inverse metric as stated: OK')
detg = sp.simplify(g.det())
assert sp.simplify(detg - (-4 * Om**4 * gam * sp.exp(2 * k2 + 2 * k3))) == 0
print('det g = -4 Om^4 gam e^{2Ac+2As}: OK')

# Christoffel symbols Gam[a][b][c] = Gamma^a_{bc}
Gam = [[[sp.S(0)] * 5 for _ in range(5)] for _ in range(5)]
for a in range(5):
    for bb in range(5):
        for c in range(bb, 5):
            s = 0
            for d in range(5):
                if gi[a, d] != 0:
                    s += gi[a, d] * (sp.diff(g[d, c], X[bb]) + sp.diff(g[d, bb], X[c]) - sp.diff(g[bb, c], X[d]))
            s = sp.expand(sp.simplify(s / 2))
            Gam[a][bb][c] = Gam[a][c][bb] = s


def ricci(bb, d):
    s = 0
    for a in range(5):
        s += sp.diff(Gam[a][bb][d], X[a]) - sp.diff(Gam[a][a][bb], X[d])
        for e in range(5):
            s += Gam[a][a][e] * Gam[e][bb][d] - Gam[a][d][e] * Gam[e][a][bb]
    return sp.expand(s)


Ric = sp.zeros(5, 5)
for i in range(5):
    for j in range(i, 5):
        Ric[i, j] = Ric[j, i] = ricci(i, j)
print('Ricci computed')

D = sp.diff
kap = [k1, k2, k3]
lnOm = w


def Lb(f):
    return D(f, u) + b * D(f, th)


# frame vectors as coefficient lists in (u, v, th, p1, p2)
Lv = [1, 0, b, 0, 0]
Dv = [0, 1, 0, 0, 0]
Dth = [0, 0, 1, 0, 0]
K1 = [0, 0, 0, 1, 0]
K2 = [0, 0, 0, 0, 1]


def T2(M, A, B):
    return sp.expand(sum(M[i, j] * A[i] * B[j] for i in range(5) for j in range(5)))


def check(name, expr):
    r = sp.simplify(sp.expand(expr))
    print(name, 'OK' if r == 0 else 'MISMATCH: ' + str(r))
    return r == 0


# ---- lem:loc-cone-equations (eq:loc-cone, eq:loc-cone-r) ----
Rvv = sum(-D(kk, v, 2) - D(kk, v)**2 + 2 * D(lnOm, v) * D(kk, v) for kk in kap)
check('Ric(dv,dv) eq:loc-cone line 1', Ric[1, 1] - Rvv)
gth = gam
r_ = ((D(lnOm, th) + D(k2, th) + D(k3, th)) * D(k1, v) + (D(k2, v) + D(k3, v)) * D(lnOm, th) - D(D(lnOm, th), v)
      - sum(D(kk, th) * D(kk, v) + D(D(kk, th), v) for kk in (k2, k3)))
lnF = sp.Rational(3, 2) * sp.log(gam) + k2 + k3 - 2 * w
Rvth = gth / (4 * Om**2) * (D(b, v, 2) + D(lnF, v) * D(b, v)) + r_
check('Ric(dv,dth) eq:loc-cone line 2', Ric[1, 2] - Rvth)

# ---- frame products and brackets ----
gL = sp.simplify(T2(g, Lv, Lv)); gLth = sp.simplify(T2(g, Lv, Dth)); gLv = sp.simplify(T2(g, Lv, Dv))
print('g(L,L) =', gL, ' g(L,dth) =', gLth, ' g(L,dv) =', gLv)

# ---- covariant derivative of frame fields ----


def nabla(Xv, Yv):
    # (nabla_X Y)^a = X^b d_b Y^a + Gamma^a_bc X^b Y^c
    res = []
    for a in range(5):
        s = sum(Xv[bb] * D(Yv[a], X[bb]) for bb in range(5))
        s += sum(Gam[a][bb][c] * Xv[bb] * Yv[c] for bb in range(5) for c in range(5))
        res.append(sp.expand(s))
    return res


def comb(*pairs):
    res = [0] * 5
    for coef, vec in pairs:
        for i in range(5):
            res[i] += coef * vec[i]
    return res


def vcheck(name, A, B):
    ok = all(sp.simplify(sp.expand(A[i] - B[i])) == 0 for i in range(5))
    print(name, 'OK' if ok else 'MISMATCH ' + str([sp.simplify(A[i] - B[i]) for i in range(5)]))


varpi = D(w, th)
zeta = gam / (4 * Om**2) * D(b, v)
chi = [D(kk, v) for kk in kap]
chib = [Lb(k1) + D(b, th), Lb(k2), Lb(k3)]
trchi = sum(chi); trchib = sum(chib)
V = sp.exp(k1 + k2 + k3)

vcheck('nabla_L L', nabla(Lv, Lv), comb((2 * Lb(w), Lv)))
vcheck('nabla_v v', nabla(Dv, Dv), comb((2 * D(w, v), Dv)))
vcheck('nabla_L v', nabla(Lv, Dv), comb((2 * Om**2 / gam * (varpi - zeta), Dth)))
vcheck('nabla_v L', nabla(Dv, Lv), comb((2 * Om**2 / gam * (varpi + zeta), Dth)))
vcheck('nabla_L th', nabla(Lv, Dth), comb((varpi - zeta, Lv), (Lb(k1), Dth)))
vcheck('nabla_th L', nabla(Dth, Lv), comb((varpi - zeta, Lv), (chib[0], Dth)))
vcheck('nabla_v th', nabla(Dv, Dth), comb((varpi + zeta, Dv), (chi[0], Dth)))
vcheck('nabla_th v', nabla(Dth, Dv), comb((varpi + zeta, Dv), (chi[0], Dth)))
vcheck('nabla_th th', nabla(Dth, Dth), comb((gam / (2 * Om**2) * chi[0], Lv), (gam / (2 * Om**2) * chib[0], Dv),
                                           (D(k1, th), Dth)))
for i, Ki in enumerate((K1, K2)):
    kk = kap[i + 1]
    for nm, Xf, df in (('L', Lv, Lb(kk)), ('v', Dv, D(kk, v)), ('th', Dth, D(kk, th))):
        vcheck('nabla_%s K%d' % (nm, i + 1), nabla(Xf, Ki), comb((df, Ki)))
        vcheck('nabla_K%d %s' % (i + 1, nm), nabla(Ki, Xf), comb((df, Ki)))
    vcheck('nabla_K%d K%d' % (i + 1, i + 1), nabla(Ki, Ki),
           comb((sp.exp(2 * kk) / (2 * Om**2) * chi[i + 1], Lv), (sp.exp(2 * kk) / (2 * Om**2) * chib[i + 1], Dv),
                (-sp.exp(2 * kk) / gam * D(kk, th), Dth)))
vcheck('nabla_K1 K2', nabla(K1, K2), [0] * 5)

# ---- lem:loc-cone-ricci (a) ----
qin = sp.Function('qin')(u, v, th)
qout = sp.Function('qout')(u, v, th)
T = sp.zeros(5, 5)
T[1, 1] = qin
T[0, 0] = qout
E = Ric - T


def Ef(A, B):
    return T2(E, A, B)


for A, B, nm in ((K1, K2, 'K1K2'), (K1, Lv, 'K1L'), (K1, Dv, 'K1v'), (K1, Dth, 'K1th'), (K2, Lv, 'K2L'),
                 (K2, Dv, 'K2v'), (K2, Dth, 'K2th')):
    check('E(%s) = 0' % nm, Ef(A, B))


def box(f):
    return (-Om**-2 * (D(Lb(f), v) + sp.Rational(1, 2) * (trchib * D(f, v) + trchi * Lb(f) - D(b, v) * D(f, th)))
            + 1 / (Om**2 * V) * D(Om**2 * V / gam * D(f, th), th))


def box_true(f):
    sq = 2 * Om**2 * V
    return sum(D(sq * gi[i, j] * D(f, X[j]), X[i]) for i in range(5) for j in range(5)) / sq


check('sqrt|det g| = 2 Om^2 V', sp.sqrt(-detg) - 2 * Om**2 * V)
ftest = sp.Function('F')(u, v, th)
check('box_g formula', box(ftest) - box_true(ftest))
check('E(K1,K1) = -e^{2Ac} box Ac', Ef(K1, K1) + sp.exp(2 * k2) * box(k2))
check('E(K2,K2) = -e^{2As} box As', Ef(K2, K2) + sp.exp(2 * k3) * box(k3))
Eth = (gam / Om**2 * (D(chib[0], v) + sp.Rational(1, 2) * (trchi * chib[0] + chi[0] * trchib)
                      - sp.Rational(1, 2) * sp.exp(-k1) * D(sp.exp(k1) * D(b, v), th))
       - gam**2 / (8 * Om**4) * D(b, v)**2
       - sum(D(kk, th, 2) + D(kk, th)**2 - D(k1, th) * D(kk, th) for kk in (k2, k3))
       - 2 * (D(varpi, th) + varpi**2 - D(k1, th) * varpi))
check('E(th,th)', Ef(Dth, Dth) - Eth)
ELv = (-2 * D(Lb(w), v) - D(trchib, v) - sum(chi[i] * chib[i] for i in range(3))
       + 1 / (2 * Om**2 * V) * D(Om**2 * V * D(b, v), th) - gam / (4 * Om**2) * D(b, v)**2
       + 1 / V * D(V / gam * D(Om**2, th), th))
check('E(L,v)', Ef(Lv, Dv) - ELv)
rb = ((varpi + D(k2, th) + D(k3, th)) * chib[0] + (chib[1] + chib[2]) * varpi - D(Lb(w), th)
      - sum(D(kk, th) * cb + D(cb, th) for kk, cb in ((k2, chib[1]), (k3, chib[2]))))
ELth = -gam / (4 * Om**2) * (Lb(D(b, v)) + (Lb(lnF) + 2 * D(b, th)) * D(b, v)) + rb
check('E(L,th)', Ef(Lv, Dth) - ELth)
ELL = sum(-Lb(cb) - cb**2 + 2 * Lb(w) * cb for cb in chib) - qout
check('E(L,L)', Ef(Lv, Lv) - ELL)

# ---- lem:loc-cone-in: Ric(du,du) on {v=0} when b = v*beta ----
beta = sp.Function('beta')(u, v, th)
Ruu = Ric[0, 0].subs(b, v * beta).doit()
Ruu0 = sp.simplify(Ruu.subs(v, 0))
Ruu_st = sum(-D(kk, u, 2) - D(kk, u)**2 + 2 * D(w, u) * D(kk, u) for kk in kap).subs(v, 0)
check('Ric(du,du) on C_in (b=0 there), eq:loc-cone-in', Ruu0 - Ruu_st)
