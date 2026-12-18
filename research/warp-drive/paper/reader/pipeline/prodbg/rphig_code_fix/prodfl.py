"""PHI-G: FLOAT evaluators of production's g-hat, independent of prodbg.py's rigorous path (test use only; every number
they give is a float, not a bound).

jets_float(case, U, V, X, N): the jets in (u, v, x) of R, m, n, W, s at points (arrays U, V, X of one shape), in
    g0's float jet arithmetic (g0/jets.py): the seed by g0/sources.seed (Newton in jets on e^(2R)(R-1)/(R+1) =
    e^(v-2u)(u+1)/(u-1), W_s from e^(2W)), each element's polynomial by numpy's Chebyshev derivatives in that element's
    chart, the partition in float jets, and the definition's own sum over ALL elements, F = seed + (v-1/2)^4
    sum_ij chi_i psi_j G_ij (not prodbg's own-plus-correction form).
value_mp(case, u, v, x): the five fields at one point in mpmath (dps digits), from the exact integers z (Clenshaw).
fd_derivs(case, u, v, x, N): central finite differences of value_mp, every |alpha| <= N, at steps h and 2h."""
import os, sys, math, itertools
from fractions import Fraction as Fr
import numpy as np
from numpy.polynomial import chebyshev as Ch
import mpmath as mp

HERE = os.path.dirname(os.path.abspath(__file__))
G0 = os.path.join(HERE, 'code', 'g0')
if G0 not in sys.path:
    sys.path.insert(0, G0)
import sources as SRC          # noqa: E402  (g0/sources.py)
from jets import Jet, basis, compose_chart   # noqa: E402
import prodbg as PB            # noqa: E402  (for LAYOUTS, VLAY, Case; nothing rigorous is used here)

FIELDS = PB.FIELDS


def _ends(lay):
    L = PB.LAYOUTS[lay]
    xi = [(float(c - L['d']), float(c + L['d'])) for c in L['c']]
    v = [(float(c - PB.VLAY['d']), float(c + PB.VLAY['d'])) for c in PB.VLAY['c']]
    return xi, float(L['d']), v, float(PB.VLAY['d'])


def phi_float(sj):
    """Phi of def:appc-pou on a float jet s: 0 for s <= 0, 1 for s >= 1, e^(-g)/(1 + e^(-g)) (s <= 1/2) or
    1/(1 + e^g) (s > 1/2), g = (1 - 2s)/(s(1 - s)), pointwise"""
    s0 = sj.c[0]
    N = sj.N
    out = Jet.const(np.where(s0 >= 1, 1.0, 0.0), N)
    inner = (s0 > 0) & (s0 < 1)
    if inner.any():
        ss = Jet(np.where(inner, sj.c, 0.5), N)                 # outside, a harmless value
        g = (1 - 2 * ss) / (ss * (1 - ss))
        lo = (-g).exp(); A = lo / (1 + lo)
        hi = (1 + g.exp()).recip() if (s0[inner] > 0.5).any() else A
        lowside = ss.c[0] <= 0.5
        with np.errstate(over='ignore', invalid='ignore'):
            P = np.where(lowside, A.c, hi.c)
        out.c = np.where(inner, P, out.c)
    return out


def jets_float(case, U, V, X, N):
    lay = case.lay; L = PB.LAYOUTS[lay]
    u = Jet.var(0, U, N); v = Jet.var(1, V, N); x = Jet.var(2, X, N)
    xi = SRC.asinh_jet((u + 1) * 500.0)
    seed = SRC.seed(U, V, X, N)
    # partition
    nxi, nv = len(L['c']) + 1, len(PB.VLAY['c']) + 1
    Phx = [Jet.const(np.ones(U.shape), N)] + [phi_float((xi - float(c - L['d'])) * (1 / float(2 * L['d']))) for c in L['c']] + \
          [Jet.const(np.zeros(U.shape), N)]
    Phv = [Jet.const(np.ones(U.shape), N)] + [phi_float((v - float(c - PB.VLAY['d'])) * (1 / float(2 * PB.VLAY['d'])))
                                              for c in PB.VLAY['c']] + [Jet.const(np.zeros(U.shape), N)]
    S = {k: Jet.const(np.zeros(U.shape), N) for k in FIELDS}
    for (i, j), E in case.el.items():
        w = (Phx[i - 1] - Phx[i]) * (Phv[j - 1] - Phv[j])
        if not np.any(w.c):
            continue
        tj = (xi - float(E['m'])) * (1 / float(E['h']))
        sj = (v - float(E['mv'])) * (1 / float(E['hv']))
        t0, s0 = tj.c[0], sj.c[0]
        for k in FIELDS:
            C = case.blocks[(i, j, k)]['mid']
            d = _cheb_derivs_pts(C, t0, s0, X, N)
            G = compose_chart(d, tj, sj, x, N)
            S[k] = S[k] + w * G
    e4 = (v - 0.5) * (v - 0.5) * (v - 0.5) * (v - 0.5)
    F = {'R': seed['R'] + e4 * S['R'], 'W': seed['W'] + e4 * S['W'], 'm': e4 * S['m'], 'n': e4 * S['n'], 's': e4 * S['s']}
    return F


def _cheb_derivs_pts(C, t, s, x, N):
    """d^alpha of the Chebyshev tensor C at the points (t, s, x) (arrays of one shape), every |alpha| <= N"""
    idx = basis(N)[0]
    out = {}
    tf, sf, xf = t.ravel(), s.ravel(), x.ravel()
    for a in idx:
        A = C
        for ax in range(3):
            if a[ax]:
                A = Ch.chebder(A, m=a[ax], axis=ax)
        Vt = Ch.chebvander(tf, A.shape[0] - 1); Vs = Ch.chebvander(sf, A.shape[1] - 1); Vx = Ch.chebvander(xf, A.shape[2] - 1)
        out[a] = np.einsum('pi,pj,pk,ijk->p', Vt, Vs, Vx, A).reshape(t.shape)
    return out


# ------------------------------------------------------------------------------------------------ mpmath
_ZMP = {}
def _zmp(case, key):
    if key not in _ZMP:
        b = case.blocks[key]
        z = b.get('z')
        assert z is not None, 'parse the case with keep_ints=True for the mp evaluator'
        ten = mp.mpf(10) ** b['p']
        _ZMP[key] = np.vectorize(lambda q: mp.mpf(int(q)) / ten, otypes=[object])(z)
    return _ZMP[key]


def _clenshaw(c, t):
    """sum_n c[n] T_n(t), c a list of mp numbers"""
    b1 = b2 = mp.mpf(0)
    for cn in reversed(c[1:]):
        b1, b2 = 2 * t * b1 - b2 + cn, b1
    return t * b1 - b2 + c[0]


def _poly_mp(Z, t, s, x):
    nt, ns, nx = Z.shape
    Tx = [mp.mpf(1), x]
    for n in range(2, nx):
        Tx.append(2 * x * Tx[-1] - Tx[-2])
    Ts = [mp.mpf(1), s]
    for n in range(2, ns):
        Ts.append(2 * s * Ts[-1] - Ts[-2])
    Tt = [mp.mpf(1), t]
    for n in range(2, nt):
        Tt.append(2 * t * Tt[-1] - Tt[-2])
    acc = mp.mpf(0)
    for a in range(nt):
        for b in range(ns):
            row = Z[a, b]
            sx = mp.fsum(row[k] * Tx[k] for k in range(nx))
            acc += Tt[a] * Ts[b] * sx
    return acc


def _phi_mp(s):
    if s <= 0:
        return mp.mpf(0)
    if s >= 1:
        return mp.mpf(1)
    g = (1 - 2 * s) / (s * (1 - s))
    if s <= mp.mpf(1) / 2:
        e = mp.exp(-g); return e / (1 + e)
    return 1 / (1 + mp.exp(g))


def seed_mp(u, v):
    H = v - 2 * u + mp.log((u + 1) / (u - 1))
    G = lambda R: 2 * R + mp.log((R - 1) / (R + 1))
    lo, hi = mp.mpf(1) + mp.mpf(10) ** (-30), mp.mpf(100)
    for _ in range(400):
        mid = (lo + hi) / 2
        if G(mid) > H:
            hi = mid
        else:
            lo = mid
    R = (lo + hi) / 2
    for _ in range(8):
        R = R - (G(R) - H) * (1 - 1 / R ** 2) / 2
    f = 1 - 1 / R ** 2; g = 1 - 1 / u ** 2
    return R, mp.log(f / (2 * g)) / 2


def value_mp(case, u, v, x, dps=50):
    with mp.workdps(dps):
        u, v, x = mp.mpf(u), mp.mpf(v), mp.mpf(x)
        L = PB.LAYOUTS[case.lay]
        q = lambda F_: mp.mpf(F_.numerator) / F_.denominator
        xi = mp.asinh((u + 1) * 500)
        d, dv = q(L['d']), q(PB.VLAY['d'])
        Phx = [mp.mpf(1)] + [_phi_mp((xi - (q(c) - d)) / (2 * d)) for c in L['c']] + [mp.mpf(0)]
        Phv = [mp.mpf(1)] + [_phi_mp((v - (q(c) - dv)) / (2 * dv)) for c in PB.VLAY['c']] + [mp.mpf(0)]
        S = {k: mp.mpf(0) for k in FIELDS}
        for (i, j), E in case.el.items():
            w = (Phx[i - 1] - Phx[i]) * (Phv[j - 1] - Phv[j])
            if w == 0:
                continue
            t = (xi - q(E['m'])) / q(E['h']); s = (v - q(E['mv'])) / q(E['hv'])
            for k in FIELDS:
                S[k] += w * _poly_mp(_zmp(case, (i, j, k)), t, s, x)
        Rs, Ws = seed_mp(u, v)
        e4 = (v - mp.mpf(1) / 2) ** 4
        return {'R': Rs + e4 * S['R'], 'W': Ws + e4 * S['W'], 'm': e4 * S['m'], 'n': e4 * S['n'], 's': e4 * S['s']}


_ST = {1: [(-1, -0.5), (1, 0.5)], 2: [(-1, 1.0), (0, -2.0), (1, 1.0)], 3: [(-2, -0.5), (-1, 1.0), (1, -1.0), (2, 0.5)]}


def fd_derivs(case, u, v, x, N=3, h=1e-10, dps=50):
    """{alpha: {field: (D_h, D_2h)}}: tensor products of central differences (orders 1-3, error O(h^2)) of value_mp at
    the point, steps h and 2h (their difference estimates the truncation error).  Floats (mp numbers)."""
    idx = basis(N)[0]
    cache = {}

    def val(e):
        if e not in cache:
            with mp.workdps(dps):
                cache[e] = value_mp(case, mp.mpf(u) + e[0], mp.mpf(v) + e[1], mp.mpf(x) + e[2], dps)
        return cache[e]
    out = {}
    with mp.workdps(dps):
        for a in idx:
            res = {}
            for hh in (mp.mpf(h), 2 * mp.mpf(h)):
                acc = {k: mp.mpf(0) for k in FIELDS}
                st = [_ST[a[q]] if a[q] else [(0, 1.0)] for q in range(3)]
                for (i0, w0), (i1, w1), (i2, w2) in itertools.product(*st):
                    f = val((i0 * hh, i1 * hh, i2 * hh))
                    for k in FIELDS:
                        acc[k] += w0 * w1 * w2 * f[k]
                den = hh ** sum(a)
                for k in FIELDS:
                    res.setdefault(k, []).append(acc[k] / den)
            out[a] = res
    return out
