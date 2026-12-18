#!/usr/bin/env python3
"""WP-DN1, task B7 (the parts built): on the left edge u = -10 (N1),
  (i)  g-hat's u-jets of order <= 6, with v- and x-derivatives of order <= 2, as arb_series in du = u + 10;
  (ii) the residual jets d_u^k Ric(g-hat), k <= 4, all chart components, by direct evaluation (no certificate, no p1A),
       and their k-hat norms (Frobenius in g-hat's k-hat-orthonormal frame at the point, as in b6.py).
The seed part R_s(u, v) is a u-series by Newton's method on G(R) = H(u, v) (cross-checked against B1, WP-DN0's seed.py,
copied to S/wpdn1/b1/); the correction (v - 1/2)^4 sum_j psi_j G^F_1j by the Chebyshev blocks of case.txt (ghat.py),
composed with t(u) = (xi(u) - m_1)/h_1, xi = arsinh((u + 1)/500^-1) (chi_1 = 1 near xi_0).
Ricci of the class: ricci_sym.py's ricci(), all eight nonzero components, lambdified onto arb_series with exact rationals.

Usage: b7.py --selftest
       b7.py --case DIR|tab.pkl --layout 1A|pilot|2S|1S --nx 17 --vs 0.5:3.5:0.1 --out FILE.json
"""
import argparse, json, os, pickle, sys, time, hashlib
from flint import arb, arb_mat, arb_series, ctx
import sympy as sp
from sympy.printing.lambdarepr import LambdaPrinter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(1, os.path.join(HERE, '..', 'b1'))
import ghat
import b6
import ricci_sym

L = 5           # residual jets k = 0..4
LB = L + 2      # base series length (order 6)
COMPS = [(0, 0), (0, 1), (1, 1), (1, 2), (0, 2), (2, 2), (3, 3), (4, 4)]
FN = ricci_sym.FN   # g1 g2 g3 W b
DERS = [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1), (2, 0, 0), (1, 1, 0), (1, 0, 1), (0, 2, 0), (0, 1, 1), (0, 0, 2)]


def UM(xs):
    """exact upper bound of max |x| over arb balls (max() on overlapping balls keeps the first)"""
    m = arb(0)
    for a in xs:
        a = abs(a)
        u = a.mid() + a.rad()
        if u > m:
            m = u
    return m


def S(c, n=None):
    n = n or LB
    c = list(c)[:n]
    return arb_series(c + [arb(0)] * (n - len(c)), prec=n)


def trunc(s, n):
    return S(s.coeffs(), n)


# ---------------------------------------------------------------- Ricci, lambdified onto arb_series
class ArbPrinter(LambdaPrinter):
    def _print_Rational(self, e):
        return '(arb(%d)/%d)' % (e.p, e.q)

    def _print_Half(self, e):
        return '(arb(1)/2)'


def ricci_funcs():
    cache = os.path.join(HERE, '..', 'out', 'ricci_full.pkl')
    src_md5 = hashlib.md5(open(os.path.join(HERE, 'ricci_sym.py'), 'rb').read()).hexdigest()
    if os.path.exists(cache):
        d = pickle.load(open(cache, 'rb'))
        if d.get('src_md5') != src_md5:
            d = None
    else:
        d = None
    if d is None:
        G = ricci_sym.metric()
        Gi = ricci_sym.inverse(G)
        _, Ric = ricci_sym.ricci(G, Gi)
        d = {'src_md5': src_md5, 'comps': {str(k): sp.srepr(sp.expand(ricci_sym.to_symbols(Ric[k]))) for k in COMPS}}
        pickle.dump(d, open(cache, 'wb'))
    args = [sp.Symbol(ricci_sym.dsym(n, *dd).name) for n in FN for dd in DERS]
    import types
    ex = lambda z: z.exp()
    ns = {'exp': ex, 'arb': arb, 'math': types.SimpleNamespace(exp=ex)}
    fs = {}
    for k in COMPS:
        e = sp.sympify(eval(d['comps'][str(k)], sp.__dict__))
        fs[k] = sp.lambdify(args, e, modules=[ns], printer=ArbPrinter)
    return fs, args


# ---------------------------------------------------------------- (v, x) 2-jets with u-series coefficients
KEYS = [(0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2)]


class J2:
    """F(u, v0 + dv, x0 + dx) = sum c[(i, j)] dv^i dx^j, i + j <= 2, each c an arb_series in du."""
    __slots__ = ('c',)

    def __init__(self, c):
        self.c = c

    @staticmethod
    def const(a, n=None):
        z = S([], n)
        return J2({k: (S([a], n) if k == (0, 0) else z) for k in KEYS})

    def __add__(s, o):
        if not isinstance(o, J2):
            o = J2.const(o)
        return J2({k: s.c[k] + o.c[k] for k in KEYS})
    __radd__ = __add__

    def __neg__(s):
        return J2({k: -s.c[k] for k in KEYS})

    def __sub__(s, o):
        return s + (-o)

    def __rsub__(s, o):
        return (-s) + o

    def __mul__(s, o):
        if not isinstance(o, J2):
            return J2({k: s.c[k] * o for k in KEYS})
        r = {}
        for (i, j) in KEYS:
            acc = None
            for (a, b) in KEYS:
                if a <= i and b <= j:
                    t = s.c[(a, b)] * o.c[(i - a, j - b)]
                    acc = t if acc is None else acc + t
            r[(i, j)] = acc
        return J2(r)
    __rmul__ = __mul__

    def __truediv__(s, o):
        return s * (arb(1) / o)

    def _apply(s, f0, f1, f2):
        """f(F) by Taylor at the value series a = c00: f0 = f(a), f1 = f'(a), f2 = f''(a) (series)"""
        d = J2({k: (S([], LB) if k == (0, 0) else s.c[k]) for k in KEYS})
        d2 = d * d
        r = {k: f1 * d.c[k] + f2 * d2.c[k] / 2 for k in KEYS}
        r[(0, 0)] = f0
        return J2(r)

    def exp(s):
        e = s.c[(0, 0)].exp()
        return s._apply(e, e, e)

    def log(s):
        a = s.c[(0, 0)]
        ia = a.inv()
        return s._apply(a.log(), ia, -ia * ia)

    def ders(s):
        """the ten derivative series (u, v, x up to total order 2), each truncated to length L"""
        c = s.c
        du = lambda q: q.derivative()
        out = {(0, 0, 0): c[(0, 0)], (1, 0, 0): du(c[(0, 0)]), (0, 1, 0): c[(1, 0)], (0, 0, 1): c[(0, 1)],
               (2, 0, 0): du(du(c[(0, 0)])), (1, 1, 0): du(c[(1, 0)]), (1, 0, 1): du(c[(0, 1)]),
               (0, 2, 0): 2 * c[(2, 0)], (0, 1, 1): c[(1, 1)], (0, 0, 2): 2 * c[(0, 2)]}
        return {k: trunc(q, L) for k, q in out.items()}


def xjet(x0, kind):
    """x-only functions as J2 with constant series: 'x', 'L4' = log(4(1 - x^2)), 'lp' = log((1+x)/2), 'lm' = log((1-x)/2)"""
    x0 = arb(x0)
    z = S([])
    if kind == 'x':
        v = [x0, arb(0), arb(1), arb(0), arb(0), arb(0)]
    elif kind == 'L4':
        v = [(4 * (1 - x0 * x0)).log(), arb(0), -1 / (1 - x0) + 1 / (1 + x0), arb(0), arb(0),
             (-1 / (1 - x0) ** 2 - 1 / (1 + x0) ** 2) / 2]
    elif kind == 'lp':
        v = [((1 + x0) / 2).log(), arb(0), 1 / (1 + x0), arb(0), arb(0), -1 / (1 + x0) ** 2 / 2]
    elif kind == 'lm':
        v = [((1 - x0) / 2).log(), arb(0), -1 / (1 - x0), arb(0), arb(0), -1 / (1 - x0) ** 2 / 2]
    return J2({k: S([v[i]]) for i, k in enumerate(KEYS)})


# ---------------------------------------------------------------- the seed as u-series
def useries():
    return S([arb(-10), arb(1)])


def seed_series(v, r0=None, newton=6):
    """R_s(u, v) for u = -10 + du as a series (Newton on G(R) = H), and the J2 fields R_s, W_s (no x-dependence)"""
    u = useries()
    H = v - 2 * u + ((u + 1) / (u - 1)).log()
    if r0 is None:
        import seed as B1
        r0 = B1.Rs(-10, v)
    R = S([r0])
    for _ in range(newton):
        f = 1 - (R * R).inv()
        Gv = 2 * R + ((R - 1) / (R + 1)).log()
        R = R - (Gv - H) * f / 2
    f = 1 - (R * R).inv()
    g = 1 - (u * u).inv()
    iR3 = (R * R * R).inv()
    Rj = J2({(0, 0): R, (1, 0): f / 2, (0, 1): S([]), (2, 0): iR3 * f / 4, (1, 1): S([]), (0, 2): S([])})
    W = (f / (2 * g)).log() / 2
    Wj = J2({(0, 0): W, (1, 0): iR3 / 2, (0, 1): S([]), (2, 0): -(arb(3) / 8) * iR3 * f / R, (1, 1): S([]),
             (0, 2): S([])})
    return Rj, Wj, R


def tau_series(layout):
    """t(u) - t0 and t0 for the first xi-element of the layout"""
    lo, hi = (b6.Q(s) for s in b6.LAYOUTS[layout]['xi1'])
    m1, h1 = (lo + hi) / 2, (hi - lo) / 2
    u = useries()
    y = (u + 1) * 500
    xi = -((-y) + (y * y + 1).sqrt()).log()     # arsinh(y), y < 0, without cancellation
    t = (xi - m1) / h1
    c = t.coeffs()
    t0 = c[0]
    return S([arb(0)] + c[1:]), t0


# ---------------------------------------------------------------- g-hat's jets on a grid
def blocks_for(case, layout):
    if layout == 'pilot':
        return b6.pilot_blocks(case)
    return ghat.read_blocks(os.path.join(case, 'case.txt'), 1)


def grid_coeffs(blocks, layout, vs, xs, t0, D=6, E=2):
    """Gc[(j,F)][(d,e,f)] = nv x nx arb_mat of d_t^d d_sigma^e d_x^f G^F_1j at (t0, sigma_j(v), x)"""
    col = ghat.Collapsed(blocks, t0, D)
    vb = b6.LAYOUTS[layout]['vbox']
    out = {}
    for (j, F), mats in col.C.items():
        p, Nt, Ns, Me = col.meta[(j, F)]
        mv, hv = (b6.Q(vb[j - 1][0]) + b6.Q(vb[j - 1][1])) / 2, (b6.Q(vb[j - 1][1]) - b6.Q(vb[j - 1][0])) / 2
        Ts = ghat.tmat([(v - mv) / hv for v in vs], Ns, E)
        Tx = ghat.tmat(xs, Me, E)
        out[(j, F)] = {}
        for d in range(D + 1):
            for f in range(E + 1):
                MX = mats[d] * Tx[f].transpose()
                for e in range(E + 1 - f):
                    out[(j, F)][(d, e, f)] = Ts[e] * MX
        out[(j, F)]['hv'] = hv
    return out


def corr_j2(Gc, F, iv, ix, v, tau, layout, D=6):
    """(v - 1/2)^4 sum_j psi_j(v) G^F_1j as a J2 at grid point (iv, ix)"""
    w = v - arb('0.5')
    A0, A1, A2 = w ** 4, 4 * w ** 3, 12 * w * w
    c, dd = arb(2), arb(3) / 80
    s0 = (v - c + dd) / (2 * dd)
    ph = b6.Phi_series(s0, 3)
    P0, P1, P2 = ph[0], ph[1] / (2 * dd), 2 * ph[2] / (2 * dd) ** 2
    psis = {1: (1 - P0, -P1, -P2), 2: (P0, P1, P2)}
    taus = [S([arb(1)])]
    for d in range(1, D + 1):
        taus.append(taus[-1] * tau)
    fact = [1, 1, 2, 6, 24, 120, 720]
    tot = None
    for j in (1, 2):
        g = Gc[(j, F)]
        hv = g['hv']
        q0, q1, q2 = psis[j]
        B0, B1, B2 = A0 * q0, A1 * q0 + A0 * q1, A2 * q0 + 2 * A1 * q1 + A0 * q2   # (w^4 psi_j) and its v-derivatives

        def gs(e, f):
            acc = None
            for d in range(D + 1):
                t = taus[d] * (g[(d, e, f)][iv, ix] / fact[d])
                acc = t if acc is None else acc + t
            return acc / hv ** e
        G00, G10, G01, G20, G11, G02 = gs(0, 0), gs(1, 0), gs(0, 1), gs(2, 0), gs(1, 1), gs(0, 2)
        part = {(0, 0): B0 * G00, (1, 0): B1 * G00 + B0 * G10, (0, 1): B0 * G01,
                (2, 0): (B2 * G00 + 2 * B1 * G10 + B0 * G20) / 2, (1, 1): B1 * G01 + B0 * G11, (0, 2): B0 * G02 / 2}
        tot = part if tot is None else {k: tot[k] + part[k] for k in KEYS}
    return J2(tot)


def metric_fields(Rj, Wj, mj, nj, sj, x0):
    X = xjet(x0, 'x')
    P = (2 * (1 + X) * mj - (1 - X) * nj) / 3
    Qf = (2 * (1 - X) * nj - (1 + X) * mj) / 3
    lnR = Rj.log()
    g1 = 2 * lnR - 2 * (P + Qf) - xjet(x0, 'L4')
    g2 = 2 * lnR + xjet(x0, 'lp') + 2 * P
    g3 = 2 * lnR + xjet(x0, 'lm') + 2 * Qf
    b = (1 - X * X) * sj
    return {'g1': g1, 'g2': g2, 'g3': g3, 'W': Wj, 'b': b}


def residual_jets(fields, fs):
    argv = []
    D = {n: fields[n].ders() for n in FN}
    for n in FN:
        for dd in DERS:
            argv.append(D[n][dd])
    return {k: fs[k](*argv) for k in COMPS}, D


def frame_norms(res, D):
    """k-hat norms of the coefficient tensors c_k = d_u^k Ric / k! (chart -> frame of g-hat at the point)"""
    val = lambda n, dd=(0, 0, 0): (D[n][dd].coeffs() or [arb(0)])[0]
    W, b, g1, g2, g3 = val('W'), val('b'), val('g1'), val('g2'), val('g3')
    Om = W.exp()
    E = arb_mat(5, 5)
    E[0, 0], E[1, 0], E[2, 0] = 1 / (2 * Om), 1 / (2 * Om), b / (2 * Om)
    E[0, 1], E[1, 1], E[2, 1] = -1 / (2 * Om), 1 / (2 * Om), -b / (2 * Om)
    E[2, 2] = 1 / (g1 / 2).exp()
    E[3, 3] = 1 / (g2 / 2).exp()
    E[4, 4] = 1 / (g3 / 2).exp()
    norms = []
    for k in range(L):
        M = arb_mat(5, 5)
        for (a, bb) in COMPS:
            cs = res[(a, bb)].coeffs()
            q = cs[k] if k < len(cs) else arb(0)
            M[a, bb] = q
            M[bb, a] = q
        F = E.transpose() * M * E
        norms.append(b6.sqp(sum(F[i, j] * F[i, j] for i in range(5) for j in range(5))))
    return norms


# ---------------------------------------------------------------- selftest
def selftest():
    ctx.prec = 256
    ctx.cap = 400
    import seed as B1
    lines, ok = [], True

    def chk(name, cond):
        nonlocal ok
        ok = ok and bool(cond)
        lines.append('%s %s' % ('PASS' if cond else 'FAIL', name))

    def nchk(name, cond):
        nonlocal ok
        ok = ok and (not cond)
        lines.append('%s %s' % ('PASS (control detected)' if not cond else 'FAIL (control not detected)', name))

    t0 = time.time()
    fs, _ = ricci_funcs()
    lines.append('ricci lambdified in %.1f s' % (time.time() - t0))
    # (1) the seed (5D Schwarzschild-Tangherlini, double null) is vacuum: all residual jets vanish
    v, x0 = arb('1.7'), arb('0.3')
    Rj, Wj, R = seed_series(v)
    zero = J2.const(0)
    res, D = residual_jets(metric_fields(Rj, Wj, zero, zero, zero, x0), fs)
    mx = UM([c for k in COMPS for c in res[k].coeffs()])
    chk('seed: |d_u^k Ric| < 1e-60, k <= 4, all components (max %s)' % mx.str(3, radius=False), mx < 1e-60)
    # negative control: W_s + 1e-3 du^2 is not vacuum
    Wbad = Wj + J2({k: (S([0, 0, arb('1e-3')]) if k == (0, 0) else S([])) for k in KEYS})
    resb, _ = residual_jets(metric_fields(Rj, Wbad, zero, zero, zero, x0), fs)
    mxb = UM([c for k in COMPS for c in resb[k].coeffs()])
    nchk('control: W_s + 1e-3 du^2 gives |Ric jets| < 1e-60 (got %s)' % mxb.str(3, radius=False), mxb < 1e-60)
    # (2) the seed series against B1 (WP-DN0's seed.py): first u-derivatives and values at u = -10 +- 1e-4
    sd = B1.seed(-10, v)
    cR, cW = R.coeffs() + [arb(0)] * LB, Wj.c[(0, 0)].coeffs() + [arb(0)] * LB
    chk('seed series: d_u R_s = B1 dRu, d_u W_s = B1 dWu, W_s = B1 W (overlap, rad < 1e-60)',
        cR[1].overlaps(sd.dRu) and cW[1].overlaps(sd.dWu) and cW[0].overlaps(sd.W) and abs(cR[1] - sd.dRu) < 1e-60)
    worst = arb(0)
    for dl in (arb('1e-4'), arb('-1e-4')):
        ev = sum(cR[k] * dl ** k for k in range(LB))
        worst = UM([worst, ev - B1.Rs(-10 + dl, v)])
    chk('seed series: R_s(-10 +- 1e-4, v) = B1 Rs to 1e-25 (got %s)' % worst.str(3, radius=False), worst < 1e-25)
    sd2 = B1.seed(-10, v + arb('1e-10'))
    nchk('control: B1 at v + 1e-10 agrees with the series to 1e-60', abs(cR[1] - sd2.dRu) < 1e-60)
    v_ders = [(Rj.c[(1, 0)].coeffs() or [arb(0)])[0], 2 * (Rj.c[(2, 0)].coeffs() or [arb(0)])[0]]
    h = arb('1e-20')
    fd1 = (B1.Rs(-10, v + h) - B1.Rs(-10, v - h)) / (2 * h)
    fd2 = (B1.Rs(-10, v + h) - 2 * B1.Rs(-10, v) + B1.Rs(-10, v - h)) / (h * h)
    chk('seed: d_v R_s, d_v^2 R_s against B1 central differences (1e-30, 1e-15)',
        abs(v_ders[0] - fd1) < 1e-30 and abs(v_ders[1] - fd2) < 1e-15)
    # (3) g-hat's order-1 jets against b6.hat_fields (the B6 route) at one point of (1, D_A)
    blocks = blocks_for(ghat.CASE_S1A, '1A')
    tau, t0 = tau_series('1A')
    chk('t0 from the series = ghat.t0_first (overlap)', t0.overlaps(ghat.t0_first()[0]))
    Gc = grid_coeffs(blocks, '1A', [v], [x0], t0)
    corr = {F: corr_j2(Gc, F, 0, 0, v, tau, '1A') for F in ghat.FIELDS}
    Rh, Wh = Rj + corr['R'], Wj + corr['W']
    fields = metric_fields(Rh, Wh, corr['m'], corr['n'], corr['s'], x0)
    G1, _, _ = b6.ghat_grid(ghat.CASE_S1A, '1A', [v], [x0])
    Gp = {key: {c: G1[key][c][0, 0] for c in G1[key]} for key in G1}
    hat = b6.hat_fields(Gp, v, x0, B1.Rs(-10, v), '1A')
    bad = []
    for n in FN:
        dd = fields[n].ders()
        for k, (a, b2, c2) in enumerate([(1, 0, 0), (0, 1, 0), (0, 0, 1)]):
            q = (dd[(a, b2, c2)].coeffs() or [arb(0)])[0]
            if not (q.overlaps(hat[n].g[k]) and abs(q - hat[n].g[k]) < 1e-60):
                bad.append((n, k, q.str(10), hat[n].g[k].str(10)))
        if not (dd[(0, 0, 0)].coeffs() or [arb(0)])[0].overlaps(hat[n].a):
            bad.append((n, 'val'))
    chk('g-hat jets (b7) = b6.hat_fields values and first derivatives at (1.7, 0.3) %s' % (bad[:2] if bad else ''),
        not bad)
    # (4) residual of g-hat at that point: finite, and a perturbed integer moves it
    res, D = residual_jets(fields, fs)
    nr = frame_norms(res, D)
    lines.append('(1, D_A) residual jets at (v, x) = (1.7, 0.3), k-hat norms of d_u^k Ric / k!: %s'
                 % ', '.join(q.str(3, radius=False) for q in nr))
    chk('residual jets finite', all(q.is_finite() for q in nr))
    key = (1, 'R')
    blk = blocks[key]
    a_, b_, zz = blk['rows'][len(blk['rows']) // 2]
    blocks2 = dict(blocks)
    rows2 = list(blk['rows'])
    rows2[len(rows2) // 2] = (a_, b_, [zz[0] + 10 ** 6] + list(zz[1:]))
    blocks2[key] = dict(blk, rows=rows2)
    Gc2 = grid_coeffs(blocks2, '1A', [v], [x0], t0)
    corr2 = {F: corr_j2(Gc2, F, 0, 0, v, tau, '1A') for F in ghat.FIELDS}
    fields2 = metric_fields(Rj + corr2['R'], Wj + corr2['W'], corr2['m'], corr2['n'], corr2['s'], x0)
    res2, D2 = residual_jets(fields2, fs)
    nr2 = frame_norms(res2, D2)
    nchk('control: an integer of block (1, R) + 10^6 leaves the residual jets unchanged',
         all(abs(nr2[k] - nr[k]) < arb(10) ** (-blk['p']) for k in range(L)))
    lines.append('selftest cpu %.1f s' % (time.process_time()))
    return ok, lines


# ---------------------------------------------------------------- run
def parse_vs(s):
    a, b, h = (arb(q) for q in s.split(':'))
    n = int(round(float((b - a) / h))) + 1
    return [a + h * i for i in range(n)], s


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--selftest', action='store_true')
    ap.add_argument('--case', default=ghat.CASE_S1A)
    ap.add_argument('--layout', default='1A')
    ap.add_argument('--nx', type=int, default=17)
    ap.add_argument('--vs', default='0.5:3.5:0.25')
    ap.add_argument('--out')
    a = ap.parse_args()
    if a.selftest:
        ok, lines = selftest()
        print('\n'.join(lines))
        print('SELFTEST', 'PASS' if ok else 'FAIL')
        sys.exit(0 if ok else 1)
    ctx.prec = 256
    ctx.cap = 400
    import seed as B1
    t00 = time.process_time()
    fs, _ = ricci_funcs()
    vs, vspec = parse_vs(a.vs)
    xs = [(arb.pi() * (2 * i + 1) / (2 * a.nx)).cos() for i in range(a.nx)]
    blocks = blocks_for(a.case, a.layout)
    tau, t0 = tau_series(a.layout)
    Gc = grid_coeffs(blocks, a.layout, vs, xs, t0)
    t1 = time.process_time()
    rows = []
    mx = [arb(0)] * L
    arg = [None] * L
    GJ = {}
    for iv, v in enumerate(vs):
        Rj, Wj, R = seed_series(v)
        for ix, x0 in enumerate(xs):
            corr = {F: corr_j2(Gc, F, iv, ix, v, tau, a.layout) for F in ghat.FIELDS}
            fields = metric_fields(Rj + corr['R'], Wj + corr['W'], corr['m'], corr['n'], corr['s'], x0)
            # g-hat's jets on the left edge u = -10: d_u^d d_v^i d_x^j of (g-hat - seed) per field F (d <= 6, i + j <= 2),
            # and the pure u-jets of the full metric functions g1 g2 g3 W b (d <= 6); exact upper bounds, maxima over the grid
            for F in ghat.FIELDS:
                for k in KEYS:
                    cs = corr[F].c[k].coeffs()
                    kf = 2 if k in ((2, 0), (0, 2)) else 1
                    fd = 1
                    for d in range(min(LB, len(cs))):
                        fd *= max(d, 1)
                        q = b6.ub(abs(cs[d]) * (fd * kf))
                        key = 'corr_%s_v%dx%d_u%d' % (F, k[0], k[1], d)
                        if key not in GJ or q > GJ[key][0]:
                            GJ[key] = (q, (float(v), float(x0)))
            for n_ in FN:
                cs = fields[n_].c[(0, 0)].coeffs()
                fd = 1
                for d in range(min(LB, len(cs))):
                    fd *= max(d, 1)
                    q = b6.ub(abs(cs[d]) * fd)
                    key = 'full_%s_u%d' % (n_, d)
                    if key not in GJ or q > GJ[key][0]:
                        GJ[key] = (q, (float(v), float(x0)))
            res, D = residual_jets(fields, fs)
            nr = frame_norms(res, D)
            fact = 1
            row = {'v': float(v), 'x': float(x0)}
            for k in range(L):
                fact *= max(k, 1)
                q = b6.ub(nr[k] * fact)        # |d_u^k Ric|, k-hat norm of the chart u-derivative
                row['k%d' % k] = q.str(4, radius=False)
                if q > mx[k]:
                    mx[k], arg[k] = q, (float(v), float(x0))
            rows.append(row)
        print('v %.3f' % float(v), ' '.join('k%d %s' % (k, mx[k].str(3, radius=False)) for k in range(L)), flush=True)
    case_md5 = hashlib.md5(open(os.path.join(a.case, 'case.txt') if os.path.isdir(a.case) else a.case, 'rb').read()).hexdigest()
    res = {'meta': {'case': a.case, 'case_md5': case_md5, 'layout': a.layout, 'vs': vspec, 'nx': a.nx,
                    'code_md5': hashlib.md5(open(__file__, 'rb').read()).hexdigest(),
                    'cpu': {'setup': t1 - t00, 'points': time.process_time() - t1}},
           'max': {'k%d' % k: (mx[k].str(5, radius=False), arg[k]) for k in range(L)},
           'ghat_jets': {key: (q.str(5, radius=False), at) for key, (q, at) in sorted(GJ.items())}, 'rows': rows}
    json.dump(res, open(a.out, 'w'), indent=0)
    print(json.dumps(res['max']), res['meta']['cpu'])
    # summary: per field and u-order, the largest (g-hat - seed) jet over the tangential orders i + j <= 2
    for F in ghat.FIELDS:
        print('corr', F, ' '.join('u%d %s' % (d, max((GJ[k][0] for k in GJ if k.startswith('corr_%s_' % F) and
                                                      k.endswith('_u%d' % d)), default=arb(0)).str(3, radius=False))
                                  for d in range(LB)))
    for n_ in FN:
        print('full', n_, ' '.join('u%d %s' % (d, GJ['full_%s_u%d' % (n_, d)][0].str(3, radius=False))
                                   for d in range(LB) if 'full_%s_u%d' % (n_, d) in GJ))


if __name__ == '__main__':
    main()
