import sympy as sp

x1,x2,x3,x4 = sp.symbols('x1 x2 x3 x4', real=True)
a, m = sp.symbols('a m', positive=True)
X = [x1,x2,x3,x4]
R2 = x1**2+x2**2+x3**2+x4**2
N = 3  # keep terms up to a^(N-1)

def tr(e, n=N):
    e = sp.expand(e)
    return sp.series(e, a, 0, n).removeO()

# r^2 for A = a J12 : y^2 + (a^2 - R2) y - a^2 (x3^2+x4^2) = 0
y = sp.Rational(1,2)*(R2 - a**2 + sp.sqrt((R2-a**2)**2 + 4*a**2*(x3**2+x4**2)))
y = sp.simplify(tr(y))
print('r^2 =', y)
r = sp.sqrt(y)
# ell components: M/Pi = diag(1/(r^2+a^2),1/(r^2+a^2),1/r^2,1/r^2), (r+A)x = (r x1 + a x2, r x2 - a x1, r x3, r x4)
l1 = (r*x1 + a*x2)/(y + a**2)
l2 = (r*x2 - a*x1)/(y + a**2)
l3 = r*x3/y
l4 = r*x4/y
F = 1 - a**2*(x1**2+x2**2)/(y+a**2)**2
Pi = y*(y+a**2)
H = m*y/(Pi*F)
ls = [tr(l1),tr(l2),tr(l3),tr(l4)]
Hs = tr(H)
k = [sp.Integer(1)] + ls
eta = sp.diag(-1,1,1,1,1)
g = sp.zeros(5,5)
for i in range(5):
    for j in range(5):
        g[i,j] = eta[i,j] + tr(Hs*k[i]*k[j])
ks = [-k[0]] + ls[:]   # eta^{-1} k
ginv = sp.zeros(5,5)
for i in range(5):
    for j in range(5):
        ginv[i,j] = eta[i,j] - tr(Hs*ks[i]*ks[j])
coords = [None] + X
def d(e, mu):
    if mu == 0:
        return sp.Integer(0)
    return sp.diff(e, coords[mu])
gd = g.applyfunc(lambda e: sp.diff(e, a))  # gdot, to order a^1
gd = gd.applyfunc(lambda e: tr(e, 2))
# Christoffel symbols to order a^1
dg = [[[d(g[s,n], mu) for n in range(5)] for s in range(5)] for mu in range(5)]
Gam = [[[None]*5 for _ in range(5)] for _ in range(5)]
for lam in range(5):
    for mu in range(5):
        for nu in range(mu,5):
            e = 0
            for s in range(5):
                if ginv[lam,s] != 0:
                    e += ginv[lam,s]*(dg[mu][s][nu] + dg[nu][s][mu] - dg[s][mu][nu])
            e = tr(sp.Rational(1,2)*e, 2)
            Gam[lam][mu][nu] = e
            Gam[lam][nu][mu] = e
print('christoffels done')
trg = tr(sum(ginv[i,j]*gd[i,j] for i in range(5) for j in range(5)), 2)
Gh = (gd - sp.Rational(1,2)*g*trg).applyfunc(lambda e: tr(e,2))
# (delta k)_nu = - g^{mu al} (d_al k_{mu nu} - Gam^lam_{al mu} k_{lam nu} - Gam^lam_{al nu} k_{mu lam})
w = []
for nu in range(5):
    e = 0
    for mu in range(5):
        for al in range(5):
            if ginv[mu,al] == 0:
                continue
            t = d(Gh[mu,nu], al)
            for lam in range(5):
                t -= Gam[lam][al][mu]*Gh[lam,nu] + Gam[lam][al][nu]*Gh[mu,lam]
            e += ginv[mu,al]*t
    w.append(tr(-2*e, 2))
print('w done')
# grad r = g^{-1}(dr): dr components (0, d_i r)
rr = tr(r, 3)
dr = [sp.Integer(0)] + [tr(sp.diff(rr, xi), 3) for xi in X]
gradr = [tr(sum(ginv[mu,nu]*dr[nu] for nu in range(5)), 2) for mu in range(5)]
wgr = tr(sum(w[mu]*gradr[mu] for mu in range(5)), 2)
c0 = sp.simplify(wgr.subs(a,0))
c1 = sp.simplify(sp.diff(wgr, a).subs(a,0))
print('order a^0 integrand:', c0)
print('order a^1 integrand:', c1)
import pickle
pickle.dump((c0,c1), open('/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/pd0/ell1.pkl','wb'))
