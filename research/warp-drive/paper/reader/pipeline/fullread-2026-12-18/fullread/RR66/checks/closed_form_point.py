"""The closed form of sec:tl5-formula evaluated with point inputs (the printed approximant, C = C~, no epsilon_0)
against the Ricci tensor computed directly from the metric, at the centre of the worked box and at a second point
where b = (1 - x^2) s is larger. Agreement to many digits checks every term of the closed form at these points,
and the implementation of box.py that redoes the worked box.

Run: python3 closed_form_point.py
"""
import os, pickle
from fractions import Fraction as Fr
import sympy as sp
import mpmath as mm
from mpmath import iv
import core, box

mm.mp.dps = 60
D = core.load(7)
g4 = core.multis(0, 5)   # evaluate() builds jets of order 3, which use |gamma| <= 5


def direct(C, Fc):
    def val(F, g):
        q = Fc[(F, g)]
        return mm.mpf(q.numerator) / q.denominator
    a = mm.mpf(1) / 500
    xia = -mm.asinh(1500); xib = -mm.asinh(50); hxi = (xib - xia) / 2
    t0 = mm.mpf(C[0].numerator) / C[0].denominator
    xi0 = xia + (t0 + 1) * hxi
    # t(u) = (asinh((u+1)/a) - xia)/hxi - 1: t' = 1/(hxi sqrt(a^2 + (u+1)^2)), t'' = -(u+1)/(hxi (a^2+(u+1)^2)^(3/2))
    up1 = a * mm.sinh(xi0)
    t1 = 1 / (hxi * mm.sqrt(a ** 2 + up1 ** 2))
    t2 = -up1 / (hxi * (a ** 2 + up1 ** 2) ** mm.mpf(1.5))
    s1 = mm.mpf(40) / 21
    x0 = mm.mpf(C[2].numerator) / C[2].denominator
    Dv = {}
    for F in core.FIELDS:
        Ft, Fs, Fx = val(F, (1, 0, 0)), val(F, (0, 1, 0)), val(F, (0, 0, 1))
        Ftt, Fts, Ftx = 2 * val(F, (2, 0, 0)), val(F, (1, 1, 0)), val(F, (1, 0, 1))
        Fss, Fsx, Fxx = 2 * val(F, (0, 2, 0)), val(F, (0, 1, 1)), 2 * val(F, (0, 0, 2))
        Dv[F] = {'0': val(F, (0, 0, 0)), 'u': t1 * Ft, 'v': s1 * Fs, 'x': Fx, 'uu': t1 ** 2 * Ftt + t2 * Ft,
                 'uv': t1 * s1 * Fts, 'ux': t1 * Ftx, 'vv': s1 ** 2 * Fss, 'vx': s1 * Fsx, 'xx': Fxx}
    du, dv, dx = sp.symbols('du dv dx'); crd = (du, dv, dx)
    def poly(F):
        d = Dv[F]; f = lambda k: sp.Float(str(d[k]), 60)
        return (f('0') + f('u') * du + f('v') * dv + f('x') * dx + f('uu') * du ** 2 / 2 + f('uv') * du * dv
                + f('ux') * du * dx + f('vv') * dv ** 2 / 2 + f('vx') * dv * dx + f('xx') * dx ** 2 / 2)
    R, m, n, W, s = (poly(F) for F in core.FIELDS)
    x = sp.Float(str(x0), 60) + dx
    P = (2 * (1 + x) * m - (1 - x) * n) / 3
    Q = (2 * (1 - x) * n - (1 + x) * m) / 3
    K = R ** 2 * sp.exp(-2 * (P + Q)) / (4 * (1 - x ** 2))
    bb = (1 - x ** 2) * s
    g = sp.zeros(5, 5)
    g[0, 1] = g[1, 0] = -2 * sp.exp(2 * W)
    g[0, 0] = K * bb ** 2; g[0, 2] = g[2, 0] = -K * bb; g[2, 2] = K
    g[3, 3] = R ** 2 * (1 + x) * sp.exp(2 * P) / 2
    g[4, 4] = R ** 2 * (1 - x) * sp.exp(2 * Q) / 2
    at0 = {du: 0, dv: 0, dx: 0}
    num = lambda e: mm.mpf(str(sp.N(e.subs(at0), 60)))
    N = 5
    G0 = mm.matrix(N, N); G1 = {}; G2 = {}
    for i in range(N):
        for j in range(N):
            if g[i, j] == 0:
                continue
            G0[i, j] = num(g[i, j])
            for e in range(3):
                de = sp.diff(g[i, j], crd[e]); G1[(e, i, j)] = num(de)
                for f in range(3):
                    G2[(e, f, i, j)] = num(sp.diff(de, crd[f]))
    dg = lambda e, i, j: G1.get((e, i, j), mm.mpf(0))
    ddg = lambda e, f, i, j: G2.get((e, f, i, j), mm.mpf(0))
    Gi = G0 ** -1
    dGi = {}
    for e in range(N):
        M = mm.matrix(N, N)
        for i in range(N):
            for j in range(N):
                M[i, j] = dg(e, i, j)
        dGi[e] = -Gi * M * Gi
    Gam = [[[sum(Gi[A, d] * (dg(b, d, c) + dg(c, d, b) - dg(d, b, c)) for d in range(N)) / 2 for c in range(N)]
            for b in range(N)] for A in range(N)]
    dGam = lambda e, A, b, c: sum(dGi[e][A, d] * (dg(b, d, c) + dg(c, d, b) - dg(d, b, c))
                                  + Gi[A, d] * (ddg(e, b, d, c) + ddg(e, c, d, b) - ddg(e, d, b, c))
                                  for d in range(N)) / 2
    Ric = mm.matrix(N, N)
    for b in range(N):
        for d in range(N):
            Ric[b, d] = (sum(dGam(A, A, b, d) for A in range(N)) - sum(dGam(d, A, A, b) for A in range(N))
                         + sum(Gam[A][A][e] * Gam[e][b][d] for A in range(N) for e in range(N))
                         - sum(Gam[A][d][e] * Gam[e][A][b] for A in range(N) for e in range(N)))
    m0, n0, R0, W0, s0 = (Dv[F]['0'] for F in ('m', 'n', 'R', 'W', 's'))
    P0 = (2 * (1 + x0) * m0 - (1 - x0) * n0) / 3; Q0 = (2 * (1 - x0) * n0 - (1 + x0) * m0) / 3
    zeta = mm.log(R0) - (P0 + Q0) - mm.log(4 * (1 - x0 ** 2)) / 2
    Aa = mm.log(R0) + P0 + mm.log((1 + x0) / 2) / 2
    Bb = mm.log(R0) + Q0 + mm.log((1 - x0) / 2) / 2
    Om2 = mm.exp(2 * W0); b0 = (1 - x0 ** 2) * s0
    vec = {'l': [0, 1, 0, 0, 0], 'n': [1 / (2 * Om2), 0, b0 / (2 * Om2), 0, 0], 'x': [0, 0, mm.exp(-zeta), 0, 0],
           '1': [0, 0, 0, mm.exp(-Aa), 0], '2': [0, 0, 0, 0, mm.exp(-Bb)]}
    rho = R0 ** 4 / mm.sqrt(72)
    out = {ab: rho * sum(vec[ab[0]][i] * Ric[i, j] * vec[ab[1]][j] for i in range(N) for j in range(N))
           for ab in ('ll', 'ln', 'nn', 'lx', 'nx', 'xx', '11', '22')}
    return out, b0


for C in ((Fr(-63, 128), Fr(-1, 128), Fr(1, 256)), (Fr(-23, 24), Fr(23, 24), Fr(-21, 32)),
          (Fr(1, 3), Fr(-2, 5), Fr(27, 32))):
    Fc = {}
    for F in core.FIELDS:
        vals = core.centre_values(D[(1, F)], C, g4)
        for g in g4:
            Fc[(F, g)] = vals[g]
    pt = lambda F, g: box.I(Fc[(F, g)])
    Q = box.evaluate(pt, box.I(C[2]), box.I(C[0]))
    dv, b0 = direct(C, Fc)
    print('point (t, sigma, x) =', tuple(str(c) for c in C), ' b = %s' % mm.nstr(b0, 6))
    for ab, v in dv.items():
        I0 = Q['f_' + ab].c[0]
        mid = (box.lo(I0) + box.hi(I0)) / 2
        print('   f_%s  closed form %s  direct %s  rel. difference %s' % (
            ab, mm.nstr(mid, 20), mm.nstr(v, 20), mm.nstr(abs(mid - v) / abs(v), 3)))
