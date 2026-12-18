#!/usr/bin/env python3
"""Check lem:civp-large-frame (a)-(d) and the evolution system of sec:civp-large-frame symbolically.

Metric h = -2 e^{2a} (du dv + dv du) + e^{2b}(dth - B du)^2 on (u, v, th), a, b, B arbitrary functions.
Frame e3 = e^{-a}(d_u + B d_th), e4 = e^{-a} d_v, e1 = e^{-b} d_th.
"""
import sympy as sp

u, v, th = sp.symbols('u v th')
X = [u, v, th]
al = sp.Function('alpha')(u, v, th)
be = sp.Function('beta')(u, v, th)
B = sp.Function('b')(u, v, th)

h = sp.Matrix([[sp.exp(2*be)*B**2, -2*sp.exp(2*al), -sp.exp(2*be)*B],
               [-2*sp.exp(2*al), 0, 0],
               [-sp.exp(2*be)*B, 0, sp.exp(2*be)]])
hi = sp.simplify(h.inv())
n = 3
Gam = [[[sp.simplify(sum(hi[c, d]*(sp.diff(h[d, a], X[b]) + sp.diff(h[d, b], X[a]) - sp.diff(h[a, b], X[d]))
                         for d in range(n))/2) for b in range(n)] for a in range(n)] for c in range(n)]

def vec(*comps):
    return sp.Matrix(comps)

e3 = sp.exp(-al)*vec(1, 0, B)
e4 = sp.exp(-al)*vec(0, 1, 0)
e1 = sp.exp(-be)*vec(0, 0, 1)
E = {3: e3, 4: e4, 1: e1}

def ip(Xv, Yv):
    return sp.simplify((Xv.T*h*Yv)[0, 0])

def nab(Xv, Yv):
    out = []
    for c in range(n):
        s = sum(Xv[a]*sp.diff(Yv[c], X[a]) for a in range(n))
        s += sum(Gam[c][a][b]*Xv[a]*Yv[b] for a in range(n) for b in range(n))
        out.append(s)
    return sp.Matrix(out)

def der(Xv, F):
    return sum(Xv[a]*sp.diff(F, X[a]) for a in range(n))

# products
for i in (1, 3, 4):
    for j in (1, 3, 4):
        print('h(e%d,e%d) =' % (i, j), ip(E[i], E[j]))

chi = ip(nab(e1, e4), e1)
chib = ip(nab(e1, e3), e1)
eta = ip(e1, nab(e3, e4))/2
etab = ip(e1, nab(e4, e3))/2
om = ip(e3, nab(e4, e4))/4
omb = ip(e4, nab(e3, e3))/4
zeta = ip(nab(e1, e4), e3)/2

Z = lambda e: sp.simplify(e)
print('(a) chi    :', Z(chi - der(e4, be)))
print('(a) chib   :', Z(chib - (der(e3, be) + sp.exp(-al)*sp.diff(B, th))))
print('(a) om     :', Z(om + der(e4, al)/2))
print('(a) omb    :', Z(omb + der(e3, al)/2))
print('(a) zeta   :', Z(zeta + sp.exp(be - 2*al)*sp.diff(B, v)/4))
print('(a) eta    :', Z(eta - (zeta + der(e1, al))))
print('(a) etab   :', Z(etab - (-zeta + der(e1, al))))

# connection table
tab = {
    (4, 4): -2*om*e4, (4, 3): 2*om*e3 + 2*etab*e1, (4, 1): etab*e4,
    (3, 3): -2*omb*e3, (3, 4): 2*omb*e4 + 2*eta*e1, (3, 1): eta*e3,
    (1, 4): chi*e1 - zeta*e4, (1, 3): chib*e1 + zeta*e3, (1, 1): chi*e3/2 + chib*e4/2,
}
for (i, j), val in tab.items():
    d = sp.simplify(nab(E[i], E[j]) - val)
    print('table nabla_%d e%d :' % (i, j), list(d))

# Riemann: R(X,Y)Z = nab_X nab_Y Z - nab_Y nab_X Z - nab_[X,Y] Z
def bracket(Xv, Yv):
    return sp.Matrix([der(Xv, Yv[c]) - der(Yv, Xv[c]) for c in range(n)])

def Riem(Xv, Yv, Zv):
    return nab(Xv, nab(Yv, Zv)) - nab(Yv, nab(Xv, Zv)) - nab(bracket(Xv, Yv), Zv)

def Ric(Xv, Yv):
    return sp.simplify(ip(Riem(e1, Xv, Yv), e1) - ip(Riem(e3, Xv, Yv), e4)/2 - ip(Riem(e4, Xv, Yv), e3)/2)

# Cross-check frame Ricci against coordinate Ricci
Ric_coord = sp.zeros(n, n)
for b_ in range(n):
    for d in range(n):
        s = 0
        for c in range(n):
            s += sp.diff(Gam[c][b_][d], X[c]) - sp.diff(Gam[c][b_][c], X[d])
            for e in range(n):
                s += Gam[c][c][e]*Gam[e][b_][d] - Gam[c][d][e]*Gam[e][b_][c]
        Ric_coord[b_, d] = s
def RicC(Xv, Yv):
    return (Xv.T*Ric_coord*Yv)[0, 0]

R = {}
for i in (1, 3, 4):
    for j in (1, 3, 4):
        R[(i, j)] = sp.simplify(RicC(E[i], E[j]))
print('frame Ric formula vs coordinate Ric (44,34,11,41):',
      [sp.simplify(Ric(E[i], E[j]) - R[(i, j)]) for (i, j) in [(4, 4), (3, 4), (1, 1), (4, 1)]])

checks = {
 'F1': der(e4, chi) - (-chi**2 - 2*om*chi - R[(4, 4)]),
 'F2': der(e4, eta) - (-R[(4, 1)] - chi*(eta - etab)),
 'F3': der(e3, om) - (2*om*omb + etab**2/2 - eta*etab + (R[(3, 4)] + R[(1, 1)])/4),
 'F4': der(e3, chi) - (2*der(e1, eta) + 2*eta**2 + 2*omb*chi - chi*chib + R[(1, 1)]),
 'F5': der(e3, eta) - (R[(3, 1)] - 2*chib*eta - 4*der(e1, omb) - 2*omb*(eta + etab)),
 # images under the exchange e3<->e4, chi<->chib, eta<->etab, om<->omb, zeta<->-zeta
 "F1'": der(e3, chib) - (-chib**2 - 2*omb*chib - R[(3, 3)]),
 "F2'": der(e3, etab) - (-R[(3, 1)] - chib*(etab - eta)),
 "F3'": der(e4, omb) - (2*omb*om + eta**2/2 - etab*eta + (R[(4, 3)] + R[(1, 1)])/4),
 "F4'": der(e4, chib) - (2*der(e1, etab) + 2*etab**2 + 2*om*chib - chib*chi + R[(1, 1)]),
 "F5'": der(e4, etab) - (R[(4, 1)] - 2*chi*etab - 4*der(e1, om) - 2*om*(etab + eta)),
}
for k, val in checks.items():
    print(k, sp.simplify(sp.expand(val)))

# (c) box
F = sp.Function('F')(u, v, th)
sqrtdet = sp.sqrt(sp.simplify(-h.det()))
box = sum(sp.diff(sqrtdet*sum(hi[a, b_]*sp.diff(F, X[b_]) for b_ in range(n)), X[a]) for a in range(n))/sqrtdet
rhs = -der(e3, der(e4, F)) + der(e1, der(e1, F)) + (2*omb - chib/2)*der(e4, F) - chi/2*der(e3, F) + 2*eta*der(e1, F)
rhs_im = -der(e4, der(e3, F)) + der(e1, der(e1, F)) + (2*om - chi/2)*der(e3, F) - chib/2*der(e4, F) + 2*etab*der(e1, F)
print('(c) box     :', sp.simplify(box - rhs))
print('(c) box img :', sp.simplify(box - rhs_im))
q = sp.Function('q')(u, v, th)
def div_q_grad(coord_index):
    gradvec = [hi[a, coord_index] for a in range(n)]
    return sum(sp.diff(sqrtdet*q*gradvec[a], X[a]) for a in range(n))/sqrtdet
print('(c) div dv  :', sp.simplify(div_q_grad(1) - (-sp.exp(-al)*(der(e3, q) + chib*q)/2)))
print('(c) div du  :', sp.simplify(div_q_grad(0) - (-sp.exp(-al)*(der(e4, q) + chi*q)/2)))
# commutators used in the evolution system
Fv = F
print('[e4,e1]F    :', sp.simplify(der(e4, der(e1, Fv)) - der(e1, der(e4, Fv)) - ((eta + etab)/2*der(e4, Fv) - chi*der(e1, Fv))))
print('[e3,e1]F    :', sp.simplify(der(e3, der(e1, Fv)) - der(e1, der(e3, Fv)) - ((eta + etab)/2*der(e3, Fv) - chib*der(e1, Fv))))
print('[e4,e3]F    :', sp.simplify(der(e4, der(e3, Fv)) - der(e3, der(e4, Fv)) - (2*om*der(e3, Fv) - 2*omb*der(e4, Fv) - 4*zeta*der(e1, Fv))))
# The K identity: Ric_34 + Ric_11 = K/2, K = h(R(e3,e4)e4, e3)
K = ip(Riem(e3, e4, e4), e3)
print('Ric34+Ric11-K/2 :', sp.simplify(R[(3, 4)] + R[(1, 1)] - K/2))
print('Ric11 - h(R(e3,e1)e4,e1):', sp.simplify(R[(1, 1)] - ip(Riem(e3, e1, e4), e1)))
print('Ric44 - h(R(e1,e4)e4,e1):', sp.simplify(R[(4, 4)] - ip(Riem(e1, e4, e4), e1)))
print('Ric41 + h(R(e4,e3)e4,e1)/2:', sp.simplify(R[(4, 1)] + ip(Riem(e4, e3, e4), e1)/2))
