#!/usr/bin/env python3
"""check_core_792.py -- second reader of CORE-792.md and CORE-PIECES-792.md (item 792).  Page: CHECK-CORE-792.md.

Own derivations and code; nothing of the pages' scripts or the record's is imported.  Units: a = 1, s = 1 half a plane's
push, clock a/c; a hole of radius c weighs mu = c^2 E; E = pi^2 s a^3 (l/a).  Pairs: smallest and largest l.
  exact:    K1, K2 (Kruskal's form of the still five-dimensional hole), K6's sum rule, K12's fall under a 1/r^2 height.
  computed: K3 (an odd value that isn't still, double-null), K4 (push from the first change of energy), K5, K7 to K11.
  estimate: K8's and K9's times, K12's use for the piece, K13.
  READ:     dead pulls' missing hold 15, 0.34, 0.09; light 76, 99, 92 in 100; lines snap from b = 1.4; a hole's life
            7.9e27 m^2 clocks on one plane; what presses, 4.8e-4 or 1.9e-5 E on each plane; e-folds 970, 4800, 510, 2600.
  assumed:  Einstein's law in the bulk, 676's law on thin planes, their own bend left out (a/l); weights keep their
            distance from the middle and ride up and down with the sheet.
Run: python3 check_core_792.py [--selftest | --mutants]        (each under a minute; numpy, scipy, sympy)
"""
import math
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu

PI = math.pi
LA = (0.667e-9 / 8.5e-18, 10.607e-6 / 2.1e-16)                       # l/a
WR = (1e-6 * 299792458 / 8.5e-18, 6e-4 * 299792458 / 2.1e-16)        # shortest writes, clocks
LONG = (2.2e28, 9.3e28)                                              # longest writes, clocks
PIECE = (9.6e-4, 3.8e-5)                                             # what pressed, both planes, E


# ---------------------------------------------------------- a light sheet at a hole: x = ln(rho/rho_face), latitude T
# W dl = sinh x sqrt(cosh^4 x cos^4 T + p^2) dl, dl flat in (x, T), hole's radius 1: a ray in that glass
def rhs(s, y, p):
    ch, sh, C, S = math.cosh(y[0]), math.sinh(y[0]), math.cos(y[1]), math.sin(y[1])
    q = (ch * C) ** 4 + p * p
    c, d = math.cos(y[2]), math.sin(y[2])
    return [c, d, -2 * ch**4 * C**3 * S / q * c - (ch / sh + 2 * ch**3 * sh * C**4 / q) * d]


def far(y0, p, R=400.0):
    end = lambda s, y, p: y[0] - math.log(2 * R)
    end.terminal = True
    x, T, f = solve_ivp(rhs, (0, 80), y0, args=(p,), rtol=1e-9, atol=1e-11, events=end).y[:, -1]
    r, z = 0.5 * math.exp(x) * math.cos(T), 0.5 * math.exp(x) * math.sin(T)
    q = r * r * math.tan(f + T)
    return z + q / r, q


def tube(c, b):
    """waist 1 round a hole of radius c: rest gap, far draw / (4 pi)"""
    h, q = far([math.acosh(1 / c), 0, PI / 2], b / c**2, 400 / c)
    return 2 * h * c, q * c * c


def pierce(T0, p):
    """a plane through a hole of radius 1, square to its face at latitude T0: height far off, draw"""
    C = math.cos(T0)
    T2 = -C**3 * math.sin(T0) / (2 * (C**4 + p * p))
    h, q = far([1e-3, T0 + T2 * 1e-6, math.atan(2e-3 * T2)], p)
    return h, 4 * PI * q


# ------------------------------------------------------------ hold of the neck: my own second-order form
class Case:
    """ring p to q on each plane; dead: a pull that keeps its strength; core: drawn by a body at the centre, height
    -core/(2 rho^2); pair: ring draws ring by the same law"""

    def __init__(s, P, p, q, dead=0.0, core=0.0, pair=0.0, n=900, R=60.0):
        s.P, s.p, s.q, s.dead, s.core, s.pair, s.n, s.R = P, p, q, dead, core, pair, n, R
        s.k, s.N = PI / (q - p), 2 * PI * (q - p)
        s.rg = np.linspace(p, q, 101)
        s.wg = s.nn(s.rg)[0] * 4 * PI * s.rg**2 * (s.rg[1] - s.rg[0])
        s.zg = np.full(101, 2.0)

    def nn(s, r):
        on, a = (r > s.p) & (r < s.q), s.k * (r - s.p)
        f, f1, f2 = np.sin(a) ** 2, s.k * np.sin(2 * a), 2 * s.k**2 * np.cos(2 * a)
        return on * f / r**2 / s.N, on * (f1 / r**2 - 2 * f / r**3) / s.N, (
            on * (f2 / r**2 - 4 * f1 / r**3 + 6 * f / r**4) / s.N)

    def ringheight(s, r, y):
        u, l = (r[:, None] + s.rg) ** 2, (r[:, None] - s.rg) ** 2
        Y = (y[:, None] + s.zg) ** 2
        return -s.pair * np.sum(s.wg * np.log((u + Y) / (l + Y)) / (8 * r[:, None] * s.rg), -1)

    def height(s, r, z):
        """height for one weight, and its slopes r, z, rr, rz, zz"""
        q = r * r + z * z
        o = [-s.core * v for v in (1 / (2 * q), -r / q**2, -z / q**2, 4 * r * r / q**3 - 1 / q**2, 4 * r * z / q**3,
                                   4 * z * z / q**3 - 1 / q**2)]
        o[0], o[2] = o[0] + s.dead * z, o[2] + s.dead
        if s.pair:
            F, h = s.ringheight, 1e-3
            f0, a, b, c, d = F(r, z), F(r + h, z), F(r - h, z), F(r, z + h), F(r, z - h)
            m = F(r + h, z + h) - F(r + h, z - h) - F(r - h, z + h) + F(r - h, z - h)
            for i, v in enumerate((f0, (a - b) / 2 / h, (c - d) / 2 / h, (a + b - 2 * f0) / h / h, m / 4 / h / h,
                                   (c + d - 2 * f0) / h / h)):
                o[i] = o[i] + v
        return o

    def down(s, r, z):
        v = s.dead + s.core * z / (r * r + z * z) ** 2
        if s.pair:
            y = z + s.zg
            v += s.pair * float((s.wg * 2 * y * (1 / ((r - s.rg) ** 2 + y * y) - 1 / ((r + s.rg) ** 2 + y * y))
                                 / (8 * r * s.rg)).sum())
        return v

    def solve(s):
        S = 3 * np.sinh(np.arange(s.n + 1) / s.n * math.asinh(s.R / 3))

        def f(y):
            r, z, a = y
            W, F = math.sqrt(r**4 + s.P**2), 0.0
            if s.p < r < s.q:
                F = math.sin(s.k * (r - s.p)) ** 2 / r**2 / s.N * s.down(r, z)
            return np.array([math.cos(a), math.sin(a), (F * r * r - 2 * r**3 / W * math.sin(a)) / W])

        for _ in range(30 if s.pair else 1):
            y = np.array([1, 0, PI / 2])
            Y = [y]
            for h in np.diff(S):
                k1 = f(y)
                k2 = f(y + h / 2 * k1)
                k3 = f(y + h / 2 * k2)
                y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + f(y + h * k3))
                Y.append(y)
            Y = np.array(Y)
            new = np.interp(s.rg, Y[:, 0], Y[:, 1])
            d, s.zg = abs(new - s.zg).max(), new
            if d < 1e-6:
                break
        r, z, a = Y[-1]
        return 2 * (z + math.sqrt(r**4 + s.P**2) * math.sin(a) / r), S, Y


def form(R, R1, Z1, P, L):
    """second change of the energy for a move (A cos, B on the ball, C cos in depth) and slopes, lines frozen in the
    points of the sheet; order A, A', B, B', C, C'; L: load on a volume and its slopes r, z, rr, rz, zz"""
    H, W, t = np.zeros((6, 6, len(R))), np.sqrt(R**4 + P * P), 2 / 3
    g, v0 = 3 * R1**2 + 4 * Z1**2, R * R * R1
    aa, ab = 4 * R**2 * (W * W * g - 2 * R**4) / (3 * W**3), 4 * R**3 * R1 / (3 * W)
    ac, ad = 4 * R**2 * R1 * Z1 / (3 * W), 4 * R**3 * Z1 / (3 * W)
    l, lr, lz, lrr, lrz, lzz = L
    for i, j, v in (
        (0, 0, aa + t * v0 * lrr + 4 * t * R * R1 * lr + 2 * t * l * R1),
        (2, 2, aa + 2 * t * v0 * lr / R + 2 * t * l * R1),
        (0, 2, -aa - 2 * t * R * R1 * lr - 2 * t * l * R1), (0, 1, ab + t * R * R * lr + 2 * t * l * R),
        (1, 2, -ab - 2 * t * l * R), (0, 3, -ab + l * (t * R - 2 * R)), (2, 3, ab - l * (t * R - 2 * R)),
        (0, 4, -ac + t * v0 * lrz + 2 * t * R * R1 * lz), (2, 4, ac - 2 * t * R * R1 * lz), (1, 4, t * R * R * lz),
        (0, 5, ad), (2, 5, -ad), (3, 4, -ad), (1, 1, t * W * (1 - R1**2)), (5, 5, t * W * (1 - Z1**2)),
        (1, 5, -t * R1 * Z1 * W), (3, 3, 2 * t * P * P / W), (4, 4, 2 * t * R**2 * R1**2 / W + t * v0 * lzz),
    ):
        H[i, j] = v
        H[j, i] = v
    return H


def hold(c):
    """hold of the tube, ring (and body) kept in place; and the body's own, tube kept, sheet answering; draw"""
    D, S, Y = c.solve()
    P, n, ds = c.P, len(S) - 1, np.diff(S)
    r, z, a = ((Y[1:] + Y[:-1]) / 2).T
    turn = lambda r, z: (c.nn(r)[0] * c.height(r, z)[2] * r * r
                         - 2 * r**3 / np.sqrt(r**4 + P * P) * np.sin(a)) / np.sqrt(r**4 + P * P)
    k = turn(r, z)
    r, z = r + ds**2 / 8 * np.sin(a) * k, z - ds**2 / 8 * np.cos(a) * k
    R1, Z1, k = np.cos(a), np.sin(a), turn(r, z)
    w, w1, w2 = c.nn(r)
    f = c.height(r, z)
    # a height that hangs on r alone moves nothing (weights keep their r): take off the one the still sheet has
    up = np.where(w > 0, Z1 / np.maximum(R1, 1e-3), 0)
    up2 = np.where(w > 0, k / np.maximum(R1, 1e-3) ** 3, 0)
    H = form(r, R1, Z1, P, (0 * r, -w * f[2] * up, w * f[2],
                            -2 * w1 * f[2] * up - w * (2 * f[4] * up + f[5] * up**2 + f[2] * up2),
                            w1 * f[2] + w * f[4], w * f[5]))
    B, M, I = np.zeros((4, 6, n)), n + 1, np.arange(n)
    for e, sg in enumerate((-1, 1)):                                 # moves square to the sheet, and on the ball
        B[e, 0], B[e, 1], B[e, 4] = -Z1 / 2, -R1 * k / 2 - Z1 * sg / ds, R1 / 2
        B[e, 5], B[2 + e, 2], B[2 + e, 3] = -Z1 * k / 2 + R1 * sg / ds, 0.5, sg / ds
    K, idx = np.einsum("ain,ijn,bjn,n->abn", B, H, B, ds), [I, I + 1, I + M, I + 1 + M]
    val = [K.reshape(-1), [-4 / 3 * math.sqrt(Y[-1, 0] ** 4 + P * P) * math.cos(Y[-1, 2]) / Y[-1, 0]]]
    row = [np.concatenate([idx[i] for i in range(4) for _ in range(4)]), [2 * M - 1]]
    col = [np.concatenate(idx * 4), [2 * M - 1]]
    if c.pair:                                                       # ring on the other plane's ring, one lobe
        on = np.where((r > c.p) & (r < c.q))[0]
        q, b, y, U = r[on], 2 * np.outer(r[on], r[on]), z[on][:, None] + z[on][None], 0
        for m, g in zip(*np.polynomial.legendre.leggauss(32)):
            d = q[:, None] ** 2 + q[None] ** 2 + y * y - b * m
            U = U - c.pair * g * m * (4 * y * y / d**3 - 1 / d**2)
        v = w[on] * q**2 * ds[on]
        X = np.outer(v, v) * U * PI / 3
        for e in (0, 1):
            for g in (0, 1):
                i, j = np.meshgrid(on + e, on + g, indexing="ij")
                val, row, col = val + [X.ravel()], row + [i.ravel()], col + [j.ravel()]
    G = coo_matrix((np.concatenate(val), (np.concatenate(row), np.concatenate(col))), shape=(2 * M, 2 * M)).tocsc()
    x, free = np.zeros(2 * M), np.setdiff1d(np.arange(2 * M), [0, n])
    x[0], lu = -1.0, splu(G[free][:, free])
    x[free] = lu.solve(-(G @ x)[free])
    own = 0.0
    if c.core:
        q = r * r + z * z
        Ur, Urr, Urz = c.core * r / q**2, c.core * (1 / q**2 - 4 * r * r / q**3), -4 * c.core * r * z / q**3
        T, T1, t, v0 = w * Ur, w1 * Ur + w * Urr, 2 / 3, r * r * R1
        s = np.zeros((6, n))
        s[0], s[1] = -t * (T1 * v0 + 2 * T * r * R1), -t * T * r * r
        s[2], s[4] = -2 * t * T * (v0 / r - r * R1), -t * w * Urz * v0
        src = np.zeros(2 * M)
        for i in range(4):
            np.add.at(src, idx[i], np.einsum("in,in,n->n", B[i], s, ds))
        own = 4 * PI * float((w * v0 * ds * 2 * (Ur / r * t + Urr / 3)).sum() - src[free] @ lu.solve(src[free]))
    return 4 * PI * float(x @ (G @ x)), own, 4 * PI * float((r * r * R1 * w * f[2] * ds).sum())


def fit(p, q, D, kind, ratio=0.0, n=900):
    mk = {"dead": lambda A: Case(1.25, p, q, dead=A, n=n), "pair": lambda A: Case(1.25, p, q, pair=A, n=n),
          "core": lambda A: Case(1.25, p, q, core=A, pair=ratio * A, n=n)}[kind]

    def f(A):
        try:
            v = mk(A).solve()[0] - D
        except (ValueError, OverflowError):
            v = 1e3
        return v if np.isfinite(v) else 1e3

    hi = 10.0
    while f(hi) < 0:
        hi *= 1.8
    return mk(brentq(f, 0, hi, rtol=1e-5))


# ------------------------------------------------------------ the checks
def k1(mut=False):
    """the meeting sphere, and which face is sewn to which"""
    r, c, U, V = sp.symbols("r c U V", positive=True)
    f = 1 - c**2 / r**2
    bend = [sp.simplify(v.subs(r, c)) for v in (-sp.diff(f, r, 2) / 2, -sp.diff(f, r) / (2 * r))]
    face_pull = sp.simplify(sp.diff(f, r).subs(r, c) / 2)            # what makes it warm
    # here U = T - X < 0 < V = T + X; our black face U = 0, V > 0; our white one V = 0, U < 0
    J, Jt = (lambda u, v: (-u, -v)), (lambda u, v: (v, u))           # T, X -> -T, -X ; and T, X -> T, -X
    ours = {"black": (0, V), "white": (-U, 0)}
    theirs = {"white": lambda u, v: u == 0 and v.is_negative, "black": lambda u, v: v == 0 and u.is_positive}
    way = J if not mut else Jt
    a = all(theirs[q](*map(sp.sympify, way(*ours[p]))) for p, q in (("black", "white"), ("white", "black")))
    b = theirs["black"](*map(sp.sympify, Jt(*ours["black"])))
    one = ours["black"] == ours["white"]
    # the still clock V d_V - U d_U, and one's own 'later' d_U + d_V, carried by each sewing
    u, v = sp.symbols("u v")
    still = lambda m: [sp.simplify(q) for q in (m[0, 0] * -u + m[0, 1] * v, m[1, 0] * -u + m[1, 1] * v)]
    A, At = sp.Matrix([[-1, 0], [0, -1]]), sp.Matrix([[0, 1], [1, 0]])
    keep = still(A) == [u, -v]                                       # at (-u, -v) the still clock reads (u, -v): same
    turn = still(At) == [v, -u]                                      # at (v, u) it reads (-v, u): turned
    ok = bend == [3 / c**2, -1 / c**2] and face_pull == 1 / c and a and b and not one and keep and turn
    return ok, (
        "bend +3/c^2, -1/c^2 three times (exact); the face's own pull is 1/c, not nought: nought is only the pull on a "
        "thing let go on the sphere. Sewn with time turned, our black face lies on THEIR white one, and ours stay two; "
        "the still clock comes back the same, one's own 'later' turned. Sewn with time kept, black lies on black"
    )


def k2(mut=False):
    """both sewings fit a value whose sign turns on the way; only one keeps before and after"""
    T, X, z = sp.symbols("T X z", real=True)
    F = sp.Function("F")
    val = lambda T, X, z: (F(X**2 - T**2, z) - F(X**2 - T**2, -z)) / 2
    fits = [sp.simplify(val(T, X, z) + val(t * T, -X, -z)) == 0 for t in (-1, 1)]
    e1, e2, e3 = (sp.Matrix([int(i == j) for i in range(3)]) for j in range(3))
    area = lambda n, a, b: n.dot(a.cross(b))                         # lines count by the ball's area, 'out' = its point
    pole = area(-e1, -e2, -e3) / area(e1, e2, e3)                    # a ball's far point: the same lines read turned
    q = lambda t: sp.expand((T - t * T) ** 2 - (X + X) ** 2)         # (time)^2 between sewn events, flat (T, X)
    inside = {T: sp.Rational(3, 2), X: sp.Rational(1, 2)}
    bad, good = q(-1).subs(inside), q(1 if not mut else -1).subs(inside)
    still = sp.simplify(val(0, X, z) - val(0, -X, z)) == 0           # alike on both sides: no turn by itself
    return all(fits) and bad > 0 and good < 0 and still and pole == -1, (
        "opposite points sewn: with time turned (the page's) an event inside is sewn to one in its own past; with time "
        "kept never, so before and after stand and 484 is kept inside too. In both the lines read turned and the value "
        "fits if its sign turns on the way"
    )


def k3(mut=False):
    """a third way: a value that isn't still on the face, nought on the meeting sphere, locked at +v here, -v there"""
    r = np.concatenate([np.linspace(0.02, 1 - 1e-6, 20000), np.linspace(1 + 1e-6, 8, 60000)])
    uv = -np.exp(2 * r) * (r - 1) / (r + 1)
    rad = lambda w: np.interp(w, uv[::-1], r[::-1])
    n, dl = 500, 0.5
    V = np.sinh(np.linspace(-math.asinh(30), math.asinh(30), 2 * n + 1))
    U, m = -V, 2 * n + 1
    f0 = np.tanh(np.sign(V) * np.sqrt(np.maximum(rad(-V * V) ** 2 - 1, 0)) / dl)
    f0 = abs(f0) if mut else f0

    def new(A, B, o, X, u, v, dU, dV):
        q = rad(u * v)
        d, G = -((q + 1) ** 2) / (2 * q * q) * np.exp(-2 * q), (q + 1) ** 2 / q**2 * np.exp(-2 * q)
        p, fV, fU = (A + B + X + o) / 4, (A - o + X - B) / 2 / dV, (B - o + X - A) / 2 / dU
        return dU * dV * (-1.5 / q * d * (v * fV + u * fU) - G / 2 * p * (p * p - 1) / dl**2)

    dU, dV, a, b = U[:-1] - U[1:], V[1:] - V[:-1], f0[:-1], f0[1:]
    mid = (a + b) / 2
    f1 = (a + b + new(b, a, mid, mid, (U[:-1] + U[1:]) / 2, (V[:-1] + V[1:]) / 2, dU, dV)) / 2
    prev, cur, here, axis = f0, f1, [], []
    for d in range(2, m):
        i = np.arange(m - d)
        j = i + d
        u, v = (U[i] + U[i + 1]) / 2, (V[j] + V[j - 1]) / 2
        o, A, B = prev[1:-1], cur[1:], cur[:-1]
        X = A + B - o
        for _ in range(3):
            X = A + B - o + new(A, B, o, X, u, v, U[i] - U[i + 1], V[j] - V[j - 1])
        X = np.where(u * v < 0.9, X, np.nan)
        q = rad(U[i] * V[j])
        s = np.where((U[i] < 0) & (abs(q - 1.3) < 0.02))[0]
        if len(s):
            t = s[np.argmin(abs(q[s] - 1.3))]
            here.append((math.log(V[j[t]] / -U[i[t]]) / 2, X[t], X[::-1][t]))
        c = n - d // 2
        if d % 2 == 0 and c >= 0 and X[c] == X[c]:
            axis.append(abs(X[c]))
        prev, cur = cur, X
    late = [h for h in here if h[0] > 1.5]
    ok = max(axis) < 1e-9 and all(abs(h[1] - 1) < 0.03 and abs(h[2] + 1) < 0.03 for h in late)
    return ok, (
        "started at rest, nought on the meeting sphere (healing over c/2): there it stays nought, inside too; outside, "
        "at 1.3 c, it is %.3f v here and %.3f there after %.1f clocks of c. No sewing, and by the mirror nothing to tune"
        % (late[-1][1], late[-1][2], late[-1][0])
    )


def k4(mut=False):
    """the body's push, by the first change of the energy, no force read off"""
    def neck(a, P):
        Q, R = math.sqrt(a**4 + P * P), 400.0

        def f(t, y):
            q = a * (1 + t * t)
            w = 2 * a * t / math.sqrt(q**4 - a**4) if t > 1e-7 else 1 / a
            S = math.sqrt(q**4 + P * P)
            return [Q * w, (2 * q**4 / S - S) / (q * q + y[0] ** 2) * S * w]

        z, e = solve_ivp(f, (0, math.sqrt(R / a - 1)), [0, 0], rtol=1e-11, atol=1e-12).y[:, -1]
        z += Q / R
        return 2 * z, 2 * PI * (e - R - z * z / R)                   # per mu = c^2: k = c^2/4, two lobes

    out = []
    for P in (1.25, 1.4):
        (D1, e1), (D2, e2) = neck(1.001, P if not mut else 2 * P), neck(0.999, P)
        out.append(-(e1 - e2) / (D1 - D2))
    flat = PI * quad(lambda x: 2 * x * x / (x * x + 1) ** 2, 0, np.inf)[0]
    ok = abs(out[0] - 21.9) < 0.3 and abs(out[1] - 17.6) < 0.2 and abs(flat - PI**2 / 2) < 1e-6
    return ok, "push %.2f and %.2f mu s a^2; flat planes %.2f, the same at any height; at 0.1 a %.2f s a^2 in all" % (
        *out, flat, out[0] * 0.01)


def k5(mut=False):
    """how big a body a tube stands round: steady in the round, lines not over 1.4"""
    D0 = tube(1e-3, 1.25)[0]

    def slope(x, b, h=2e-3):
        D = lambda a: a * tube(x / a, (b if not mut else 2 * b) / a**2)[0]
        return (D(1 + h) - D(1 - h)) / (2 * h)

    x = brentq(lambda x: slope(x, 1.4), 0.3, 0.95, xtol=1e-4)
    g = tube(x, 1.4)[0]
    a = D0 / g
    kept = max((w * tube(0.505 / w, 1.25 / w**2)[0], 1.25 / w**2) for w in np.linspace(0.62, 0.85, 24))
    ok = abs(x - 0.653) < 0.01 and kept[0] > D0 and kept[1] > 2
    return ok, (
        "lines up to 1.4 and a fifth more of them (%.2f, not 1.25): a body up to %.2f a, %.2f E, clocks at the waist "
        "%.2f. The page's 0.51 a has the lines at %.1f, long snapped. With all of E the tube must be %.2f a wide"
        % (1.4 * a * a, x * a, (x * a) ** 2, math.sqrt(1 - x * x), kept[1], 1 / x)
    )


def k6(mut=False):
    """the tube's hold on a light body at its centre"""
    out = []
    for b in (1.0, 1.25, 1.4):
        c = Case(b, 2, 4, n=6000, R=300.0)
        _, S, Y = c.solve()
        r, z = Y[:, 0], Y[:, 1]
        W, q = np.sqrt(r**4 + b * b), r * r + z * z
        w = 2 * PI * (2 * r**4 / W - W)
        out.append([float(np.trapezoid(w * v, S)) + t / r[-1] for v, t in (    # and what lies past 300 a
            (8 / 3 * r * r / q**3 - 2 / q**2, 4 * PI / 3),
            (8 * z * z / q**3 * (1 if not mut else 0.5) - 2 / q**2, -4 * PI))])
    ok = all(abs(3 * a + e) < 2e-3 for a, e in out) and abs(out[1][0] - 0.29) < 0.01
    t = [math.sqrt(PI**2 * v / -out[1][1]) for v in LA]
    return ok, "sideways / along, for each mu: %s at b 1, 1.25, 1.4; 3 x + 1 x = 0; at 1.25 off along: %.0e, %.0e" % (
        "; ".join("%.2f / %.2f" % tuple(v) for v in out), *t)


def k7(mut=False):
    """why a body that keeps its place centres the tube, and how light it may be"""
    dead = [hold(fit(*v, 8.4, "dead", n=1500))[0] for v in ((1.2, 2.2), (2, 4.3))]
    ring = fit(3, 5, 5.3, "pair")
    rows = []
    for q in (0.2, 0.6) if not mut else (3.0, 6.0):
        c = fit(3, 5, 5.3, "core", ratio=q)
        rows.append((q, hold(c)[0], c.core))
    x = 0.2 + 0.4 * rows[0][1] / (rows[0][1] - rows[1][1])           # to 5 in 100
    A = rows[0][2] + (rows[1][2] - rows[0][2]) * (x - 0.2) / 0.4
    m = [math.sqrt(abs(A / PI**2 / v / x)) for v in LA]
    h = hold(ring)
    ok = abs(dead[0] + 15) < 1 and abs(dead[1] + 0.34) < 0.05 and rows[0][1] > 0 > rows[1][1] and h[0] < -0.1
    return ok and 2e-3 < m[0] < 6e-3, (
        "dead pulls miss %.1f, %.2f (READ 15, 0.34). Ring at 3 to 5 a, gap 5.3: ring on ring %.2f; with a body, hold "
        "turns at a ring of %.2f of its weight: so a body from %.1e or %.1e E on, %.3f or %.3f a wide, centres the tube"
        % (-dead[0], -dead[1], h[0], x, *m, *(math.sqrt(v) for v in m))
    )


def k8(mut=False):
    """the trouble moves to the body, and grows"""
    out = []
    for v in ((3, 5), (4, 8)):
        body, ring = hold(fit(*v, 5.3, "core")), hold(fit(*v, 5.3, "pair"))
        out.append((body[0], body[1], ring[0]))
    lose = [q[1] / q[2] for q in out]
    t = [[math.sqrt(mu * PI**2 * v / -out[0][1]) for v in LA] for mu in (0.09, 0.01)]
    ok = all(q[0] > 0 > q[2] and q[1] < -5 for q in out) and min(lose) > (20 if not mut else 1e4)
    return ok, (
        "ring at 3 to 5, 4 to 8 a, gap 5.3: the tube's hold %.3f, %.3f; the body misses %.1f, %.1f; loose weights alone "
        "leave the tube %.2f, %.3f short: %.0f and %.0f times less. Off e-fold: %.0e, %.0e clocks at 0.09 E; %.0e, %.0e "
        "at 0.01" % (out[0][0], out[1][0], -out[0][1], -out[1][1], -out[0][2], -out[1][2], *lose, *t[0], *t[1])
    )


def k9(mut=False):
    """one hole that both planes go through"""
    rows, top = [], 1.4 if not mut else 14.0
    for p in (0.5, 0.6, 0.8, 1.0, 1.2):
        T = math.acos(math.sqrt(min(1, p / top)))
        q = [pierce(k * T, p) for k in np.linspace(0.1, 1, 10)]
        rows.append((p, 2 * q[-1][0], q[-1][1], all(np.diff([v[0] for v in q]) > 0), all(np.diff([v[1] for v in q]) > 0),
                     (q[-1][1] - q[-2][1]) / (q[-1][0] - q[-2][0] + 1e-300)))
    D = [q[1] for q in rows]
    bare = [pierce(math.radians(v), 0)[1] for v in (15, 45, 80)]
    ok = 1.95 < max(D) < 2.05 and all(q[3] for q in rows) and all(q[4] and q[5] > 0 for q in rows[1:]) and max(bare) < 0
    life = [7.9e27 / 2 / v for v in WR + LONG]
    return ok, (
        "lines %s c^2: planes at most %s c apart, draw %s s c^2, each way held midway with %s s c (not at 0.5); without "
        "lines pushed off %.2f to %.2f. At 4.2 a it weighs %.1f to %.0f E; with c = a just E, if they rest within 2 a. "
        "Warm: %.0e, %.0e shortest writes, %.2f, %.2f of the longest"
        % (*(", ".join("%.1f" % q[i] for q in rows) for i in (0, 1, 2, 5)), -bare[0], -bare[2],
           (4.2 / max(D)) ** 2, (4.2 / min(D)) ** 2, *life)
    )


def k10(mut=False):
    """light past the body: one lobe, electric side along the lines, 676's law; and how late, colour by colour"""
    def geom(c, b=1.25):
        end = lambda s, y, p: y[0] - math.log(260 / c)
        end.terminal = True
        f = lambda s, y, p: rhs(s, y, p) + [c * math.cosh(y[0]) / math.tanh(y[0])]
        so = solve_ivp(f, (0, 80), [math.acosh(1 / c), 0, PI / 2, 0], args=(b / c**2,), rtol=1e-9, atol=1e-11,
                       events=end, dense_output=True)
        y = so.sol(np.linspace(0, so.t[-1], 5000))
        return CubicSpline(y[3], c * np.cosh(y[0]) * np.cos(y[1])), CubicSpline(y[3], np.tanh(y[0])), b

    def over(g, w):
        A, N, b = g

        def f(x, y):
            a, m = A(x), N(x)
            h = math.sqrt(1 + b * b / a**4)
            q = (2 if not mut else 6) * m * m / (a * a * h) - w * w * h
            return [y[1] / h, q * y[0], y[3] / h, q * y[2]]

        y, r = solve_ivp(f, (0, 60), [1, 0, 0, 1], rtol=1e-8, atol=1e-10, method="DOP853").y[:, -1], float(A(60))
        e = np.exp(1j * w * r)
        u, v = e * (1 + 1j / (w * r)), e * (1j * w * (1 + 1j / (w * r)) - 1j / (w * r * r))
        S = []
        for p, q in ((y[0], y[1]), (y[2], y[3])):
            al = np.linalg.solve(np.array([[u, np.conj(u)], [v, np.conj(v)]]), [p, q / math.sqrt(1 + b * b / r**4)])
            S.append(al[0] / al[1])
        return (S[0] - S[1]) / 2

    G = [geom(c) for c in (1e-3, 0.3)]
    share = [abs(over(g, 1.03)) ** 2 for g in G]
    late = []
    for w in (0.85, 1.03, 1.3, 3.0):
        d = [float(np.angle(over(g, w + 0.01) / over(g, w - 0.01))) / 0.02 for g in G]
        late.append(d[1] - d[0])
    ok = abs(share[0] - 0.991) < 0.004 and abs(share[1] - 0.999) < 0.004 and late[1] < 0 < late[0]
    return ok, (
        "over: %.3f without, %.3f beside 0.3 a; later by %.2f, %.2f, %.2f, %.2f clocks at colours 0.85, 1.03 (its own), "
        "1.3, 3.0: 0.20 is for short waves only" % (*share, *late)
    )


def k11(mut=False):
    """the still value round a hole, +v above, -v below, healing over c/2"""
    nx, nt, L, dl = 100, 50, 2.6, 0.5
    x, t = np.linspace(0, L, nx + 1), np.linspace(0, PI / 2, nt + 1)
    hx, ht, ix = x[1], t[1], np.arange((nx + 1) * (nt + 1)).reshape(nx + 1, nt + 1)
    P = lambda x, t: np.tanh(x) * np.cosh(x) ** 2 * np.cos(t) ** 2
    wx, wt = np.r_[0.5, np.ones(nx - 1), 0.5], np.r_[0.5, np.ones(nt - 1), 0.5]
    a = P((x[1:] + x[:-1])[:, None] / 2, t[None]) * wt * ht / hx
    b = P(np.maximum(x, hx / 4)[:, None], (t[1:] + t[:-1])[None] / 2) * wx[:, None] * hx / ht
    i = np.concatenate([ix[:-1].ravel(), ix[:, :-1].ravel()])
    j, w = np.concatenate([ix[1:].ravel(), ix[:, 1:].ravel()]), np.concatenate([a.ravel(), b.ravel()])
    n = ix.size
    K = coo_matrix((np.r_[w, w, -w, -w], (np.r_[i, j, i, j], np.r_[i, j, j, i])), shape=(n, n)).tocsc()
    X = np.maximum(x, hx / 4)[:, None]
    M = (P(X, t[None]) * np.cosh(X) ** 2 * wx[:, None] * wt * hx * ht).ravel()
    M = M + 1e-9
    u = np.tanh(np.sinh(x)[:, None] * np.sin(t)[None] / dl + (1e-3 if not mut else 1.0) * t).ravel()
    hold_ = np.zeros((nx + 1, nt + 1), bool)
    hold_[-1] = True
    if not mut:
        hold_[:, 0] = True
    f = np.where(~hold_.ravel())[0]
    for _ in range(60):
        g = K @ u + 2 * M * u * (u * u - 1) / dl**2
        A = K + coo_matrix((2 * M * (3 * u * u - 1) / dl**2, (range(n), range(n))), shape=(n, n)).tocsc()
        d = splu(A[f][:, f].tocsc()).solve(-g[f])
        u[f] += d
        if abs(d).max() < 1e-10:
            break
    v = u.reshape(nx + 1, nt + 1)[0]
    q = [float(np.interp(math.radians(k), t, v)) for k in (30, 45, 90)]
    return abs(q[0] - 0.77) < 0.02 and abs(q[2] - 0.98) < 0.01 and abs(v[0]) < 1e-9, (
        "on the face %.2f, %.2f, %.2f v at 30, 45, 90 degrees up, nought on the middle circle" % tuple(q))


def k12(mut=False):
    """the closed piece: what it weighs, how it falls, what it does for the ring"""
    R, P = 0.7, 1.25
    e = 8 * PI * quad(lambda r: r * r * math.sqrt(1 + (P * r / R**3) ** 2), 0, R)[0]
    bare = [e / PI**2 / v for v in LA]
    fall, size = [R * R / math.sqrt(m) for m in PIECE], [math.sqrt(m) for m in PIECE]
    fly = solve_ivp(lambda t, y: [y[1], -PIECE[0] / y[0] ** 3], (0, 15.7), [R, 0], rtol=1e-10).y[0, -1]
    rows = []
    for q in (2.0, 3.2):
        c = fit(3, 5, 5.3, "core", ratio=q if not mut else 0.05)
        mu = math.sqrt(c.core / PI**2 / LA[0] / q)
        rows.append((mu, q * mu, hold(c)[0]))
    s = (PIECE[0] - rows[0][0]) / (rows[1][0] - rows[0][0])
    m, h = (rows[0][i] + s * (rows[1][i] - rows[0][i]) for i in (1, 2))
    alone = math.sqrt(fit(3, 5, 5.3, "pair").pair / PI**2 / LA[0])
    ok = abs(bare[0] - 8.1e-9) < 2e-10 and fly < 0.1 and -0.15 < h < -0.05 and 0.75 < m / alone < 0.87
    return ok, (
        "bare %.1e, %.1e E; falls in %.1f, %.1f clocks to a hole %.4f, %.4f a wide; ring %.2e E with it, %.2e without; "
        "the tube still misses %.2f s a" % (*bare, *fall, *size, m, alone, -h)
    )


def k13(mut=False):
    """how fast that hole slips off"""
    out = []
    for (p, q, D), m in (((2.0, 6.4, 5.6), (3.5e-3, 1.4e-4)), ((1.05, 2.5, 4.45), (7.3e-4, 2.9e-5))):
        c = fit(p, q, D, "pair")
        _, S, Y = c.solve()
        r, z = Y[:, 0], Y[:, 1]
        w = np.maximum(c.nn(r)[0] * r * r * np.gradient(r), 0)
        w, y = w / w.sum(), 1 / (r * r + z * z)
        side = 2 * float((w * (y**2 - 4 / 3 * r * r * y**3)).sum())
        way = 2 * float((w * (y**2 - (4 if not mut else 8) * z * z * y**3)).sum())
        out.append((side, way, *(1 / math.sqrt(-min(side, way) * v) for v in m)))
    ok = out[0][0] < 0 < out[0][1] and out[1][1] < 0 < out[1][0] and all(abs(3 * o[0] + o[1]) < 1e-9 for o in out)
    return ok, "ring at 4.2 a: sideways, %.0f, %.0f clocks; at 1.7 a along the depth, %.0f, %.0f" % (
        *out[0][2:], *out[1][2:])


CHECKS = [("K%d" % (i + 1), f) for i, f in enumerate((k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11, k12, k13))]


def main():
    mut, bad, t0 = "--mutants" in sys.argv, 0, time.time()
    for name, f in CHECKS:
        t1 = time.time()
        try:
            ok, note = f(mut)
        except Exception as x:                                       # a crash is no catch
            ok, note = mut, "crashed: %r" % x
        good = (not ok) if mut else ok
        bad += not good
        print("%-4s%s %s" % (name, ("caught" if good else "MISSED") if mut else ("ok " if good else "BAD"),
                             "" if mut and good else note), "[%.1f s]" % (time.time() - t1), flush=True)
    print("%d of %d %s, %.0f s" % (len(CHECKS) - bad, len(CHECKS), "mutants caught" if mut else "checks pass",
                                   time.time() - t0))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
