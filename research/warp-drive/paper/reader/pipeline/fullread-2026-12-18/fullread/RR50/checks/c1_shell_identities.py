"""RR50 check 1: the two identities of the shell section (Ric(Lbar, d_theta) and the angular trace),
and the singular coefficient of the Ricci tensor across an ingoing / outgoing leaf.

Metric (double-null gauge of the class):
  g = -2 W^2 (du dv + dv du) + gam (dth - b du)^2 + e^{2 k2} dphi1^2 + e^{2 k3} dphi2^2,
  W = Omega = e^w, gam = e^{2 k1}, all functions of (u, v, th).
Run: python3 c1_shell_identities.py   (sympy; takes a minute or two)
"""
import sympy as sp

u, v, th, p1, p2 = sp.symbols('u v th p1 p2')
X = [u, v, th, p1, p2]
w = sp.Function('w')(u, v, th)
k1 = sp.Function('k1')(u, v, th)
k2 = sp.Function('k2')(u, v, th)
k3 = sp.Function('k3')(u, v, th)
b = sp.Function('b')(u, v, th)
W2 = sp.exp(2*w)
gam = sp.exp(2*k1)

g = sp.zeros(5, 5)
g[0, 1] = g[1, 0] = -2*W2
g[0, 0] = gam*b**2
g[0, 2] = g[2, 0] = -gam*b
g[2, 2] = gam
g[3, 3] = sp.exp(2*k2)
g[4, 4] = sp.exp(2*k3)
gi = sp.simplify(g.inv())

def christ(g, gi):
    G = [[[0]*5 for _ in range(5)] for _ in range(5)]
    for a in range(5):
        for bb in range(5):
            for c in range(5):
                G[a][bb][c] = sp.expand(sum(gi[a, d]*(sp.diff(g[d, bb], X[c]) + sp.diff(g[d, c], X[bb])
                                                    - sp.diff(g[bb, c], X[d])) for d in range(5))/2)
    return G

G = christ(g, gi)

def ricci(G):
    R = sp.zeros(5, 5)
    for bb in range(5):
        for d in range(bb, 5):
            e = 0
            for a in range(5):
                e += sp.diff(G[a][bb][d], X[a]) - sp.diff(G[a][a][bb], X[d])
                for c in range(5):
                    e += G[a][a][c]*G[c][bb][d] - G[a][d][c]*G[c][a][bb]
            R[bb, d] = R[d, bb] = sp.expand(e)
    return R

Ric = ricci(G)
print('Ricci computed')

D = lambda f, *xs: sp.diff(f, *xs)
Lb = lambda f: D(f, u) + b*D(f, th)
V = sp.exp(k1 + k2 + k3)
varpi = D(w, th)
chi = [D(k1, v), D(k2, v), D(k3, v)]
chib = [Lb(k1) + D(b, th), Lb(k2), Lb(k3)]
trchi = sum(chi)
trchib = sum(chib)

# frame components: Lbar = d_u + b d_th
LbVec = [1, 0, b, 0, 0]
eth = [0, 0, 1, 0, 0]
def comp(T, A, B):
    return sp.expand(sum(A[i]*B[j]*T[i, j] for i in range(5) for j in range(5)))

# Identity 1: Ric(Lbar, d_th)
rbar = ((varpi + D(k2, th) + D(k3, th))*chib[0] + (chib[1] + chib[2])*varpi - D(Lb(w), th)
        - sum(D(k, th)*cb + D(cb, th) for k, cb in [(k2, chib[1]), (k3, chib[2])]))
id1 = -(gam/(4*W2))*(Lb(D(b, v)) + (Lb(sp.log(gam**sp.Rational(3, 2)*sp.exp(k2 + k3)/W2)) + 2*D(b, th))*D(b, v)) + rbar
d1 = sp.simplify(sp.expand(comp(Ric, LbVec, eth) - id1))
print('identity 1 (Ric(Lbar,dth)) difference:', d1)

# Identity 2: angular trace
lhs2 = Ric[2, 2]/gam + sp.exp(-2*k2)*Ric[3, 3] + sp.exp(-2*k3)*Ric[4, 4]
a_ = (-(1/gam)*sum(D(k, th, 2) + D(k, th)**2 - D(k1, th)*D(k, th) for k in (k2, k3))
      - 2/gam*(D(varpi, th) + varpi**2 - D(k1, th)*varpi)
      - 1/(W2*V)*sum(D(W2*V/gam*D(k, th), th) for k in (k2, k3)))
rhs2 = (1/(W2*V))*(Lb(D(V, v)) + D(b, th)*D(V, v) + sp.Rational(1, 2)*D(V*D(b, v), th)) \
       - gam/(8*W2**2)*D(b, v)**2 + a_
d2 = sp.simplify(sp.expand(lhs2 - rhs2))
print('identity 2 (angular trace) difference:', d2)

# Round case of identity 2: (6 e^{-2 sigma}/R^2)(R R_uv + 2 R_u R_v + e^{2 sigma}), Omega^2 = e^{2 sigma}/2
sig = sp.Function('sigma')(u, v)
R = sp.Function('R')(u, v)
sub = {w: sig - sp.log(2)/2, k1: sp.log(R), k2: sp.log(R*sp.cos(th)), k3: sp.log(R*sp.sin(th)), b: 0}
r2 = sp.simplify((rhs2.subs(sub)).doit())
target = 6*sp.exp(-2*sig)/R**2*(R*sp.diff(R, u, v) + 2*sp.diff(R, u)*sp.diff(R, v) + sp.exp(2*sig))
print('round case of identity 2, difference:', sp.simplify(r2 - target))

# Singular coefficient across an ingoing leaf {v = c}: jumps of the v-derivatives.
# J[f] stands for [d_v f]; functions continuous across the leaf.
Jw, Jk1, Jk2, Jk3, Jb = sp.symbols('Jw Jk1 Jk2 Jk3 Jb')
# h_ab = [d_v g_ab] computed by linearity in the v-derivatives
reps = {D(w, v): Jw, D(k1, v): Jk1, D(k2, v): Jk2, D(k3, v): Jk3, D(b, v): Jb}
h = sp.zeros(5, 5)
for i in range(5):
    for j in range(5):
        h[i, j] = sp.expand(sp.diff(g[i, j], v)).subs(reps)
# h depends on these symbols only linearly; any remaining terms would be a bug
Y = [sp.expand(sum(gi[1, e]*h[e, d] for e in range(5))) for d in range(5)]
trh = sp.expand(sum(gi[i, j]*h[i, j] for i in range(5) for j in range(5)))
S = sp.zeros(5, 5)
dv = [0, 1, 0, 0, 0]
for i in range(5):
    for j in range(5):
        S[i, j] = sp.simplify(sp.Rational(1, 2)*(dv[i]*Y[j] + Y[i]*dv[j]) - sp.Rational(1, 2)*trh*dv[i]*dv[j])
# claimed: -[tr chi] dv dv + (gam [d_v b]/(4 Omega^2))(dv (dth - b du) + (dth - b du) dv)
form = [-b, 0, 1, 0, 0]
Sc = sp.zeros(5, 5)
for i in range(5):
    for j in range(5):
        Sc[i, j] = -(Jk1 + Jk2 + Jk3)*dv[i]*dv[j] + gam*Jb/(4*W2)*(dv[i]*form[j] + form[i]*dv[j])
print('S_k (ingoing leaf) difference:', sp.simplify(S - Sc))

# outgoing leaf {u = d}: jumps of the u-derivatives
reps_u = {D(w, u): Jw, D(k1, u): Jk1, D(k2, u): Jk2, D(k3, u): Jk3, D(b, u): Jb}
hu = sp.zeros(5, 5)
for i in range(5):
    for j in range(5):
        hu[i, j] = sp.expand(sp.diff(g[i, j], u)).subs(reps_u)
Yu = [sp.expand(sum(gi[0, e]*hu[e, d] for e in range(5))) for d in range(5)]
trhu = sp.expand(sum(gi[i, j]*hu[i, j] for i in range(5) for j in range(5)))
du_ = [1, 0, 0, 0, 0]
Su = sp.zeros(5, 5)
for i in range(5):
    for j in range(5):
        Su[i, j] = sp.simplify(sp.Rational(1, 2)*(du_[i]*Yu[j] + Yu[i]*du_[j]) - sp.Rational(1, 2)*trhu*du_[i]*du_[j])
Suc = sp.zeros(5, 5)
for i in range(5):
    for j in range(5):
        Suc[i, j] = -(Jk1 + Jk2 + Jk3)*du_[i]*du_[j]
print("S'_j (outgoing leaf) difference (claimed -[d_u ln V] du du):", sp.simplify(Su - Suc))
# trace-freeness of S_k (remark): g^{ab} S_ab
print('tr S_k =', sp.simplify(sum(gi[i, j]*Sc[i, j] for i in range(5) for j in range(5))))
