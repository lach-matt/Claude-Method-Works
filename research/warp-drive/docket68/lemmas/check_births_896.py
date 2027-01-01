#!/usr/bin/env python3
"""check_births_896.py -- second reader's own sums on BIRTHS-896 (items 896, 897).

k1   the hole of five times a round three-sphere, over F^2, solves the law of eight (any five-dimensional empty shape)
k2   the three walls in it: even pulls, untouched by the hole's weight
k3   our own plane in it: exact on the crossing line; with the best shape its pull is off by the slant squared
k4   the weightless hole: planes exact; two planes meet where the slant's tangent is a / l
k5   how much of our gravity lies past that meeting place, and when
k6   three and four outsides, built from the right-angled shape with 120 sides (own colouring)
k7   the planes of such a hole keep to their own outsides, with heat or without; then no end to their number
k8   its start and end: the bend stays finite, faint waves don't (484)
k9   what the flat sky asks of the open hole
k10  sums: no piece in the law, no passage; a piece, and all goes over while the weights stay apart
k11  one hole as a sum: a term by itself is two worlds that aren't joined; the list isn't unique
k12  numbers: the hole's ways, our own heat's ways, the even chance
k13  signs in a ring
k14  the count of a closed whole: nought only by a light of its own; else in the mean
k15  how many of 872's regions one hole can fill
k16  the page: lines, words, and each old wording stands once (or its new one is in)
Run: python3 check_births_896.py [--selftest | --mutants]
"""
import itertools
import math
import random
import sys

import numpy as np
from lightline import unlit  # the line of item 1033 at the head of a page is not counted

sys.dont_write_bytecode = True
MUT = None
C, G, HB, KB = 2.99792458e8, 6.6743e-11, 1.054571817e-34, 1.380649e-23
LP = math.sqrt(HB * G / C ** 3)
ELL = (0.667e-9, 1.0607e-5)
MPC = 3.0857e22
H0 = 67.4e3 / MPC
R_SKY = 14.26e3 * MPC                      # to the edge of what we see, today's lengths
T0 = 2.7255


def m(name):
    return MUT == name


# ---- numbers with first and second slopes in eight directions (own code) ----
class J:
    __slots__ = ("v", "g", "h")

    def __init__(s, v, g=None, h=None):
        s.v = v; s.g = np.zeros(8) if g is None else g; s.h = np.zeros((8, 8)) if h is None else h

    def __add__(a, b):
        b = b if isinstance(b, J) else J(b); return J(a.v + b.v, a.g + b.g, a.h + b.h)
    __radd__ = __add__

    def __neg__(a): return J(-a.v, -a.g, -a.h)
    def __sub__(a, b): return a + (-b if isinstance(b, J) else J(-b))
    def __rsub__(a, b): return (-a) + b

    def __mul__(a, b):
        b = b if isinstance(b, J) else J(b); o = np.outer(a.g, b.g)
        return J(a.v * b.v, a.v * b.g + b.v * a.g, a.v * b.h + b.v * a.h + o + o.T)
    __rmul__ = __mul__

    def f(a, f0, f1, f2): return J(f0, f1 * a.g, f1 * a.h + f2 * np.outer(a.g, a.g))
    def inv(a): return a.f(1 / a.v, -1 / a.v ** 2, 2 / a.v ** 3)
    def __truediv__(a, b): return a * (b.inv() if isinstance(b, J) else J(1 / b))
    def __rtruediv__(a, b): return a.inv() * b


def sin(a): return a.f(math.sin(a.v), math.cos(a.v), -math.sin(a.v))
def cos(a): return a.f(math.cos(a.v), -math.sin(a.v), -math.cos(a.v))
def sinh(a): return a.f(math.sinh(a.v), math.cosh(a.v), math.sinh(a.v))


def var(x): return [J(float(x[i]), np.eye(8)[i]) for i in range(8)]


def ricci(metric, x):
    """Ricci tensor and metric at x; the metric is a function from eight J to an 8 x 8 list of J"""
    g = metric(var(x)); n = 8
    v = np.array([[g[i][j].v for j in range(n)] for i in range(n)])
    d = np.array([[g[i][j].g for j in range(n)] for i in range(n)])          # d[i][j][k] = slope of g_ij along k
    dd = np.array([[g[i][j].h for j in range(n)] for i in range(n)])
    gi = np.linalg.inv(v)
    low = 0.5 * (np.einsum("dbc->dbc", d) + np.einsum("dcb->dbc", d) - np.einsum("bcd->dbc", d))
    gam = np.einsum("ad,dbc->abc", gi, low)
    dgi = -np.einsum("ap,pqe,qd->ade", gi, d, gi)
    dlow = 0.5 * (np.einsum("dbce->dbce", dd) + np.einsum("dcbe->dbce", dd) - np.einsum("bcde->dbce", dd))
    dgam = np.einsum("ade,dbc->abce", dgi, low) + np.einsum("ad,dbce->abce", gi, dlow)
    r = np.einsum("abca->bc", dgam) - np.einsum("abac->bc", dgam) \
        + np.einsum("aad,dbc->bc", gam, gam) - np.einsum("acd,dba->bc", gam, gam)
    return r, v


V = (1.0, 2.3, 1.7, 0.9)                    # 1/l and three unlike walls


def arrow(q):
    a, b, c = q
    return [cos(a), sin(a) * cos(b), sin(a) * sin(b) * cos(c), sin(a) * sin(b) * sin(c)]


def eight(mu, k, walls=V, wave=False):
    """(empty shape of five) + (round three-sphere), over F squared; x = t, r, three of ours, three angles"""
    def g(x):
        t, r = x[0], x[1]
        o = [[J(0.0) for _ in range(8)] for _ in range(8)]
        if wave:                            # a moving, uneven empty shape: a wave on the bulk (exact, shock form)
            u = r                            # ds2 = (2 du? ) Poincare: (dz^2 - dT^2 + dx^2 + H (dT - dx1)^2)/z^2
            z = r; H = (z * z * z * z) * sin(2.0 * (t - x[2])) * 0.7
            i = 1 / (z * z)
            o[0][0] = (H - 1) * i; o[2][2] = (H + 1) * i; o[0][2] = o[2][0] = -1.0 * H * i
            o[1][1] = i; o[3][3] = i; o[4][4] = i
        else:
            f = r * r + k - mu / (r * r)
            o[0][0] = -f; o[1][1] = f.inv()
            if k == 0:
                for i in (2, 3, 4): o[i][i] = r * r
            else:                            # open skies
                s = sinh(x[2]); o[2][2] = r * r; o[3][3] = r * r * s * s
                q = sin(x[3]); o[4][4] = r * r * s * s * q * q
        q = x[5:8]
        o[5][5] = J(1.0) if not m("sphere") else J(1.3)
        o[6][6] = sin(q[0]) * sin(q[0]); o[7][7] = o[6][6] * sin(q[1]) * sin(q[1])
        n = arrow(q); F = sum((w * a for w, a in zip(walls, n)), J(0.0)); w = 1 / (F * F)
        return [[o[i][j] * w for j in range(8)] for i in range(8)]
    return g


def k1():
    rng = random.Random(3); worst = 0.0
    for mu, k, wave in ((5.0, 0, False), (0.4, 0, False), (0.0, -1, False), (2.0, -1, False), (0, 0, True)):
        for _ in range(6):
            x = [rng.uniform(-1, 1), rng.uniform(0.6, 2.4), rng.uniform(.3, 1), rng.uniform(.5, 1), rng.uniform(.3, 1)] \
                + [rng.uniform(0.2, 1.3) for _ in range(3)]
            r, g = ricci(eight(mu, k, wave=wave), x)
            want = -7 * sum(v * v for v in V) * g
            worst = max(worst, np.abs(r - want).max() / np.abs(want).max())
    return worst < 1e-9, "law of eight, every depth of l and the walls in: worst miss %.0e, at 30 places, five " \
        "shapes, one of them moving and uneven" % worst


def bend(metric, x, S):
    """trace-free bend and mean bend of the sheet S = const, in an even frame; S from eight J to a J"""
    g = metric(var(x)); s = S(var(x)); n = 8
    v = np.array([[g[i][j].v for j in range(n)] for i in range(n)]); gi = np.linalg.inv(v)
    d = np.array([[g[i][j].g for j in range(n)] for i in range(n)])
    low = 0.5 * (d + np.einsum("dcb->dbc", d) - np.einsum("bcd->dbc", d)); gam = np.einsum("ad,dbc->abc", gi, low)
    ds = s.g; N = 1 / math.sqrt(ds @ gi @ ds); nn = N * ds
    H = N * (s.h - np.einsum("abc,a->bc", gam, ds))
    up = gi @ nn; P = np.eye(n) - np.outer(up, nn)                             # onto the sheet
    K = P.T @ H @ P; h = v - np.outer(nn, nn)
    mean = np.einsum("ab,ab->", gi, K) / 7
    D = K - mean * h; mixed = gi @ D                                          # one index up: no frame needed for size
    return math.sqrt(abs(np.einsum("ab,ba->", mixed, mixed))), mean, np.abs(mixed).max()


def k2():
    out = []; h = math.pi / 2
    for mu, k in ((0.0, 0), (3.0, 0), (2.0, -1)):
        for i, x5 in ((1, (0.7, h, 0.6)), (2, (0.7, 0.8, h)), (3, (0.7, 0.8, 0.0))):
            x = [0.1, 1.7, 0.5, 0.8, 0.6] + list(x5)
            if i == 3: x[7] = 1e-13
            S = lambda y, i=i: arrow(y[5:8])[i]
            tf, mean, big = bend(eight(mu, k), x, S)
            out.append((big < 1e-9 if not m("walls") else big < -1, abs(abs(mean) - V[i])))
    return all(a and b < 1e-9 for a, b in
        out), "each wall bends evenly, by its own pull, hole or no hole: worst %.0e" % max(
        b for _, b in out)


def moving(mu, k, a0):
    """slope and second slope of the plane's place a(T) without heat of its own: f T' = a, a'^2 = a^2 - f"""
    f = a0 * a0 + k - mu / a0 ** 2
    f1 = 2 * a0 + 2 * mu / a0 ** 3
    ad = math.sqrt(a0 * a0 - f); s = ad * f / a0                               # da/dT
    # a' in own time: a'^2 = -k + mu/a^2; da/dT = a' f/a =: q(a); second = q q'
    qa = lambda a: math.sqrt(-k + mu / a ** 2) * (a * a + k - mu / a ** 2) / a
    e = 1e-6 * a0; return s, s * (qa(a0 + e) - qa(a0 - e)) / (2 * e)


def plane(mu, k, th, a0):
    """bend of our plane's sheet at slant th: r^2 = a^2 n^2 + (1 - n^2)(a^2 - f(a)), n = cos th.  Without a
    weight that is
    638's plane to the letter (P.X = -n); with one it is the shape that fits our gravity's line and next to it"""
    s1, s2 = moving(mu, k, a0)

    def S(y):
        A = J(a0) + s1 * y[0] + 0.5 * s2 * y[0] * y[0]
        n2 = cos(y[5]) * cos(y[5]); q = A * A * n2 + (1 - n2) * (mu / (A * A) - k)
        q = A * A if m("plane") else q
        return q - y[1] * y[1]
    n2 = math.cos(th) ** 2
    r2 = a0 * a0 * (n2 if not m("plane") else 1) + (0 if m("plane") else (1 - n2) * (mu / a0 ** 2 - k))
    x = [0.0, math.sqrt(r2), 0.5, 0.8, 0.6, th, 0.4, 0.5]
    return bend(eight(mu, k, (1.0, 0.0, 0.0, 0.0)), x, S)


def k3():
    mu, a0 = 1.0, 3.0; unit = mu / a0 ** 4                                     # the hole's own bend there
    ts = (0.002, 0.02, 0.2); rows = [plane(mu, 0, t, a0) for t in ts]
    tf = [r[2] / unit / t ** 2 for r, t in zip(rows, ts)]
    pull = [(abs(r[1]) - 1) / unit / t ** 2 for r, t in zip(rows, ts)]
    # a wall's reach: 1.53 to 6 least lengths of five, l5^3 = lP^2 l; the slant where our gravity sits is reach / l
    sl = [[q * (LP * LP * l) ** (1 / 3) / l for q in (1.53, 6.0)] for l in ELL]
    ok = abs(tf[0] / tf[1] - 1) < .01 and .3 < pull[0] < .4 and tf[0] < 2 and 1e-17 < sl[0][0] < 3e-17
    return ok, ("our plane, best shape: pull off by %.2f, evenness by %.2f times slant squared times the hole's bend; "
        "slant "
                "%.1e to %.1e; %.1e to %.1e, squared %.0e to %.0e; %.0e to %.0e" % (
                    pull[0], tf[0], *sl[0], *sl[1], *(q * q for r in sl for q in r)))


def k4():
    worst = max(plane(0.0, -1, t, 2.2)[2] for t in (0.1, 0.5, 1.0, 1.3)) if not m("milne") else plane(0.3, -1, 1.0,
        2.2)[2]
    # one start, two planes: P = e0 + e1, Q = e0 - e1 (null), the planes P.X = -n and Q.X = -n; e0 is the common start.
    # inside the past face X = sqrt(1 - r^2) (cosh T e0 + sinh T e1) + r Y.  So sqrt(1 - r^2) e^(-+T) = n: T = 0 there
    miss = 0.0
    for t in (0.2, 0.7, 1.2):
        n = math.cos(t); r = math.sqrt(1 - n * n)
        X = np.array([math.sqrt(1 - r * r), 0.0, r]); g = np.diag([-1.0, 1.0, -1.0])
        for P in (np.array([1.0, 1.0, 0.0]), np.array([1.0, -1.0, 0.0])): miss = max(miss, abs(P @ g @ X + n))
        miss = max(miss, abs(r / n - math.tan(t)), abs(X @ g @ X + 1))         # r = n x (our line's own size a)
    # which face is the bulk's deep face (P.X = 0)?  outside: X = sqrt(r^2 - 1) (sinh T e0 + cosh T e1) + r Y
    def deep(T, r2): return math.sqrt(r2) * (-math.sinh(T) + math.cosh(T)), math.sqrt(r2) * (math.sinh(T) + math.cosh(T))
    late, early = deep(14, math.exp(-28)), deep(-14, math.exp(-28))            # r -> 1 with T -> +-, on the two faces
    faces = late[0] < 1e-9 and early[0] > .1 and early[1] < 1e-9
    apart = math.cosh(0.3) > 1                                                
        # a start at T0 = 0.3 lies off the tip's cone
    return worst < 1e-9 and miss < 1e-12 and faces and apart, (
        "weightless: planes exact (worst %.0e); two from one start meet at the slant whose tangent is a/l (miss %.0e): "
        "at "
        "a = 0 in our own place; the face behind us is our plane's deep face, the one it came by the other "
        "plane's" % (worst, miss))


def share_past(w):
    """share of gravity's weight on the plane past |w1|+|w2|+|w3| > w (in units of a), weight (1+s)^-6 s^2/2"""
    # integral from w of s^2/2 (1+s)^-6 ds; whole = 1/60
    g = lambda s: -(1 / (3 * (1 + s) ** 3) - 2 / (4 * (1 + s) ** 4) + 1 / (5 * (1 + s) ** 5)) / 2
    return (-g(w)) * 60


def k5():
    r = []
    for l in ELL:
        l5 = (LP * LP * l) ** (1 / 3)
        r.append([share_past(l / (q * l5)) for q in (6.0, 1.53)])
    ok = abs(share_past(0) - 1) < 1e-12 and 1e-49 < r[0][0] < 1e-47 and 1e-58 < r[1][0] < 1e-55
    early = share_past(1.0) if not m("early") else 0
    return ok and early > 0.3, ("past the meeting place when the plane leaves the face: %.0e; %.0e of our gravity at "
        "most, "
                                "less since; before that more: %.2f when a is a wall's reach, all at the start" % (
                                    r[0][0], r[1][0], early))


# ---- k6: the right-angled shape with 120 sides ----
def sides():
    p = (1 + math.sqrt(5)) / 2; S = set()
    for i in range(4):
        for s in (1, -1):
            v = [0.0] * 4; v[i] = s; S.add(tuple(v))
    for s in itertools.product((.5, -.5), repeat=4): S.add(s)
    even = [q for q in itertools.permutations(range(4)) if sum(q[i] > q[j] for i in range(4) for j in range(i)) % 2 == 0]
    for s in itertools.product((1, -1), repeat=3):
        b = (s[0] * p / 2, s[1] * .5, s[2] / (2 * p), 0.0)
        for q in even: S.add(tuple(b[q[i]] for i in range(4)))
    return np.array(sorted({tuple(round(x, 12) + 0.0 for x in v) for v in S}))


def rank2(vs):
    b = []
    for v in vs:
        for q in b: v = min(v, v ^ q)
        if v: b.append(v)
    return len(b)


def colour(adj, tets, border, k, forced, seed):
    """colours in k bits, last bit always 1 (so the whole has two sides told apart); independent at every corner"""
    rng = random.Random(seed); n = len(adj); col = {}
    top = 1 << (k - 1); byside = [[t for t in tets if i in t] for i in range(n)]
    order = sorted((i for i in range(n) if i not in border), key=lambda i: (i not in forced, rng.random()))
    allv = [top | x for x in range(top)]
    todo = set(order)
    while todo:
        def free(i):
            pool = forced.get(i, allv); bad = set()
            for t in byside[i]:
                c = [col[j] for j in t if j in col]
                for r in range(1, len(c) + 1):
                    for s in itertools.combinations(c, r):
                        x = 0
                        for y in s: x ^= y
                        bad.add(x)
            return [x for x in pool if x not in bad]
        best = min(todo, key=lambda i: (i not in forced, -sum(j in col for j in adj[i]), i)) ; f = free(best)
        if not f: return None
        col[best] = rng.choice(f); todo.discard(best)
    return col


def k6():
    U = sides(); D = U @ U.T; n = len(U); cos36 = (1 + math.sqrt(5)) / 4
    c2 = 1 / (1 - cos36); s2 = c2 - 1; L = c2 * D - s2                         # Lorentz products of the sides
    adj = [[j for j in range(n) if abs(L[i, j]) < 1e-9] for i in range(n)]
    rest = [L[i, j] for i in range(n) for j in range(i) if abs(L[i, j]) > 1e-9]
    A = [set(a) for a in adj]
    tets = [t for i in range(n) for t in ((i, a, b, c) for a in adj[i] if a > i for b in adj[i] if b > a and b in A[a]
                                          for c in adj[i] if c > b and c in A[a] and c in A[b])]
    shape = n == 120 and all(len(a) == 12 for a in adj) and max(rest) < -1 and len(tets) == 600
    res = {}
    k = 7; top = 1 << (k - 1)
    for want, plan in ((3, (k, k - 1)), (4, (k - 2,))):
        far = [0] if len(plan) == 1 else [0, next(j for j in range(n) if D[0, j] < -0.99)]
        forced = {}
        for b, r in zip(far, plan):
            if r < k: forced.update({i: [top | x for x in range(1 << (r - 1))] for i in adj[b]})
        for seed in range(200):
            col = colour(adj, tets, set(far), k, forced, seed)
            if col is None: continue
            tot = rank2(col.values()); parts = [2 ** (tot - rank2([col[i] for i in adj[b]])) for b in far]
            good = all(rank2([col[i] for i in t if i in col]) == len([i for i in t if i in col]) for t in tets)
            if tot == k and good and sum(parts) == want + (1 if m("count") else 0): res[want] = parts; break
    ok = shape and set(res) == {3, 4}
    return ok, "right-angled, 120 sides, 600 corners: %s; outsides built: %s" % (shape, res)


def k7():
    """a plane that starts at the wall between (T0 = 0), sky bent open; r < 1: T grows, so it never crosses over"""
    lows = []; cone = 0.0
    for eps in (0.0, 1e-3, 1.0, 1e3):                                         # heat over push when a = l
        T, a = 0.0, 1e-6; low = 1e9
        while a < 0.9999:
            da = 1e-3 * a if a < 0.5 else 2e-4
            e = eps / a ** 4; f = a * a - 1
            ad = math.sqrt(a * a * (1 + e) ** 2 - f); Td = a * (1 + e) / abs(f)
            if m("side"): Td = -Td
            T += Td / ad * da; a += da; low = min(low, T)
            if a < 1: cone = max(cone, math.sqrt(1 - a * a) * math.cosh(T))   
                # under 1: inside the light cone of the start
        lows.append(low)
    # the empty case in closed form: sinh(chi) = tan(pi/4 + t/2) > 0 for all t in (-pi/2, pi/2)
    closed = min(math.tan(math.pi / 4 + t / 2) for t in np.linspace(-1.57, 1.57, 99))
    return min(lows) > 0 and closed > 0 and cone < 1 + 1e-6, ("a plane set in its own outside stays there, whatever "
        "its heat (least %.0e); so "
                                          "sides that never meet carry planes that never meet, three or without "
                                          "end" % min(lows))


def k8():
    # ds2 = -dt2 + cos2 t (open space): bend squared is 40 at every t; an even wave goes as the integral of cos^-4
    t = 1.5; e = 1e-4
    a = lambda s: math.cos(s)
    ad = (a(t + e) - a(t - e)) / (2 * e); add = (a(t + e) - 2 * a(t) + a(t - e)) / e ** 2
    sec_t = add / a(t); sec_s = (ad * ad - 1) / a(t) ** 2                      # both must be -1
    kret = 4 * (4 * sec_t ** 2 + 6 * sec_s ** 2)
    if m("bare"): kret = 1 / a(t) ** 8
    w = lambda s: 1 / math.cos(s) ** 4                                        
        # slope of the wave; its energy as the square
    grow = (w(1.57) / w(1.0)) ** 2
    return abs(kret - 40) < 1e-3 and grow > 1e15, ("the bend squared at the start and end stays 40 (here %.3f): an "
        "edge, not "
                                                   "a true end; a wave's energy grows there by %.0e and "
                                                   "on" % (kret, grow))


def k9():
    out = []; ok_om = 0.002; Rc = C / H0 / math.sqrt(ok_om)
    for l in ELL:
        whole = math.log(Rc / l)
        push = (3 * C ** 4 / (4 * math.pi * G * l * l) * (HB * C) ** 3) ** .25    # J; the push is 3 c^4/(4 pi G l^2)
        T = push / (math.pi ** 2 / 30 * 106.75) ** .25                        # heat worth one push
        hot = math.log(T / (KB * T0) * (106.75 / 3.91) ** (1 / 3))
        out.append((whole, hot, whole - hot, push / 1.602e-7))
    ok = 38 < out[0][2] < 43 and 33 < out[1][2] < 38 and Rc > R_SKY
    if m("sky"): ok = Rc < R_SKY
    return ok, ("open sky from l to %.0e m (%.0f times what we see): e^%.0f; e^%.0f in all, e^%.0f; e^%.0f of it since "
        "one push "
                "of heat, so e^%.0f; e^%.0f of fast "
                "growth" % (Rc, Rc / R_SKY, out[0][0], out[1][0], out[0][1], out[1][1],
                                                              out[0][2], out[1][2]))


def evolve(H, t):
    w, v = np.linalg.eigh(H); return v @ np.diag(np.exp(-1j * w * t)) @ v.conj().T


def k10():
    rng = np.random.default_rng(5)
    d = 4                                     # two arrangements, each a world of 4 states
    h1, h2 = [(lambda q: q + q.T)(rng.normal(size=(d, d))) for _ in range(2)]
    Z = np.zeros((d, d)); psi = np.concatenate([[1, 0, 0, 0], [0, 0, 0, 0]]).astype(complex)
    psi2 = (np.concatenate([[1, 0, 0, 0], [0, .5, 0, 0]]) / math.sqrt(1.25)).astype(complex)
    apart = np.block([[h1, Z], [Z, h2]])
    shares = [np.linalg.norm((evolve(apart, t) @ psi2)[:d]) ** 2 for t in (0, 1, 7)]
    own = evolve(h1, 3.0) @ psi[:d]
    seen = (evolve(apart, 3.0) @ psi2)[:d] / np.linalg.norm((evolve(apart, 3.0) @ psi2)[:d])
    same = abs(abs(np.vdot(own, seen)) - 1)
    g = 0.3; joined = np.block([[h1, g * np.eye(d)], [g * np.eye(d), h1]])     # like worlds and one lawful piece between
    U = evolve(joined, math.pi / 2 / g); over = np.linalg.norm((U @ psi)[d:]) ** 2
    ways = {W: math.log2(W) for W in (2, 8, 1024)}                             # what W even ways hand over at one cut
    ok = max(shares) - min(shares) < 1e-12 and same < 1e-12 and (over > 1 - 1e-9 if not m("piece") else over < .5)
    return ok, ("no piece: shares stand (%.0e) and each world runs as if alone (%.0e). With one: all of it goes over "
        "(%.6f). "
                "A sum of W even ways holds log2 W bits a cut: %s" % (max(shares) - min(shares), same, over, ways))


def k11():
    E = np.arange(6) * .4; w = np.exp(-E); w /= w.sum(); psi = np.diag(np.sqrt(w)); X = np.diag(np.arange(6.)) + .3 * (
        np.eye(6, k=1) + np.eye(6, k=-1))
    con = lambda M: np.sum(M * (X @ M @ X.T)) - np.sum(M * (X @ M)) * np.sum(M * (M @ X.T))
    whole = con(psi); one = [con(np.outer(np.eye(6)[i], np.eye(6)[i])) for i in range(6)]
    if m("term"): one = [whole]
    e = np.eye(6) / math.sqrt(6); q, _ = np.linalg.qr(np.random.default_rng(2).normal(size=(6, 6)))
    even = np.abs(q @ e @ q.T - e).max()                                      # another list of ways, the same whole
    return abs(whole) > .1 and max(map(abs, one)) < 1e-12 and even < 1e-12, (
        "the whole ties its two sides (%.2f), a term by itself doesn't (%.0e): it is two worlds not joined; for even "
        "ways "
        "any turned list makes the same whole (%.0e)" % (whole, max(map(abs, one)), even))


def dark(l, dn):
    """hole behind our sky: size of its face now, in our lengths' scale, and its ways per volume"""
    a_rad = math.pi ** 2 * KB ** 4 / (15 * HB ** 3 * C ** 3)
    u = dn * 7 / 8 * (4 / 11) ** (4 / 3) * a_rad * T0 ** 4
    H2 = 8 * math.pi * G * u / (3 * C ** 4)                                    # 1/m^2 = rh^4/(l^2 a^4)
    rh = (H2 * l * l) ** .25                                                  
        # rh/(a) in units with a = l at our place: rh/a
    return u, H2, rh


def k12():
    vol = 4 / 3 * math.pi * R_SKY ** 3; bits = []; ratio = []; per = []
    a_rad = math.pi ** 2 * KB ** 4 / (15 * HB ** 3 * C ** 3)
    u_all = a_rad * T0 ** 4 * (1 + 3.044 * 7 / 8 * (4 / 11) ** (4 / 3))
    for l in ELL:
        u, H2, x = dark(l, 0.107)
        G5 = G * l; s = x ** 3 / (4 * LP * LP * l) * 1.0                       # nats per m^3 of sky, the face / 4 G5
        s = (H2 * l * l) ** .75 / (4 * LP * LP * l)
        bits.append(s * vol / math.log(2))
        # a hole as warm as we: pi k T/(hbar c) = (H^2 / l^2)^(1/4) with lengths in m: H = (pi k T/hbar c)^2 l
        Hh = (math.pi * KB * T0 / (HB * C)) ** 2 * l
        ratio.append(3 * C ** 4 * Hh ** 2 / (8 * math.pi * G) / u_all)
        per.append(s)
    plane_ = 2891e6 * vol                                                     
        # nats in light and neutrinos of the same sky
    share = 0.107 * 7 / 8 * (4 / 11) ** (4 / 3) * a_rad * T0 ** 4 / u_all
    if m("ways"): plane_ = bits[0]
    z = [b * math.log10(2) for b in bits]
    ball = 4 / 3 * math.pi * (R_SKY / (C / H0 / math.sqrt(.002))) ** 3         
        # the sky we see, in the open sky's own bend
    few = [l * l / (4 * LP * LP) * ball / math.log(2) for l in ELL]            # the weightless hole: face at size l
    ok = few[1] < 1e-40 * bits[0] and few[0] > 2.5e28 and 5e100 < z[0] < 2e101 and 5e102 < z[1] < 2e103
    ok = ok and plane_ < 1e-10 * bits[0] and 1e52 < ratio[0] < 1e53
    return ok, ("the hole's ways %.0e; %.0e bits, a one with %.0e; %.0e zeros; the heat on our own plane has %.0e bits "
        "in the "
                "same sky; an open hole without weight %.0e; %.0e bits at most; even chances: %.0e; %.0e times our "
                "heat, allowed "
                "1/%.0f" % (*bits, *z, plane_ / math.log(2), *few, *ratio, 1 / share))


def ring(N):
    for s in itertools.product((1, -1), repeat=N): yield s


def k13():
    ok = True; n10 = 0; closed = 0
    for N in (2, 4, 6, 10):
        by = {}
        for s in ring(N):
            if s[0] != 1: continue                                            # ours is matter, by the upper half
            W = sum(x * (1 if i % 2 == 0 else -1) for i, x in enumerate(s)) / 2
            if m("turn"): W = sum(s) / 2
            by.setdefault(W, []).append(sum(s))
        for W, l in by.items(): ok &= abs(sum(l) / len(l) - (N - 2 * W) / (N - 1)) < 1e-12
        n10 = sum(sum(s) == 0 for s in ring(N)); closed = 2 ** N
    two = sum((2 if s[0] == s[1] else 0) for s in ring(2) if s[0] == 1 and s[0] == s[1])
    return ok and n10 == 252 and two == 2, ("rings of 2 to 10: any signs close, %d of %d of ten are half and half; mean "
                                            "(N - 2W)/(N - 1) right for every net turn" % (n10, closed))


def k14():
    """sources on a closed ring of places with links between: a light's lines balance only if the sum is nought"""
    n = 7; D = np.zeros((n, n))
    for i in range(n): D[i, i] = -1; D[i, (i + 1) % n] = 1                    # lines out less lines in at place i
    rng = np.random.default_rng(1); q = rng.integers(-3, 4, n).astype(float); q0 = q - q.mean()
    miss = lambda q: np.linalg.norm(D @ np.linalg.lstsq(D, q, rcond=None)[0] - q)
    q1 = q0.copy(); q1[0] += 1
    openD = np.zeros((n, n + 1))
    for i in range(n): openD[i, i] = -1; openD[i, i + 1] = 1
    miss_open = np.linalg.norm(openD @ np.linalg.lstsq(openD, q1, rcond=None)[0] - q1)
    fair = sum(sum(s) for s in ring(8))                                      # each arrangement with its mirror
    one = max(abs(sum(s)) for s in ring(8))
    ok = miss(q0) < 1e-9 and miss(q1) > .1 and miss_open < 1e-9 and fair == 0 and one == 8
    if m("open"): ok = miss_open > .1
    return ok, ("closed, with a light of the count: nought or no solution; with an end or no end to run to: any sum; "
        "without "
                "such a light: nought in the mean of all (%d), single ones up to %d of 8" % (fair, one))


def k15():
    """push short, fits, over x stuff x curve; which skies one hole (fixed push, curve) can give if heat and
    stuff are free"""
    sky = {}
    for push in (-1, 0, 1):
        for curve in (-1, 0, 1):
            # open, flat, closed; H^2 = push + n/a^3 - curve/a^2
            kinds = set()
            for n in (0.0, 0.01, 0.384900179, 5.0):
                h = lambda a: push + n / a ** 3 - curve / a ** 2
                a = np.exp(np.linspace(-9, 9, 40001)); v = push + n / a ** 3 - curve / a ** 2; pos = v > 1e-9
                if n == 0:
                    if pos.any() or (push, curve) == (0, 0) or push == -1 and curve == -1: kinds.add("none")
                    continue
                if n > .38 and n < .39 and push == 1 and curve == 1: kinds.add("brink"); continue
                runs = [(k, len(list(g))) for k, g in itertools.groupby(pos)]; r = [k for k, _ in runs]
                if r == [True]: kinds.add("ever")
                elif r == [True, False]: kinds.add("falls")
                elif r == [True, False, True]: kinds |= {"falls", "turns"}
            sky[push, curve] = kinds
    ours = len(sky[1, 0]) * 2; most = max(len(k) for k in sky.values()) * 2
    # 872's own list, regrouped: held x push x jump = 397 (theirs), three curves each; one hole for each
    holes = 397 * (3 if not m("curve") else 5)
    return ours == 4 and most == 10 and holes == 1191, ("flat, push over: %d regions (signs, stuff or none); bent in: "
        "up to %d; "
                                                        "397 ways to be held x 3 curves = %d holes at "
                                                        "least" % (ours, most, holes))


def k16():
    import glob
    import os
    import re
    here = os.path.dirname(os.path.abspath(__file__)); up = os.path.dirname(here)
    p = os.path.join(up, "CHECK-BIRTHS-896.md")
    if not os.path.exists(p): return True, "no page yet"
    text = unlit(open(p, encoding="utf8").read()); lines = text.split("\n")
    long_ = [i + 1 for i, x in enumerate(lines) if len(x) > 121 and not x.startswith("|") and "http" not in x]
    flat = lambda t: re.sub(r"\s+", " ", t); bad = []; n = 0
    for x in lines:
        q = re.match(r"\| \*\*In `([^`]+)`:\*\* \| (.*) \|$", x)
        if not q: continue
        spots = [os.path.join(up, q[1])]
        t = flat(unlit(open(next(f for f in spots if os.path.exists(f)), encoding="utf8").read()))
        t = re.sub(r" ?\*?\((Q2|896)\)\*?", "", t)
        for old, new in re.findall(r"«([^»]*)» → «([^»]*)»", q[2]):
            n += 1; old, new = (flat(y.replace("¦", "|")) for y in (old, new))
            # in the record the wordings are worked in: each old one is gone, or stands once
            if t.count(old) > (-1 if m("words") else 1):
                bad.append((q[1], t.count(old), old[:50]))
    tail = text.split("**For M, in plain words.**")[-1].split()
    mp = re.search(r"\*\*The map:\*\* (.*?)\n\n?[-#*|]", text, re.S)
    w = len(mp[1].split()) if mp else 0
    ok = not long_ and not bad and len(lines) <= 111 and len(tail) <= 160 and w <= 80 and n > 0
    return ok, "%d lines, long %s; %d wordings, off %s; for M %d words; map %d words" % (len(lines), long_, n, bad,
        len(tail), w)


CHECKS = [k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11, k12, k13, k14, k15, k16]
MUTANTS = {"sphere": "k1", "walls": "k2", "plane": "k3", "milne": "k4", "early": "k5", "count": "k6", "side": "k7",
           "bare": "k8", "sky": "k9", "piece": "k10", "term": "k11", "ways": "k12", "turn": "k13", "open": "k14",
               "curve": "k15", "words": "k16"}


def main():
    global MUT
    if "--mutants" in sys.argv:
        bad = 0
        for name, k in MUTANTS.items():
            MUT = name; ok, _ = globals()[k](); MUT = None
            print("%-7s %-4s %s" % (name, k, "MISSED" if ok else "caught")); bad += ok
        return bad
    bad = 0
    for f in CHECKS:
        ok, s = f(); bad += not ok; print("%-4s %s  %s" % (f.__name__, "ok " if ok else "BAD", s))
    print("%d of %d" % (len(CHECKS) - bad, len(CHECKS))); return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
