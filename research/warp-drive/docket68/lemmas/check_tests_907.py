#!/usr/bin/env python3
"""check_tests_907.py: second reader on SUMS-907 and REACH-907 (item 907).  Own code, written before the pages' scripts
were opened (c1 to c9, c11 to c17; c10, c13's long times and c18 after).
exact: c10, c15's gap, c18, c19.  proved for linear parts: c6, c16 (ranks).  computed: the rest.
Closed here: how a side finds, tells apart or reads its partner; any procedure.
Run: --selftest | --mutants | --words
"""
import math
import os
import re
import sys
import time
from fractions import Fraction as Fr
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
import scipy.linalg as sl
import scipy.sparse as sp
import scipy.sparse.linalg as sla

HERE = os.path.dirname(os.path.abspath(__file__))
DOC = os.path.dirname(HERE)
fmt = lambda v, f="%.3g": ", ".join(f % x for x in v)


# ------------------------------------------------------------------------------------------------ a leap and a row
def leap(Q, g, bad):
    """two spots, one wave of pace 1, by like and unlike halves"""
    d, n = math.sqrt(Q) / 2, int(Q / 4 + 12 * math.sqrt(Q / 4) + 60)
    k = np.arange(n)
    s = (-1.0) ** k if not bad else np.ones(n)
    lo = [sl.eigh_tridiagonal(k + d * d + z * g * s, d * np.sqrt(k[1:]), eigvals_only=True, select="i",
                              select_range=(0, 0))[0] for z in (-1, 1)]
    return -math.log(abs(lo[1] - lo[0]) / 2 / g)


def c1(bad=False):
    """a leap of 10, 20, 40 quanta, piece 0.1, 1, 3 of the field's pace"""
    got = [leap(Q, g, bad) for g in (.1, 1, 3) for Q in (10, 20, 40)]
    page = (4.997, 9.998, 19.999, 4.749, 9.826, 19.894, 3.574, 8.579, 19.08)
    return max(abs(a - b) for a, b in zip(got, page)) < 2e-3, "exponents " + fmt(got, "%.3f")


def well(m, V0, Q, w, nx=80, L=1.9):
    """a thing in a double well with every place between, its field in step with where it is; gap of the two lowest"""
    h = 2 * L / (nx + 1)
    x = -L + h * np.arange(1, nx + 1)
    d = np.subtract.outer(np.arange(nx), np.arange(nx))
    T = np.where(d == 0, np.pi**2 / 3, 2 * (-1.0) ** d / np.where(d == 0, 1, d) ** 2) / (2 * m * h * h)
    V = np.diag(V0 * (x * x - 1) ** 2)
    if not Q:
        e = np.linalg.eigvalsh(T + V)
        return e[1] - e[0]
    a0 = math.sqrt(Q) / 2
    nq = int(Q / 4 * L * L + 10 * a0 * L + 25)
    n = np.arange(nq)
    a = sp.diags(np.sqrt(n[1:]), 1)
    H = sp.kron(sp.csr_matrix(T + V + np.diag(w * a0**2 * x * x)), sp.identity(nq)) + sp.kron(sp.identity(nx),
        sp.diags(w * n * 1.)) - w * a0 * sp.kron(sp.diags(x), a + a.T)
    e = np.sort(sla.eigsh(H.tocsc(), k=2, sigma=-.5, return_eigenvectors=False))
    return e[1] - e[0]


def c2(bad=False):
    """with places between, e^(-Q/2) is the slow field's end; a quick field only weighs on it: m + Q/2w"""
    m, V0, Q = 1., 12., 8
    s0, ws = well(m, V0, 0, 1), (.1, 30, 300) if not bad else (.1, .1, .1)
    r = [-math.log(well(m, V0, Q, w) / s0) / (Q / 2) for w in ws]
    drag = [-math.log(well(m + Q / 2 / w, V0, 0, 1) / s0) / (Q / 2) for w in (30, 300)]
    ok = .7 < r[0] < 1 and r[1] < .12 and r[2] < .02 and abs(r[2] / drag[1] - 1) < .05
    return ok, "part of Q/2 paid, field 0.014; 4.3; 43 times the hill's pace: %s; by weight alone %s" % (fmt(r),
                                                                                                         fmt(drag))


def c3(bad=False):
    """a row, by its total push: K like steps, the speed of the best packet against the bare row"""
    n, out = 36, []
    a = np.diag(np.sqrt(np.arange(1, n + 40)), 1)
    for Q, K in ((20, 2), (20, 4), (40, 5), (40, 10), (100, 10), (100, 25)):
        q = Q / K**2 if not bad else Q / K
        D = sl.expm(math.sqrt(q) * (a.T - a))[:n, :n]
        ks, g = np.linspace(0, np.pi, 41), .02
        E = [np.linalg.eigvalsh(np.diag(np.arange(n) + 0j) - g * (np.exp(-1j * k) * D + np.exp(1j * k) * D.T))[0]
             for k in ks]
        out.append((2 * g / np.max(np.gradient(E, ks)), math.exp(Q / 2 / K**2), math.exp(Q / 2 / K)))
    ok = max(abs(o[0] / o[1] - 1) for o in out) < .01 and min(o[2] / o[0] for o in out) > 5
    return ok, "time over a bare row %s; e^(Q/2K^2) %s" % (fmt([o[0] for o in out]), fmt([o[1] for o in out]))


def c4(bad=False):
    """a row where every spot has a wave of its own: any two spots differ by Q, and no number of steps mends it"""
    n, g, out = 8, .02, []
    I, a = np.eye(n), np.diag(np.sqrt(np.arange(1, n)), 1)
    N = np.diag(np.arange(n) * 1.)
    k3 = lambda A, B, C: np.kron(np.kron(A, B), C)
    ix = np.arange(n**3).reshape(n, n, n)
    P = np.zeros((n**3, n**3))
    P[ix.ravel(), np.transpose(ix, (2, 0, 1)).ravel()] = 1
    for Q in (1, 2):
        al = math.sqrt(Q / 2) if not bad else math.sqrt(Q / 2) / 3
        H0 = k3(N, I, I) + k3(I, N, I) + k3(I, I, N) - al * k3(a + a.T, I, I) + al * al * np.eye(n**3)
        e = [sl.eigh(H0 - g * (np.exp(-1j * k) * P + np.exp(1j * k) * P.T), eigvals_only=True,
                     subset_by_index=[0, 0])[0] for k in (0, 2 * np.pi / 3)]
        out.append(-math.log((e[1] - e[0]) / 3 / g) / (Q / 2))
    return min(out) > .97, "each step pays %s of the whole Q/2" % fmt(out)


def c5(bad=False):
    """a sharp start at one end: like steps, graded steps, loose ends"""
    def best(gs, T, nt=2500):
        e, U = sl.eigh_tridiagonal(np.zeros(len(gs) + 1), gs)
        A, p = U[-1] * U[0], 0
        for t in np.array_split(np.linspace(0, T, nt), 10):
            p = max(p, (abs(A @ np.exp(-1j * np.outer(e, t))) ** 2).max())
        return p
    K = 400
    j = np.arange(1, K + 1)
    like = [best(np.ones(k), .62 * k) * k ** (2 / 3) for k in (100, 200, 400)]
    g = np.sqrt(j * (K + 1 - j)) if not bad else np.ones(K)
    loose = np.ones(K)
    loose[[0, -1]] = .02 if not bad else 1
    r = best(g / g.max(), 1.7 * K / 2), best(loose, 8.5 * K / 2, 6000)
    return like == sorted(like) and like[-1] < 7.29 and r[0] > .999 and r[1] > .97, "like: chance x K^(2/3) %s; 400 " \
        "steps, graded %.4f; loose ends %.3f" % (fmt(like), *r)


# ------------------------------------------------------------------------------------------------ the law itself
def ties(n, l, k):
    """weak fields, one wave k in n ways: ties, their heirs, those that clash, waves left"""
    E = []
    for i in range(n):
        for j in range(i, n):
            e = np.zeros((n, n))
            e[i, j] = e[j, i] = 1 if i == j else 2**-.5
            E.append(e)
    M, k2, tr = len(E), k @ k, np.trace
    V = lambda a, b: .25 * k2 * np.sum(a * b) - .5 * (k @ a) @ (k @ b) + .25 * (k @ a @ k * tr(b) + k @ b @ k * tr(a)) \
        - .25 * k2 * tr(a) * tr(b)
    W = np.array([[2 * V(a, b) for b in E] for a in E])
    Kin = np.array([[2 * (np.sum(a * b) - l * tr(a) * tr(b)) for b in E] for a in E])
    O, I = np.zeros((M, M)), np.eye(M)
    A, J = np.block([[O, Kin], [-W, O]]), np.block([[O, I], [-I, O]])
    C = np.array([[k @ e @ k - k2 * tr(e) for e in E] + [0] * M] + [[0] * M + [(k @ e)[i] for e in E] for i in
                                                                   range(n)], float)
    rank = lambda X: np.linalg.matrix_rank(X, tol=1e-8)
    first = r = rank(C)
    while rank(np.vstack([C, C @ A])) > r:
        C = np.linalg.svd(np.vstack([C, C @ A]))[2][:rank(np.vstack([C, C @ A]))]
        r = rank(C)
    clash = rank(C @ J @ C.T)
    return int(first), int(r), int(clash), int(2 * M - 2 * r + clash) // 2


def c6(bad=False):
    """right number: no tie is born and none clash; wrong: one more, two clash; 2 and 20 waves either way"""
    rng, u = np.random.default_rng(3), 1 if not bad else 1.1
    got = {(n, f): ties(n, f / (n - 1), rng.normal(size=n)) for n in (3, 7) for f in (u, 1.1, .9, 0)}
    ok = got[3, u] == (4, 4, 0, 2) and got[7, u] == (8, 8, 0, 20) and all(got[n, f] == (n + 1, n + 2, 2, 2 if n == 3
        else 20) for n in (3, 7) for f in (1.1, .9, 0))
    return ok, "; ".join("%d ways x%.1f: %d %d %d, %d waves" % (k + v) for k, v in got.items())


def c7(bad=False):
    """strong AND uneven, as plain ties: a length L(x) and a radius R(x) on a ring, any number of ways: the energy tie
    taken twice is the flow tie, only with 1/(n - 1)"""
    N = 64
    x = 2 * np.pi * np.arange(N) / N
    dx, kk = x[1], np.fft.fftfreq(N, 1 / N)
    kk[N // 2] = 0
    D = lambda f: np.fft.ifft(1j * kk * np.fft.fft(f)).real

    def H(z, w, n, l):
        L, R, P, S = z
        A, B, sq = L * P / 2, R * S / 2 / (n - 1), L * R ** (n - 1)
        Rc = (n - 1) * (n - 2) * (1 - (D(R) / L) ** 2) / R**2 - 2 * (n - 1) * D(D(R) / L) / (R * L)
        return np.sum(w * ((A * A + (n - 1) * B * B - l * (A + (n - 1) * B) ** 2) / sq - sq * (Rc + 1.4))) * dx

    def slope(z, w, n, l, h=1e-3):
        g = np.zeros((4, N))
        for a in range(4):
            for i in range(N):
                e = np.zeros((4, N))
                e[a, i] = h
                g[a, i] = sum(c * (H(z + m * e, w, n, l) - H(z - m * e, w, n, l)) for m, c in ((1, .75), (2, -.15),
                                                                                              (3, 1 / 60))) / h / dx
        return g
    out = []
    for n in (3, 7):
        for f in (1 if not bad else 1.05, 1.05, 0):
            r = np.random.default_rng(1)
            u = lambda a, b: a + b * sum(r.normal() * np.cos((m + 1) * x + r.uniform(0, 6.28)) / (m + 1) for m in (0, 1))
            z, w1, w2 = np.array([u(1.3, .15), u(1.6, .2), u(.4, .5), u(-.3, .6)]), u(1, .3), u(.7, .4)
            a, b = slope(z, w1, n, f / (n - 1)), slope(z, w2, n, f / (n - 1))
            br = np.sum(a[0] * b[2] + a[1] * b[3] - a[2] * b[0] - a[3] * b[1]) * dx
            L, R, P, S = z
            flow = np.sum((w1 * D(w2) - w2 * D(w1)) / L**2 * (S * D(R) - L * D(P))) * dx
            out.append(abs(br / flow - 1))
    return max(out[0], out[3]) < 1e-3 and min(out[1:3] +
        out[4:]) > .5, "miss over the flow tie, x1, x1.05, x0: 3 ways " \
        "%s; 7 ways %s" % (fmt(out[:3], "%.1e"), fmt(out[3:], "%.1e"))


def packet(K, c=1.):
    """size and one shape as one wave: u'' c + (k^2 + V e^(2 s a)) u = 0; the packet's middle against the plain path"""
    s, a0, a1, sig = math.sqrt(1.5), -3., .5, math.sqrt(K)
    k = K + np.linspace(-4, 4, int(24 * sig) | 1) * sig
    k = k[k > 0]
    om = lambda a, k=k, c=c: np.sqrt((k * k + K * K * np.exp(2 * s * a)) / c)
    u, v = 1 / np.sqrt(om(a0)) + 0j, -1j * np.sqrt(om(a0))
    n = int((a1 - a0) * om(a1).max() / .12)
    h = (a1 - a0) / n
    for i in range(n):
        a = a0 + i * h
        q0, q1, q2 = (om(a + z) ** 2 for z in (0, h / 2, h))
        k1, l1 = v, -q0 * u
        k2, l2 = v + h / 2 * l1, -q1 * (u + h / 2 * k1)
        k3, l3 = v + h / 2 * l2, -q1 * (u + h / 2 * k2)
        k4, l4 = v + h * l3, -q2 * (u + h * k3)
        u, v = u + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4), v + h / 6 * (l1 + 2 * l2 + 2 * l3 + l4)
    w = np.exp(-(k - K) ** 2 / 2 / sig**2)
    mid = np.sum(w * -np.gradient(np.unwrap(np.angle(u)), k)) / w.sum()
    x = np.linspace(a0, a1, 20001)
    return mid - np.trapezoid(K / np.sqrt(K * K + K * K * np.exp(2 * s * x)), x)


def c8(bad=False):
    """the middle runs on the plain path, off by a quarter as much at four times the action; wrong number: off
    for good"""
    r, w = [packet(K, 1 if not bad else 1.05) for K in (10, 40, 160)], [packet(K, 1.05) for K in (40, 160)]
    ok = abs(r[1] / r[0]) < .35 and abs(r[2] / r[1]) < .35 and abs(w[1] / w[0]) > .8
    return ok, "off by %s at 10, 40, 160; number wrong %s" % (fmt(r, "%.4f"), fmt(w, "%.3f"))


def c9(bad=False):
    """started onward, ended partly backward: e^(-2 pi k/s), s = root of n/(n - 1)"""
    from scipy.integrate import solve_ivp
    out = []
    for n in (3, 7):
        s = math.sqrt(n / (n - 1)) if not bad else 1.
        S = math.sqrt(n / (n - 1))
        for k in (1, 2):
            r = solve_ivp(lambda a, y: [y[1], -(k * k + np.exp(2 * S * a)) * y[0]], (-9 / S, 4 / S), [1 + 0j, -1j * k],
                          method="DOP853", rtol=1e-11, atol=1e-13)
            (u, v), a = r.y[:, -1], 4 / S
            w = math.sqrt(k * k + math.exp(2 * S * a))
            v = v + S * math.exp(2 * S * a) / w / (2 * w) * u
            out.append((abs(w * u - 1j * v) ** 2 / abs(w * u + 1j * v) ** 2, math.exp(-2 * math.pi * k / s)))
    return max(abs(a / b - 1) for a, b in out) < .02, "backward part %s" % fmt([a for a, b in out])


def c10(bad=False):
    """one direction, a minus field: the miss is -1 if no state may have a chance under nought, +1 if the lowest state is
    the one all falling letters kill; so 'the minus undoes the plus' hangs on the count chosen"""
    def norm(sign, count):
        # |L_-m on the lowest|^2 - (L_m kills) = c/12 (m^3 - m), from pairs of letters a, m - a
        def c(m):
            t = sum(Fr(a * (m - a), 2) for a in range(1, m))
            return t * 12 / (m**3 - m) if sign > 0 or count == "letters" or bad else -t * 12 / (m**3 - m)
        v = {c(m) for m in (2, 3, 4, 5)}
        return v.pop() if len(v) == 1 else None
    plus, chance, letters = norm(1, "chance"), norm(-1, "chance"), norm(-1, "letters")
    return plus + chance == 0 and plus + letters == 2, "plus %s; minus %s or %s: sum %s or %s" % (plus, chance, letters,
        plus + chance, plus + letters)


# ------------------------------------------------------------------------------------------------ the whole sky, one
# README
def ring(N, h):
    e = lambda k: 2 * np.sqrt(1 + h * h - 2 * h * np.cos(k))
    m = np.arange(N)
    return .25 * (np.sum(e((2 * m + 1) * np.pi / N)) - np.sum(e(2 * np.pi * m / N)))


def c11(bad=False):
    """a ring of tied places by its exact sum: the strength to turn it whole, and the time"""
    h = .4 if not bad else .95
    f = [(ring(N + 2, h) / ring(N, h)) ** .5 for N in (4, 6, 8, 10)]
    t = [math.pi / 2 / ring(N, .25) for N in (2, 4, 8)]
    ok = f == sorted(f) and f[-1] < .4 and all(abs(a / b - 1) < 1e-3 for a, b in zip(t, (51.04, 1315.9, 504766)))
    return ok, "a further place x %s; ticks at 2, 4, 8 places, piece 0.25: %s" % (fmt(f), fmt(t, "%.0f"))


def ops(N):
    X, Z, I = sp.csr_matrix([[0, 1.], [1, 0]]), sp.csr_matrix([[1., 0], [0, -1]]), sp.identity(2)

    def at(A, j):
        o = sp.identity(1)
        for i in range(N):
            o = sp.kron(o, A if i == j else I)
        return o.tocsr()
    return [at(X, j) for j in range(N)], [at(Z, j) for j in range(N)]


def c12(bad=False):
    """one README, two standings across the ring, a pull on the place where it stands: its link beside the
    whole ring's"""
    one = []
    for N in (4, 6, 8):
        X, Z = ops(N)
        H = -.4 * sum(X) - .3 * sum(Z) - sum(Z[j] @ Z[(j + 1) % N] for j in range(N))
        a, b = (Z[0], Z[N // 2]) if not bad else (Z[0], -4 * sum(Z))
        B = -.15 * sp.identity(2**N)
        e = np.linalg.eigvalsh(sp.bmat([[H + .5 * a, B], [B, H + .5 * b]]).toarray())
        one.append((e[1] - e[0]) / 2)
    whole = [ring(N, .4) for N in (4, 6, 8)]
    return max(one) / min(one) < 1.001 and one[-1] > .149 and whole[0] / whole[-1] > 50, "one README %s; whole " \
        "ring %s" % (
        fmt(one, "%.4f"), fmt(whole))


def c13(bad=False):
    """into one GIVEN sky: best chance in 40 ticks, in 4,000, and the bound at any time; and the level mirror sky, given
    its own time"""
    logs = []
    for n in (2, 4, 6):
        X, Z = ops(n)
        H = sum(.9 * X[i] + .35 * Z[i] for i in range(n)) + .4 * sum(Z[i] @ Z[i + 1] for i in range(n - 1))
        e, U = np.linalg.eigh(H.toarray())
        r, B = np.random.default_rng(11), []
        for _ in range(60):
            v = np.ones(1, complex)
            for i in range(n):
                a = r.normal(size=2) + 1j * r.normal(size=2)
                v = np.kron(v, a / np.linalg.norm(a))
            B.append(v if not bad else U @ (np.exp(-3j * e) * U[0]))
        A, row = (np.array(B).conj() @ U) * U[0], []
        for ts in (np.linspace(0, 40, 801), np.random.default_rng(1).uniform(0, 4000, 12000)):
            b = np.zeros(60)
            for c in np.array_split(ts, 12):
                b = np.maximum(b, (abs(A @ np.exp(-1j * np.outer(e, c))) ** 2).max(1))
            row.append(np.log(b).mean())
        logs.append(row + [np.log(abs(A).sum(1) ** 2).mean()])
    f = [math.exp((logs[-1][i] - logs[0][i]) / 4) for i in range(3)]
    X, Z = ops(6)
    e, U = np.linalg.eigh((-.4 * sum(X) - sum(Z[j] @ Z[(j + 1) % 6] for j in range(6))).toarray())
    T = math.pi / 2 / ring(6, .4)
    m = [max(abs((U[-1] * U[0]) @ np.exp(-1j * np.outer(e, np.linspace(0, t, 3000)))) ** 2) for t in (30, 1.1 * T)]
    return max(f) < .8 and f[0] < .6 and m[0] < .01 and m[1] > .95, "a place x %s (40 ticks, 4,000, any time); mirror " \
        "sky, 6 places: %.4f in 30 ticks, %.2f in %.0f" % (fmt(f, "%.2f"), m[0], m[1], 1.1 * T)


def c14(bad=False):
    """a field in our three ways: one thing set over settles, one heavier grows as the logarithm, all as the room"""
    def q(L, kind):
        k = 2 * np.pi * np.fft.fftfreq(L)
        a, b, c = np.meshgrid(k, k, k, indexing="ij")
        w2 = 4 * (np.sin(a / 2) ** 2 + np.sin(b / 2) ** 2 + np.sin(c / 2) ** 2)
        w2[0, 0, 0] = np.inf
        s = {"over": abs(np.exp(2j * a) - 1) ** 2, "heavy": 1.}[kind] if kind != "each" else abs(np.fft.fftn(
            np.random.default_rng(L).choice([-1., 1.], size=(L,) * 3))) ** 2
        return float((s / 2 / w2**1.5).sum() / L**3)
    o, h, e = ([q(L, k) for L in (8, 16, 32, 64)] for k in (("over", "heavy", "each") if not bad else ("heavy",) * 3))
    d = np.diff(h)
    ok = o[3] / o[2] < 1.005 and abs(d[2] / d[1] - 1) < .03 and abs(e[3] / e[2] / 8 - 1) < .05
    return ok, "set over %s; heavier %s; each %s (last over last)" % tuple(fmt([v / x[-1] for v in x], "%.4f") for x in
                                                                         (o, h, e))


# ------------------------------------------------------------------------------------------------ the hill, the bulk
# in motion
def c15(bad=False):
    """a ball between two thin planes of three ways: the hill's sums and the README's exponents"""
    p = 1.5 if not bad else 1.
    f = lambda z, x: np.maximum(1 - z * z, 0) ** p + np.maximum(1 - (x - z) ** 2, 0) ** p
    I = lambda x, u: np.trapezoid(np.sqrt(np.maximum(f(0., x) - f(u, x), 0)), u)
    s = [I(x, np.linspace(0, x, 40001)) for x in (1.2, 1.5, 2.)]
    mid = 2 * math.sqrt(1 - 2 ** (-1 / p))
    A = [r * math.sqrt(2 * M * h * M * 8.98755e16) / 1.054572e-34 for M, h, r in ((171.5, 5.6e-9, 8.49e-18), (6.817,
         8.2e-12, 2.135e-16))]
    near = I(1.001, np.linspace(0, 1.001, 400001)) / 1e-6
    ex, gap = [2 * a * s[0] for a in A], [math.sqrt(85 / a / near) for a in A]
    ok = abs(s[0] - .140) < 1e-3 and abs(s[1] - .62) < 2e-3 and abs(s[2] - 1.13) < 1e-3 and abs(mid - 1.2166) < 1e-4 \
        and abs(ex[0] / 1.2e23 - 1) < .03 and abs(ex[1] / 4.8e21 - 1) < .03 and abs(gap[0] / 1.27e-11 - 1) < .1
    return ok, "sums %s; midway lowest to %.4f r; exponents at 1.2 r %s; strength e^-85 at 1.0 r and %s" % (fmt(s),
        mid, fmt(ex), fmt(gap, "%.2g"))


def c16(bad=False):
    """gravity's leading waves down the depth, d/dt(q h') = d/dy(p dh/dy), p and q changing in the depth AND in time: how
    many totals are kept: one in a bulk of one piece, two only if it is cut"""
    def kept(cut):
        rng, n, rows = np.random.default_rng(5), 40, []
        base = rng.uniform(.3, 2, n - 1)
        for _ in range(12):
            p = base * np.exp(.5 * rng.normal(size=n - 1))
            if cut and not bad:
                p[n // 2] = 0
            rows.append(np.diag(-np.r_[p, 0] - np.r_[0, p]) + np.diag(p, 1) + np.diag(p, -1))
        s = np.linalg.svd(np.vstack(rows), compute_uv=False)
        return int((s < 1e-9 * s[0]).sum())
    return (kept(0), kept(1)) == (1, 2), "one piece, all in motion: %d; cut: %d" % (kept(0), kept(1))


def c17(bad=False):
    """light that leaves a plane shrinking, through a bulk with any motion: with energy never under nought it never grows
    again; with energy under nought it can"""
    def grows(sign, seed):
        rng, th = np.random.default_rng(seed), -.3
        for _ in range(3000):
            th += 2e-3 * (-th * th / 6 - sign * rng.gamma(.5) * (rng.random() < .3))
            if th > 0 or th < -50:
                return th > 0
        return False
    a, b = sum(grows(1 if not bad else -1, i) for i in range(20)), sum(grows(-1, i) for i in range(20))
    return a == 0 and b == 20, "grows again: %d of 20; with energy under nought %d of 20" % (a, b)


def c18(bad=False):
    """REACH's plain numbers"""
    n = [math.ceil(122 / -math.log10(p)) for p in (.5, .99 if not bad else .9)]
    half = Fr(1)
    for j in range(2, 400):
        half *= 1 - Fr(1, j * j)
    m = 4900 * 6.6743e-11 / (1.054572e-34 * 2.99792e8)
    return n == [406, 27951] and abs(half - .5) < .002 and abs(2 / math.pi * m / 6.6e18 - 1) < .01, "%d, %d; 1/j^2 " \
        "leaves %.3f; %.1e quanta a factor e" % (*n, half, 2 / math.pi * m)


def c19(bad=False):
    """where the size's number shows: growth squared over the pull, (n - 1)(n l - 1); DATA's 0.4987 gives 0.992"""
    r = lambda n, l: (n - 1) * (n * l - (1 if not bad else 0))
    out = [r(3, Fr(1, 2)), r(3, Fr(21, 40)), r(7, Fr(1, 6)), r(7, Fr(7, 40)), float(r(3, .4987))]
    return out[:4] == [1, Fr(23, 20), 1, Fr(27, 20)] and abs(out[4] - .992) < 5e-4, fmt([float(x) for x in out], "%.4g")


CHECKS = [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13, c14, c15, c16, c17, c18, c19]


def run(bad=False):
    wrong = 0
    for f in CHECKS:
        t = time.time()
        try:
            ok, text = f(bad)
        except (ArithmeticError, ValueError) as err:
            ok, text = False, repr(err)
        good = ok != bad
        wrong += not good
        print("%-4s%-7s%5.1f s  %s" % (f.__name__, ("ok" if not bad else "caught") if good else "FAIL", time.time() - t,
                                      text if not bad or not good else ""), flush=True)
    print("%d checks, %d wrong%s" % (len(CHECKS), wrong, " (broken copies)" if bad else ""))
    return wrong


def words():
    """each old word is gone from its page or stands once (a line break counts as a space); lengths; the map's text"""
    page = open(os.path.join(HERE, "..", "CHECK-TESTS-907.md"), encoding="utf8").read()
    flat = lambda s: re.sub(r"\s+", " ", s.replace("¦", "|"))
    wrong = n = 0
    for row in re.findall(r"^\| \*\*In `([^`]+)`:\*\* \| (.*) \|$", page, re.M):
        path = os.path.join(HERE, "..", row[0])
        text = flat(open(path, encoding="utf8").read())
        pairs = re.findall(r"«([^«»]*)» → «([^«»]*)»", row[1])
        assert len(pairs) == row[1].count("→"), (row[0], len(pairs), row[1].count("→"))
        for old, new in pairs:
            n += 1
            c = text.count(flat(old))
            if c > 1:      # in the record they are worked in: gone, or standing once
                wrong += 1
                print("STANDS %d TIMES in %s: %s" % (c, row[0], old[:90]))
        print(row[0], len(pairs), "changes")
    lines = page.rstrip("\n").split("\n")
    long_ = [i + 1 for i, l in enumerate(lines) if len(l) > 121 and not l.startswith("| **In `")]
    m = page[page.rfind("**For M, in plain words"):]
    m = m[m.index("**", 3) + 2:]
    box = " ".join(l[2:] for l in lines if l.startswith("> ")).replace("*", "")
    print("%d pairs, %d wrong; lines %d; too long %s; for M %d words; map %d words" % (n, wrong, len(lines), long_,
        len(m.split()), len(box.split())))
    return wrong


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--words" in a:
        sys.exit(bool(words()))
    w = 0
    if "--mutants" not in a:
        w += run()
    if "--selftest" not in a:
        w += run(True)
    sys.exit(bool(w))
