#!/usr/bin/env python3
"""WP-DN1, task B6 (and the pointwise parts of B4): on the grid of N1 used by dev_n1.py, evaluate g-hat (ghat.py)
and the development g' (dev_n1.py output), and compute at every grid point (k-hat norms, Frobenius in the
k-hat-orthonormal frame (e0, e1, f1, f2, f3) of g-hat, lem:tl5-xt-gauge (a)):
  |g_N - ghat|                        -> eps0 (lem:tl5-xt-gauge (c))
  |D-hat(g' - ghat)| (u, v, x parts)  -> eps1
  |g_N^-1 - ghat^-1|
  e^{2W} |Ups(g')|, Ups(g')^mu = g'^{ab} (Gamma'^mu_ab - Gamma-hat^mu_ab)   -> Y1 (thm:tl5-wg-data)
  K1 by the formula of lem:tl5-xt-gauge (a) with g-hat's fields, and K1 from its definition
     (1/2)|nabla-hat_{d_v} k-hat| + (1/2)|tr chi| computed with Gamma-hat (a check of (a))
  xi' by the transport eq:tl5-wg-transport along each generator (RK4 on the grid), |xi'| and xi1.
Usage: b6.py --case DIR --dev 'GLOB' --out FILE [--layout 1A]
"""
import argparse, glob, json, os, pickle, sys, time, hashlib
from flint import arb, arb_mat, ctx, arb_series
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ghat

VBOX = [('1/2', '21231/10000'), ('18769/10000', '7171/2000')]
LAYOUTS = {
    # first xi-box and the v-boxes (def:appc-layouts; v transition c'_1 = 2, d' = 3/80 in every case)
    '1A': {'xi1': ('-1821/200', '-7891/1000'), 'vbox': VBOX},
    '2A': {'xi1': ('-1821/200', '-7891/1000'), 'vbox': VBOX},
    '2S': {'xi1': ('-1821/200', '-827/125'), 'vbox': VBOX},
    '1S': {'xi1': ('-1821/200', '-7447/1000'), 'vbox': VBOX},
    # B-SOLV's pilot s2A (seed 2, D_A, P-APPC's layout A: boxes from s2A.cfg, tables tab_30_z.pkl)
    'pilot': {'xi1': ('-9169/1000', '-7891/1000'), 'vbox': [('4145/10000', '21231/10000'), ('18769/10000', '35855/10000')]},
}


def pilot_blocks(path):
    """tab_<p>_z.pkl of B-SOLV (dict 'i_j_F' -> (p, z[a,b,k]) 0-based) -> the read_blocks format for i = 0"""
    zs = pickle.load(open(path, 'rb'))
    out = {}
    for key, (p, z) in zs.items():
        i, j, F = key.split('_')
        if int(i) != 0:
            continue
        rows = []
        Nt, Ns, Me = (d - 1 for d in z.shape)
        for a_ in range(Nt + 1):
            for b_ in range(Ns + 1):
                zz = [int(q) for q in z[a_, b_, :]]
                if any(zz):
                    rows.append((a_, b_, zz))
        out[(int(j) + 1, F)] = {'p': int(p), 'Nt': Nt, 'Ns': Ns, 'Me': Me, 'rows': rows}
    return out


def Q(s):
    if '/' in s:
        a, b = s.split('/')
        return arb(int(a)) / int(b)
    return arb(s)


class D1:
    """value and gradient (d_u, d_v, d_x)"""
    __slots__ = ('a', 'g')

    def __init__(self, a, g):
        self.a, self.g = a, g

    def __add__(s, o):
        if isinstance(o, D1):
            return D1(s.a + o.a, [x + y for x, y in zip(s.g, o.g)])
        return D1(s.a + o, s.g)
    __radd__ = __add__

    def __neg__(s):
        return D1(-s.a, [-x for x in s.g])

    def __sub__(s, o):
        return s + (-o)

    def __rsub__(s, o):
        return (-s) + o

    def __mul__(s, o):
        if isinstance(o, D1):
            return D1(s.a * o.a, [s.a * y + o.a * x for x, y in zip(s.g, o.g)])
        return D1(s.a * o, [x * o for x in s.g])
    __rmul__ = __mul__

    def __truediv__(s, o):
        if isinstance(o, D1):
            return s * o.inv()
        return D1(s.a / o, [x / o for x in s.g])

    def inv(s):
        i = 1 / s.a
        return D1(i, [-x * i * i for x in s.g])

    def exp(s):
        e = s.a.exp()
        return D1(e, [x * e for x in s.g])

    def log(s):
        return D1(s.a.log(), [x / s.a for x in s.g])


def sqp(a):
    """sqrt of the nonnegative part of a ball (a sum of squares).
    NB python-flint 0.9.0: arb ** 2 of a ball containing 0 is NaN, so squares are written x * x."""
    hi = a.mid() + a.rad()
    lo = a.mid() - a.rad()
    if lo < 0:
        lo = arb(0)
    sh, sl = hi.sqrt(), lo.sqrt()
    return arb((sh.mid() + sl.mid()) / 2, ((sh.mid() + sh.rad()) - (sl.mid() - sl.rad())) / 2)


def metric(g1, g2, g3, W, b):
    """components (5x5 of D1 or 0) of eq:tl5-metric in the log variables of ricci_sym.py"""
    E1 = g1.exp()
    z = None
    G = [[z] * 5 for _ in range(5)]
    G[0][0] = E1 * b * b
    G[0][1] = G[1][0] = -2 * (2 * W).exp()
    G[0][2] = G[2][0] = -(E1 * b)
    G[2][2] = E1
    G[3][3] = g2.exp()
    G[4][4] = g3.exp()
    iE2W = (-2 * W.a).exp()
    Gi = [[arb(0)] * 5 for _ in range(5)]
    Gi[0][1] = Gi[1][0] = -iE2W / 2
    Gi[1][2] = Gi[2][1] = -iE2W * b.a / 2
    Gi[2][2] = 1 / E1.a
    Gi[3][3] = 1 / G[3][3].a
    Gi[4][4] = 1 / G[4][4].a
    return G, Gi


def christoffel(G, Gi):
    """Gamma[a][b][c] (arb), d_phi = 0"""
    def dG(d, c, k):  # d_k g_dc
        e = G[d][c]
        if e is None or k > 2:
            return arb(0)
        return e.g[k]
    low = [[[dG(d, c, b) + dG(d, b, c) - dG(b, c, d) for c in range(5)] for b in range(5)] for d in range(5)]
    Gam = [[[arb(0)] * 5 for _ in range(5)] for _ in range(5)]
    for a in range(5):
        for b in range(5):
            for c in range(b, 5):
                s = arb(0)
                for d in range(5):
                    if Gi[a][d] != 0:
                        s += Gi[a][d] * low[d][b][c]
                Gam[a][b][c] = Gam[a][c][b] = s / 2
    return Gam


def val(G):
    return arb_mat([[arb(0) if e is None else e.a for e in row] for row in G])


def point(dev, hat, x):
    """dev, hat: dicts of D1 for g1, g2, g3, W, b; R_v, R (data); returns the pointwise quantities"""
    Gp, Gpi = metric(dev['g1'], dev['g2'], dev['g3'], dev['W'], dev['b'])
    Gh, Ghi = metric(hat['g1'], hat['g2'], hat['g3'], hat['W'], hat['b'])
    Gamh = christoffel(Gh, Ghi)
    Gamp = christoffel(Gp, Gpi)
    # frame of g-hat
    Om = hat['W'].a.exp()
    bh = hat['b'].a
    E = arb_mat(5, 5)
    E[0, 0], E[1, 0], E[2, 0] = 1 / (2 * Om), 1 / (2 * Om), bh / (2 * Om)
    E[0, 1], E[1, 1], E[2, 1] = -1 / (2 * Om), 1 / (2 * Om), -bh / (2 * Om)
    E[2, 2] = 1 / Gh[2][2].a.sqrt()
    E[3, 3] = 1 / Gh[3][3].a.sqrt()
    E[4, 4] = 1 / Gh[4][4].a.sqrt()
    gh = val(Gh)
    eta = arb_mat(5, 5)
    eta[0, 0] = -1
    for i in range(1, 5):
        eta[i, i] = 1
    Einv = eta * E.transpose() * gh
    ET = E.transpose()
    # A = g' - ghat
    A = arb_mat(5, 5)
    dA = [arb_mat(5, 5) for _ in range(3)]
    for a in range(5):
        for b in range(5):
            p, h = Gp[a][b], Gh[a][b]
            if p is None:
                continue
            A[a, b] = p.a - h.a
            for k in range(3):
                dA[k][a, b] = p.g[k] - h.g[k]
    fro = lambda M: sqp(sum(M[i, j] * M[i, j] for i in range(5) for j in range(5)))
    eps0 = fro(ET * A * E)
    # D-hat A: (D_c A)_ab = d_c A_ab - Gam^d_ca A_db - Gam^d_cb A_ad, c = u, v, x, phi1, phi2
    DA = []
    for c in range(5):
        M = arb_mat(5, 5)
        for a in range(5):
            for b in range(a, 5):
                s = dA[c][a, b] if c < 3 else arb(0)
                for d in range(5):
                    s -= Gamh[d][c][a] * A[d, b] + Gamh[d][c][b] * A[a, d]
                M[a, b] = M[b, a] = s
        DA.append(ET * M * E)
    # contract the derivative index with E
    tot = arb(0)
    parts = [arb(0)] * 5
    for cf in range(5):
        M = arb_mat(5, 5)
        for c in range(5):
            if E[c, cf] != 0:
                M += DA[c] * E[c, cf]
        s = sum(M[i, j] * M[i, j] for i in range(5) for j in range(5))
        parts[cf] = s
        tot += s
    eps1 = sqp(tot)
    # proxy for Xi_1 (LEMMAS D7): |D-hat_{e3-hat}(g' - ghat)|, e3-hat = d_u + beta-hat d_x (def:tl5-wg-background)
    M3 = DA[0] + DA[2] * bh
    xi1p = sqp(sum(M3[i, j] * M3[i, j] for i in range(5) for j in range(5)))
    # inverse difference
    B = arb_mat(5, 5)
    for a in range(5):
        for b in range(5):
            B[a, b] = Gpi[a][b] - Ghi[a][b]
    dinv = fro(Einv * B * Einv.transpose())
    # Upsilon(g')
    Ups = arb_mat(5, 1)
    for mu in range(5):
        s = arb(0)
        for a in range(5):
            for b in range(5):
                if Gpi[a][b] != 0:
                    s += Gpi[a][b] * (Gamp[mu][a][b] - Gamh[mu][a][b])
        Ups[mu, 0] = s
    Uf = Einv * Ups
    nU = sqp(sum(Uf[i, 0] * Uf[i, 0] for i in range(5)))
    e2W = (2 * dev['W'].a).exp()
    # K1 by lem:tl5-xt-gauge (a), g-hat fields; tr chi with the data's R
    Wh = hat['W']
    Gx = Gh[2][2].a
    zeta = (-2 * Wh.a).exp() * Gx * hat['b'].g[1] / 4
    ax = Wh.g[2] + zeta
    trchi = 3 * dev['Rv'] / dev['R']
    K1f = 2 ** arb('0.5') * sqp(Wh.g[1] * Wh.g[1] + Om * Om * ax * ax / Gx) + trchi / 2
    # K1 from the definition: (1/2)|nabla-hat_v khat| + (1/2)|tr chi|
    e0 = [E[i, 0] for i in range(5)]
    de0 = [arb(0)] * 5
    de0[2] = hat['b'].g[1] / (2 * Om)
    de0 = [de0[i] - e0[i] * Wh.g[1] for i in range(5)]
    e0f = [sum(gh[a, b] * e0[b] for b in range(5)) for a in range(5)]
    de0f = [sum((Gh[a][b].g[1] if Gh[a][b] is not None else 0) * e0[b] + gh[a, b] * de0[b] for b in range(5))
            for a in range(5)]
    kh = arb_mat(5, 5)
    dkh = arb_mat(5, 5)
    for a in range(5):
        for b in range(5):
            kh[a, b] = gh[a, b] + 2 * e0f[a] * e0f[b]
            dkh[a, b] = (Gh[a][b].g[1] if Gh[a][b] is not None else 0) + 2 * (de0f[a] * e0f[b] + e0f[a] * de0f[b])
    Nk = arb_mat(5, 5)
    for a in range(5):
        for b in range(5):
            s = dkh[a, b]
            for d in range(5):
                s -= Gamh[d][1][a] * kh[d, b] + Gamh[d][1][b] * kh[a, d]
            Nk[a, b] = s
    K1d = fro(ET * Nk * E) / 2 + abs(trchi) / 2
    # transport coefficient for xi': d_v xi^mu = -Gam^mu_{v nu} xi^nu - (trchi/2) xi^mu - e^{2W} Ups^mu
    M = arb_mat(5, 5)
    for mu in range(5):
        for nu in range(5):
            M[mu, nu] = -Gamh[mu][1][nu] - (trchi / 2 if mu == nu else 0)
    return {'eps0': eps0, 'eps1': eps1, 'eps1_parts': parts, 'Xi1p': xi1p, 'dinv': dinv, 'Ups': nU, 'e2WUps': e2W * nU,
            'K1f': K1f, 'K1d': K1d, 'Om': Om, 'e2W': e2W, 'M': M, 'S': Ups * (-e2W), 'Einv': Einv}


def fields_from_dev(rec, x):
    """D1 fields of g' at a grid point from a dev_n1 row (strings) -- jets: [value, d_x, d_x^2/2, ...]"""
    A = lambda k, j=0: arb(rec[k][j])
    R, Rx, Rv = A('R'), A('R', 1), A('Rv')
    m, mx, mv = A('m'), A('m', 1), A('mv')
    n, nx, nv = A('n'), A('n', 1), A('nv')
    s, sx, sv = A('s'), A('s', 1), A('sv')
    r = A('r')
    X = D1(arb(x), [arb(0), arb(0), arb(1)])
    P = (2 * (1 + arb(x)) * m - (1 - arb(x)) * n) / 3
    Qv = (2 * (1 - arb(x)) * n - (1 + arb(x)) * m) / 3
    Px = (2 * m + 2 * (1 + arb(x)) * mx + n - (1 - arb(x)) * nx) / 3
    Qx = (-2 * n + 2 * (1 - arb(x)) * nx - m - (1 + arb(x)) * mx) / 3
    Pv = (2 * (1 + arb(x)) * mv - (1 - arb(x)) * nv) / 3
    Qvv = (2 * (1 - arb(x)) * nv - (1 + arb(x)) * mv) / 3
    lnR = R.log()
    xx = arb(x)
    g1 = 2 * lnR - 2 * (P + Qv) - (4 * (1 - xx * xx)).log()
    g2 = 2 * lnR + ((1 + xx) / 2).log() + 2 * P
    g3 = 2 * lnR + ((1 - xx) / 2).log() + 2 * Qv
    g1v = 2 * Rv / R - 2 * (Pv + Qvv)
    g2v = 2 * Rv / R + 2 * Pv
    g3v = 2 * Rv / R + 2 * Qvv
    g1x = 2 * Rx / R - 2 * (Px + Qx) + 2 * xx / (1 - xx * xx)
    g2x = 2 * Rx / R + 1 / (1 + xx) + 2 * Px
    g3x = 2 * Rx / R - 1 / (1 - xx) + 2 * Qx
    W = (1 - 1 / (r * r)) / (2 * (1 - arb(1) / 100))
    W = W.log() / 2
    Wv = 1 / (2 * r ** 3)
    beta = (1 - xx * xx) * s
    bv = (1 - xx * xx) * sv
    bx = -2 * xx * s + (1 - xx * xx) * sx
    dev = {'g1': D1(g1, [A('g1u'), g1v, g1x]), 'g2': D1(g2, [A('g2u'), g2v, g2x]),
           'g3': D1(g3, [A('g3u'), g3v, g3x]), 'W': D1(W, [A('Wu'), Wv, arb(0)]),
           'b': D1(beta, [A('bu'), bv, bx]), 'R': R, 'Rv': Rv, 'r': r}
    return dev


def Phi_series(s0, n=3):
    """Phi(s0 + t) as arb_series in t (def:appc-pou), length n"""
    if s0 <= 0:
        return [arb(0)] * n
    if s0 >= 1:
        return [arb(1)] + [arb(0)] * (n - 1)
    t = arb_series([arb(s0), arb(1)], prec=n)
    a = (-(t.inv())).exp()
    b = (-((1 - t).inv())).exp()
    return (a / (a + b)).coeffs() + [arb(0)] * (n - len((a / (a + b)).coeffs()))


def psi(v):
    """psi_1, psi_2 and their v-derivatives at v (c'_1 = 2, d' = 3/80)"""
    c, d = arb(2), arb(3) / 80
    s0 = (v - c + d) / (2 * d)
    ph = Phi_series(s0, 2)
    p0, p1 = ph[0], ph[1] / (2 * d)
    return (1 - p0, -p1), (p0, p1)


def hat_fields(G, v, x, r, layout):
    """D1 fields of g-hat at (u=-10, v, x). G[(j,F)][(d,e,f)] = value of G^F_1j derivative (t^d sigma^e x^f)."""
    lo, hi = (Q(s) for s in LAYOUTS[layout]['xi1'])
    h1 = (hi - lo) / 2
    a = arb(1) / 500
    dtdu = 1 / (h1 * (a * a + 81).sqrt())
    (p1, p1v), (p2, p2v) = psi(v)
    w = v - arb('0.5')
    w4, w3 = w ** 4, 4 * w ** 3
    vb = LAYOUTS[layout]['vbox']
    hv = [(Q(vb[j][1]) - Q(vb[j][0])) / 2 for j in range(2)]
    out = {}
    for F in ghat.FIELDS:
        val = du = dv = dx = arb(0)
        for j, (ps, psv) in zip((1, 2), ((p1, p1v), (p2, p2v))):
            g = G[(j, F)]
            val += ps * g[(0, 0, 0)]
            du += ps * g[(1, 0, 0)] * dtdu
            dv += psv * g[(0, 0, 0)] + ps * g[(0, 1, 0)] / hv[j - 1]
            dx += ps * g[(0, 0, 1)]
        out[F] = (w4 * val, w4 * du, w3 * val + w4 * dv, w4 * dx)
    f = 1 - 1 / (r * r)
    f10 = 1 - arb(1) / 100
    Rs = (r, -f / f10, f / 2, arb(0))
    Ws_val = (f / (2 * f10)).log() / 2
    Ws = (Ws_val, ((2 / r ** 3) * (-f / f10) / f + (arb(2) / 1000) / f10) / 2, 1 / (2 * r ** 3), arb(0))
    D = {}
    R = D1(Rs[0] + out['R'][0], [Rs[k] + out['R'][k] for k in (1, 2, 3)])
    W = D1(Ws[0] + out['W'][0], [Ws[k] + out['W'][k] for k in (1, 2, 3)])
    m = D1(out['m'][0], list(out['m'][1:]))
    n = D1(out['n'][0], list(out['n'][1:]))
    s = D1(out['s'][0], list(out['s'][1:]))
    X = D1(arb(x), [arb(0), arb(0), arb(1)])
    P = (2 * (1 + X) * m - (1 - X) * n) / 3
    Qf = (2 * (1 - X) * n - (1 + X) * m) / 3
    lnR = R.log()
    g1 = 2 * lnR - 2 * (P + Qf) - (4 * (1 - X * X)).log()
    g2 = 2 * lnR + ((1 + X) / 2).log() + 2 * P
    g3 = 2 * lnR + ((1 - X) / 2).log() + 2 * Qf
    b = (1 - X * X) * s
    return {'g1': g1, 'g2': g2, 'g3': g3, 'W': W, 'b': b, 'R': R}


def ghat_grid(case_dir, layout, vs, xs, D=1, prec=256):
    """G[(j,F)][(d,e,f)] -> list over v of list over x (arb), for (d,e,f) in the first-order set (or all d <= D)"""
    ctx.prec = prec
    if layout == 'pilot':
        blocks = pilot_blocks(case_dir)
    else:
        blocks = ghat.read_blocks(os.path.join(case_dir, 'case.txt'), 1)
    vb = LAYOUTS[layout]['vbox']
    lo, hi = (Q(s) for s in LAYOUTS[layout]['xi1'])
    m1, h1 = (lo + hi) / 2, (hi - lo) / 2
    t0 = (ghat.xi0() - m1) / h1
    col = ghat.Collapsed(blocks, t0, D)
    out = {}
    combos = [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)] + [(d, 0, 0) for d in range(2, D + 1)]
    for (j, F), mats in col.C.items():
        p, Nt, Ns, Me = col.meta[(j, F)]
        mv, hv = (Q(vb[j - 1][0]) + Q(vb[j - 1][1])) / 2, (Q(vb[j - 1][1]) - Q(vb[j - 1][0])) / 2
        sig = [(v - mv) / hv for v in vs]
        Ts = ghat.tmat(sig, Ns, 1)
        Tx = ghat.tmat(xs, Me, 1)
        out[(j, F)] = {}
        for (d, e, f) in combos:
            Mx = Ts[e] * mats[d] * Tx[f].transpose()
            out[(j, F)][(d, e, f)] = Mx
    return out, t0, blocks


def ub(a):
    """upper bound of a ball, as an exact arb"""
    return a.mid() + a.rad()


def selftest():
    """Analytic checks of point() and of the constants of thm:tl5-xt (c), each with a negative control."""
    ctx.prec = 256
    ctx.cap = 400
    out, ok = [], True

    def chk(name, cond):
        nonlocal ok
        ok = ok and bool(cond)
        out.append('%s %s' % ('PASS' if cond else 'FAIL', name))

    def nchk(name, cond):  # negative control: the check must FAIL on the wrong input
        nonlocal ok
        ok = ok and (not cond)
        out.append('%s %s' % ('PASS (control detected)' if not cond else 'FAIL (control not detected)', name))

    mk = lambda a, e='0', g=('0.1', '0.2', '0.3'): D1(arb(a) + arb(e), [arb(q) for q in g])
    base = {'g1': ('3.4',), 'g2': ('4.2',), 'g3': ('3.6',), 'W': ('-0.34',), 'b': ('-2e-6',)}
    hat = {k: mk(v[0]) for k, v in base.items()}
    d = arb('1e-50')
    # (1) g1' = g1hat + d: A = d e^{g1} (b^2, -b; -b, 1) in (u, x), which in the frame is d f_x (x) f_x -> eps0 = d
    dev = {k: mk(v[0]) for k, v in base.items()}
    dev['g1'] = mk('3.4', '1e-50')
    dev.update({'R': arb(10), 'Rv': arb('0.5')})
    q = point(dev, hat, arb('0.3'))
    chk('eps0 = 1e-50 for g1 + 1e-50 (analytic)', q['eps0'].overlaps(d) and q['eps0'].rad() < 1e-70)
    chk('|g^-1 - ghat^-1| = 1e-50 for g1 + 1e-50 (analytic, first order)', abs(q['dinv'] - d) < arb('1e-74'))
    nchk('control: eps0 = 2e-50 claimed for g1 + 1e-50', q['eps0'].overlaps(2 * d))
    # (2) W' = What + d: A = -4 e^{2W} d (du dv + dv du)/... -> frame entries -2d, +2d -> eps0 = 2 sqrt2 d
    dev2 = {k: mk(v[0]) for k, v in base.items()}
    dev2['W'] = mk('-0.34', '1e-50')
    dev2.update({'R': arb(10), 'Rv': arb('0.5')})
    q2 = point(dev2, hat, arb('0.3'))
    chk('eps0 = 2 sqrt2 1e-50 for W + 1e-50 (analytic, first order)', abs(q2['eps0'] - 2 * arb(2).sqrt() * d) < arb('1e-74'))
    nchk('control: eps0 = 1e-50 claimed for W + 1e-50', abs(q2['eps0'] - d) < arb('1e-74'))
    # (3) g' = ghat: everything vanishes exactly
    dev3 = {k: mk(v[0]) for k, v in base.items()}
    dev3.update({'R': arb(10), 'Rv': arb('0.5')})
    q3 = point(dev3, hat, arb('0.3'))
    chk("g' = ghat gives eps0 = eps1 = Ups = 0", all(q3[k].contains(0) and q3[k].rad() < 1e-60 for k in ('eps0', 'eps1', 'Ups')))
    # (4) K1 by the formula of lem:tl5-xt-gauge (a) equals K1 from its definition (generic jets)
    chk('K1 formula (a) = K1 definition', q['K1f'].overlaps(q['K1d']) and abs(q['K1f'] - q['K1d']) < 1e-60)
    hat_b = dict(hat)
    hat_b['b'] = D1(hat['b'].a, [hat['b'].g[0], 2 * hat['b'].g[1] + 1, hat['b'].g[2]])
    qb = point(dev, hat_b, arb('0.3'))
    nchk('control: K1 formula with d_v beta altered vs the unaltered definition', abs(qb['K1f'] - q['K1d']) < 1e-60)
    # (5) the constants of thm:tl5-xt (c): e+^2 = f(r_e)/(2 f(10)), e-^2 = f(r_s)/(2 f(10)) on N1
    f = lambda r: 1 - 1 / (r * r)
    # [R-WP-DN1 fix] r_s, r_e as the brackets of lem:tl5-xt-k1 (87:3062-3064), each certified by the sign of v - 1/2,
    # v - 7/2 at its ends (v is increasing), so that the products below are evaluated on balls containing r_s, r_e.
    vr = lambda r: 2 * (r - 10) + (11 * (r - 1) / (9 * (r + 1))).log()
    rs_lo, rs_hi, re_lo, re_hi = arb('10.24756039'), arb('10.24756040'), arb('11.73508635'), arb('11.73508636')
    chk('v(10.24756039) < 1/2 < v(10.24756040), v(11.73508635) < 7/2 < v(11.73508636)',
        vr(rs_lo) < arb('0.5') < vr(rs_hi) and vr(re_lo) < arb('3.5') < vr(re_hi))
    rs, re = rs_lo.union(rs_hi), re_lo.union(re_hi)
    ep2, em2 = f(re) / (2 * f(arb(10))), f(rs) / (2 * f(arb(10)))
    chk('e+^2 <= 0.501384 and e-^2 >= 0.500241', ep2 < arb('0.501384') and em2 > arb('0.500241'))
    C = (2 * arb(8) / 7).sqrt() * arb(3) / 2 * arb(5) / 4 * (arb(5).sqrt() + arb(1) / 4) * ep2 / em2.sqrt()
    chk('sqrt2 (8/7)^1/2 (3/2)(5/4)(sqrt5 + 1/4) e+^2/e- <= 4.996 (got %s)' % C.str(8), C < arb('4.996'))
    nchk('control: the same product <= 4.995', C < arb('4.995'))
    C3 = 3 * arb('4.996') * (arb('0.33')).exp()
    chk('3 x 4.996 x e^0.33 <= 20.9 (got %s)' % C3.str(8), C3 < arb('20.9'))
    nchk('control: 3 x 4.996 x e^0.33 <= 20.8', C3 < arb('20.8'))
    return ok, out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--selftest', action='store_true')
    ap.add_argument('--case', default=ghat.CASE_S1A)
    ap.add_argument('--layout', default='1A')
    ap.add_argument('--dev')
    ap.add_argument('--out')
    ap.add_argument('--every', type=int, default=1, help='use every k-th v row (cost control)')
    a = ap.parse_args()
    if a.selftest:
        ok, lines = selftest()
        print('\n'.join(lines))
        print('SELFTEST', 'PASS' if ok else 'FAIL')
        sys.exit(0 if ok else 1)
    ctx.prec = 256
    ctx.cap = 400
    t00 = time.time()
    files = sorted(glob.glob(a.dev))
    devs = [pickle.load(open(fn, 'rb')) for fn in files]
    xs = [arb(dv['meta']['x']) for dv in devs]
    rows0 = devs[0]['rows'][::a.every]
    vs = [arb(r['v']) for r in rows0]
    G, t0, blocks = ghat_grid(a.case, a.layout, vs, xs)
    t1 = time.time()
    res = {'per_x': [], 'meta': {'case': a.case, 'layout': a.layout, 'dev_files': files, 't0': t0.str(40),
                                 'nv': len(vs), 'nx': len(xs)}}
    keys = ['eps0', 'eps1', 'dinv', 'e2WUps', 'K1f', 'K1d', 'Xi1p']
    glob_max = {k: (arb(0), None) for k in keys}
    minOm = None
    xi_max = arb(0)
    for ix, dv in enumerate(devs):
        rows = dv['rows'][::a.every]
        x = xs[ix]
        loc = {k: (arb(0), None) for k in keys}
        Ms, Ss, Einvs, vv, dinvs, Oms, e2Ws = [], [], [], [], [], [], []
        for iv, rec in enumerate(rows):
            v = arb(rec['v'])
            dev = fields_from_dev(rec, x)
            Gp = {key: {c: G[key][c][iv, ix] for c in G[key]} for key in G}
            hat = hat_fields(Gp, v, x, dev['r'], a.layout)
            q = point(dev, hat, x)
            for k in keys:
                u_ = ub(q[k])
                if loc[k][1] is None or u_ > loc[k][0]:
                    loc[k] = (u_, float(v))
            minOm = q['Om'] if minOm is None or q['Om'] < minOm else minOm
            Ms.append(q['M'])
            Ss.append(q['S'])
            Einvs.append(q['Einv'])
            vv.append(v)
            dinvs.append(ub(q['dinv']))
            Oms.append(q['Om'])
            e2Ws.append(q['e2W'])
        # xi' transport, RK4 with step 2*dv using the middle row (rows must be equally spaced)
        xi = arb_mat(5, 1)
        xmax = arb(0)
        Tmax = arb(0)
        xis = []
        for i in range(0, len(vv) - 2, 2):
            hh = vv[i + 2] - vv[i]
            fF = lambda k, y: Ms[k] * y + Ss[k]
            k1 = fF(i, xi)
            k2 = fF(i + 1, xi + k1 * (hh / 2))
            k3 = fF(i + 1, xi + k2 * (hh / 2))
            k4 = fF(i + 2, xi + k3 * hh)
            xi = xi + (k1 + 2 * k2 + 2 * k3 + k4) * (hh / 6)
            xf = Einvs[i + 2] * xi
            nx_ = sqp(sum(xf[j, 0] * xf[j, 0] for j in range(5)))
            if ub(nx_) > xmax:
                xmax = ub(nx_)
            # left side of (T) on N1 with the computed xi': |g_N^-1 - ghat^-1| + e^{-2W} sqrt2 Om-hat |xi'|
            Tl = dinvs[i + 2] + ub(2 ** arb('0.5') * Oms[i + 2] * nx_ / e2Ws[i + 2])
            if Tl > Tmax:
                Tmax = Tl
            if (i + 2) % 10 == 0:
                xis.append((float(vv[i + 2]), [xf[j, 0].mid().str(12, radius=False) for j in range(5)]))
        xi_max = xmax if xmax > xi_max else xi_max
        rec_x = {'x': float(x), 'xi_max': xmax.str(5), 'T_lhs': Tmax.str(5), 'xi_samples': xis}
        T_glob = Tmax if (ix == 0 or Tmax > T_glob) else T_glob
        for k in keys:
            rec_x[k] = (loc[k][0].str(5), loc[k][1])
            if loc[k][0] > glob_max[k][0] or glob_max[k][1] is None:
                glob_max[k] = (loc[k][0], (float(x), loc[k][1]))
        res['per_x'].append(rec_x)
        print('x %.6f' % float(x), ' '.join('%s %s' % (k, loc[k][0].str(3, radius=False)) for k in keys),
              'xi %s' % xmax.str(3, radius=False), flush=True)
    res['max'] = {k: (glob_max[k][0].str(8), glob_max[k][1]) for k in keys}
    res['max']['xi_prime'] = xi_max.str(8)
    res['max']['T_lhs_direct'] = T_glob.str(8)
    res['minOm'] = minOm.str(10)
    res['cpu'] = {'ghat_grid': t1 - t00, 'points': time.time() - t1, 'process_cpu': time.process_time()}
    res['meta']['dev_md5'] = [hashlib.md5(open(fn, 'rb').read()).hexdigest() for fn in files]
    cf = os.path.join(a.case, 'case.txt') if os.path.isdir(a.case) else a.case
    res['meta']['case_md5'] = hashlib.md5(open(cf, 'rb').read()).hexdigest()
    res['meta']['code_md5'] = hashlib.md5(open(__file__, 'rb').read()).hexdigest()
    with open(a.out, 'w') as fh:
        json.dump(res, fh, indent=1)
    print(json.dumps(res['max'], indent=1))


if __name__ == '__main__':
    main()
