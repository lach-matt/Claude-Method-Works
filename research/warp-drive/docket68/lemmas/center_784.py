#!/usr/bin/env python3
"""center_784.py -- what keeps the tube in the middle of its ring of weight (item 784).  Page: CENTER-784.md.

Own code from the laws; nothing of the record's scripts is imported.  Units: a = 1 the throat's radius, c = 1, s = 1
half a plane's push; F in s a^2, holds K in s a (force = -K x shift; over nought: held), rates in c/a.
b: the lines' field in the throat over the plane's own scale.  Pairs: smallest and largest l.
The neck: r = 1 + x^2, T sin(psi) = T(1) + (pull inside r).  676's law: T = sqrt(r^4 + b^2); plain: r^2 + b^2/(2 r^2).
Its second change is written out in u (the sheet's normal shift), chi (the lines' stream: a patch loses L chi of its
lines), eta and zeta (shift of a solid body along the sheet).  A tie of the lines to the stuff: chi = 0 there.
  exact:    C2, C5's sign, C8, C10's sums, C12's odd count.
  computed: C1, C3 to C7, C9 to C13.    estimate: C5's stiffness, C6's squeeze, C11, C12's loss, C14.
  read:     l, r_h, the shortest writes (record); missing holds of CHECK-LINKS-781.md, compared in C1.
  recalled: the law for gravity's waves in five dimensions (C12).
  assumed:  thin sheets, Einstein's law at first order in weights, weights kept at their distance by something else,
            a lone solid with one stiffness, its own squeeze left out of C5; the gap at rest held far out.
Run: python3 center_784.py [--selftest | --mutants]
"""

import math
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")

import numpy as np
from scipy.linalg import eigh, solve_banded

PI, HB, C, GN, MU0 = math.pi, 1.054571817e-34, 299792458.0, 6.6743e-11, 4e-7 * math.pi
ELL, A0, WRITE = (0.667e-9, 10.607e-6), (8.5e-18, 2.1e-16), (4e19, 9e20)
LA = [l / a for l, a in zip(ELL, A0)]  # E = pi^2 LA s a^3
S0 = [3 * C**4 / (8 * PI * GN * l * l) for l in ELL]
SS = [s * a**4 / HB / C for s, a in zip(S0, A0)]
THIN, WIDE, FAR = (1.7, 0.5), (3.16, 0.84), (4.2, 1.1)


# ------------------------------------------------------------------------------ the neck on one sheet
def bell(q):
    return lambda r: np.exp(-(((r - q[0]) / q[1]) ** 2) / 2), lambda r: -(r - q[0]) / q[1] ** 2 * np.exp(
        -(((r - q[0]) / q[1]) ** 2) / 2
    )


def shell(p, q):
    k = PI / (q - p)
    on = lambda r: (r > p) & (r < q)
    return lambda r: on(r) * np.sin(k * (r - p)) ** 2, lambda r: on(r) * k * np.sin(2 * k * (r - p))


def waist(r):
    """even through the waist, out to 1.2 a: density in dr, and its slope"""
    y = np.clip((r - 1.2) / 0.1, -300, 300)
    s = 0.5 * (1 - np.tanh(y))
    return r * r * s, 2 * r * s - 5 * r * r / np.cosh(y) ** 2


class Sheet:
    def __init__(s, b, n=240, R=400.0, law="676"):
        x = np.sinh(3.2 * np.linspace(0, 1, n + 1)) / math.sinh(3.2) * math.sqrt(R - 1)
        s.b, s.n, s.R, s.law, s.x = b, n, R, law, x
        s.rn, s.xm = 1 + x * x, (x[1:] + x[:-1]) / 2
        s.r, s.dr, s.dx = 1 + s.xm**2, np.diff(s.rn), np.diff(x)
        t = (lambda r: np.sqrt(r**4 + b * b)) if law == "676" else (lambda r: r * r + b * b / 2 / r**2)
        s.T, s.c0 = t(s.r), float(t(1.0))
        s.Tr = 2 * s.r**3 / s.T if law == "676" else 2 * s.r - b * b / s.r**3

    def rise(s, f):
        c = s.c0 + np.cumsum(f * s.dr) - f * s.dr + f * (s.r - s.rn[:-1])
        w = s.T**2 - c * c
        if (w <= 0).any():
            return 1e3, None, None
        d = c / np.sqrt(w) * 2 * s.xm * s.dx
        return 2 * (d.sum() + (s.c0 + (f * s.dr).sum()) / s.R), np.cumsum(d) - d / 2, c

    def fit(s, h, D0):
        lo, hi = 0.0, 1.0
        while s.rise(hi * h)[0] < D0:
            hi *= 1.6
        for _ in range(48):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if s.rise(m * h)[0] < D0 else (lo, m)
        return lo

    def done(s, f, fr, fz):
        s.f, s.fr, s.fz = f, fr, fz
        s.D0, s.z, s.c = s.rise(f)
        s.sn = s.c / s.T
        s.cs = np.sqrt(np.maximum(1 - s.sn**2, 1e-14))
        s.k2 = s.sn / s.r
        s.k1 = (f - s.sn * s.Tr) / s.T
        s.h = s.dr / s.cs
        s.F = 4 * PI * (f * s.dr).sum()
        return s

    def node(s, r):
        return int(np.argmin(abs(s.rn - r)))


def dead(b, D0, spot, mix=0.0, n=240, law="676"):
    """a pull that keeps its place and strength; mix: so much of it, beside the rest, at the waist; D0 = 0: no pull"""
    s = Sheet(b, n, law=law)
    g, dg = spot[0](s.r), spot[1](s.r)
    if mix:
        w, dw = waist(s.r)
        k = mix * (g * s.dr).sum() / (w * s.dr).sum()
        g, dg = g + k * w, dg + k * dw
    P = s.fit(g, D0) if D0 else 0.0
    s.g, s.P = g, P
    return s.done(P * g, P * dg, 0 * g)


# ------------------------------------------------------------------------------ weights on both sheets
def leg(l, z):
    """Legendre's second function of degree l and two slopes, z over 1"""
    z = np.maximum(z, 1 + 1e-12)
    w = np.sqrt(z * z - 1)

    def q(l):
        if l == 0:
            return 0.5 * np.log((z + 1) / (z - 1))
        top, out = np.minimum(40.0, 36.0 / (l + 1) + np.log(2 / np.minimum(w, 1) + 1) + 1), 0
        for i in range(81):
            out = out + (0.5 if i in (0, 80) else 1.0) / 80 * top * (z + w * np.cosh(i / 80 * top)) ** (-(l + 1.0))
        return out

    a = q(l)
    d = -1 / (z * z - 1) if l == 0 else l * (z * a - q(l - 1)) / (z * z - 1)
    return a, d, (l * (l + 1) * a - 2 * z * d) / (z * z - 1)


def kern(l, r, q, D):
    """part of degree l of 1/(distance^2), and its two slopes in D"""
    A, B = r * r + q * q + D * D, 2 * r * q
    a, d, e = leg(l, A / B)
    return a / B, 2 * D * d / B**2, 2 * d / B**2 + 4 * D * D * e / B**3


def weights(b, D0, ring, n=160):
    """weights kept at their distance, alike on both sheets, each drawn by the other's as E1 E2 a^2/(E D^3)"""
    s = Sheet(b, n)
    g, dg = (q(s.r) for q in bell(ring))
    w, z = g * s.dr, 1.5 * np.log(s.r + 0.01) + 0.1
    for _ in range(200):
        h = -g * (kern(0, s.r[:, None], s.r[None], z[:, None] + z[None])[1] @ w)
        P = s.fit(h, D0)
        y = s.rise(P * h)[1]
        far, z = abs(y - z).max(), 0.5 * (y + z)
        if far < 1e-7:
            break
    D, e = z[:, None] + z[None], 1e-4
    _, kD, kDD = kern(0, s.r[:, None], s.r[None], D)
    kr = kern(0, s.r[:, None] * (1 + e), s.r[None], D)[1] - kern(0, s.r[:, None] * (1 - e), s.r[None], D)[1]
    kr = kr / (2 * e * s.r[:, None])
    s.g, s.P, s.w, s.D = g, P, w, D
    s.done(P * h, -P * (dg * (kD @ w) + g * (kr @ w)), -P * g * (kDD @ w))
    s.M2 = 8 * PI * P * w.sum() ** 2
    s.m = [math.sqrt(s.M2 / L) / PI for L in LA]  # on each sheet, in E
    s.gapz = s.z[:, None] - s.z[None]
    return s


def own(s, l):
    """1/(distance^2) between weights on one sheet, part of degree l; a place's own cell averaged"""
    d2 = s.gapz**2 + np.diag((s.h * math.exp(-1.5)) ** 2)
    return leg(l, (s.r[:, None] ** 2 + s.r[None] ** 2 + d2) / (2 * s.r[:, None] * s.r[None]))[0] / (
        2 * s.r[:, None] * s.r[None]
    )


# ------------------------------------------------------------------------------ second change
def hess(s, l, answer=False, loose=False, same=True):
    """W = q H q/2 for each unit of the shape's square, alike on both sheets, q = (u, chi) at the nodes.
    answer: weights draw as the gap says; loose: each weight goes along with its line; same: with their draw on
    their own sheet"""
    n, N, r, T, b, k1, k2, h, L, I = s.n, s.n + 1, s.r, s.T, s.b, s.k1, s.k2, s.h, l * (l + 1.0), np.arange(s.n)
    if s.law == "676":
        n1 = 2 * (k1 * T**2 + 2 * k2 * r**4)
        uu = (r**4 * (k1**2 + 6 * k2**2 + 8 * k1 * k2 + L / r**2) + (b * k1) ** 2) / T - n1**2 / 4 / T**3
        uf, ff, tt = 2 * k1 * b / T - n1 * b / 2 / T**3, r**4 / T**3, r * r / T
    else:
        uu = 2 * r * r * (k2**2 + 2 * k1 * k2) + (b / r) ** 2 * (3 * k2**2 - 2 * k1 * k2)
        uu = uu + L * (1 - b * b / 2 / r**4)
        uf, ff, tt = b / r**2 * (k1 - 2 * k2), 1 / r**2, 1.0 + 0 * r
    uu = uu - (k1 * s.f + s.sn * s.fr - s.cs * s.fz)
    H, U, d = np.zeros((2 * N, 2 * N)), (0.5, 0.5), (-1 / h, 1 / h)

    def add(p, q, X, Y, co):
        for i in (0, 1):
            for j in (0, 1):
                np.add.at(H, (p + I + i, q + I + j), co * X[i] * Y[j])

    add(0, 0, U, U, h * uu)
    add(0, 0, d, d, h * T)
    H[n, n] += s.R * (l + 1)
    if l:
        add(0, N, U, U, -h * L * uf)
        add(N, 0, U, U, -h * L * uf)
        add(N, N, U, U, h * L * L * ff)
        add(N, N, d, d, h * L * tt)
    if answer:
        kl, kD, kDD = kern(l, r[:, None], r[None], s.D)
        V = np.zeros((n, 2 * N))
        V[I, I] = V[I, I + 1] = 0.5
        G = (s.g * h)[:, None] * V
        H -= s.P * G.T @ kDD @ G
        if loose:
            M = np.zeros((n, 2 * N))
            M[I, N + I] = M[I, N + I + 1] = 0.5
            M = (-L / b * s.w)[:, None] * M
            H -= s.P * M.T @ (kl + own(s, l) if same else kl) @ M
            fg = np.divide(s.f, s.g, out=np.zeros(n), where=s.g > 1e-12)
            X = -M.T @ ((fg / s.cs)[:, None] * V) + s.P * M.T @ kD @ G
            H += X + X.T
    return H


def kept(s, l, tied=()):
    N, t = s.n + 1, set(tied)
    return list(range(N)) + ([N + i for i in range(s.n) if i not in t] if l else [])


def side(s, tied=(), H=None):
    """hold against moving the neck off, both sheets, s a.  tied: nodes where the lines are frozen into stuff"""
    k = kept(s, 1, tied)
    A = (hess(s, 1) if H is None else H)[np.ix_(k, k)]
    e = np.zeros(len(k))
    e[0] = 1
    return 8 * PI / 3 / float(np.linalg.solve(A, e)[0])


def low(s, l, tied=(), H=None, clamp=None):
    """lowest rate^2 with the sheets' and lines' inertia: its sign tells whether a shake grows"""
    H, N, L = hess(s, l) if H is None else H, s.n + 1, l * (l + 1.0)
    m = np.zeros(2 * N)
    for off, v in ((0, s.h * s.T / 2), (N, s.h * max(L, 1) / s.r**2 / 2)):
        m[off : off + s.n] += v
        m[off + 1 : off + N] += v
    k = kept(s, l, tied)
    q = 1 / np.sqrt(m[k])
    return float(eigh(H[np.ix_(k, k)] * q[:, None] * q[None], eigvals_only=True, subset_by_index=[0, 0])[0])


def body(s, ring, x=1.2):
    return [i for i in range(s.n) if abs(s.rn[i] - ring[0]) < x * ring[1]]


def one_side(s, tied, answer=True):
    """the same hold with the lines tied on our sheet only: both sheets, joined at the throat"""
    n, N = s.n, s.n + 1
    H, tot = hess(s, 1), 4 * N - 2
    p, q = np.arange(2 * N), np.r_[0, 2 * N + np.arange(n), N, 2 * N + n + np.arange(n)]
    A = np.zeros((tot, tot))
    A[np.ix_(p, p)] += H
    A[np.ix_(q, q)] += H
    if answer:
        V, I = np.zeros((n, N)), np.arange(n)
        V[I, I] = V[I, I + 1] = 0.5
        G = (s.g * s.h)[:, None] * V
        X = -s.P * G.T @ kern(1, s.r[:, None], s.r[None], s.D)[2] @ G
        A[np.ix_(p[:N], q[:N])] += X
        A[np.ix_(q[:N], p[:N])] += X.T
    out = {p[N + n], q[N + n]} | {p[N + i] for i in tied}
    k = [i for i in range(tot) if i not in out]
    e = np.zeros(len(k))
    e[0] = 1
    return 4 * PI / 3 / float(np.linalg.solve(A[np.ix_(k, k)], e)[0])


def solid(s, stiff, box, H=None, held=True, bulk=1.0):
    """hold of a solid that fills box = (r1, r2) on each sheet, shear stiffness stiff (s), its own middle kept in
    place (held) or free to follow; lines not tied"""
    n, N, L, I = s.n, s.n + 1, 2.0, np.arange(s.n)
    A = np.zeros((4 * N + 1, 4 * N + 1))
    A[: 2 * N, : 2 * N] = hess(s, 1) if H is None else H
    on = ((s.r > box[0]) & (s.r < box[1])) * 1.0

    def row(u=0.0, e=0.0, de=0.0, z=0.0, dz=0.0):
        M = np.zeros((n, 4 * N + 1))
        for off, v, d in ((0, u, 0.0), (2 * N, e, de), (3 * N, z, dz)):
            M[I, off + I] += v / 2 - d / s.h
            M[I, off + I + 1] += v / 2 + d / s.h
        return M

    way, rnd, lob = row(u=s.k1, de=1.0), row(u=s.k2, e=s.cs / s.r), row(z=1 / s.r)
    slant, w = row(e=1 / s.r, z=-s.cs / s.r, dz=1.0), s.r**2 * s.h * on
    all3 = way + 2 * rnd - L * lob
    q = lambda X, Y, k: k * X.T @ (w[:, None] * Y)
    A += q(way, way, 2 * stiff) + q(slant, slant, stiff * L) + q(rnd, rnd, 4 * stiff)
    A += q(lob, lob, 2 * stiff * L * (L - 1)) - q(rnd, lob, 2 * stiff * L) - q(lob, rnd, 2 * stiff * L)
    A += q(all3, all3, bulk * stiff)
    v = (row(u=s.sn, e=s.cs, z=2.0) * w[:, None]).sum(0) / w.sum()
    A[4 * N], A[:, 4 * N] = 1e3 * v, 1e3 * v
    nod = [i for i in range(N) if (i < n and on[i]) or (i and on[i - 1])]
    k = kept(s, 1) + [2 * N + i for i in nod] + [3 * N + i for i in nod] + ([4 * N] if held else [])
    e = np.zeros(len(k))
    e[0] = 1
    return 8 * PI / 3 / float(np.linalg.solve(A[np.ix_(k, k)], e)[0])


def least(f, lo, hi, n=16):
    """smallest x for which f(x) is over nought, by halving on a log scale"""
    for _ in range(n):
        m = math.sqrt(lo * hi)
        lo, hi = (lo, m) if f(m) > 0 else (m, hi)
    return hi


# ------------------------------------------------------------------------------ checks
def c1(mut=False):
    """the neck itself, and the record's missing holds"""
    want = {(1.2, 2.2): (15, 0.45), (1.5, 4.0): (0.84, 0.035), (2.0, 4.3): (0.35, 0.012), (3.0, 5.0): (0.09, 0.002)}
    free = [abs(side(dead(1.25, 0, bell(WIDE), n=n))) for n in (200, 400)]
    got = {q: [-side(dead(1.25, D, shell(*q), n=400)) for D in (8.4, 4.6)] for q in want}
    gap = dead(1.25, 0, bell(WIDE), n=400).D0
    k = 1.3 if mut else 1.0
    ok = all(abs(got[q][0] * k / want[q][0] - 1) < 0.06 and got[q][1] > 0 for q in want)
    ok = ok and free[1] < 0.3 * free[0] < 3e-3 and abs(gap / (2.622 * math.sqrt(1 + 1.25**2)) - 1) < 1e-3
    return ok, "no pull: level (%.0e, %.0e with twice the steps), gap %.3f. Missing hold at 8.4 and 4.6: %s" % (
        *free, gap, "; ".join("%s %.3g, %.2g" % (q, *got[q]) for q in want))  # fmt: skip


def c2(mut=False):
    """a pole in a hollow ball that keeps its lines, flat sheet: closed form against the field itself; any frozen loop
    only adds.  Energy b^2/R (2 pi)(x/(1-x) - ln(1-x)), x = (d/R)^2, so K = 8 pi b^2/R^3 a sheet, and it never ends"""
    out = []
    for d in (0.1, 0.4, 0.7):
        n, g = 400, np.polynomial.legendre.leggauss(80)
        rad = np.linspace(0, 1, n + 1)
        r = (rad[1:] + rad[:-1]) / 2
        A = [(l + 1) / l * d**l for l in range(1, 60)]  # correction: sum A_l r^l P_l, b = R = 1
        E = 0.0
        P = [np.polynomial.legendre.Legendre.basis(l)(g[0]) for l in range(60)]
        # cross and own energy by surface terms: W = 1/2 int over the ball of (pole + fix)^2 - pole^2 alone in the middle
        phi_fix = sum(A[l - 1] * P[l] for l in range(1, 60))
        phi_pole = 1 / np.sqrt(1 + d * d - 2 * d * g[0])
        # 1/2 [charge x fix at the pole, twice] - 1/2 [flux 1 x potential at the wall] + the same with no shift
        at = sum(A[l - 1] * d**l for l in range(1, 60))
        E = 0.5 * (4 * PI * at) - 0.5 * 2 * PI * (g[1] * (phi_fix + phi_pole)).sum() + 0.5 * 4 * PI
        x = d * d
        out.append(E / (2 * PI * (x / (1 - x) - math.log(1 - x))))
    rng, worst = np.random.default_rng(1), 1.0
    for _ in range(200):
        X = rng.normal(size=(5, 5))
        ind, G = X @ X.T + 0.1 * np.eye(5), rng.normal(size=(5, 3))
        worst = min(worst, np.linalg.eigvalsh(G.T @ np.linalg.solve(ind, G) * (1 if not mut else -1))[0])
    ok = all(abs(q - 1) < 1e-6 for q in out) and worst > -1e-12
    return ok, "energy by the field over the closed form: %s; frozen loops never take hold away (least %.1e of 200)" % (
        ", ".join("%.6f" % q for q in out), worst)  # fmt: skip


def c3(mut=False):
    """frozen lines on the real neck"""
    tab, rows = {}, []
    for law, b in (("676", 1.0), ("676", 1.25), ("676", 1.4), ("plain", 1.25)):
        s = dead(b, 0, bell(WIDE), n=400, law=law)
        for R in (1.5, 2.0, 3.0, 4.0, 6.0, 8.0):
            i = s.node(R)
            tab[law, b, R] = side(s, (i,)) * (s.rn[i] / R) ** 3
        rows.append("%s b=%.2f: %s" % (law, b, ", ".join("%.3g" % tab[law, b, R] for R in (1.5, 2, 3, 4, 6, 8))))
    far = [tab[k, 1.25, 8.0] / (16 * PI * 1.25**2 / 8**3 * (1 if not mut else 2)) for k in ("676", "plain")]
    ok = all(abs(q - 1) < 0.03 for q in far) and min(tab.values()) > 0
    ok = ok and all(tab["676", x, 3.0] < tab["676", y, 3.0] for x, y in ((1.0, 1.25), (1.25, 1.4)))
    near = tab["676", 1.25, 2.0] / (16 * PI * 1.25**2 / 8)
    ok = ok and 0.5 < near < 0.7
    return ok, ("hold of frozen lines at R = 1.5, 2, 3, 4, 6, 8: %s. Of 16 pi b^2/R^3: %.2f at 2, %.3f and %.3f at 8"
                % ("; ".join(rows), near, *far))  # fmt: skip


def c4(mut=False):
    """against pulls that don't answer; and how small a share of the tie does"""
    rows, ok = [], True
    for q in ((1.2, 2.2), (1.5, 4.0), (2.0, 4.3), (3.0, 5.0), (4.0, 8.0)):
        r = []
        for D in (4.6, 5.3, 8.4):
            s = dead(1.25, D, shell(*q), n=480)
            i = s.node(sum(q) / 2)
            full = [j for j in range(s.n) if q[0] < s.rn[j] < q[1]]
            r.append((side(s), side(s, (i,) if not mut else ()), side(s, full)))
        ok = ok and all(x[2] > 0 for x in r) and (r[2][1] > 0 or q[0] < 1.3) and r[0][1] > 0 and r[1][1] > 0
        rows.append("%.1f-%.1f: %s" % (*q, ", ".join("%.2g>%.2g>%.2g" % x for x in r)))
    return ok, "no tie > tied at the middle > tied all through, gaps 4.6, 5.3, 8.4. " + "; ".join(rows)


def c5(mut=False):
    """a stiff body holds by its shape alone.  Exact: from the throat to the body the sheet is a free neck, and its one
    level shake there, the bodily one, has no node, so a clamp at the body's rim can only lift it"""
    free = dead(1.25, 0, bell(WIDE))
    follow = solid(free, 100.0, (2.0, 4.3), held=False)
    node = float((free.sn > 0).all())
    rows, ok = [], follow < 0.01 and node == 1
    for q in ((1.2, 2.2), (1.5, 4.0), (2.0, 4.3), (3.0, 5.0)):
        r = []
        for D in (5.3, 8.4):
            s = dead(1.25, D, shell(*q), n=200)
            r += [least(lambda m: solid(s, m, q), 1e-3, 1e3), solid(s, 1e5 if not mut else 1e-6, q)]
        flow = solid(s, 1e-6, q, bulk=1e8)  # no shear stiffness, only against being squeezed
        ok = ok and r[1] > 0 and r[3] > 0 and r[0] < 1.5 and r[2] < 6
        ok = ok and flow < 0
        rows.append("%.1f-%.1f: %.2g, %.2g (rigid %.3g, %.3g; a fluid %.2g)" % (*q, r[0], r[2], r[1], r[3], flow))
    say = "free to follow: level (%.0e). Least shear stiffness in s at gaps 5.3, 8.4: %s"
    return ok, say % (follow, "; ".join(rows))


def squeeze(s, ring):
    """what the ball has to bear: 3 int P dV = its own draw's part + what draws it to the throat (virial)"""
    V = 4 * PI * s.P * (s.w @ own(s, 0) @ s.w) / 2
    slope = s.sn / s.cs
    vol = 4 * PI * (s.r**2 * s.h * (abs(s.r - ring[0]) < 1.2 * ring[1])).sum()
    return (2 * V + 4 * PI * (s.f * slope * s.r * s.dr).sum()) / 3 / vol, 8 * PI * (s.f * slope * s.dr).sum(), vol


def edge(b, ring, n=110):
    """largest rest gap at which the neck stands in the round under weights that answer"""
    lo, hi = 2.622 * math.sqrt(1 + b * b) + 0.1, 9.0
    for _ in range(7):
        m = (lo + hi) / 2
        s = weights(b, m, ring, n)
        lo, hi = (m, hi) if low(s, 0, H=hess(s, 0, True)) > -1e-6 else (lo, m)
    return lo


def shuts(b, snap=2.9):
    """least rest gap from which it shuts by itself once let go (WIDTH-781.md, 2)"""
    return 2.622 * math.sqrt(1 + b * b) * math.sqrt((snap + 1 / snap) / (b + 1 / b))


def stray(b, D, ring, snap=1.4, n=110):
    """lines and rest gap kept, how far each sheet's weight may be off: up, till no still neck is left; down, till the
    lines' field in the throat reaches snap.  And how much the weight asked grows for 1 in 100 more of rest gap"""

    def ask(x, D):
        return math.sqrt(weights(b / x**2, D / x, (ring[0] / x, ring[1] / x), n).M2 * x**5)

    one = ask(1.0, D)
    up = max(ask(x, D) for x in (1.0, 1.02, 1.04, 1.06, 1.08, 1.1)) / one - 1
    return up, 1 - ask(math.sqrt(b / snap), D) / one, ask(1.0, 1.01 * D) / one - 1


def c6(mut=False):
    """weights on both sheets: is there a place where it shuts by itself, stands in the round and is held sideways?"""
    rows, wide, ok = [], [], True
    for b in (1.25, 1.4):
        for ring in (THIN, (2.6, 0.7), WIDE, FAR, (6.0, 1.5)):
            lo, hi = shuts(b), edge(b, ring)
            s = weights(b, max(lo, (lo + hi) / 2), ring)
            H = hess(s, 1, True)
            k = side(s, H=H), side(s, (s.node(ring[0]),), H), side(s, body(s, ring), H)
            if mut:
                k = (k[0], k[0], k[0])
            box = lambda x: (max(1.02, ring[0] - x * ring[1]), ring[0] + x * ring[1])
            mu = [least(lambda m: solid(s, m, box(x), H), 0.03, 300, 9) for x in (1.2, 2.0)]
            P, _, vol = squeeze(s, ring)
            rho = [m * PI**2 * L / vol for m, L in zip(s.m, LA)]
            wide.append(hi - lo)
            ok = ok and k[0] < 0 and (ring == THIN or k[2] > 0) and (ring[0] < 3 or k[1] > 0)
            rows.append(
                "b=%.2f ring %.1f: %.2f to %.2f; at %.2f F %.0f, %.1e/%.1e E a sheet, hold %.2f, tied %.2f to %.2f,"
                " stiffness %.0f or, reaching in to %.1f, %.1f; squeeze %.2f, packed %.0e/%.0e"
                % (b, ring[0], lo, hi, s.D0, s.F, *s.m, *k, mu[0], box(2.0)[0], mu[1], P, *rho)
            )
    ok = ok and max(wide[0], wide[1], wide[5]) < 0 < wide[6] and wide[3] > 0.4 and wide[8] > 0.9
    for D, ring in ((5.6, FAR), (5.6, (6.0, 1.5))):
        x = stray(1.25, D, ring)
        ok = ok and 0 <= x[0] < 0.02 and 0 < x[1] < 0.03
        rows.append("b=1.25 ring %.1f gap %.1f: weight may be %.1f in 1,000 too much, %.1f too little; 1 in 100 more gap"
                    " asks %.1f in 100 more" % (ring[0], D, 1e3 * x[0], 1e3 * x[1], 100 * x[2]))  # fmt: skip
    return ok, "\n      ".join(["rest gaps, from where it shuts by itself to where it stands in the round"] + rows)


def c7(mut=False):
    """loose weights, each tied to its own line; a tie on our plane only; ball to ball"""
    rows, ok = [], True
    for b, D, ring in ((1.25, 5.3, WIDE), (1.4, 6.0, FAR)):
        s = weights(b, D, ring)
        off = [low(s, l, H=hess(s, l, True, not mut)) for l in range(1, 6)]
        cross = [low(s, l, H=hess(s, l, True, True, False)) for l in range(1, 6)]
        firm = [low(s, l, body(s, ring), hess(s, l, True)) for l in range(1, 6)]
        one = one_side(s, body(s, ring)), one_side(s, (s.node(ring[0]),))
        x, lat = np.polynomial.legendre.leggauss(24), 0.0
        for c, w in zip(*x):
            q = s.r[:, None] ** 2 + s.r[None] ** 2 - 2 * s.r[:, None] * s.r[None] * c
            lat = lat + w / 2 * (6 / (q + s.D**2) ** 2 - 8 * q / (q + s.D**2) ** 3)
        lat = 4 * PI / 3 * s.P * float(s.w @ lat @ s.w)
        A, B = hess(s, 2, True), hess(s, 2, True, True)
        lo, hi = 1e-4, 1.0
        for _ in range(10):
            m = math.sqrt(lo * hi)
            lo, hi = (m, hi) if low(s, 2, H=A + m * (B - A)) > 0 else (lo, m)
        same = abs(one_side(s, ()) / side(s, H=hess(s, 1, True)) - 1)
        ok = ok and all(x < 0 for x in off) and cross[0] < 0 < min(cross[2:]) and min(firm) > 0 and one[0] > 0
        ok = ok and lat > 0 and same < 1e-6
        rows.append("b=%.2f gap %.1f ring %.1f: loose, 1 to 5 lobes %s (without their draw on their own sheet %s; two"
                    " lobes would stand at %.2f of their draw); as one body %s; tied on our plane only %.2f all"
                    " through, %.2f thin; ball keeps to ball with %.1f"
                    % (b, D, ring[0], ", ".join("%.0f" % x for x in off), ", ".join("%.2g" % x for x in cross), lo,
                       ", ".join("%.0e" % x for x in firm), *one, lat))  # fmt: skip
    return ok, "lowest rate^2 (sign only). " + "\n      ".join(rows)


def c8(mut=False):
    """stuff that lies evenly round the neck and whose energy goes as (lines)^p: mean of |R - d|^(-2p)"""
    x, w = np.polynomial.legendre.leggauss(60)
    d, out = 0.02, {}
    for p in (0.25, 0.5, 1.0, 1.5, 2.0):
        m = float((w * (1 + d * d - 2 * d * x) ** (-p)).sum() / 2)
        out[p] = (m - 1) / d**2 / ((2 * p * (2 * p - 1) / 6) if p != 0.5 else 1)
    even = float((w * (1 + 0.09 - 0.6 * x) ** (-2.0)).sum() / 2) * (1 - 0.09) ** 2
    ok = all(abs(out[p] - 1) < 2e-3 for p in out if p != 0.5) and abs(out[0.5]) < 1e-9 and abs(even - 1) < 1e-12
    if mut:
        ok = ok and abs(out[0.5]) > 1e-3
    return ok, ("second change over p(2p-1)/3: %s; p = 1/2: %.0e. Mean field^2 over a sphere x (R^2-d^2)^2: %.12f"
                % (", ".join("%.4f" % out[p] for p in out if p != 0.5), out[0.5], even))  # fmt: skip


def loops(N, th, wire=0.05, m=120, pw=2):
    """share of a whole ball's hold in the three directions from N closed rings that keep their count of lines"""
    e = np.eye(3)
    ds = {1: e[2:], 2: np.array([e[2], -e[2]]), 3: e, 6: np.vstack([e, -e]),
          4: np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1.0]]) / math.sqrt(3)}[N]  # fmt: skip
    t, P, Q = 2 * PI * (np.arange(m) + 0.5) / m, [], []
    for d in ds:
        a = np.cross(d, [0.3, 0.5, 0.81])
        a /= np.linalg.norm(a)
        c = np.cross(d, a)
        P.append(math.cos(th) * d + math.sin(th) * (np.cos(t)[:, None] * a + np.sin(t)[:, None] * c))
        Q.append(math.sin(th) * (-np.sin(t)[:, None] * a + np.cos(t)[:, None] * c) * 2 * PI / m)
    M = np.zeros((len(ds), len(ds)))
    for i in range(len(ds)):
        for j in range(len(ds)):
            gap = np.linalg.norm(P[i][:, None] - P[j][None], axis=2) if i != j else 1.0
            M[i, j] = (Q[i] @ Q[j].T / gap).sum() / 4 / PI if i != j else math.sin(th) * (math.log(8 / wire) - 2)
    G = 2 * PI * math.sin(th) ** pw * ds
    return np.linalg.eigvalsh(G.T @ np.linalg.solve(M, G)) / 8 / PI


def c9(mut=False):
    """must the ball be whole?"""
    sets = ((1, 50), (2, 45), (3, 45), (4, 50), (6, 42), (6, 20))
    t = {k: loops(k[0], math.radians(k[1]), pw=2 if not mut else 1) for k in sets}
    ok = t[1, 50][1] < 1e-9 and t[2, 45][1] < 1e-9 < t[3, 45][0] and 0.2 < t[4, 50][0] < 0.45 and 0.2 < t[6, 42][0] < 0.5
    ok = ok and t[6, 20][0] < 0.1
    return ok, "share of the hold, three directions: " + "; ".join(
        "%d rings at %d deg %s" % (*k, " ".join("%.2f" % abs(x) for x in v)) for k, v in t.items()
    )


def passes(y, R, w=1.03, kind=1):
    """share of a wave with one lobe that gets out through a thin ball whose tie gives y/(1+y) of the hold"""
    x, g = w * R, 3 * y / R
    a, da = np.exp(1j * x) * (1 + 1j / x), np.exp(1j * x) * (1j - 1 / x - 1j / x**2) * w
    if kind == 1:
        M, v = np.array([[a, -np.conj(a)], [da - g * a, -np.conj(da)]]), np.array([a, da])
    else:
        M, v = np.array([[da, -np.conj(da)], [a + g / w**2 * da, -np.conj(a)]]), np.array([da, a])
    t, back = np.linalg.solve(M, v)
    return abs(t) ** 2, abs(back) ** 2


def spread_pass(k0, ring, w=1.03, n=4000, far=30.0):
    """the same for a tie k0 x (the weight's own spread): u'' = (2/r^2 + k - w^2) u, followed inward from far"""
    r, g = np.linspace(far, 1.0, n + 1), bell(ring)[0]
    h, x = r[1] - r[0], w * far
    y = np.array([np.exp(1j * x) * (1 + 1j / x), np.exp(1j * x) * (1j - 1 / x - 1j / x**2) * w])
    f = lambda r, y: np.array([y[1], (2 / r**2 + k0 * g(r) - w * w) * y[0]])
    for q in r[:-1]:
        a = f(q, y)
        b = f(q + h / 2, y + h / 2 * a)
        c = f(q + h / 2, y + h / 2 * b)
        y = y + h / 6 * (a + 2 * b + 2 * c + f(q + h, y + h * c))
    a, da = np.exp(1j * w) * (1 + 1j / w), np.exp(1j * w) * (1j - 1 / w - 1j / w**2) * w
    out, back = np.linalg.solve(np.array([[a, np.conj(a)], [da, np.conj(da)]]), y)
    return 1 / abs(out) ** 2, abs(back / out) ** 2


def c10(mut=False):
    """a tie that holds also shades: the README's colour, and ordinary light"""
    rows, ok = [], True
    for b, D, ring in ((1.25, 5.3, WIDE), (1.4, 5.8, WIDE), (1.25, 5.6, FAR), (1.4, 6.2, FAR), (1.4, 6.8, (6.0, 1.5))):
        s = weights(b, D, ring)
        H, N, I = hess(s, 1, True), s.n + 1, np.arange(s.n)
        V = np.zeros((s.n, 2 * N))
        V[I, N + I] = V[I, N + I + 1] = 0.5
        tie = 2 * V.T @ ((s.g * s.h)[:, None] * V)
        miss = -side(s, H=H)
        k0 = least(lambda k: side(s, H=H + k * tie), 1e-3, 1e3)
        k1 = least(lambda k: side(s, H=H + k * tie) - miss, 1e-3, 1e3)
        T = [spread_pass(k * (1 if not mut else 30), ring) for k in (k0, k1)]
        ok = ok and T[0][0] > 0.3 and abs(sum(T[0]) - 1) < 1e-4
        rows.append("ring %.1f, gap %.1f: tie of %.2f, passes %.3f a ball; to hold as well as it lets go without:"
                    " %.2f, %.3f" % (ring[0], D, k0, T[0][0], k1, T[1][0]))  # fmt: skip
    unit = max(abs(sum(passes(y, 3.0, w, k)) - 1) for y in (0.1, 3.0) for w in (0.2, 1.03) for k in (1, 2))
    slow = passes(1.0, 4.2, 1e-2)[0] / 1e-8
    s = weights(1.25, 5.6, FAR)
    shake = [8 / 3 * (4 * PI * 1.25**2 / (62.5 + 2 * m * PI**2 * L)) ** 2 for m, L in zip(s.m, LA)]
    vol = squeeze(s, FAR)[2]
    back = [4 / math.sqrt(m * PI**2 * L / vol) * 1.25 / 4.2**2 for m, L in zip(s.m, LA)]
    ok = ok and unit < 1e-9 and shake[0] < 1e-9
    return ok, ("%s. A thin ball lets colour w by with %.2g w^4 at half the hold. The mouth shaken by long waves gives"
                " off %.0e, %.0e of its face. Weights tied hard to their lines let %.0e, %.0e by at a face"
                % ("; ".join(rows), slow, *shake, *back))  # fmt: skip


def c11(mut=False):
    """how fast the lines may slip (a thin ball that conducts; K = tied, m = missing hold): e-fold = decay time x K/m,
    K without the missing hold; what it asks of the stuff"""
    rows, ok = [], True
    s = weights(1.25, 5.6, FAR)
    H = hess(s, 1, True)
    miss, net = -side(s, H=H), side(s, (s.node(4.2),), H)
    for a, S, w, L in zip(A0, SS, WRITE, LA):
        start = math.log(math.sqrt(2 * 62.5 * S * 0.1))  # folds from the neck's own trembling to a radius
        tau = w * a / C / start / (net / miss)
        G = 3 * tau / (MU0 * 4.2 * a)
        kf = (4 * PI**2 * (4e3 if a < 1e-17 else 1e5) * S) ** 0.25 * (1 if not mut else 1e4)
        best = 3.874e-5 * (kf * 2.6) ** 2  # carriers packed as tight as the weight, each free right across the ball
        rows.append(
            "%.0f folds, decay time %.0e s, %.0e S a sheet, best %.0e: short by %.0e" % (start, tau, G, best, G / best)
        )
        ok = ok and G / best > 1e4
    return ok, "hold %.2f over %.2f missing. " % (net, miss) + "; ".join(rows)


def c12(mut=False):
    """spin.  Three directions, each a hilltop: an odd count, so no steady spin holds (det of a spin's part is even).
    A pull that whirls in two lumps can (a turned saddle), but it sheds gravity"""
    rng, worst = np.random.default_rng(2), 9.0
    for _ in range(400):
        X, B = rng.normal(size=(3, 3)), rng.normal(size=3) * 10 ** rng.uniform(-1, 3)
        K = -(X @ X.T + 0.01 * np.eye(3))
        if mut:
            K[2, 2], K[2, :2], K[:2, 2] = 5.0, 0, 0
            B[:2] = 0
        G = np.array([[0, B[2], -B[1]], [-B[2], 0, B[0]], [B[1], -B[0], 0]])
        A = np.block([[np.zeros((3, 3)), np.eye(3)], [-K, G]])
        worst = min(worst, np.linalg.eigvals(A).real.max())
    s = dead(1.25, 5.3, bell(WIDE))
    up = float(np.interp(3.16, s.r, s.sn / s.cs))
    k = 2 * s.F * up / 3.16 / 62.5  # one lump's hold across, over the neck's weight; twice that the wrong way along it
    share = 0.75  # in the whirl, the rest at rest over the poles

    def grows(w):
        kx, ky, kz = k * (1 - 3 * share), k, k * (3 * share - 2)
        A = np.array([[0, 0, 1, 0], [0, 0, 0, 1], [w * w - kx, 0, 0, 2 * w], [0, w * w - ky, -2 * w, 0.0]])
        return max(np.linalg.eigvals(A).real.max(), 0 if kz > 0 else 1)

    w0 = math.sqrt(k)
    m = weights(1.25, 5.3, WIDE).m
    # power = 0.01736 G5 w^7 4|Q|^2, G5 E = 3 pi/8 a^2; two lumps m/2 at R, w twice the turning
    shed = 0.01736 * 3 * PI / 8 * (2.4 * w0) ** 7 * 4 * (3.16**2 / 2) ** 2 / 2
    gone = [0.5 * (1.2 * w0 * 3.16) ** 2 / (shed * x) for x in m]
    ok = worst > 1e-3 and grows(0.8 * w0) > 1e-3 and grows(1.2 * w0) < 1e-6 and max(gone) < 1e8
    return ok, ("400 spins: always a growing shake (least rate %.3f). Two lumps whirling at over %.2f c/a (%.2f of c)"
                " hold, slower not; their swing is gone in %.0e, %.0e clocks"
                % (worst, w0, w0 * 3.16, *gone))  # fmt: skip


def poles(b, R, y, law="676", n=3000, r0=0.2, far=300.0):
    """flat sheets: a held, even ball of poles, y of the neck's lines, opposite: its hold on the neck"""
    x = np.linspace(math.log(r0), math.log(far), n + 1)
    x += math.log(R) - x[np.argmin(abs(x - math.log(R)))]
    e, W = np.exp(x), []
    r, h = (e[1:] + e[:-1]) / 2, np.diff(e)
    for q in (y, 0.0):
        B = np.where(r < R, b, b * (1 - q))
        T = np.sqrt(r**4 + B * B)
        ff, tt = (r**4 / T**3, r * r / T) if law == "676" else (1 / r**2, 1 + 0 * r)
        d, o = np.zeros(n + 1), ff * h - 2 * tt / h
        d[:-1] += ff * h + 2 * tt / h
        d[1:] += ff * h + 2 * tt / h
        ab = np.zeros((3, n - 1))
        ab[1], ab[0, 1:], ab[2, :-1] = d[1:n], o[1 : n - 1], o[1 : n - 1]
        rhs = np.zeros(n - 1)
        rhs[0] = o[0] * b / e[0]
        W.append((d[0] * b / e[0] - o[0] * solve_banded((1, 1), ab, rhs)[0]) * b / e[0] / 2)
    return 16 * PI / 3 * (W[0] - W[1])


def c13(mut=False):
    """M's opposite charge beside the mouth: nought by the plain law, a small hold by 676's"""
    p = [poles(1.25, R, 1.0) for R in (1.5, 2.0, 3.0)]
    like = poles(1.25, 2.0, -1.0 if not mut else 1.0)
    zero = poles(1.25, 2.0, 1.0, "plain")
    miss = [-side(dead(1.25, 5.3, shell(2.0, 4.3))), -side(weights(1.25, 5.3, WIDE), H=None)]
    w = weights(1.25, 5.3, WIDE)
    miss[1] = -side(w, H=hess(w, 1, True))
    ok = abs(zero) < 1e-9 and min(p) > 0 > like and p[1] > miss[0] and p[1] < miss[1]
    return ok, ("as many opposite poles as lines, evenly at 1.5, 2, 3 a: %.2f, %.2f, %.3f; like poles at 2: %.2f; plain"
                " law %.0e. Missing: %.3f (a pull that keeps its strength), %.2f (weights)"
                % (*p, like, zero, *miss))  # fmt: skip


def c14(mut=False):
    """a steady pull at the waist: how much, and who could give it"""
    need = []
    for q, D in (((1.5, 4.0), 8.4), ((2.0, 4.3), 8.4), ((2.0, 4.3), 5.3)):
        x = least(lambda m: side(dead(1.25, D, shell(*q), m, 160)), 1e-6, 0.3, 11)
        s = dead(1.25, D, shell(*q), x, 160)
        need.append((x, x / (1 + x) * s.F))
    light = [7e-20 * PI**2 * L for L in LA]  # the README's own on the neck at once, s a^3; a pull of some light/a
    if mut:
        light = [1e12 * x for x in light]
    ok = all(1e-6 < x[0] < 0.01 for x in need) and light[1] < 1e-3 * need[2][1]
    return ok, ("needed: %s of the whole (%s s a^2). The README's light there: %.0e, %.0e: too little by %.0e, %.0e at"
                " least" % (", ".join("%.1e" % x[0] for x in need), ", ".join("%.1e" % x[1] for x in need), *light,
                            *[min(x[1] for x in need) / q for q in light]))  # fmt: skip


CHECKS = [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13, c14]


def main():
    mut, bad, t0 = "--mutants" in sys.argv, 0, time.time()
    for i, c in enumerate(CHECKS, 1):
        t = time.time()
        ok, say = c(mut)
        good = ok != mut
        bad += not good
        word = ("caught" if good else "MISSED") if mut else ("ok" if good else "FAIL")
        print("C%-2d %s (%.1f s)%s" % (i, word, time.time() - t, "" if mut else "  " + say), flush=True)
    what = "mutants caught" if mut else "checks pass"
    print("%d of %d %s, %.0f s" % (len(CHECKS) - bad, len(CHECKS), what, time.time() - t0))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
