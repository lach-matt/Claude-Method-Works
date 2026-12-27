#!/usr/bin/env python3
"""check_width_781.py -- second reading of WIDTH-781.md (item 781).  The page: CHECK-WIDTH-781.md.  Own code; nothing
of the read page or the record is imported (K13 alone looks the rows up).

Units: the throat's radius a = 1, half a push = 1, c = 1; a clock = a/c; lines F = b a^2 (676), W = sqrt(r^4 + F^2).
A pull counts in half pushes x a^2.  Rings: (where, how far spread), in throats.  Pairs: smallest and largest l.
  exact:    K1's law of balance, K7's law for long waves, K10's force of a bundle of poles, K12's law for the gap.
  computed: K1 to K8, K10 to K12 (thin round sheets, flat bulk between, no weight; K2 also with lobes).
  estimate: K4 to K6 and K11 wherever lines snap; K9.
  read:     the record's radii, l, 1.4e9 or 5.4e7 lines, the README's colour 1.03, and SN, what holds a line against
            snapping (magnetic_weight.py's own numbers for half a push, as ONEWAY-775's script stores them).
  assumed:  the pull keeps its place and strength; poles are made at rest on the sheet and run off at light's speed;
            a tube thinner than 0.1 is shut.
How it moves: lab time, marks that ride square to the sheet.  With e the rest load of a mark, e^2 (1 - v^2) = W^2 x'^2:
(e v)_t = (W^2 x'/e)' - 2 r^3 x'^2/e (outward) - F F' x'/e, and light runs W/e marks a clock.  Not the record's marks.
Run: python3 check_width_781.py [--selftest | --mutants]        (each under a minute; numpy, scipy)
"""
import contextlib
import glob
import html
import io
import math
import os
import re
import sys
import time
import warnings

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
import scipy.sparse as sp
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
from scipy.sparse.linalg import eigsh
from scipy.special import erf, spherical_jn, spherical_yn

np.seterr(all="ignore"); warnings.filterwarnings("ignore")
PI, AL, KH, KP = math.pi, 1 / 137.036, 1.3110287771461, 1.8540746773013719
NL, RAD, G17, G32, G12 = (1.4e9, 5.4e7), (8.5e-18, 2.1e-16), (1.7, .5), (3.16, .843), (1.2, .36)
SB = np.log([1, 1.1, 1.25, 1.5, 1.75, 2, 2.5, 3, 4, 5, 7, 10])
SN = np.log([135.18, 118.4, 99.04, 76.63, 61.52, 51, 37.32, 29.06, 19.73, 14.74, 9.59, 6.2])
GX, GQ = np.polynomial.legendre.leggauss(12)


def bill(b): return 8 * PI * KH / 3 * (1 + 3 * b * b)
def bell(r, g): return np.exp(-((r - g[0]) / g[1]) ** 2 / 2) / g[1] / math.sqrt(2 * PI)


def share(r, g, r0=1.0):
    k = g[1] * math.sqrt(2); return (erf((r - g[0]) / k) - math.erf((r0 - g[0]) / k)) / 2


def total(f, U, n=400):
    """plain sum over u from 0 to U, r = 1 + u^2"""
    e = np.linspace(0, 1, n + 1) ** 2 * U; m, h = (e[1:] + e[:-1]) / 2, (e[1:] - e[:-1]) / 2
    return float((f((m[:, None] + h[:, None] * GX).ravel()) * (h[:, None] * GQ).ravel()).sum())


def rest(b, P=0.0, g=G17):
    """how far apart the planes rest, for a neck of throat 1 under a ring of pull P"""
    c = lambda r: math.sqrt(1 + b * b) + P * share(r, g)

    def f(u):
        r = 1 + u * u; d = r**4 + b * b - c(r) ** 2
        return np.where(d > 0, c(r) / np.sqrt(np.maximum(d, 1e-300)), 1e9) * 2 * u
    return 2 * (total(f, 60.0) + c(3601.0) / 3601)


def ring_for(b, D, g=G17):
    if D <= rest(b) + 1e-9:
        return 0.0
    u = np.linspace(1e-3, 3, 3000); r = 1 + u * u
    room = lambda P: np.min((np.sqrt(r**4 + b * b) - math.sqrt(1 + b * b) - P * share(r, g)) / (r - 1))
    return brentq(lambda P: rest(b, P, g) - D, 0, brentq(room, 0, 60) * (1 - 1e-9), xtol=1e-10)


def pull(b, D, t=1.0, g=G17): return 4 * PI * ring_for(b, D / t, g) * share(1e9, g) * t * t


def sheet(b, P, g, S):
    """one plane from the throat out, by its own balance: r, z and its slant along the way"""
    def f(_, y):
        W = math.sqrt(y[0] ** 4 + b * b)
        return [math.cos(y[2]), math.sin(y[2]), (P * float(bell(y[0], g)) - 2 * y[0] ** 3 / W * math.sin(y[2])) / W]
    return solve_ivp(f, (0, S), [1, 0, PI / 2], rtol=1e-10, atol=1e-12, max_step=.2, dense_output=True).sol


def k1(mut=False):
    g = G17 if not mut else G12
    v = [pull(1.25, D, t, g) for D, t in ((5.3, 1), (5.7, 1), (8.4, 1), (8.4, 1.2), (8.4, 1.5), (12, 1), (12, 1.5))]
    w = [pull(1.25, D, 1, G32) for D in (5.3, 5.7, 8.4)]
    ok = all(abs(a - x) < .55 for a, x in zip(v, (8.3, 11, 26, 27, 23, 36, 54))) and abs(w[0] / v[0] - 2.3) < .1
    return ok, ("the curve is right. Ring at 1.7: 5.3, 5.7, 8.4 ask %.1f, %.1f, %.1f; at 8.4 throats of 1.2, 1.5: "
                "%.1f, %.1f; at 12, 1 and 1.5: %.0f, %.0f. Ring at 3.16: %.1f, %.1f, %.1f" % (*v, *w))


# ------------------------------------------------------------------------------------------------ small shakes
def parts(b, P, g, l, r, z, p):
    """the second change of sheet + lines + ring, for a shift u square to the sheet and lines beta; over 4 pi"""
    W, S, C, L = np.sqrt(r**4 + b * b), np.sin(p), np.cos(p), l * (l + 1.0)
    d = (r - g[0]) / g[1] ** 2; q = P * bell(r, g); q1, q2 = -q * d, q * (d * d - 1 / g[1] ** 2)
    k = (q - 2 * r**3 / W * S) / W
    V = (6 * r * r * S * S + L * r * r + 4 * r**3 * S * k) / 2 / W - 2 * r**6 * S * S / W**3
    V = V + q2 / 2 * z * S * S * C - q1 * S * C * C + q1 * z * S * C * k - q * C * C * k
    return W, V, S * (q1 * z * S - q * C), b * (k / W - 2 * r**3 * S / W**3), r * r / 2 / max(L, 1) / W, r**4 / 2 / W**3


def lowest(b, P, g, l, h=.03):
    """lowest rate^2 of l lobes, both planes in one sum"""
    s = np.r_[np.arange(0, 8, h), 8 + np.cumsum(np.geomspace(h, 1.0, 90))]
    r, z, p = sheet(b, P, g, s[-1])((s[1:] + s[:-1]) / 2); H = np.r_[np.diff(s)[::-1], np.diff(s)]
    W, V, X, Y, B1, B0 = parts(b, P, g, l, r, z, p); f = lambda a, sg=1: sp.diags(np.r_[sg * a[::-1], a] * H)
    N = len(H) + 1; I = np.r_[np.arange(N - 1), np.arange(N - 1)]; J = np.r_[np.arange(N - 1), np.arange(1, N)]
    G = sp.csr_matrix((np.r_[-1 / H, 1 / H], (I, J)), (N - 1, N)); M = sp.csr_matrix((np.full(2 * N - 2, .5), (I, J)))
    K = G.T @ f(W / 2) @ G + M.T @ f(V) @ M + (G.T @ f(X / 2, -1) @ M + M.T @ f(X / 2, -1) @ G)
    m, keep = M.T @ f(W / 2) @ M, np.arange(1, N - 1)
    if l:
        c = M.T @ f(Y / 2) @ M; K = sp.bmat([[K, c], [c.T, G.T @ f(B1) @ G + M.T @ f(B0) @ M]])
        m = sp.bmat([[m, None], [None, M.T @ f(B1) @ M]]); keep = np.r_[keep, N + keep]
    K, m = (A.tocsr()[keep][:, keep].tocsc() for A in (K, m))
    return float(eigsh(K, k=1, M=m, sigma=-2.5, return_eigenvectors=False)[0])


def brute(mut=False):
    """the same second change from the full energy of a sheet that is really dented, l = 2: no expansion"""
    b, P, g, l = 1.25, .96, G17, 2; h = .01; s = np.arange(.3, 3.3, h) + h / 2; Y = sheet(b, P, g, 4.0); r, z, p = Y(s)
    w = PI / 3; u, up = np.sin(w * (s - .3)) ** 2, w * np.sin(2 * w * (s - .3)); a, ap = .7 * u * s, .7 * (up * s + u)
    W = np.sqrt(r**4 + b * b); k = (P * bell(r, g) - 2 * r**3 / W * np.sin(p)) / W; S, C = np.sin(p), np.cos(p)
    x, q = np.polynomial.legendre.leggauss(24); P2, dP = (3 * x * x - 1) / 2, -3 * x * np.sqrt(1 - x * x)

    def en(e):
        o = lambda y: y[:, None]; R, Z = o(r) - e * o(u * S) * P2, o(z) + e * o(u * C) * P2
        Rs, Zs = o(C) - e * o(up * S + u * C * k) * P2, o(S) + e * o(up * C - u * S * k) * P2
        Rt, Zt = -e * o(u * S) * dP, e * o(u * C) * dP; Bs, Bt = b - e * o(a) * P2, -e * o(ap) / 6 * dP
        ss, st, tt = Rs**2 + Zs**2, Rs * Rt + Zs * Zt, R**2 + Rt**2 + Zt**2
        D = R**2 * (ss * tt - st**2) + ss * Bs**2 + 2 * st * Bs * Bt + tt * Bt**2
        return ((np.sqrt(D) + P * bell(R, g) * Z * Rs) * q / 2).sum() * h
    e = 2e-3; full = (en(e) + en(-e) - 2 * en(0.0)) / 2 / e / e * 5
    W, V, X, Yy, B1, B0 = parts(b, P, g, l, r, z, p); V = V if not mut else V + u * .02
    return full, ((W / 2 * up**2 + V * u * u + X * u * up + Yy * u * a + B1 * ap**2 + B0 * a * a) * h).sum()


def k2(mut=False):
    f, q = brute(mut); bare = 1 / math.sqrt(-lowest(1e-9, 0, G17, 0)); low = []
    for D, g in ((5.3, G17), (5.7, G17), (5.7, G32), (5.3, G12)):
        P = ring_for(1.25, D, g); low.append(min(lowest(1.25, P, g, l) for l in range(6 if g == G17 else 3)))
    thin = [lowest(1.25, ring_for(1.25, 5.7, (1.7, 1.7 * x)), (1.7, 1.7 * x), 1) for x in (.2, .25)]
    ok = abs(f / q - 1) < 2e-3 and abs(bare - .875) < .004 and min(low) > 1e-3 and thin[0] < -.01 < 1e-3 < thin[1]
    return ok, ("steady under the weak pulls, both planes at once, 0 to 5 lobes: lowest %.4f, %.4f (ring 1.7, 5.3 and "
                "5.7), %.4f (3.16, 5.7), %.4f (1.2, 5.3). The sum behind it against a really dented sheet: %.5f, "
                "%.5f. Bare neck off in %.3f. A ring spread by 0.20 of its distance slides (%.3f), by 0.25 not" % (
                    *low, f, q, bare, thin[0]))


# ------------------------------------------------------------------------------------------------ waves, all the way
def horn(l, x):
    return (spherical_jn(l, x, d) + 1j * spherical_yn(l, x, d) for d in (False, True))


def first(b, w, l, kind, P=0.0, g=G17):
    """share that gets over: one number, or light whose electric side has the lobe along the lines"""
    L, R = l * (l + 1), max(45.0, (45 + 3 * l) / w); Y = sheet(b, P, g, R)
    p = (lambda r: r * r) if kind == "num" else (lambda r: math.sqrt(r**4 + b * b) / r**2)
    v = (lambda r: L) if kind == "num" else (lambda r: L / math.sqrt(r**4 + b * b))

    def f(s, y):
        r = Y(abs(s))[0]; return [y[1] / p(r), (v(r) - w * w * p(r)) * y[0]]
    r = Y(R)[0]; h, d = horn(l, w * r)
    A = (h, w * d * p(r)) if kind == "num" else (w * r * h, w * (h + w * r * d) * p(r))
    y = solve_ivp(f, (R, -R), np.array(A, complex), rtol=1e-8, atol=1e-11, method="DOP853").y[:, -1]
    return 1 / abs(np.linalg.solve([[np.conj(A[0]), A[0]], [-np.conj(A[1]), -A[1]]], y)[0]) ** 2


def second(b, w, l=1, P=0.0, g=G17, mut=False):
    """light of the other swing, tied to the plane's shakes: over as light, over as shakes, back, back"""
    R = max(45.0, (45 + 3 * l) / w); Y = sheet(b, P, g, R)

    def f(s, y):
        r, z, ps = Y(abs(s)); W, V, X, B, m, B0 = parts(b, P, g, l, r, z, ps); X = X if s >= 0 else -X
        u, pu, a, pa = y.reshape(4, 2); du = (pu - X * u) / W; B = B if not mut else B / 2
        dp = 2 * (B0 - w * w * m) * a + B * u
        return np.array([du, X * du + (2 * V - w * w * W) * u + B * a, pa / 2 / m, dp]).ravel()
    r, z, ps = Y(R); W, *_, m, _ = parts(b, P, g, l, r, z, ps); h, d = horn(l, w * r); n = math.sqrt(2 * m * w)
    A = [(h * math.sqrt(w), w**1.5 * d * W), (w * r * h / n, w * (h + w * r * d) / n * 2 * m)]
    Q, M = np.zeros((4, 2), complex), np.zeros((4, 4), complex)
    for i in (0, 1):
        Q[2 * i, i], Q[2 * i + 1, i] = A[i]; M[2 * i, i], M[2 * i + 1, i] = np.conj(A[i][0]), -np.conj(A[i][1])
        M[2 * i, 2 + i], M[2 * i + 1, 2 + i] = A[i][0], -A[i][1]
    y = solve_ivp(f, (R, -R), Q.ravel(), rtol=1e-8, atol=1e-12, method="DOP853", max_step=2.5 if P else np.inf).y[:, -1]
    s = np.linalg.solve(M, y.reshape(4, 2)); T = np.linalg.inv(s[:2]); B = s[2:] @ T
    return [float(abs(q) ** 2) for q in (T[1, 1], T[0, 1], B[1, 1], B[0, 1])]


def k3(mut=False):
    rows = []
    for D in (None, 5.3, 5.7, 8.4):
        P = ring_for(1.25, D) if D else 0.0; w = 1.03 if not mut else .7; q = second(1.25, w, 1, P)
        rows.append((first(1.25, w, 0, "num", P), first(1.25, w, 1, "light", P), q[0], q[1], sum(q)))
    ok = abs(rows[0][0] - .83) < .01 and abs(rows[0][1] - .99) < .01 and abs(rows[0][2] - .26) < .01
    ok = ok and rows[1][0] > .9 and rows[2][1] > .99 and all(abs(r[4] - 1) < 1e-4 for r in rows)
    return ok, "the README at its own size, in 100 (one number; light's first swing; second as light, as shakes): " + \
        "; ".join("%s %.0f, %.1f, %.0f, %.0f" % (n, *(100 * v for v in r[:4])) for n, r in zip(
            ("no pull", "5.3", "5.7", "8.4"), rows)) + ". Colours are kept: the sheet is still"


# ------------------------------------------------------------------------------------------------ motion
def hold(b, k=1.0):
    b = np.maximum(b, 1); return k * np.exp(np.interp(np.log(b), SB, SN)) * np.minimum(1, 10 / b)


class Run:
    def __init__(o, b, P=0.0, g=G17, T=9.0, n=NL[0], k=1.0, at=None, stop=.1, h=.05, keep=True, pulls=False):
        S = T * .8 + 7; o.s = s = np.arange(-S, S + h / 2, h); N = len(s); o.m = N // 2; dt = .4 * h; o.dt = dt
        q = sheet(b, P, g, S + 1)(abs(s)) if at is None else at(abs(s)); X = np.array([q[0], np.sign(s) * q[1]])
        F = np.full(N, b); d = np.gradient(X, h, axis=1)
        e = np.sqrt((X[0] ** 4 + F * F) * ((d**2).sum(0) if at is not None else 1)); V = 0 * X; up, dn = 0 * F, 0 * F
        o.r0 = X[0].copy(); o.shut = shut = np.full(N, np.inf); o.road = []; o.w = []; t = 0.0

        def push(X, F, e):
            f = (X[0, 1:] + X[0, :-1]) ** 4 / 16 + (F[1:] + F[:-1]) ** 2 / 4
            f = f / (e[1:] + e[:-1]) * 2 * np.diff(X, axis=1) / h
            A, d, Fs = 0 * X, 0 * X, 0 * F; A[:, 1:-1] = np.diff(f, axis=1) / h
            d[:, 1:-1] = (X[:, 2:] - X[:, :-2]) / 2 / h; Fs[1:-1] = (F[2:] - F[:-2]) / 2 / h; x2 = (d**2).sum(0)
            A[0] -= 2 * X[0] ** 3 * x2 / e; A -= F * Fs * d / e
            if pulls:
                A += P * bell(X[0], g) * np.array([d[1], -d[0]])
            A[:, [0, -1]] = 0; return A / e, x2
        A, x2 = push(X, F, e)
        for _ in range(int(T / dt)):
            live = ~np.isfinite(shut); V = V + dt / 2 * A; X = X + dt * V * live; t += dt; r = np.maximum(X[0], 1e-3)
            still = np.maximum(1 - (V**2).sum(0), 1e-6); y = F / r**2 + 1e-30; c = np.sqrt(r**4 + F * F) / e * live
            if k:                           # poles made: a rate for each room and time at rest with the sheet
                mk = (n / 4 / AL / b) ** 2 * y * y / (1 + y * y) / (8 * PI**3) * np.exp(-hold(y, k)) * (y > 1)
                mk = np.minimum(4 * PI * r * r * mk * np.sqrt(x2 * still) * dt * b / n, .3 * F / h) * live
                up, dn = up + mk, dn + mk; F1 = np.maximum(F - c * (up + dn) * dt, 1e-3 * b)
                a, z = c * up * dt / h, c * dn * dt / h; up, dn = up - a, dn - z; up[1:] += a[:-1]; dn[:-1] += z[1:]
                e = np.maximum(e + (F1 - F) * (F + F1) / 2 * x2 / e / still, 1e-9); F = F1
            A, x2 = push(X, F, e); V = (V + dt / 2 * A) * live; shut[live & (X[0] <= stop)] = t; o.w.append(X[0, o.m])
            if keep:
                o.road.append((t, X[0].copy(), c))
            elif np.isfinite(shut).any():
                break
        o.F, o.when = F[o.m] / b, float(shut.min())

    def ray(o, x, to=8.0):
        """light from mark x at the start toward rising marks, till it is at radius `to` over there: out?, its road"""
        h, way = o.s[1] - o.s[0], [(0.0, x)]
        for t, r, c in o.road:
            i = (x - o.s[0]) / h; j = int(i); u = i - j
            if min(o.shut[j], o.shut[j + 1]) <= t or j > len(o.s) - 3:
                return False, way
            if x > 0 and (1 - u) * r[j] + u * r[j + 1] >= to:
                return True, way
            x += ((1 - u) * c[j] + u * c[j + 1]) * o.dt; way.append((t, x))
        return False, way

    def near(o):
        lo, hi = 0.0, o.s[-1] * .9
        for _ in range(14):
            m = (lo + hi) / 2; lo, hi = (m, hi) if o.ray(-m, 3.0)[0] else (lo, m)
        return lo

    def rad(o, x): return float(np.interp(abs(x), o.s[o.m:], o.r0[o.m:]))


def k4(mut=False):
    b0 = 1 / .95**2; g = (3.0, .8); P = ring_for(b0, 8.7057, g); old = Run(b0, P, g, T=5); rows = []
    held = Run(1.25, ring_for(1.25, 5.7), T=6, k=0, pulls=not mut).w[-1]
    for D, T in ((8.4, 5), (5.7, 9), (5.3, 18)):
        for n in NL:
            o = Run(1.25, ring_for(1.25, D), T=T, n=n); rows.append((o.when, o.rad(o.near())))
    ok = abs(held - 1) < .01 and 3.1 < old.when < 3.6 and abs(rows[2][0] - 4) < .3 and 6.5 < rows[4][0] < 9.5
    return ok and rows[5][0] > 11, (
        "own motion: the pulled neck stands (waist %.3f after 6 clocks); the record's own neck shuts after %.2f "
        "(record 3.3). Both let go at 8.4, 5.7, 5.3: SMALL mouth shut after %.1f, %.1f, %.1f clocks, LARGE %.1f, %.1f, "
        "%.1f; light has to be nearer than %.1f, %.1f, %.1f and %.1f, %.1f, %.1f throats" % (
            held, old.when, *(rows[i][0] for i in (0, 2, 4, 1, 3, 5)), *(rows[i][1] for i in (0, 2, 4, 1, 3, 5))))


def k5(mut=False):
    """the least gap at rest that shuts within 16 clocks"""
    def edge(b=1.25, **q):
        lo, hi = 4.3, 7.0
        for _ in range(6):
            m = (lo + hi) / 2; o = Run(b, ring_for(b, m), T=16, keep=False, **q)
            lo, hi = (lo, m) if np.isfinite(o.when) else (m, hi)
        return hi
    e = [edge(), edge(n=NL[1]), edge(k=.5), edge(k=2.0 if not mut else 1.0), edge(k=2.0 if not mut else 1.0, n=NL[1])]
    p = [pull(1.25, x) for x in e]
    none = [Run(1.25, ring_for(1.25, D), T=12, k=0, keep=False).when for D in (5.7, 7.4)]
    ok = abs(e[0] - 5.2) < .15 and e[2] < 4.75 and e[3] > 5.6 and not np.isfinite(none[0]) and np.isfinite(none[1])
    return ok, ("the edge: shut within 16 clocks from a gap of %.2f / %.2f throats (small / large mouth). If lines "
                "hold "
                "half as well %.2f, twice as well %.2f / %.2f. Pull there %.1f, %.1f; %.1f; %.1f, %.1f. If no line "
                "ever "
                "snaps it stays open at 5.7 and shuts at 7.4 (after %.1f)" % (*e, *p, none[1]))


def k6(mut=False):
    rows = []
    for D, T, n in ((8.4, 6, NL[0]), (5.7, 9, NL[0]), (5.7, 10, NL[1]), (5.3, 13, NL[0])):
        o = Run(1.25, ring_for(1.25, D), T=T, n=n); x = o.near(); s0 = float(np.interp(1.7, o.r0[o.m:], o.s[o.m:]))
        out, way = o.ray(-s0 if not mut else -s0 - 3, 3.0); back = o.ray(-x + 2e-3, 8.0)[1]
        i = next((i for i in range(min(len(way), len(back))) if way[i][1] + back[i][1] > 0), -1)
        r = float(np.interp(way[i][1], o.s, o.road[max(i - 1, 0)][1])); rows.append((out, x - s0, *way[i], r))
    ok = [r[0] for r in rows] == [False, True, True, True] and .9 < rows[1][1] < 1.6 and .3 < rows[1][3] < 1.2
    return ok and rows[3][3] > 1.5, (
        "last part at the ring (1.7) when both sides let go: caught at 8.4 (%.1f clocks too late); out at 5.7 with "
        "%.1f "
        "to spare (large mouth %.1f), at 5.3 with %.1f. The README's own colour is no sharper than 1/1.03 = 1 clock. "
        "An "
        "answer to it still gets home from up to %.1f past the middle at 5.7 (large %.1f), and at 5.3 from up to %.1f, "
        "where the tube is %.1f wide" % (-rows[0][1], *(r[1] for r in rows[1:]), *(r[3] for r in rows[1:]), rows[3][4]))


# ----------------------------------------------------------------------------------- light on a loose mouth
def loose(b, M): return 8 / 3 * (4 * PI * b * b / M) ** 2


def k7(mut=False):
    rows = [(b, 1.5 * second(b, .04, mut=mut)[0] / .0016, loose(b, bill(b))) for b in (1.0, 1.25, 1.4)]
    up = [1.5 / w**2 * (second(1.25, w, mut=mut)[0] + first(1.25, w, 1, "light")) for w in (.3, 1.03)]
    ok = all(abs(a / x - 1) < .03 for _, a, x in rows) and up[1] > 1.5
    return ok, ("light far longer than the mouth is wide: a loose pole of 4 pi b units and the neck's whole weight, "
                "shaken as a loose charge is, gives 8/3 (4 pi b^2/weight)^2 of the face on each side: %s by the law, "
                "%s "
                "by waves run all the way through at colour 0.04. Bluer: %.2f of the face at 0.3, %.1f faces at the "
                "README's 1.03 (both swings)" % (", ".join("%.3f" % r[2] for r in rows),
                                                 ", ".join("%.3f" % r[1] for r in rows), *up))


def k8(mut=False):
    P = [ring_for(1.25, D) for D in (5.3, 5.7, 8.4)]
    f = lambda w, p: 1.5 * second(1.25, w, 1, p if not mut else 0)[0] / w**2
    c = [f(.02, p) / .02**4 for p in P]; top = [max(f(w, p) for w in np.arange(.17, .291, .02)) for p in P]
    W = []
    for D, p in zip((5.3, 5.7, 8.4), P):               # weight of the neck with the pull's own share (pull x way)
        s = np.arange(0, 60, .01) + .005; Y = sheet(1.25, p, G17, 61); r, z, _ = Y(s); r1 = Y(60.0)[0]
        own = ((np.sqrt(r**4 + 1.5625) - r * r * np.gradient(r, .01)) * .01).sum() - 1 / 3
        cc = math.sqrt(2.5625) + p * share(1e9, G17); own += (cc * cc + 1.5625) / 2 / r1
        W.append(8 * PI * own + 8 * PI * (p * bell(r, G17) * z * np.gradient(r, .01) * .01).sum())
    along = [loose(1.25, w) for w in W]; green = [c[1] * (2 * PI * a / 5.3e-7) ** 4 for a in RAD]
    ok = 70 < c[1] < 100 and top[1] > 3 and .04 < along[1] < .08 and max(green) < 1e-30
    return ok, ("a ring that stays put: of long waves only %.0f, %.0f, %.0f x colour^4 of the face (gap 5.3, 5.7, "
                "8.4), "
                "of green light %.0e / %.0e. But a held mouth rings: at colours 0.17 to 0.29 up to %.0f, %.0f, %.0f "
                "faces get over. If the pull moves along with the mouth (weights %.0f, %.0f, %.0f), %.3f, %.3f, %.3f "
                "of "
                "the face still does, at every long wave" % (*c, *green, *top, *W, *along))


def k9(mut=False):
    out = []
    for a in RAD:
        face = PI * a * a * loose(1.25, bill(1.25)); q = 1361 * face / 3.75e-19; b = 1.5205e15 * 310**3 * face
        out.append((1361 * face, 1 / q / 3.156e7, 1 / b / 3.156e7 * (1 if not mut else 1e9)))
    ok = 1e5 < out[0][1] < 2e5 and 150 < out[1][1] < 350 and out[1][2] < 30
    return ok, ("in amount: full sunlight on a throat of r_h gives %.0e / %.0e W over there, one grain of light in "
                "%.1e / %.0f years; a body's own warmth one in %.0e / %.0f years. Both as the throat's face" % (
                    out[0][0], out[1][0], out[0][1], out[1][1], out[0][2], out[1][2]))


# ------------------------------------------------------------------------------------------------ opening
def hand(b, D, eps=0.0):
    """pull on tips (or on a flat round spot eps wide) that makes the two planes touch, all lines through it"""
    way = lambda c: 2 * quad(lambda r: c / math.sqrt(r**4 + b * b - c * c), eps, np.inf, limit=300)[0] - D
    return 4 * PI * brentq(way, .01, math.sqrt(eps**4 + b * b) * (1 - 1e-10))


def by_ring(b, D, g):
    """the same with a ring of pull instead of a hand"""
    r = np.linspace(1e-3, 12, 6000); sh = lambda r: share(r, g, 0.0)
    top = brentq(lambda P: np.min(r**4 + b * b - (P * sh(r)) ** 2), .1, 60) * (1 - 1e-7)

    def way(P):
        f = lambda v: P * sh(v * v) / np.sqrt(np.maximum(v**8 + b * b - (P * sh(v * v)) ** 2, 1e-300)) * 2 * v
        return 2 * (total(f, 8.0, 800) + P * sh(64.0) / 64) - D
    return 4 * PI * brentq(way, 1e-3, top) * sh(1e9)


def k10(mut=False):
    t = [hand(b, rest(b)) for b in (1.0, 1.25, 1.4)]; mid = [hand(1.25, D) for D in (5.3, 5.7)]
    flat = hand(1.25, 4.2, .6); g = G17 if not mut else (.1, .05); o = [by_ring(1.25, D, g) for D in (5.3, 5.7)]
    s = [pull(1.25, D) for D in (5.3, 5.7)]; sq = [4 * PI * b for b in (1.0, 1.25, 1.4)]
    work = [8 * PI * b**1.5 * quad(lambda x: 1 / (math.sqrt(x**4 + 1) + x * x), 0, np.inf)[0] for b in (1.0, 1.25, 1.4)]
    ok = abs(t[0] - 9.9) < .1 and abs(t[2] - 14) < .1 and min(o) > 5 * min(s) and o[0] > 45 and abs(work[1] - 43.4) < .3
    return ok, ("opening: a hand at the tips %.0f, %.0f, %.0f (b = 1, 1.25, 1.4): right. At 5.3 and 5.7 %.1f, %.1f; "
                "on a "
                "flat spot 0.6 wide %.1f. By the ring that is to hold it (1.7) it takes %.0f and %.0f, against %.1f "
                "and "
                "%.1f to stand. Left out: the bundle of like poles pushes out with 4 pi b = %.0f to %.0f on each "
                "plane, "
                "and pressing it costs %.0f to %.0f of work" % (*t, *mid, flat, *o, *s, sq[0], sq[2], work[0], work[2]))


def k11(mut=False):
    """a neck just joined, let go at rest, round, no pull"""
    def born(b, eps, **q):
        c = hand(b, rest(b)) / 4 / PI
        f = lambda _, y: [math.sqrt(1 - c * c / (y[0] ** 4 + b * b)), c / math.sqrt(y[0] ** 4 + b * b)]
        Y = solve_ivp(f, (0, 40), [0, 0], rtol=1e-9, atol=1e-11, dense_output=True, max_step=.1).sol
        at = lambda s: (np.hypot(Y(s)[0], eps), Y(s)[1]); return Run(b, at=at, stop=.02, keep=False, **q)
    a = [born(b, .08, T=16, k=0) for b in (1.05, 1.25, 1.4)]; rows = {}
    for k in (1.0, .5, 2.0):
        lo, hi = .2, .95
        for _ in range(5):
            m = (lo + hi) / 2; o = born(1.25, m, T=7, k=k if not mut else 0); lo, hi = (lo, m) if o.F > .8 else (m, hi)
        rows[k] = hi
    ok = all(max(o.w) < b * .97 and abs(o.w[-1] - 1) < .03 for o, b in zip(a, (1.05, 1.25, 1.4)))
    return ok and .45 < rows[1.0] < .7, (
        "does it stay? If no line snaps, yes: from a point it swings out to %.2f, %.2f, %.2f (b = 1.05, 1.25, 1.4), "
        "short "
        "of the rim at b, and settles (%.2f, %.2f, %.2f after 16 clocks). WITH the record's snapping it loses its "
        "lines "
        "and shuts, unless it starts %.2f throats wide or more (%.2f, %.2f if lines hold half, twice as well)" % (
            *(max(o.w) for o in a), *(o.w[-1] for o in a), rows[1.0], rows[.5], rows[2.0]))


def k12(mut=False):
    """same lines, same ring, a dead pull: how far pull and gap may stray till b = 1.4"""
    def P(b, D, g):
        a = math.sqrt(1.25 / b); return ring_for(b, D / a, (g[0] / a, g[1] / a)) * a * a
    out = []
    for g in (G17, G32):
        for D in (5.3, 5.7, 8.4):
            p = P(1.25, D, g); q = p if not mut else 1.05 * p
            wide = brentq(lambda x: P(1.4, x, g) - q, D * .97, D * 1.2) / D
            out.append((100 * (1 - P(1.4, D, g) / p), 100 * (wide - 1)))
    ok = abs(out[1][0] - 5.8) < .2 and abs(out[2][0] - 2.2) < .2 and all(.5 < o[1] < 2 for o in out)
    return ok, ("too weak a pull till b = 1.4, in 100: %.1f, %.1f, %.1f (ring 1.7; 5.3, 5.7, 8.4), %.1f, %.1f, %.1f "
                "(3.16)."
                " But the GAP at rest may be only %.1f, %.1f, %.1f and %.1f, %.1f, %.1f in 100 too wide: no looser "
                "than "
                "at 8.4" % (*(o[0] for o in out), *(o[1] for o in out)))


def k13(mut=False):
    here = os.path.dirname(os.path.abspath(__file__)); tsv = os.path.join(os.path.dirname(here), "WIDTH-781.tsv")
    rec = next(iter(sorted(glob.glob("/home/*/*/research/warp-drive/docket68"))), None)
    if not (rec and os.path.exists(tsv)):
        return not mut, "rows and sentences: files not found, nothing checked"
    R = [x.split("\t") for x in open(tsv, encoding="utf-8").read().splitlines()][1:]; moved = [
        r for r in R if r[0] == "sentence" and r[6] != "stays"]; miss = []
    for r in R:
        if r[0] == "sentence" and r[2].isdigit():
            L = open(os.path.join(rec, r[1]), encoding="utf-8").read().splitlines()
            clean = lambda x: "".join(ch for ch in html.unescape(x) if ch.isalnum())
            near = clean("".join(re.sub("<[^>]*>", "", y) for y in L[max(0, int(r[2]) - 3):int(r[2]) + 3]))
            if clean(r[4])[:30] not in near:
                miss.append(r[1] + ":" + r[2])
    sys.dont_write_bytecode = True; sys.path[:0] = [rec, os.path.join(rec, "lemmas")]
    with contextlib.redirect_stdout(io.StringIO()):
        import warptheorem as W
    rows = {r[1].split()[0]: repr(r) for r in W.LEMMAS_NOW}; long = sum(len(x) > 3000 for x in rows.values())
    lost = [n for n, x in rows.items() if re.search(r"162(,| \(|\)| and)", x[3000:]) and not any(n == r[1] for r in R)]
    laws = [i + 1 for i, y in enumerate(open(os.path.join(rec, "throat-laws-2026-12-27/LAWS.md"), encoding="utf-8"))
            if "Green light: 1 part in 1e35 to 1e41" in y]
    listed = any(r[1].endswith("LAWS.md") and r[2] in map(str, laws) for r in R)
    # The helper's table had 27 sentences, no SOURCEs, no SOURCE and not LAWS.md 59.  The seated one has them.
    return len(moved) == (29 if not mut else 27) and bool(laws) and listed and not lost, (
        "%d sentences to change; old words not found within 3 lines: %s. LAWS.md line %s, the same green "
        "light "
        "(H50), is in. %d rows, %d longer than 3000 characters; ruling 162 past that mark, not in the table: %s" % (
            len(moved), ", ".join(miss) or "none", laws, len(rows), long, ", ".join(lost) or "none"))


CHECKS = [k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11, k12, k13]


def main(argv):
    mut, bad, t0 = "--mutants" in argv, 0, time.time()
    for f in CHECKS:
        t = time.time()
        try:
            ok, msg = f(True) if mut else f()
        except Exception as e:                                                    # a mutant may break the sum outright
            if not mut:
                raise
            ok, msg = False, "breaks: %s" % type(e).__name__
        bad += ok if mut else not ok; word = ("MISSED" if ok else "caught") if mut else ("holds" if ok else "FAILS")
        print("%s %s (%.1f s)%s" % (f.__name__.upper(), word, time.time() - t, "" if mut else ": " + msg), flush=True)
    print("%d of %d %s, %.0f s" % (len(CHECKS) - bad, len(CHECKS), "mutants caught" if mut else "checks hold",
                                   time.time() - t0))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
