"""RIG-AUD1: an independent evaluation of |R^| on the background (not using ball/tmk/bjet/cells/rnew):
fields by numpy Chebyshev (chebder/chebval3d) in float64, or by mpmath Clenshaw at high precision; the chain rule to
(u, v, x)-jets written out by hand; |R^|^2 by rfrm.comps (whose algebra was checked against Wolfram, check 3) with
rnew's weights re-derived here."""
import sys, os, math, numpy as np
from numpy.polynomial import chebyshev as Ch
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'g0'))
sys.path.insert(0, os.path.join(HERE, 'orig'))
import sources as S0
import rfrm
CH = S0.Chart(-10.0, -1.1, 0.5, 3.5)
APP = {1: os.path.join(HERE, '..', 'g0', 'appC_R528_264_40_48.npz'), 2: os.path.join(HERE, '..', 'g0', 'appC2_R528_264_40_48.npz')}
JA = [(0,0,0),(1,0,0),(0,1,0),(0,0,1),(2,0,0),(1,1,0),(1,0,1),(0,2,0),(0,1,1),(0,0,2)]
FN = 'RmnWs'
# weights: (w, o, mult) per rfrm.KEYS, re-derived: w = #p - #m, o = parity of #2, mult 4 / 8
INFO = []
for (P1, P2) in rfrm.KEYS:
    idx = list(P1) + list(P2)
    INFO.append((idx.count(0) - idx.count(1), idx.count(2) % 2, 4 if P1 == P2 else 8))

class Fields:
    def __init__(self, seed):
        Z = np.load(APP[seed])
        self.C = {k: Z[k].astype(float) for k in FN}
        self.D = {}
        for k in FN:
            for a in JA:
                c = self.C[k]
                for ax in range(3):
                    for _ in range(a[ax]):
                        c = Ch.chebder(c, axis=ax)
                self.D[(k, a)] = c
    def tsx_derivs(self, t, s, x):
        return {key: Ch.chebval3d(t, s, x, c) for key, c in self.D.items()}

def chart_t(u):
    xi = np.arcsinh((u + 1) / CH.a)
    t = (xi - CH.xa) / CH.h - 1
    t1 = 1 / (CH.h * CH.a * np.cosh(xi)); t2 = -t1 ** 2 * CH.h * np.tanh(xi)
    return t, t1, t2
def chart_s(v):
    s = (2 * v - CH.va - CH.vb) / (CH.vb - CH.va)
    return s, 2 / (CH.vb - CH.va)

def uvx_jets(Fd, t1, t2, s1):
    """J dict of (u, v, x) derivative values from the (t, s, x) derivatives"""
    J = {}
    for k in FN:
        d = lambda a: Fd[(k, a)]
        J[k + '0'] = d((0,0,0))
        J[k + 'u'] = d((1,0,0)) * t1
        J[k + 'v'] = d((0,1,0)) * s1
        J[k + 'x'] = d((0,0,1))
        J[k + 'uu'] = d((2,0,0)) * t1 ** 2 + d((1,0,0)) * t2
        J[k + 'uv'] = d((1,1,0)) * t1 * s1
        J[k + 'ux'] = d((1,0,1)) * t1
        J[k + 'vv'] = d((0,2,0)) * s1 ** 2
        J[k + 'vx'] = d((0,1,1)) * s1
        J[k + 'xx'] = d((0,0,2))
    return J

class ArF:
    F = staticmethod(float); K = staticmethod(lambda p, q: p / q); SQ = staticmethod(math.sqrt)
    ISQ = staticmethod(lambda n: 1 / math.sqrt(n)); exp = staticmethod(np.exp); recip = staticmethod(lambda z: 1.0 / z)

def rnorm_uvx(fl, u, v, x):
    u = np.asarray(u, float); v = np.asarray(v, float); x = np.asarray(x, float)
    t, t1, t2 = chart_t(u); s, s1 = chart_s(v)
    Fd = fl.tsx_derivs(t, s, x)
    J = uvx_jets(Fd, t1, t2, s1)
    P0 = (2 * (1 + x) * J['m0'] - (1 - x) * J['n0']) / 3
    Q0 = (2 * (1 - x) * J['n0'] - (1 + x) * J['m0']) / 3
    for nm, (a, b, c) in rfrm.EXPS.items():
        J[nm] = np.exp(a * J['W0'] + b * P0 + c * Q0)
    J['iR'] = 1 / J['R0']
    C = rfrm.comps(J, x, ArF)
    c = (1 - 1 / u ** 2) / 2
    S = 0
    for Ck, (w, o, mult) in zip(C, INFO):
        S = S + mult * c ** w * (1 - x * x) ** o * Ck ** 2
    return np.sqrt(S)

# ---- mpmath version at a point (fields by Clenshaw in mp, all derivatives exact for the polynomial) ----
def rnorm_mp(seed, u, v, x, dps=50):
    import mpmath as mp
    mp.mp.dps = dps
    Z = np.load(APP[seed])
    u, v, x = mp.mpf(u), mp.mpf(v), mp.mpf(x)
    a, xa, h, va, vb = (mp.mpf(float(z)) for z in (CH.a, CH.xa, CH.h, CH.va, CH.vb))
    xi = mp.asinh((u + 1) / a); t = (xi - xa) / h - 1
    t1 = 1 / (h * a * mp.cosh(xi)); t2 = -t1 ** 2 * h * mp.tanh(xi)
    s = (2 * v - va - vb) / (vb - va); s1 = 2 / (vb - va)
    def cheb_d(y, n, d):
        """T_i^(d)(y) for i < n, d <= 2, by differentiating the recurrence"""
        T = [[mp.mpf(0)] * n for _ in range(3)]
        T[0][0] = mp.mpf(1)
        if n > 1: T[0][1] = y; T[1][1] = mp.mpf(1)
        for i in range(1, n - 1):
            T[0][i + 1] = 2 * y * T[0][i] - T[0][i - 1]
            T[1][i + 1] = 2 * T[0][i] + 2 * y * T[1][i] - T[1][i - 1]
            T[2][i + 1] = 4 * T[1][i] + 2 * y * T[2][i] - T[2][i - 1]
        return T
    nt, ns, nx = Z['R'].shape
    Tt, Ts, Tx = cheb_d(t, nt, 2), cheb_d(s, ns, 2), cheb_d(x, nx, 2)
    Fd = {}
    for k in FN:
        Cm = [[[mp.mpf(float(z)) for z in row] for row in plane] for plane in Z[k].astype(float)]
        for al in JA:
            tot = mp.mpf(0)
            At, As, Ax = Tt[al[0]], Ts[al[1]], Tx[al[2]]
            for i in range(nt):
                if At[i] == 0: continue
                acc_i = mp.mpf(0)
                for j in range(ns):
                    if As[j] == 0: continue
                    row = Cm[i][j]
                    acc_i += As[j] * mp.fsum(row[l] * Ax[l] for l in range(nx))
                tot += At[i] * acc_i
            Fd[(k, al)] = tot
    J = uvx_jets(Fd, t1, t2, s1)
    P0 = (2 * (1 + x) * J['m0'] - (1 - x) * J['n0']) / 3
    Q0 = (2 * (1 - x) * J['n0'] - (1 + x) * J['m0']) / 3
    for nm, (aa, bb, cc) in rfrm.EXPS.items():
        J[nm] = mp.exp(aa * J['W0'] + bb * P0 + cc * Q0)
    J['iR'] = 1 / J['R0']
    class ArM:
        F = staticmethod(mp.mpf); K = staticmethod(lambda p, q: mp.mpf(p) / q); SQ = staticmethod(mp.sqrt)
        ISQ = staticmethod(lambda n: 1 / mp.sqrt(n)); exp = staticmethod(mp.exp); recip = staticmethod(lambda z: 1 / z)
    C = rfrm.comps(J, x, ArM)
    c = (1 - 1 / u ** 2) / 2
    S = mp.mpf(0)
    for Ck, (w, o, mult) in zip(C, INFO):
        S += mult * c ** w * (1 - x * x) ** o * Ck ** 2
    return mp.sqrt(S), t, s
