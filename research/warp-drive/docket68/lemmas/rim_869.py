#!/usr/bin/env python3
"""rim_869.py -- the layered guide with a gas in it and two linear sources: is it steady?  Page: RIM-869.md.

Own code from the laws; nothing taken from the thread but its numbers (THREAD), nothing imported from rim_822.py.
Units: pressure Bc^2/mu0 = 1.550e25 Pa, length L = 3.97744e-10 m; energies per radian round and per length along.
Column: two fields exp(iKz +- i m phi), size^2 A2/2 each, tail operator Lam = sqrt(M^2 + K^2 - Laplacian); source
j = sqrt(M^2+K^2+m^2/x^2) sqrt(W), trace g = Lam^-1 j; gas rho(s) n + 3 P(s) n^(4/3); lines frozen in, with the
electrons' loop.  Source law: -2 Re[J*(Phi-psi)] + kap |Phi-psi|^2 (theirs: kap = 0; size held fast: kap large).
Shakes: any (X cos, Y sin, Z sin)(n phi + k z) with X, Y, Z free over the material (cubic splines), at first order small.
slip(): the lines let go in the gap, or in the walls too, dragged there by induced currents.  k14: a bound current.
Run: python3 rim_869.py [--selftest | --mutants | --table]      (numpy, scipy; 55 s, 20 s, 40 s)
"""
import math, sys, time
import numpy as np
from scipy.interpolate import BSpline, CubicSpline
from scipy.linalg import eigh, eigh_tridiagonal
from scipy.optimize import brentq, linprog

X_ = {}                                                                            # mutants switch one thing each
U, LU, C0 = 4.41400528e9**2 / 1.25663706e-6, 3.97744e-10, 299792458.0
CC, LI, RO = 718.7, 6.687, 16.13
THREAD = dict(D=(20703.10, 17526.49), C1=(11905.27, 10316.96), C2=(10351.55, 10988.44), s1=1.927e29, s2=1.605e29,
              A2=89.47745, G=2852.47, left=3.41e25,
              tuned={50: (.465207, 4200.6755, 1.554e7), 100: (.759792, 1135.9519, 4.267e6),
                     600: (10.026002, 89.4908, -1.247e5)}, peak=1.30e30)

# ---- the lines: u(b) = b^2/2 - L1, h = u', h' = u'', loop by a plain sum in log s (exact to rounding)
_s = np.exp(np.linspace(math.log(1e-9), math.log(80), 6001)); _w = math.log(_s[1] / _s[0]) * np.exp(-_s)


def loop(b):
    z = b * _s; c = np.clip(z, 1e-9, 300); sm = z < .05; k = -X_.get('loop', 1) / 137.035999 / 2 / math.pi
    f = np.where(sm, -z**4 / 45 + 2 * z**6 / 945 - z**8 / 4725, c / np.tanh(c) - 1 - z * z / 3)
    d = np.where(sm, -4 * z**3 / 45 + 12 * z**5 / 945 - 8 * z**7 / 4725, 1 / np.tanh(c) - c / np.sinh(c)**2 - 2 * z / 3)
    e = np.where(sm, -12 * z**2 / 45 + 60 * z**4 / 945 - 56 * z**6 / 4725,
                 -2 / np.sinh(c)**2 + 2 * c / np.tanh(c) / np.sinh(c)**2 - 2 / 3)
    return k * np.sum(_w * f / _s**2), k * np.sum(_w * d / _s), k * np.sum(_w * e)


def S7(x): x = np.clip(x, 0, 1); return x**4 * (35 - 84 * x + 70 * x**2 - 20 * x**3)
def D7(x): x = np.clip(x, 0, 1); return 140 * x**3 * (1 - x)**3
def W(x): return S7(x - LI) * S7(RO + 1 - x)
def dW(x): return D7(x - LI) * S7(RO + 1 - x) - S7(x - LI) * D7(RO + 1 - x)


class Lines:
    def __init__(s):
        b = np.concatenate([[0], np.geomspace(1e-3, 300, 900)]); t = np.array([(0, 0, 0)] + [loop(q) for q in b[1:]])
        s.BH, s.u = CubicSpline(b - t[:, 1], b), CubicSpline(b, b * b / 2 - t[:, 0])
        s.h, s.hp = CubicSpline(b, b - t[:, 1]), CubicSpline(b, 1 - t[:, 2]); s.B = lambda x: s.BH(CC * W(x) / x)
        s.f = lambda x: s.B(x) * CC * dW(x) / x                                    # B j: the lines' push, inward
        g, w = np.polynomial.legendre.leggauss(80)
        s.quad = lambda fn, a, b: .5 * (b - a) * float(np.sum(w * fn(.5 * (b - a) * g + .5 * (a + b))))
        al = lambda fn: sum(s.quad(fn, *p) for p in ((LI, LI + 1), (LI + 1, RO), (RO, RO + 1)))
        s.F1, s.F2 = s.quad(s.f, LI, LI + 1), s.quad(s.f, RO, RO + 1); s.xu = al(lambda x: x * s.u(s.B(x)))
        s.xBH = al(lambda x: x * s.B(x) * CC * W(x) / x); s.ends = s.xBH - s.xu


_ln, _op = {}, {}
def ln():
    k = X_.get('loop', 1)
    if k not in _ln: _ln[k] = Lines()
    return _ln[k]


class Op:
    """-Laplacian for winding m on a ring grid, in full; q(Lam) by its own waves"""
    def __init__(s, m, h, lo=5., hi=19.):
        s.x = x = np.arange(lo + h / 2, hi, h); s.h = h; xf = lo + h * np.arange(len(x) + 1)
        s.w, s.V = eigh_tridiagonal((xf[1:] + xf[:-1]) / x / h**2 + m * m / x**2,
                                    -xf[1:-1] / np.sqrt(x[1:] * x[:-1]) / h**2)
    def do(s, q, v): r = np.sqrt(s.x); return s.V @ (q * (s.V.T @ (r * v))) / r


def op(m, h):
    if len(_op) > 60: _op.clear()
    if (abs(m), h) not in _op: _op[abs(m), h] = Op(abs(m), h)
    return _op[abs(m), h]


class Col:
    """the thread's column: A2 for two free edges, K for no load on the ends (or K as given)"""
    def __init__(s, m, M=20., K=None, h=.01):
        s.m, s.M, s.h, s.g0 = m, M, h, op(m, h); s.x = x = s.g0.x; s.I = ((x > LI) & (x < RO + 1)) * 1.; L = ln()
        s.B = L.B(x); s.H = CC * W(x) / x * s.I; s.f = L.f(x); s.hp = L.hp(s.B); s.jc = CC * dW(x) / x
        s.K = brentq(lambda K: s.at(K), 1e-6, 60, xtol=1e-9) if K is None else K; s.end = s.at(s.K)
    def at(s, K):
        x, h = s.x, s.h; s.lam = np.sqrt(s.M**2 + K * K + s.g0.w)
        s.j = np.sqrt(s.M**2 + K * K + X_.get('wind', 1) * s.m**2 / x**2) * np.sqrt(np.maximum(W(x), 0))
        s.g = s.g0.do(1 / s.lam, s.j); s.dg = CubicSpline(x, s.g).derivative()(x)
        s.A2 = np.sum(s.f) / np.sum(2 * s.dg * s.j); dP = 2 * s.A2 * s.dg * s.j - s.f; s.P = (np.cumsum(dP) - dP / 2) * h
        c = s.g0.V.T @ (np.sqrt(x) * s.g); s.tail = s.A2 * np.sum(x * s.g * s.j) * h
        return np.sum(x * s.P) * h + ln().ends - s.tail + s.A2 * np.sum(c * c * K * K / s.lam) * h


def energy(c, r, z, law='per volume', G=4 / 3):
    """whole energy after stretches e^r (outward and round) and e^z (along); turns and lines frozen, tail solved anew"""
    x, h = c.x, c.h; v = 2 * r + z; q = (c.g0.V.T @ (np.sqrt(x) * c.j))**2 * h
    T = 1 / np.sqrt(c.M**2 + c.K**2 * math.exp(-2 * z) + math.exp(-2 * r) * c.g0.w)
    p = 1 if law == 'per volume' else -1                                       # else: carried as an amount of stuff
    loc = 2 * np.sum(x * c.j * c.g) * h * (math.exp(v) if p == 1 else 1)
    return (c.A2 * (loc - math.exp(p * v) * np.sum(q * T)) + math.exp(v) * np.sum(x * ln().u(c.B * math.exp(-r - z))) * h
            + np.sum(x * c.P) * h / (G - 1) * math.exp((1 - G) * v))


def second(fn, e=2e-3): return (-fn(2 * e) + 16 * fn(e) - 30 * fn(0) + 16 * fn(-e) - fn(-2 * e)) / 12 / e / e


def matrix(c, kap=0., G=4 / 3):
    """2 x 2 matrix of curvatures over (r, z), slopes taken by hand"""
    x, h, lam = c.x, c.h, c.lam; S = c.j + kap * c.g; q = (c.g0.V.T @ (np.sqrt(x) * S))**2 * h; L = ln()
    f1 = -1 / (2 * lam * (lam + kap)**2); f2 = 1 / (4 * lam**3 * (lam + kap)**2) + 1 / (2 * lam**2 * (lam + kap)**3)
    a = np.array([-2 * c.g0.w, -2 * c.K**2 + 0 * lam]); s, y = np.array([2, 1.]), np.array([1, 1.])
    d = a @ (q * f1); dd = (a * (q * f2)) @ a.T - 2 * np.diag(d); o = np.outer
    T = (np.sum(x * (2 * S * c.g - kap * c.g**2)) * h - np.sum(q / (lam + kap))) * o(s, s) - o(s, d) - o(d, s) - dd
    p1, p2 = np.sum(x * c.B * c.H) * h, np.sum(x * (c.B * c.H + c.B**2 * c.hp)) * h
    N = np.sum(x * L.u(c.B)) * h * o(s, s) - p1 * (o(s, y) + o(y, s)) + p2 * o(y, y)
    return c.A2 * T + N + (G - 1) * np.sum(x * c.P) * h * o(s, s)


def basis(x, nr):
    k = np.concatenate([np.linspace(LI, LI + 1, nr + 1), np.linspace(LI + 1, RO, nr + 1)[1:],
                        np.linspace(RO, RO + 1, nr + 1)[1:]]); t = np.r_[[LI] * 3, k, [RO + 1] * 3]
    b = BSpline(t, np.eye(len(t) - 4), 3,
        extrapolate=False); return np.nan_to_num(b(x)), np.nan_to_num(b.derivative()(x)), t


def form(c, n, k, kap=0., G=4 / 3, nr=8, XD=None, parts=False, lines=1):
    """second change of the energy for X, Y, Z times cos, sin, sin (n phi + k z), beside inertia of the lightest gas"""
    x, h, B, H, P, K, m = c.x, c.h, c.B, c.H, c.P, c.K, c.m; X, D = XD or basis(x, nr)[:2]; O = 0 * X; e = x[:, None]
    Xr, Xd, Y, Z = np.hstack([X, O, O]), np.hstack([D, O, O]), np.hstack([O, X, O]), np.hstack([O, O, X])
    S = c.j + kap * c.g; dS, dB = CubicSpline(x, S).derivative()(x), CubicSpline(x, B).derivative()(x)
    q = lambda a, w, b: a.T @ (w[:, None] * b) * h
    sg = Xd + Xr / e + n * Y / e + k * Z; Qf = (k * Z + Xd) * B[:, None] + Xr * dB[:, None]
    bend = X_.get('bend', 1) * H * B * n * n / x
    F = lines * (q(Qf, x * c.hp, Qf) + q(Xr, bend, Xr) + q(Z, bend, Z)) + q(sg, x * G * P * c.I, sg)
    C = lines * (q(Xr, c.jc * B * n, Y) - q(Xr, x * c.jc, Qf) - q(Xr, x * c.jc * B, sg)); F = F + (C + C.T) / 2
    for s in (1, -1):
        V = s * m * Y / e + K * Z; F += c.A2 * (q(Xr, x * c.dg * dS, Xr) + q(V, x * c.g * S, V))
        for t in (1, -1):
            o = op(s * m + X_.get('side', 1) * t * n, h); a = o.V.T @ ((Xr * dS[:, None] + t * V * S[:,
                None]) * np.sqrt(e))
            F -= c.A2 / 2 * (a.T / (np.sqrt(c.M**2 + (K + t * k)**2 + o.w) + kap)) @ a * h
    mu = x * (4 * P * c.I + B * H); N = q(Xr, mu, Xr) + q(Y, mu - x * B * H, Y) + q(Z, mu, Z)
    if parts:                                                              # what a stuff that resists shear would add
        Yd, Zd = np.hstack([O, D, O]), np.hstack([O, O, D]); w = 2 * x * c.I; ii = (Xd, (Xr + n * Y) / e,
            k * Z); tr = sum(ii)
        ij = ((Yd - (n * Xr + Y) / e) / 2, (Zd - k * Xr) / 2, (k * Y + n * Z / e) / 2)
        return F, N, sum(q(a, w, a) for a in ii) - q(tr, w, tr) / 3 + 2 * sum(q(a, w, a) for a in ij)
    return F, N


def keep(F, n, k):
    N = len(F) // 3; return np.r_[0:N] if n == k == 0 else np.r_[0:N, 2 * N:3 * N] if n == 0 else np.r_[0:3 * N]


def lowest(c, n, k, vec=False, shear=False, **kw):
    """lowest rate^2, (c/L)^2 (below nought: it grows); shear: the least stiffness that would stop it, units"""
    r = form(c, n, k, parts=shear, **kw); F = r[0]; i = np.ix_(*[keep(F, n, k)] * 2)
    N = r[2][i] + 1e-9 * r[1][i] if shear else r[1][i]; w, v = eigh(F[i], N, subset_by_index=[0, 0])
    if vec: u = np.zeros(len(F)); u[keep(F, n, k)] = v[:, 0]; return w[0], u
    return -w[0] if shear else w[0]


def worst(c, ns, ks, **kw):
    r = [(lowest(c, n, k, **kw), n, k) for n in ns for k in ks]; return (max if kw.get('shear') else min)(r)


def direct(c, n, k, v, eps, nr=8, nt=16, G=4 / 3):
    """the whole energy of the moved column, no expansion: every place found, tail solved anew in the room as it is"""
    t = basis(c.x, nr)[2]; N = len(v) // 3; q = np.linspace(LI, RO + 1,
        6001); d = q[1] - q[0]; th = np.arange(nt) * 2 * math.pi / nt
    X, Y, Z = (BSpline(t, v[i * N:(i + 1) * N], 3) for i in range(3)); L = ln(); m, M, K, h = c.m, c.M, c.K, c.h
    cs, sn = np.cos(th)[:, None], np.sin(th)[:, None]; y = lambda p: Y(p) / p
    a = CubicSpline(q, Y(q) / q).derivative()(q); r = q + eps * X(q) * cs; E = eps
    J = np.array([[1 + E * X.derivative()(q) * cs, -E * n * X(q) * sn, -E * k * X(q) * sn],
                  [E * a * sn, 1 + E * n * y(q) * cs, E * k * y(q) * cs],
                  [E * Z.derivative()(q) * sn, E * n * Z(q) * cs, 1 + E * k * Z(q) * cs]])
    vol = r / q * np.linalg.det(np.moveaxis(J, (0, 1), (2, 3)))
    b = L.B(q) / q / vol * np.sqrt(J[0, 1]**2 + (r * J[1, 1])**2 + J[2, 1]**2); j = lambda p: np.sqrt(
        M * M + K * K + m * m / p**2) * np.sqrt(np.maximum(W(p), 0)) * ((p > LI) & (p < RO + 1))
    g, dg = CubicSpline(c.x, c.g)(q), CubicSpline(c.x, c.dg)(q); P = CubicSpline(q,
        2 * c.A2 * dg * j(q) - L.f(q)).antiderivative()(q)
    I = lambda w: np.sum(w[:, 1:] + w[:, :-1]) * d / 2 / nt
    en = I(q * (vol * L.u(b) + P / (G - 1) * vol**(1 - G) + 2 * c.A2 * j(q) * g * vol))
    p, o = np.tile(c.x, (nt, 1)), np.tile(th[:, None], (1, len(c.x))); cl = lambda p: np.clip(p, LI, RO + 1)
    for _ in range(40): p, o = c.x - eps * X(cl(p)) * np.cos(o), th[:,
        None] - eps * (n * y(cl(p)) + k * Z(cl(p))) * np.sin(o)
    for s in (1, -1):
        f = j(p) * np.exp(-1j * eps * (K * Z(cl(p)) + s * m * y(cl(p))) * np.sin(o)); ft = np.fft.fft(f, axis=0) / nt
        for i in range(nt):
            tt = i if i < nt / 2 else i - nt
            if abs(tt) > 4: continue
            w = op(s * m + tt * n, h); u = w.V.T @ (np.sqrt(c.x) * ft[i])
            en -= c.A2 / 2 * np.sum(abs(u)**2 / np.sqrt(M * M + (K + tt * k)**2 + w.w)) * h
    return en


def area(c, n, k, nr=8):
    """what a share 1 of the three-area gas, P tr(F'F)/J, adds to form(): 4 P |dev sym grad|^2"""
    I = c.I; c.I = 2 * c.P * I
    try: return X_.get('area', 1) * form(c, n, k, nr=nr, parts=True)[2]
    finally: c.I = I


def slip(c, n, k, V=None, hold=0., share=0., nr=8, whole=False):
    """form() with the lines free to slide past the stuff between V[0] and V[1].  hold: weight of the induced currents
           that
    drag them in the walls, 1/depth^2, or Op^2 g/(g + nu) at growth g.  Slip of the vector potential: (al sin, ga cos,
           be cos);
    the walls' own current rides on the stuff.  whole: the matrix over (X, Y, Z, al, be, ga) as it is"""
    if V is None and not share: return form(c, n, k, nr=nr)[0]
    F = form(c, n, k, nr=nr, lines=0)[0] + (share * area(c, n, k, nr) if share else 0); V = V or (9.,
        9.); t = basis(c.x, nr)[2]
    hem = (LI + .5, LI + .7, LI + .9, LI + .97, LI + .99, LI + 1, LI + 1.03, LI + 1.2, LI + 2, V[0], V[1]); L = ln()
    far = {q for q in (.02, .5, 1.5, 3, 4.5, 5.7, 6.3, 6.6, 17.2, 17.5, 18.2, 19.5, 22, 27, 36, 55, 90,
        200) if V[0] <= q <= V[1]}      # open room
    p = sorted(far | {(LI + 1 + RO) / 2} | set(np.round(t, 9)) | {round(q,
        9) for q in hem + tuple(LI + RO + 1 - q for q in hem)})
    g, w = np.polynomial.legendre.leggauss(8); x = np.concatenate([.5 * (b - a) * g + .5 * (a + b) for a, b in zip(p,
        p[1:])])
    wt = np.concatenate([.5 * (b - a) * w for a, b in zip(p, p[1:])]); bs = BSpline(t, np.eye(len(t) - 4), 3,
        extrapolate=False)
    X, D = np.nan_to_num(bs(x)), np.nan_to_num(bs.derivative()(x)); O = 0 * X; e = x[:, None]
    Xr, Xd, Y, Z = np.hstack([X, O, O]), np.hstack([D, O, O]), np.hstack([O, X, O]), np.hstack([O, O, X])
    B = L.B(x); H = CC * W(x) / x; hp = L.hp(B); ep = np.where(B > 1e-9, H / np.maximum(B, 1e-12),
        1); jc = CC * dW(x) / x
    q = lambda a, w_, b: a.T @ ((w_ * wt)[:, None] * b); Qf = (k * Z + Xd) * B[:, None] + Xr * ((jc - H / x) / hp)[:,
        None]
    # lines tied to the stuff
    sg = Xd + (Xr + n * Y) / e + k * Z; T = q(Xr, jc * B * n, Y) - q(Xr, x * jc, Qf) - q(Xr, x * jc * B, sg)
    F = F + q(Qf, x * hp, Qf) + q(Xr, H * B * n * n / x, Xr) + q(Z, H * B * n * n / x, Z) + (T + T.T) / 2
    if V[0] == V[1]: return F
    kn = np.unique(np.concatenate([np.linspace(a, b, 3) for a, b in zip(p,
        p[1:]) if a >= V[0] - 1e-9 and b <= V[1] + 1e-9])); face = [q for q in (LI + 1, RO) if V[0] < q < V[1]]
    ts = np.sort(np.r_[[kn[0]] * 3, kn, [kn[-1]] * 3, face, face]); sb = BSpline(ts, np.eye(len(ts) - 4), 3,
        extrapolate=False); A, dA = np.nan_to_num(sb(x)), np.nan_to_num(sb.derivative()(x))
    # along the face the slip stops at V's ends
    A1, d1 = A[:, 1:-1], dA[:, 1:-1]; o, o1 = 0 * A, 0 * A1
    al, be, db, ga, dg = (np.hstack(q) for q in ((A, o1, o1), (o, A1, o1), (o, d1, o1), (o, o1, A1), (o, o1, d1)))
    br, bp, bz = -n * be / e + k * ga, k * al - db, ga / e + dg - n * al / e
    drag = np.where(((x > LI) & (x < LI + 1)) | ((x > RO) & (x < RO + 1)), hold, 0) + 1e-7; r = X_.get('ride', 1)
    N = q(br, x * ep, br) + q(bp, x * hp, bp) + q(bz, x * ep, bz) + sum(q(a, x * drag, a) for a in (al, be, ga))
    C = -q(br, ep * B * n, Xr) - q(bp, x * hp, Qf) + q(bz, ep * B * n, Z) + r * (
        k * q(al, x * jc, Xr) - q(db, x * jc, Xr) + n * q(be, jc, Y) - k * q(ga, x * jc, Y))
    return np.block([[F, C.T], [C, N]]) if whole else F - C.T @ np.linalg.solve(N, C)


GAP, ALL = (LI + 1, RO), (.02, 200.)
def least(c, n, k, nr=8, **kw):
    N = form(c, n, k, nr=nr)[1]; i = np.ix_(*[keep(N, n, k)] * 2)
    return eigh(slip(c, n, k, nr=nr, **kw)[i], N[i], eigvals_only=True, subset_by_index=[0, 0])[0]


def bend(c, p, **kw):
    """energy of a long bend of unit height (n = 1), over p^4, all else free to follow; and its p^2 term.
    A shift and a turn of the whole column cost nothing: their leavings on the grid are taken out by hand"""
    f = lambda q: slip(c, 1, q, whole=True,
        **kw); d = .04; G0, a, b, a2, b2, Gp = f(0.), f(d), f(-d), f(2 * d), f(-2 * d), f(p)
    G1, G2 = (8 * (a - b) - a2 + b2) / 12 / d, (16 * (a + b) - a2 - b2 - 30 * G0) / 24 / d / d; t = basis(c.x,
        8)[2]; N = len(t) - 4
    u0, u1 = np.zeros((2,
        len(G0))); u0[:N], u0[N:2 * N] = 1, -1; u1[2 * N:3 * N] = [t[i + 1:i + 4].mean() for i in range(N)]
    two = u0 @ G2 @ u0 + 2 * u0 @ G1 @ u1 + u1 @ G0 @ u1; v = u0 + p * u1; R = Gp @ v - G0 @ u0 - p * (G0 @ u1 + G1 @ u0)
    s = v @ Gp @ v - u0 @ G0 @ u0 - p * (2 * u0 @ G0 @ u1 + u0 @ G1 @ u0) - p * p * two
    Q = np.linalg.qr(np.column_stack([u0, np.eye(len(u0))[:, 1:]]))[0][:, 1:]; r = Q.T @ R
    return (s - r @ np.linalg.solve(Q.T @ Gp @ Q, r)) / p**4, two


# ==== checks
def near(a, b, tol): return abs(a - b) <= tol * abs(b)
_c = {}
def col(m, K=None, h=.01, M=20.):
    key = (m, K, h, M, tuple(X_.items()))
    if key not in _c: _c[key] = Col(m, M, K, h)
    return _c[key]


def k1():
    """shear, both choices of C; greatest shear and the other measure sqrt(D^2/4 + C^2/3)"""
    D, C1, C2 = (np.array(THREAD[k]) for k in ('D', 'C1', 'C2')); L = ln(); a = np.array([LI + .5, RO + .5])
    top = lambda C: max(np.max(abs(D) / 2), np.max(abs(D / 4 + C / 2)), np.max(abs(D / 4 - C / 2))) * U
    mis = lambda C: np.max(np.sqrt(D * D / 4 + C * C / 3)) * U
    g = op(0, .005); x = g.x; sW = np.sqrt(np.maximum(W(x), 0)); ds = np.where(sW > 1e-9, dW(x) / 2 / np.maximum(sW,
        1e-9), 0)
    # thread's field, tail in full
    A = 2000 / math.sqrt(500); t = 2 * A * ds * g.do(np.sqrt(500 + g.w), sW)
    f = [np.sum(t[i]) * .005 for i in (x < 12, x > 12)]; my = [(L.F1 - f[0]) / math.log((LI + 1) / LI),
        (L.F2 - f[1]) / math.log((RO + 1) / RO)]
    S = C1 @ a; lo = min((mis(np.array([q, (S - q * a[0]) / a[1]])), q) for q in np.linspace(5e3, 1.2e4, 1401))
    ok = near(mis(C1), THREAD['s1'], 1e-3) and near(top(C2), THREAD['s2'], 1e-3) and near(C1 @ a, C2 @ a, 1e-6) and \
        near(my[0], D[0], 1e-4) and near(my[1], D[1], 1e-4)
    return ok, (f'D {my[0]:.1f}, {my[1]:.1f}; first C: {mis(C1):.4g} (greatest shear {top(C1):.4g}); second: greatest '
        f'shear '
                f'{top(C2):.4g} (first measure {mis(C2):.4g}, whose own least is {lo[0]:.4g} at C = {lo[1]:.0f})')


def k2():
    """windings +-600, K 10, traces held to A sqrt(W): A2, G, and what the walls must bear (least greatest shear)"""
    m, M, K, h, L = 600, 20., 10., .005, ln(); o = op(m * X_.get('wind', 1),
        h); x = o.x; sW = np.sqrt(np.maximum(W(x), 0)); lam = np.sqrt(M * M + K * K + o.w)
    ds = np.where(sW > 1e-9, dW(x) / 2 / np.maximum(sW, 1e-9), 0); t = 2 * ds * o.do(lam, sW); i = x < 12
    A2, G = np.linalg.solve([[np.sum(t[i]) * h, -1], [np.sum(t[~i]) * h, 1]], [L.F1, L.F2]); n, e = 50, []
    c = o.V.T @ (np.sqrt(x) * sW); ax = L.ends + A2 * np.sum(c * c * (K * K / lam - lam)) * h + G * np.sum(x * W(x)) * h
    res = CubicSpline(x, x * (L.f(x) - A2 * t + G * dW(x))).antiderivative(); nv = 6 * n + 3; A, b, D = [], [], []
    # P_r at edges, P_phi, P_z in cells, last: shear
    for w, l in enumerate((LI, RO)):
        for q in range(n):
            xa, xb = l + q / n, l + (q + 1) / n; v = np.zeros(nv); r = w * (n + 1) + q
            v[r + 1], v[r], v[2 * n + 2 + w * n + q] = xb, -xa, -1 / n
            A.append(v); b.append(-float(res(xb) - res(xa))); Pr = np.zeros(nv); Pr[r] = Pr[r + 1] = .5
            Pf, Pz = np.eye(nv)[2 * n + 2 + w * n + q], np.eye(nv)[4 * n + 2 + w * n + q]
            e.append((xa + xb) / 2 / n * Pz)
            for p in (Pr - Pf, Pr - Pz, Pf - Pz):
                for s in (1, -1): D.append(s * p - 2 * np.eye(nv)[-1])
        for q in (0, n): A.append(np.eye(nv)[w * (n + 1) + q]); b.append(0)
    A.append(sum(e)); b.append(-ax); sol = linprog(np.eye(nv)[-1], A_ub=np.array(D), b_ub=np.zeros(len(D)),
        A_eq=np.array(A), b_eq=b,
                                                   bounds=[(None, None)] * (nv - 1) + [(0, None)], method='highs')
    left = sol.x[-1] * U
    return near(A2, THREAD['A2'], 1e-6) and near(G, THREAD['G'], 1e-5) and near(left, THREAD['left'], .03), (
        f'A2 {A2:.5f}, G {G:.2f} = {G*U:.3g} Pa, left {left:.3g} Pa')


def push(c):
    i = c.I > 0; gap = (c.x > LI + 1.3) & (c.x < RO - .3); bh = c.B * c.H
    cs = (4 * c.P / 3 + c.B**2 * c.hp)[i] / (4 * c.P + bh)[i]
    return dict(low=c.P[i].min(), top=c.P.max(), swing=np.ptp(c.P[gap]) / c.P.max(), sound=math.sqrt(cs.max()),
                gas=3 * np.sum(c.x * c.P) * c.h / ln().xu, tail=c.tail / ln().xu)


def k3():
    """the push: tuned values, above nought, sound under light's; energy beside the lines'"""
    out, ok = [], True
    for m, (K, A2, _) in THREAD['tuned'].items():
        a, b = col(m), col(m, K); r = push(b); ok &= near(a.K, K, 2e-4) and near(b.A2, A2,
            1e-5) and r['low'] > 0 and r['sound'] < 1
        ok &= m != 50 or near(r['top'] * U, THREAD['peak'], 5e-3)
        out.append(f'm {m}: K {a.K:.5f}, A2 {b.A2:.3f}, peak {r["top"]*U:.3g} Pa, uneven in the gap by '
            f'{r["swing"]:.1e}, fastest '
                   f'sound {r["sound"]:.3f} c, energy (lines 1) tails {r["tail"]:.1f} + gas {r["gas"]:.1f}')
    return ok, '; '.join(out)


def k4():
    """the question: (t, -0.9 t) = (outward and round, along)"""
    out, ok = [], True; sw = X_.get('swap', 0); law = 'an amount' if X_.get('amount') else 'per volume'
    for m, (K, _, want) in THREAD['tuned'].items():
        c = col(m, K); d = (lambda t: energy(c, -.9 * t, t, law)) if sw else (lambda t: energy(c, t, -.9 * t, law))
        a = second(d); q = matrix(c); v = np.array([1, -.9]); ok &= near(a, want, 2e-3) and near(v @ q @ v, a, 1e-4)
        o = second(lambda t: energy(c, -.9 * t, t)), second(lambda t: energy(c, t, -.9 * t, 'an amount'))
        out.append(f'm {m}: {a:+.4g} (other way round {o[0]:+.3g}; source as an amount {o[1]:+.3g})')
    return ok, '; '.join(out)


def twist(c): return c.A2 * c.m**2 * np.sum((c.g0.V.T @ (np.sqrt(c.x) * c.j))**2 / c.lam**3 * (1 - 3 * c.K**2 /
    c.lam**2)) * c.h


def turn(fn, a, b, tol=.3): return brentq(fn, a, b, xtol=tol)


def k5():
    out, ok = [], True
    for m in (50, 100, 600):
        c = col(m); q = matrix(c); w, v = np.linalg.eigh(q); v = v[:, 0] / v[0, 0]; r = -q[0, 1] / q[1, 1]
        ok &= q[0, 0] > 0 and q[1, 1] > 0 and (w[0] > 0) == (m < 600) and twist(c) > 0
        out.append(f'm {m}: ({q[0,0]:.4g}, {q[0,1]:.4g}, {q[1,1]:.4g}), lowest {w[0]:+.4g} along (1, {v[1]:.2f}); for '
            f'a given swell '
                   f'worst (1, {r:.2f}) {q[0,0]+r*q[0,1]:+.4g}; twist {twist(c):+.2g}')
    t = turn(lambda m: np.linalg.eigvalsh(matrix(col(m)))[0], 400, 600); ok &= 470 < t < 485
    return ok, '; '.join(out) + f'; turns at m = {t:.0f}'


def k6():
    """any change of the round: each radius by its own amount"""
    a = [lowest(col(m), 0, 0) for m in (50, 100, 600)]; t = turn(lambda m: lowest(col(m), 0, 0), 250, 400)
    s = turn(lambda m: lowest(col(m), 0, .003), 200, 300); c = col(600); w, v = lowest(c, 0, 0,
        vec=True); X = BSpline(basis(c.x, 8)[2], v[:len(v) // 3], 3)
    ok = a[0] > 0 and a[1] > 0 and a[2] < 0 and 320 < t < 335 and 260 < s < 275
    return ok, (f'length held: rate^2 {a[0]:+.2e}, {a[1]:+.2e}, {a[2]:+.2e} (c/L)^2, turns at m = {t:.0f}, with the '
        f'length free at '
                f'{s:.0f}; at 600 the walls move by {X(LI+.5)/X(9):.2f} and {X(RO+.5)/X(9):.2f} of the gap; e-fold '
                f'{LU/C0/math.sqrt(max(-w,1e-9)):.2g} s')


NS, KS = (0, 1, 2, 4, 8, 16, 30, 45, 70), (.1, .5, 1.5, 3, 5, 8, 14)


def k7():
    """ripples along, lobes round, corkscrews: 63 waves, each with free X, Y, Z"""
    r = {m: worst(col(m, h=.02), NS, KS) for m in (50, 100, 600)}; n0 = worst(col(600, h=.02), (0,),
        KS); z0 = worst(col(100, h=.02), (0,), KS)
    a, b = (worst(col(m, h=.02), (25, 30, 35, 40), (3.5, 4, 4.5, 5))[0] for m in (82, 86)); s = worst(col(100, h=.02),
        (4, 8, 16, 30, 45), KS, shear=True)
    ok = r[50][0] > 0 and r[100][0] < 0 and r[600][0] < 0 and z0[0] > 0 and n0[0] < 0 and a > 0 > b
    f = lambda q: f'{q[0]:+.2g} at ({q[1]}, {q[2]})'
    return ok, (f'lowest rate^2 at (lobes, waves along): m 50 {f(r[50])}; 100 {f(r[100])}, none for no lobes '
        f'({z0[0]:+.1g}); 600 {f(r[600])}, no '
                f'lobes {f(n0)}; m 82 {a:+.2g}, 86 {b:+.2g}; a stiffness against shear of {s[0]*U:.2g} Pa stops them '
                f'at 100')


def k8():
    """moved whole: nought. And the energy summed anew with no expansion, for shakes of every kind"""
    c = col(100); x = c.x; one = (c.I[:, None], 0 * x[:, None]); F = form(c, 1, 0, XD=one)[0]; v = np.array([1, -1,
        0]); tr = v @ F @ v / abs(F).max()
    out, ok = [f'moved whole {tr:.0e}'], abs(tr) < 2e-5; rng = np.random.default_rng(1); eps = 2e-3
    for m, n, k in ((100, 40, 5.), (600, 0, 8.), (600, 8, .1), (50, 3, 1.)):
        c = col(m); N = basis(x, 8)[0].shape[1]
        if m == 50: v = np.array([math.sin(i / 3 + p) for p in range(3) for i in range(N)])
        else: v = lowest(c, n, k, vec=True)[1]; v = v / abs(v).max()
        w = v @ form(c, n, k)[0] @ v / 2; e = [direct(c, n, k, v, q) for q in (-eps, 0,
            eps)]; d = (e[0] - 2 * e[1] + e[2]) / eps**2
        ok &= near(d, w, .03); out.append(f'({m}; {n}, {k:g}) {d:+.4g} for {w:+.4g}')
    return ok, '; '.join(out)


def k9():
    """our own laws: size held fast; a push that doesn't know the size; what would mend 600"""
    c = col(600); e = lambda **k: np.linalg.eigvalsh(matrix(c, **k))[0]; fast = 1e4 * X_.get('soft', 1)
    held, blind, both = e(kap=fast), e(G=0), e(kap=fast, G=0); G1 = turn(lambda g: e(G=g), 1, 3,
        1e-4); k1_ = turn(lambda k: e(kap=k), 0, 100, 1e-3)
    k2_ = turn(lambda k: lowest(c, 0, 0, kap=k), 0, 400, .1); w = [worst(col(m, h=.02), ns, (4, 6, 8),
        kap=fast) for m, ns in ((600, (0,)), (100, (30, 45, 60)))]
    b = [np.linalg.eigvalsh(matrix(col(m), G=0, kap=q))[0] for m in (50, 100) for q in (0, fast)]
    r2 = lowest(c, 0, 0,
        G=2)
    ok = (held > 0 and blind < 0 and both < 0 and max(b) < 0 and w[0][0] < 0 and w[1][0] < 0 and r2 < 0
          and lowest(c, 0, 0, kap=fast) > 0)
    return ok, (f'm 600, lowest of the matrix: size held fast {held:+.4g}, push that ignores the size {blind:+.4g} '
        f'({both:+.4g} with both); '
                f'm 50, 100 so {b[0]:+.3g}, {b[2]:+.3g}; mended for even stretches by a source stiffness {k1_:.1f}/L '
                f'({k1_/c.lam.min():.2f} of the tail\'s '
                f'least) or a gas of index {G1:.2f}; for any round change {k2_:.0f}/L, no index up to 2; held fast it '
                f'still ripples: 600 {w[0][0]:+.2g}, 100 {w[1][0]:+.2g}')


def k10():
    """RIM-822's own line on the gas: 4 to 7 times the lines' energy; for both rows?"""
    L, r = ln(), []
    for m, M, K, A2, G in ((600, 20, 10, 89.47, 2852), (100, 20, 1, 1135, 22795)):
        x = np.linspace(LI, RO + 1, 20001); w = np.maximum(W(x),
            0); d = x[1] - x[0]; La = np.sqrt(M * M + K * K + m * m / x**2)
        r.append((np.sum(x * A2 * w * La) * d, G * np.sum(x * w) * d))
    v = [((t + X_.get('gas', 3) * g) / L.xu) for t, g in r]
    return 7 < v[0] < 9 and 40 < v[1] < 52, f'tail and gas over the lines: +-600 {v[0]:.1f}, +-100 {v[1]:.1f}'


def k11():
    """the three-area gas: nought beside 3 P J^(-1/3) at first order, 4 P |dev sym|^2 at second; the share that mends"""
    e = np.random.default_rng(0).normal(size=(3, 3)); I3 = np.eye(3); d = 1e-3
    w = lambda t: (lambda F: np.trace(F.T @ F) / np.linalg.det(F) - 3 * np.linalg.det(F)**(-1 / 3))(I3 + t * e)
    one, two = ((w(d) - w(-d)) / 2 / d,
        (w(d) - 2 * w(0) + w(-d)) / d / d); s = (e + e.T) / 2
    s = s - np.trace(s) / 3 * I3; want = 4 * np.sum(s * s)
    c = col(600,
        10.026002); q = matrix(c); share = -np.linalg.det(q) / (q.sum() * 8 / 3 * np.sum(c.x * c.P) *
            c.h) / X_.get('area', 1); r = []
    for m, ns, ks in ((600, (0,), (0,)), (600, (0, 1, 8), (.03, 3)), (600, (100, 200, 400), (.03,)), (100, (30, 40,
        50), (4, 5, 6))):
        o = []; v = col(m, h=.02)
        for n in ns:
            for k in ks:
                F, N = form(v, n, k); i = np.ix_(*[keep(F, n, k)] * 2)
                o.append((-eigh(F[i], (area(v, n, k) + 1e-10 * N)[i], eigvals_only=True, subset_by_index=[0, 0])[0],
                    n, k))
        r.append(max(o))
    a, b, z, h = r; ok = abs(one) < 1e-4 and near(two, want, 1e-4) and near(share, .041606,
        1e-4) and a[0] < b[0] < 1 < z[0] and h[0] < .005
    return ok, (f'first order {one:.0e}, second {two:.5f} for {want:.5f}; share for even stretches {share:.6f}; 600: '
        f'any round change {a[0]:.2f}, few lobes '
                f'{b[0]:.2f}, {z[1]} lobes {z[0]:.2f}; 100: {h[0]:.4f} at ({h[1]}, {h[2]}); each flux '
                f'{math.sqrt(2*share*c.P.max()):.1f} Bc')


def k12():
    """the long bend, m = 50: p^2 is the load on the ends, p^4 the stiffness; the thread's walls, Op = 10, nu = 0.001"""
    c, off = col(50), col(50, K=1.); z = bend(off, .05, V=GAP)[1] / (-2 * off.end); T = LU / C0; r = {}
    r['frozen all through'] = bend(c, .01)[0]; r['gap free'] = bend(c, .01, V=GAP)[0]
    for s in (.1, .3, 3.): r[f'currents spread over {s}'] = bend(c, .01, V=ALL, hold=s**-2)[0]
    r['same with three-area gas, relaxed'] = bend(c, .01, V=ALL, share=1.)[0]
    slow = [bend(c, .1, V=ALL, share=q)[0] for q in (0, 1)]; w = turn(lambda w: bend(c, .1, V=ALL, hold=w)[0], 1, 5,
        .003)
    g = 1e-3 * w / (100 - w); lim = r['gap free'] * 1e-4 / 2
    ok = near(z, 1, 1e-3) and min(r.values()) > 0 and slow[0] < 0 < slow[1] and near(T / g, 69e-15, .05)
    return ok, (f'p^2 term over -2 x end load {z:.4f}; energy/p^4 at p = .01 (1e6): ' + ', '.join(f'{k_} '
        f'{v/1e6:.2f}' for k_, v in r.items())
                + f'; at p = .1, walls relaxed: gas {slow[0]/1e6:+.2f}, three-area gas {slow[1]/1e6:+.0f}; the gas '
                    f'grows in {T/g:.3g} s (currents to '
                f'{w**-.5:.2f}); end load that turns p = .01: {lim:.0f}')


def ring(c, k, share=0.):
    """rings of waves k wholly inside the gap's gas, whose lines are let go (a trial: the true lowest is no higher)"""
    t = np.r_[[LI + 1.01] * 3, np.linspace(LI + 1.01, RO - .01, 40), [RO - .01] * 3]; b = BSpline(t,
        np.eye(len(t) - 4)[:, 1:-1], 3, extrapolate=False)
    XD = np.nan_to_num(b(c.x)), np.nan_to_num(b.derivative()(c.x)); F, N = form(c, 0, k, XD=XD, lines=0)
    if share: I = c.I; c.I = 2 * c.P * I; F = F + share * form(c, 0, k, XD=XD, parts=True)[2]; c.I = I
    i = np.ix_(*[keep(F, 0, k)] * 2); return eigh(F[i], N[i], eigvals_only=True, subset_by_index=[0, 0])[0]


def k13():
    """walls relaxed: how many of 110 waves turn, gas and three-area gas; and rings of short waves in the gap's
    own gas"""
    c = col(50, h=.02); ns, ks = (0, 1, 2, 3, 4, 6, 8, 12, 16, 24), (.1, .15, .2, .3, .45, .7, 1, 1.6, 2.5, 4, 8)
    bad = [(a, k) for a in ns for k in ks if least(c, a, k, V=ALL, nr=5) < 0]; more = []
    for a, k in bad:
        F, N = slip(c, a, k, V=ALL, nr=5), form(c, a, k, nr=5)[1]; i = np.ix_(*[keep(N, a, k)] * 2)
        more.append((-eigh(F[i], (area(c, a, k, 5) + 1e-10 * N)[i], eigvals_only=True, subset_by_index=[0, 0])[0], a, k))
    d = col(100, h=.02); F, N = slip(d, 0, .07, V=ALL), form(d, 0, .07)[1]; i = np.ix_(*[keep(N, 0, .07)] * 2)
    far = -eigh(F[i], (area(d, 0, .07) + 1e-10 * N)[i], eigvals_only=True, subset_by_index=[0, 0])[0]
    n = len(bad), sum(least(c, a, k, V=ALL, share=1., nr=5) < 0 for a in ns for k in ks); need = max(more)
    f = col(50); a, b = [ring(f, k) for k in (8, 30, 50, 120)], ring(f, 120, 1e-3)
    ok = n[0] > 10 and n[1] == 0 and need[0] < .003 and .02 < far < .03 and a[0] > 0 > a[3] and b > 0
    return ok, (f'of 110: gas {n[0]}, three-area gas {n[1]} below nought, a share of {need[0]:.4f} is enough for all '
        f'(worst at {need[1:]}), at m 100 {far:.3f} (0, 0.07); m 50, gap free, no lobes, 8, 30, 50, 120 waves along: '
        f'rate^2 ' + ', '.join(
        f'{q:+.1e}' for q in a) + f'; a share of 0.001 gives {b:+.1e}; e-fold {LU/C0/math.sqrt(abs(min(a))):.1g} s')


def k14():
    """a bound current for the walls' load"""
    e, me, hb, mu0, muB, mun = (1.602176634e-19, 9.1093837e-31, 1.054571817e-34, 1.25663706e-6,
        9.2740101e-24, 9.6623651e-27); Bc = 4.41400528e9
    al, MeV, hc = 1 / 137.035999, 1e6 * e, 1.973269804e-13; x = np.linspace(LI, LI + 1,
        4001); jmax = np.max(CC * dW(x) / x)
    j = jmax * Bc / mu0 / LU; net = 2 * math.pi * CC * Bc * LU / mu0; n0 = j / e / C0
    Op = math.sqrt(n0 * e * e / (8.8541878e-12 * me)) * LU / C0
    b = float(ln().B(np.array([LI + 1]))[0]); B = b * Bc; M = CC / (LI + 1) * Bc / mu0; budget = 1.53e29
    pf = lambda n: (6 * math.pi**2 * n)**(1 / 3) * hc; n1 = M / muB; E1 = math.hypot(pf(n1),
        .511); P1 = n1 * E1 * MeV / 4                   # full moment
    n2 = turn(lambda q: 10**q * muB * 1.5 * .511 / math.hypot(pf(10**q), .511) - M, 40, 45,
        1e-6); n2 = 10**n2; P2 = n2 * pf(n2) * MeV / 4     # moment falls as m/E
    n3 = M / mun; P3 = .4 * n3 * pf(n3)**2 / 2 / 939.565 * MeV; wp = math.sqrt(4 * math.pi * al * n1 * hc**3 / E1)
    # electrons on their orbits, all levels, m^4
    def P(mu, b):
        n = np.arange(int((mu * mu - 1) / 2 / b) + 1); m = np.sqrt(1 + 2 * n * b)
        p = np.sqrt(np.maximum(mu * mu - m * m, 0))
        return b / 4 / math.pi**2 * np.sum((2 - (n == 0)) * (mu * p - m * m * np.log((mu + p) / m)))
    mag = lambda mu: 4 * math.pi * al * (P(mu, b * (1 + 1e-6)) - P(mu,
        b * (1 - 1e-6))) / (2e-6 * b) / b; u4 = U * 4 * math.pi * al
    top = brentq(lambda mu: P(mu, b) * u4 - budget, 5, 200); mus = np.linspace(1.1, top,
        6000); got = max(mag(q) for q in mus); lone = mag(math.sqrt(1 + 2 * b) * .99999)
    vac = -loop(b)[1] * -1 / b; Omin = X_.get('slow', 1) * jmax * math.sqrt(U / budget); half = jmax**2 / .25 * U
    gam = (Op / Omin)**2; ok = near(j, 1.93e27, .01) and near(Op, 474.7,
        .01) and P2 > 100 * budget and P3 > 100 * budget and got < .1 and vac < .01 and 2 < Omin < 2.4
    return ok, (f'peak {j:.3g} A/m^2, least electrons {n0:.3g}/m^3, Op {Op:.1f}; net current of the inner wall '
        f'{net:.3g} A; B {B:.3g} T, M {M:.3g} A/m; spins, full moment: '
                f'{n1:.2g}/m^3, {E1:.0f} MeV, {P1:.2g} Pa, plasma {wp:.2f} MeV; moment as m/E: {n2:.2g}/m^3, {P2:.2g} '
                f'Pa = {P2/budget:.0f} budgets; neutrons {n3:.2g}/m^3, '
                f'{P3:.2g} Pa = {P3/budget:.0f}; orbits: lowest alone {lone:.4f} of B, best within the budget '
                f'({top*.511:.0f} MeV) {got:.3f}; vacuum {vac:.4f}; '
                f'a stream near c: push = mu0 j^2 (c/wp)^2, so Op over {Omin:.2f} (electrons of {gam*.511e-3:.0f} '
                f'GeV); at Op 0.5 {half:.2g} Pa')


CHECKS = [('J1', 'shear, two choices of C', k1), ('J2', 'the pinned trace', k2), ('J3', 'the push', k3), ('J4',
    'the question', k4),
          ('J5', 'every even stretch', k5), ('J6', 'any change of the round', k6), ('J7', 'ripples and lobes', k7),
          ('J8', 'summed anew without expansion', k8), ('J9', 'our own laws, and mending', k9), ('J10',
              'a slip of ours', k10),
          ('J11', 'the three-area gas', k11), ('J12', 'the long bend and the walls', k12), ('J13',
              'walls relaxed, gap let go', k13),
          ('J14', 'a bound current', k14)]
MUTANTS = [('loop', 0, k1, 'no electron loop in the lines'), ('wind', 0, k2, 'winding left out of the tail'),
           ('wind', 0, k3, 'winding left out of the source'), ('swap', 1, k4, 'the two directions the other way round'),
           ('amount', 1, k4, 'source carried as an amount of stuff'), ('loop', -1, k3, 'the loop with its sign turned'),
           ('side', 0, k8, 'ripples that don\'t change the winding'), ('bend', 0, k8, 'lines that bend for nothing'),
           ('soft', 0, k9, 'a soft source called fast'), ('gas', 1, k10, 'a gas that weighs only its push'),
           ('area', .5, k11, 'half the stiffness'), ('ride', 0, k12, 'the walls\' own current left behind'),
           ('slow', 3, k14, 'a stream at a third of its push')]


def main():
    t = time.time(); arg = sys.argv[1] if len(sys.argv) > 1 else '--selftest'; bad = 0
    if arg == '--table':
        for m in (50, 82, 100, 200, 300, 480, 600):
            c = col(m, h=.02); r = push(c); print(m,
                f'K {c.K:.4f} A2 {c.A2:.2f} peak {r["top"]*U:.3g} Pa, energy {r["tail"]+r["gas"]:.1f} lines, matrix '
                                                f'{np.linalg.eigvalsh(matrix(c))[0]:+.3g}, round {lowest(c,0,0):+.2g}, '
                                                f'no lobes {worst(c,(0,),KS)[0]:+.2g}, all {worst(c,NS,KS)}')
        return 0
    if arg == '--mutants':
        for k, v, f, why in MUTANTS:
            X_.clear(); X_[k] = v
            try: ok = f()[0]
            except Exception as e: ok = False; why += f' (stopped: {type(e).__name__})'
            bad += ok; print(('MISSED ' if ok else 'caught ') + why, flush=True)
        X_.clear(); print(f'{len(MUTANTS)-bad} of {len(MUTANTS)} caught, {time.time()-t:.0f} s'); return bad
    for n, what, f in CHECKS:
        ok, s = f(); bad += not ok; print(f'{"ok  " if ok else "FAIL"} {n:4}{what}: {s}', flush=True)
    print(f'{len(CHECKS)-bad} of {len(CHECKS)}, {time.time()-t:.0f} s'); return bad


if __name__ == '__main__': sys.exit(1 if main() else 0)
