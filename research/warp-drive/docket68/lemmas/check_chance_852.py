#!/usr/bin/env python3
"""check_chance_852.py -- second reader of CHANCE-852 (items 852 and 856): the page's sums again, by another road.

Own code, nothing taken from chance_852.py.  Units: kap = 1 (the bulk's one constant) or our reach = 1, as named.
A: the depth factor, 1 at our place; own gravity = A^2.  p1..p4: the four sheets' bends, p1 ours.

exact    : j1 own gravity = G8 x chance per own hidden room; it adds up to one; per own room of all seven ways it is
           1/A instead.  j2 the share that lies deeper in every way = own gravity (flat sky), not under a growing one.
           j6 the patch's lowest wave, its note 24, how many waves there are, the second one's nought.
           j8 gravity's own ruler for the bends is their logarithm (before the shape settles).
           j11 one best place across the hidden ways, if nothing is below nought.  j15 tries without end.
computed : j3 grain and Planck length.  j4 S, the table of section 2, a sheet more.  j5 walls over the least don't bar
           jumps between skies above nought.  j7 the shares on the patch, by residues.  j9 the shares by other rulers.
           j10 the neighbour's wave by two rulers.  j12 the wave with its best place at us.  j13 peaks with the plus
           sign.  j14 the root at the top.
recalled : M. Riesz: the best place of a wave of note L lies at least pi/(2L) from its nearest nought (j12).
READ     : a = 1.5 to 6 l5 (SIGMA-638); the weakest, 2e-71; 4e-63, the stars' window 1e-5 to 40, 120 (EDGES-845).

python3 check_chance_852.py [--selftest | --mutants]      no argument: the numbers of CHECK-CHANCE-852.md
"""
import itertools
import math
import sys

import mpmath as mp
import numpy as np
import sympy as sp
from scipy.integrate import quad

mp.mp.dps = 40
LP, C = 1.616255e-35, 2.99792458e8
LH = C / (67.4e3 / 3.0857e22 * math.sqrt(0.685))
ELL = (0.667e-9, 10.607e-6)
MULT = (1.5, 6.0)
WEAKEST = (2e-71, 4e-63)
M = ""


def bad(name):
    return M == name


def near(a, b, tol=1e-6):
    return abs(a - b) <= tol * max(abs(a), abs(b), 1e-300)


def shape(ell, m):
    l5 = (LP * LP * ell) ** (1 / 3)
    a = m * l5
    l8 = (2 / 15 * (a * l5) ** 3) ** (1 / 6)
    kap = math.sqrt(ell ** -2 + 3 * a ** -2)
    return a, l8, kap, 1 / (ell * kap), 16 / (ell * a ** 3 * kap ** 4)          # last two: our bend, our gravity/most


def all_shapes():
    return [[shape(e, m) for m in MULT] for e in ELL]


# ---- section 1 -------------------------------------------------------------------------------------------------------
def corner(c, p):
    """integral of (c + p.z)^-6 over all four z above nought, by plain nested antiderivatives"""
    return c ** -2 / (5 * 4 * 3 * 2 * p[0] * p[1] * p[2] * p[3])


def j1():
    ok = True
    rng = np.random.default_rng(7)
    p = np.array([0.3, 1.1, 0.7, 2.0])
    V = 16 * corner(1.0, p)
    # adds up to one: sampled over the sixteenth with z = s/(1-s)
    s = rng.random((400000, 4))
    z = s / (1 - s)
    A = 1 / (1 + z / 1.0 @ p)
    jac = 1 / np.prod((1 - s) ** 2, axis=1)
    ok &= near(16 * float(np.mean(A ** 6 * jac)) / V, 1, 0.05)
    # the count of quanta: sqrt(-g) |g^tt| = A^8 / A^2; own hidden room A^4; Newton's own strength A^2/V from A^2 R
    for a in (1.0, 0.6, 0.1):
        chance = a ** 6 / V / a ** 4
        ok &= near(chance, a ** (2 if not bad("not_own") else 4) / V)
        ok &= near(chance / a ** 3 * V, 1 / a)                       # per own room of all seven ways: grows downward
    # a growing sky, one depth: chance per own metre A^2/int A^2 against G4 = G5/int A^2 by our metre, A^2 more by theirs
    y0, y = 3.0, 1.2
    f = lambda v: (math.sinh(y0 - v) / math.sinh(y0)) ** 2
    ok &= near(quad(lambda v: f(v) / quad(f, 0, y0)[0], 0, y0)[0], 1)
    return bool(ok)


def deeper_growing(Y, y0):
    """share of one side's wave past the place Y above the foot, over own gravity there"""
    room = lambda q: math.sinh(2 * q) / 4 - q / 2
    return room(Y) / room(y0) / (math.sinh(Y) / math.sinh(y0)) ** 2


def j2():
    z1, z2, z3, z4, c = sp.symbols("z1:5 c", positive=True)
    p = sp.symbols("p1:5", positive=True)
    base, k, front = c + sum(a * b for a, b in zip(p, (z1, z2, z3, z4))), 6, sp.Integer(1)
    for a, b in zip(p, (z1, z2, z3, z4)):                            # each step: -(...)^(1-k)/((k-1) p), read at nought
        ok_step = sp.simplify(sp.diff(-base ** (1 - k) / ((k - 1) * a), b) - base ** -k) == 0
        base, k, front = base.subs(b, 0), k - 1, front / ((k - 1) * a) * int(ok_step)
    f = front * base ** -k
    want = c ** (-2 if not bad("share_is_cube") else -3) / (120 * sp.prod(p))
    ok = sp.simplify(f - want) == 0                                  # share beyond a place = (1/c)^2 = own gravity
    ok &= near(deeper_growing(80, 82), 1, 1e-3) and near(deeper_growing(1.0, 82), 0.59, 0.01)
    ok &= near(deeper_growing(1e-2, 82) / 1e-2, 2 / 3, 1e-2)         # by the foot: the cube, not the square
    return bool(ok)


def j3():
    r = [[(LP / s[1]) for s in row] for row in all_shapes()]
    ok = near(r[0][0], 3.31e-9, 0.01) and near(r[1][1], 6.57e-11, 0.01)
    ok &= all((v < 1) != bad("page_sentence") for row in r for v in row)         # our Planck length lies far UNDER l8
    return ok and near(r[0][0] ** 2, 1.09e-17, 0.01) and near(r[1][1] ** 2, 4.32e-21, 0.01)


# ---- section 2 and 7 -------------------------------------------------------------------------------------------------
def S5(h, n):
    """own sum: horizon area over 4 G5, G5 = k = 1 (push (1+h) of the fit, both sides), n^2 = 1/G4 lp^2 -> here 1"""
    r0 = math.atanh(1 / (1 + h))
    return n * n * 2 * 4 * math.pi * quad(lambda r: math.sinh(r) ** 2, 0, r0)[0] / 4


def j4():
    ok = all(near(S5(h, 1) * (2 * h + h * h) / math.pi, 1, 0.12 if h < 0.03 else 0.6) for h in (1e-3, 0.02, 0.3))
    S0 = math.pi * (LH / LP) ** 2
    ok &= near(S0 / math.log(10), 1.43e122, 0.02) and near(math.exp(S0 * 1e-122), 27, 0.1)
    h = [0.5 * (e / LH) ** 2 for e in ELL]
    ok &= near(1 / h[0], 1.2e71, 0.05) and near(1 / h[1], 4.9e62, 0.05)
    ok &= near(math.pi * (ELL[0] / LP) ** 2 / (2 * h[0]), S0, 1e-9)
    # like growth H: S = pi/(H^2 G), so 1/g; like dark energy per own m3: H^2 as g, 1/g^2; like misfit: 1/g^3
    S = lambda G, H2: math.pi / (H2 * G)
    ok &= near(S(2, 1), S(1, 1) / 2) and near(S(2, 2), S(1, 1) / 4) and near(S(2, 4), S(1, 1) / 8)
    # one sheet more on one side: room (1 - x^2)/2 + x^2/(2 k2) of (1/2 + 1/2)
    cost = lambda k2, x: 1 - (0.5 + (1 - x * x) / 2 + x * x / (2 * k2))
    ok &= near(cost(3, 1), 1 / 3) and near(cost(3, math.sqrt(0.5)), 1 / 6)
    ok &= cost(1.0 if not bad("constant_steps") else 3.0, 0.7) < 1e-12            # one constant: no push, no cost
    return ok and near(S0 / 3, 1.1e122, 0.02) and near(S0 / 6, 5.5e121, 0.02)


def bounce(UT, UF, w):
    """8 pi G = 1: exponent of the jump F -> T by a wall of push w"""
    k = (UF - UT) / (3 * w)
    r2 = 1 / (UF / 3 + (k - w / 4) ** 2)
    r = math.sqrt(r2)
    part = lambda U, s: 12 * math.pi ** 2 / U * (math.copysign(1, s) * abs(1 - U * r2 / 3) ** 1.5 - 1)
    return 2 * math.pi ** 2 * r ** 3 * w + part(UT, k + w / 4) - part(UF, k - w / 4)


def j5():
    ok = True
    for UT, UF in ((0.05, 0.1), (1e-3, 0.1), (0.1, 0.10001)):
        least = 2 / math.sqrt(3) * (math.sqrt(UF) - math.sqrt(UT)) * 3 ** 0.5     # any mark for "heavy"
        for w in (0.5 * least, 3 * least, 100 * least):
            B, S = bounce(UT, UF, w), 24 * math.pi ** 2 / UF
            ok &= 0 < B <= S * (1 + 1e-9)
            up = B + 24 * math.pi ** 2 / UT - S                                   # the way back
            ok &= up > B and (math.isfinite(up) != bad("barred_above"))
    return ok


# ---- section 5 -------------------------------------------------------------------------------------------------------
def on_sphere(F, p):
    """Laplacian of the round three-sphere at p, straight from great circles: sum of second slopes"""
    p = np.array(p) / np.linalg.norm(p)
    q, _ = np.linalg.qr(np.column_stack([p, np.eye(4)[:, :3]]))
    e, tot = 1e-3, 0.0
    for j in range(1, 4):
        t = q[:, j]
        tot += (F(p * math.cos(e) + t * math.sin(e)) + F(p * math.cos(e) - t * math.sin(e)) - 2 * F(p)) / e ** 2
    return tot / F(p)


def harmonics(m):
    """how many waves of note 4 + 2m are nought on the whole rim: kernel of the Laplacian on P * q_m(p^2)"""
    idx = [i for i in itertools.product(range(m + 1), repeat=4) if sum(i) == m]
    low = {i: k for k, i in enumerate([i for i in itertools.product(range(m), repeat=4) if sum(i) == m - 1])}
    L = np.zeros((max(len(low), 1), len(idx)))
    for c, i in enumerate(idx):
        for a in range(4):
            n = 2 * i[a] + 1
            if n > 1:
                j = tuple(v - (b == a) for b, v in enumerate(i))
                L[low[j], c] += n * (n - 1)
    return len(idx) - (np.linalg.matrix_rank(L) if m else 0)


def j6():
    P = lambda p: p[0] * p[1] * p[2] * p[3]
    W = lambda p: P(p) * (3 * p[0] ** 2 - p[1] ** 2 - p[2] ** 2 - p[3] ** 2)
    ok = True
    for p in ((1, 1, 1, 1), (0.2, 1, 2, 0.7), (0.05, 1, 1, 1.3)):
        ok &= near(on_sphere(P, p), -24 if not bad("another_note") else -15, 1e-3)
    ok &= near(on_sphere(W, (0.2, 1, 2, 0.7)), -48, 1e-3)
    ok &= [harmonics(m) for m in range(4)] == [1, 3, 6, 10]
    # lowest: any other shape that is nought on the rim has a higher mean note (Rayleigh), sampled
    rng = np.random.default_rng(3)
    x = np.abs(rng.normal(size=(200000, 4)))
    x /= np.linalg.norm(x, axis=1)[:, None]
    for c in ((0.3, 0, 0, 0), (0, 0.5, -0.4, 0), (-0.6, 0, 0, 0.6)):
        f = np.prod(x, axis=1) * (1 + x ** 2 @ np.array(c))
        g = np.zeros_like(x)
        e = 1e-5
        for a in range(4):
            y = x.copy(); y[:, a] += e
            y /= np.linalg.norm(y, axis=1)[:, None]
            g[:, a] = (np.prod(y, axis=1) * (1 + y ** 2 @ np.array(c)) - f) / e
        ok &= (g ** 2).sum() / (f ** 2).sum() > 24.01
    return bool(ok)


def share(c, wave):
    """part of the patch with gravity under c of the most.  (bends^2) are Dirichlet(b,b,b,b), b = 1/2 by an even count,
    3/2 by the wave squared; the product's moments are Gammas; small c: the residue at s = -b"""
    b = mp.mpf(3 if wave else 1) / 2
    mom = lambda s: (mp.mpf(256) ** s * mp.gamma(4 * b) / mp.gamma(b) ** 4 * mp.gamma(b + s) ** 4
                     / mp.gamma(4 * b + 4 * s))
    q, r, n = mp.mpf(c) ** 2, mp.mpf("0.2"), 64
    tot = 0
    for j in range(n):
        z = r * mp.expjpi(mp.mpf(2 * j) / n)
        tot += mom(-b + z) * q ** (b - z) / (b - z) * z
    return float((tot / n).real)


def j7():
    g = [[s[4] for s in row] for row in all_shapes()]
    w = [[share(c, True) for c in row] for row in g]
    e = [[share(c, False) for c in row] for row in g]
    ok = near(w[0][0], 4.8e-48, 0.02) and near(w[0][1], 2.9e-46, 0.02) and near(w[1][0], 2.6e-56, 0.02)
    ok &= near(w[1][1], 1.5e-54, 0.03) and near(e[0][0], 4.0e-15, 0.02) and near(e[1][1], 3.2e-17, 0.02)
    # an own draw as witness of the method, where c isn't small
    x = np.abs(np.random.default_rng(5).normal(size=(3000000, 4)))
    x /= np.linalg.norm(x, axis=1)[:, None]
    P = 16 * np.prod(x, axis=1)
    ok &= near(float((P < 0.02).mean()), share(0.02, False), 0.02)
    ok &= near(float((P ** 2 * (P < 0.1)).sum() / (P ** 2).sum()), share(0.1, True), 0.05)
    # given that stars can shine there
    top = 120 if not bad("no_window") else 1e9
    ok &= near(share(g[0][0], True) / share(top * g[0][0], True), 7.4e-7, 0.02)
    ok &= near(share(g[0][0], False) / share(top * g[0][0], False), 0.0106, 0.02)
    ok &= near(share(g[0][0], True) / share(40 * g[0][0], True), 1.9e-5, 0.02)
    return ok


def j8():
    """ds2 = A(u,v)^2 (-dt2 + dx2 + du2/p(t)^2 + dv2/q(t)^2), a cut-down of 638 with two walls: the part of sqrt(-g) R
    with motion, less a full derivative, is A^4/(p q) x (sum of (ln p)'^2 - (sum of (ln p)')^2): only logarithms."""
    t, x, y, z, u, v = X = sp.symbols("t x y z u v")
    p, q = sp.Function("p", positive=True)(t), sp.Function("q", positive=True)(t)
    A = 1 / (1 + u + v)
    d = [-A ** 2, A ** 2, A ** 2, A ** 2, A ** 2 / p ** 2, A ** 2 / q ** 2]
    n = 6
    G = [[[0] * n for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i == j:
                for k in range(n):
                    G[k][i][i] = (-sp.diff(d[i], X[k]) if k != i else sp.diff(d[i], X[k])) / (2 * d[k])
            else:
                G[i][i][j] = G[i][j][i] = sp.diff(d[i], X[j]) / (2 * d[i])
    R = 0
    for i in range(n):
        r = 0
        for k in range(n):
            r += sp.diff(G[k][i][i], X[k]) - sp.diff(G[k][i][k], X[i])
            for m in range(n):
                r += G[k][k][m] * G[m][i][i] - G[k][i][m] * G[m][i][k]
        R += r / d[i]
    root = A ** 6 / (p * q)
    S = -sp.log(p) - sp.log(q)
    want = A ** 4 / (p * q) * (sp.diff(p, t) ** 2 / p ** 2 + sp.diff(q, t) ** 2 / q ** 2 - sp.diff(S, t) ** 2)
    full = sp.diff(2 * A ** 4 * sp.diff(1 / (p * q), t), t)
    if bad("even_ruler"):
        want = want * p ** 2
    still = (root * R).subs({p: sp.Symbol("P"), q: sp.Symbol("Q")}).doit()
    rest = root * R - want - full - still.subs({sp.Symbol("P"): p, sp.Symbol("Q"): q})
    pt = {sp.diff(p, t, 2): sp.Rational(3, 7), sp.diff(q, t, 2): sp.Rational(-2, 5)}
    pt2 = {sp.diff(p, t): sp.Rational(1, 3), sp.diff(q, t): sp.Rational(5, 4)}
    val = rest.subs(pt).subs(pt2).subs({p: sp.Rational(6, 5), q: sp.Rational(2, 3), u: sp.Rational(1, 2), v: 2})
    return sp.simplify(val) == 0


def log_ruler(rim, top, free):
    """walls kept alike, ruler ln(gravity) from the rim to the strongest: part of the lowest wave weaker than ours"""
    X, L = math.log(1 / rim), math.log(1 / rim) + math.log(top)
    k = math.pi / L / (2 if free else 1)
    f = lambda q: q / 2 - math.sin(2 * k * q) / (4 * k)
    return f(X) / f(L)


def j9():
    # a ruler that is even in p^s near the rim: wave p^s, share as g^(3 s)
    ok = True
    for s in (1.0, 0.5, 0.1):
        a, b = (quad(lambda q: math.sin(math.pi * q) ** 2, 0, c ** s)[0] for c in (1e-6, 1e-8))
        ok &= near(math.log(a / b) / math.log(100), 3 * s if not bad("any_ruler") else 3, 0.06)
    lo = [log_ruler(WEAKEST[i], 1 / [s[4] for s in all_shapes()[i]][j], fr) for i in (0, 1) for j in (0, 1)
          for fr in (True, False)]
    ok &= 0.54 < min(lo) and max(lo) < 0.98
    far = [1 - log_ruler(10.0 ** -k, 1e16, True) for k in (30, 100, 300)]      # rim further off: all goes to nought
    return ok and far[0] > far[1] > far[2] and far[2] < 0.12


def j10():
    s = 2 / 3
    th = lambda x: math.atanh(math.sqrt(s) * x)
    ok = True
    # both a + b a2 and a + b artanh(sqrt(s) a2/a1) obey the plain wave law in a1, sqrt(s) a2
    for F in (lambda U, V: 0.3 + V, lambda U, V: 0.3 + math.atanh(V / U)):
        e, U, V = 1e-3, 1.0, 0.45
        ok &= abs((F(U + e, V) + F(U - e, V) - F(U, V + e) - F(U, V - e)) / e ** 2) < 1e-4
    half = math.sqrt(0.5)
    a = [1 - half ** 3, 1 - (th(half) / th(1)) ** 3]
    b = [1 - half, 1 - th(half) / th(1)]
    if bad("one_ruler"):
        a[1] = a[0]
    ok &= near(a[0], 0.646, 1e-3) and near(a[1], 0.81, 0.01)
    return ok and near(b[0], 0.293, 0.01) and near(b[1], 0.43, 0.02)


# ---- item 856: where the chance is best ------------------------------------------------------------------------------
def peaks(slopes):
    """slopes of ln A between sheets, from far left to far right: how many tops"""
    return sum(1 for a, b in zip(slopes, slopes[1:]) if a > 0 > b)


def j11():
    # shape f^-2 (a sky growing at H, here one way wide, and the hidden ways): null energy along any hidden direction e
    # = (D - 2) (second slope of f along e)/f - (ways of the sky) H^2
    t, x, y, z = X = sp.symbols("t x y z")
    f = 1 + y ** 2 / 3 + sp.exp(z) * y + z ** 2
    H = sp.Symbol("H", real=True)
    d = [-1 / f ** 2, sp.exp(2 * H * t) / f ** 2, 1 / f ** 2, 1 / f ** 2]
    n = 4
    g = sp.diag(*d); gi = g.inv()
    Ch = [[[sum(gi[a, e] * (sp.diff(g[e, b], X[c]) + sp.diff(g[e, c], X[b]) - sp.diff(g[b, c], X[e])) for e in [a]) / 2
            for c in range(n)] for b in range(n)] for a in range(n)]
    two = lambda a, b, c: sum(Ch[a][a][e] * Ch[e][b][c] - Ch[a][c][e] * Ch[e][b][a] for e in range(n))
    Ric = lambda b, c: sum(sp.diff(Ch[a][b][c], X[a]) - sp.diff(Ch[a][b][a], X[c]) + two(a, b, c) for a in range(n))
    k = [1, 0, sp.Rational(3, 5), sp.Rational(4, 5)]
    lhs = sum(k[b] * k[c] * Ric(b, c) for b in range(n) for c in range(n))
    slope2 = sum(k[b] * k[c] * sp.diff(f, X[b], X[c]) for b in range(2, 4) for c in range(2, 4))
    pt = {y: sp.Rational(1, 2), z: 0}
    ok = sp.simplify((lhs - 2 * slope2 / f + H ** 2).subs(pt)) == 0
    # so in a flat or growing sky f never bends down, and 1/f has one top (or one flat top).
    # Along one depth: a push over nought lowers the slope
    rng = np.random.default_rng(11)
    for _ in range(300):
        steps = np.abs(rng.normal(size=7)) * (1 if not bad("push_below") else rng.choice([-1, 1], 7))
        s = steps.sum() / 2 * rng.uniform(0.5, 1) - np.concatenate([[0], np.cumsum(steps)])
        ok &= peaks(s) <= 1
    ok &= peaks([2, -1, 1, -3]) == 2                                 # a push below nought between them: two tops
    # 638: how many sheets hold a region = in how many ways it is a top; only one of 81 is one in all four
    ok &= sum(1 for r in itertools.product((-1, 0, 1), repeat=4) if not any(r)) == 1
    return bool(ok)                                                  # (a sky that falls in, H^2 < 0, allows a valley)


def j12():
    deg = [[math.pi / 2 / math.asin(s[3]) for s in row] for row in all_shapes()]
    ok = near(deg[0][1], 5.4e16, 0.01) and near(deg[0][0], 2.2e17, 0.02) and near(deg[1][1], 3.4e19, 0.01)
    ok &= near(deg[1][0], 1.4e20, 0.03)
    # Riesz, tried on many waves of note L that are nought at 0: the best place is never nearer than pi/(2L)
    rng = np.random.default_rng(2)
    th = np.linspace(-math.pi, math.pi, 20001)
    for L in (4, 6, 10):
        for _ in range(40):
            T = sum(rng.normal() * np.sin(j * th) for j in range(1, L + 1))
            best = abs(th[np.argmax(np.abs(T))])
            ok &= min(best, math.pi - best) >= math.pi / (2 * L * (1 if not bad("nearer") else 0.5)) - 1e-3
    T = lambda q: math.sin(40 * q)                                   # tops off the rim: at 1, 3, 5 times the first
    tops = [q for q in np.linspace(1e-4, 0.25, 25000) if T(q) ** 2 >= max(T(q - 1e-5) ** 2, T(q + 1e-5) ** 2)]
    ok &= near(tops[1] / tops[0], 3, 1e-2) and near(tops[2] / tops[0], 5, 1e-2)
    return bool(ok)


def second_wave():
    F = lambda p: p * (1 - p * p) ** 1.5 * (1 - 4 * p * p)
    ps = np.linspace(1e-4, 1 - 1e-4, 200001)
    v = np.array([F(q) for q in ps])
    a, b = ps[np.argmax(v)], ps[np.argmin(v)]
    g = lambda q: 16 * q * ((1 - q * q) / 3) ** 1.5
    return a, b, g(a), g(b)


def j13():
    S0 = math.pi * (LH / LP) ** 2
    x = 1 / math.sqrt(S0 / 3)                                        # top of x^2 e^(-(S0/3) x^2)
    f = lambda q: 2 * math.log(q) - S0 / 3 * q * q
    ok = f(x) > f(x * 1.01) and f(x) > f(x * 0.99) and near(x, 9.5e-62, 0.02)
    ok &= x < math.exp(-82) if not bad("above_the_foot") else x > math.exp(-82)
    a, b, ga, gb = second_wave()
    return ok and a < 0.5 < b and near(ga, 0.73, 0.01) and near(gb, 0.61, 0.01)


def j14():
    # near the top g = 1 - q with q a sum of three squares: room as q^(3/2); by draws of the Dirichlet's own law
    x = np.abs(np.random.default_rng(9).normal(size=(4000000, 4)))
    x /= np.linalg.norm(x, axis=1)[:, None]
    P = 16 * np.prod(x, axis=1)
    a, b = (P > 0.96).sum(), (P > 0.99).sum()
    return near(math.log(a / b) / math.log(4), 1.5 if not bad("no_root") else 0.5, 0.05) and P.max() <= 1 + 1e-9


def j15():
    miss = lambda ps: math.exp(sum(math.log1p(-q) for q in ps))
    ok = miss([1e-3] * 20000) < 1e-8 and miss([0.0] * 1000) == 1.0
    fading = miss([0.25 / k ** 2 for k in range(1, 20000)])          # tries whose chances fade: not sure at all
    return ok and (fading > 0.6) != bad("always_sure")


CHECKS = [j1, j2, j3, j4, j5, j6, j7, j8, j9, j10, j11, j12, j13, j14, j15]
MUTANTS = {"not_own": j1, "share_is_cube": j2, "page_sentence": j3, "constant_steps": j4, "barred_above": j5,
           "another_note": j6, "no_window": j7, "even_ruler": j8, "any_ruler": j9, "one_ruler": j10, "push_below": j11,
           "nearer": j12, "above_the_foot": j13, "no_root": j14, "always_sure": j15}


def report():
    for e, row in zip(ELL, all_shapes()):
        for m, (a, l8, kap, d, g) in zip(MULT, row):
            print("l %.3g a %.1f l5: Planck/grain %.2g, per grain %.2g; our bend %.2g kap, gravity %.2g of the most"
                  % (e, m, LP / l8, (LP / l8) ** 2, d, g))
            print("   as weak or weaker: wave %.2g, even %.2g; if g < 120: %.2g, %.2g; if g < 40: %.2g, %.2g" % (
                share(g, True), share(g, False), share(g, True) / share(120 * g, True),
                share(g, False) / share(120 * g, False), share(g, True) / share(40 * g, True),
                share(g, False) / share(40 * g, False)))
            w = WEAKEST[ELL.index(e)]
            print("   log ruler, rim at the weakest: weaker than ours %.2f (top free), %.2f (top nought); note for a "
                  "best place here %.2g" % (log_ruler(w, 1 / g, True), log_ruler(w, 1 / g, False),
                                            math.pi / 2 / math.asin(d)))
    print("share deeper over own gravity, a reach above the foot %.2f, a tenth %.3f" % (
        deeper_growing(1, 82), deeper_growing(0.1, 82)))
    print("second wave: tops at our bend %.3f, %.3f kap, gravity %.2f, %.2f of the most" % second_wave())
    print("plus sign with DeWitt's: best place at stretch %.2g; foot at %.2g" % (
        1 / math.sqrt(math.pi * (LH / LP) ** 2 / 3), math.exp(-82)))


def main():
    global M
    arg = sys.argv[1] if len(sys.argv) > 1 else ""
    if arg == "--selftest":
        res = [(f.__name__, bool(f())) for f in CHECKS]
        for n, r in res:
            print("%-4s %s" % (n, "ok" if r else "FAIL"))
        sys.exit(not all(r for _, r in res))
    if arg == "--mutants":
        left = 0
        for name, f in MUTANTS.items():
            M = name
            try:
                caught = not f()
            except Exception as err:
                caught = False
                print(name, "error", err)
            M = ""
            left += not caught
            print("%-16s %-4s %s" % (name, f.__name__, "caught" if caught else "NOT CAUGHT"))
        sys.exit(left > 0)
    report()


if __name__ == "__main__":
    main()
