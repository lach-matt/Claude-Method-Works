#!/usr/bin/env python3
"""chance_852.py -- item 852: a chance for each place of the bulk's map, and where that chance is nought.

Kept: one gravity (G8) and one constant for the bulk (kap^2, the sum of the four sheets' bends squared), as in
EDGES-845.  Units: our Planck length 1 or our reach ell 1, as named.  g: a universe's gravity over ours.  x: the
stretch (1/depth factor), so g = x^2 down one bulk.  h: push over the fit, less one.  n: reach over own Planck length.
S: a sky's own horizon area over 4 G.  A "grain" is the bulk's least length l8.

exact    : f1 own gravity = G8 x the chance density of gravity's lowest wave.  f2 per grain: (own Planck length/l8)^2.
           f3 the share of that wave that lies deeper = own gravity there.  f4 the foot: nought, at an end; no node.
           f5 S = pi (sky/Planck length)^2 x Garriga and Sasaki's factor = minus the closed shape's action.
           f8 a second sheet costs (s/2) g S.  f10 the wave of a neighbour's place (slow planes).  f11 the sphere of
           bends: gravity itself is its lowest wave.  f13 both ends of the gravity axis (law; drawn to 5 in 100).
computed : f6 how sharply S picks.  f7 the balance of jumps, and a drain.  f9 how sharp a sheet's place is.
           f12 three rules at size nought.  f14 a warm foot.  f15 birth times life.  f16 where we sit on the sphere.
READ     : SIGMA-638 (a = 1.5 to 6 l5); DEPTH-823 (s = 2/3 for a push like ours at d(n)); LAW-729; hep-th/9912118.
assumed  : thin sheets and walls; Einstein's law down to the grain; f11, f16: an even ruler on the sphere of bends.
Nothing is summed past the bulk's face; the only horizons used are a sky's own and the bulk's foot as an end.

python3 chance_852.py [--selftest | --mutants | --tsv]      no argument: the tables of CHANCE-852.md
"""
import math
import os
import sys

import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp

LP, C, HBAR = 1.616255e-35, 2.99792458e8, 1.054571817e-34
ELLS = (0.667e-9, 10.607e-6)
WALLS = (1.5, 6.0)
YEAR = 3.15576e7
LH = C / (67.4e3 / 3.0857e22 * math.sqrt(0.685))          # our sky's radius once only dark energy is left
MUT = ""


def mut(name):
    return MUT == name


def near(a, b, tol=1e-6):
    return abs(a - b) <= tol * max(abs(a), abs(b), 1e-300)


# ---- the bulk --------------------------------------------------------------------------------------------------------
def l5(ell):
    return (LP ** 2 * ell) ** (1 / 3)


def bulk(ell, m):
    """a wall's reach, the grain l8, kap"""
    a = m * l5(ell)
    return a, ((2 / 15) * a ** 3 * l5(ell) ** 3) ** (1 / 6), math.sqrt(1 / ell ** 2 + 3 / a ** 2)


def corners(f):
    """least and most of f(ell, m) at each end of the window"""
    return [(min(v), max(v)) for v in ([f(e, m) for m in WALLS] for e in ELLS)]


def per_grain(ell, m):
    """chance of finding a quantum of gravity's lowest wave in one grain at our place"""
    return (LP / bulk(ell, m)[1]) ** 2


def per_grain_top(ell, m):
    a, l8, kap = bulk(ell, m)
    return 15 / 32 * (kap * l8) ** 4


# ---- a sky's own S ---------------------------------------------------------------------------------------------------
def dress(hl):
    """gravity's room under a sky that grows at H, over the flat one's; hl = H x reach / c"""
    if hl < 1e-5:
        return 1.0
    y = math.asinh(1 / hl)
    return (math.sinh(2 * y) / 2 - y) / math.sinh(y) ** 2


def entropy_over_n2(h):
    """S / n^2 for a push (1 + h) times the fit"""
    s = 2 * h + h * h
    return math.pi * dress(math.sqrt(s)) / s


S0 = math.pi * (LH / LP) ** 2
OUR_H = [0.5 * (e / LH) ** 2 for e in ELLS]


# ---- checks ----------------------------------------------------------------------------------------------------------
def f1():
    """own gravity = G8 x density, in 638's shape and in any other warped shape, with a sky that grows or not"""
    z, s, l, a = sp.symbols("z s l a", positive=True)
    room = 16 * l * a ** 3 * sp.integrate(s ** 3 / 6 * (1 + s) ** -6, (s, 0, sp.oo))
    ok = sp.simplify(room - sp.Rational(2, 15) * l * a ** 3) == 0
    Om = sp.symbols("Om", positive=True)
    count = Om ** -8 * Om ** 2                                       # sqrt(-g) |g^tt| per step of the hidden marks
    own = count * (Om ** 4 if not mut("our_metre") else 1)            # per own hidden room
    ok &= sp.simplify(own - Om ** -2) == 0                            # and own gravity goes as 1/Om^2 (815)
    # any warp A(y) and hidden room w(y): own Planck area from Einstein's action against the density of the wave
    rng = np.random.default_rng(852)
    for _ in range(5):
        c = rng.uniform(0.2, 1.5, 4)
        A = lambda y: math.exp(-c[0] * abs(y)) * (1 + 0.3 * math.sin(c[1] * y))
        w = lambda y: 1 + c[2] * math.exp(-c[3] * y * y)
        V = quad(lambda y: A(y) ** 2 * w(y), -60, 60, points=[0], limit=400)[0]
        y = rng.uniform(-2, 2)
        G_own = A(y) ** 2 / V                                         # in units of the bulk's gravity
        rho = A(y) ** 4 * w(y) / A(y) ** 2 / w(y) / V                 # sqrt(-g)|g^tt| per own hidden room
        ok &= near(G_own, rho, 1e-12)
    return bool(ok)


def f2():
    ok = True
    for ell in ELLS:
        for m in WALLS:
            a, l8, kap = bulk(ell, m)
            dens = 7.5 / (ell * a ** 3)                               # 1/room at our place
            ok &= near(dens * l8 ** (4 if not mut("three_ways") else 3), (LP / l8) ** 2, 1e-9)
            top = 7.5 * (kap / 2) ** 4 * l8 ** 4
            ok &= near(top, per_grain_top(ell, m), 1e-9) and 0.029 < top < 0.5
            ok &= near(top / per_grain(ell, m), 9 * ell / (16 * a), 1e-6)     # the strongest over ours, as EDGES-845
    lo, hi = corners(per_grain)
    return ok and 2.7e-18 < lo[0] < 2.9e-18 and 1.0e-17 < lo[1] < 1.2e-17 and 4e-21 < hi[0] < 5e-21


def f3():
    """The share of the wave past a sheet at stretch x, on that side; and the slopes of 815's m1."""
    ok = True
    for x in (0.9, 0.5, 0.1):
        d = 1 / x - 1                                                 # by the marks, in own reaches
        past = lambda t: quad(lambda s: s * s / 2 * (1 + t + s) ** -6, 0, np.inf, epsabs=0)[0]      # three walls' ways
        part, whole = (quad(past, q, np.inf, epsabs=0)[0] for q in (d, 0))
        ok &= near(part / whole, x ** (2 if not mut("deeper_cube") else 3), 1e-6)
    inside = lambda q: quad(lambda s: 20 * s ** 3 * (1 + s) ** -6, 0, q ** -0.5 - 1)[0]
    vals = [inside(q) for q in (0.5, 0.25, 0.1)]
    return ok and near(vals[0], 0.028, 0.03) and near(vals[1], 0.1875, 0.01) and near(vals[2], 0.50, 0.02)


def f4():
    """With dark energy: A = sinh(y0 - y)/sinh y0.  Nought at y0, as the distance squared; light needs endless marks."""
    y0 = 6.0
    A = lambda y: math.sinh(y0 - y) / math.sinh(y0)
    r = [A(y0 - e) ** 2 / e ** 2 for e in (1e-2, 1e-3, 1e-4)]
    ok = near(r[1], r[2], 1e-4) and A(y0) == 0
    far = [quad(lambda y: 1 / A(y), 0, y0 - e, limit=400)[0] for e in (1e-2, 1e-4, 1e-6)]
    ok &= near(far[2] - far[1], far[1] - far[0], 1e-3) and far[2] - far[1] > 1
    # the lowest wave over the depth has no node, every other one has (a grid of -(A^4 u')' = m^2 A^2 u)
    N = 400
    y = (np.arange(N) + 0.5) * (y0 - 0.5) / N
    e = y[1] - y[0]
    Am = np.array([A(v + e / 2) for v in y[:-1]]) ** 4
    W = np.array([A(v) for v in y]) ** 2
    M = np.zeros((N, N))
    for i, q in enumerate(Am):
        M[i, i] += q; M[i + 1, i + 1] += q; M[i, i + 1] -= q; M[i + 1, i] -= q
    M = M / np.sqrt(np.outer(W, W)) / e ** 2
    val, vec = np.linalg.eigh(M)
    nodes = [int((np.diff(np.sign(vec[:, j])) != 0).sum()) for j in range(4)]
    return ok and abs(val[0]) < 1e-6 and nodes == ([0, 1, 2, 3] if not mut("a_node_below") else [1, 1, 2, 3])


def f5():
    """G5 = k = 1.  Minus the closed shape's action = its horizon's area/4 = pi (1/H)^2/G4 x the factor."""
    ok = True
    for r0 in (0.4, 2.0, 7.0):
        O4 = 8 * math.pi ** 2 / 3
        v5 = 2 * O4 * quad(lambda r: math.sinh(r) ** 4, 0, r0)[0]
        v4 = O4 * math.sinh(r0) ** 4
        push = 3 / (4 * math.pi) / math.tanh(r0)
        action = v5 / (2 * math.pi) - push * v4 / (3 if not mut("push_whole") else 1)
        area = 2 * 4 * math.pi * quad(lambda r: math.sinh(r) ** 2, 0, r0)[0]
        law = math.pi * math.sinh(r0) ** 2 * dress(1 / math.sinh(r0))
        gs = math.pi * math.sinh(r0) ** 2 * (1 / math.tanh(r0) - r0 / math.sinh(r0) ** 2)     # eq. 3.6, READ
        ok &= near(-action, area / 4, 1e-7) and near(area / 4, law, 1e-7) and near(law, gs, 1e-7)
        ok &= near(entropy_over_n2(1 / math.tanh(r0) - 1), law, 1e-7)
    return ok and 3.2e122 < S0 < 3.4e122 and 7e-72 < OUR_H[0] < 9e-72 and 2.0e-63 < OUR_H[1] < 2.1e-63


def f6():
    """S against h: endless at the fit, falling all the way; the chance e^S lies within 1/S of the least h there is."""
    hs = np.logspace(-8, 1, 60)
    v = [entropy_over_n2(h) for h in hs]
    ok = all(b < a for a, b in zip(v, v[1:])) and near(v[0] * 2 * hs[0] / math.pi, 1, 1e-4)
    n2 = 200.0                                                        # a small case, summed openly
    hm = 0.05
    top = n2 * entropy_over_n2(hm)
    f = lambda h: math.exp(n2 * entropy_over_n2(h) - top)
    whole = quad(f, hm, 1, points=[hm * 1.01, hm * 1.1], limit=400)[0]
    band = hm / top * (3 if not mut("wide_band") else 0.3)
    ok &= quad(f, hm, hm + band)[0] / whole > 0.94
    ok &= near(S0, (ELLS[0] / LP) ** 2 * math.pi / (2 * OUR_H[0]), 1e-6)
    return ok


def thin(Va, Vb, w):
    """Two skies (8 pi G = 1) joined by a wall of push w: action of the closed shape, by volumes; 1/size^2"""
    ka = (Vb - Va) / (3 * w) + w / 4
    kb = (Vb - Va) / (3 * w) - w / 4
    q = kb * kb + Vb / 3
    rho = 1 / math.sqrt(q)
    Ha, Hb = math.sqrt(Va / 3), math.sqrt(Vb / 3)
    ta, tb = math.acos(max(-1, min(1, ka * rho))), math.acos(max(-1, min(1, kb * rho)))
    cap = lambda t: 2 / 3 - math.cos(t) + math.cos(t) ** 3 / 3
    va = 2 * math.pi ** 2 / Ha ** 4 * cap(ta)
    vb = 2 * math.pi ** 2 / Hb ** 4 * (4 / 3 - cap(tb))
    return -Va * va - Vb * vb - w / 2 * 2 * math.pi ** 2 * rho ** 3, q


def sky_S(V):
    return 24 * math.pi ** 2 / V


def f7():
    ok = True
    for Va, Vb, w in ((0.2, 0.5, 0.1), (0.3, 0.9, 0.6), (0.1, 0.12, 0.3)):
        I, q = thin(Va, Vb, w)
        J, p = thin(Vb, Va, w)                                       # the same shape told from the other side
        ok &= near(I, J, 1e-9) and near(q, p, 1e-9)
        down, up = I + sky_S(Vb), I + sky_S(Va)
        ok &= 0 < down < up and down <= sky_S(Vb) and near(up - down, sky_S(Va) - sky_S(Vb), 1e-9)
    # three skies that jump into one another; then one of them drains
    S = np.array([2.0, 5.0, 9.0])
    I = np.array([[0, -1.0, -0.5], [-1.0, 0, -1.5], [-0.5, -1.5, 0]])
    R = np.exp(-(S[:, None] + I)) * (1 - np.eye(3))                  # from row to column
    if mut("one_way"):
        R = np.triu(R)
    def slowest(R, drain):
        L = R.T - np.diag(R.sum(1) + drain)
        val, vec = np.linalg.eig(L)
        j = np.argmax(val.real)
        p = np.abs(vec[:, j].real)
        return val[j].real, p / p.sum()
    v, p = slowest(R, np.zeros(3))
    ok &= abs(v) < 1e-12 and np.allclose(p, np.exp(S) / np.exp(S).sum(), atol=1e-9)
    v, q = slowest(R, np.array([0, 0, 5.0]))                          # the roomiest drains fast
    return ok and v < 0 and q[2] < 0.05 and int(q.argmax()) == 1      # now the longest-lived leads


def two_planes(k2, x, H):
    """one side: room under a sky growing at H (our reach 1), a second plane at stretch x, bend k2 past it"""
    y1 = math.asinh(1 / H)
    y = y1 - math.asinh(x / H)
    A2 = lambda v: (H * math.sinh(y1 - v)) ** 2
    y2 = math.asinh(k2 * x / H) / k2
    B2 = lambda v: (H / k2 * math.sinh(k2 * (y2 - v))) ** 2
    return quad(A2, 0, y, epsrel=1e-10)[0] + quad(B2, 0, y2, epsrel=1e-10)[0]


def f8():
    """Our push alone sets H, so the second sheet only takes room: S = S0 (1 - s g / 2) with one on one side."""
    H, ok = 1e-4, True
    alone = two_planes(1.0, 0.5, H)
    for k2, x in ((3.0, math.sqrt(0.5)), (3.0, 0.1), (1.2, 0.9)):
        s = 1 - 1 / k2
        cost = 1 - (alone + two_planes(k2, x, H)) / (2 * alone)
        ok &= near(cost, s / (2 if not mut("both_sides") else 1) * x * x, 1e-3)
    gain = [S0 * d / e for d, e in ((1.0e-17, ELLS[0]), (1.8e-15, ELLS[1]))]     # our push halved, a flat strip between
    ok &= near(gain[0], 5.0e114, 0.02) and near(gain[1], 5.6e112, 0.02)
    return ok and near(alone, 0.5, 1e-3) and 5.4e121 < S0 / 6 < 5.6e121


def blur(ell, d):
    """spread of a plane's place over a patch d wide, no holder: l_P ell / (sqrt(6 pi) d)"""
    return LP * ell / (math.sqrt(6 * math.pi) * d)


def f9():
    ok = True
    for ell in ELLS:
        push = 3 * HBAR * C / (4 * math.pi * LP ** 2 * ell ** 2)      # J/m^3
        for d in (ell, 1e-17):
            wave2 = quad(lambda k: k * math.exp(-k * k) / (4 * math.pi ** 2), 0, 20)[0] / d ** 2
            ok &= near(math.sqrt(HBAR * C * wave2 / push), blur(ell, d), 1e-6)
        ok &= near(blur(ell, ell) / LP, 0.2303 if not mut("eighth_pi") else 0.33, 1e-3)
    ok &= near(3 * HBAR * C / (4 * math.pi * LP ** 2 * ELLS[0] ** 2), 6.5e61, 0.01)
    # at the strong end (n = 2.3 to 18) the place is known to 1 to 10 parts in 100 of its reach
    return ok and 0.012 < 0.2303 / 18 < 0.014 and 0.09 < 0.2303 / 2.3 < 0.11


def f10():
    """Slow planes whose pushes fit: (a1'^2)/k1 - (1/k1 - 1/k2) a2'^2 = what the bulk holds past them; nought if cold.
    So the still wave obeys a plain wave equation in a1, a2, and with DeWitt's rule it goes as a2 near a2 = 0."""
    ok = True
    k1, k2 = 1.0, 3.0
    for C1, C2, a1, a2 in ((1e-5, 0.0, 1.0, 0.7), (1e-5, 1e-5, 1.0, 0.3)):
        C1, C2 = C1 * a2 ** 4, C2 * a2 ** 4
        v1 = C1                                                       # (H1 a1^2)^2 from its own fit
        g = lambda H2: math.sqrt(k2 ** 2 + H2 - C2 / a2 ** 4) - math.sqrt(k1 ** 2 + H2 - C1 / a2 ** 4) - (k2 - k1)
        lo, hi = -5e-3, 5e-3
        for _ in range(200):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if g(lo) * g(mid) > 0 else (lo, mid)
        v2 = lo * a2 ** 4
        left = v1 / k1 - (1 / k1 - 1 / k2) * v2
        ok &= abs(left - C2 / k2) < 3e-3 * C1
    F = lambda q: math.sin(1.7 * q) + 0.4 * q * q
    psi = lambda u, v: (F(u - v) - F(u + v)) if not mut("free_foot") else F(u - v) + F(u + v)
    e = 1e-3
    box = (psi(2 + e, 0.5) + psi(2 - e, 0.5) - psi(2, 0.5 + e) - psi(2, 0.5 - e)) / e ** 2
    ok &= abs(box) < 1e-5 and abs(psi(2, 0)) < 1e-12
    ok &= near(psi(2, 1e-3) ** 2 / psi(2, 5e-4) ** 2, 4, 1e-4)         # as x^2: as own gravity
    return ok and near(1 - 0.5 ** 1.5, 0.646, 1e-3) and near(1 - math.sqrt(0.5), 0.293, 1e-3)


def f11():
    p = sp.symbols("p1:5", positive=True)
    G = sp.prod(p)
    ok = sum(sp.diff(G, q, 2) for q in p) == 0                        # harmonic, of degree 4: -4(4+2) on the sphere
    ok &= all(G.subs(q, 0) == 0 for q in p)
    # directly on the sphere: Laplace-Beltrami in 2 alpha, 2 beta, 2 gamma
    a, b, c = sp.symbols("a b c", positive=True)
    f = sp.sin(a) ** 2 * sp.cos(a) ** 2 * sp.sin(b) * sp.cos(b) * sp.sin(c) * sp.cos(c)
    J = sp.sin(a) * sp.cos(a)
    lap = sp.diff(J * sp.diff(f, a), a) / J + sp.diff(f, b, 2) / sp.cos(a) ** 2 + sp.diff(f, c, 2) / sp.sin(a) ** 2
    ok &= sp.simplify(lap + (24 if not mut("wrong_note") else 15) * f) == 0
    # it is the lowest: a grid in b alone, lowest of -(d/db)^2 with noughts at 0 and pi/2 is sin b cos b
    N = 200
    M = (2 * np.eye(N) - np.eye(N, k=1) - np.eye(N, k=-1)) / (math.pi / 2 / (N + 1)) ** 2
    val, vec = np.linalg.eigh(M)
    return bool(ok) and near(val[0], 4, 1e-3) and bool((np.diff(np.sign(vec[:, 0])) == 0).all())


def rules(L2):
    """Psi'' = K^2 a^2 (1 - a^2/L^2) Psi, K = 3 pi/2, l_P = 1, S = pi L^2.  ln|Psi|^2 outside for: nought at a = 0 with
    slope 1 (DeWitt; normed to its own height outside instead, no sky is favoured: 2609.21585, eq. 71, READ); and
    |Psi(outside)|^2/|Psi(0)|^2 for the wave that only runs outward."""
    K, L = 1.5 * math.pi, math.sqrt(L2)
    U = lambda a: K * K * a * a * (1 - a * a / L2)
    end = 1.6 * L
    s = solve_ivp(lambda a, v: [v[1], U(a) * v[0]], (0, end), [0.0, 1.0], rtol=1e-9, atol=1e-30)
    q = math.sqrt(-U(end))
    dw = math.log(s.y[0, -1] ** 2 * q + s.y[1, -1] ** 2 / q)
    out = solve_ivp(lambda a, v: [v[1], U(a) * v[0]], (end, 0), [1 / math.sqrt(q) + 0j, 1j * math.sqrt(q)], rtol=1e-9,
                    atol=1e-12)
    return dw, -math.log(abs(out.y[0, -1]) ** 2), abs(out.y[0]).argmax() == len(out.t) - 1


def f12():
    a, b = rules(4.0), rules(10.0)
    dS = math.pi * 6.0
    up, down = (b[0] - a[0]) / dS, (b[1] - a[1]) / dS
    if mut("signs_alike"):
        down = -down
    first = (2 * LP ** 2 * LH) ** (1 / 3)                            # first nought over our sky's size (their eq. 66)
    tall = a[2] and b[2]                                             # the outward wave is tallest at nothing
    return near(up, 1, 0.02) and near(down, -1, 0.02) and tall and near(first, 4.4e-15, 0.02)


def grav_share(c, weight):
    """Part of the sphere of bends with gravity under c of the most: even count, or by the wave squared.
    gravity/most = (1 - t^2) sin B sin D, t even in (-1, 1), B and D even in (0, pi)."""
    if weight:
        F = lambda q: 1.0 if q >= 1 else (2 / math.pi) * (math.asin(q) - q * math.sqrt(1 - q * q) if q > 1e-3
                                                          else 2 / 3 * q ** 3)
        w = lambda y: 15 / 8 * y * y                                     # both halves of t; y = 1 - t^2
        wb = lambda sb: 2 / math.pi * 2 * sb * sb
    else:
        F = lambda q: 1.0 if q >= 1 else (2 / math.pi) * math.asin(q)
        w, wb = (lambda y: 1.0), (lambda sb: 2 / math.pi)
    lo = math.log(c) - 3
    def inner(y):
        g = lambda s: wb(math.exp(s)) * F(c / (y * math.exp(s))) * math.exp(s) / math.sqrt(1 - math.exp(2 * s))
        cut = -1e-3
        tail = wb(1.0) * F(c / y) * math.acos(math.exp(cut))
        return quad(g, lo - 5, cut, limit=200, epsrel=1e-7, epsabs=0)[0] + tail
    # t = 1 - e^r near the end, plain elsewhere
    y = lambda r: math.exp(r) * (2 - math.exp(r))
    f = lambda r: w(y(r)) * inner(y(r)) * math.exp(r)
    return quad(f, lo - 5, 0, limit=200, epsrel=1e-6, epsabs=0)[0]


def f13():
    """Per amount of gravity the chance goes to nought at the most (a root) by any smooth count, for it is one point;
    at gravity nought only if the wave is nought there."""
    rng = np.random.default_rng(1)
    t, B, D = rng.uniform(-1, 1, 4000000), rng.uniform(0, math.pi, 4000000), rng.uniform(0, math.pi, 4000000)
    g = (1 - t * t) * np.sin(B) * np.sin(D)
    ok = True
    for w in (np.ones_like(g), g * g):
        a, b = (w * (g > 1 - 0.04)).sum(), (w * (g > 1 - 0.01)).sum()
        ok &= near(math.log(a / b) / math.log(4), 1.5 if not mut("a_wall_at_the_top") else 1.0, 0.05)
    lo = [(g * g * (g < c)).sum() / (g * g).sum() for c in (0.05, 0.1)]
    ok &= near(lo[1], grav_share(0.1, True), 0.03) and near((g < 0.1).mean(), grav_share(0.1, False), 0.01)
    return ok and lo[0] < lo[1] / 5


def f14():
    """A warm foot: the count of gravity's quanta, r^3/f, grows without end as ln at the face: it isn't nought there."""
    f = lambda r: r * r * (1 - (r ** -4 if not mut("warm_is_cold") else 0))
    v = [quad(lambda s: (1 + math.exp(s)) ** 3 / f(1 + math.exp(s)) * math.exp(s), math.log(e), 0)[0]
         for e in (1e-2, 1e-4, 1e-6)]
    cold = quad(lambda r: r, 1e-9, 1)[0]                                 # the cold one: r^3/r^2 from nought
    ok = near(v[2] - v[1], v[1] - v[0], 2e-2) and near((v[2] - v[1]) / math.log(100), 0.25, 1e-2)
    return ok and near(cold, 0.5)


def leap(x, t):
    """Jump from a bulk of bend 1 to bend x by a wall at t of the least push: exponent/n^2 (READ law, own sum)"""
    s = t * (x - 1)
    k = lambda r: s - math.sqrt(1 / r ** 2 + x * x) + math.sqrt(1 / r ** 2 + 1)
    lo, hi = 1e-9, 1e9
    if k(hi) >= 0:
        return None
    for _ in range(300):
        mid = math.sqrt(lo * hi)
        lo, hi = (mid, hi) if k(mid) > 0 else (lo, mid)
    return math.pi * quad(lambda r: 4 * r ** 3 * k(r), 0, lo)[0]


def f15():
    """ln(birth x life) = (+S or -S) + B for skies above nought.  B never passes S: with minus the misfits win."""
    B = leap(1.5, 0.5)
    ok = near(B * (ELLS[0] / LP) ** 2, 1.04e49, 0.02) and leap(1.5, 1.01) is None
    for h in (1e-3, 0.05, 0.4):
        ok &= entropy_over_n2(h) > 50 * B
    sign = -1 if not mut("one_sign_only") else 1
    score = lambda sg, n2, h: n2 * (sg * entropy_over_n2(h) + B)
    ok &= score(1, 900, 0.01) > score(1, 100, 0.01) > score(1, 100, 0.1)          # plus: weak and fitting wins
    ok &= score(sign, 900, 0.01) < score(sign, 100, 0.01) < score(sign, 100, 0.1)  # minus: strong and unfit wins
    return ok


def our_share(weight):
    def f(ell, m):
        a = m * l5(ell)
        k = bulk(ell, m)[2]
        return grav_share(16 / (ell * a ** 3 * k ** 4), weight)
    return corners(f)


def f16():
    even = our_share(False)
    ok = 3e-15 < even[0][0] and even[0][1] < 1.7e-14 and 7e-18 < even[1][0] and even[1][1] < 3.5e-17
    # as CHECK-FLUX-839: all but 4e-15 to 1.5e-14; 8e-18 to 3e-17 have more gravity than ours
    c = [grav_share(q, True) for q in (1e-6, 1e-8)]
    slope = math.log(c[0] / c[1]) / math.log(100)
    return ok and (2.9 if not mut("cube_lost") else 0.9) > slope > (2.7 if not mut("cube_lost") else 0.5)


CHECKS = [f1, f2, f3, f4, f5, f6, f7, f8, f9, f10, f11, f12, f13, f14, f15, f16]
MUTANTS = {"our_metre": f1, "three_ways": f2, "deeper_cube": f3, "a_node_below": f4, "push_whole": f5, "wide_band": f6,
           "one_way": f7, "both_sides": f8, "eighth_pi": f9, "free_foot": f10, "wrong_note": f11, "signs_alike": f12,
           "a_wall_at_the_top": f13, "warm_is_cold": f14, "one_sign_only": f15, "cube_lost": f16}


# ---- tables ----------------------------------------------------------------------------------------------------------
def fmt(p):
    return "%.1e to %.1e; %.1e to %.1e" % (p[0] + p[1])


def places():
    """name, g over ours, chance of gravity's quantum in one grain (4 corners), - ln(chance) of a sheet there by the
    balance's plus sign, the neighbour wave's chance over that beside us (DeWitt's rule at the foot), remark"""
    pg = corners(per_grain)
    deep = lambda g: "%.1e" % (S0 / 3 * g)
    row = lambda nm, g, cost, w, note: (nm, g, fmt([(a * g, b * g) for a, b in pg]) if g else "0", cost, w, note)
    top = corners(per_grain_top)
    out = [row("x(n), our place", 1.0, "0", "-", "we are here: given"),
           row("the other side of our plane", 1.0, "0", "1", "like sides: a mirror, the same chance (exact)"),
           row("c(n) beside us, a whole plane like ours", 1.0, deep(1.0), "1", "s = 2/3 taken as at d(n)"),
           row("d(n) by depth, 0.35 l down", 0.5, deep(0.5), "0.5", "s = 2/3, READ DEPTH-823"),
           row("half our gravity along a wall, 0.35 a", 0.5, deep(0.5), "0.5", "same law for a wall's s"),
           row("a tenth, 1.15 l or 1.15 a", 0.1, deep(0.1), "0.1", ""),
           row("a hundredth, 2.3 l or 2.3 a", 0.01, deep(0.01), "0.01", ""),
           row("last clumps that make stars", 1e-5, deep(1e-5), "1e-5", "5.8 l down, or a universe by itself"),
           row("the foot (cold)", 0.0, "0", "0", "exactly nought; an end"),
           ("the strongest (a shape of its own)", "%.1e to %.1e; %.1e to %.1e" % sum(
               corners(lambda e, m: 9 * e / (16 * m * l5(e))), ()), fmt(top), "-", "-",
            "greatest chance per grain; S at our misfit 1e72 to 1e74, not nought")]
    return out


def tables():
    print("S of our sky %.3g; ln-ratio to half our dark energy the same; 10^-%.2g" % (S0, S0 / math.log(10)))
    print("misfit h %.2g; %.2g, so 1/h %.2g; %.2g" % (*OUR_H, 1 / OUR_H[0], 1 / OUR_H[1]))
    print("one part in 1e122 less dark energy: %.3g times likelier" % math.exp(S0 * 1e-122))
    print("chance per grain, ours:", fmt(corners(per_grain)))
    print("chance per grain, strongest:", fmt(corners(per_grain_top)))
    print("S at the strongest with our h:", fmt(corners(lambda e, m: (lambda a, l8, k: math.pi * (2.92 / (k * l8) ** 3)
          ** 2 * 2 / (2 * OUR_H[ELLS.index(e)]))(*bulk(e, m)))))
    print("spread of a plane's place: patch one reach wide %.2f own Planck lengths" % (blur(1, 1) / LP))
    for i, (e, d) in enumerate(zip(ELLS, ((1.0e-17, 7.1e-17), (2.5e-16, 1.8e-15)))):
        print("  beside us, patch as wide as the gap %.1e to %.1e m: %.1e to %.1e m; equal at %.1e m; strip gains S by "
              "%.1e to %.1e" % (*d, blur(e, d[0]), blur(e, d[1]), math.sqrt(LP * e / math.sqrt(6 * math.pi)),
                                S0 * d[0] / e, S0 * d[1] / e))
    print("cost of a second plane like ours at d(n): %.2g; at stretch x: %.2g x^2" % (S0 / 6, S0 / 3))
    print("part of the sphere of bends with no more gravity than ours, even count:", fmt(our_share(False)))
    print("  and by the wave squared:", fmt(our_share(True)))
    print("neighbour with half our gravity or more: 0.29 (even), %.2f (DeWitt's rule)" % (1 - 0.5 ** 1.5))
    print("the balance would take e^(%.1e) beats; our sky is %.0e beats old" % (S0, 13.8e9 * YEAR * C / LP))
    for g in (2.0, 0.5, 0.1):
        print("  g %.1f, same dark energy per own m3: S over ours %.3g; same misfit: %.3g" % (g, g ** -2, g ** -3))
    for r in places():
        print(" | ".join(str(v) for v in r))


def write_tsv():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "CHANCE-852.tsv"), "w") as f:
        f.write("place\town gravity over ours\tchance of a quantum of gravity in one grain there (smallest l; largest l)"
                "\tminus ln of the chance of a sheet there, balance with +S (one more plane against none)"
                "\tneighbour's chance per step of stretch, over that beside us (DeWitt's rule)\tremark\n")
        for r in places():
            f.write("\t".join("%g" % v if isinstance(v, float) else str(v) for v in r) + "\n")


def main():
    global MUT
    arg = sys.argv[1] if len(sys.argv) > 1 else ""
    if arg == "--selftest":
        bad = 0
        for f in CHECKS:
            ok = f()
            bad += not ok
            print("%-4s %s" % (f.__name__, "ok" if ok else "FAIL"))
        sys.exit(bad > 0)
    if arg == "--mutants":
        left = 0
        for name, f in MUTANTS.items():
            MUT = name
            try:
                caught = not f()
            except Exception:
                caught = True
            MUT = ""
            left += not caught
            print("%-20s %-4s %s" % (name, f.__name__, "caught" if caught else "NOT CAUGHT"))
        sys.exit(left > 0)
    if arg == "--tsv":
        return write_tsv()
    tables()


if __name__ == "__main__":
    main()
