# Singular part of Ric across {v=c} and {u=c}: coefficient of delta = [Gamma^l_bd] - delta^l_d [Gamma^a_ab] (l the
# transverse coordinate), where [.] is linear in the jumps of the transverse first derivatives of the metric functions.
import sympy as sp
u, v, th, p1, p2 = sp.symbols('u v theta phi1 phi2', real=True)
X = [u, v, th, p1, p2]
names = ['w', 'k1', 'k2', 'k3', 'b']
F = {n: sp.Function(n)(u, v, th) for n in names}
w, k1, k2, k3, b = [F[n] for n in names]
Om2 = sp.exp(2*w); gam = sp.exp(2*k1)
g = sp.zeros(5, 5)
g[0, 1] = g[1, 0] = -2*Om2; g[0, 0] = gam*b**2; g[0, 2] = g[2, 0] = -gam*b; g[2, 2] = gam
g[3, 3] = sp.exp(2*k2); g[4, 4] = sp.exp(2*k3)
gi = sp.simplify(g.inv())
J = {n: sp.Symbol('J_'+n) for n in names}   # jumps of transverse derivatives
def Gam(a, m, n):
    return sum(gi[a, c]*(sp.diff(g[c, m], X[n]) + sp.diff(g[c, n], X[m]) - sp.diff(g[m, n], X[c])) for c in range(5))/2
def jump(expr, l):
    # linear part in the transverse derivatives d_l f, replaced by their jumps
    e = expr
    reps = {sp.Derivative(F[n], X[l]): J[n] for n in names}
    e = e.subs(reps)
    return sp.expand(sum(sp.diff(e, J[n])*J[n] for n in names))
for l, lab in [(1, 'v-leaf'), (0, 'u-leaf')]:
    S = sp.zeros(5, 5)
    tr = [jump(sum(Gam(a, a, bb) for a in range(5)), l) for bb in range(5)]
    for bb in range(5):
        for d in range(5):
            S[bb, d] = sp.simplify(jump(Gam(l, bb, d), l) - (tr[bb] if d == l else 0))
    print(lab)
    for bb in range(5):
        for d in range(bb, 5):
            if S[bb, d] != 0:
                print('  ', X[bb], X[d], S[bb, d])
