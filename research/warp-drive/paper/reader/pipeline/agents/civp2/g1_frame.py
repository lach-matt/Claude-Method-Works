"""G1: double-null frame formalism for the 2+1 metric
h = -2 e^{2a} (du dv + dv du) + e^{2c} (dth - b du)^2.
Frame: e3 = e^{-a}(d_u + b d_th), e4 = e^{-a} d_v, e1 = e^{-c} d_th.
"""
import sympy as sp

u, v, th = sp.symbols('u v th')
X = [u, v, th]
a = sp.Function('a')(u, v, th)
c = sp.Function('c')(u, v, th)
b = sp.Function('b')(u, v, th)
Om = sp.exp(a)
gam = sp.exp(2*c)

h = sp.Matrix([[gam*b**2, -2*Om**2, -gam*b],
               [-2*Om**2, 0, 0],
               [-gam*b, 0, gam]])
hinv = sp.simplify(h.inv())

# Christoffel symbols Gamma[k][i][j] = Gamma^k_{ij}
Gam = [[[sp.simplify(sum(hinv[k, l]*(sp.diff(h[l, i], X[j]) + sp.diff(h[l, j], X[i]) - sp.diff(h[i, j], X[l]))
                         for l in range(3))/2) for j in range(3)] for i in range(3)] for k in range(3)]

e3 = sp.Matrix([sp.exp(-a), 0, sp.exp(-a)*b])
e4 = sp.Matrix([0, sp.exp(-a), 0])
e1 = sp.Matrix([0, 0, sp.exp(-c)])
E = {'3': e3, '4': e4, '1': e1}


def ip(V, W):
    return sp.simplify((V.T*h*W)[0, 0])


def nabla(V, W):
    """nabla_V W, components."""
    res = []
    for k in range(3):
        s = sum(V[i]*sp.diff(W[k], X[i]) for i in range(3))
        s += sum(V[i]*Gam[k][i][j]*W[j] for i in range(3) for j in range(3))
        res.append(s)
    return sp.Matrix(res)


def der(V, f):
    return sum(V[i]*sp.diff(f, X[i]) for i in range(3))


# normalisation checks
assert sp.simplify(ip(e3, e3)) == 0
assert sp.simplify(ip(e4, e4)) == 0
assert sp.simplify(ip(e3, e4) + 2) == 0
assert sp.simplify(ip(e1, e1) - 1) == 0
assert sp.simplify(ip(e1, e3)) == 0 and sp.simplify(ip(e1, e4)) == 0

chi = sp.simplify(ip(nabla(e1, e4), e1))
chib = sp.simplify(ip(nabla(e1, e3), e1))
eta = sp.simplify(sp.Rational(1, 2)*ip(e1, nabla(e3, e4)))
etab = sp.simplify(sp.Rational(1, 2)*ip(e1, nabla(e4, e3)))
om = sp.simplify(sp.Rational(1, 4)*ip(e3, nabla(e4, e4)))
omb = sp.simplify(sp.Rational(1, 4)*ip(e4, nabla(e3, e3)))
zeta = sp.simplify(sp.Rational(1, 2)*ip(nabla(e1, e4), e3))
xi = sp.simplify(ip(nabla(e4, e4), e1))
xib = sp.simplify(ip(nabla(e3, e3), e1))
print('chi =', chi)
print('chib =', chib)
print('eta =', eta)
print('etab =', etab)
print('om =', om)
print('omb =', omb)
print('zeta =', zeta)
print('xi, xib =', xi, xib)

# relations
print('om + 1/2 e4 a =', sp.simplify(om + der(e4, a)/2))
print('omb + 1/2 e3 a =', sp.simplify(omb + der(e3, a)/2))
print('eta - zeta - e1 a =', sp.simplify(eta - zeta - der(e1, a)))
print('etab + zeta - e1 a =', sp.simplify(etab + zeta - der(e1, a)))
print('chi - e4 c =', sp.simplify(chi - der(e4, c)))
print('chib - (e3 c + e^{-a} d_th b) =', sp.simplify(chib - der(e3, c) - sp.exp(-a)*sp.diff(b, th)))
print('d_v b + 4 Om^2 gam^{-1/2} zeta =', sp.simplify(sp.diff(b, v) + 4*Om**2*sp.exp(-c)*zeta))

# Riemann tensor R^r_{s m n} = d_m Gam^r_{n s} - d_n Gam^r_{m s} + Gam^r_{m l} Gam^l_{n s} - Gam^r_{n l} Gam^l_{m s}
def Riem_up(r, s, m, n):
    t = sp.diff(Gam[r][n][s], X[m]) - sp.diff(Gam[r][m][s], X[n])
    t += sum(Gam[r][m][l]*Gam[l][n][s] - Gam[r][n][l]*Gam[l][m][s] for l in range(3))
    return t

Rup = [[[[Riem_up(r, s, m, n) for n in range(3)] for m in range(3)] for s in range(3)] for r in range(3)]
Ric = sp.Matrix(3, 3, lambda s, n: sp.simplify(sum(Rup[r][s][r][n] for r in range(3))))


def Ricf(V, W):
    return sp.simplify((V.T*Ric*W)[0, 0])


R44 = Ricf(e4, e4); R33 = Ricf(e3, e3); R34 = Ricf(e3, e4)
R41 = Ricf(e4, e1); R31 = Ricf(e3, e1); R11 = Ricf(e1, e1)

# check the transport equations (Luk ordering), with Ricci for the curvature
checks = {
    'e4 chi': der(e4, chi) - (-chi**2 - 2*om*chi - R44),
    'e3 chib': der(e3, chib) - (-chib**2 - 2*omb*chib - R33),
}
for k, val in checks.items():
    print(k, sp.simplify(val))

import pickle
sp.srepr  # noqa
store = dict(chi=chi, chib=chib, eta=eta, etab=etab, om=om, omb=omb, zeta=zeta,
             R44=R44, R33=R33, R34=R34, R41=R41, R31=R31, R11=R11)
with open('/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/civp2/g1.pkl', 'wb') as fh:
    pickle.dump({k: sp.srepr(val) for k, val in store.items()}, fh)
print('saved')
