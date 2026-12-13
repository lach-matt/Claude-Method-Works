"""RR47 check: lem:loc-cone-ricci (c), eq:loc-cone-bianchi: the parts of div_g E in a, beta, c
(E' set to zero identically), for the metric eq:loc-double-null.  sympy."""
import sympy as sp

u, v, th, p1, p2 = sp.symbols('u v theta phi1 phi2')
X = [u, v, th, p1, p2]
F3 = lambda n: sp.Function(n)(u, v, th)
w, k1, k2, k3, b = map(F3, ['w', 'k1', 'k2', 'k3', 'b'])
Om = sp.exp(w); gam = sp.exp(2 * k1)
g = sp.zeros(5, 5)
g[0, 1] = g[1, 0] = -2 * Om**2
g[0, 0] = gam * b**2
g[0, 2] = g[2, 0] = -gam * b
g[2, 2] = gam
g[3, 3] = sp.exp(2 * k2); g[4, 4] = sp.exp(2 * k3)
gi = sp.zeros(5, 5)
gi[0, 1] = gi[1, 0] = -1 / (2 * Om**2)
gi[1, 2] = gi[2, 1] = -b / (2 * Om**2)
gi[2, 2] = 1 / gam
gi[3, 3] = sp.exp(-2 * k2); gi[4, 4] = sp.exp(-2 * k3)
D = sp.diff
Gam = [[[sp.S(0)] * 5 for _ in range(5)] for _ in range(5)]
for a in range(5):
    for bb in range(5):
        for c in range(bb, 5):
            s = sum(gi[a, d] * (D(g[d, c], X[bb]) + D(g[d, bb], X[c]) - D(g[bb, c], X[d])) for d in range(5)) / 2
            Gam[a][bb][c] = Gam[a][c][bb] = sp.expand(sp.simplify(s))

# frame matrix: columns L, dv, dth, K1, K2
Fm = sp.Matrix([[1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [b, 0, 1, 0, 0], [0, 0, 0, 1, 0], [0, 0, 0, 0, 1]])
A_, B_, C_ = F3('a'), F3('beta'), F3('c')
Ef = sp.zeros(5, 5)   # frame components with E' = 0
Ef[1, 1] = A_            # E(dv,dv)
Ef[1, 2] = Ef[2, 1] = B_  # E(dv,dth)
Ef[0, 0] = C_            # E(L,L)
Fi = Fm.inv()
Ec = sp.simplify(Fi.T * Ef * Fi)


def divE(bidx):
    s = 0
    for a in range(5):
        for c in range(5):
            if gi[a, c] == 0:
                continue
            t = D(Ec[a, bidx], X[c])
            t -= sum(Gam[d][c][a] * Ec[d, bidx] + Gam[d][c][bidx] * Ec[a, d] for d in range(5))
            s += gi[a, c] * t
    return sp.expand(s)


div = [divE(i) for i in range(5)]


def contract(vec):
    return sp.expand(sum(div[i] * vec[i] for i in range(5)))


Lv = [1, 0, b, 0, 0]; Dv = [0, 1, 0, 0, 0]; Dth = [0, 0, 1, 0, 0]
Lb = lambda f: D(f, u) + b * D(f, th)
chi = [D(k, v) for k in (k1, k2, k3)]
chib = [Lb(k1) + D(b, th), Lb(k2), Lb(k3)]
trchi = sum(chi); trchib = sum(chib)
st_L = -(1 / (2 * Om**2)) * (D(C_, v) + trchi * C_)
st_th = -(1 / (2 * Om**2)) * (Lb(B_) + (trchib + D(b, th)) * B_)
st_v = (-(1 / (2 * Om**2)) * (Lb(A_) + trchib * A_ + D(b, v) * B_)
        + (1 / gam) * (D(B_, th) + D(2 * w + k2 + k3 - k1, th) * B_))
for nm, got, st in (('(div E)(L)', contract(Lv), st_L), ('(div E)(dth)', contract(Dth), st_th),
                    ('(div E)(dv)', contract(Dv), st_v)):
    r = sp.simplify(got - st)
    print(nm, 'OK' if r == 0 else 'MISMATCH: ' + str(r))
# trace of E with E'=0 must vanish (tr E is linear in E' only)
tr = sp.simplify(sum(gi[i, j] * Ec[i, j] for i in range(5) for j in range(5)))
print('tr_g E with E\'=0:', tr)
