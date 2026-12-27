#!/usr/bin/env python3
"""return_776.py -- light's own mode in a street whose magnetic lines run back outside (entry 8125676395).

Light runs along z. The lines: A_z = B y inside r < a, B a^2 y/r^2 outside; currents on the rim. Our plane's law, 676's:
L(S) = 1 - sqrt(1 - 2 S), S = (E^2 - B^2)/2, in units of the half push. Two sheets, a gap D, gravity across by the
record's kernel exp(-q R)/(4 pi R), first order. Units: hbar = c = 1, r_h = 1, 8 G5 E = 3 pi, half push = 3/(8 pi G5 l).
Own code throughout; check_776.py isn't imported. READ: the record's 23.0 l, 15.1 E, l, r_h, D, w, 2.7e20 T.
Assumed: the rim's currents run in wires far heavier than the light's push can shake (R12 lets them be shaken).
Recalled: charges in very strong lines run freely along them, with (plasma rate)^2 = 2 alpha e B/pi (R9, R13).

  R1  the law: how a wave feels the background (eps, 1/mu), and light across the lines at 1/sqrt(1 + b^2)
  R2  the solver (all three parts of the electric side, exact radius, round waves) against a fibre known in closed form
  R3  the true mode with the return field, beside the one-number mode without it
  R4  what else is held: the other swing, barely; no second pattern of either
  R5  the wave's whole first-order stress: kept but for the push on the rim's currents, which is J x beta
  R6  the tie across the gap with that stress: length and weight, beside the record's
  R7  the best radius and strength
  R8  launching: the most a round bundle can put in, and take out
  R9  known charges: light's electric side along the lines is shorted out. Then nothing is held
  R10 a ring street, its lines closed inside it: no return field, nothing along the lines, 2.7 times heavier
  R11 what pushes on rim and ends, and the least holder: exact sums for this field
  R12 a rim as light as can be is shaken by the light (estimate)
  R13 the amounts in metres, teslas and newtons

  python3 return_776.py --selftest | --mutants
"""
import math
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "2")
import numpy as np                                                               # noqa: E402
import scipy.linalg as la                                                        # noqa: E402
from numpy.polynomial.legendre import Legendre, leggauss                         # noqa: E402
from scipy.optimize import brentq, minimize_scalar                               # noqa: E402
from scipy.special import j0, j1, jv, k0e, k1e, kv                               # noqa: E402

MUT = {}
W0, GAP = 1.03, 3.8
A0, B0 = 5.0, 0.29                                                               # the brief's first street
ABEST, BBEST = 5.16, 0.2532                                                      # found by a search, held by R7
RING = (0.3143, 7.187, 16.63)                                                    # b at the inner wall, the two walls
G, C, MU0 = 6.67430e-11, 299792458.0, 1.25663706212e-6
ELL, RH = (0.667e-9, 10.607e-6), (8.5e-18, 2.1e-16)                              # metres (READ, the record)
PER = 2 * 3 / (8 * math.pi) / (3 * math.pi / 8)                                  # energy an l of both sheets, in E


# ---------------------------------------------------------------- the solver
def lagrange(xn, x):
    n = len(xn)
    c = [1 / np.prod(xn[i] - np.delete(xn, i)) for i in range(n)]
    V, dV = np.zeros((len(x), n)), np.zeros((len(x), n))
    for i in range(n):
        o = np.delete(xn, i)
        V[:, i] = c[i] * np.prod(x[:, None] - o[None, :], axis=1)
        for j in range(n - 1):
            dV[:, i] += c[i] * np.prod(x[:, None] - np.delete(o, j)[None, :], axis=1)
    return V, dV


def radial(edges, p, nq):
    xn = np.r_[-1, np.sort(Legendre.basis(p).deriv().roots().real), 1]
    xq, wq = leggauss(nq)
    V, dV = lagrange(xn, xq)
    ne = len(edges) - 1
    L, dL = np.zeros((ne * nq, ne * p + 1)), np.zeros((ne * nq, ne * p + 1))
    r, w = [], []
    for e in range(ne):
        h, c = (edges[e + 1] - edges[e]) / 2, (edges[e + 1] + edges[e]) / 2
        r += list(c + h * xq)
        w += list(h * wq)
        L[e * nq:(e + 1) * nq, e * p:e * p + p + 1] = V
        dL[e * nq:(e + 1) * nq, e * p:e * p + p + 1] = dV / h
    return np.array(r), np.array(w), L, dL


WAVES = {"ee": (0, 2, "c"), "oo": (2, 2, "s"), "eo": (1, 2, "s"), "oe": (1, 2, "c")}  # parity in x, y: cos or sin


def mul(p, q):
    return "".join("e" if a == b else "o" for a, b in zip(p, q))


class Grid:
    """functions of (r, angle) for each part of a field, with their slopes along x and y"""
    def __init__(s, edges, pars, mmax, p, nth):
        r, wr, L, dL = radial(edges, p, p + 4)
        th = (np.arange(nth) + 0.5) * np.pi / 2 / nth
        s.r, s.nth = r, nth
        s.R, s.T = np.repeat(r, nth), np.tile(th, len(r))
        s.W = np.repeat(wr * r, nth) * np.pi / 2 / nth * 4
        ct, st = np.cos(s.T), np.sin(s.T)
        L, dL = np.repeat(L, nth, 0), np.repeat(dL, nth, 0)
        V, X, Y, own = [], [], [], []
        for c, pa in enumerate(pars):
            m0, dm, kind = WAVES[pa]
            for m in range(m0, mmax + 1, dm):
                f, g = np.cos(m * s.T), -m * np.sin(m * s.T)
                if kind == "s":
                    f, g = np.sin(m * s.T), m * np.cos(m * s.T)
                keep = np.arange(0 if m == 0 else 1, L.shape[1] - 1)
                d, q = dL[:, keep] * f[:, None], L[:, keep] * (g / s.R)[:, None]
                V.append(L[:, keep] * f[:, None])
                X.append(d * ct[:, None] - q * st[:, None])
                Y.append(d * st[:, None] + q * ct[:, None])
                own += [c] * len(keep)
        s.V, s.X, s.Y, s.own = np.hstack(V), np.hstack(X), np.hstack(Y), np.array(own)

    def q(s, a, w, b):
        return a.T @ ((w * s.W)[:, None] * b)


def dipole(b, a, back=True):
    def f(r, t):
        i = r < a
        s = np.where(i, 1.0, (a / r) ** 2 * back)
        return (b * np.where(i, 1.0, s * np.cos(2 * t)), b * np.where(i, 0.0, s * np.sin(2 * t)), 1 + (b * s) ** 2,
                np.where(i, 0.0, -4 * (b * s) ** 2 / r))
    return f


def coax(b, a1, a2):
    def f(r, t):
        B = b * np.where((r > a1) & (r < a2), a1 / r, 0.0)
        return -B * np.sin(t), B * np.cos(t), 1 + B * B, -2 * B * B / r
    return f


class Vec(Grid):
    """e = (e_x, e_y, i e_z) e^{i(kz - wt)}: curl(1/mu curl e) = w^2 eps e, made whole by a term in div(eps e)"""
    def __init__(s, bg, edges, pary="ee", mmax=4, p=6, nth=9, med=None, extra=None):
        pars = (mul(pary, "oo"), pary, mul(pary, "eo"))
        super().__init__(edges, pars, mmax, p, nth)
        R, T, V, X, Y = s.R, s.T, s.V, s.X, s.Y
        s.bx, s.by, u, du = bg(R, T)
        s.u = u
        eps, deps, mi = u ** -0.5, -0.5 * u ** -1.5 * du, u ** -0.5
        mm = (mi * (1 - s.bx ** 2 / u), -mi * s.bx * s.by / u, mi * (1 - s.by ** 2 / u), mi)
        if med:
            eps, deps, mm = med(R)
        s.mm = mm
        z = [(s.own == c) * 1.0 for c in range(3)]
        s.E = E = [V * z[c] for c in range(3)]
        s.C0 = C0 = [Y * z[2], -X * z[2], X * z[1] - Y * z[0]]
        s.C1 = C1 = [-E[1], E[0]]
        D0 = eps[:, None] * (X * z[0] + Y * z[1])
        D0 = D0 + deps[:, None] * (np.cos(T)[:, None] * E[0] + np.sin(T)[:, None] * E[1])
        D1, q, sp = -eps[:, None] * E[2], s.q, 1.3
        sy = lambda M: M + M.T                                                   # noqa: E731
        A = [q(C0[0], mm[0], C0[0]) + q(C0[1], mm[2], C0[1]) + sy(q(C0[0], mm[1], C0[1])) + q(C0[2], mm[3], C0[2])
             + sp * q(D0, 1, D0),
             sy(q(C0[0], mm[0], C1[0]) + q(C0[1], mm[2], C1[1]) + q(C0[0], mm[1], C1[1]) + q(C1[0], mm[1], C0[1])
                + sp * q(D0, 1, D1)),
             q(C1[0], mm[0], C1[0]) + q(C1[1], mm[2], C1[1]) + sy(q(C1[0], mm[1], C1[1])) + sp * q(D1, 1, D1)]
        if extra:
            A = [x + y for x, y in zip(A, extra(s))]
        s.ch = la.cholesky(sum(q(E[c], eps, E[c]) for c in range(3)), lower=True)
        half = lambda M: la.solve_triangular(s.ch, M, lower=True)                # noqa: E731
        s.B = [half(half(M).T) for M in A]

    def low(s, k, n=1):
        return la.eigh(s.B[0] + k * s.B[1] + k * k * s.B[2], subset_by_index=[0, n - 1])

    def held(s, w, n=1):
        k = w * (1 + 1e-6)
        return int((s.low(k, n)[0] < w * w * (1 - 1e-5)).sum())

    def solve(s, w, k=None):
        k = k or w * 1.005
        for _ in range(40):
            v, U = s.low(k)
            x = U[:, 0]
            dk = (w * w - v[0]) / (x @ (s.B[1] + 2 * k * s.B[2]) @ x)
            k += dk
            if abs(dk) < 1e-13:
                break
        c = la.solve_triangular(s.ch.T, x)
        if ((s.E[1] @ c) * np.sin(s.T) ** 2 * s.W).sum() < 0:
            c = -c
        s.k, s.w, s.n = k, w, k / w
        s.e = e = [M @ c for M in s.E]
        K = [s.C0[0] @ c + k * (s.C1[0] @ c), s.C0[1] @ c + k * (s.C1[1] @ c), s.C0[2] @ c]
        s.be = be = [K[0] / w, K[1] / w, -K[2] / w]                              # third part times i
        s.h = [s.mm[0] * be[0] + s.mm[1] * be[1], s.mm[1] * be[0] + s.mm[2] * be[1]]
        s.flow = (e[0] * s.h[1] - e[1] * s.h[0]) / 2
        s.P = (s.flow * s.W).sum()
        s.Phf = c @ s.ch @ (s.B[1] + 2 * k * s.B[2]) @ s.ch.T @ c / (4 * w)      # the same, with what a rim carries
        return s


def edges(a, q):
    e, d = [0, a / 2, a], a / 2
    while e[-1] < a + 22 / q:
        e.append(e[-1] + d)
        d *= 1.45
    return e


def plain(a, b, w):
    """the one-number mode without the return field: how fast it dies off outside, share of its flow in the core"""
    V = a * w * b

    def f(x):
        y = math.sqrt(V * V - x * x)
        return x * j1(x) * k0e(y) - y * k1e(y) * j0(x)
    U = brentq(f, 1e-9, min(V, 2.404825) - 1e-13)
    y = math.sqrt(V * V - U * U)
    core = 1 + (j1(U) / j0(U)) ** 2
    return y / a, core / (core + (k1e(y) / k0e(y)) ** 2 - 1), U


def street(a, b, w=W0, **kw):
    return Vec(dipole(b, a), edges(a, min(plain(a, b, w)[0], 0.3) * 0.9), **kw).solve(w)


# ---------------------------------------------------------------- stress and tie
PAR = {"00": "ee", "0x": "oe", "0y": "eo", "0z": "ee", "xx": "ee", "yy": "ee", "zz": "ee", "xy": "oo", "xz": "oe",
       "yz": "eo"}


def stress(m):
    """first order in the wave, for L(S): T00 = L_S E^2 - L, T0i = L_S E x B, Tij = -L_S(EE + BB) + (L_S B^2 + L)"""
    bx, by, u = m.bx, m.by, m.u
    LS, LSS = u ** -0.5, u ** -1.5
    ex, ey, ez = m.e
    hx, hy, hz = m.be
    if MUT.get("R5"):
        hz = -hz
    Bb = bx * hx + by * hy
    tr = (LS - LSS * (u - 1)) * Bb
    return {"00": LS * Bb, "0x": -1j * LS * ez * by, "0y": 1j * LS * ez * bx, "0z": LS * (ex * by - ey * bx),
            "xx": -2 * LS * bx * hx + LSS * Bb * bx * bx + tr, "yy": -2 * LS * by * hy + LSS * Bb * by * by + tr,
            "zz": tr, "xy": -LS * (bx * hy + by * hx) + LSS * Bb * bx * by, "xz": -1j * LS * bx * hz,
            "yz": -1j * LS * by * hz}


def waves(m, T, turn="ee", P=4.0, npp=36, nph=8):
    """the stress by its waves along the sheet"""
    xg, wg = leggauss(npp)
    p, ph = (xg + 1) / 2 * P, (np.arange(nph) + 0.5) * np.pi / 2 / nph
    m.wt = np.repeat(wg * P / 2 * p, nph) * np.pi / 2 / nph * 4 / (2 * np.pi) ** 2
    m.px, m.py = np.outer(p, np.cos(ph)).ravel(), np.outer(p, np.sin(ph)).ravel()
    X, Y = np.outer(m.px, m.R * np.cos(m.T)), np.outer(m.py, m.R * np.sin(m.T))
    cx, sx, cy, sy = np.cos(X), np.sin(X), np.cos(Y), np.sin(Y)
    K = {"ee": cx * cy, "oo": -sx * sy, "oe": -1j * sx * cy, "eo": -1j * cx * sy}
    return {n: K[mul(PAR[n], turn)] @ (m.W * v) for n, v in T.items()}


def push(m, F):
    """what the wave gives to whatever holds the lines: power, and force along x, y, z"""
    k, w, x, y = 1j * m.k, 1j * m.w, 1j * m.px, 1j * m.py
    row = lambda o, a, b, c: w * F[o] - k * F[c] - x * F[a] - y * F[b]           # noqa: E731
    return row("00", "0x", "0y", "0z"), row("0x", "xx", "xy", "xz"), row("0y", "xy", "yy", "yz"), row("0z", "xz", "yz",
                                                                                                     "zz")


def heavy(m, F):
    """add the wires' own stress: they take up the push as moving weight, so that all is kept"""
    P, fx, fy, fz = push(m, F)
    G2 = dict(F)
    r = [1j * q / m.w for q in (fx, fy, fz)]
    G2["0x"], G2["0y"], G2["0z"] = F["0x"] + r[0], F["0y"] + r[1], F["0z"] + r[2]
    G2["00"] = F["00"] - 1j * (1j * m.px * r[0] + 1j * m.py * r[1] + 1j * m.k * r[2] - P) / m.w
    return G2


def length(m, F, D=GAP, P=None):
    """a whole passage, in l"""
    s = lambda n: abs(F[n]) ** 2                                                 # noqa: E731
    t = abs(-F["00"] + F["xx"] + F["yy"] + F["zz"]) ** 2
    x = s("00") + s("xx") + s("yy") + s("zz") + 2 * (s("xy") + s("xz") + s("yz") - s("0x") - s("0y") - s("0z")) - t / 3
    Q = np.sqrt(m.px ** 2 + m.py ** 2 + m.k ** 2 - m.w ** 2)
    return 2 * math.pi * (P or m.P) / (3 * m.w * (m.wt * x * np.exp(-Q * D) / (2 * Q)).sum())


def lines(b, a):
    """energy of the lines for each unit of street, one sheet: inside, outside (units of the half push)"""
    xg, wg = leggauss(60)
    t = (xg + 1) / 2
    out = (wg / 2 * (np.sqrt(1 + b * b * t * t) - 1) / t ** 2).sum()
    return (math.sqrt(1 + b * b) - 1) * math.pi * a * a, out * math.pi * a * a * (0 if MUT.get("R7") else 1)


def bill(a, b, **kw):
    m = street(a, b, **kw)
    F = waves(m, stress(m))
    raw, L = length(m, F), length(m, heavy(m, F))
    i, o = lines(b, a)
    return m, raw, L, i * L * PER, o * L * PER


# ---------------------------------------------------------------- the checks
def r1():
    b, h = 0.29, 1e-5
    L = lambda e, m, d: 1 - math.sqrt(1 - e * e + (b + m) ** 2 + d * d)          # noqa: E731
    dd = lambda f: (f(h) - 2 * f(0) + f(-h)) / h ** 2                            # noqa: E731
    eps, along, over = dd(lambda x: L(x, 0, 0)), -dd(lambda x: L(0, x, 0)), -dd(lambda x: L(0, 0, x))
    u = 1 + b * b
    LS, LSS = u ** -0.5, u ** -1.5 * (-1 if MUT.get("R1") else 1)
    return "eps %.5f, 1/mu across %.5f, along %.5f = L_S - b^2 L_SS; pace of light 1/%.5f" % (
        eps, over, along, math.sqrt(eps / along)), abs(eps - LS) < 1e-5 and abs(over - LS) < 1e-5 and abs(
        along - (LS - b * b * LSS)) < 1e-5 and abs(math.sqrt(eps / along) - math.sqrt(u)) < 1e-4


def r2():
    n2, a, w = 2.25, 2.0, 0.8

    def f(k):
        x, y = a * math.sqrt(n2 * w * w - k * k), a * math.sqrt(k * k - w * w)
        J = (jv(0, x) - jv(2, x)) / 2 / (x * jv(1, x))
        K = -(kv(0, y) + kv(2, y)) / 2 / (y * kv(1, y))
        return (J + K) * (n2 * J + K) - (k / w) ** 2 * (x ** -2 + y ** -2) ** 2
    exact = brentq(f, 0.85, 0.95)
    e2 = 2.2 if MUT.get("R2") else n2
    inv = lambda R: np.where(R < a, 1 / e2, 1.0)                                 # noqa: E731
    one = lambda R: (1 + 0 * R, 0 * R, (inv(R), 0 * R, inv(R), inv(R)))          # noqa: E731
    k = Vec(dipole(0, a), edges(a, 0.3), med=one, p=8).solve(w, k=0.9).k
    return "a fibre's first mode: k %.12f, closed form %.12f" % (k, exact), abs(k - exact) < 1e-10


def shares(m, a):
    I = m.R < a
    et = sum(x * x for x in m.e)
    al = m.e[0] * np.where(I, 1, np.cos(2 * m.T)) + m.e[1] * np.where(I, 0, np.sin(2 * m.T))
    return (m.flow * m.W)[I].sum() / m.P, [(x * x * m.W).sum() / (et * m.W).sum() for x in m.e + [al]]


def r3():
    bg = dipole(B0, A0, back=not MUT.get("R3"))
    m = Vec(bg, edges(A0, 0.12), mmax=8, p=7, nth=12).solve(W0)
    q0, c0, _ = plain(A0, B0, W0)
    core, e = shares(m, A0)
    q = math.sqrt(m.k ** 2 - W0 ** 2)
    return ("n_eff %.5f (one number, no return: %.5f); dies off by %.4f (%.4f) an r_h; in the core %.3f (%.3f); "
            "electric side across, along x, along the way %.4f, %.4f, %.4f" % (
                m.n, math.sqrt(1 + (q0 / W0) ** 2), q, q0, core, c0, e[1], e[0], e[2])), (
        abs(m.n - 1.011766) < 2e-6 and abs(core - 0.5091) < 5e-4 and e[1] > 0.98)


def r4():
    out = {}
    bg = dipole(B0, A0)
    if MUT.get("R4"):                                                            # lines outside without their turn
        bg = lambda r, t: (dipole(B0, A0)(r, t)[0], 0 * r, 1 + dipole(B0, A0)(r, t)[0] ** 2, 0 * r)  # noqa: E731
    for par in ("ee", "oo", "eo", "oe"):
        m = Vec(bg, edges(A0, 0.02), pary=par)
        out[par] = m.held(W0, 3)
        if par == "oo" and out[par]:
            m.solve(W0, k=W0 * 1.0002)
            o = m.n - 1, shares(m, A0)[0], 1 / math.sqrt(m.k ** 2 - W0 ** 2)
    if not out["oo"]:
        return "the other swing isn't held", False
    return "held: main swing %d, other swing %d, odd ones %d and %d; the other: n - 1 = %.2e, %.3f in the core, %.0f " \
           "r_h wide" % (out["ee"], out["oo"], out["eo"], out["oe"], *o), (
               out == {"ee": 1, "oo": 1, "eo": 0, "oe": 0} and abs(o[0] - 1.943e-4) < 1e-6)


def r5():
    out = []
    for b in (B0, 0.1):
        a, w = A0 * B0 / b, W0                                                   # the same hold, weaker lines
        m = street(a, b, mmax=6, p=7, nth=12)
        F = waves(m, stress(m), P=6 / a, npp=12, nph=6)
        P, fx, fy, fz = push(m, F)
        i = int(np.searchsorted(m.r, a))
        rim = lambda q: q.reshape(-1, m.nth)[i - 1:i + 1].mean(0)                # noqa: E731
        t = m.T[:m.nth]
        K = 2 * b / math.sqrt(1 + b * b) * np.sin(t) * 2 * np.pi * a / m.nth
        X, Y = np.outer(m.px, a * np.cos(t)), np.outer(m.py, a * np.sin(t))
        gy = -1j * (np.cos(X) * np.sin(Y)) @ (K * rim(m.be[0]))
        gp = 1j * (np.cos(X) * np.cos(Y)) @ (K * rim(m.e[2]))
        big = lambda x: abs(x).max()                                             # noqa: E731
        out.append((big(fz) / big(fy), big(fy - gy) / big(fy), big(P - gp) / big(P)))
    return ("push along the way %.0e of that across; the push and the power are J x beta and J.e to %.3f, %.3f at "
            "b = 0.29 and %.4f, %.4f at 0.1" % (max(out[0][0], out[1][0]), *out[0][1:], *out[1][1:])), (
        max(out[0][0], out[1][0]) < 1e-4 and max(out[0][1:]) < 0.07 and max(out[1][1:]) < 0.012)


def one_number(a, b, w, D):
    """the record's own sum, written again: light one number, stress in the core only"""
    q, _c, U = plain(a, b, w)
    x, wx = leggauss(200)
    r, wr = (x + 1) / 2 * a, wx * a / 2
    p, wp = (x + 1) / 2 * 6, wx * 3
    S = 2 * np.pi * b * (j0(np.outer(p, r)) @ (wr * r * j0(U * r / a))) / j0(U)
    Q, u = np.sqrt(p * p + q * q), 1 + b * b
    y = q * a
    N = np.pi * a * a * ((j1(U) / j0(U)) ** 2 + (k1e(y) / k0e(y)) ** 2)
    tie = (wp * p * S * S * np.exp(-Q * D) / (2 * Q)).sum() / (2 * np.pi)
    return math.pi * N / (2 * math.sqrt(w * w + q * q) * (u * u + u + 1) / u ** 1.5 * tie)


def r6():
    L0 = one_number(A0, B0, W0, GAP)
    m, raw, L, i, o = bill(A0, B0)
    if MUT.get("R6"):
        L *= 0.5
    s = 40.0                                                                     # weak and wide: the record's sum
    v = Vec(dipole(B0 * 4 / s, A0 * s / 4, back=False), edges(A0 * s / 4, 0.0135)).solve(W0)
    lim = length(v, waves(v, stress(v), P=0.6)) / one_number(A0 * s / 4, B0 * 4 / s, W0, GAP)
    wt = lines(B0, A0)[0] * L0 * PER
    return ("record's sum again %.2f l, %.1f E; true mode, whole stress %.2f l, %.1f + %.1f E (%.2f l without the "
            "wires' own); weak wide limit over the record's %.4f" % (L0, wt, L, i, o, raw, lim)), (
        abs(L0 - 23.004) < 0.01 and abs(L - 23.81) < 0.05 and abs(i + o - 31.4) < 0.2 and abs(lim - 1) < 0.01)


def r7():
    m, raw, L, i, o = bill(ABEST, BBEST)
    near = [sum(bill(ABEST * x, BBEST * y)[3:]) for x, y in ((0.87, 1), (1.15, 1), (1, 0.87), (1, 1.15))]
    core, e = shares(m, ABEST)
    return ("a %.2f, b %.3f: %.1f l, %.1f inside + %.1f outside = %.1f E (15 in 100 aside: %s); n_eff %.5f, core %.2f, "
            "along the lines %.2f" % (ABEST, BBEST, L, i, o, i + o, ", ".join("%.1f" % x for x in near), m.n, core,
                                      e[3])), 30.2 < i + o < 30.9 and min(near) > i + o


def beam(m, g):
    """free light with e_x = 0 and e_y = g(r) on the face: its magnetic side from the waves it is made of"""
    xg, wg = leggauss(250)
    p, wp = (xg + 1) / 2, wg / 2 * (xg + 1) / 2
    W = m.W.reshape(-1, m.nth).sum(1)
    J0, J2, kz = j0(np.outer(m.r, p)), jv(2, np.outer(m.r, p)), np.sqrt(m.w ** 2 - p * p)
    A = wp * ((W * g) @ J0) / (2 * np.pi)
    c, d = J0 @ (A * (p * p / 2 / kz + kz)) / m.w, J2 @ (A * p * p / 2 / kz) / m.w
    f = lambda q: np.repeat(q, m.nth)                                            # noqa: E731
    return f(J0 @ A), -f(c) - f(d) * np.cos(2 * m.T), -f(d) * np.sin(2 * m.T)


def taken(m, g):
    ey, hx, hy = beam(m, g)
    P = -(ey * hx * m.W).sum() / 2
    x = -(ey * m.h[0] * m.W).sum() / 2
    y = ((m.e[0] * hy - m.e[1] * hx) * m.W).sum() / 2
    return (2 * x * y / (x + y)) ** 2 / (P * m.P) * (1.05 if MUT.get("R8") else 1)  # what is thrown back is left out


def r8():
    out = []
    for a, b in ((A0, B0), (ABEST, BBEST), (A0, 0.40)):
        m = street(a, b, p=7)
        o = minimize_scalar(lambda s: -taken(m, np.exp(-(m.r / s) ** 2)), bounds=(3, 30), method="bounded")
        e, h = m.e[1].reshape(-1, m.nth).mean(1), -m.h[0].reshape(-1, m.nth).mean(1)
        out.append((o.x, -o.fun, max(taken(m, g) for g in (e, h, np.sqrt(abs(e * h))))))
    t = "; ".join("bell-shaped %.1f r_h: %.4f, best round shape %.4f" % x for x in out)
    return t + "; in and out at best %.4f" % (out[0][2] ** 2), (
        all(x[1] < x[2] < 1 for x in out) and abs(out[0][1] - 0.981) < 2e-3)


def shorted(a, b, h0, mmax=8, p=7, far=60.0):
    """light with no electric side along the lines: e = psi (z x line) + i e_z z. How long a core-wide bundle lasts"""
    n = max(2, int(round(a / h0)))
    ed, d = list(np.linspace(0, a, n + 1)), a / n * 0.7
    while ed[-1] < far:
        ed.append(ed[-1] + d)
        d = min(d * 1.25, 6.0)
    s = Grid(ed, ("ee", "eo"), mmax, p, mmax + 5)
    i, c2, s2 = s.R < a, np.cos(2 * s.T), np.sin(2 * s.T)
    S = np.where(i, 1.0, (a / s.R) ** 2)
    lx, ly, dv = np.where(i, 1, c2), np.where(i, 0, s2), np.where(i, 0, 2 / s.R * np.cos(s.T))
    if MUT.get("R9"):                                                            # lines that never turn
        lx, ly, dv = 1 + 0 * s.R, 0 * s.R, 0 * s.R
    u = 1 + (b * S) ** 2
    z = [(s.own == c) * 1.0 for c in (0, 1)]
    psi, ez, lx, ly = s.V * z[0], s.V * z[1], lx[:, None], ly[:, None]
    bend = (lx * s.X + ly * s.Y) * z[0] + dv[:, None] * psi
    al0, al1 = (lx * s.Y - ly * s.X) * z[1], -psi                                # curl along the lines, and across them
    ac0 = -(ly * s.Y + lx * s.X) * z[1]
    k = math.sqrt(W0 ** 2 + plain(a, b, W0)[0] ** 2) if a * b * W0 < 2.4 else math.sqrt(
        W0 ** 2 * (1 + b * b) - (2.405 / (a + 1 / (b * W0))) ** 2)
    A = s.q(al0 + k * al1, u ** -1.5, al0 + k * al1) + s.q(ac0, u ** -0.5, ac0) + s.q(bend, u ** -0.5, bend)
    v, U = la.eigh(A, s.q(psi, u ** -0.5, psi) + s.q(ez, u ** -0.5, ez))
    f = np.sqrt(np.maximum(v, 0))
    c = (U.T @ (psi.T @ (s.W * np.where(i, j0(2.404825 * s.R / a), 0)))) ** 2 * (f > 0.3)
    t = np.linspace(0, 60, 241)
    left = abs(np.exp(-1j * np.outer(t, f)) @ (c / c.sum())) ** 2
    j = int(np.argmax(left < 1 / math.e))
    return t[j] if left.min() < 1 / math.e else -60 / math.log(left[-1])


def r9():
    t = [shorted(A0, B0, 2.0), shorted(A0, B0, 1.4, 10), shorted(10.0, B0, 2.5), shorted(20.0, B0, 4.0)]
    m = street(A0, B0)
    along = shares(m, A0)[1][3]
    return ("the mode of R3 has %.2f of its electric side along the lines; with that shorted, light lasts %.0f clocks "
            "(finer grid %.0f); radius 10: %.0f, 20: %.0f" % (along, *t)), (
        10 < t[0] < 25 and abs(t[1] / t[0] - 1) < 0.1 and 60 < t[2] < 130 and 500 < t[3] < 1000)


def ring(b, a1, a2):
    ed, d = [0, a1, (a1 + a2) / 2, a2], (a2 - a1) / 2
    while ed[-1] < a2 + 120:
        ed.append(ed[-1] + d)
        d *= 1.5
    m = Vec(coax(b, a1, a2), ed, pary="eo", mmax=1, p=8, nth=6).solve(W0)
    L = length(m, heavy(m, waves(m, stress(m), turn="ee", npp=40, nph=6)))
    return m, L, ((np.sqrt(m.u) - 1) * m.W).sum() * L * PER


def r10():
    m, L, E = ring(*RING)
    if MUT.get("R10"):
        E = ring(RING[0], RING[1], 1.3 * RING[2])[2]
    near = [ring(*[x * (f if i == j else 1) for i, x in enumerate(RING)])[2] for j in range(3) for f in (0.9, 1.1)]
    ro, ri = m.e[0] * np.cos(m.T) + m.e[1] * np.sin(m.T), -m.e[0] * np.sin(m.T) + m.e[1] * np.cos(m.T)
    al = (ri ** 2 * m.W).sum() / (ro ** 2 * m.W).sum()
    g = lambda s: m.R * np.exp(-(m.R / s) ** 2)                                  # noqa: E731
    o = minimize_scalar(lambda s: -(ro * g(s) * m.W).sum() ** 2 / ((ro ** 2 * m.W).sum() * (g(s) ** 2 * m.W).sum()),
                        bounds=(4, 40), method="bounded")
    return ("walls at %.1f and %.1f, b %.2f falling as 1/r: %.1f l, lines %.0f E (10 in 100 aside: %s), n_eff %.4f; "
            "along the lines %.0e; a bundle swung outward puts in %.3f" % (
                RING[1], RING[2], RING[0], L, E, ", ".join("%.1f" % x for x in near), m.n, al, -o.fun)), (
        min(near) > E and 78 < E < 84 and al < 1e-20 and L > 0)


def r11():
    b, a = BBEST, 1.0
    r = np.geomspace(1, 3e3, 6001)
    t = (np.arange(720) + 0.5) * np.pi / 360
    B = b / r ** 2
    u = 1 + B * B
    rad = lambda f: np.trapezoid(f * r * r, np.log(r)) * 2 * np.pi               # noqa: E731
    u0, A = 1 + b * b, np.pi
    en = [(math.sqrt(u0) - 1) * A, rad(np.sqrt(u) - 1)]
    tz = [(1 - 1 / math.sqrt(u0)) * A, rad(1 - 1 / np.sqrt(u))]
    if MUT.get("R11"):
        tz[1] = 0.0
    # pushes on the rim: stress outside less inside, along r and round
    H = 1 / math.sqrt(u0)
    s = lambda Br, Bt: (-H * Br * Br + H * b * b + 1 - math.sqrt(u0), -H * Br * Bt)  # noqa: E731
    i, o = s(b * np.cos(t), -b * np.sin(t)), s(b * np.cos(t), b * np.sin(t))
    out, rnd = -(o[0] - i[0]), -(o[1] - i[1])
    xx = (-rnd * np.sin(t) * np.cos(t)).mean() * 2 * np.pi * a * a
    yy = (rnd * np.cos(t) * np.sin(t)).mean() * 2 * np.pi * a * a
    f = np.linspace(0, 1.2, 400)                                                 # lines laid along the way as well
    cost = []
    for z in f:
        U = 1 + b * b + z * z
        rho, tzz = math.sqrt(U) - 1, b * b / math.sqrt(U) + 1 - math.sqrt(U)
        cost.append(rho + max(tzz, 0))
    return ("outside/inside %.4f; rim: outward %.0e, round it %.4f = b^2/sqrt(u); the lines' own push, summed, over "
            "their weight: x %.3f, y %.3f; end push over the lines' weight %.4f; best with lines along the way %.3f" % (
                en[1] / en[0], abs(out).max(), abs(rnd).max(), xx / sum(en), yy / sum(en), sum(tz) / sum(en),
                min(cost) / cost[0])), (
        abs(out).max() < 1e-12 and abs(abs(rnd).max() - b * b * H) < 1e-4 and abs(sum(tz) / sum(en) - 0.98) < 0.012
        and 0.95 < min(cost) / cost[0] < 1 and abs(xx + yy) < 1e-9)


def shaken(a, b, N):
    """a rim N times as heavy as the lines, free to move: it answers the light's push as loose weight"""
    def extra(s):
        i = int(np.searchsorted(s.r, a)) * s.nth
        mid = lambda M: (M[i - s.nth:i] + M[i:i + s.nth]) / 2                    # noqa: E731
        c0, c1 = [mid(x) for x in s.C0[:2]], [mid(x) for x in s.C1]
        K = 2 * b / math.sqrt(1 + b * b) * np.sin(s.T[:s.nth])
        g = 2 * np.pi * a / s.nth * K * K / (N * sum(lines(b, a)) / (2 * np.pi * a) * W0 ** 2)
        f = lambda x, y: x.T @ (g[:, None] * y)                                  # noqa: E731
        return (sum(f(x, x) for x in c0), sum(f(x, y) + f(y, x) for x, y in zip(c0, c1)), sum(f(x, x) for x in c1))
    m = Vec(dipole(b, a), edges(a, 0.05), nth=10, extra=extra).solve(W0, k=W0 * 1.002)
    L = length(m, heavy(m, waves(m, stress(m), npp=60)), P=m.Phf)
    t = sum(lines(b, a)) * L * PER
    return m.n - 1, shares(m, a)[0], L, (1 + N) * t


def r12():
    one = 100 if MUT.get("R12") else 1
    v = shaken(A0, B0, one), shaken(A0, B0, 10), shaken(7.72, 0.229, 1)
    return ("rim as heavy as the lines: n - 1 = %.5f, core %.2f, %.0f l, all told %.0f E; ten times: %.5f, %.2f, "
            "%.0f l, %.0f E; street chosen anew (7.7, 0.23): %.5f, %.2f, %.0f l, %.0f E" % (v[0] + v[1] + v[2])), (
        v[0][0] < 0.0015 and 0.007 < v[1][0] < 0.0095 and 45 < v[2][3] < 53)


def r13():
    out = []
    _m, _r, L, i, o = bill(ABEST, BBEST)
    for l, rh in zip(ELL, RH):
        sig = 3 * C ** 4 / (8 * math.pi * G * l * l)                             # half push, J/m^3
        T = BBEST * math.sqrt(sig * MU0)
        E = 3 * math.pi * C ** 4 * rh ** 2 / (8 * G * l)
        end = 0.98 * (i + o) * E / (L * l)
        w = W0 * 1.973269804e-16 / rh                                            # GeV
        plasma = 2 / 137.036 / math.pi * T / 4.414e9 * 0.51099895e-3 ** 2 / w ** 2
        if MUT.get("R13"):
            plasma *= 1e-6
        out.append((T, math.sqrt(T / 2.7e20), math.sqrt(plasma), L * l / rh, L * l, 2 * ABEST * rh, end,
                    BBEST ** 2 * sig / math.sqrt(1 + BBEST ** 2), w))
    return "; ".join("%.1e T, over 2.7e20 T out to %.0f a, shorted out to %.0f a, %.1e clocks, %.1e m long, "
                     "%.1e m across, ends pushed by %.0e N, rim by %.0e Pa, light %.1f GeV" % x for x in out), (
        all(x[1] > 15 and x[2] > 50 for x in out))


CHECKS = [("R%d" % i, f) for i, f in enumerate((r1, r2, r3, r4, r5, r6, r7, r8, r9, r10, r11, r12, r13), 1)]


def main(argv):
    if argv[:1] == ["--mutants"]:
        caught = 0
        for n, f in CHECKS:
            MUT.clear()
            MUT[n] = True
            try:
                ok = f()[1]
            except Exception:                                                    # a mutant may break the sum outright
                ok = False
            caught += not ok
            print("%-4s %s" % (n, "NOT CAUGHT" if ok else "caught"), flush=True)
        MUT.clear()
        print("mutants caught %d of %d" % (caught, len(CHECKS)))
        return int(caught != len(CHECKS))
    good, t0 = 0, time.time()
    for n, f in CHECKS:
        t, ok = f()
        good += bool(ok)
        print("%-4s %-4s %s" % ("ok" if ok else "FAIL", n, t), flush=True)
    print("%d of %d, %.0f s" % (good, len(CHECKS), time.time() - t0))
    return int(good != len(CHECKS))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
