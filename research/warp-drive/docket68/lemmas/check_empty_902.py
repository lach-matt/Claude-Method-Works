#!/usr/bin/env python3
"""Second reader B's own sums on EMPTY36-902.md (item 902).  Own code; nothing is loaded from the page's script.
d1 to d18.  --selftest runs all, --mutants breaks each once, --words checks every old phrase stands once."""
import itertools as it
import math
import os
import re
import sys

import numpy as np

MUT = None
OUT = {}
HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE)
HBARC, KB, HBAR, C, G4 = 3.16152677e-26, 1.380649e-23, 1.054571817e-34, 2.99792458e8, 6.6743e-11
LP2 = HBAR * G4 / C**3
ELL = (0.667e-9, 10.607e-6)
L5 = tuple((LP2 * x) ** (1 / 3) for x in ELL)
RH = (8.7e-18, 2.1e-16)                      # the README hole's radius, from the record
NB = 2.5e28


def m(k):
    return MUT == k


# ---- the bulk's 36 moves: 9 x 9 matrices, two signs minus (places 0 and 1)
ETA = np.diag([-1.0, -1] + [1] * 7)
E9 = np.eye(9)
PAIRS = list(it.combinations(range(9), 2))


def biv(a, b):
    return np.outer(a, b @ ETA) - np.outer(b, a @ ETA)


GEN = [biv(E9[i], E9[j]) for i, j in PAIRS]


def com(a, b):
    return a @ b - b @ a


def rank(ms, tol=1e-8):
    return int(np.linalg.matrix_rank(np.array([x.ravel() for x in ms]), tol=tol)) if len(ms) else 0


def left(cons):
    """the moves that every condition (a linear map of a move) sends to nought"""
    if not cons:
        return list(GEN)
    M = np.array([np.concatenate([np.ravel(c(g)) for c in cons]) for g in GEN]).T
    _, s, v = np.linalg.svd(M)
    r = int((s > 1e-9 * max(1, s[0])).sum())
    return [sum(x * g for x, g in zip(row, GEN)) for row in v[r:]]


def closure(ms):
    B = list(ms)
    while True:
        r = rank(B)
        _, s, v = np.linalg.svd(np.array([x.ravel() for x in B + [com(a, b) for a in B for b in B]]))
        k = int((s > 1e-8 * s[0]).sum())
        if k == r:
            return r
        B = [v[i].reshape(9, 9) for i in range(k)]


def cut(rng):
    while True:
        T = rng.normal(size=9) * np.array([1, 1] + [.4] * 7)
        if T @ ETA @ T < -.05:
            break
    T /= math.sqrt(-T @ ETA @ T)
    while True:
        S = rng.normal(size=9)
        S = S + T * (T @ ETA @ S)
        if S @ ETA @ S > .05:
            return T, S / math.sqrt(S @ ETA @ S)


# ---- 638's room, by my own embedding: Om = 1 + z/l + (w1 + w2 + w3)/a, height u = L Om
l_, a_ = 3.0, 1.7
L_ = 1 / math.sqrt(1 / l_**2 + 3 / a_**2)
UP = np.array([L_ / l_, L_ / a_, L_ / a_, L_ / a_])
SIDE = np.linalg.svd(UP[None, :])[2][1:].T


def emb(t, x, o):
    u, h = L_ * (1 + o @ UP / L_), SIDE.T @ o
    q = -t * t + x @ x + h @ h
    return np.concatenate([[L_ * t / u, (u * u + q + L_**2) / (2 * u)], L_ * x / u, L_ * h / u,
                           [(u * u + q - L_**2) / (2 * u)]])


def sheets():
    rng, out = np.random.default_rng(3), []
    for i in range(4):
        R = []
        for _ in range(30):
            o = 3 * rng.random(4)
            o[i] = 0 if not (m("d4") and i == 3) else 0.2 * rng.random()
            R.append(emb(rng.normal(), rng.normal(size=3), o))
        R = np.array(R)
        f = np.linalg.lstsq(R, np.ones(30), rcond=None)[0]
        out.append((ETA @ f, float(np.abs(R @ f - 1).max())))
    return out


def sky():
    """our sky's three shifts, three turns, and its clock, as moves of the bulk, fitted to what they do"""
    rng = np.random.default_rng(4)
    pts = [(rng.normal(), rng.normal(size=3), rng.random(4)) for _ in range(20)]
    A = np.array([np.concatenate([g @ emb(*p) for p in pts]) for g in GEN]).T

    def fit(d):
        e = 1e-5
        b = np.concatenate([(emb(p[0] + e * d[0], p[1] + e * d[1:], p[2]) - emb(
            p[0] - e * d[0], p[1] - e * d[1:], p[2])) / (2 * e) for p in pts])
        c = np.linalg.lstsq(A, b, rcond=None)[0]
        assert np.abs(A @ c - b).max() < 1e-6
        return sum(x * g for x, g in zip(c, GEN))
    clock, *sh = [fit(np.eye(4)[i]) for i in range(4)]
    return clock, sh + [biv(E9[2], E9[3]), biv(E9[3], E9[4]), biv(E9[2], E9[4])]


def boosts_in(alg):
    """is there a boost here (tr A^2 > 0)? how many of alg leave the strongest alone"""
    if not alg:
        return False, 0
    Q = np.array([[np.trace(a @ b) for b in alg] for a in alg])
    w, U = np.linalg.eigh(Q)
    if w[-1] < 1e-7:
        return False, 0
    B = sum(c * a for c, a in zip(U[:, -1], alg))
    return True, len(alg) - rank([com(a, B) for a in alg], 1e-6)


def d1():
    """exact, by rank: 22 of the bulk's 36 moves keep a cut, 28 keep a spot, so cuts are 14 numbers and places 8"""
    T, S = cut(np.random.default_rng(1))
    P = np.eye(9) + np.outer(T, T @ ETA) - np.outer(S, S @ ETA)
    keep = left([lambda g: P @ g @ T] + ([lambda g: P @ g @ S] if not m("d1") else []))
    return (len(GEN), len(keep), len(left([lambda g: g @ T]))) == (36, 22, 28)


def d2():
    """exact, by rank: the boosts of all cuts add up to all 36; one after another 2, 3, 4, 5 cuts make 6, 15, 28, 36"""
    rng = np.random.default_rng(2)
    B = [biv(*cut(rng)) for _ in range(60 if not m("d2") else 30)]
    return rank(B) == 36 and [closure([biv(*cut(rng)) for _ in range(k)]) for k in (2, 3, 4, 5)] == [6, 15, 28, 36]


def d3():
    """exact, by rank: at one spot no linear map leads from the 36 moves to gravity's 36 parts that goes along with the
    28 turns there; the square of what a move does at the spot is such a map, though: move -> v v"""
    p = E9[1]
    spot = left([lambda g: g @ p])
    here = [i for i in range(9) if i != 1]
    sym = [(i, j) for i in range(8) for j in range(i, 8)]
    base = []
    for i, j in sym:
        s = np.zeros((8, 8)); s[i, j] = s[j, i] = 1; base.append(s)
    Ag = np.array([g.ravel() for g in GEN]).T
    As = np.array([s.ravel() for s in base]).T
    rows = []
    for t in spot[:: (3 if not m("d3") else 28)]:
        r = t[np.ix_(here, here)]
        ad = np.linalg.lstsq(Ag, np.array([com(t, g).ravel() for g in GEN]).T, rcond=None)[0]
        ds = np.linalg.lstsq(As, np.array([(r @ s + s @ r.T).ravel() for s in base]).T, rcond=None)[0]
        rows.append(np.kron(np.eye(36), ds) - np.kron(ad.T, np.eye(36)))
    M = sum(r.T @ r for r in rows)
    none = int((np.linalg.eigvalsh(M) < 1e-8).sum())
    OUT["linear maps from move to part at a spot"] = none
    return none == 0


def d4():
    """exact, by rank, on 638's own sheets: 36, 28, 21, 15, 10 moves; 22, 16, 11, 7, 4 keep a cut across our sky;
    10, 6, 3, 1, 1 leave our sky's six alone; boosts among those: 6, 4, 2 numbers of cuts, then none"""
    N = sheets()
    clock, six = sky()
    P = np.eye(9); P[0, 0] = P[2, 2] = 0
    got = []
    for use in ([], [1], [1, 2], [1, 2, 3], [1, 2, 3, 0]):
        c = [lambda g, n=N[i][0]: g @ n for i in use]
        alg = left(c)
        keep = left(c + [lambda g: P @ g @ E9[0], lambda g: P @ g @ E9[2]])
        alone = left(c + [lambda g, q=q: com(g, q) for q in six])
        yes, k = boosts_in(alone)
        got.append((len(alg), len(keep), len(alone), len(alone) - k if yes else 0))
    OUT["moves; keep a cut; leave our sky alone; cuts between skies"] = got
    return max(n[1] for n in N) < 1e-9 and got == [(36, 22, 10, 6), (28, 16, 6, 4), (21, 11, 3, 2), (15, 7, 1, 0),
                                                 (10, 4, 1, 0)]


def d5():
    """exact, by rank: it isn't the third WALL that counts: any three of the four sheets take the last boost between
    skies, any two leave one.  And since nothing added gives a move back, no other plane, slanted sheet or growing
    sky beside 638's three walls brings it back"""
    N = sheets()
    _, six = sky()
    ok = True
    for k in (2, 3):
        for use in it.combinations(range(4), k):
            alone = left([lambda g, n=N[i][0]: g @ n for i in use] + [
                lambda g, q=q: com(g, q) for q in (six if not m("d5") else six[:1])])
            ok &= boosts_in(alone)[0] == (k == 2)
    return ok


def d6():
    """exact (sympy): any shape that keeps our sky's ten: ds^2 = A(y)^2 (our four) + h(y).  A move that leaves the sky's
    six alone is f(y) x clock + (t A^2 grad f + g).  Its bracket with the clock is V = A^2 grad f, a move of the
    outside alone, along which A never changes and f grows by |V|^2/A^2, steadily: so the way along V never closes"""
    import sympy as sp
    t, y, w = sp.symbols("t y w", real=True)
    A, f = sp.Function("A")(y, w), sp.Function("f")(y, w)
    H = sp.Function("H")(y, w)
    X = [t, sp.Symbol("x"), y, w]
    g = sp.diag(-A**2, A**2 if not m("d6") else 1, H**2, H**2)
    V = [A**2 * sp.diff(f, y) / H**2, A**2 * sp.diff(f, w) / H**2]
    K = [f, 0, t * V[0], t * V[1]]

    def lie(i, j):
        return sum(K[k] * sp.diff(g[i, j], X[k]) + g[k, j] * sp.diff(K[k], X[i]) + g[i, k] * sp.diff(
            K[k], X[j]) for k in range(4))
    along = V[0] * sp.diff(A, y) + V[1] * sp.diff(A, w)
    ok = sp.simplify(lie(0, 2)) == 0 and sp.simplify(lie(0, 3)) == 0            # time with outside: no condition left
    ok &= sp.simplify(lie(1, 1) - 2 * A * t * along) == 0                       # our metres: A steady along V
    ok &= sp.simplify(lie(0, 0) + 2 * A * t * along) == 0
    grow = V[0] * sp.diff(f, y) + V[1] * sp.diff(f, w)
    ok &= sp.simplify(grow - (V[0] ** 2 + V[1] ** 2) * H**2 / A**2) == 0
    return bool(ok)


def d7():
    """exact (sympy): "in any shape at rest" says too much.  A bent bulk of two with our three added on, clock pace
    cosh r: at rest, whole, its boost leaves our three's six alone and has a fixed spot, and its bracket with the clock
    is no sideways shift everywhere.  But our sky's ten aren't kept there"""
    import sympy as sp
    t, r = sp.symbols("t r", real=True)
    g = sp.diag(-sp.cosh(r) ** 2, 1)
    X = [t, r]
    K = [sp.tanh(r) * sp.cos(t), sp.sin(t)]
    if m("d7"):
        K = [sp.tanh(r), sp.sin(t)]

    def lie(i, j):
        return sum(K[k] * sp.diff(g[i, j], X[k]) + g[k, j] * sp.diff(K[k], X[i]) + g[i, k] * sp.diff(
            K[k], X[j]) for k in range(2))
    ok = all(sp.simplify(lie(i, j)) == 0 for i in range(2) for j in range(2))
    ok &= all(k.subs({t: 0, r: 0}) == 0 for k in K)
    P = [-sp.diff(k, t) for k in K]
    n = sp.lambdify((t, r), -sp.cosh(r) ** 2 * P[0] ** 2 + P[1] ** 2)
    return bool(ok and n(0, .5) > 0 > n(1.5, 1.0))


def d8():
    """exact: which fields feel no sheet.  Half a turn, no weight: any number of directions (8 and 5 tried by signs).
    Light: only in four.  In eight a light with three marks (four in its field).  One number: tied to the bend with
    3/14 in eight, 3/16 in five"""
    ok = True
    s = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]).astype(complex)]
    for D in (8, 5):
        q = (D + 1) // 2 if D % 2 == 0 else D // 2
        G = []
        for k in range(q):
            for p in s[:2]:
                M = np.eye(1)
                for i in range(q):
                    M = np.kron(M, s[2] if i < k else p if i == k else np.eye(2))
                G.append(M)
        if D % 2:
            M = np.eye(1)
            for i in range(q):
                M = np.kron(M, s[2])
            G.append(M)
        v = np.random.default_rng(D).normal(size=D)       # slope of ln Om
        spin = sum(G[i] @ (.25 * sum(((i == b) * v[c] - (i == c) * v[b]) * G[b] @ G[c] for b in range(D) for c in
                                     range(D))) for i in range(D))
        ok &= np.allclose(spin, ((D - 1) / 2 if not m("d8") else D / 2) * sum(v[i] * G[i] for i in range(D)))
    light = [D for D in range(2, 12) if D - 2 * 2 == 0]
    three = [D for D in range(2, 12) if D - 2 * 4 == 0]
    tie = [(D - 2) / (4 * (D - 1)) for D in (8, 5)]
    return ok and light == [4] and three == [8] and np.allclose(tie, [3 / 14, 3 / 16])


def d9():
    """computed: time with depth is one of the 36 but for a part L/l: 7e-18 to 3e-17; 1e-20 to 5e-20"""
    v = [f * l5 / math.sqrt(3) / l for l, l5 in zip(ELL, L5) for f in (1.5, 6)]
    OUT["L/l"] = v
    want = (7.3e-18, 2.9e-17, 1.1e-20, 4.6e-20) if not m("d9") else (7.3e-17, 2.9e-17, 1.1e-20, 4.6e-20)
    return all(abs(a / b - 1) < .05 for a, b in zip(v, want))


def d10():
    """exact, by rank: in eight directions a lone one-handed half-turn thing can have no weight of its own: the one law
    that could give it is even under exchange, and such things need an odd one.  Among copies the table of weights must
    be odd, so with an odd number of copies one at least stays weightless.  In four directions it's the other way"""
    s = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]).astype(complex)]
    sign = {}
    for q in (2, 4):
        G = []
        for k in range(q):
            for p in s[:2]:
                M = np.eye(1)
                for i in range(q):
                    M = np.kron(M, s[2] if i < k else p if i == k else np.eye(2))
                G.append(M)
        chi = np.eye(1)
        for i in range(q):
            chi = np.kron(chi, s[2])
        up = np.where(np.diag(chi).real > 0)[0]
        turns = [(G[a] @ G[b])[np.ix_(up, up)] for a, b in it.combinations(range(2 * q), 2)]
        n = len(up)
        M = np.vstack([np.kron(np.eye(n), t.T) + np.kron(t.T, np.eye(n)) for t in turns])
        _, sv, v = np.linalg.svd(M)
        null = v[(sv > 1e-9).sum():]
        B = null[0].reshape(n, n)
        sign[2 * q] = (len(null), 1 if np.allclose(B, B.T) else -1 if np.allclose(B, -B.T) else 0)
    W = np.random.default_rng(5).normal(size=(3, 3))
    odd = abs(np.linalg.det(W - W.T)) < 1e-12
    want = 1 if not m("d10") else -1
    return sign == {4: (1, -1), 8: (1, want)} and odd


def chain(mass, R):
    """a weightless-to-weighty half-turn wave on a line, endless; disorder of R sites in a row"""
    n = 1 << 15
    k = (np.arange(n) + .5) * 2 * np.pi / n
    e = np.sqrt(np.sin(k) ** 2 + mass**2)
    ph = np.exp(1j * np.arange(n) * np.pi / n)
    a, b = np.fft.ifft(np.sin(k) / e) * ph, np.fft.ifft(mass / e) * ph
    N = max(R)
    i = np.arange(N)
    d = i[:, None] - i[None, :]
    A = np.where(d >= 0, a[abs(d)], np.conj(a[abs(d)])) + np.where(d >= 0, b[abs(d)], np.conj(b[abs(d)])) * ((-1.) ** i)
    Cm = .5 * np.eye(N) - .5 * A
    out = []
    for r in R:
        x = np.clip(np.linalg.eigvalsh(Cm[:r, :r]), 1e-15, 1 - 1e-15)
        out.append(-(x * np.log(x) + (1 - x) * np.log(1 - x)).sum())
    return np.array(out)


def handshare():
    from scipy.interpolate import CubicSpline
    R = [2, 4, 6, 8, 10, 14, 18, 24, 30, 36, 44, 52, 60, 70, 80, 90, 100, 120, 140, 175, 250]
    S = chain(.04, R)
    t = .04 * np.array(R[:-1])
    c = CubicSpline(np.log(t), np.log(np.maximum(S[-1] - S[:-1], 1e-14)))
    f = lambda x: np.exp(c(np.log(np.clip(x, t[0], t[-1]))))
    x = np.linspace(1e-3, 7, 6000)
    K = lambda w: np.trapezoid(x * x * f(np.sqrt(x * x + w * w)), x)
    return K(0) / np.pi**2, [K(w) / K(0) for w in (1, 2, 4.4)], 4 * np.pi**3 / (2 * np.pi) ** 6 * np.trapezoid(
        x**5 * f(x), x)


def d11():
    """computed: the weightless hand of FIVE directions: 5.2e-3 nats/g^3 of our sky; with weight 1, 2 (hbar/cg) 39 and
    9 parts in 100 are left.  One of all EIGHT, one-handed: 5.1e-4 nats/g^6 a volume of our sky AND of the walls' three
    ways: along the walls without end, so no number a volume of our sky"""
    k5, w, k8 = handshare()
    OUT["hand: five directions; weights 1, 2, 4.4; eight"] = (k5, w, k8)
    return abs(k5 / (5.2e-3 if not m("d11") else 5.2e-4) - 1) < .03 and abs(w[0] - .395) < .01 and abs(
        w[1] - .088) < .005 and abs(k8 / 5.07e-4 - 1) < .03


def d12():
    """computed: the record's hand weighs at least 1.3 keV in the bulk (READ, HAND-884, 1).  Reach 0.15 nm.  A gap of the
    smallest l is 4.4 reaches: 1.5 in 1,000 are left; at the largest l nothing"""
    reach = 1.973270e-7 / (1.3e3 if not m("d12") else 1.3)
    left_ = handshare()[1][2]
    OUT["reach; smallest l in reaches; left"] = (reach, ELL[0] / reach, left_)
    return abs(reach / 1.52e-10 - 1) < .01 and abs(ELL[0] / reach - 4.4) < .05 and left_ < 2e-3


def gravshare(g, n):
    """gravity's wave with our plane (l = 1): likeness, and the bound on what can be sharing, per volume x g^3"""
    h = g / n
    j = np.arange(-14 * n, 15 * n + 1)
    p = (1 + abs(j * h)) ** -1.5
    D = np.zeros((len(j) - 1, len(j)))
    i = np.arange(len(j) - 1)
    D[i, i], D[i, i + 1] = -np.sqrt(p[1:] / p[:-1]) / h, np.sqrt(p[:-1] / p[1:]) / h
    e, U = np.linalg.eigh(D.T @ D)
    A, B, Gp = j <= 0, j > n, (j > 0) & (j <= n)
    AB = A | B
    sg = np.where(A[AB], 1., -1.)
    xs = np.r_[np.linspace(.08, 1, 7), np.linspace(1.3, 6, 11)]

    def nu(X, P):
        return np.sqrt(np.maximum(np.linalg.eigvals(X @ P).real, 0))

    def ent(X, P):
        v = np.maximum(nu(X, P), .5 + 1e-13)
        return ((v + .5) * np.log(v + .5) - (v - .5) * np.log(v - .5)).sum()
    I, F = [], []
    for x in xs:
        w = np.sqrt(np.maximum(e, 0) + (x / g) ** 2)
        X, P = (U / (2 * w)) @ U.T, (U * (w / 2)) @ U.T
        q = lambda M, s: M[np.ix_(s, s)]
        I.append(ent(q(X, A), q(P, A)) + ent(q(X, B), q(P, B)) - ent(q(X, Gp), q(P, Gp)))
        v = nu(q(X, AB), sg[:, None] * q(P, AB) * sg)
        F.append(-np.log(2 * v[(v < .5 - 1e-10) & (v > 0)]).sum())
    y = np.linspace(1e-3, 6, 2000)
    k = lambda v: np.trapezoid(np.interp(y, xs, v) * y * y, y) / (2 * np.pi**2)
    return k(np.array(I)), k(np.array(F))


def d13():
    """computed: gravity's wave, one kind: likeness 1.5e-3 near, 1.6e-3 at l, 4e-5 at 20 l (the page's numbers hold).  Of
    that, sharing proper is at most a half (exact, old), and by its own bound at most a third at l, a quarter at 20 l"""
    r = {g: [2 * b - a for a, b in zip(gravshare(g, 8), gravshare(g, 16))] for g in (.1, 1., 20.)}
    OUT["gravity's wave: likeness, bound on sharing"] = r
    top = .4 if not m("d13") else .2
    return abs(r[.1][0] / 1.5e-3 - 1) < .1 and abs(r[1.][0] / 1.6e-3 - 1) < .1 and r[20.][0] < 6e-5 and \
        .25 < r[1.][1] / r[1.][0] < top


def d14():
    """computed: the amounts.  1.4e69 bits a m^2; the outside four add up to 2 a^3 l/15; 3/4 within l; 2.4e-21 m;
    1.3e7; 8e9 N; 2.9e26 bits a J m, 87 J m; N in a cube 1.3e10 gaps wide by gravity at l, 1.5e10 by the hand"""
    b = 1 / (4 * LP2 * math.log(2))
    s = np.linspace(0, 1, 200001)[:-1]
    y = s / (1 - s)
    side = 16 * np.trapezoid(y**3 / 6 * (1 + y) ** -6 / (1 - s) ** 2, s)
    r = math.sqrt(NB / b / math.pi)
    c = 2 * math.pi / HBARC / math.log(2)
    need = NB * math.log(2)
    cube = [(need / k) ** (1 / 3) for k in ((5 if not m("d14") else 1) * 1.6e-3, 5.2e-3)]
    OUT["bits/m^2; disc; hole; bits per J m; J m; cubes"] = (b, r, [(x / r) ** 2 for x in RH], c, NB / c, cube)
    return abs(b / 1.38e69 - 1) < .01 and abs(side - 2 / 15) < 1e-4 and abs(r / 2.4e-21 - 1) < .02 and abs(
        c / 2.87e26 - 1) < .01 and abs(NB / c / 87.2 - 1) < .01 and abs(cube[0] / 1.3e10 - 1) < .03 and abs(
        cube[1] / 1.5e10 - 1) < .02


def d15():
    """exact + computed: the way through a room is 2 L arsinh(d/2L), a metre 2e-24; 5e-23 m (a = 6 l5), and no way in the
    folded shape is shorter.  By the ruler it hardly leaves our own plane, under L^2/l = 6e-43; 2e-44 m, nor any wall by
    more than 0.38 a: it goes out along the walls and not down the depth (1.5e-17; 2.3e-20 m of the flat chart)"""
    out, ok = [], True
    for l, l5 in zip(ELL, L5):
        a = 6 * l5
        L = a / math.sqrt(3)
        top = .5                                       # the flat chart: as far out as half the metre
        out.append((2 * L * math.asinh(1 / (2 * L)), L * math.atanh(L / l), top * L / l, L * math.atanh(L / a) / a))
    OUT["a metre; off our plane; down the depth; off a wall over a"] = out
    s = np.linspace(0, 50, 5001)                       # along the bend's own way, L = 1: heights over a sheet
    for k in (.3, .05):
        rho = np.arcsinh((k * s / (1 + s) - k) / math.sqrt(1 - k * k)) + math.atanh(k)
        ok &= rho.min() > -1e-12 and rho.max() <= math.atanh(k) * (1 if not m("d15") else .5) + 1e-12
    return ok and abs(out[0][0] / 2.29e-24 - 1) < .02 and abs(out[1][0] / 5.4e-23 - 1) < .02 and abs(
        out[0][1] / 5.6e-43 - 1) < .03 and abs(out[0][3] - .380) < .001


def d16():
    """exact (sympy): a sheet with all its spots r from the cut, both sides alike, breaks the null rule: energy and push
    together are below nought, whichever side is kept with energy above nought"""
    import sympy as sp
    r = sp.symbols("r", positive=True)
    kt, kx = -sp.coth(r), -sp.tanh(r)                  # bends of time and of the six, seen into the kept side
    K = kt + 6 * kx
    rho, p = (kt - K), -(kx - K)                       # times 1/(4 pi G)
    if m("d16"):
        p = -p
    f = sp.lambdify(r, [rho, rho + p])
    return all(f(x)[0] > 0 > f(x)[1] for x in (.1, .5, 1., 3.))


def d17():
    """exact, by rank: where the ten lead.  From a spot of our sky they lead along our own four only: the four outside
    numbers of a place never change.  All 36 lead along all eight"""
    N = sheets()
    X = emb(.3, np.array([.1, .5, -.2]), np.array([0., 0, 0, 0]))
    ten = left([lambda g, n=n[0]: g @ n for n in (N if not m("d17") else N[:3])])
    return rank([(g @ X)[None, :] for g in ten]) == 4 and rank([(g @ X)[None, :] for g in GEN]) == 8


def d18():
    """computed: light in our four directions: two halves 1 m apart have 0.016 bits a m^2 in common (two waves of 0.0055
    nats each); the heat count of one side more than 1 m off, 1/(180 pi) nats, is the page's 0.003 bits"""
    from scipy.interpolate import CubicSpline
    mass, R = .03, [2, 4, 6, 8, 10, 14, 18, 24, 30, 36, 44, 52, 60, 70, 80, 90, 100, 120, 140, 170, 200, 300]
    n = 1 << 15
    k = (np.arange(n) + .5) * 2 * np.pi / n
    w = np.sqrt(mass**2 + 4 * np.sin(k / 2) ** 2)
    ph = np.exp(1j * np.pi * np.arange(300) / n)
    X, P = (np.fft.ifft(1 / (2 * w))[:300] * ph).real, (np.fft.ifft(w / 2)[:300] * ph).real
    S = []
    for r in R:
        i = np.arange(r)
        d = abs(i[:, None] - i[None, :])
        v = np.maximum(np.sqrt(np.maximum(np.linalg.eigvals(X[d] @ P[d]).real, .25)), .5 + 1e-13)
        S.append(((v + .5) * np.log(v + .5) - (v - .5) * np.log(v - .5)).sum())
    t, S = mass * np.array(R[:-1]), np.array(S)
    c = CubicSpline(np.log(t), np.log(np.maximum(S[-1] - S[:-1], 1e-14)))
    x = np.linspace(1e-3, 6, 6000)
    one = np.trapezoid(x * np.exp(c(np.log(np.clip(x, t[0], t[-1])))), x) / (2 * np.pi)
    bits = (2 if not m("d18") else 1) * one / math.log(2)
    OUT["light, bits a m^2: in common over 1 m; heat count of one side"] = (bits, 1 / (180 * math.pi) / math.log(2))
    return abs(bits - .016) < .0005 and abs(1 / (180 * math.pi) / math.log(2) - .00255) < 1e-4


CHECKS = [d1, d2, d3, d4, d5, d6, d7, d8, d9, d10, d11, d12, d13, d14, d15, d16, d17, d18]
PLACES = {"EMPTY36-902.md": D68, "BULKWAY-722.md": D68}


def words():
    text = open(os.path.join(D68, "CHECK-EMPTY-902.md"), encoding="utf-8").read()
    bad = n = 0
    for line in text.split("\n"):
        h = re.match(r"\| \*\*In `([^`]+)`:\*\* \| (.*) \|$", line)
        if not h:
            continue
        body = open(os.path.join(PLACES[h[1]], h[1]), encoding="utf-8").read()
        for old, _ in re.findall(r"«([^«»]*)» → «([^«»]*)»", h[2].replace("¦", "|")):
            n += 1
            k = body.count(old)
            if k > 1:       # in the record the wordings are worked in: each old one is gone, or stands once
                bad += 1
                print("stands", k, "times in", h[1], ":", old)
    long = [i + 1 for i, x in enumerate(text.split("\n")) if len(x) > 121 and not x.startswith("|") and "http" not in x]
    last = text.split("**For M, in plain words.**")[-1].split()
    print(n, "phrases,", bad, "wrong;", len(text.rstrip().split("\n")), "lines; too long:", long, "; for M:", len(last))
    return bad + len(long) + (n == 0) + (len(last) > 170)


def main():
    global MUT
    import time
    mode, bad, t0 = (sys.argv[1:] or [""])[0], 0, time.time()
    if mode == "--words":
        return words()
    if mode in ("", "--selftest"):
        for f in CHECKS:
            t = time.time()
            r = bool(f())
            bad += not r
            print(f"{f.__name__} {'ok  ' if r else 'FAIL'} {time.time() - t:4.1f}s  {' '.join(f.__doc__.split())}")
        print(f"{len(CHECKS) - bad}/{len(CHECKS)} hold, {time.time() - t0:.0f} s")
        for k, v in OUT.items():
            print("  ", k, "=", v)
    if mode in ("", "--mutants"):
        t0, got = time.time(), 0
        for f in CHECKS:
            MUT = f.__name__
            try:
                r = bool(f())
            except Exception as e:
                r = False
                print(f.__name__, "stopped:", repr(e)[:80])
            got += not r
            if r:
                print("NOT CAUGHT", f.__name__)
        MUT = None
        print(f"{got}/{len(CHECKS)} broken copies caught, {time.time() - t0:.0f} s")
        bad += got != len(CHECKS)
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
