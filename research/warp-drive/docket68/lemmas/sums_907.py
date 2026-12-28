#!/usr/bin/env python3
"""sums_907.py -- the law across (903), tested by our own sums on small cases that are done whole (item 907, sums).
Page: SUMS-907.md.  Own code; nothing of the record's scripts is imported.  Units: hbar = 1; a wave's or a piece's
size is an energy; q or Q counts quanta that differ.  Tables go to SUMS-907.tsv.
a1 to a9  a leap and a row, with the field in full      b1 to b7  the law itself: ties, motion, count, sign
c1 to c4  N places that differ, and one                 d1 to d3  the hill
Run: --selftest | --mutants | --tsv | no argument: selftest and mutants"""
import math
import os
import random
import sys
import time
from fractions import Fraction as Fr

os.environ.setdefault("OMP_NUM_THREADS", "1")
import mpmath as mp
import numpy as np
from scipy.linalg import eigh, eigh_tridiagonal, expm
from scipy.sparse.linalg import LinearOperator, eigsh

HB, C, G = 1.054571817e-34, 299792458.0, 6.6743e-11
ELL, R, E = (0.667e-9, 10.607e-6), (8.49e-18, 2.135e-16), (1.541e19, 6.127e17)     # READ, SHARE-873.tsv
ROWS = []


def row_out(*x):
    if x not in ROWS:
        ROWS.append(x)


def low(n):
    """the letter that takes one quantum away, n levels"""
    return np.diag(np.sqrt(np.arange(1, n)), 1)


def shift(b, n):
    """a wave's rest state set over by b, n levels, the edge kept out of the way"""
    a = low(n + 40)
    return expm(b * (a.T - a))[:n, :n]


# ---------------------------------------------------------------------------------------------- 1. a leap and a row
def leap(Q, g, dps=70):
    """two places, one wave of size 1 that rests elsewhere by Q quanta, piece g: the whole's two lowest levels, each a
    row of numbers by the mirror; half their gap over g"""
    mp.mp.dps = dps
    n = int(Q + 12 * math.sqrt(Q) + 30 + 4 * g)
    c2, half = mp.mpf(Q) / 4, []
    for s in (1, -1):
        d = [i + c2 - s * g * (-1) ** i for i in range(n)]
        x = mp.mpf(eigh_tridiagonal(np.array([float(v) for v in d]), np.sqrt(float(c2) * np.arange(1, n)),
                                    select="i", select_range=(0, 0))[0][0])
        for _ in range(12):
            r, dr = d[-1] - x, mp.mpf(-1)
            for i in range(n - 2, -1, -1):
                e2 = c2 * (i + 1)
                r, dr = d[i] - x - e2 / r, -1 + e2 * dr / (r * r)
            x -= r / dr
            if abs(r / dr) < mp.mpf(10) ** (12 - dps):
                break
        half.append(x)
    return (half[1] - half[0]) / 2 / g


def a1(bad=False):
    """a leap, one wave, 10 to 100 quanta: strength over the piece is e^(-Q/2); what is off dies as Q grows"""
    off = {}
    for g in (.01, .1, 1, 3):
        for Q in (10, 20, 40, 60, 100):
            ex = -mp.log(leap(Q, mp.mpf(g)))
            off[g, Q] = float(ex - Q / (mp.mpf(2) if not bad else mp.mpf("2.1")))
            row_out("a1", "leap: piece over wave %g, quanta %d" % (g, Q), "exponent", float(ex), Q / 2)
    ok = max(abs(off[g, Q]) for g in (.01, .1) for Q in (10, 20, 40, 60, 100)) < .004
    ok &= all(abs(off[g, 100]) < abs(off[g, 40]) < abs(off[g, 10]) for g in (1, 3)) and abs(off[3, 100]) < .5
    return ok, "piece a tenth of the wave: exponent off by %.3f at most; piece 1 and 3 waves, Q = 100: %.2f, %.2f of " \
        "50" % (max(abs(off[.1, Q]) for Q in (10, 20, 40, 60, 100)), off[1, 100], off[3, 100])


def a2(bad=False):
    """piece y Q/2 waves big: the exponent is (Q/2) F(y), F = sqrt(1 - y^2) - y^2 arccosh(1/y); no two places at y = 1"""
    out = []
    for y in (.25, .5, .75):
        L = [float(-mp.log(leap(Q, mp.mpf(y * Q / 2)))) for Q in (40, 60, 80, 100)]
        s = [(b - a) / 10 for a, b in zip(L, L[1:])]                        # over Q/2, at Q = 50, 70, 90
        c = (s[0] - s[2]) / (1 / 50 - 1 / 90)
        F = math.sqrt(1 - y * y) - (y * y if not bad else y) * math.acosh(1 / y)
        out.append((y, s[0] - c / 50, F))
        row_out("a2", "leap: piece %g of Q/2 waves" % y, "exponent over Q/2, Q endless", s[0] - c / 50, F)
    return all(abs(m - F) < .01 for _, m, F in out), "; ".join("y %.2f: %.3f, law %.3f" % o for o in out)


def a3(bad=False):
    """a leap with two or three unlike waves in full, however the quanta are split among them"""
    worst, g = 0, .05
    for waves in ([(1., 12.)], [(1., 6.), (1.7, 6.)], [(1., 2.), (2.3, 10.)], [(1., 4.), (1.7, 4.), (2.9, 4.)],
                  [(1., 10.), (1.7, 10.)]):
        lev = [int(q / 4 + 6 * math.sqrt(q / 4) + 9) for _, q in waves]
        n = int(np.prod(lev))
        num = np.indices(lev).reshape(len(lev), -1)
        diag = sum(w * (k + q / 4) for (w, q), k in zip(waves, num))
        par = (-1.) ** num.sum(0)

        def mv(v, s):
            v = v.ravel()
            r, T = (diag - s * g * par) * v, v.reshape(lev)
            for i, (w, q) in enumerate(waves):
                U = np.moveaxis(T, i, 0)
                f = np.sqrt(np.arange(1, lev[i])).reshape((-1,) + (1,) * (len(lev) - 1))
                X = np.zeros_like(U)
                X[1:] += f * U[:-1]
                X[:-1] += f * U[1:]
                r = r + w * math.sqrt(q) / 2 * np.moveaxis(X, 0, i).ravel()
            return r
        e = [eigsh(LinearOperator((n, n), matvec=lambda v, s=s: mv(v, s), dtype=float), k=1, which="SA", tol=1e-13,
                   v0=np.ones(n))[0][0] for s in (1, -1)]
        Q = sum(q for _, q in waves) if not bad else max(q for _, q in waves)
        worst = max(worst, abs(-math.log((e[1] - e[0]) / 2 / g) - Q / 2))
        row_out("a3", "leap, waves and quanta %s" % waves, "exponent", -math.log((e[1] - e[0]) / 2 / g), Q / 2)
    return worst < .01, "five splits of 12 and 20 quanta: exponent off by %.4f at most" % worst


def walk(H, last, tmax, start=None, nt=1500):
    """follow the start in full; the chance to be on the last place, and with its field at rest there"""
    e, U = eigh(H, driver="evd")
    c = U[0] if start is None else start @ U
    t = np.linspace(0, tmax, nt)
    A = (U[last] * c) @ np.exp(-1j * np.outer(e, t))
    return t, (abs(A) ** 2).sum(0), abs(A[0]) ** 2


def top(t, P):
    """time, height and place of the first peak that has eight tenths of the highest"""
    for i in range(1, len(P) - 1):
        if P[i] > .8 * P.max() and P[i] >= P[i - 1] and P[i] > P[i + 1]:
            return t[i], P[i], i
    return t[-1], P[-1], len(P) - 1


def plain(K):
    H = -np.diag(np.ones(K), 1) - np.diag(np.ones(K), -1)
    return top(*walk(H, slice(K, K + 1), .65 * (K + 2), nt=3000)[:2])


def row(K, waves, lev, many=2.):
    """K steps of piece 1; the waves rest by all their quanta elsewhere at the far end; seen moving along with the
    thing.  Gives time over the plain row's, height over the plain row's, and the part that has its field at rest"""
    D, en = np.eye(1), np.zeros(1)
    for (w, q), n in zip(waves, lev):
        D, en = np.kron(D, shift(-math.sqrt(q) / K, n)), (en[:, None] + w * np.arange(n)).ravel()
    m = len(en)
    H = np.diag(np.tile(en, K + 1))
    for j in range(K):
        H[(j + 1) * m:(j + 2) * m, j * m:(j + 1) * m] = -D
        H[j * m:(j + 1) * m, (j + 1) * m:(j + 2) * m] = -D.T
    T, h, _ = plain(K)
    t, P, P0 = walk(H, slice(K * m, None), many * T * math.exp(sum(q for _, q in waves) / 2 / K**2))
    a, b, i = top(t, P)
    return a / T, b / h, P0[i] / b


def a4(bad=False):
    """a row of K like steps, field quick: the far end is reached e^(Q/2K^2) times later than with no field, no more"""
    worst, less, said = 0, 1, []
    for Q, K, lv in ((10, 3, 6), (10, 10, 4), (20, 2, 22), (20, 4, 7), (40, 5, 6), (40, 10, 5), (100, 4, 26),
                     (100, 10, 5), (100, 25, 3)):
        waves = [(10., Q * .5), (17., Q * .3), (29., Q * .2)] if lv < 20 else [(12., float(Q))]
        a, b, c = row(K, waves, [lv] * len(waves), 1.5)
        law = math.exp(Q / 2 / (K**2 if not bad else K))
        worst, less = max(worst, abs(a / law - 1)), min(less, b)
        said.append("%d in %d: %.3f, law %.3f" % (Q, K, a, law))
        row_out("a4", "row: %d quanta in %d steps, %d waves" % (Q, K, len(waves)), "time over plain row", a, law)
    return worst < .04 and less > .9, "; ".join(said) + "; time off by %.3f at most, %.2f of the height or more" % (
        worst, less)


def a5(bad=False):
    """the same row from a standing frame, nothing moved along: two waves, 10 quanta, 3 steps, 1,980 levels"""
    K, waves, lev = 3, ((8., 6.), (14., 4.)), (26, 19)
    bl = []
    for j in range(K + 1):
        op = []
        for (w, q), n in zip(waves, lev):
            a, b = low(n), math.sqrt(q) * j / K
            op.append(w * (np.diag(np.arange(n)) - b * (a + a.T) + b * b * np.eye(n)))
        bl.append(np.kron(op[0], np.eye(lev[1])) + np.kron(np.eye(lev[0]), op[1]))
    m = len(bl[0])
    H = np.zeros(((K + 1) * m,) * 2)
    for j in range(K + 1):
        H[j * m:(j + 1) * m, j * m:(j + 1) * m] = bl[j]
    i = np.arange(K * m)
    H[i, i + m] = H[i + m, i] = -1
    T, h, _ = plain(K)
    law = math.exp(10 / 2 / K**2)
    t, P, _ = walk(H, slice(K * m, None), 1.6 * T * law, nt=1200)
    a, b, _ = top(t, P)
    along = row(K, waves, (11, 9) if not bad else (2, 2), 1.6)[0]
    row_out("a5", "row: 10 quanta in 3 steps, standing frame", "time over plain row", a / T, law)
    return abs(a / T / along - 1) < .001 and abs(a / T / law - 1) < .01, "standing %.4f, moved along %.4f, law %.4f" \
        % (a / T, along, law)


def a6(bad=False):
    """the field's pace: the rule holds where one quantum of the field costs more than the row's whole band, 4g"""
    out = []
    for Q, K in ((20, 4), (20, 8), (40, 8)):
        f = math.exp(Q / 2 / K**2)
        for w in (.1, .3, 1., 3., 5., 10., 30.):
            a, b, c = row(K, [(w, float(Q))], [45 if w < 1 else 24])
            out.append((4 / f / w, a / f, b, c))
            row_out("a6", "pace: %d quanta, %d steps, band over quantum %.2f" % (Q, K, 4 / f / w),
                    "time over law; height; part with field at rest", a / f, b, c)
    quick = [o for o in out if o[0] < (.75 if not bad else 1e9)]
    slow = [o for o in out if o[0] > 7]
    ok = max(abs(o[1] - 1) for o in quick) < .1 and min(o[2] * o[3] for o in quick) > .85
    ok &= max(o[2] * o[3] for o in slow) < .4
    return ok, "band under 0.75 quanta: time within %.2f, %.2f or more arrives with its field at rest; band over 7: " \
        "%.2f at most does" % (max(abs(o[1] - 1) for o in quick), min(o[2] * o[3] for o in quick),
                               max(o[2] * o[3] for o in slow))


def a7(bad=False):
    """an endless row of ever finer steps: the thing drags its field's weight, 1 + 4 g q/w times its own, and no more"""
    worst, h = 0, .02
    for q in (.02, .1, .5, 2.):
        for w in (.1, 1., 100.):
            n = 60 if w < 1 else 36
            D, N = shift(-math.sqrt(q), n), np.diag(w * np.arange(n))
            f = [np.linalg.eigvalsh(N - np.exp(1j * p) * D - np.exp(-1j * p) * D.T)[0] for p in (-h, 0, h)]
            heavy = 2 * h * h / (f[0] - 2 * f[1] + f[2])
            law = (math.exp(q / 2) + 4 * q / w) if not bad else math.exp(q / 2)
            worst = max(worst, abs(heavy / law - 1))
            row_out("a7", "dragged weight: %g quanta a step, wave over piece %g" % (q, w), "weight over bare", heavy,
                    law)
    hole = [2 * Q / (e * r / (HB * C) * x * x) for e, r, Q, x in ((E[0], R[0], 4e26, 1.2), (E[0], R[0], 9e26, 2.))]
    row_out("a7", "the README's hole, its field's drag", "of its own weight", *hole)
    return worst < .15, "e^(q/2) + 4gq/w to %.2f over 1,000 in pace; the hole: %.2f to %.2f of its own weight more" % (
        worst, hole[1], hole[0])


def a8(bad=False):
    """of a sharp start ever less is on the last step at one time, 7.29/K^(2/3); a blurred start with a pace arrives"""
    h = [plain(K)[1] * K ** (2 / 3) for K in (100, 200, 400, 800)]
    lim = h[3] + (h[3] - h[2]) / (2 ** (1 / 3) - 1) / 1.2
    whole = []
    for K in (64, 256, 1024):
        s, n = 1.5 * math.sqrt(K), int(K + 24 * math.sqrt(K))
        x = np.arange(n) - 12 * math.sqrt(K)
        e, U = eigh_tridiagonal(np.zeros(n), -np.ones(n - 1))
        f = np.exp(-x**2 / (4 * s * s) + (1j * math.pi / 2 if not bad else 0) * x)
        f = U @ (np.exp(-1j * e * K / 2) * (U.T @ (f / np.linalg.norm(f))))
        whole.append(float((abs(f[abs(x - K) < 4 * s]) ** 2).sum()))
    left = [7.29 / K ** (2 / 3) for K in (4e13, 7e13)]
    row_out("a8", "sharp start: on the last step at once, 4e13 and 7e13 steps", "chance", *left)
    return h == sorted(h) and 6.9 < h[3] < 7.29 and min(whole) > .99, "chance x K^(2/3): %s, law 7.29; %.0e at 4e13 " \
        "steps; blurred over 1.5 root K: %.4f or more arrives" % (["%.2f" % v for v in h], left[0], min(whole))


def a9(bad=False):
    """a wave that acts on itself: the exponent isn't Q/2 any more; stiffening pays more, softening less"""
    x, out = np.linspace(-26, 26, 5201), {}
    for name, V in (("free", x * x / 2), ("stiff", x * x / 2 + .1 * x**4), ("soft", (1 - np.cos(.35 * x)) / .1225 +
                    np.where(abs(x) > 8.9, 50., 0))):
        d = x[1] - x[0]
        f = abs(eigh_tridiagonal(V + 1 / d**2, -np.ones(len(x) - 1) / 2 / d**2, select="i",
                                 select_range=(0, 0))[1][:, 0])
        r = []
        for Q in (10, 20, 40):
            k = int(round(math.sqrt(2 * Q) / 2 / d))
            r.append(-math.log((f[2 * k:] * f[:-2 * k]).sum()) / (Q / 2))
            row_out("a9", "a wave that acts on itself, %s, %d quanta" % (name, Q), "exponent over Q/2", r[-1], 1.0)
        out[name] = r
    if bad:
        out["free"] = out["stiff"]
    ok = max(abs(v - 1) for v in out["free"]) < .02 and min(out["stiff"]) > 1.15 and max(out["soft"]) < .985
    return ok, "exponent over Q/2 at 10, 20, 40: " + "; ".join("%s %s" % (k, ["%.2f" % u for u in v])
                                                              for k, v in out.items())


# ------------------------------------------------------------------------------------------------ 2. the law itself
def weak(n, N, lam):
    """a ring of N spots, all n(n+1)/2 numbers and pushes at each, weak fields.  Gives the motion (a matrix), the ties
    (rows: one for energy, n for flow a spot) and the ring's slope"""
    pr = [(i, j) for i in range(n) for j in range(i, n)]
    m, at = len(pr), {p: a for a, p in enumerate(pr)}
    mul, tr = np.array([1. if i == j else 2. for i, j in pr]), np.array([1. if i == j else 0. for i, j in pr])
    unit = lambda j: np.eye(m)[at[(0, j)]]
    D = np.roll(np.eye(N), 1, 1) - np.roll(np.eye(N), -1, 1)
    A = 2 * (np.diag(1 / mul) - lam * np.outer(tr, tr))                     # rates from pushes
    B = np.diag(mul / 4) - np.outer(tr, tr) / 4 + (np.outer(unit(0), tr) + np.outer(tr, unit(0))) / 4
    B = B - sum(np.outer(unit(j), unit(j)) for j in range(n)) / 2           # the bend, to second order
    d, O = N * m, np.zeros((N * m,) * 2)
    M = np.block([[O, np.kron(np.eye(N), A)], [-2 * np.kron(D.T @ D, B), O]])
    ties = [np.hstack([-np.kron(D @ D, unit(0) - tr), np.zeros((N, d))])]
    ties += [np.hstack([np.zeros((N, d)), -2 * np.kron(D, unit(j) / mul[at[(0, j)]])]) for j in range(n)]
    return M, np.vstack(ties), D


def basis(S):
    s, v = np.linalg.svd(S, full_matrices=False)[1:]
    return v[s > 1e-9 * s[0]]


def grown(n, N, lam):
    """the ties, and all that keeping them in time asks for; how many a wave, and how many of them clash"""
    M, T, D = weak(n, N, lam)
    d, waves = len(M) // 2, np.linalg.matrix_rank(D)
    S = basis(T)
    first_ = len(S)
    for _ in range(4):
        S = basis(np.vstack([S, S @ M]))
    J = np.block([[np.zeros((d, d)), np.eye(d)], [-np.eye(d), np.zeros((d, d))]])
    clash = np.linalg.matrix_rank(S @ J @ S.T, tol=1e-9)
    Z = np.linalg.svd(S)[2][len(S):]
    ev = np.linalg.eigvals(Z @ M @ Z.T)
    ev = abs(ev[abs(ev) > 1e-3])
    pace = ev[:, None] / np.array([abs(x) for x in np.linalg.eigvals(D) if abs(x) > 1e-9])
    near = pace[np.arange(len(ev)), abs(pace - 1).argmin(1)] if len(ev) else np.array([0.])
    return first_ // waves, len(S) // waves, clash // waves, len(ev) / 2 / waves, near


def b1(bad=False):
    """weak fields on rings of 3 and 5 spots: with 1/(n-1) the ties keep themselves and none clash; with another number
    a ninth is born that clashes with the energy tie: no state can keep all"""
    ok, said = True, []
    for n, N in ((3, 3), (3, 5), (7, 3), (7, 5)):
        for lam in (1 / (n - 1), 1.1 / (n - 1), .9 / (n - 1), 0.):
            a, b, c, w, p = grown(n, N, lam if not bad else lam + .01)
            right = abs(lam * (n - 1) - 1) < 1e-9
            ok &= (a, b, c) == ((n + 1, n + 1, 0) if right else (n + 1, n + 2, 2))
            row_out("b1", "%d ways, %d spots, number %.4f" % (n, N, lam), "ties a wave; with their heirs; clashing", a,
                    b, c)
    return ok, "4 ties a wave stay 4, 8 stay 8, none clash; with any other number 5 and 9, and 2 clash"


def b2(bad=False):
    """the waves that are left: 2 in our four directions, 20 in eight, all at light's one pace -- at ANY number"""
    ok = True
    for n in (3, 7):
        for lam in (1 / (n - 1), 1.1 / (n - 1), 0.):
            a, b, c, w, p = grown(n, 3, lam)
            ok &= w == (n + 1) * (n - 2) / (2 if not bad else 1) and abs(p - 1).max() < 1e-6
            row_out("b2", "%d ways, number %.4f" % (n, lam), "waves left; their pace over light's", w, float(p.mean()))
    return bool(ok), "2 and 20, pace 1 to 1e-6, also with a wrong number: counting waves doesn't test the number"


def bend(g, g1, g2):
    """Einstein's bend (Ricci) from a ruler that changes with its first mark only; g1, g2 its slopes; any size"""
    n = len(g)
    gi = np.linalg.inv(g)

    def low_(h):
        c = np.zeros((n, n, n))
        c[:, 0, :] += h
        c[:, :, 0] += h
        c[0] -= h
        return c / 2
    A = np.einsum("al,lij->aij", gi, low_(g1))
    B = np.einsum("al,lij->aij", -gi @ g1 @ gi, low_(g1)) + np.einsum("al,lij->aij", gi, low_(g2))
    out = B[0].copy()
    out[:, 0] -= np.einsum("aia->i", B)
    return out + np.einsum("aab,bij->ij", A, A) - np.einsum("ajb,bia->ij", A, A)


SPAN = {3: (-.75, .25), 7: (-.32, .11)}


def path(n, lam, act, m=2001, nk=81):
    """one spot, strong: the size and one shape as one wave, by the law, with a bend L = 1; act: the push in hbar.
    Gives the mean shape at each size, the count, the plain sum of squares, and the law's own plain path"""
    r = math.sqrt(lam - 1 / n)
    al = np.linspace(*SPAN[n], m)
    X, sk = al / r, .12 / math.sqrt(act)
    h, k = X[1] - X[0], 1 + sk * np.linspace(-5, 5, nk)
    dk, amp, v = k[1] - k[0], np.exp(-(k - 1) ** 2 / (4 * sk**2)), lambda x: 8 * np.exp(2 * n * r * x)
    pl = 1 / np.sqrt(1 + 8 * np.exp(2 * n * np.linspace(*SPAN[n], 2 * m - 1)))
    cl = np.r_[0, np.cumsum((pl[:-2:2] + 4 * pl[1::2] + pl[2::2]) / 6)] * h
    w0 = np.sqrt(k * k + v(X[0]))
    y = np.ones(nk, complex)
    yp = -1j * act * w0 - n * r * v(X[0]) / (2 * w0**2)
    b, J, W = [], [], []
    for i in range(m):
        a, ap, ph = y * amp, yp * amp, np.exp(1j * act * k * cl[i])
        g, gp = (np.gradient(z * ph, dk, edge_order=2) / ph for z in (a, ap))
        j = -np.imag(np.conj(a) * ap).sum()
        b.append(cl[i] - .5 * (np.imag(np.conj(a) * 1j * gp) - np.imag(np.conj(ap) * 1j * g)).sum() / j / act)
        J.append(j)
        W.append((abs(a) ** 2).sum())
        f1, f2 = (act * act * (k * k + v(X[0] + (i + .5 + s * math.sqrt(3) / 6) * h)) for s in (-1, 1))
        d, fb = math.sqrt(3) * h * h / 12 * (f2 - f1), (f1 + f2) / 2
        th = np.sqrt(h * h * fb - d * d)
        c, s = np.cos(th), np.sin(th) / th
        y, yp = (c + s * d) * y + s * h * yp, -s * h * fb * y + (c - s * d) * yp
    return al, np.array(b) - b[0], np.array(J), np.array(W), cl


def einstein(al, b, n):
    """hold a path against Einstein's law in all n + 1 directions, bend L = 1: the clock's pace from its first line,
    then the most that is left in the others, over the largest term"""
    e = np.zeros(n)
    e[:2] = 1 / math.sqrt(2), -1 / math.sqrt(2)
    s, miss = 60, 0
    q = s * (al[1] - al[0])
    for i in range(2 * s + 5, len(al) - 2 * s - 5, 97):
        f = [b[i + z * s] for z in (-2, -1, 0, 1, 2)]
        d1 = (f[0] - 8 * f[1] + 8 * f[3] - f[4]) / (12 * q)
        d2 = (-f[0] + 16 * f[1] - 30 * f[2] + 16 * f[3] - f[4]) / (12 * q * q)
        B, B1, B2 = al[i] + e * f[2], 1 + e * d1, e * d2
        N, N1 = (B1.sum() ** 2 - (B1**2).sum()) / 2, B1.sum() * B2.sum() - (B1 * B2).sum()
        g, g1 = np.diag(np.r_[-N, np.exp(2 * B)]), np.diag(np.r_[-N1, 2 * B1 * np.exp(2 * B)])
        g2 = np.diag(np.r_[0, (2 * B2 + 4 * B1**2) * np.exp(2 * B)])
        left = np.linalg.inv(g) @ (bend(g, g1, g2) - 2 / (n - 1) * g)
        miss = max(miss, abs(np.diag(left)).max() / ((B1**2).sum() / N + 1))
    return miss


def b3(bad=False):
    """in the large: the wave's middle runs on Einstein's path, and the miss falls as one over the action; with the
    size's number 5 in 100 off it runs on another path, however large"""
    ok, said = True, []
    for n in (3, 7):
        lam, got = (1 if not bad else 1.05) / (n - 1), []
        for act in (10, 40, 160):
            al, b, J, W, cl = path(n, lam, act)
            got.append((abs(b - cl).max(), einstein(al, b, n)))
            row_out("b3", "%d ways, right number, action %d" % (n, act), "off plain path; off Einstein", *got[-1])
        for act in (40, 160):
            wrong = [einstein(*(lambda p: (p[0], p[1], n))(path(n, u / (n - 1), act))) for u in (1.05, .95)]
            row_out("b3", "%d ways, number 5 in 100 up; down, action %d" % (n, act), "off Einstein", *wrong)
        ok &= got[2][0] < got[1][0] / 3 < got[0][0] / 9 and got[2][1] < 2e-3 and min(wrong) > 20 * got[2][1]
        said.append("%d ways: off %.0e, %.0e, %.0e of a path of %.1f; Einstein's law missed by %.0e, by %.0e; %.0e with "
                    "5 in 100 up; down" % ((n,) + tuple(g[0] for g in got) + (b[-1], got[2][1]) + tuple(wrong)))
    return ok, "; ".join(said)


def b4(bad=False):
    """chances: onward less backward stays whole, the plain sum of squares doesn't; and a sky that starts onward ends
    with a part backward, e^(-2 pi k/s), nought only in the large"""
    al, b, J, W, cl = path(3, .5, 40)
    whole, plain_ = abs((J if not bad else W) / J[0] - 1).max(), W[-1] / W[0]
    worst = 0
    for n in (3, 7):
        s = n * math.sqrt(1 / (n - 1) - 1 / n)
        for k in (.5, 1., 2.):
            x = np.linspace(math.log(1e-5) / s, math.log(60.) / s, 60001)
            h, y, yp = x[1] - x[0], 1. + 0j, -1j * k
            f = k * k + np.exp(2 * s * (x[:-1] + h / 2))
            for g in f:
                w = math.sqrt(g)
                c, z = math.cos(w * h), math.sin(w * h) / w
                y, yp = c * y + z * yp, -g * z * y + c * yp
            g = k * k + math.exp(2 * s * x[-1])
            w, dw = math.sqrt(g), s * math.exp(2 * s * x[-1]) / math.sqrt(g)
            on, back = (abs((w + 1j * z * dw / 2 / w) * y + z * 1j * yp) for z in (1, -1))
            law = math.exp(-2 * math.pi * k / s)
            worst = max(worst, abs((back / on) ** 2 / law - 1))
            row_out("b4", "%d ways, push %g hbar" % (n, k), "backward over onward", (back / on) ** 2, law)
    return whole < 1e-9 and abs(plain_ - 1) > .5 and worst < .05, "count kept to %.0e, sum of squares " \
        "goes to %.2f; backward part as the law to %.3f" % (whole, plain_, worst)


def b5(bad=False):
    """the size's minus sign: with it the size leads on step by step; with plus the least roughness blows up, and the
    finer the grid the worse"""
    grow = {}
    for sign in (-1, 1):
        for m in (32, 64, 128):
            k = np.fft.fftfreq(m, 1 / m)
            y = np.fft.fft(np.exp(np.cos(2 * np.pi * np.arange(m) / m)) + 1e-12 * (-1.) ** np.arange(m))
            y0, h = y.copy(), 1 / 400
            y1 = y * (1 + sign * k * k * h * h / 2)
            for _ in range(400):
                y, y1 = y1, 2 * y1 - y + sign * k * k * h * h * y1
            grow[sign, m] = float(abs(np.fft.ifft(y)).max() / abs(np.fft.ifft(y0)).max())
    if bad:
        grow = {(s, m): grow[-s, m] for s, m in grow}
    for m in (32, 64, 128):
        row_out("b5", "size on by one, %d spots of shape" % m, "size with minus; plus", grow[-1, m], grow[1, m])
    ok = max(grow[-1, m] for m in (32, 64, 128)) < 2 and grow[1, 64] < grow[1, 128] / 1e9
    return ok, "minus: %.2f at 32, 64, 128 spots; plus: %.1e, %.1e, %.1e" % (
        (grow[-1, 128],) + tuple(grow[1, m] for m in (32, 64, 128)))


TOP = 8                                                                     # waves one to eight round the ring


def letter(st, f, sg, m):
    """one letter of field f on a state {quanta: number}; [m, -m] = sg m, and no state has a chance under nought"""
    out, w = {}, abs(m)
    for s, c in st.items():
        p = s[f][w - 1]
        up = (m < 0) == (sg > 0)
        if up or p:
            t = s[f][:w - 1] + (p + 1 if up else p - 1,) + s[f][w:]
            u = s[:f] + (t,) + s[f + 1:]
            out[u] = out.get(u, 0) + (c if up else c * p * w)
    return out


def mix(a, b, c=1):
    o = dict(a)
    for k, v in b.items():
        o[k] = o.get(k, 0) + c * v
    return {k: v for k, v in o.items() if v}


def tie(st, signs, m):
    """the tie of wave m of a ring: half the sum over all fields of sign x letter x letter"""
    out = {}
    for f, sg in enumerate(signs):
        for n in range(-TOP, TOP + 1):
            a, b = m - n, n
            if a and b and abs(a) <= TOP:
                if m == 0 and (b < 0) == (sg > 0):
                    a, b = b, a
                out = mix(out, letter(letter(st, f, sg, b), f, sg, a), Fr(sg, 2))
    return out


def b6(bad=False):
    """gravity in one direction of space (a size with minus, one more with plus): its ties hold as QUANTUM ties too, for
    the size's minus just undoes the plus; every further wave leaves a miss of (m^3 - m)/12"""
    rng, ok = random.Random(5), True
    for signs in ((1,), (-1,), (1, -1), (1, 1, -1), (1, 1, 1, -1)):
        net = sum(signs) if not bad else len(signs)
        for m in (1, 2, 3, 4):
            for busy in (0, 1):
                st = {tuple(tuple(busy * rng.randint(0, 2) if i < 2 else 0 for i in range(TOP)) for _ in signs): Fr(1)}
                a = mix(tie(tie(st, signs, -m), signs, m), tie(tie(st, signs, m), signs, -m), -1)
                a = mix(a, tie(st, signs, 0), -2 * m)
                ok &= a == {k: v * Fr(net * (m**3 - m), 12) for k, v in st.items() if net * (m**3 - m)}
        row_out("b6", "one direction, signs %s" % (signs,), "miss of the ties at wave 2; 3; 4",
                *[float(Fr(sum(signs) * (m**3 - m), 12)) for m in (2, 3, 4)])
    return ok, "exact: one minus and one plus: nought at waves 1 to 4; one plus more: 1/2, 2, 5 at waves 2, 3, 4"


def b7(bad=False):
    """where the number does show: a sky's growth against its pull goes as (n - 1)(n l - 1), one only at 1/(n - 1)"""
    out = []
    for n in (3, 7):
        for l in (Fr(1, n - 1), Fr(21, 20 * (n - 1))):
            q = Fr(1)                                                       # one push alike in all n ways, volume 1
            pace, tie_ = 2 * q * (1 - n * l) / (2 if not bad else 1), n * q * q * (1 - n * l)
            out.append(pace**2 / -tie_ / Fr(1, n * (n - 1)))                # Einstein: H^2 = rho/(n(n-1)), 16 pi G = 1
            row_out("b7", "%d ways, number %s" % (n, l), "growth squared over Einstein's, like matter", float(out[-1]))
    return out[0] == out[2] == 1 and out[1] == Fr(23, 20) and out[3] == Fr(27, 20), "right number: 1, 1; 5 in 100 " \
        "up: %s of Einstein's growth squared in our four, %s in eight" % (float(out[1]), float(out[3]))


# ---------------------------------------------------------------------------------- 3. N places that differ, and one
def sky(N, x=.4, x0=.15, c=.3, want=4):
    """a ring of N places, each ours or theirs, tie 1 to its neighbour, piece x a place; and a README with two
    standings, across the ring from one another, piece x0; where it stands the place's piece is x + c.  Levels"""
    idx = np.arange(2 ** (N + 1))
    s = 1 - 2 * ((idx[:, None] >> np.arange(N + 1)) & 1)
    d, L = -sum(s[:, i] * s[:, (i + 1) % N] for i in range(N)).astype(float), s[:, N]

    def mv(v):
        v = v.ravel()
        r = d * v - x0 * v[idx ^ (1 << N)]
        for i in range(N):
            r = r - (x + (c * (1 + L) / 2 if i == 0 else 0) + (c * (1 - L) / 2 if i == N // 2 else 0)) * v[idx ^ (1 <<
                i)]
        return r
    if N <= 6:
        return np.linalg.eigvalsh(np.array([mv(e) for e in np.eye(len(idx))]))[:want]
    return np.sort(eigsh(LinearOperator((len(idx),) * 2, matvec=mv, dtype=float), k=want, which="SA", tol=1e-13,
                         v0=np.random.default_rng(1).normal(size=len(idx)))[0])


def c1(bad=False):
    """from one and the same sum: the strength to turn the whole sky dies as c^N, that for the one README stays"""
    whole, one = [], []
    for N in (2, 4, 6, 8, 10, 12):
        w = sky(N, x0=.15 if not bad else 0.)
        whole.append((w[1] - w[0]) / 2)
        one.append((w[2] - w[0]) / 2)
        row_out("c1", "%d places" % N, "strength: whole sky; one README (its bare piece 0.15)", whole[-1], one[-1])
    per = [(b / a) ** .5 for a, b in zip(whole, whole[1:])]
    ok = max(per) < .4 and per == sorted(per) and abs(one[-1] / one[2] - 1) < 1e-3 and one[-1] > .149
    return ok, "2 to 12 places: whole sky %s, each further place x %.2f; one README %s" % (
        ["%.1e" % v for v in whole], per[-1], ["%.4f" % v for v in one])


def c2(bad=False):
    """the whole sky followed in time, 1, 2, 4, 8 places: it does go over, all of it, after pi/2 over that strength"""
    out = []
    for N in (1, 2, 4, 8):
        idx = np.arange(2**N)
        s = 1 - 2 * ((idx[:, None] >> np.arange(N)) & 1)
        H = np.diag(-sum(s[:, i] * s[:, (i + 1) % N] for i in range(N)).astype(float) * (N > 1))
        for i in range(N):
            H[idx, idx ^ (1 << i)] -= .25
        w, U = np.linalg.eigh(H)
        T = math.pi / (w[1] - w[0])
        t = T * np.linspace(.9, 1.1, 2001)
        p = abs((U[-1] * U[0]) @ np.exp(-1j * np.outer(w, t))) ** 2
        out.append((N, T if not bad else T / T, p.max()))
        row_out("c2", "%d places, piece 0.25" % N, "time to go over; share that does", T, p.max())
    ok = min(o[2] for o in out) > .9 and all(b[1] > 5 * a[1] for a, b in zip(out, out[1:]))
    return ok, "; ".join("%d: time %.3g, %.3f over" % o for o in out)


def c3(bad=False):
    """against the board's words: places that each go on by themselves turn a whole sky in the time of one, at any N;
    5 in 100 unlike in pace, and it never comes out whole again.  And now, a moment later: unlike all over, yet led to"""
    rng, x, last = np.random.default_rng(4), .37, []
    for N in (1, 3, 8):
        idx = np.arange(2**N)
        H = np.zeros((2**N,) * 2)
        for i in range(N):
            H[idx, idx ^ (1 << i)] += x
        w, U = np.linalg.eigh(H)
        last.append(abs((U[-1] * U[0]) @ np.exp(-1j * w * math.pi / 2 / x)) ** 2)
    miss = []
    for N in (8, 64, 1024, 10**6):
        r = 1 + (.05 if not bad else 0) * rng.normal(size=N)
        miss.append(max(math.exp(np.log(np.sin(r * t) ** 2 + 1e-300).sum()) for t in np.linspace(1.45, 1.7, 26)))
        row_out("c3", "%d places untied, 5 in 100 unlike in pace" % N, "all over at one time, at best", miss[-1])
    later = [math.cos(.1) ** (2 * N) for N in (1, 100, 10**4)]
    row_out("c3", "a sky and itself a tenth of a turn later, 1; 100; 10,000 places", "how alike", *later)
    ok = min(last) > 1 - 1e-9 and miss[0] > .5 and miss[2] < .05 and miss[3] < 1e-99 and later[2] < 1e-40
    return ok, "alike: all over at 1, 3, 8 places; unlike by 5 in 100: %s at 8, 64, 1,024, 1e6" % ["%.1e" % m for m in
                                                                                                 miss]


def count(L, kind):
    """quanta that differ on a cube of L x L x L spots, field with one pace, a cloud one spot wide, strength 1"""
    k = 2 * np.pi * np.fft.fftfreq(L)
    a, b, c = np.meshgrid(k, k, k, indexing="ij")
    w = 2 * np.sqrt(np.sin(a / 2) ** 2 + np.sin(b / 2) ** 2 + np.sin(c / 2) ** 2)
    w[0, 0, 0] = np.inf
    r = {"over": 2 - 2 * np.cos(2 * a), "more": 1., "all": L**3 * (2 - 2 * np.cos(2 * a))}[kind]
    with np.errstate(over="ignore"):
        return float((r * np.exp(-w * w) / (2 * w**3)).sum() / L**3)


def c4(bad=False):
    """the field's quanta in our space: one thing set over by two spots: they settle; one thing heavier in one sky: they
    grow as ln L; all places unlike: as the room.  Scaled so that the one thing set over has 10"""
    Ls, q = (8, 16, 32, 64, 96), {}
    for kind in ("over", "more", "all"):
        q[kind] = [count(L, kind if not bad else "all") * 10 / .01640 for L in Ls]
    for i, L in enumerate(Ls):
        row_out("c4", "%d^3 spots" % L, "quanta: one set over; one heavier; all unlike", *[q[k][i] for k in q])
    ln = [(b - a) / math.log(2) for a, b in zip(q["more"][:3], q["more"][1:4])][-1] / (10 / .01640 / (4 * math.pi**2))
    ok = abs(q["over"][4] / q["over"][3] - 1) < .005 and abs(ln - 1) < .03 and abs(q["all"][3] / q["all"][2] / 8 - 1) \
        < .05 and abs(q["over"][4] - 10) < .1
    return ok, "at %s across: set over %s; heavier %s (%.3f of the ln law); all %s; strengths at 32 across: %.4f and " \
        "10^-%.1e" % (Ls, ["%.2f" % v for v in q["over"]], ["%.1f" % v for v in q["more"]], ln, ["%.1e" % v for v in
            q["all"]], math.exp(-q["over"][2] / 2), q["all"][2] / 2 / math.log(10))


# --------------------------------------------------------------------------------------------------------- 4. the hill
def ball(z):
    return np.maximum(1 - z * z, 0) ** 1.5


def land(z, x):
    """a bare ball of a hole between two thin planes x radii apart: its energy, over what one plane can give it"""
    return -(ball(z) + ball(x - z))


def over(x, e=None, half=False, n=200001):
    """the plain sum over the hill, root of (height less energy)"""
    z = np.linspace(0, x / 2 if half else x, n)
    v = land(z, x) - (land(0., x) if e is None else e)
    return float(np.sqrt(np.maximum(v, 0)).sum() * z[1])


def d1(bad=False):
    """planes 1.5 and 2 radii apart: the strength through the hill falls as e^(-A I), A = r root(2 M V)/hbar"""
    ok, said, n = True, [], 1600
    for x, As in ((1.5, (12, 20, 28, 36)), (2., (8, 12, 16, 20))):
        c = []
        for A in As:
            z = np.linspace(-1.2, x + 1.2, n)
            d = z[1] - z[0]
            w = eigh_tridiagonal(land(z, x) * A * A + 2 / d**2, -np.ones(n - 1) / d**2, select="i",
                                 select_range=(0, 1))[0] / A**2
            c.append((-math.log((w[1] - w[0]) / 2 * A), A * over(x, w.mean()) * (1 if not bad else 1.2)))
        s = [(b[0] - a[0]) / (b[1] - a[1]) for a, b in zip(c, c[1:])]
        ok &= max(abs(v - 1) for v in s) < .06
        said.append("%.1f r: %s" % (x, ["%.3f" % v for v in s]))
        row_out("d1", "hill, planes %.1f r apart, A %s" % (x, As), "slope against the plain sum", *s)
    return ok, "slope against the plain sum: " + "; ".join(said)


def d2(bad=False):
    """planes 1.2 r apart: the low place is midway (up to 1.2167 r).  From our plane into it: half the hill, e^(-2 A I/2)
    in chance, by following the wave from our side over a range of energies"""
    x, out = 1.2, []
    for A in (60, 90, 120, 150):
        n = 6001
        z = np.linspace(-1.1, .6, n)
        d, v = z[1] - z[0], land(z, x) + 1
        e = np.linspace(.55, 1.05, 4001)[:, None] * math.sqrt(1.5) / A
        best = None
        for _ in range(3):                                                  # closer each time to where least gets out
            f0, f1, s = np.zeros(len(e)), np.full(len(e), 1e-30), np.zeros(len(e))
            for i in range(1, n - 1):
                f0, f1 = f1, 2 * f1 - f0 + d * d * A * A * (v[i] - e[:, 0]) * f1
                if z[i] < .1:
                    s += f1 * f1
            q = A * np.sqrt(e[:, 0] - v[-1])
            far = (f1**2 + ((f1 - f0) / d / q) ** 2) * q / (s * d)
            i = int(far.argmin())
            best = far[i], e[i, 0]
            g = e[1, 0] - e[0, 0]
            e = np.linspace(e[i, 0] - 2 * g, e[i, 0] + 2 * g, 401)[:, None]
        out.append((-math.log(best[0] / A), 2 * A * over(x, best[1] - 1, True) * (1 if not bad else 2)))
    s = [(b[0] - a[0]) / (b[1] - a[1]) for a, b in zip(out, out[1:])]
    mid = 2 * math.sqrt(1 - 2 ** (-2 / 3))
    row_out("d2", "hill at 1.2 r, from our plane to midway, A 60 to 150", "slope of the leak against twice the sum", *s)
    row_out("d2", "midway is the low place up to a gap of", "r", mid)
    ok = max(abs(v - 1) for v in s) < .04 and abs(land(np.array(mid / 2), mid) + 1) < 1e-12
    return ok, "slope %s; midway lower than on our plane by %.3f; so up to a gap of %.4f r" % (
        ["%.3f" % v for v in s], -1 - land(.6, x), mid)


def d3(bad=False):
    """the scaling: near a gap of 1.0 r the exponent goes as (gap - 1)^2, 1.22 times A; what that asks of the README's
    hole; and a row of steps with the hill AND a quick field: the hill's price for the thing
    with its field's weight, as a7 has it, no more"""
    near = [over(1 + u, n=2000001) / u**2 for u in (1e-2, 1e-3, 1e-4)]
    V = [6 * C**4 / (8 * math.pi * G * l * l) / 2 * 4 * math.pi / 3 * r**3 for l, r in zip(ELL, R)]
    A = [r * math.sqrt(2 * e * v) / C / HB for r, e, v in zip(R, E, V)]
    gap = [math.sqrt(85 / (math.sqrt(1.5) * a)) for a in A]
    row_out("d3", "the README's hole: A", "-", *A)
    for x in (1.2, 1.5, 2.):
        row_out("d3", "chance through the whole hill, planes %.1f r apart: exponent" % x, "-", *[2 * a * over(x) for a
            in A])
    row_out("d3", "  from our plane to midway only, 1.2 r", "-", *[2 * a * over(1.2, None, True) for a in A])
    row_out("d3", "gap over 1.0 r at which the strength is e^-85", "r", *gap)
    row_out("d3", "midway lower than on our plane, gap 1.2 r", "J", *[-(1 + land(.6, 1.2)) * v for v in V])
    K, got = 10, []
    for Q in (0, 20, 60, 120):
        q, lv = Q / K**2, 9
        S, hill_ = shift(-math.sqrt(q), lv), 2.5 * np.sin(math.pi * np.arange(K + 1) / K) ** 2
        H = np.kron(np.diag(hill_), np.eye(lv)) + np.kron(np.eye(K + 1), np.diag(25. * np.arange(lv)))
        up = np.kron(np.diag(np.ones(K), -1), S)
        J = 1 / (math.exp(q / 2 * (1 if not bad else K)) + 4 * q / 25)       # the weight of a7
        P = np.diag(hill_) - J * (np.diag(np.ones(K), 1) + np.diag(np.ones(K), -1))
        a, b = np.linalg.eigvalsh(H - up - up.T), np.linalg.eigvalsh(P)
        got.append((a[1] - a[0], b[1] - b[0]))
        row_out("d3", "row of 10 steps with a hill, %d quanta between the ends" % Q, "gap of levels; plain row with the "
                "steps weakened", *got[-1])
    ok = all(.9 < (v / math.sqrt(1.5) - 1) / u ** (1 / 3) < 1.4 for v, u in zip(near, (1e-2, 1e-3, 1e-4)))
    ok &= max(abs(math.log(a) / math.log(b) - 1) for a, b in got) < .02
    return ok, "exponent over A (gap - 1)^2: %s, ends at 1.225; README: A %.1e; %.1e, passable at 1.0 r + %.0e; %.0e " \
        "r; row, hill and field: %s" % (["%.3f" % v for v in near], A[0], A[1], gap[0], gap[1],
                                     ["%.2e, %.2e" % g for g in got])


CHECKS = [a1, a2, a3, a4, a5, a6, a7, a8, a9, b1, b2, b3, b4, b5, b6, b7, c1, c2, c3, c4, d1, d2, d3]


def run(bad=False):
    miss = 0
    for f in CHECKS:
        t = time.time()
        ok, said = f(bad)
        miss += ok == bad
        print("%-3s %-6s %s (%.1f s)" % (f.__name__, ("ok" if ok else "FAIL") if not bad else ("MISSED" if ok else
              "caught"), said if not bad else "", time.time() - t), flush=True)
    print("%d of %d %s" % (len(CHECKS) - miss, len(CHECKS), "caught" if bad else "hold"))
    return miss


if __name__ == "__main__":
    arg, wrong = sys.argv[1] if len(sys.argv) > 1 else "", 0
    if arg in ("", "--selftest", "--tsv"):
        wrong += run()
    if arg in ("", "--mutants"):
        wrong += run(True)
    if arg == "--tsv":
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "SUMS-907.tsv"), "w") as h:
            h.write("check\tcase\twhat\tcame\tlaw or second number\tthird\tfourth\n")
            for r in ROWS:
                num = [str(v) if isinstance(v, str) else "%.5g" % float(v) for v in r]
                h.write("\t".join(num + [""] * (7 - len(r))) + "\n")
        print(len(ROWS), "rows")
    sys.exit(bool(wrong))
