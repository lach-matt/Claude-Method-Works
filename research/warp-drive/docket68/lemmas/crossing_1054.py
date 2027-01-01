#!/usr/bin/env python3
"""crossing_1054.py -- item 1054, V: the hill of degree 4 tried in the bulk's equations (B1), (B2), plain stiffness.  Own code, numbers.
Units: a bare sheet's width and each field's rest value are 1.  Hill = 1/2 sum u_I^2 + t sum_(I<J) u_I u_J + V0,  u_I = F_I^2 - 1,
t the touch (0 none, 1 round).  kap = k8 x rest value^2; a thin sheet of reach l has kap = 9 width/l.
Run: python3.11 -B crossing_1054.py [--selftest | --mutants | --numbers]"""
import os
for _k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_k, "1")
import sys, math, time, warnings
from functools import lru_cache
import numpy as np
import scipy.sparse as ss
import scipy.sparse.linalg as sl
warnings.filterwarnings('ignore')
dg, kron = ss.diags, ss.kron


def d2(n, h, odd):
    """second slope on 0..n, mirrored at 0 (odd or even)"""
    D = dg([np.ones(n), -2 * np.ones(n + 1), np.ones(n)], [-1, 0, 1]).tolil()
    if not odd:
        D[0, 1] = 2
    return (D / h**2).tocsr()


def hill(P, t, mult):
    u = [p * p - 1 for p in P]; S = sum(m * q for m, q in zip(mult, u)); Q = sum(m * q * q for m, q in zip(mult, u))
    V = .5 * Q + .5 * t * (S * S - Q)
    return V, [2 * p * ((1 - t) * q + t * S) for p, q in zip(P, u)], S, u


def hess(P, t, mult):
    """d(slope of field i)/d(value j), j moved with all its copies"""
    _, _, S, u = hill(P, t, mult)
    return [[4 * t * m * P[i] * P[j] + (i == j) * (2 * ((1 - t) * u[i] + t * S) + 4 * (1 - t) * P[i]**2) for j, m in enumerate(mult)]
            for i in range(len(P))]


# ---------- one way ----------
@lru_cache(None)
def sheet(t, k=1, L=14., n=1400):
    """k fields turn together on a straight road, 4-k stay and give way: z, turning field, staying field, push, weight - push across"""
    h = L / n; z = np.arange(n + 1) * h; a, b = np.tanh(z), np.ones(n + 1); mult = (k, 4 - k); Da, Db = d2(n, h, True), d2(n, h, False)
    for _ in range(60):
        V, g, _, _ = hill((a, b), t, mult); H = hess((a, b), t, mult)
        F = np.r_[Da @ a - g[0], Db @ b - g[1]]; J = ss.bmat([[Da - dg(H[0][0]), -dg(H[0][1])], [-dg(H[1][0]), Db - dg(H[1][1])]]).tolil()
        for r, v in ((0, a[0]), (n, a[-1] - 1), (2 * n + 1, b[-1] - 1)):
            J[r, :] = 0; J[r, r] = 1; F[r] = v
        if k == 4:
            J[n + 1:, :] = 0; J[n + 1:, n + 1:] = ss.identity(n + 1); F[n + 1:] = 0
        s = sl.spsolve(J.tocsc(), -F); a = a + s[:n + 1]; b = b + s[n + 1:]
        if np.abs(s).max() < 1e-11:
            break
    K = .5 * (k * np.gradient(a, h)**2 + (4 - k) * np.gradient(b, h)**2); V = hill((a, b), t, mult)[0]
    return z, a, b, 2 * np.trapezoid(K + V, z), 2 * np.trapezoid(K - V, z)


def least_angle(t):
    q = sheet(t, 2)[3] / 2 / sheet(t, 1)[3]; return math.degrees(2 * math.acos(min(1, q)))


def c01(m=0):
    """One sheet: push 4/3 without touch; weight and push across cancel inside it at every touch"""
    w = max(abs(sheet(t)[4]) for t in (-.3, -.1, 0., .5, .75)); e = abs(sheet(0.)[3] - 4 / 3 * (1 + .01 * m)); return max(w, e), w < 1e-4 and e < 1e-4


def c02(m=0):
    """Least angle of a crossing, 2 acos(two together / twice one): 0 for touch >= 0; 38.8, 60.1, 86.8 deg for touch -0.1, -0.2, -0.3;
    square crossings open up under touch -0.308"""
    a = [least_angle(t) for t in (-.1, -.2, -.3)]; w = max(abs(p - q) for p, q in zip(a, (38.8, 60.1 + 5 * m, 86.8))); lo, hi = -.32, -.3
    for _ in range(9):
        c = (lo + hi) / 2; lo, hi = (c, hi) if least_angle(c) > 90 else (lo, c)
    return w, w < .1 and abs(lo + .3076) < 5e-4 and least_angle(0.) < .3 and least_angle(.3) == 0


# ---------- two ways, no gravity ----------
@lru_cache(None)
def square(t, L=9., n=45):
    """two sheets at right angles, fields 1 and 2 turn, 3 and 4 give way: one quarter, far edges held at single sheets"""
    h = L / n; z, a1, b1, T, _ = sheet(t, 1, L, n); I = ss.identity(n + 1); O, E = d2(n, h, True), d2(n, h, False); mult = (1, 1, 2)
    Ls = (kron(O, I) + kron(I, E), kron(E, I) + kron(I, O), kron(E, I) + kron(I, E)); P = [np.outer(a1, b1), np.outer(b1, a1), np.outer(b1, b1)]
    for p, e, f in zip(P, (b1, a1, b1), (a1, b1, b1)):
        p[-1, :] = e; p[:, -1] = f
    out = np.zeros((n + 1, n + 1), bool); out[-1] = out[:, -1] = True; f1, f2 = out.copy(), out.copy(); f1[0] = True; f2[:, 0] = True
    free = ~np.concatenate([q.ravel() for q in (f1, f2, out)]); P = [p.ravel() for p in P]; N = (n + 1)**2
    for _ in range(40):
        g = hill(P, t, mult)[1]; H = hess(P, t, mult); F = np.concatenate([Ls[i] @ P[i] - g[i] for i in range(3)])
        J = ss.bmat([[(Ls[i] if i == j else 0 * Ls[i]) - dg(H[i][j]) for j in range(3)] for i in range(3)]).tocsr()[free][:, free].tocsc()
        s = np.zeros(3 * N); s[free] = sl.spsolve(J, -F[free]); s *= min(1, .5 / np.abs(s).max()); P = [p + s[i * N:(i + 1) * N] for i, p in enumerate(P)]
        if np.abs(s).max() < 1e-10:
            break
    P = [p.reshape(n + 1, n + 1) for p in P]; w = np.ones(n + 1); w[0] = w[-1] = .5
    K = sum(k * 2 * ((np.diff(p, axis=0)**2 * w).sum() + (np.diff(p, axis=1)**2 * w[:, None]).sum()) for k, p in zip(mult, P))
    V = 4 * h * h * (hill(P, t, mult)[0] * np.outer(w, w)).sum(); k1 = ((np.diff(a1)**2).sum() + 3 * (np.diff(b1)**2).sum()) / h
    v1 = 2 * h * (hill((a1, b1), t, (1, 3))[0] * w).sum(); return P, h, K - 4 * L * k1, V - 4 * L * v1


def c03(m=0):
    """A crossing's own weight is all turning and no hill (exact: conserved pushes); 4 x touch for a small touch, in rest value^2"""
    w = max(abs(square(t)[3]) for t in (-.2, .05, .5)); r = square(.05)[2] / .2; s = [square(t)[2] for t in (-.2, 0., .5)]
    return w, w < .006 and .9 < r < 1 and s[0] < -1 and abs(s[1]) < 1e-9 and s[2] > 1.1 + m


def lowest(t, P, h):
    """lowest wave on the square crossing, each kind of mirror taken by itself, far edges held"""
    n = P[0].shape[0] - 1; H = hess([p.ravel() for p in P], t, (1, 1, 2)); out = []; q2 = math.sqrt(2)
    def one(par):
        D = d2(n, h, True).tolil(); k = np.arange(n + 1) < n
        if par > 0:
            D[0, 1] = D[1, 0] = q2 / h**2
        else:
            k[0] = False
        return D.tocsr(), k
    for p in (1, -1):
        for q in (1, -1):
            M, keep = [], []
            for u, v in ((p, q), (-p, -q), (-p, q)):
                (D1, k1), (D2, k2) = one(u), one(v); I = ss.identity(n + 1); M.append(-(kron(D1, I) + kron(I, D2))); keep.append(np.outer(k1, k2).ravel())
            k = np.concatenate(keep); A = [[H[i][j] * (q2 if (i, j) in ((2, 0), (2, 1)) else 1 / q2 if (i, j) in ((0, 2), (1, 2)) else 1) for j in range(3)] for i in range(3)]
            B = ss.bmat([[(M[i] if i == j else 0 * M[i]) + dg(A[i][j]) for j in range(3)] for i in range(3)]).tocsr()[k][:, k].tocsc()
            out.append(sl.eigsh(B, k=1, sigma=-.8, return_eigenvectors=False)[0])
    return min(out)


def c04(m=0):
    """Without gravity the square crossing stands: no wave under nought for touch -0.3 to 0.9 (lowest: bare bending, (pi/18)^2)"""
    e = [lowest(t, *square(t)[:2]) for t in (-.3, 0., .5, .9)]; return min(e), min(e) > 0 and abs(e[1] - (math.pi / 18)**2) < (1e-3 if not m else -1)


def c05(m=0):
    """One field alone has a crossing, too (known in print), and it falls: one wave under nought"""
    L, n = 9., 60; h = L / n; z = np.arange(n + 1) * h; I = ss.identity(n + 1); O = d2(n, h, True); Ls = kron(O, I) + kron(I, O)
    u = np.outer(np.tanh(z), np.tanh(z)); fix = np.zeros((n + 1, n + 1), bool); fix[0] = fix[:, 0] = fix[-1] = fix[:, -1] = True; fr = ~fix.ravel(); u = u.ravel()
    for _ in range(40):
        s = sl.spsolve((Ls - dg(6 * u * u - 2)).tocsr()[fr][:, fr].tocsc(), -(Ls @ u - 2 * u * (u * u - 1))[fr]); u[fr] += s
        if np.abs(s).max() < 1e-10:
            break
    D = d2(n, h, True).tolil(); D[0, 1] = D[1, 0] = math.sqrt(2) / h**2; k = np.arange(n + 1) < n; k = np.outer(k, k).ravel(); D = D.tocsr()
    M = (-(kron(D, I) + kron(I, D)) + dg(6 * u * u - 2 + 2 * m)).tocsr()[k][:, k].tocsc(); e = sl.eigsh(M, k=1, sigma=-3, return_eigenvectors=False)[0]
    return e, e < -.1


def c06(m=0):
    """A round hill's sheet unwinds through the other fields: -2/cosh^2 for them, lowest -1 (exact); so no sheet stands there"""
    n, h = 1500, .01; z = np.arange(n + 1) * h; D = d2(n, h, True).tolil(); D[0, 1] = D[1, 0] = math.sqrt(2) / h**2
    M = (-D.tocsr() + dg((2 - 2 * m) * (np.tanh(z)**2 - 1))).tocsc(); e = sl.eigsh(M, k=1, sigma=-2, return_eigenvectors=False)[0]; return e + 1, abs(e + 1) < 1e-3


def slant(t, deg, L=14., n=42, m=6., steps=900):
    """two sheets that lean by deg towards each other, held far out, the middle let go; where the two fields part between them"""
    th = math.radians(deg); h = L / n; z, a1, b1, _, _ = sheet(t, 1, 40., 2000); zz = np.r_[-z[::-1], z[1:]]; aa = np.r_[-a1[::-1], a1[1:]]; bb = np.r_[b1[::-1], b1[1:]]
    g = np.arange(n + 1) * h; X, Y = np.meshgrid(g, g, indexing='ij'); s, c = math.sin(th / 2), math.cos(th / 2); f = lambda u, v: np.interp(u, zz, v)
    u1, u2 = c * Y - s * X, c * Y + s * X; p1, p2 = f(u1, aa) * f(u2, bb), f(u2, aa) * f(u1, bb); q = [(p1 + p2).ravel(), (p2 - p1).ravel(), (f(u1, bb) * f(u2, bb)).ravel()]
    O, E, I = d2(n, h, True), d2(n, h, False), ss.identity(n + 1); Ls = [(kron(E, I) + kron(I, O)).tocsr(), (kron(O, I) + kron(I, E)).tocsr(), (kron(E, I) + kron(I, E)).tocsr()]
    out = ((X == L) | (Y == L)).ravel(); fr = [~(out | (Y == 0).ravel()), ~(out | (X == 0).ravel()), ~out]
    lu = [sl.splu((m * ss.identity(k.sum()) - M[k][:, k]).tocsc()) for M, k in zip(Ls, fr)]
    for it in range(steps):
        g3 = hill(((q[0] - q[1]) / 2, (q[0] + q[1]) / 2, q[2]), t, (1, 1, 2))[1]; G = (g3[0] + g3[1], g3[1] - g3[0], g3[2]); r = [(M @ p - v)[k] for M, p, v, k in zip(Ls, q, G, fr)]
        for p, k, l, v in zip(q, fr, lu, r):
            p[k] += 1.6 * l.solve(v)
        if it % 50 == 0 and max(np.abs(v).max() for v in r) < 1e-5:
            break
    row = np.abs(q[1].reshape(n + 1, n + 1)[:, 0]); return float(np.interp(.5 * row.max(), row, g)), math.atanh(.5) / s


def c07(m=0):
    """Let go: at 60 deg a crossing holds without touch (fields part at the bare 1.10) and opens into a web at touch -0.3 (5 widths and more)"""
    a, b0 = slant(0., 60); b, _ = slant(-.3 if not m else -.05, 60); return b, abs(a - b0) < .05 and b > 5


def held(t, L=14., n=600):
    """waves held on one sheet, squares of their weights; edge: where waves run off"""
    z, a, b, _, _ = sheet(t, 1, L, n); h = L / n; H = hess((a, b), t, (1, 3)); q3 = math.sqrt(3); edge = 4 * min(1 - t, 1 + 3 * t); own, oth = [], []
    def one(par):
        D = d2(n, h, True).tolil(); k = np.arange(n + 1) < n
        if par > 0:
            D[0, 1] = D[1, 0] = math.sqrt(2) / h**2
        else:
            k[0] = False
        return -D.tocsr(), k
    for p in (1, -1):
        (D, k), (E, j) = one(p), one(-p); U = H[1][1] - 4 * t * 3 * b * b
        M = (D + dg(U)).tocsr()[k][:, k].tocsc(); oth += [e for e in sl.eigsh(M, k=3, sigma=-.5, return_eigenvectors=False) if e < 4 * (1 - t) - .02]
        X = dg(4 * t * q3 * a * b); M = ss.bmat([[D + dg(H[0][0]), X], [X, E + dg(H[1][1])]]).tocsr()[np.r_[k, j]][:, np.r_[k, j]].tocsc()
        own += [e for e in sl.eigsh(M, k=3, sigma=-.5, return_eigenvectors=False) if e < edge - .02]
    return edge, sorted(own), sorted(oth)


def c08(m=0):
    """On one sheet its own field holds two waves and no third, at any touch tried: nought, and one at 0.75 to 0.94 of the edge (squares),
    least, 3/4, without touch; the other fields hold none for touch >= 0"""
    r = []
    for t in (-.3, -.2, -.1, 0., .05, .25, .5, .75, .9):
        e, own, oth = held(t); r.append(own[1] / e)
        if len(own) != 2 or abs(own[0]) > 2e-3 or (t >= 0 and oth):
            return 9., False
    return min(r), abs(min(r) - .75 - .05 * m) < 1e-3 and r.index(min(r)) == 3 and max(r) < .94


# ---------- four ways, four fields, no gravity ----------
def many(k, t, L=4.9, N=14):
    """k of the four fields turn, each across its own way; energy of the box, turning and hill"""
    h = L / N; y = np.arange(N + 1) * h; w = np.ones(N + 1) * h; w[0] = w[-1] = h / 2; ax = lambda M, f, j: np.moveaxis(np.tensordot(M, f, axes=(1, j)), 0, j)
    sh = lambda v, j: v.reshape([-1 if i == j else 1 for i in range(k)])
    def op(odd):
        M = d2(N, h, odd).toarray(); M[N, N - 1] = 2 / h**2; v = np.ones(N + 1); v[-1] = .5
        if odd:
            M[0] = 0; M[:, 0] = 0; M[0, 0] = -2 / h**2
        else:
            v[0] = .5
        s = np.sqrt(v); S = s[:, None] * M / s; e, U = np.linalg.eigh(-(S + S.T) / 2); return M, e, U.T * s, U / s[:, None]
    O, E = op(True), op(False); pick = lambda own, j: O if j == own else E
    lap = lambda f, own: sum(ax(pick(own, j)[0], f, j) for j in range(k))
    def prec(f, own):
        e = 0
        for j in range(k):
            f = ax(pick(own, j)[2], f, j); e = e + sh(pick(own, j)[1], j)
        f = f / (e + 3.5)
        for j in range(k):
            f = ax(pick(own, j)[3], f, j)
        return f
    f, X = sh(np.tanh(y), 0) * np.ones([N + 1] * k), np.ones([N + 1] * k); hs, rs = [], []
    for it in range(200):
        P = [np.moveaxis(f, 0, j) for j in range(k)]; S = sum(p * p - 1 for p in P) + (4 - k) * (X * X - 1)
        r = lap(f, 0) - 2 * f * ((1 - t) * (f * f - 1) + t * S); r[0] = 0; g = [prec(r, 0).ravel()]; v = [f.ravel()]
        if k < 4:
            g.append(prec(lap(X, -1) - 2 * X * ((1 - t) * (X * X - 1) + t * S), -1).ravel()); v.append(X.ravel())
        g, v = np.concatenate(g), np.concatenate(v)
        if np.abs(g).max() < 1e-7:
            break
        hs, rs = (hs + [v])[-5:], (rs + [g])[-5:]; Rm = np.array(rs); G = Rm @ Rm.T; c = np.linalg.solve(G + 1e-12 * np.trace(G) * np.eye(len(G)), np.ones(len(G))); c /= c.sum()
        v = sum(ci * (p + q) for ci, p, q in zip(c, hs, rs)); f = v[:f.size].reshape(f.shape); X = v[f.size:].reshape(X.shape) if k < 4 else X
    P = [np.moveaxis(f, 0, j) for j in range(k)] + [X]; mult = [1] * k + [4 - k]; W = np.ones([N + 1] * k)
    for j in range(k):
        W = W * sh(w, j)
    def turn(p):
        s = 0
        for j in range(k):
            q = np.diff(p, axis=j)**2 / h
            for i in range(k):
                q = q * (sh(w, i) if i != j else 1)
            s += .5 * q.sum()
        return s * 2**k
    return k * turn(f) + (4 - k) * turn(X), 2**k * (hill(P, t, mult)[0] * W).sum(), np.abs(g).max()


@lru_cache(None)
def meets(t, L=4.9, N=14):
    """own weights (turning, hill) of 1, 2, 3 sheets and of all four where they meet"""
    E = [many(k, t, L, N) for k in (1, 2, 3, 4)]; out = []
    for k in range(1, 5):
        out.append([E[k - 1][q] - sum(math.comb(k, j) * (2 * L)**(k - j) * out[j - 1][q] for j in range(1, k)) for q in (0, 1)])
    return out, max(e[2] for e in E)


def c09(m=0):
    """All four fields across four ways: settled; where k sheets meet, hill part = -(k-2)/k x turning part (exact law; coarse grid: 1 in 10)"""
    w, r = meets(.25); a = w[2][1] / w[2][0]; b = w[3][1] / w[3][0]; return r, r < 1e-7 and abs(w[1][1]) < .02 and abs(a + 1 / 3) < .034 and abs(b + 1 / (2 + m)) < .05


# ---------- with gravity ----------
def oneway(kap, h=.02):
    """one sheet, flat sky, eight directions, gravity in full: V0 found by shooting; returns V0, reach, 2 x int (slope)^2"""
    def run(V0):
        f, p, q, I, z = 0., math.sqrt(max(0., 1 + 2 * V0)), 0., 0., 0.; d = lambda f, p, q: (p, 2 * f * (f * f - 1) - 7 * q * p, -kap * p * p / 6)
        while z < 40:
            k1 = d(f, p, q); k2 = d(f + h / 2 * k1[0], p + h / 2 * k1[1], q + h / 2 * k1[2]); k3 = d(f + h / 2 * k2[0], p + h / 2 * k2[1], q + h / 2 * k2[2])
            k4 = d(f + h * k3[0], p + h * k3[1], q + h * k3[2]); df, dp, dq = (h / 6 * (a + 2 * b + 2 * c + e) for a, b, c, e in zip(k1, k2, k3, k4))
            I += h * (p * p + (p + dp)**2) / 2; f += df; p += dp; q += dq; z += h
            if f > 1:
                return 1, I
            if p < 0:
                return -1, I
        return 0, I
    lo, hi = -.5, 0.
    for _ in range(45):
        V0 = (lo + hi) / 2; s, I = run(V0); lo, hi = (lo, V0) if s > 0 else (V0, hi)
    return V0, math.sqrt(-21 / V0 / kap), 2 * I


def c10(m=0):
    """One way, in full: the hill of degree 4 holds a flat sky for just one V0; push 12/(k8 reach) at any width; kap = 9 width/reach if thin"""
    w = 0
    for kap in (.05, 1.):
        V0, l, I = oneway(kap); w = max(w, abs(I * kap * l / (12 + m) - 1))
        if kap < .1:
            thin = abs(9 / l / kap - 1)
    return w, w < 2e-3 and thin < .02


class Both:
    """two sheets, two fields and two that give way, gravity in full: ds2 = e^(2A)(six flat) + e^(2B)(dy1^2 + dy2^2).  Unknown A, B, fields, V0.
    Two of Einstein's rules (parts 12 and 11 - 22) aren't used: they test the answer"""
    def __init__(s, t, kap, push, weight, n=30, L=10.):
        s.t, s.kap, s.n, s.L = t, kap, n, L; h = s.h = L / n; N = s.N = (n + 1)**2; y = np.arange(n + 1) * h; I = ss.identity(n + 1)
        def d1(odd):
            D = dg([-np.ones(n) / 2, np.ones(n) / 2], [-1, 1], shape=(n + 1, n + 1)).tolil(); D[0, 1] = 1. if odd else 0.; D[n, n - 2] = .5; D[n, n - 1] = -2; D[n, n] = 1.5
            return (D / h).tocsr()
        De, Do = d1(False), d1(True); Le, Lo = d2(n, h, False), d2(n, h, True); K = lambda P, Q: kron(P, Q).tocsr()
        s.D = {'e': (K(De, I), K(I, De)), 'a': (K(Do, I), K(I, De)), 'b': (K(De, I), K(I, Do))}
        s.Lp = {'e': K(Le, I) + K(I, Le), 'a': K(Lo, I) + K(I, Le), 'b': K(Le, I) + K(I, Lo)}; s.L12, s.Ld = K(De, De), K(Le, I) - K(I, Le)
        Y1, Y2 = (q.ravel() for q in np.meshgrid(y, y, indexing='ij')); s.Y1, s.Y2 = Y1, Y2; s.e1 = Y1 == L; s.e2 = (Y2 == L) & ~s.e1
        # far rule: each sheet, far out, keeps its look when all lengths grow together; the crossing may leave a cone, angle less by k8 x weight
        s.dl = kap * weight / 2 / math.pi; s.c = 12 / (kap * push); w = Y1 + 1j * Y2 + 1e-300; p = 1 - s.dl; v = -1j * w; s.xi = ((w + s.c * w**s.dl) / p, 1j * (v + s.c * v**s.dl) / p)
        g = lambda q: (1 + s.c * s.dl * np.maximum(np.abs(q), h)**(s.dl - 1) * np.cos((s.dl - 1) * np.angle(q))) / p; s.div = s.e1 * g(w) + s.e2 * g(v)
        k = kap * push / 12; F = 1 + k * (np.log(np.cosh(Y1)) + np.log(np.cosh(Y2))); s.V0 = -42 * k * k / kap
        s.u = np.concatenate([-np.log(F), -np.log(F), np.tanh(Y1 / F), np.tanh(Y2 / F), np.ones(N)])

    def solve(s):
        N, kap, typ, mult = s.N, s.kap, ('a', 'b', 'e'), (1, 1, 2); inn = (~(s.e1 | s.e2)).astype(float); O = ss.csr_matrix((N, N)); D1, D2 = s.D['e']
        far = [dg(s.e1 * s.xi[0].real + s.e2 * s.xi[1].real) @ s.D[q][0] + dg(s.e1 * s.xi[0].imag + s.e2 * s.xi[1].imag) @ s.D[q][1] for q in ('e', 'e') + typ]
        for s.it in range(40):
            A, B, *P = (s.u[i * N:(i + 1) * N] for i in range(5)); hv, g, _, _ = hill(P, s.t, mult); H = hess(P, s.t, mult); V = hv + s.V0; e = np.exp(2 * B); A1, A2 = D1 @ A, D2 @ A
            gr = [(s.D[q][0] @ p, s.D[q][1] @ p) for q, p in zip(typ, P)]; gA = A1**2 + A2**2; dA = dg(2 * A1) @ D1 + dg(2 * A2) @ D2; T = sum(k * (a * a + b * b) for k, (a, b) in zip(mult, gr))
            Rs = [s.Lp['e'] @ A + 6 * gA + kap / 3 * e * V, s.Lp['e'] @ B - 15 * gA + kap / 2 * T - 2 * kap / 3 * e * V] + [s.Lp[q] @ p + 6 * (A1 * a + A2 * b) - e * v for q, p, (a, b), v in zip(typ, P, gr, g)]
            rows = [[s.Lp['e'] + 6 * dA, dg(2 * kap / 3 * e * V)] + [dg(kap / 3 * e * k * v) for k, v in zip(mult, g)],
                    [-15 * dA, s.Lp['e'] - dg(4 * kap / 3 * e * V)] + [k * kap * (dg(a) @ s.D[q][0] + dg(b) @ s.D[q][1]) - dg(2 * kap / 3 * e * k * v) for k, q, (a, b), v in zip(mult, typ, gr, g)]]
            for i, q in enumerate(typ):
                rows.append([6 * (dg(gr[i][0]) @ D1 + dg(gr[i][1]) @ D2), -dg(2 * e * g[i])] + [-dg(e * H[i][j]) + ((s.Lp[q] + 6 * (dg(A1) @ s.D[q][0] + dg(A2) @ s.D[q][1])) if i == j else O) for j in range(3)])
            for i in range(5):
                Rs[i] = inn * Rs[i] + far[i] @ s.u[i * N:(i + 1) * N] + (1 - inn) * (1, s.div, 0, 0, 0)[i]; rows[i] = [dg(inn) @ M + (far[i] if i == j else O) for j, M in enumerate(rows[i])]
            Rv = np.concatenate(Rs); fix = np.concatenate([np.zeros(2 * N, bool), s.Y1 == 0, s.Y2 == 0, np.zeros(N, bool)]); Rv[fix] = s.u[fix]; J = dg((~fix).astype(float)) @ ss.bmat(rows).tocsr() + dg(fix.astype(float))
            col = np.concatenate([inn * kap / 3 * e, -inn * 2 * kap / 3 * e, np.zeros(3 * N)])[:, None]; row = np.zeros((1, 5 * N)); row[0, 0] = 1
            st = sl.spsolve(ss.bmat([[J, ss.csr_matrix(col)], [ss.csr_matrix(row), None]]).tocsc(), -np.r_[Rv, s.u[0]]); f = min(1, .7 / np.abs(st[:-1]).max()); s.u += f * st[:-1]; s.V0 += f * st[-1]
            if np.abs(st).max() < 1e-8:
                break
        return s

    def read(s):
        """V0; how far the two unused rules are broken (mean); light's hidden bend at the middle; its sum within 5 widths, over kap"""
        N, M, kap = s.N, s.n + 1, s.kap; A, B, *P = (s.u[i * N:(i + 1) * N] for i in range(5)); D1, D2 = s.D['e']; A1, A2, B1, B2 = D1 @ A, D2 @ A, D1 @ B, D2 @ B
        gr = [(s.D[q][0] @ p, s.D[q][1] @ p) for q, p in zip(('a', 'b', 'e'), P)]; near = (s.Y1 < s.L - 2.5 * s.h) & (s.Y2 < s.L - 2.5 * s.h); rms = lambda v: math.sqrt((v[near]**2).mean())
        c12 = 6 * (s.L12 @ A + A1 * A2 - A1 * B2 - A2 * B1) + kap * sum(k * a * b for k, (a, b) in zip((1, 1, 2), gr))
        cd = 6 * (s.Ld @ A + A1**2 - A2**2 - 2 * A1 * B1 + 2 * A2 * B2) + kap * sum(k * (a * a - b * b) for k, (a, b) in zip((1, 1, 2), gr))
        q = (s.Lp['e'] @ (B - A)).reshape(M, M); j = int(round(5 / s.h)); w = np.r_[.5, np.ones(j - 1), .5]
        return np.array([s.V0, rms(c12), rms(cd), -math.exp(2 * (A[0] - B[0])) * q[0, 0], -4 * s.h**2 * (q[:j + 1, :j + 1] * np.outer(w, w)).sum() / kap])


@lru_cache(None)
def dressed(t, kap):
    """grids of 30 and 60; returns both and the value they tend to"""
    push = sheet(t)[3]; wt = square(t)[2]; a, b = (Both(t, kap, push, wt, n).solve().read() for n in (30, 60)); return a, b, (4 * b - a) / 3


def c11(m=0):
    """Gravity in full, two ways, plain stiffness: the crossing is there, with and without touch; the two unused rules of Einstein's law
    come out broken over 4 times less on a grid twice as fine"""
    w = 9
    for t, kap in ((0., .3), (.5, .1)):
        a, b, _ = dressed(t, kap); w = min(w, a[1] / b[1], a[2] / b[2])
    return w, 4 < w + 10 * m < 12 and b[1] < 2e-5


def c12(m=0):
    """Its price: light no longer sees the hidden ways flat. With touch a cone, angle less by k8 x weight; without touch the bend at the
    middle goes as kap^2"""
    a, b = dressed(0., .1)[2][3], dressed(0., .3)[2][3]; p = math.log(b / a) / math.log(3); s = dressed(.5, .1)[2][4] / square(.5)[2]
    return p, abs(p - 2 + m) < .15 and .9 < s < 1 and a < 0


CHECKS = [(f.__name__, f) for f in (c01, c02, c03, c04, c05, c06, c07, c08, c09, c10, c11, c12)]


def numbers():
    t0 = time.time()
    print("touch  push   least angle  crossing's weight  lowest wave there  held/edge (squares)")
    for t in (-.3, -.2, -.1, 0., .25, .5, .75, .9):
        P, h, K, V = square(t); e, own, oth = held(t); print("%5.2f  %.4f  %5.1f  %7.3f  %.4f  %.3f/%.2f = %.3f  others held: %d x2" % (t, sheet(t)[3], least_angle(t), K + V, lowest(t, P, h), own[1], e, own[1] / e, len(oth)))
    for t in (-.2, .25, .5):
        print("touch %5.2f, own weights (turning, hill) of 1, 2, 3, 4 sheets where they meet:" % t, [tuple(round(float(q), 3) for q in w) for w in meets(t)[0]])
    for t, kap in ((0., .1), (0., .3), (0., .9), (.5, .05), (.5, .1), (.5, .3), (-.2, .1)):
        a, b, r = dressed(t, kap); print("gravity: touch %5.2f kap %.2f width/reach %.4f  V0 %.5f  rules broken %.1e %.1e -> %.1e %.1e  light's bend at the middle %.2e, in sum/kap %.3f" % (t, kap, kap * sheet(t)[3] / 12, r[0], a[1], a[2], b[1], b[2], r[3], r[4]))
    print("%.1f s" % (time.time() - t0))


def main():
    A = sys.argv[1:] or ['--selftest']; t0 = time.time()
    if '--numbers' in A:
        numbers(); return 0
    bad = 0
    for n, f in CHECKS:
        v, ok = f(1 if '--mutants' in A else 0)
        if '--mutants' in A:
            print("%s broken copy %s" % (n, "CAUGHT" if not ok else "MISSED")); bad += bool(ok)
        else:
            print("%s %s  %.2e  %s  [%.0f s]" % (n, "ok " if ok else "BAD", v, ' '.join(f.__doc__.split())[:175], time.time() - t0), flush=True); bad += not ok
    print("%d of %d %s, %.1f s" % (len(CHECKS) - bad, len(CHECKS), "caught" if '--mutants' in A else "hold", time.time() - t0))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
