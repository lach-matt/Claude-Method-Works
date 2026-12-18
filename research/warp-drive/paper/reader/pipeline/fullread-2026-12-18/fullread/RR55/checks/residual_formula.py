"""RR55: the closed form of the residual (sec:tl5-formula, 87-ten-l5.md lines 804-918) against the Ricci
tensor of the metric eq:tl5-metric computed directly in coordinates.

Fields R, m, n, W, s are random polynomials in (u, v, x) with rational coefficients; at a few points the
eight components f_ab of def:tl5-residual are computed (i) from Ric[g] in the frame (l, n^, e_x, e_1, e_2)
and (ii) by the text's formulas eq:tl5-components, eq:tl5-derivatives, eq:tl5-frame-derivatives, written
out below exactly as printed.  Also checked: the frame products of def:tl5-residual, the vanishing of the
other frame components of Ric, lem:tl5-connection, lem:tl5-ricci3 and the six curvature components in its
proof, for g3 with arbitrary W, zeta, b.
"""
import random
import sympy as sp
import mpmath as mp
from rr55lib import ricci_at, riemann_at, ev, contract

mp.mp.dps = 40
random.seed(5502)
u, v, x, p1, p2 = sp.symbols('u v x p1 p2', real=True)
X5 = [u, v, x, p1, p2]


def rpoly(scale, const=0):
    mons = [sp.Integer(1), u, v, x, u * v, u * x, v * x, u ** 2, v ** 2, x ** 2, u * v * x, x ** 3]
    return const + sum(sp.Rational(random.randint(-9, 9), 10) * scale * m for m in mons)


R = rpoly(sp.Rational(1, 4), 2)
m = rpoly(sp.Rational(1, 3))
n = rpoly(sp.Rational(1, 3))
W = rpoly(sp.Rational(1, 3))
s = rpoly(sp.Rational(1, 3))
P = (2 * (1 + x) * m - (1 - x) * n) / 3
Q = (2 * (1 - x) * n - (1 + x) * m) / 3
b = (1 - x ** 2) * s
e2z = R ** 2 * sp.exp(-2 * (P + Q)) / (4 * (1 - x ** 2))
g = sp.zeros(5, 5)
g[0, 1] = g[1, 0] = -2 * sp.exp(2 * W)
g[2, 2] = e2z
g[0, 2] = g[2, 0] = -b * e2z
g[0, 0] = b ** 2 * e2z
g[3, 3] = R ** 2 * (1 + x) * sp.exp(2 * P) / 2
g[4, 4] = R ** 2 * (1 - x) * sp.exp(2 * Q) / 2

fields = {'R': R, 'm': m, 'n': n, 'W': W, 's': s}
dkeys = {'': (), 'u': (u,), 'v': (v,), 'x': (x,), 'uu': (u, u), 'uv': (u, v), 'vv': (v, v), 'ux': (u, x),
         'vx': (v, x), 'xx': (x, x)}


def text_formula(pt):
    """The residual by the text's formulas, from the values of the fields and their derivatives."""
    D = {}
    for F, e in fields.items():
        for k, vs in dkeys.items():
            D[F + k] = ev(sp.diff(e, *vs) if vs else e, pt)
    xx = mp.mpf(pt[x])
    Rv = D['R']
    ell = {a: D['R' + a] / Rv for a in ('u', 'v', 'x')}
    ell2 = {}
    for a, b2 in (('u', 'u'), ('u', 'v'), ('v', 'v'), ('u', 'x'), ('v', 'x'), ('x', 'x')):
        ell2[a + b2] = D['R' + a + b2] / Rv - ell[a] * ell[b2]
    L = dict(ell)
    L.update(ell2)
    w = (1 + xx) * (1 - xx)
    S, Pd, Qd = {}, {}, {}
    for a in ('u', 'v', 'uu', 'uv', 'vv'):
        S[a] = ((1 + xx) * D['m' + a] + (1 - xx) * D['n' + a]) / 3
        Pd[a] = (2 * (1 + xx) * D['m' + a] - (1 - xx) * D['n' + a]) / 3
        Qd[a] = (2 * (1 - xx) * D['n' + a] - (1 + xx) * D['m' + a]) / 3

    def xder(mm, nn, mx, nx):
        return ((mm - nn + (1 + xx) * mx + (1 - xx) * nx) / 3,
                (2 * mm + nn + 2 * (1 + xx) * mx - (1 - xx) * nx) / 3,
                (-2 * nn - mm + 2 * (1 - xx) * nx - (1 + xx) * mx) / 3)
    S['x'], Pd['x'], Qd['x'] = xder(D['m'], D['n'], D['mx'], D['nx'])
    S['xx'] = (2 * D['mx'] - 2 * D['nx'] + (1 + xx) * D['mxx'] + (1 - xx) * D['nxx']) / 3
    Pd['xx'] = (4 * D['mx'] + 2 * D['nx'] + 2 * (1 + xx) * D['mxx'] - (1 - xx) * D['nxx']) / 3
    Qd['xx'] = (-4 * D['nx'] - 2 * D['mx'] + 2 * (1 - xx) * D['nxx'] - (1 + xx) * D['mxx']) / 3
    for a in ('u', 'v'):
        S[a + 'x'], Pd[a + 'x'], Qd[a + 'x'] = xder(D['m' + a], D['n' + a], D['m' + a + 'x'], D['n' + a + 'x'])
    z, A, B = {}, {}, {}
    for a in ('u', 'v', 'uu', 'uv', 'vv', 'ux', 'vx'):
        z[a] = L[a] - S[a]
        A[a] = L[a] + Pd[a]
        B[a] = L[a] + Qd[a]
    z['x'] = L['x'] - S['x'] + xx / w
    A['x'] = L['x'] + Pd['x'] + 1 / (2 * (1 + xx))
    B['x'] = L['x'] + Qd['x'] - 1 / (2 * (1 - xx))
    z['xx'] = L['xx'] - S['xx'] + (1 + xx ** 2) / w ** 2
    A['xx'] = L['xx'] + Pd['xx'] - 1 / (2 * (1 + xx) ** 2)
    B['xx'] = L['xx'] + Qd['xx'] - 1 / (2 * (1 - xx) ** 2)
    sv = D['s']
    bb = w * sv
    bd = {a: w * D['s' + a] for a in ('u', 'v', 'uv', 'vv')}
    bd['x'] = w * D['sx'] - 2 * xx * sv
    for a in ('u', 'v'):
        bd[a + 'x'] = w * D['s' + a + 'x'] - 2 * xx * D['s' + a]
    bd['xx'] = w * D['sxx'] - 4 * xx * D['sx'] - 2 * sv
    Stot = ((1 + xx) * D['m'] + (1 - xx) * D['n']) / 3
    mu = 2 * mp.sqrt(w) * mp.exp(Stot) / Rv           # e^(-zeta)
    Om2 = mp.exp(2 * D['W'])
    th = (1 / mu) * (1 / Om2) / 4                       # e^(zeta-2W)/4
    Yz = z['u'] + bb * z['x']
    om = D['Wv']
    omb = D['Wu'] + bb * D['Wx']
    k = z['v']
    kb = z['u'] + bb * z['x'] + bd['x']
    eta = mu * D['Wx']
    tau = th * bd['v']
    Lk = z['vv']
    Yk = z['uv'] + bb * z['vx']
    Lkb = z['uv'] + bd['v'] * z['x'] + bb * z['vx'] + bd['vx']
    Lomb = D['Wuv'] + bd['v'] * D['Wx'] + bb * D['Wvx']
    Ykb = z['uu'] + bd['u'] * z['x'] + bb * z['ux'] + bd['ux'] + bb * (z['ux'] + bd['x'] * z['x'] + bb * z['xx'] + bd['xx'])
    Leta = mu * (D['Wvx'] - z['v'] * D['Wx'])
    Yeta = mu * (D['Wux'] + bb * D['Wxx'] - Yz * D['Wx'])
    Eeta = mu * mu * (D['Wxx'] - z['x'] * D['Wx'])
    Ltau = tau * (z['v'] - 2 * om) + th * bd['vv']
    Ytau = tau * (Yz - 2 * omb) + th * (bd['uv'] + bb * bd['vx'])
    Etau = mu * (tau * (z['x'] - 2 * D['Wx']) + th * bd['vx'])
    # eq:tl5-ricci3
    R3 = {}
    R3['LL'] = -Lk + 2 * om * k - k * k
    R3['YY'] = -Ykb + 2 * omb * kb - kb * kb
    R3['LE'] = -Leta + Ltau + 2 * k * tau
    R3['YE'] = -Yeta - Ytau - 2 * kb * tau
    R3['LY'] = -Lkb - 2 * Lomb - k * kb + Om2 * (2 * Eeta + 2 * Etau + 4 * eta * eta + 8 * eta * tau - 4 * tau * tau)
    R3['EE'] = -2 * Eeta - 2 * eta * eta - 2 * tau * tau + (Lkb + Yk + 2 * k * kb) / (2 * Om2)

    def psi_parts(Ps):
        pL = Ps['v']
        pY = Ps['u'] + bb * Ps['x']
        pE = mu * Ps['x']
        LpL = Ps['vv']
        LpY = Ps['uv'] + bd['v'] * Ps['x'] + bb * Ps['vx']
        YpY = Ps['uu'] + bd['u'] * Ps['x'] + bb * Ps['ux'] + bb * (Ps['ux'] + bd['x'] * Ps['x'] + bb * Ps['xx'])
        LpE = mu * (Ps['vx'] - z['v'] * Ps['x'])
        YpE = mu * (Ps['ux'] + bb * Ps['xx'] - Yz * Ps['x'])
        EpE = mu * mu * (Ps['xx'] - z['x'] * Ps['x'])
        hLY = LpY - 2 * Om2 * (eta + tau) * pE
        hEE = EpE - (kb * pL + k * pY) / (2 * Om2)
        box = -hLY / Om2 + hEE
        M = {'LL': LpL - 2 * om * pL + pL * pL, 'YY': YpY - 2 * omb * pY + pY * pY, 'LY': hLY + pL * pY,
             'EE': hEE + pE * pE, 'LE': LpE - (eta + tau) * pL + pL * pE, 'YE': YpE - (eta - tau) * pY + pY * pE}
        return (pL, pY, pE), box, M
    dA, boxA, MA = psi_parts(A)
    dB, boxB, MB = psi_parts(B)

    def ip(d1, d2):
        return -(d1[0] * d2[1] + d1[1] * d2[0]) / (2 * Om2) + d1[2] * d2[2]
    N = {k2: R3[k2] - MA[k2] - MB[k2] for k2 in R3}
    rho = Rv ** 4 / mp.sqrt(72)
    f = {'ll': N['LL'] * rho, 'ln': N['LY'] / (2 * Om2) * rho, 'nn': N['YY'] / (4 * Om2 ** 2) * rho,
         'lx': N['LE'] * rho, 'nx': N['YE'] / (2 * Om2) * rho, 'xx': N['EE'] * rho,
         '11': -(boxA + ip(dA, dA) + ip(dA, dB)) * rho, '22': -(boxB + ip(dB, dB) + ip(dA, dB)) * rho}
    return f


def direct(pt):
    pt5 = dict(pt)
    pt5[p1] = 0
    pt5[p2] = 0
    G, Gi, Gam, Ric = ricci_at(g, X5, pt5)
    Om2 = ev(sp.exp(2 * W), pt)
    bb = ev(b, pt)
    ez = mp.sqrt(ev(e2z, pt))
    eA = mp.sqrt(ev(g[3, 3], pt))
    eB = mp.sqrt(ev(g[4, 4], pt))
    fr = {'l': [0, 1, 0, 0, 0], 'n': [1 / (2 * Om2), 0, bb / (2 * Om2), 0, 0], 'x': [0, 0, 1 / ez, 0, 0],
          '1': [0, 0, 0, 1 / eA, 0], '2': [0, 0, 0, 0, 1 / eB]}
    # frame products
    prods = {a + b2: contract(G, fr[a], fr[b2]) for a in fr for b2 in fr}
    rho = ev(R, pt) ** 4 / mp.sqrt(72)
    f = {ab: rho * contract(Ric, fr[ab[0]], fr[ab[1]]) for ab in ('ll', 'ln', 'nn', 'lx', 'nx', 'xx', '11', '22')}
    others = {ab: rho * contract(Ric, fr[ab[0]], fr[ab[1]]) for ab in ('l1', 'l2', 'n1', 'n2', 'x1', 'x2', '12')}
    return f, prods, others


pts = [{u: sp.Rational(3, 10), v: sp.Rational(-1, 5), x: sp.Rational(1, 4)},
       {u: sp.Rational(-7, 10), v: sp.Rational(2, 5), x: sp.Rational(-3, 5)},
       {u: sp.Rational(1, 10), v: sp.Rational(9, 10), x: sp.Rational(9, 10)}]
worst = 0
for pt in pts:
    f1 = text_formula(pt)
    f2, prods, others = direct(pt)
    print("point", pt)
    for ab in f1:
        d = abs(f1[ab] - f2[ab])
        worst = max(worst, d / (1 + abs(f2[ab])))
        print("  f_%s  text %s  direct %s  diff %.1e" % (ab, mp.nstr(f1[ab], 15), mp.nstr(f2[ab], 15), float(d)))
    expect = {'ln': -1, 'nl': -1, 'xx': 1, '11': 1, '22': 1}
    pe = max(abs(prods[k2] - expect.get(k2, 0)) for k2 in prods)
    print("  max deviation of frame products from def:tl5-residual: %.1e" % float(pe))
    print("  max |other components|: %.1e" % float(max(abs(o) for o in others.values())))
print("RESIDUAL FORMULA: worst relative difference %.2e" % float(worst))

# ---------------- lem:tl5-connection, lem:tl5-ricci3 and the curvature terms of its proof (g3 alone) -----
X3 = [u, v, x]
Wf = rpoly(sp.Rational(1, 3))
zf = rpoly(sp.Rational(1, 3))
bf = rpoly(sp.Rational(1, 3))
g3 = sp.zeros(3, 3)
g3[0, 1] = g3[1, 0] = -2 * sp.exp(2 * Wf)
g3[2, 2] = sp.exp(2 * zf)
g3[0, 2] = g3[2, 0] = -bf * sp.exp(2 * zf)
g3[0, 0] = bf ** 2 * sp.exp(2 * zf)
for pt in pts:
    G, Gi, Gam, Rm = riemann_at(g3, X3, pt)
    E = lambda e: ev(e, pt)
    Om2 = E(sp.exp(2 * Wf))
    ezm = E(sp.exp(-zf))
    Lv = [0, 1, 0]
    Yv = [1, 0, E(bf)]
    Ev = [0, 0, ezm]
    Lop = lambda e: sp.diff(e, v)
    Yop = lambda e: sp.diff(e, u) + bf * sp.diff(e, x)
    Eop = lambda e: sp.exp(-zf) * sp.diff(e, x)
    omS, ombS, kS = Lop(Wf), Yop(Wf), Lop(zf)
    kbS = Yop(zf) + sp.diff(bf, x)
    etaS = Eop(Wf)
    tauS = sp.exp(zf - 2 * Wf) * sp.diff(bf, v) / 4
    om, omb, k, kb, eta, tau = (E(e) for e in (omS, ombS, kS, kbS, etaS, tauS))
    # frame vector fields as sympy component lists, for covariant derivatives
    Lc = [sp.Integer(0), sp.Integer(1), sp.Integer(0)]
    Yc = [sp.Integer(1), sp.Integer(0), bf]
    Ec = [sp.Integer(0), sp.Integer(0), sp.exp(-zf)]

    def nab(Xc, Yc2):
        out = []
        for a in range(3):
            val = sum(E(Xc[i]) * E(sp.diff(Yc2[a], X3[i])) for i in range(3))
            val += sum(Gam[a][i][j] * E(Xc[i]) * E(Yc2[j]) for i in range(3) for j in range(3))
            out.append(val)
        return out
    vecs = {'L': Lc, 'Y': Yc, 'E': Ec}
    num = {'L': Lv, 'Y': Yv, 'E': Ev}
    table = {('L', 'L'): [2 * om * c for c in Lv],
             ('L', 'Y'): [2 * Om2 * (eta + tau) * c for c in Ev],
             ('L', 'E'): [(eta + tau) * c for c in Lv],
             ('Y', 'L'): [2 * Om2 * (eta - tau) * c for c in Ev],
             ('Y', 'Y'): [2 * omb * c for c in Yv],
             ('Y', 'E'): [(eta - tau) * c for c in Yv],
             ('E', 'L'): [(eta + tau) * a1 + k * a2 for a1, a2 in zip(Lv, Ev)],
             ('E', 'Y'): [(eta - tau) * a1 + kb * a2 for a1, a2 in zip(Yv, Ev)],
             ('E', 'E'): [(kb * a1 + k * a2) / (2 * Om2) for a1, a2 in zip(Lv, Yv)]}
    cerr = max(abs(nab(vecs[a], vecs[b2])[i] - table[(a, b2)][i]) for (a, b2) in table for i in range(3))
    # Ricci of g3 in the frame
    Ric = mp.matrix(3, 3)
    for i in range(3):
        for j in range(3):
            Ric[i, j] = sum(Rm[a][i][a][j] for a in range(3))
    Lk, Ykb = E(Lop(kS)), E(Yop(kbS))
    Leta, Yeta, Eeta = E(Lop(etaS)), E(Yop(etaS)), E(Eop(etaS))
    Ltau, Ytau, Etau = E(Lop(tauS)), E(Yop(tauS)), E(Eop(tauS))
    Lkb, Lomb, Yk = E(Lop(kbS)), E(Lop(ombS)), E(Yop(kS))
    form = {('L', 'L'): -Lk + 2 * om * k - k * k,
            ('Y', 'Y'): -Ykb + 2 * omb * kb - kb * kb,
            ('L', 'E'): -Leta + Ltau + 2 * k * tau,
            ('Y', 'E'): -Yeta - Ytau - 2 * kb * tau,
            ('L', 'Y'): -Lkb - 2 * Lomb - k * kb + Om2 * (2 * Eeta + 2 * Etau + 4 * eta ** 2 + 8 * eta * tau - 4 * tau ** 2),
            ('E', 'E'): -2 * Eeta - 2 * eta ** 2 - 2 * tau ** 2 + (Lkb + Yk + 2 * k * kb) / (2 * Om2)}
    rerr = max(abs(contract(Ric, num[a], num[b2]) - form[(a, b2)]) for (a, b2) in form)

    # curvature terms of the proof: <R(X,Z)V, U>
    def Rterm(Xn, Zn, Vn, Un):
        vec = [sum(Rm[a][b2][c][d] * Vn[b2] * Xn[c] * Zn[d] for b2 in range(3) for c in range(3) for d in range(3))
               for a in range(3)]
        return contract(G, vec, Un)
    terms = {
        'R(E,L)L,E': (Rterm(Ev, Lv, Lv, Ev), -Lk + 2 * om * k - k * k),
        'R(E,Y)Y,E': (Rterm(Ev, Yv, Yv, Ev), -Ykb - kb ** 2 + 2 * omb * kb),
        'R(Y,L)E,L': (Rterm(Yv, Lv, Ev, Lv), 2 * Om2 * (Leta - Ltau - 2 * k * tau)),
        'R(L,Y)E,Y': (Rterm(Lv, Yv, Ev, Yv), 2 * Om2 * (Yeta + Ytau + 2 * kb * tau)),
        'R(Y,L)Y,L': (Rterm(Yv, Lv, Yv, Lv), 4 * Om2 * Lomb - 4 * Om2 ** 2 * (eta ** 2 + 2 * eta * tau - 3 * tau ** 2)),
        'R(E,L)Y,E': (Rterm(Ev, Lv, Yv, Ev), -Lkb - k * kb + 2 * Om2 * (Eeta + Etau + eta ** 2 + 2 * eta * tau + tau ** 2)),
        'R(L,E)E,Y': (Rterm(Lv, Ev, Ev, Yv), 2 * Om2 * (Eeta + Etau + (eta + tau) ** 2) - Lkb - k * kb),
        'R(Y,E)E,L': (Rterm(Yv, Ev, Ev, Lv), 2 * Om2 * (Eeta - Etau + (eta - tau) ** 2) - Yk - k * kb),
    }
    terr = {kk: float(abs(a1 - a2)) for kk, (a1, a2) in terms.items()}
    print("g3 at", pt, ": connection table err %.1e, ricci3 err %.1e" % (float(cerr), float(rerr)))
    for kk, e in terr.items():
        print("     %s  err %.1e   (value %s)" % (kk, e, mp.nstr(terms[kk][0], 10)))
