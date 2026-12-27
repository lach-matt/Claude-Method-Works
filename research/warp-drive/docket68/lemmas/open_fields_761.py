#!/usr/bin/env python3
"""open_fields_761.py -- item 761, lot "fields" (O052, O077 to O080, O083 to O085, O087, O112), and what the
  fields give 760.

The page is OPEN-FIELDS-761.md.  Units: the throat's radius a = 1, hbar = c = 1; E = 3 pi/(8 G5) r_h^2 is the
  README's energy,
4.1e27 hbar c/r_h for a body.  A gate is how fast clocks run at the throat.  q is the gate of a nearly cold throat.
  computed, numbers: V1 to V3, the vacuum's null energy of a massless field of the bulk in a round throat of ANY gate.
     Waves in imaginary frequency by their slope, minus the expansion in 1/n, plus that expansion summed in 1 - 2 eps
     time dimensions, as hold_736.py does for one shape.  Here any gate and any width will do, by Taylor jets.  Tested:
     flat space nought; the endless cold throat nought along the ray, as its symmetry asks; 736's figures again.
  computed, exact: T1, T2 (kinds that run on one line), S1, H1, W1, K1, L2, B1, B3.  The others are sums.
  read: the record's figures (736, 702, 654, 659, 665); 1807.04726, 1801.02498, 1003.0741, 0707.2666.
  assumed: round shapes, still states, no back-reaction in V1 to V4; the light field lives in the bulk (664, 702).
Run: python3 open_fields_761.py [--selftest | --mutants | --table]  (some 20, 15 and 130 s; numpy, scipy, sympy, mpmath)
"""
import glob
import math
import os
import sys

import mpmath as mp
import numpy as np
import sympy as sp

PI, E = math.pi, 3 * math.log(2) / (4 * math.pi) * 2.5e28
RH, ELL = (8.5e-18, 2.1e-16), (0.667e-9, 10.607e-6)                             # metres, a body's mouth; l
HC, MPL = 1.97327e-7, 2.4353e27                                                 # eV m; reduced Planck energy, eV
M = 14                                                                          # length of a jet


# ------------------------------------------------------------------ the vacuum in a throat -F dt2 + dy2/F + r2 dOmega3
def mul(a, b):
    return np.convolve(a, b)[:M]


def div(a, b):
    c = np.zeros(M)
    for i in range(M):
        c[i] = (a[i] - (c[:i] * b[i:0:-1]).sum()) / b[0]
    return c


def root(a):
    c = np.zeros(M); c[0] = math.sqrt(a[0])
    for i in range(1, M):
        c[i] = (a[i] - (c[1:i] * c[i - 1:0:-1]).sum()) / (2 * c[0])
    return c


def dd(a):
    c = np.zeros(M); c[:-1] = a[1:] * np.arange(1, M); return c


def one(v=1.0):
    c = np.zeros(M); c[0] = v; return c


class Coin:
    """r = 1 - d + sqrt(y2 + d2); F = g2 + q2 (1 - g2), g2 = y2 (y2 + 4)/(y4 + 6 y2 + 1): a cold hole's gate at q = 0"""
    def __init__(self, q, d, shape="coin"):
        self.q, self.d, self.shape = q, d, shape

    def jets(self, y0):
        y = one(y0); y[1] = 1.0; y2 = mul(y, y)
        if self.shape == "flat":
            return y, one()
        if self.shape == "endless":
            return one(), one(self.q ** 2) + 4 * y2
        r = root(y2 + one(self.d ** 2)) + one(1 - self.d)
        if self.shape == "wide":
            return r, one()
        y4 = mul(y2, y2); g2 = div(y4 + 4 * y2, y4 + 6 * y2 + one())
        return r, (1 - self.q ** 2) * g2 + one(self.q ** 2)

    def pot(self, y, kind):
        """F, s = F/r2 and U of the wave h'' = (w2 + n2 s + U) h"""
        y2 = y * y
        if self.shape == "endless":
            F = self.q ** 2 + 4 * y2; r, r1, r2, F1, F2 = 1.0, 0.0, 0.0, 8 * y, 8.0
        else:
            e = np.sqrt(y2 + self.d ** 2); r, r1, r2 = 1 - self.d + e, y / e, self.d ** 2 / e ** 3
            if self.shape == "wide":
                F, F1, F2 = np.ones_like(y), 0.0, 0.0
            else:
                c, A, B = 1 - self.q ** 2, y2 * (y2 + 4), y2 * y2 + 6 * y2 + 1
                B1, g = 4 * y2 * y + 12 * y, A / B; g1 = (4 * y2 * y + 8 * y - g * B1) / B
                g2 = (12 * y2 + 8 - 2 * g1 * B1 - g * (12 * y2 + 12)) / B
                F, F1, F2 = self.q ** 2 + c * g, c * g1, c * g2
        s = F / r ** 2
        if kind == "plain":
            return F, s, 1.5 * F * (F1 * r1 + F * r2) / r + .75 * (F * r1 / r) ** 2 - s
        L1 = r1 / r - F1 / (2 * F); L2 = r2 / r - (r1 / r) ** 2 - F2 / (2 * F) + F1 ** 2 / (2 * F * F)
        return F, s, s / 8 + .375 * F * (F1 * L1 + F * L2)

    def start(self, y, n2, v, kind):
        m = 1 if kind == "plain" else 1.375                     # the wave that dies at the endless throat's end
        return 4 * np.abs(y) * (.5 + np.sqrt(.25 + (n2 - m) / 4)) if self.shape == "endless" else v


def wkb(s, U, F, J=5):
    """the equal-place product h of the two waves, order by order: {(k, p): jet} of n^2k (w2 + n2 s)^(-1/2-p)"""
    s1 = mul(F, dd(s))

    def D(T):
        R = {}
        for (k, p), c in T.items():
            R[k, p] = R.get((k, p), 0) + mul(F, dd(c))
            R[k + 1, p + 1] = R.get((k + 1, p + 1), 0) - (.5 + p) * mul(c, s1)
        return R
    h = [{(0, 0): one(.5)}]; h1 = [D(h[0])]; h2 = [D(h1[0])]
    for j in range(1, J + 1):
        R = {}

        def acc(A, B, c0, dp=0, ex=None):
            for (k, p), c in A.items():
                c = c if ex is None else mul(c, ex)
                for (l, q), e in B.items():
                    R[k + l, p + q + dp + 1] = R.get((k + l, p + q + dp + 1), 0) + c0 / 4 * mul(c, e)
        for a in range(j):
            acc(h[a], h2[j - 1 - a], 2); acc(h1[a], h1[j - 1 - a], -1); acc(h[a], h[j - 1 - a], -4, 0, U)
        for a in range(1, j):
            acc(h[a], h[j - a], -4, -1)
        h.append(R); h1.append(D(R)); h2.append(D(h1[-1]))
    return h, h1, h2


_Z = {}


def zeta(Z, a, d=0):
    if (Z, a, d) not in _Z:
        _Z[Z, a, d] = float(mp.zeta(Z, a, d)) if d else float(mp.zeta(Z, a))
    return _Z[Z, a, d]


def reg(T, K, wj, s, a):
    """sum over n = a, a + 1, .. of n^K times the frequency integral of w^(2 wj) T, in 1 - 2 eps dimensions"""
    fin = 0.0
    for (k, p), c in T.items():
        if c[0] == 0:
            continue
        r, Z = p - wj, -(K + 2 * k + 2 * wj - 2 * p)
        pre = float(c[0]) * s ** (-r) / math.sqrt(4 * PI) / math.gamma(.5 + p) / 2 ** wj
        if r > 0:
            fin += pre * math.gamma(r) * zeta(Z, a)
        else:
            fin += pre * (-1) ** (-r) / math.factorial(-r) * (
                zeta(Z, a) * (float(mp.psi(0, 1 - r) + mp.euler) - math.log(s)) + 2 * zeta(Z, a, 1))
    return fin


def slope(coin, kind, yt, n2, w2, big=1e7, phase=13.0, st=.06, ng=2500):
    """u'/u at y = yt of the wave that dies on the far left; each wave starts 13 e-folds before the place"""
    sc = max(min(coin.d, .5 * coin.q if coin.shape != "wide" else 1), 1e-6)
    z0, z1 = -math.asinh(big / sc), math.asinh(yt / sc); z = np.linspace(z0, z1, ng); y = sc * np.sinh(z)
    F, s, U = coin.pot(y, kind); rt = np.sqrt(np.abs(w2[:, None] + n2[:, None] * s + U) + 1e-300) / F
    m = np.concatenate([np.zeros((len(w2), 1)), np.cumsum(.5 * (rt[:, 1:] + rt[:, :-1]) * np.diff(y), 1)], 1)
    i0 = np.maximum((m[:, -1:] - m > phase).sum(1) - 1, 0); mu = m / st + (z - z0) / .05
    K = int(math.ceil((mu[:, -1] - mu[np.arange(len(w2)), i0]).max())); zz = np.empty((len(w2), K + 1))
    for i in range(len(w2)):
        zz[i] = np.interp(np.linspace(mu[i, i0[i]], mu[i, -1], K + 1), mu[i], z)
    zz[:, -1] = z1; yy = sc * np.sinh(zz); ym = .5 * (yy[:, 1:] + yy[:, :-1]); dy = np.diff(yy, axis=1)

    def rhs(y):
        F, s, U = coin.pot(y, kind); return (w2[:, None] + n2[:, None] * s + U) / F, 1 / F
    A, B = rhs(yy); Am, Bm = rhs(ym); e = 1e-4 * np.abs(yy[:, 0]); q0 = A[:, 0] / B[:, 0]
    q0 = np.where(q0 == 0, 1e-300, q0)

    def Qat(y):
        F, s, U = coin.pot(y, kind); return w2 + n2 * s + U
    v = np.sqrt(np.abs(q0)) - (Qat(yy[:, 0] + e) - Qat(yy[:, 0] - e)) / (2 * e) / B[:, 0] / (4 * q0)
    v = coin.start(yy[:, 0], n2, v, kind)
    for i in range(K):
        d = dy[:, i]; k1 = A[:, i] - B[:, i] * v * v; t = v + d / 2 * k1; k2 = Am[:, i] - Bm[:, i] * t * t
        t = v + d / 2 * k2; k3 = Am[:, i] - Bm[:, i] * t * t; t = v + d * k3
        v = v + d / 6 * (k1 + 2 * k2 + 2 * k3 + A[:, i + 1] - B[:, i + 1] * t * t)
    return v


def null(coin, kind, y0, N=5, ng=60, off=1.0):
    """T_kk at y = y0 on the ray with unit energy far off, and <phi_t^2>; kind "plain", or "bent" (coupling 3/16)"""
    r, F = coin.jets(y0); s = div(F, mul(r, r))

    def D(c):
        return mul(F, dd(c))
    if kind == "plain":
        g = mul(root(r), r); U = div(D(D(g)), g) - s
    else:
        S = div(r, root(F)); U = s / 8 + .375 * D(div(D(S), S))
    H = wkb(s, off * U, F); y = np.linspace(-6, 3.4, ng); dy = y[1] - y[0]; wt = np.full(ng, dy)
    wt[0], wt[-1] = dy / 2 + 1, dy / 2; ns = np.arange(1, N + 1); s0, U0 = s[0], U[0]
    n = np.repeat(ns, ng).astype(float); w = n * math.sqrt(s0) * np.tile(np.exp(y), N); W = w * np.tile(wt, N)
    P = w * w + n * n * s0
    if coin.shape == "flat":
        from scipy.special import ive, kve
        z = w * y0; I, K = ive(n, z), kve(n, z); h = y0 * I * K
        h1 = I * K + y0 * w * ((ive(n + 1, z) + n / z * I) * K + I * (n / z * K - kve(n + 1, z)))
    else:
        a, b = slope(coin, kind, y0, n * n, w * w), -slope(coin, kind, -y0, n * n, w * w); h = 1 / (a - b)
        h1 = (a + b) * h
    ex = (h, h1, (h1 * h1 + 4 * (P + U0) * h * h - 1) / (2 * h)); lo, hi = [{}, {}, {}], [{}, {}, {}]
    for q in range(3):
        for j in range(6):
            for key, c in H[q][j].items():
                T = lo[q] if j <= 2 else hi[q]; T[key] = T.get(key, 0) + c

    def at(T):
        return sum(float(c[0]) * n ** (2 * k) * P ** (-.5 - p) for (k, p), c in T.items() if c[0] != 0)
    df = [ex[q] - at(lo[q]) for q in range(3)]

    def tot(f, T, U_, K, wj):
        return float((f * W).sum()) / PI + reg(T, K, wj, s0, 1) + reg(U_, K, wj, s0, N + 1)
    A = [tot(n ** 2 * df[q], lo[q], hi[q], 2, 0) for q in range(3)]
    ww = tot(n ** 2 * w ** 2 * df[0], lo[0], hi[0], 2, 1); nn = tot(n ** 4 * df[0], lo[0], hi[0], 4, 0)
    c, F0, rx = 1 / (2 * PI ** 2) / r[0] ** 3, F[0], F[0] * r[1] / r[0]
    xx = c * (.5 * A[2] - (ww + s0 * nn + U0 * A[0]) - 1.5 * rx * A[1] + 2.25 * rx ** 2 * A[0]); tt = -c * ww
    G, Gx = c * A[0], c * (A[1] - 3 * rx * A[0])
    Gxx = c * (A[2] - 6 * rx * A[1] + (-3 * D(D(r))[0] / r[0] + 12 * rx ** 2) * A[0])
    T = (tt + xx) / F0 ** 2
    if kind == "bent":
        T += 3 / 16 * (-(Gxx / F0 - F[1] * Gx / F0) / F0 - 6 * r[2] / r[0] * G)
    return T, tt / F0, r[0], F0


def ray(coin, kind, nn=18, top=9.0, N=5):
    """the sum along the whole ray, plain and times each sphere's area"""
    sc = max(min(coin.d, .5 * coin.q if coin.shape != "wide" else 1), 1e-6); u, w = np.polynomial.legendre.leggauss(nn)
    Z = math.asinh(top / sc); z = (u + 1) * Z / 2; y = sc * np.sinh(z); W = w * Z / 2 * sc * np.cosh(z)
    R = [null(coin, kind, float(v), N=N) for v in y]; T = np.array([t[0] for t in R]); X = np.array([t[2] for t in R])
    return 2 * float((T * W).sum() + T[-1] * y[-1] ** 7 / 6 / top ** 6), 4 * PI ** 2 * float((T * X ** 3 * W).sum())


def v1(mut=False):
    v = [null(Coin(1, 1, "flat"), k, 1.0, off=1.05 if mut else 1.0)[0] for k in ("plain", "bent")]
    if mut:                                                                     # in flat space U is known: put it wrong
        v = [null(Coin(.5, .25), "bent", 1.0, off=1.05)[0] - null(Coin(.5, .25), "bent", 1.0)[0]]
    ok = max(map(abs, v)) < 1e-6
    return ok, "flat space, where the sum must be nought: %.0e, %.0e" % (v[0], v[-1])


def v2(mut=False):
    out = []
    for q in (1.0, .1):
        for k in ("plain", "bent"):
            t = null(Coin(q, q / 2, "endless" if not mut else "coin"), k, .3 * q); out.append((t[0] * t[3], t[1]))
    ok = all(abs(a) < 2e-6 for a, b in out) and abs(out[0][1] + 1.613e-3) < 2e-6
    ok = ok and abs(out[0][1] / out[2][1] - 1) < 1e-4
    return ok, "the endless cold throat: along the ray %.0e, %.0e (its symmetry says nought) at any gate, though its " \
        "energy is below nought, %.2e hbar c/a^5 for each plain field" % (out[0][0], out[1][0], out[0][1])


def v3(mut=False):
    a = [ray(Coin(1, 1, "wide"), k, 13)[0] for k in (("plain", "bent") if not mut else ("bent", "plain"))]
    if mut:
        ok = abs(a[0] / 2.30e-4 - 1) < .02
        return ok, ""
    b = [ray(Coin(.2, .1), k, 18)[0] for k in ("plain", "bent")]
    ok = abs(a[0] / 2.30e-4 - 1) < .02 and abs(a[1] / 1.42e-4 - 1) < .02 and 2e-3 < b[0] < 4e-3 and -2e-3 < b[1] < -1e-3
    return ok, "a wide throat, as at 736: %+.2e plain, %+.2e bent; one with a gate of 0.2: %+.1e, %+.1e" % (*a, *b)


def v4(mut=False):
    plain, bent = .22, 1.2e-2                                       # the largest of the table, times the sphere's area
    need = 4 * E; copies = 6 / 2 if not mut else 6 / 2 * E          # six copies, each on one side: three whole fields
    tot = (copies + 5 + 1) * plain
    ok = tot / need < 1e-27 and bent < plain
    return ok, "six copies count as three whole fields: at most %+.1e of the need, all with gravity's " \
        "five and the light field %+.0e: the wrong way" % (copies * plain / need, tot / need)


# ------------------------------------------------------------------ kinds that run on one line
def t1(mut=False):
    y, q = sp.symbols("y q", positive=True); f = y ** 2 + q ** 2
    law = sp.simplify((2 * f * sp.diff(f, y, 2) - sp.diff(f, y) ** 2) / f ** 2 - sp.diff(2 * sp.diff(f, y) / f, y)
                      - (sp.diff(f, y) / f) ** 2 * (1 if not mut else -1))
    from scipy.integrate import quad
    val = []
    for qq in (.1, .01):
        g = lambda y: (lambda c: math.log(c))(qq ** 2 + (1 - qq ** 2) * y * y * (y * y + 4) / (y ** 4 + 6 * y * y + 1))
        d = lambda y: (g(y + 1e-4 * qq + 1e-6 * y) - g(y - 1e-4 * qq - 1e-6 * y)) / (2e-4 * qq + 2e-6 * y)
        val.append(sum(quad(lambda y: d(y) ** 2, a * qq, b * qq, limit=200)[0] for a, b in ((0, 3), (3, 30), (30, 3e3)))
                   / 24 / PI * qq)
    ok = law == 0 and abs(val[1] * 12 - 1) < .05 and .5 < val[0] * 12 < 1
    return ok, "a kind that runs on an unbroken line: the sum is the " \
        "integral of (f'/f)^2/48 pi, never below nought; near cold %.3f/q and %.3f/q (1/12q in the end)" % tuple(val)


def t2(mut=False):
    """energy for each step along the line: the throat's own bend gives c/(24 pi l^2), the ends or the loop the rest"""
    l, L, c = sp.symbols("l L c", positive=True); own = c / (24 * sp.pi * l ** 2)
    strip = own - c * sp.pi / (24 * L ** 2)                         # throat pi l, ends that send all back, L long in all
    loop = own - c * sp.pi / ((6 if not mut else 24) * L ** 2)      # the line closes outside
    at = sp.solve(loop, L)[0]; deep = sp.simplify(loop.subs(L, sp.pi * l) * sp.pi * l + c / (8 * l))
    ok = sp.simplify(strip.subs(L, sp.pi * l)) == 0 and strip.subs({L: 4 * sp.pi, l: 1, c: 1}) > 0
    return ok and deep == 0 and at == 2 * sp.pi * l, "ends that send all back: nought, and above nought if the " \
        "line is " \
        "longer than the throat; a line that closes outside: -c/8l at best (READ), below nought only if the way " \
        "outside is shorter than the throat"


# ------------------------------------------------------------------ fields of spin 0, and a holder of vacuum's kind
def s1(mut=False):
    x = sp.symbols("x"); r, F, K, p = [sp.Function(n)(x) for n in ("r", "F", "K", "p")]; W = F ** sp.Rational(1, 3)
    D = lambda g: sp.diff(g, x)
    hat = -3 * D(D(W * r) / W ** 2) / W ** 2 / (W * r) * W ** 4             # the ray's law in Einstein's own measure
    own = sp.solve(sp.Eq(F * -3 * D(D(r)) / r, K * D(p) ** 2 + D(D(F))), D(D(r)))[0]
    more = sp.Rational(4 if not mut else 3, 3) * (D(F) / F) ** 2
    left = sp.simplify(hat.doit().subs(D(D(r)), own) - K * D(p) ** 2 / F - more)
    ok = left == 0
    return ok, "any field of spin 0, however it is tied to the bend: in Einstein's own measure a ray meets a sum of " \
        "squares, as long as gravity's strength F stays above nought on the way"


def s2(mut=False):
    y, l = sp.symbols("y l", positive=True)                      # RS: the bulk -20/l^2, the plane's crease 16/l
    crease = 16 / l if not mut else 10 / l
    R = sp.simplify(2 * sp.integrate(-20 / l ** 2 * sp.exp(-4 * y / l), (y, 0, sp.oo)) + crease)
    lam = 8.24e-6; dark = 2.25e-3 ** 4; eps = dark / (3 * MPL ** 2 * (HC / lam) ** 2)
    ok = R == 6 / l and 1e-64 < eps < 1e-61
    return ok, "the light field may move gravity's strength by %.0e at most (l = 8.24 um): " \
        "the bulk's own bend would drag it" % eps


def shell(m1, m2, c, k):
    a = np.linspace(.9, 1.1, 200001); s = k / a ** 3
    f1, f2 = 1 - m1 / a ** 2 + c / a ** 4, 1 - m2 / a ** 2 + c / a ** 4
    F1 = (s + (f1 - f2) / s) / 2; v = f1 - F1 ** 2; w = np.where(abs(a - 1) < .05)[0]; j = w[np.argmin(v[w])]
    if v[j] > 1e-12:
        return "gone"
    i = np.where(v <= 0)[0]; i = i[abs(i - j) < 60000]
    lo = j
    while lo > 0 and v[lo] <= 0:
        lo -= 1
    hi = j
    while hi < len(a) - 1 and v[hi] <= 0:
        hi += 1
    if lo == 0 or hi == len(a) - 1:
        return "runs"
    return "held" if min(F1[lo:hi].min(), (s - F1)[lo:hi].min()) > 0 else "face"


def h1(mut=False):
    m, a, c, k2 = sp.symbols("m a c k2"); V = 1 - m / a ** 2 + c / a ** 4 - k2 / a ** (6 if not mut else 4)
    s = sp.solve([V.subs(a, 1), sp.diff(V, a).subs(a, 1)], [c, k2], dict=True)
    s = s[0] if s else {c: 0, k2: 0}
    st = sp.factor(sp.diff(V, a, 2).subs(a, 1).subs(s)); q2 = 1e-4
    got = [shell(2 + q2 + x * q2, 2 + q2 - x * q2, 1 + 2 * q2, .02)
                                                                             for x in (0, .5, 1, 3)]
    return s[c] == 2 * m - 3 and sp.expand(st - 24 + 8 * m) == 0 and got == ["held", "held", "held", "face"], \
        "a holder of energy -K/a (its push a third of its density): stands at Q = 2m - 3, gate^2 = m - 2, and is " \
        "steady (V'' = 8 (3 - m)) for 2 < m < 3; over at once, 0.5 and 1 q^2 E: held, 3: a face"


def h2(mut=False):
    w = 1 / E; q = math.sqrt(w); K = 4 * q * E; vac = 3 * .22 / 4 / E
    if mut:
        K = 4 * w * E
    ok = 5e13 < K < 1e15 and 1e-14 < K / E < 1e-12
    return ok, "to let one quantum of the README's colour over at a time it takes a " \
        "gate of %.0e and K = %.0e hbar c/a, %.0e E; the vacuum's size gives a gate of %.0e" % (q, K, K / E, vac)


def w1(mut=False):
    n, g, a = sp.symbols("n g a", positive=True)                                # q1 + q2 = k/a^n, n = 2 + 3w
    m, c = 2 + (n - 2) * g ** 2, 1 + (n - 1 if not mut else n) * g ** 2
    V = 1 - m / a ** 2 + c / a ** 4 - g ** 2 / a ** (2 * n)
    z = [sp.simplify(sp.diff(V, a, i).subs(a, 1)) for i in range(3)]
    ok = z[0] == 0 and z[1] == 0 and sp.expand(z[2] - 8 + 4 * g ** 2 * (n - 1) * (n - 2)) == 0
    return ok, "any holder whose push is w times its density, n = 2 + 3w: stands at Q = 1 + (n-1) g^2, m = 2 + " \
        "(n-2) g^2, " \
        "V'' = 8 - 4 g^2 (n-1)(n-2)"


def k1(mut=False):
    a, x, L, c, u, v, M1, M2 = sp.symbols("a x L c u v M1 M2", positive=True)   # x = (da/dtau)^2; u, v the gates
    law = sp.sqrt(x + 1 - M1 / a ** 2 + c / a ** 4) + sp.sqrt(x + 1 - M2 / a ** 2 + c / a ** 4) - L * (1 + x) / a
    Q = 1 if not mut else sp.Rational(11, 10)
    at = {M1: 1 + Q - u ** 2, M2: 1 + Q - v ** 2, c: Q, L: u + v}

    def put(e):
        return sp.simplify(e.subs(x, 0).subs(at).subs(a, 1))
    ok = put(law) == 0 and put(sp.diff(law, a)) == 0
    ok = ok and sp.simplify(put(sp.diff(law, a, 2)) / 2 / put(sp.diff(law, x)) - 4 / (1 - 2 * u * v)) == 0
    return ok, "a skin with its own gravity and no matter: at Q = 1 it stands at a = L/(q1 + q2) for ANY two weights; " \
        "rate^2 = 4/(1 - 2 q1 q2)"


def k2(mut=False):
    """short waves on the skin: moves e1, e2 along the two outward ways, and p, the stretch of the skin's own shape.
    The join: L p = e1 + e2.  Gauss's rule on each side: 3 box p = 2 (K h - K_ab) d_a d_b e"""
    W, k, q1, q2 = sp.symbols("W k q1 q2", positive=True); L = q1 + q2; box = W - k; D = []
    for q in (q1, q2):
        around, along = q, q if not mut else -q                                 # K around the sphere; K along time, -q'
        K = 3 * around - along; D.append(-W * (-K - along) - k * (K - around))
    A = sp.Matrix([[1, 1, -L], [2 * D[0], 0, -3 * box], [0, 2 * D[1], -3 * box]])
    c2 = [sp.simplify(w / k) for w in sp.solve(sp.factor(A.det()), W)]; P = q1 * q2
    ok = any(sp.simplify(c - (3 - 2 * P) / (3 - 6 * P)) == 0 for c in c2)
    return ok, "its short ripples run at c^2 = (3 - 2P)/(3 - 6P), P = q1 q2: they don't grow while P < 1/2, but " \
        "they outrun " \
        "light, by %.2f at P = 1/4" % math.sqrt(5 / 3)


def k3(mut=False):
    out = []
    for a, g in ((1.0, .7), (1.2, .6), (1.41, .6)):
        d = (1 if not mut else 2) / (4 * g * a * a); q = g + d, g - d
        out.append([2 * g * a] + [(2 - z * z) * a * a for z in q] + [q[0] / q[1]])
    L = [1.4 * r for r in RH]; short = [x / (l / 48 / PI) for x, l in zip(L, (1.4e-25 / 25, 1.4e-25))]
    ok = all(abs(o[2] - o[1] - 1) < 1e-9 and o[3] > 0 for o in out) and 1e11 < min(short) < max(short) < 1e12
    return ok, "a = 1: L = %.1f, ours %.2f to %.2f E, colours to %.1f times; a = 1.2: %.1f, %.1f to %.1f, %.1f; " \
        "it takes L = " \
        "%.0e to %.0e m, %.0e times what one kind gives by loops" % (*out[0], *out[1], *L, short[0])


# ------------------------------------------------------------------ the swing, the ends, gravity's push, the place
def l1(mut=False):
    p = np.linspace(1e-3, 60, 60000); en = lambda h: float(np.trapezoid(p ** 3 * np.log1p(h / p), p)) / 16 / PI ** 2
    b = 2.4; ring = lambda A: sum(en(b + A * math.cos(PI / 3 * j + .2)) for j in range(6)) * (1 if not mut else -1)
    fall = [ring(A) - ring(0) for A in (.3, .6, 1.2)]
    m = math.sqrt(1.5) / 4 / PI * (HC / 8.24e-6) * 1e13 / MPL                   # 10 TeV cut, reach one Planck unit
    ok = fall[0] < 0 and all(x > y for x, y in zip(fall, fall[1:])) and 40 < 6.582e-16 / m < 120
    return ok, "our plane's own energy falls as the leaks swing wider (hollow in each leak, exact): it pushes the " \
        "swing out, e-fold in %.0f s if the swing can move as easily as the light field" % (6.582e-16 / m)


def l2(mut=False):
    y, t = sp.symbols("y t", positive=True); s = sp.tanh(y / t); g = (1 + s) / 2
    k = sp.Rational(2 if not mut else 21, 1 if not mut else 10)
    law = sp.simplify((sp.diff(g, y, 2) / g - k / t ** 2 * s * (s - 1)).rewrite(sp.exp))
    from scipy.integrate import solve_ivp
    leak = []
    for w in (.02, .01):
        kk = float(k)
        z = solve_ivp(lambda x, v: [v[1], (kk * math.tanh(x) * (math.tanh(x) - 1) - w * w) * v[0]], (-12, 8),
                                     [1, math.sqrt(4 - w * w)], rtol=1e-10, atol=1e-30).y[:, -1]
        leak.append(abs(z[1] / z[0]))
    ok = law == 0 and leak[0] < 5e-3 and 3 < leak[0] / leak[1] < 5
    return ok, "a field whose strength goes as ((1 + sin u)/2)^2 ends on " \
        "our plane: mass 2/t beyond it, no leak of its own (%.0e, %.0e for slow waves, as their square)" % tuple(leak)


def g1(mut=False):
    act = lambda D: PI / 2 * math.sqrt((D - 1) / (D - 2)); cut = 1 - 2 / PI
    need = [4 * math.log(HC / l5 / 2.25e-3) for l5 in (1.4e-25, 5.6e-27)]
    if mut:
        need = [2.0, 2.0]
    top = [act(5) * c / need[0] for c in (1, cut)]; grow = math.sqrt(1.5) * 2 / 3 * math.asinh(math.sqrt(7 / 3))
    ok = abs(act(4) - 1.9238) < 1e-3 and abs(act(5) / act(4) - math.sqrt(8 / 9)) < 1e-12
    ok = ok and 180 < need[0] < need[1] < 210 and top[0] < .011 and grow / top[0] > 90
    return ok, "gravity's push: e^-(%.2f/F) in four dimensions, %.2f in five, %.2f in " \
        "eight, never under 1.57; it takes e^-%.0f to e^-%.0f, so F under %.4f (%.4f), start within e^-%.0f of the top" \
        % (act(4), act(5), act(8), *need, *top, grow / top[0])


def roll(F, th0, v0):
    from scipy.integrate import solve_ivp

    def rhs(x, y):
        th, p = y; m, r = .3 * math.exp(-3 * x), 1e-4 * math.exp(-4 * x); v = v0 * (1 - math.cos(th)) / 2
        H = (m + r + v) / (1 - F * F * p * p / 6); dH = -.5 * (3 * m + 4 * r) - .5 * H * F * F * p * p
        return [p, -(3 + dH / H) * p - 1.5 * v0 * math.sin(th) / F ** 2 / H]
    th, p = solve_ivp(rhs, (-8, 0), [th0, 0], rtol=1e-7, atol=1e-9).y[:, -1]; v = v0 * (1 - math.cos(th)) / 2
    H = (.3001 + v) / (1 - F * F * p * p / 6); K = H * F * F * p * p / 6
    return H - 1, math.degrees(th), (K - v) / (K + v)


def place(F, w):
    """where the light field is now, in degrees from rest, for a reach F a radian of its wave and w today"""
    from scipy.optimize import brentq

    def now(deg):
        o = lambda v: roll(F, math.radians(deg), v)[0]; last = .5
        for v in np.geomspace(.6, 30, 40):
            if o(v) > 0:
                return roll(F, math.radians(deg), brentq(o, last, v, xtol=1e-5))
            last = v
        return (0, 0, 9)
    lo, hi = 45.0, 179.0
    for _ in range(12):
        mid = .5 * (lo + hi); lo, hi = (lo, mid) if now(mid)[2] < w else (mid, hi)
    return now(hi)[1], hi


def c1(mut=False):
    a, b = place(1.0, -.865 if not mut else -.95), place(.5, -.865)
    f = [((1 - math.cos(math.radians(x[0]))) / 2) ** .25 for x in (a, b)]
    ok = 85 < a[0] < 93 and 117 < b[0] < 125
    return ok, "for w = -0.865 now: %.0f degrees from rest at a reach of 1, %.0f at 0.5; l is " \
        "then %.2f and %.2f of its longest" % (a[0], b[0], *f)


# ----------------------------------------------------------- the other forces, the register, the ends of the coin
def b1(mut=False):
    y, t = sp.symbols("y t", positive=True); Z = sp.sech(y / t) ** 2; p = 1 if not mut else sp.sech(y / t)
    I = [sp.integrate((Z * p ** n).rewrite(sp.exp), (y, 0, sp.oo)) for n in (2, 3, 4)]
    ok = sp.simplify(I[1] ** 2 - I[0] * I[2]) == 0 and sp.simplify(I[1] - I[0]) == 0
    return ok, "the strong and weak fields under light's " \
        "cos^2 law: the same strength in every direction of the depth, so one charge for all (exact)"


def b2(mut=False):
    G = []
    for i in range(3):
        for j in range(i + 1, 3):
            for c in (1, -1j):
                m = np.zeros((3, 3), complex); m[i, j], m[j, i] = c, np.conj(c); G.append((m, np.zeros((2, 2)), 0))
    G += [(np.diag(d).astype(complex), np.zeros((2, 2)), 0) for d in ((1, -1, 0), (1, 1, -2))]
    two = ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])
    G += [(np.zeros((3, 3)), np.array(s, complex), 0) for s in two]
    G.append((np.zeros((3, 3)), np.zeros((2, 2)), 1 if not mut else 0)); rng = np.random.default_rng(3); held = []
    for k in (1, 2):
        P = [rng.normal(size=(3, 2)) + 1j * rng.normal(size=(3, 2)) for _ in range(k)]
        A = np.array([np.concatenate([1j * (a @ p + p @ b.T + c * p) for p in P]).ravel() for a, b, c in G])
        held.append(int(np.linalg.matrix_rank(np.hstack([A.real, A.imag]), tol=1e-9)))
    ok = held == [10, 12]
    return ok, "a filling of the least pole, which carries colour and the weak charge too: one such field holds %d " \
        "of the 12 force fields, two hold %d" % tuple(held)


def b3(mut=False):
    X = [np.array(m, complex) for m in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]; I = np.eye(2)

    def cliff(k):
        out = []
        for i in range(k):
            for s in X[:2]:
                m = np.eye(1)
                for j in range(k):
                    m = np.kron(m, X[2] if j < i else s if j == i else I)
                out.append(m)
        return out, np.linalg.multi_dot([(-1j) ** k * out[0]] + out[1:])
    g, g9 = cliff(4); tau, t5 = cliff(2); P = np.eye(64, dtype=complex)
    for a in range(4 if not mut else 3):
        P = P @ (np.eye(64) + 1j * np.kron(g[4 + a] @ g9, tau[a])) / 2
    n = round(np.trace(P).real); hand = np.kron(np.linalg.multi_dot(g[:4]), np.eye(4))
    one_ = (np.eye(64) + np.kron(g9, t5)) / 2
    Q = P @ one_; h = np.trace(Q @ -hand).real
    ok = n == 4 and round(np.trace(Q).real) == 2 and abs(abs(h) - 2) < 1e-9
    return ok, "matter whose mass turns sign across each of the " \
        "four walls: %d states stay at the crossing, two of either hand; one more condition leaves one hand" % n


def r1(mut=False):
    here = os.path.dirname(os.path.abspath(__file__))
    rec = here
    sys.path.insert(0, here if os.path.exists(os.path.join(here, "ell_separate.py")) else rec)
    sys.dont_write_bytecode = True
    import ell_separate as es
    lam = lambda j: j * (j + 2)
    b = es.power(3, 3, lambda j: (j + 1) ** 2, lam); e = es.power(3, 3, lambda j: (j + 1) * (j + 2) / 2, lam)
    p = es.power(2, 4, lambda j: 2 * j + 1, lambda j: j * (j + 1)); s = (e if not mut else b) / p
    D = es.DOFS + es.GRAV_BULK
    lost = [100 * 6 * s / (D * x + 6 * s) for x in (1, .58 / .73, .58)]
    ok = abs(b / p - .394) < .004 and abs(s - .359) < .004
    return ok, "a copy that ends on our plane glows %.2f of a plain field on it, a " \
        "whole one %.2f; six take %.1f percent off the example's life, %.1f to %.1f off a body's" % (s, b / p, *lost)


def step(a, m1, m2, c=0.0):
    """a step of one radian in a field with a reach of one Planck unit, over E: it fills the bulk, or is our plane's"""
    from scipy.integrate import quad
    f = lambda m, u: 1 - m * u * u + c * u ** 4; g = math.sqrt(f(m2, 1 / a) / f(m1, 1 / a)); I = []
    for n in (1, 0):
        I.append(sum(k * quad(lambda u: u ** n / f(m, u), 0, 1 / a)[0] for k, m in ((1, m1), (g, m2))))
    return 1 / (3 * I[0]), [2 / (3 * PI * I[1]) * l / r for l, r in zip(ELL, RH)]


def d1(mut=False):
    S = [step(2 ** .5, 0, 1), step(2 ** .5, 1, 0), step(.99, .69, 1.71, 1.1 * .99 ** 4)]; b = [s[0] for s in S]
    if mut:
        b = [s[1][0] for s in S]
    lo, hi = min(min(s[1]) for s in S), max(max(s[1]) for s in S)
    ok = .25 < min(b) and max(b) < .75 and 5e6 < lo and hi < 1e10
    return ok, "the light field's step, a radian at a reach of one: %.2f " \
        "to %.2f E if it fills the bulk (%.2f to %.2f radian for 1 in 100 of E), %.0e to %.0e E if on our plane " \
        "alone" % (
            min(b), max(b), math.sqrt(.01 / max(b)), math.sqrt(.01 / min(b)), lo, hi)


def d2(mut=False):
    like = [4 * r / l for r, l in zip(RH, ELL)]; least = [r / l for r, l in zip(RH, ELL)]
    own = 4 / 3 * math.log(2) ** 2 / 3 * (1 if not mut else 1e9)
    ok = max(like) < 1e-7 and max(least) < 2e-8 and .1 < own < 1
    return ok, "a wall like our plane across the throat: %.0e, %.0e E; the " \
        "least wall to a cell with twice our l: %.0e, %.0e E; half our G by its own G5: %.1f E" % (*like, *least, own)


def n1(mut=False):
    A = [(.2, .36), (.5, 1.5), (.8, 3.5), (1.0, 5.4), (1.2, 7.8), (1.3, 9.3), (1.37, 10.7)]     # INSIDE-702, 3
    x = np.log([a for a, _ in A]); y = np.log([l for _, l in A]); p = np.diff(y) / np.diff(x)
    d4 = 4 if not mut else 1
    ok = abs(p[0] - 1.5) < .1 and p[-1] > 2 and abs(2 ** (1 / d4) - 1.19) < .01
    return ok, "l goes as the swing to %.1f when small and " \
        "to %.1f near its end; twice the height moves l by %.0f percent" % (p[0], p[-1], 100 * (2 ** (1 / d4) - 1))


CHECKS = [(f.__name__.upper(), f) for f in (
    v1, v2, v3, v4, t1, t2, s1, s2, h1, h2, w1, k1, k2, k3, l1, l2, g1, c1, b1, b2, b3, r1, d1, d2, n1)]


def table():
    for d in ("q/2", "1"):
        for q in (.5, .2, .1, .05):
            c = Coin(q, q / 2 if d == "q/2" else 1.0); r = [ray(c, k, 26, N=8) for k in ("plain", "bent")]
            print("gate %.2f, turn %s: plain %+.1e (with area %+.1e), bent %+.1e (%+.1e)" % (q, d, *r[0], *r[1]))


def main():
    if "--table" in sys.argv:
        return table()
    mutants = "--mutants" in sys.argv; good = 0
    for name, f in CHECKS:
        if mutants:
            try:
                ok = not f(True)[0]
            except (ArithmeticError, ValueError, TypeError, IndexError):
                ok = True
            print(name, "mutant caught" if ok else "MUTANT LIVES")
        else:
            ok, text = f(); print(name, "ok  " if ok else "FAIL", text)
        good += bool(ok)
    print("%d of %d" % (good, len(CHECKS))); sys.exit(good != len(CHECKS))


if __name__ == "__main__":
    main()
