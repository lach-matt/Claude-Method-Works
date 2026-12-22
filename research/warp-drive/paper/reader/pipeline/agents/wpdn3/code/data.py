#!/usr/bin/env python3
"""WP-DN3: the data h|N1 = G^# - g-hat on N1 with x-jets, and its v-derivative, from a dev_n1.py development (x-jets of
order K) and the x-differentiated transport eq:tl5-wg-transport for xi' with zero value on S.

On N1, with Psi = id and dPsi = id + xi' (x) du, G := (Psi^-1)* g' has inverse (F7)
    G^#-1 = g'^-1 - (e^{-2W}/2) (xi' (x) d_v + d_v (x) xi'),
and xi' solves  d_v xi^mu = -Gamma-hat^mu_{v nu} xi^nu - (tr chi / 2) xi^mu - e^{2W} Upsilon(g')^mu,  tr chi = 3 R_v/R
(b6.py's transport, WP-DN1, reviewed by R-WP-DN1), along each generator (fixed x): the x-differentiated transport is
the same ODE for the x-jets.  Upsilon(g')^mu = g'^{ab} (Gamma' - Gamma-hat)^mu_ab needs the transverse derivatives of
g' (g1u g2u g3u Wu bu of the development, x-orders K-2, K-2, K-2, K-2, K-3), so xi' and h|N1 have x-order K-3.
xi' is integrated by RK4 with step 0.02 on the rows (as b6.py) and Hermite-interpolated to the odd rows: an
approximant, not an enclosure (its size is ~1e-47; see the report).
All in arb at the development's precision; the jets are xjet.XJ with series length 1 (no series variable here)."""
import os, sys, pickle
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, 'base')]
from flint import arb, arb_series, ctx
from xjet import XJ
import ricw
from ricw import COMP8, R5

ctx.cap = max(ctx.cap, 400)


def xj(lst):
    return XJ([arb_series([arb(s)], prec=1) for s in lst])


def xconst(a, L):
    return XJ([arb_series([arb(a)], prec=1)] + [arb_series([arb(0)], prec=1) for _ in range(L - 1)])


class DX:
    """value and gradient (d_u, d_v, d_x) with XJ entries"""
    __slots__ = ('a', 'g')

    def __init__(self, a, g):
        self.a, self.g = a, g

    def __add__(s, o):
        if isinstance(o, DX):
            return DX(s.a + o.a, [x + y for x, y in zip(s.g, o.g)])
        return DX(s.a + o, s.g)
    __radd__ = __add__

    def __neg__(s):
        return DX(-s.a, [-x for x in s.g])

    def __sub__(s, o):
        return s + (-o)

    def __mul__(s, o):
        if isinstance(o, DX):
            return DX(s.a * o.a, [s.a * y + o.a * x for x, y in zip(s.g, o.g)])
        return DX(s.a * o, [x * o for x in s.g])
    __rmul__ = __mul__

    def exp(s):
        e = s.a.exp()
        return DX(e, [x * e for x in s.g])


def metric_dx(f):
    """5x5 of DX (None where zero) and the closed-form inverse values (XJ) of the double-null class"""
    e1 = f['g1'].exp()
    b = f['b']
    e2W = (f['W'] * 2).exp()
    G = ricw.sym8([e1 * b * b, e2W * (-2), None, (e1 * b) * (-1), None, e1, f['g2'].exp(), f['g3'].exp()])
    iE = e2W.a.inv()
    Gi = ricw.sym8([None, iE * arb(-0.5), None, None, iE * b.a * arb(-0.5), e1.a.inv(), G[3][3].a.inv(), G[4][4].a.inv()])
    return G, Gi


def christ(G, Gi):
    dg = [[[(G[a][b].g[l] if (G[a][b] is not None and l < 3) else None) for b in R5] for a in R5] for l in R5]

    class Rx:
        @staticmethod
        def d(e, ax):
            raise RuntimeError
    return ricw.christoffel(None, Gi, Rx, dg=dg)


def dev_fields(rec, x0):
    """DX fields g1 g2 g3 W b of the development g' at a row (b6.fields_from_dev with x-jets); and R, R_v (XJ)"""
    A = lambda k: xj(rec[k])
    R, Rv, m, mv, n, nv, s, sv = A('R'), A('Rv'), A('m'), A('mv'), A('n'), A('nv'), A('s'), A('sv')
    L = len(rec['R'])
    X = XJ([arb_series([arb(x0)], prec=1), arb_series([arb(1)], prec=1)] + [arb_series([arb(0)], prec=1)] * (L - 2))
    P = ((1 + X) * m * 2 - (1 - X) * n) / 3
    Q = ((1 - X) * n * 2 - (1 + X) * m) / 3
    Pv = ((1 + X) * mv * 2 - (1 - X) * nv) / 3
    Qv = ((1 - X) * nv * 2 - (1 + X) * mv) / 3
    lnR = R.log()
    iR = R.inv()
    xs = arb_series([arb(x0), arb(1)], prec=L)
    lf = lambda s_: XJ([arb_series([c], prec=1) for c in (s_.coeffs() + [arb(0)] * L)[:L]])
    g1 = lnR * 2 - (P + Q) * 2 - lf((4 * (1 - xs * xs)).log())
    g2 = lnR * 2 + lf(((1 + xs) / 2).log()) + P * 2
    g3 = lnR * 2 + lf(((1 - xs) / 2).log()) + Q * 2
    g1v = Rv * iR * 2 - (Pv + Qv) * 2
    g2v = Rv * iR * 2 + Pv * 2
    g3v = Rv * iR * 2 + Qv * 2
    r = arb(rec['r'][0] if isinstance(rec['r'], list) else rec['r'])
    W = ((1 - 1 / (r * r)) / (2 * (1 - arb(1) / 100))).log() / 2
    Wv = 1 / (2 * r * r * r)
    om = 1 - X * X
    b = om * s
    bv = om * sv
    Wj = xconst(W, L)
    f = {'g1': DX(g1, [A('g1u'), g1v, g1.dx()]), 'g2': DX(g2, [A('g2u'), g2v, g2.dx()]),
         'g3': DX(g3, [A('g3u'), g3v, g3.dx()]), 'W': DX(Wj, [A('Wu'), xconst(Wv, L), xconst(0, L)]),
         'b': DX(b, [A('bu'), bv, b.dx()])}
    return f, R, Rv, W, Wv


def hat_fields_du0(flds):
    """g-hat's DX fields at du = 0 from gjets.GhatJets.fields output {name: (F, F_v, F_vv)} (du-series XJ)"""
    out = {}
    for nme, (F, Fv, Fvv) in flds.items():
        c0 = XJ([arb_series([s.coeffs()[0] if s.coeffs() else arb(0)], prec=1) for s in F.c])
        cu = XJ([arb_series([s.coeffs()[1] if len(s.coeffs()) > 1 else arb(0)], prec=1) for s in F.c])
        cv = XJ([arb_series([s.coeffs()[0] if s.coeffs() else arb(0)], prec=1) for s in Fv.c])
        out[nme] = DX(c0, [cu, cv, c0.dx()])
    return out


def row_quantities(rec, x0, hat):
    """per row: g'^-1 values, d_v g'^-1, Gamma-hat, M (transport matrix), S (source), e^{2W}, W (all XJ)"""
    f, R, Rv, W, Wv = dev_fields(rec, x0)
    Gp, Gpi = metric_dx(f)
    Gh, Ghi = metric_dx(hat)
    Gamp = christ(Gp, Gpi)
    Gamh = christ(Gh, Ghi)
    U = [ricw.add(*(ricw.mul(Gpi[a][b], ricw.add(Gamp[m][a][b], ricw.neg(Gamh[m][a][b]))) for a in R5 for b in R5))
         for m in R5]
    e2W = (W * 2).exp()
    trchi = Rv * R.inv() * 3
    M = [[ricw.add(ricw.neg(Gamh[m][1][n]), (trchi * arb(-0.5)) if m == n else None) for n in R5] for m in R5]
    S = [(U[m] * (-e2W) if U[m] is not None else None) for m in R5]
    # d_v g'^-1 = -g'^-1 (d_v g') g'^-1
    dvG = [[(Gp[a][b].g[1] if Gp[a][b] is not None else None) for b in R5] for a in R5]
    t = [[ricw.add(*(ricw.mul(Gpi[a][c], dvG[c][b]) for c in R5)) for b in R5] for a in R5]
    dGpi = [[ricw.neg(ricw.add(*(ricw.mul(t[a][c], Gpi[c][b]) for c in R5))) for b in R5] for a in R5]
    return {'Gpi': Gpi, 'dGpi': dGpi, 'M': M, 'S': S, 'W': W, 'Wv': Wv, 'U': U, 'gh': Gh}


def matvec(M, x):
    return [ricw.add(*(ricw.mul(M[m][n], x[n]) for n in R5)) for m in R5]


def xi_transport(qs, dv):
    """RK4 (step 2 dv, midpoint rows) for xi' with xi'(S) = 0; returns xi and d_v xi at every row (odd rows by cubic
    Hermite from the even neighbours)"""
    nrow = len(qs)
    L = None
    for q in qs[0]['S']:
        if q is not None:
            L = len(q.c)
    zero = xconst(0, L)

    def F(i, x):
        mv = matvec(qs[i]['M'], x)
        return [ricw.add(mv[m], qs[i]['S'][m]) or zero for m in R5]
    xi = [zero] * 5
    out = {0: xi}
    h = 2 * dv
    for i in range(0, nrow - 2, 2):
        k1 = F(i, xi)
        k2 = F(i + 1, [xi[m] + k1[m] * (h / 2) for m in R5])
        k3 = F(i + 1, [xi[m] + k2[m] * (h / 2) for m in R5])
        k4 = F(i + 2, [xi[m] + k3[m] * h for m in R5])
        xi = [xi[m] + (k1[m] + k2[m] * 2 + k3[m] * 2 + k4[m]) * (h / 6) for m in R5]
        out[i + 2] = xi
    slopes = {i: F(i, out[i]) for i in out}
    for i in range(1, nrow, 2):
        if i + 1 not in out:
            continue
        a, b, sa, sb = out[i - 1], out[i + 1], slopes[i - 1], slopes[i + 1]
        # Hermite at the midpoint: (a + b)/2 + h (sa - sb)/8
        out[i] = [(a[m] + b[m]) * arb(0.5) + (sa[m] - sb[m]) * (h / 8) for m in R5]
        slopes[i] = F(i, out[i])
    return out, slopes


def h0_row(q, xi, dxi):
    """h|N1 = G^# - g-hat (8 XJ) and d_v of it, from (F7)"""
    iE = (q['W'] * (-2)).exp() * arb(0.5)            # e^{-2W}/2 (arb scalar)
    diE = iE * (-2) * q['Wv']
    Gi = [[q['Gpi'][a][b] for b in R5] for a in R5]
    dGi = [[q['dGpi'][a][b] for b in R5] for a in R5]
    for m in range(5):
        for (a, b) in ((m, 1), (1, m)):
            Gi[a][b] = ricw.add(Gi[a][b], xi[m] * (-iE))
            dGi[a][b] = ricw.add(dGi[a][b], xi[m] * (-diE), dxi[m] * (-iE))

    class RX:
        @staticmethod
        def inv(e):
            return e.inv()
    G = ricw.inverse(Gi, RX)
    # d_v G = -G (d_v G^-1) G
    t = [[ricw.add(*(ricw.mul(G[a][c], dGi[c][b]) for c in R5)) for b in R5] for a in R5]
    dG = [[ricw.neg(ricw.add(*(ricw.mul(t[a][c], G[c][b]) for c in R5))) for b in R5] for a in R5]
    gh = q['gh']
    h = [ricw.add(G[a][b], ricw.neg(gh[a][b].a) if gh[a][b] is not None else None) for (a, b) in COMP8]
    dh = [ricw.add(dG[a][b], ricw.neg(gh[a][b].g[1]) if gh[a][b] is not None else None) for (a, b) in COMP8]
    return h, dh, G


def load_dev(path):
    d = pickle.load(open(path, 'rb'))
    return d
