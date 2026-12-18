"""Independent end-to-end check of the meaning of the tables: the residual f_ab = rho Ric[g](e_a, e_b) of the printed
approximant (C = C~) at a point of G, computed directly from the metric eq:tl5-metric by the coordinate formula for
the Ricci tensor (sympy, on second-order Taylor polynomials of the fields), and compared with the interval the
rules give at that point.  Usage: python3 ricci_direct.py work/tables.pkl work/points_out.pkl KIND p q r"""
import sys, os, pickle
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import mpmath as mp
import sympy as sp
from cheb import all_derivs, gfact
mp.mp.dps = 50
T = pickle.load(open(sys.argv[1], 'rb')); P = pickle.load(open(sys.argv[2], 'rb'))['out']
kind, p, q, r = map(int, sys.argv[3:7])
t0 = mp.mpf(2 * p - 23) / 24; s0 = mp.mpf(2 * q - 23) / 24
c = 1 - mp.cos(mp.pi / 32); d = [c * mp.mpf(1.5) ** k for k in range(10)] + [mp.mpf(1) / 4]
xs = [-1 + (d[k] + d[k + 1]) / 2 for k in range(10)] + [mp.mpf(-3) / 4 + (2 * j + 1) * mp.mpf(3) / 32 for j in range(8)] \
     + [1 - (d[k] + d[k + 1]) / 2 for k in range(9, -1, -1)]
x0 = xs[r]
def cheb(n, x):
    v = [mp.mpf(1), x]
    for i in range(2, n + 1): v.append(2 * x * v[-1] - v[-2])
    return v[:n + 1]
Tt, Ts, Tx = cheb(24, t0), cheb(30, s0), cheb(15, x0)
DEL = [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1), (2, 0, 0), (1, 1, 0), (1, 0, 1), (0, 2, 0), (0, 1, 1), (0, 0, 2)]
val = {}
for F in 'RmnWs':
    ders = all_derivs(T['coef'][(kind, F)], 2)
    for dl in DEL:
        C = ders[dl]
        s = mp.mpf(0)
        for i in range(25):
            for j in range(31):
                row = C[i, j]
                s += Tt[i] * Ts[j] * mp.fsum(mp.mpf(int(row[k])) * Tx[k] for k in range(16))
        val[(F, dl)] = s / mp.mpf(10) ** 18          # the derivative d^delta F in (t, sigma, x)
# chain rule to (u, v, x): t = (xi - xi_a)/h - 1, xi = arsinh((u + 1)/a), sigma = (40 v - 43)/21
a = mp.mpf(1) / 500; xia = -mp.asinh(1500); xib = -mp.asinh(50); h = (xib - xia) / 2
xi = xia + (t0 + 1) * h
phi1 = 1 / (a * h * mp.cosh(xi)); phi2 = -phi1 ** 2 * h * mp.tanh(xi)
k40 = mp.mpf(40) / 21
J = {}
for F in 'RmnWs':
    g = lambda dl: val[(F, dl)]
    J[F] = {'0': g((0, 0, 0)), 'u': phi1 * g((1, 0, 0)), 'v': k40 * g((0, 1, 0)), 'x': g((0, 0, 1)),
            'uu': phi1 ** 2 * g((2, 0, 0)) + phi2 * g((1, 0, 0)), 'uv': k40 * phi1 * g((1, 1, 0)),
            'vv': k40 ** 2 * g((0, 2, 0)), 'ux': phi1 * g((1, 0, 1)), 'vx': k40 * g((0, 1, 1)), 'xx': g((0, 0, 2))}
# metric on second-order Taylor polynomials in the offsets (U, V, Y) from the point
U, V, Y, X0 = sp.symbols('U V Y X0')
crd = [U, V, Y]
def taylor(F):
    j = {k: sp.Float(mp.nstr(v, 45), 45) for k, v in J[F].items()}
    return (j['0'] + j['u'] * U + j['v'] * V + j['x'] * Y + (j['uu'] * U ** 2 + 2 * j['uv'] * U * V + j['vv'] * V ** 2
            + 2 * j['ux'] * U * Y + 2 * j['vx'] * V * Y + j['xx'] * Y ** 2) / 2)
Rf, mf, nf, Wf, sf = [taylor(F) for F in 'RmnWs']
xx = sp.Float(mp.nstr(x0, 45), 45) + Y
Pf = (2 * (1 + xx) * mf - (1 - xx) * nf) / 3; Qf = (2 * (1 - xx) * nf - (1 + xx) * mf) / 3
# coordinates (u, v, x, phi1, phi2); metric independent of the phis
g = sp.zeros(5, 5)
Om2 = sp.exp(2 * Wf)
gxx = Rf ** 2 * sp.exp(-2 * (Pf + Qf)) / (4 * (1 - xx ** 2))
bb = (1 - xx ** 2) * sf
g[0, 1] = g[1, 0] = -2 * Om2
g[2, 2] = gxx; g[0, 2] = g[2, 0] = -gxx * bb; g[0, 0] = gxx * bb ** 2
g[3, 3] = Rf ** 2 * (1 + xx) * sp.exp(2 * Pf) / 2; g[4, 4] = Rf ** 2 * (1 - xx) * sp.exp(2 * Qf) / 2
X = [U, V, Y, None, None]
def dg(i, j, k):
    return sp.diff(g[i, j], X[k]) if X[k] is not None else sp.Integer(0)
at0 = {U: 0, V: 0, Y: 0}
num = lambda e: mp.mpf(str(sp.N(e.subs(at0), 40)))
gi = g.subs(at0)
gnum = mp.matrix(5, 5)
for i in range(5):
    for j in range(5): gnum[i, j] = num(g[i, j])
ginv = gnum ** -1
# first and second derivatives at the point
d1 = {}; d2 = {}
for i in range(5):
    for j in range(i, 5):
        for k in range(3):
            e = sp.diff(g[i, j], X[k])
            d1[(i, j, k)] = d1[(j, i, k)] = num(e)
            for l in range(k, 3):
                v2 = num(sp.diff(e, X[l]))
                for (a1, b1) in ((i, j), (j, i)):
                    d2[(a1, b1, k, l)] = d2[(a1, b1, l, k)] = v2
D1 = lambda i, j, k: d1.get((i, j, k), mp.mpf(0)) if k < 3 else mp.mpf(0)
D2 = lambda i, j, k, l: d2.get((i, j, k, l), mp.mpf(0)) if (k < 3 and l < 3) else mp.mpf(0)
# Christoffel symbols of the first kind and their derivatives
G1 = lambda a, b, c: (D1(a, b, c) + D1(a, c, b) - D1(b, c, a)) / 2            # Gamma_{a b c} = g_{a d}Gamma^d_{bc}
dG1 = lambda a, b, c, e: (D2(a, b, c, e) + D2(a, c, b, e) - D2(b, c, a, e)) / 2
Gam = [[[mp.fsum(ginv[a, dd] * G1(dd, b, c) for dd in range(5)) for c in range(5)] for b in range(5)] for a in range(5)]
# d_e Gamma^a_{bc} = d_e(g^{ad}) G1_{dbc} + g^{ad} d_e G1_{dbc};  d_e g^{ad} = -g^{ap} d_e g_{pq} g^{qd}
def dginv(a, dd, e):
    return -mp.fsum(ginv[a, pp] * D1(pp, qq, e) * ginv[qq, dd] for pp in range(5) for qq in range(5))
def dGam(a, b, c, e):
    return mp.fsum(dginv(a, dd, e) * G1(dd, b, c) + ginv[a, dd] * dG1(dd, b, c, e) for dd in range(5))
def Ric(b, c):
    s = mp.fsum(dGam(a, b, c, a) for a in range(5)) - mp.fsum(dGam(a, b, a, c) for a in range(5))
    s += mp.fsum(Gam[a][a][e] * Gam[e][b][c] for a in range(5) for e in range(5))
    s -= mp.fsum(Gam[a][c][e] * Gam[e][b][a] for a in range(5) for e in range(5))
    return s
Ricm = mp.matrix(5, 5)
for b in range(5):
    for c in range(b, 5):
        Ricm[b, c] = Ricm[c, b] = Ric(b, c)
R0 = J['R']['0']; om2 = mp.exp(2 * J['W']['0']); b0 = (1 - x0 ** 2) * J['s']['0']
S0 = ((1 + x0) * J['m']['0'] + (1 - x0) * J['n']['0']) / 3
P0 = (2 * (1 + x0) * J['m']['0'] - (1 - x0) * J['n']['0']) / 3; Q0 = (2 * (1 - x0) * J['n']['0'] - (1 + x0) * J['m']['0']) / 3
zeta = mp.log(R0) - S0 - mp.log(4 * (1 - x0 ** 2)) / 2
A0 = mp.log(R0) + P0 + mp.log((1 + x0) / 2) / 2; B0 = mp.log(R0) + Q0 + mp.log((1 - x0) / 2) / 2
el = [0, 1, 0, 0, 0]; en = [1 / (2 * om2), 0, b0 / (2 * om2), 0, 0]; ex = [0, 0, mp.exp(-zeta), 0, 0]
e1 = [0, 0, 0, mp.exp(-A0), 0]; e2 = [0, 0, 0, 0, mp.exp(-B0)]
G = lambda X1, X2: mp.fsum(X1[i] * gnum[i, j] * X2[j] for i in range(5) for j in range(5))
print('frame products: g(l,n) =', mp.nstr(G(el, en), 12), ' g(ex,ex) =', mp.nstr(G(ex, ex), 12),
      ' g(e1,e1) =', mp.nstr(G(e1, e1), 12), ' g(e2,e2) =', mp.nstr(G(e2, e2), 12))
rho = R0 ** 4 / mp.sqrt(72)
Rc = lambda X1, X2: mp.fsum(X1[i] * Ricm[i, j] * X2[j] for i in range(5) for j in range(5))
frame = dict(ll=(el, el), ln=(el, en), nn=(en, en), lx=(el, ex), nx=(en, ex), xx=(ex, ex), **{'11': (e1, e1), '22': (e2, e2)})
ABS = ['ll', 'ln', 'nn', 'lx', 'nx', 'xx', '11', '22']
ok = True
for i, ab in enumerate(ABS):
    f = rho * Rc(*frame[ab])
    lo = P[kind]['lo'][i, p, q, r]; hi = P[kind]['hi'][i, p, q, r]
    inside = lo <= f <= hi
    ok &= inside
    print('%s direct %.12e   rules interval [%.12e, %.12e]  inside: %s' % (ab, float(f), lo, hi, inside))
others = [Rc(el, e1), Rc(ex, e1), Rc(e1, e2), Rc(en, e2)]
print('components that should vanish (max abs):', mp.nstr(max(abs(z) for z in others), 5))
print('ALL INSIDE' if ok else 'NOT ALL INSIDE')
