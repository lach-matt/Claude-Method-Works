"""Independent check of the closed form of sec:tl5-formula at the centre c of the worked box: the Ricci tensor of the
metric eq:tl5-metric (printed approximant of the first kind, C = C~) computed directly from the Christoffel symbols in
the coordinates (u, v, x, phi1, phi2), contracted with the frame of def:tl5-residual and multiplied by rho = R^4/sqrt72,
compared with the order-0 enclosures J^ab_0(c) that box.py obtains by the rules (which must contain these values).

sympy for the derivatives of the metric components, mpmath (60 digits) for the numbers.
Run after check_centre.py and box.py: python3 ricci_direct.py
"""
import os, pickle
from fractions import Fraction as Fr
import sympy as sp
import mpmath as mm
import core

mm.mp.dps = 60
HERE = core.HERE
cc = pickle.load(open(os.path.join(HERE, 'cache_centre.pkl'), 'rb'))
Fc = cc['Fc']
C = (Fr(-63, 128), Fr(-1, 128), Fr(1, 256))


def val(F, g):
    q = Fc[(F, g)]
    return mm.mpf(q.numerator) / q.denominator


# chart: t(u) and sigma(v)
a = mm.mpf(1) / 500
xia = -mm.asinh(1500); xib = -mm.asinh(50); hxi = (xib - xia) / 2
t0 = mm.mpf(C[0].numerator) / C[0].denominator
xi0 = xia + (t0 + 1) * hxi
u0 = a * mm.sinh(xi0) - 1
U = sp.Symbol('U')
tfun = (sp.asinh((U + 1) / sp.Rational(1, 500)) - sp.Float(str(xia), 60)) / sp.Float(str(hxi), 60) - 1
t1 = mm.mpf(str(sp.N(sp.diff(tfun, U).subs(U, sp.Float(str(u0), 60)), 60)))
t2 = mm.mpf(str(sp.N(sp.diff(tfun, U, 2).subs(U, sp.Float(str(u0), 60)), 60)))
s1 = mm.mpf(40) / 21
x0 = mm.mpf(C[2].numerator) / C[2].denominator

D = {}
for F in core.FIELDS:
    Ft, Fs, Fx = val(F, (1, 0, 0)), val(F, (0, 1, 0)), val(F, (0, 0, 1))
    Ftt, Fts, Ftx = 2 * val(F, (2, 0, 0)), val(F, (1, 1, 0)), val(F, (1, 0, 1))
    Fss, Fsx, Fxx = 2 * val(F, (0, 2, 0)), val(F, (0, 1, 1)), 2 * val(F, (0, 0, 2))
    D[F] = {'0': val(F, (0, 0, 0)), 'u': t1 * Ft, 'v': s1 * Fs, 'x': Fx, 'uu': t1 ** 2 * Ftt + t2 * Ft,
            'uv': t1 * s1 * Fts, 'ux': t1 * Ftx, 'vv': s1 ** 2 * Fss, 'vx': s1 * Fsx, 'xx': Fxx}

du, dv, dx = sp.symbols('du dv dx')
crd = (du, dv, dx)


def poly(F):
    d = D[F]
    f = lambda k: sp.Float(str(d[k]), 60)
    return (f('0') + f('u') * du + f('v') * dv + f('x') * dx + f('uu') * du ** 2 / 2 + f('uv') * du * dv
            + f('ux') * du * dx + f('vv') * dv ** 2 / 2 + f('vx') * dv * dx + f('xx') * dx ** 2 / 2)


R, m, n, W, s = (poly(F) for F in core.FIELDS)
x = sp.Float(str(x0), 60) + dx
P = (2 * (1 + x) * m - (1 - x) * n) / 3
Q = (2 * (1 - x) * n - (1 + x) * m) / 3
# metric in (u, v, x, phi1, phi2):
# g = -4 e^{2W} du dv + R^2 e^{-2(P+Q)} (dx - (1-x^2) s du)^2 / (4(1-x^2)) + (1/2)R^2(1+x)e^{2P} dphi1^2 + ...
K = R ** 2 * sp.exp(-2 * (P + Q)) / (4 * (1 - x ** 2))
bb = (1 - x ** 2) * s
g = sp.zeros(5, 5)
g[0, 1] = g[1, 0] = -2 * sp.exp(2 * W)
g[0, 0] = K * bb ** 2
g[0, 2] = g[2, 0] = -K * bb
g[2, 2] = K
g[3, 3] = R ** 2 * (1 + x) * sp.exp(2 * P) / 2
g[4, 4] = R ** 2 * (1 - x) * sp.exp(2 * Q) / 2
at0 = {du: 0, dv: 0, dx: 0}


def num(e):
    return mm.mpf(str(sp.N(e.subs(at0), 60)))


G0 = mm.matrix(5, 5); G1 = [[[mm.mpf(0)] * 5 for _ in range(5)] for _ in range(5)]
G2 = [[[[mm.mpf(0)] * 5 for _ in range(5)] for _ in range(5)] for _ in range(5)]
for i in range(5):
    for j in range(5):
        if g[i, j] == 0:
            continue
        G0[i, j] = num(g[i, j])
        for e in range(3):
            de = sp.diff(g[i, j], crd[e])
            G1[e][i][j] = num(de)
            for f in range(3):
                G2[e][f][i][j] = num(sp.diff(de, crd[f]))
Gi = G0 ** -1
# derivative of the inverse: d_e g^{ad} = - g^{ab} d_e g_bc g^{cd}
dGi = []
for e in range(3):
    M = mm.matrix(5, 5)
    for i in range(5):
        for j in range(5):
            M[i, j] = G1[e][i][j]
    dGi.append(-Gi * M * Gi)


def dg(e, i, j):
    return G1[e][i][j] if e < 3 else mm.mpf(0)


def ddg(e, f, i, j):
    return G2[e][f][i][j] if (e < 3 and f < 3) else mm.mpf(0)


N = 5
Gam = [[[sum(Gi[A, d] * (dg(b, d, c) + dg(c, d, b) - dg(d, b, c)) for d in range(N)) / 2 for c in range(N)]
        for b in range(N)] for A in range(N)]
dGam = [[[[mm.mpf(0)] * N for _ in range(N)] for _ in range(N)] for _ in range(N)]   # dGam[e][A][b][c]
for e in range(3):
    for A in range(N):
        for b in range(N):
            for c in range(N):
                dGam[e][A][b][c] = sum(dGi[e][A, d] * (dg(b, d, c) + dg(c, d, b) - dg(d, b, c))
                                       + Gi[A, d] * (ddg(e, b, d, c) + ddg(e, c, d, b) - ddg(e, d, b, c))
                                       for d in range(N)) / 2


def dG(e, A, b, c):
    return dGam[e][A][b][c] if e < 3 else mm.mpf(0)


Ric = mm.matrix(N, N)
for b in range(N):
    for d in range(N):
        Ric[b, d] = (sum(dG(A, A, b, d) for A in range(N)) - sum(dG(d, A, A, b) for A in range(N))
                     + sum(Gam[A][A][e] * Gam[e][b][d] for A in range(N) for e in range(N))
                     - sum(Gam[A][d][e] * Gam[e][A][b] for A in range(N) for e in range(N)))
# frame at the point
Rv, Pv, Qv, Wv, sv = D['R']['0'], None, None, D['W']['0'], D['s']['0']
x0v = x0
m0, n0 = D['m']['0'], D['n']['0']
P0 = (2 * (1 + x0v) * m0 - (1 - x0v) * n0) / 3
Q0 = (2 * (1 - x0v) * n0 - (1 + x0v) * m0) / 3
zeta = mm.log(Rv) - (P0 + Q0) - mm.log(4 * (1 - x0v ** 2)) / 2
Aa = mm.log(Rv) + P0 + mm.log((1 + x0v) / 2) / 2
Bb = mm.log(Rv) + Q0 + mm.log((1 - x0v) / 2) / 2
Om2 = mm.exp(2 * Wv)
b0 = (1 - x0v ** 2) * sv
vec = {
    'l': [0, 1, 0, 0, 0],
    'n': [1 / (2 * Om2), 0, b0 / (2 * Om2), 0, 0],
    'x': [0, 0, mm.exp(-zeta), 0, 0],
    '1': [0, 0, 0, mm.exp(-Aa), 0],
    '2': [0, 0, 0, 0, mm.exp(-Bb)],
}
# frame checks
gg = lambda p, q: sum(vec[p][i] * G0[i, j] * vec[q][j] for i in range(N) for j in range(N))
print('g(l,n) = %s, g(ex,ex) = %s, g(e1,e1) = %s, g(e2,e2) = %s, g(n,n) = %s' % tuple(
    mm.nstr(gg(*pq), 15) for pq in (('l', 'n'), ('x', 'x'), ('1', '1'), ('2', '2'), ('n', 'n'))))
rho = Rv ** 4 / mm.sqrt(72)
direct = {}
for ab in ('ll', 'ln', 'nn', 'lx', 'nx', 'xx', '11', '22'):
    p, q = ab[0], ab[1]
    direct[ab] = rho * sum(vec[p][i] * Ric[i, j] * vec[q][j] for i in range(N) for j in range(N))
# off-frame components that should vanish
for p, q in (('l', '1'), ('n', '2'), ('x', '1'), ('1', '2')):
    print('Ric(e_%s, e_%s) rho = %s' % (p, q, mm.nstr(rho * sum(vec[p][i] * Ric[i, j] * vec[q][j]
                                                              for i in range(N) for j in range(N)), 5)))
B = pickle.load(open(os.path.join(HERE, 'cache_box_outer.pkl'), 'rb'))
for ab, v in direct.items():
    lo, hi = (mm.mpf(t) for t in B['Qc']['f_' + ab][0])
    print('f_%s(c): direct %s   rules interval [%s, %s]  %s' % (ab, mm.nstr(v, 12), mm.nstr(lo, 12), mm.nstr(hi, 12),
                                                              'inside' if lo <= v <= hi else 'OUTSIDE'))
