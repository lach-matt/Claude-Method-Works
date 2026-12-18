# Ricci tensor of the chapter-83 double-null metric and checks of the Tier 1 formulas and the shell identities.
import sympy as sp
u, v, th, p1, p2 = sp.symbols('u v theta phi1 phi2', real=True)
X = [u, v, th, p1, p2]
w = sp.Function('w')(u, v, th)     # ln Omega
k1 = sp.Function('k1')(u, v, th)   # (1/2) ln gamma
k2 = sp.Function('k2')(u, v, th)   # A_c
k3 = sp.Function('k3')(u, v, th)   # A_s
b = sp.Function('b')(u, v, th)
Om2 = sp.exp(2*w); gam = sp.exp(2*k1)
g = sp.zeros(5, 5)
g[0, 1] = g[1, 0] = -2*Om2
g[0, 0] = gam*b**2
g[0, 2] = g[2, 0] = -gam*b
g[2, 2] = gam
g[3, 3] = sp.exp(2*k2)
g[4, 4] = sp.exp(2*k3)
gi = sp.simplify(g.inv())
def d(e, i): return sp.diff(e, X[i])
Gam = [[[0]*5 for _ in range(5)] for _ in range(5)]
for a in range(5):
    for m in range(5):
        for n in range(m, 5):
            s = sum(gi[a, c]*(d(g[c, m], n) + d(g[c, n], m) - d(g[m, n], c)) for c in range(5) if gi[a, c] != 0)
            Gam[a][m][n] = Gam[a][n][m] = sp.simplify(s/2)
def ric(m, n):
    s = 0
    for a in range(5):
        s += d(Gam[a][m][n], a) - d(Gam[a][m][a], n)
        for c in range(5):
            s += Gam[a][a][c]*Gam[c][m][n] - Gam[a][n][c]*Gam[c][m][a]
    return s
Ric = {}
for (m, n) in [(0,0),(0,1),(1,1),(0,2),(1,2),(2,2),(3,3),(4,4)]:
    Ric[(m, n)] = ric(m, n)
# frame: Lb = d_u + b d_th
def RicV(Y, Z):
    return sum(Y[i]*Z[j]*(Ric.get((min(i,j),max(i,j)), 0)) for i in range(5) for j in range(5))
Lb = [1, 0, b, 0, 0]; Dv = [0, 1, 0, 0, 0]; Dth = [0, 0, 1, 0, 0]; K1 = [0,0,0,1,0]; K2 = [0,0,0,0,1]
def LbD(f): return sp.diff(f, u) + b*sp.diff(f, th)
V = sp.exp(k1 + k2 + k3)
eta = sp.diff(w, th); zeta = gam/(4*Om2)*sp.diff(b, v)
chi = [sp.diff(k, v) for k in (k1, k2, k3)]
chib = [LbD(k1) + sp.diff(b, th), LbD(k2), LbD(k3)]
trchi = sum(chi); trchib = sum(chib)
def box(f):
    return (-sp.exp(-2*w)*(sp.diff(LbD(f), v) + sp.Rational(1,2)*(trchib*sp.diff(f, v) + trchi*LbD(f) - sp.diff(b, v)*sp.diff(f, th)))
            + 1/(Om2*V)*sp.diff(Om2*V/gam*sp.diff(f, th), th))
checks = {}
checks['K1K1'] = RicV(K1, K1) - (-sp.exp(2*k2)*box(k2))
checks['K2K2'] = RicV(K2, K2) - (-sp.exp(2*k3)*box(k3))
Ethth = (gam/Om2*(sp.diff(chib[0], v) + sp.Rational(1,2)*(trchi*chib[0] + chi[0]*trchib)
         - sp.Rational(1,2)*sp.exp(-k1)*sp.diff(sp.exp(k1)*sp.diff(b, v), th)) - gam**2/(8*Om2**2)*sp.diff(b, v)**2
         - sum(sp.diff(k, th, 2) + sp.diff(k, th)**2 - sp.diff(k1, th)*sp.diff(k, th) for k in (k2, k3))
         - 2*(sp.diff(eta, th) + eta**2 - sp.diff(k1, th)*eta))
checks['thth'] = RicV(Dth, Dth) - Ethth
ELv = (-2*sp.diff(LbD(w), v) - sp.diff(trchib, v) - sum(c*cb for c, cb in zip(chi, chib))
       + 1/(2*Om2*V)*sp.diff(Om2*V*sp.diff(b, v), th) - gam/(4*Om2)*sp.diff(b, v)**2
       + 1/V*sp.diff(V/gam*sp.diff(Om2, th), th))
checks['Lv'] = RicV(Lb, Dv) - ELv
rb = ((eta + sp.diff(k2, th) + sp.diff(k3, th))*chib[0] + (chib[1] + chib[2])*eta - sp.diff(LbD(w), th)
      - sum(sp.diff(k, th)*cb + sp.diff(cb, th) for k, cb in zip((k2, k3), chib[1:])))
ELth = -gam/(4*Om2)*(LbD(sp.diff(b, v)) + (LbD(sp.log(gam**sp.Rational(3,2)*sp.exp(k2 + k3)/Om2)) + 2*sp.diff(b, th))*sp.diff(b, v)) + rb
checks['Lth'] = RicV(Lb, Dth) - ELth
ELL = sum(-LbD(cb) - cb**2 + 2*LbD(w)*cb for cb in chib)
checks['LL'] = RicV(Lb, Lb) - ELL
# cone formulas (lem:loc-cone-equations)
Evv = sum(-sp.diff(k, v, 2) - sp.diff(k, v)**2 + 2*sp.diff(w, v)*sp.diff(k, v) for k in (k1, k2, k3))
checks['vv'] = RicV(Dv, Dv) - Evv
r = ((eta + sp.diff(k2, th) + sp.diff(k3, th))*chi[0] + (chi[1] + chi[2])*eta - sp.diff(eta, v)
     - sum(sp.diff(k, th)*sp.diff(k, v) + sp.diff(k, v, th) for k in (k2, k3)))
Evth = gam/(4*Om2)*(sp.diff(b, v, 2) + sp.diff(sp.log(gam**sp.Rational(3,2)*sp.exp(k2 + k3)/Om2), v)*sp.diff(b, v)) + r
checks['vth'] = RicV(Dv, Dth) - Evth
for k, e in checks.items():
    print(k, sp.simplify(sp.expand(e)))
# Angular-trace identity: Om2*V*(gam^-1 Ric(th,th) + sum e^{-2k} Ric(K,K)) = Lb(dv V) + (dth b) dv V + 1/2 dth(V dv b)
#   - gam V/(8 Om2) (dv b)^2 + Om2 V A, A free of u- and v-derivatives.
trace = Om2*V*(RicV(Dth, Dth)/gam + sp.exp(-2*k2)*RicV(K1, K1) + sp.exp(-2*k3)*RicV(K2, K2))
main = LbD(sp.diff(V, v)) + sp.diff(b, th)*sp.diff(V, v) + sp.Rational(1,2)*sp.diff(V*sp.diff(b, v), th) - gam*V/(8*Om2)*sp.diff(b, v)**2
A = sp.simplify(sp.expand((trace - main)/(Om2*V)))
print('A =', A)
derivs = [dd for dd in A.atoms(sp.Derivative)]
print('derivatives in A:', set(tuple(x for x in dd.variables) for dd in derivs))
