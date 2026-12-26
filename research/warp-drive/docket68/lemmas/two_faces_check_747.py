#!/usr/bin/env python3
"""two_faces_check_747.py -- item 747: "the one face only looks like one face; it is in fact two".  Tested, and broken
where
it breaks.  The page is TWO-FACES-CHECK-747.md.  Own code; nothing of the record is imported.

Shapes: ds2 = -f dt2 + dx2/f + R2 dOmega_3, R2 = x2 + w2, mouth radius 1, c = 1, a clock = mouth radius / c, y = R2 - 1.
A: f = 1 - 1/R2.  B (cold bounce): f = y3/((1+y)(1+y2)).  C (cold room): f = y2/(1+y+y2).
b = sqrt(1 - w2).  The faces are at x = +b (ours, black) and x = -b (position n's, white).  k = f'/2 at a face, the pull.
COMPUTED HERE: every check T1 to T13.
READ (given with the question): l5 = 6.7e-10; one quantum D = 2.4e-28; T = 4e25 to 9e28 clocks; k T below 1 to 60.
ASSUMED: D is added at a fixed throat (T7); in B and C it enters as an extra -D/R2 (T7); light is a test field (T10,
T11); a mouth's energy over a time T is uncertain by hbar/(2T) (T8, an estimate).
RECALLED: N = area/(4 ln2) in smallest areas (T8); the stress of a massless field in two
dimensions (checked in T10 by its conservation and its trace); Walker's rule for gluing blocks (used in T6).
Run: python3 two_faces_check_747.py [--selftest]      --selftest also runs the mutants: each changes the math, and
    must make
its check fail.  A crash is not counted as a catch.
"""
import math
import sys
import time

import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.special import ellipe, ellipeinc

L5, QUANTUM, WRITE, KT = 6.7e-10, 2.4e-28, (4e25, 9e28), (1., 60.)
PI = math.pi
X = sp.symbols("x", real=True)
W = sp.symbols("w", positive=True)
Y = X ** 2 + W ** 2 - 1
SHAPES = {"A": 1 - 1 / (1 + Y), "B": Y ** 3 / ((1 + Y) * (1 + Y ** 2)), "C": Y ** 2 / (1 + Y + Y ** 2)}


def shape(n):
    def f(x, w):
        y = x * x + w * w - 1                                            # near a face use depth() instead: no cancelling
        return {"A": y / (1 + y), "B": y ** 3 / ((1 + y) * (1 + y * y)), "C": y * y / (1 + y + y * y)}[n]
    return f


def bb(w):
    return math.sqrt((1 - w) * (1 + w))


def fall(n, w, e):
    """time by the faller's own clock from face to face, energy e per mass; x = b sin(s)"""
    b, f = bb(w), shape(n)
    return 2 * quad(lambda s: b * math.cos(s) / math.sqrt(max(e * e - f(b * math.sin(s), w), 1e-300)), 0, PI / 2,
                    limit=400, epsabs=1e-13, epsrel=1e-9)[0]


def closed(w, e):
    """family A, 0 <= e < 1: from face to face, and from rest on our side to rest on theirs"""
    b2 = 1 - w * w
    q2 = (e * e * w * w + b2) / (1 - e * e)
    c = 2 * w / math.sqrt(1 - e * e)
    return c * ellipeinc(math.asin(min(1., math.sqrt(b2 / q2))), -q2 / w ** 2), c * ellipe(-q2 / w ** 2)


def t1(m):
    """A: the longest time between the faces"""
    out = []
    for w in (.05, .3, .6, .9, .999):
        b = bb(w)
        num = quad(lambda s: math.sqrt(b * b * math.sin(s) ** 2 + w * w), -PI / 2, PI / 2)[0]   # dx/sqrt(-f)
        form = 2 * ellipe(b * b) if m != "R left out" else PI
        out.append(abs(num - form))
    top, low = 2 * ellipe(2e-40), 2 * ellipe(1 - 1e-12)
    # any other path, driven or not: dtau2 = dx2/|f| - |f| dt2 - R2 dOmega2, so it is never longer
    ok = max(out) < 1e-9 and abs(top - PI) < 1e-12 and abs(low - 2) < 1e-9
    return ok, "longest time from face to face 2 E(m = 1 - w2): 2 clocks at w -> 0, %.4f at 0.6, %.4f at 0.9, " \
        "pi = %.4f at w -> 1" % (2 * ellipe(.64), 2 * ellipe(.19), top)


def t2(m):
    """A: the time of one who falls in with energy e"""
    bad = 0.
    for w in (.3, .8, .99):
        b = bb(w)
        one = b + w * w * math.asinh(b / w)
        bad = max(bad, abs(fall("A", w, 1.) / one - 1))
        for e in (.02, .3, .9):
            bad = max(bad, abs(fall("A", w, e) / closed(w, e if m != "wrong energy" else e * e)[0] - 1))
            t = fall("A", w, e)
            bad = max(bad, 0 if 2 * b / math.sqrt(e * e + (b / w) ** 2) <= t <= 2 * b / e else 1)
    w = math.sqrt(1 - 1e-8)
    lim = [fall("A", w, e) / (2 * math.atan(1e-4 / e)) for e in (1e-5, 1e-4, 1e-2)]
    ok = bad < 1e-7 and max(abs(v - 1) for v in lim) < 1e-3
    return ok, "from rest far off: b + w2 asinh(b/w) (%.3f clocks at 0.6); near w = 1 with energy e: 2 atan(b/e), " \
        "so 2b/e -> 0 for a fixed e; to see pi one needs e below b" % (.8 + .36 * math.asinh(.8 / .6))


def t3(m):
    """the same pi clocks are met round the one face"""
    rows = []
    for w, e in ((1., 1e-3), (1., .3), (math.sqrt(1 - 1e-8), 1e-3), (math.sqrt(1 - 1e-8), 1e-6)):
        b2 = (1 - w) * (1 + w)
        x0 = math.sqrt((e * e * w * w + b2) / (1 - e * e))              # there f = e2: it is at rest
        inside = closed(w, e)[0]
        whole = 2 * quad(lambda s: math.sqrt((x0 * math.sin(s)) ** 2 + (w * w if m != "flat neck" else 0)), 0, PI / 2,
                         epsrel=1e-11)[0] / math.sqrt(1 - e * e)
        rows.append((whole / closed(w, e)[1], whole, inside))
    ok = all(abs(r[0] - 1) < 1e-8 for r in rows) and abs(rows[0][1] - PI) < 1e-4 and rows[0][2] < 1e-12 and \
        abs(rows[2][2] - 2 * math.atan(.1)) < 1e-4 and rows[3][2] > .99 * PI
    return ok, "let go at rest close to the ONE face (w = 1), a thing goes through it and is at rest on the other " \
        "side after %.4f clocks, none of them between faces; so pi is the neck's own time, no mark of two" % rows[0][1]


def t4(m):
    """A: the room's volume, and its limit"""
    b, w = sp.symbols("b w", positive=True)
    r2 = sp.symbols("r2", positive=True)
    peak = sp.solve(sp.diff(r2 ** 2 * (1 - r2), r2), r2)                # (R3 sqrt|f|)2 = R4 (1 - R2)
    five = [quad(lambda x: (x * x + v * v) ** 1.5, -bb(v), bb(v))[0] / bb(v) for v in (.999999, .9999999)]
    if m == "own time":
        five = [v / 1e-3 for v in five]
    s = sp.symbols("s")
    f = SHAPES["A"].subs(W, sp.sqrt(1 - b ** 2))
    near = sp.limit(sp.simplify(f.subs(X, b * s)) / b ** 2, b, 0)       # t -> T/b, x -> b s: -(s2-1)dT2 + ds2/(s2-1)
    gap = sp.simplify((SHAPES["A"] - SHAPES["A"].subs(W, 1)).subs(X, 0) + (1 - W ** 2) / W ** 2)
    ok = sp.Rational(2, 3) in peak and abs(five[1] - 2) < 1e-5 and sp.simplify(near - (s ** 2 - 1)) == 0 and gap == 0
    return ok, "per clock of the README the room holds at most 2 pi2 w2 b of space (w2 above 2/3) and 4 pi2 b of " \
        "space-time: nought at w -> 1.  Over a passage 4 pi2 k T, %.0f to %.0f at k T = 1 to 60; over all time " \
        "endless, at every w < 1.  Rescaled by b it tends to a room of its own, -(s2-1)dT2 + ds2/(s2-1) with a round " \
        "3-sphere of radius 1; unscaled the space tends to the one face, off by b2/w2" % tuple(
            4 * PI ** 2 * v for v in KT)


def t5(m):
    """what one outside can measure"""
    def ruler(w):                                                        # from the face to x = 1, x = b cosh(s)
        b = bb(w)
        return quad(lambda s: math.sqrt((b * math.cosh(s)) ** 2 + w * w), 0, math.acosh(1 / b), limit=300)[0]
    c = math.sqrt(2) - 1 + math.log(4 / (1 + math.sqrt(2)))
    fit = [ruler(math.sqrt(1 - b * b)) + (math.log(b) if m != "no log" else 0) - c for b in (1e-2, 1e-3, 1e-4)]

    def off(eta):                                                        # ruler down to l5 above the mouth: one - two
        z = 2 * L5 / (2 * eta)
        return math.asinh(math.sqrt(z)) - .5 * math.log(4 * z) if z < 1e6 else .25 / z

    lo, hi = 1e-30, 1e-6
    for _ in range(200):
        mid = math.sqrt(lo * hi)
        lo, hi = (mid, hi) if off(mid) < L5 else (lo, mid)
    path = L5 ** 2 / 8                                                   # 2 sqrt(1 - w2) = l5
    ok = abs(fit[2]) < 1e-6 and abs(lo / (4 * L5 ** 2) - 1) < 1e-3 and not SHAPES["A"].subs(X, sp.sqrt(sp.Symbol(
        "R") ** 2 - W ** 2)).simplify().has(W)
    far = [c - math.log(k / t) for k, t in ((60., 4e25), (1., 9e28))]
    return ok, "the clock rate at a given sphere doesn't know w (exact).  Under l5 once 1 - w is below %.1e (mouth " \
        "less throat), %.1e (ruler, stopping l5 above the mouth), %.1e (a ray's path 2b from face to face).  The " \
        "ruler to the face itself GROWS as ln(1/b) + %.3f: %.0f to %.0f mouth radii in a passage that lasts, endless " \
        "at w = 1" % (L5, lo, path, c, *far)


def t6(m):
    """how many faces"""
    out = {}
    for n in "ABC":
        for w in (sp.Rational(3, 5), sp.Integer(1)):
            num = sp.numer(sp.together(SHAPES[n].subs(W, w)))
            z = sp.roots(sp.Poly(num, X))
            real = {r: k for r, k in z.items() if r.is_real}
            if m == "count with order":
                real = {(r, i): k for r, k in real.items() for i in range(k)}
            out[n, w] = (len(real), sorted(set(real.values())))
    two, one = [out[n, sp.Rational(3, 5)] for n in "ABC"], [out[n, sp.Integer(1)] for n in "ABC"]
    ok = two == [(2, [1]), (2, [3]), (2, [2])] and one == [(1, [2]), (1, [6]), (1, [4])]
    # each outside is one block: x* runs from -oo at its face to +oo, so it has two edges there, one black, one white
    star = sp.simplify(sp.diff(X - 1 / X, X) - 1 / SHAPES["A"].subs(W, 1)) == 0
    surfaces = {k: 2 * 2 - (2 - v[0][0]) for k, v in (("w < 1", two), ("w = 1", one))}     # ours and theirs
    return ok and star, "a ray that goes through meets 2 surfaces f = 0 for w < 1 and 1 at w = 1.  Orders: A 1+1 -> " \
        "2, B 3+3 -> 6, C 2+2 -> 4.  Each universe has one black and one white face; ours and theirs make %d surfaces " \
        "for w < 1 and %d at w = 1, where our black is their white" % (surfaces["w < 1"], surfaces["w = 1"])


def t7(m):
    """energy added at a fixed throat"""
    d = sp.symbols("d", positive=True)
    f = 1 - (1 + d) / (1 + X ** 2)
    face = sp.sqrt(d)
    k = sp.simplify(sp.diff(f, X).subs(X, face) / 2)
    exact = sp.simplify(k - sp.sqrt(d) / (1 + d)) == 0 and f.subs(X, face) == 0
    low = sp.simplify((1 - (1 - d) / (1 + X ** 2)).subs(X, 0) - d) == 0  # taken away: f >= d > 0, no face at all
    kq = math.sqrt(QUANTUM) if m != "pull as D" else QUANTUM
    kt = [kq * t for t in WRITE]
    allow = [(c / t) ** 2 for c, t in ((60., 4e25), (1., 9e28))]
    cold = {n: (p / 2) * QUANTUM ** ((p - 1) / p) for n, p in (("B", 6), ("C", 4))}
    num = {}
    for n, p in (("B", 6), ("C", 4)):                                    # -D/R2 added, checked at a D one can see
        g, D = (lambda x: shape(n)(x, 1.) - 1e-9 / (1 + x * x)), 1e-9
        lo, hi = 1e-4, 1.
        for _ in range(200):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if g(mid) < 0 else (lo, mid)
        num[n] = (g(lo * 1.0001) - g(lo * .9999)) / (.0002 * lo) / 2 / ((p / 2) * D ** ((p - 1) / p))
    ok = exact and low and kt[0] > 60 and kt[1] / kt[0] > 1e3 and all(abs(v - 1) < .05 for v in num.values()) and \
        6e11 < kt[0] < 6.5e11
    return ok, "a share D parts the one face into two at x = +-sqrt(D), pull sqrt(D)/(1+D); taken away, no face is " \
        "left.  One quantum: faces %.1e apart, k = %.2e, k T = %.0e to %.0e; allowed D %.1e to %.1e.  B, C at w = 1: " \
        "k = %.0e, %.0e, k T from %.0e, %.0e" % (2 * kq, kq, *kt, allow[1], allow[0], cold["B"], cold["C"],
                                                 cold["B"] * WRITE[0], cold["C"] * WRITE[0])


def t8(m):
    """how near to one a passage has to be; and its own jitter"""
    k = [(a / t) for t in WRITE for a in KT]
    eta = [v * v / 2 for v in k]
    gap = [L5 / (2 * v) for v in (max(k), min(k))]
    back = [bb(1 - .5 * v * v) / v for v in (1e-2, 1e-3)]                # k = sqrt(1 - w2) and 1 - w = k2/2 agree
    looks = L5 / 2 * WRITE[0]                                            # 2b = l5 means k = l5/2
    jit = [math.sqrt(QUANTUM / (2 * t)) * (t if m != "no time" else 1) for t in WRITE]
    bits = 4 * PI / (3 * math.log(2) * QUANTUM)                         # E = 3 S/(4 pi) = 1/QUANTUM, S = N ln2
    bit = 1 / (3 * bits)                                                 # 1 - w for a throat one bit smaller, N ~ size^3
    ok = all(abs(v - 1) < 1e-4 for v in back) and looks > 1e15 and .05 < jit[0] < .1 and 3 < jit[1] < 3.6 and \
        abs(bits / 2.5e28 - 1) < .02 and bit / max(eta) > 1e18
    return ok, "k T below 1 to 60 asks 1 - w below %.1e to %.1e (short write), %.1e to %.1e (long): faces %.0e to " \
        "%.0e times closer than l5.  Two faces l5 apart have k T = %.0e or more.  The mouth's own energy jitter alone " \
        "is worth k T = %.2f to %.1f (estimate).  One bit short is 1 - w = %.1e, k T = %.0e and up; so a lasting two " \
        "is off by under %.0e of a bit" % (*eta, *gap, looks, *jit, bit, math.sqrt(2 * bit) * WRITE[0], max(eta) / bit)


def t9(m):
    """B and C between their faces; what all three weigh"""
    w = .6
    b, big = bb(w), 2.804364
    tb = [fall("B", w, e) * e ** (1 / 3) * b for e in (1e-6, 1e-9)]      # -> 2.8044: no longest time
    cold = [sp.simplify(sp.diff(SHAPES[n], X).subs(X, sp.sqrt(1 - W ** 2))) for n in "BC"]
    one = {n: [fall(n, v, 1.) for v in (.6, .9)] for n in "BC"}
    near = [fall(n, math.sqrt(1 - 1e-6), 1.) / 2e-3 for n in "BC"]
    hill = sp.simplify(SHAPES["C"].subs(X, 0) - (1 - W ** 2) ** 2 / (1 - (1 - W ** 2) + (1 - W ** 2) ** 2)) == 0
    # weight: 8 pi G rho = -G^t_t; E = the empty hole's 3 pi/(8G); mass function R2 (1 - (grad R)2)
    gtt = sp.simplify(3 * (X * sp.diff(SHAPES["B"], X) / 2 + SHAPES["B"] - 1) / (1 + Y))
    wt, face = {}, {}
    for n in "ABC":
        f = SHAPES[n]
        mu = (1 + Y) * (1 - f * X ** 2 / (1 + Y)) if m != "pull for weight" else (1 + Y) * (1 - f)
        wt[n] = sp.simplify(sp.limit(mu, X, sp.oo) - 1 - W ** 2) == 0
        face[n] = sp.simplify(mu.subs(X, sp.sqrt(1 - W ** 2))) == 1
    f = sp.Function("f")(X)
    mass = (1 + Y) * (1 - f * X ** 2 / (1 + Y))                          # slope = density: -G^t_t = 3 mu'/(2 x R2)
    slope = sp.simplify(sp.diff(mass, X) * 3 / (2 * X * (1 + Y)) + 3 * (X * sp.diff(f, X) / 2 + f - 1) / (1 + Y)) == 0
    ok = abs(tb[1] / big - 1) < .01 and cold == [0, 0] and hill and all(wt.values()) and all(face.values()) and \
        slope and all(abs(v - 1) < 1e-3 for v in near) and abs(gtt.subs({X: .8, W: .6}) + 3) < 1e-9
    return ok, "B: 2.804/(b e^(1/3)) for a slow one, no longest time; C: f >= 0 between, one can stand there, and " \
        "gets through only with e above b2/sqrt(1-b2+b4); e = 1 at w = 0.6, 0.9: B %.3f, %.3f, C %.3f, %.3f; both " \
        "2b/e near w = 1.  Pull 0.  Weight far off (1 + w2) E, E of it at the face, in A, B, C alike; all pull as E" % (
            *one["B"], *one["C"])


def einstein():
    """G^t_t and the null energy of the general shape, from the metric"""
    t, a1, a2, a3 = sp.symbols("t a1 a2 a3")
    f = sp.Function("f")(X)
    r2, co = X ** 2 + W ** 2, [t, X, a1, a2, a3]
    g = sp.diag(-f, 1 / f, r2, r2 * sp.sin(a1) ** 2, r2 * sp.sin(a1) ** 2 * sp.sin(a2) ** 2)
    h, q = g.inv(), range(5)
    c = [[[h[i, i] * (sp.diff(g[i, j], co[k]) + sp.diff(g[i, k], co[j]) - sp.diff(g[j, k], co[i])) / 2 for k in q]
          for j in q] for i in q]
    ric = [sp.simplify(sum(sp.diff(c[l][i][i], co[l]) - sp.diff(c[l][i][l], co[i]) + sum(
        c[l][l][n] * c[n][i][i] - c[l][i][n] * c[n][i][l] for n in q) for l in q)) for i in q]
    s = sum(h[i, i] * ric[i] for i in q)
    return sp.simplify(h[0, 0] * ric[0] - s / 2), sp.simplify((h[1, 1] * ric[1] - h[0, 0] * ric[0]) / f), f


def t10(m):
    """a massless field in two dimensions, dS2 = -f dt2 + dx2/f"""
    f = sp.Function("f")(X)
    tuu = (2 * f * sp.diff(f, X, 2) - sp.diff(f, X) ** 2) / (192 * sp.pi)
    trace = -sp.diff(f, X, 2) / (24 * sp.pi)                             # curvature / (24 pi)
    p = 4 * tuu / f / 2                                                  # T^x_x - T^t_t = 4 Tuu/f with Tuu = Tvv
    txx, ttt = trace / 2 + p, trace / 2 - p
    kept = sp.simplify(sp.diff(txx, X) + sp.diff(f, X) / (2 * f) * (txx - ttt)) == 0
    b = sp.symbols("b", positive=True)
    sub = {W: sp.sqrt(1 - b ** 2)}
    a = SHAPES["A"].subs(sub)
    pull2 = b ** 2 if m != "no glow" else 0
    room = sp.factor(sp.together(2 * a * sp.diff(a, X, 2) - sp.diff(a, X) ** 2 + 4 * pull2))
    even = sp.simplify(room.subs(X, -b)) == 0 and sp.simplify(sp.diff(room, X).subs(X, -b)) == 0
    s = sp.symbols("s")
    seen = sp.simplify(sp.limit(sp.simplify((room / (192 * sp.pi * -a)).subs(X, b * s)) / b ** 2, b, 0))
    face = {}
    for n in "BC":
        g = SHAPES[n].subs(sub)
        face[n] = sp.limit(sp.simplify((2 * g * sp.diff(g, X, 2) - sp.diff(g, X) ** 2) / g ** 2) * (X - b) ** 2, X, b)
    ok = kept and even and sp.simplify(seen + (1 - s ** 2) / (16 * sp.pi)) == 0 and face == {"B": 3, "C": 0}
    rows = [(3 / (48 * PI)) * math.sqrt(8 * bb(w) ** 3 * WRITE[1]) * QUANTUM for w in (.6, .96)]
    return ok, "no wave is turned into another in two dimensions (exact), so the turn stirs nothing in any of them.  " \
        "A glows at our face, k2/(48 pi) = (1 - w2)/(48 pi) a clock, and its room holds -b2 (1 - s2)/(16 pi): both to " \
        "nought.  B: no glow, a passing 3/(48 pi d2) near each face, %.0e of E for the longest write at 0.6, %.0e at " \
        "0.96; C: none of that order" % tuple(rows)


def potential(n):
    d = lambda g: SHAPES[n] * sp.diff(g, X)
    v = -2 * SHAPES[n] / (1 + Y)                                         # l = 1: l(l+1) |f| / R2
    v1 = d(v)
    v2 = d(v1)
    return sp.lambdify((X, W), [SHAPES[n], v, v1, v2, d(v2)], "numpy", cse=True)


def turned(fn, w, o, far, tol=1e-12):
    """share |beta|2 of light on our plane (l = 1) that the room turns round: psi'' + (o2 + 2|f|/R2) psi = 0"""
    def rhs(_, u):
        f, v = fn(u[0], w)[:2]
        return [f, u[2], -(o * o + v) * u[1], u[4], -(o * o + v) * u[3]]
    x, e, e1, d, d1 = solve_ivp(rhs, (0, far), [0., 1., 0., 0., 1.], method="DOP853", rtol=tol, atol=1e-15).y[:, -1]
    _, v, v1, v2, v3 = fn(x, w)
    q = math.sqrt(o * o + v)
    q1 = v1 / (2 * q)
    q2 = v2 / (2 * q) - q1 ** 2 / q
    q3 = v3 / (2 * q) - 3 * q1 * q2 / q
    k = q - q2 / (4 * q * q) + 3 * q1 ** 2 / (8 * q ** 3)
    k1 = q1 - q3 / (4 * q * q) + 5 * q1 * q2 / (4 * q ** 3) - 9 * q1 ** 3 / (8 * q ** 4)
    u = 1 / math.sqrt(2 * k)
    u1 = (1j * k - k1 / (2 * k)) * u                                     # the conjugate wave's slope at the end
    ae, ad = 1j * (u * e1 - u1 * e), 1j * (u * d1 - u1 * d)
    c = np.linalg.solve(np.array([[e, -d], [-e1, d1]]), np.array([u, (-1j * k + k1 / (2 * k)) * u]))
    return abs(c[0] * np.conj(ae) + c[1] * np.conj(ad)) ** 2


def steep(w, r, l2=2.):
    """B: exponent S(o), o = r b3, by the turning point off the real line: |beta|2 = exp(-S) 4 cos2(...)"""
    b = bb(w)
    o = r * b ** 3
    f = lambda z: (z * z - b * b) ** 3 / ((z * z + w * w) * (1 + (z * z - b * b) ** 2))
    g = lambda z: o * o - l2 * f(z) / (z * z + w * w)
    x = b * np.sqrt(1 - (r * r / l2) ** (1 / 3) * np.exp(-1j * PI / 3))
    for _ in range(40):
        h = 1e-6 * b
        x = x - g(x) * 2 * h / (g(x + h) - g(x - h)) if abs(g(x)) > 1e-14 * o * o else x
    n, wt = np.polynomial.legendre.leggauss(80)
    u = ((n + 1) / 2)[::-1]
    z = x * (1 - u ** 2)                                                 # from the middle (u = 1) to the turning point
    q = np.sqrt(g(z) + 0j)
    for i in range(1, len(q)):
        q[i] = -q[i] if (q[i] * np.conj(q[i - 1])).real < 0 else q[i]
    return 4 * abs(np.sum(wt[::-1] / 2 * q / f(z) * 2 * x * u).imag)


def t11(m):
    """light on our plane, l = 1, which does feel the spheres turn"""
    a, bq = potential("A"), potential("B")
    p = [turned(a, w, bb(w), 16 / bb(w)) / bb(w) ** (4 if m != "steeper" else 6) for w in (.99, .999, .9999)]
    rs = np.linspace(.4, 1.2, 9)
    top = []
    for w in (.85, .9):                                                  # exp(-S) is 2e-8 and 4e-12; 4 cos2 tops at 4
        got = [turned(bq, w, r * bb(w) ** 3, 12 / bb(w) ** 5) for r in rs]
        top.append(max(g / math.exp(-steep(w, r) * (1 if m != "half as steep" else .5)) for g, r in zip(got, rs)))
    w = math.sqrt(1 - 1e-6)
    low = min(steep(w, r) for r in np.linspace(.4, .8, 41)) * 1e-6
    ok = abs(p[2] / p[1] - 1) < .02 and all(3 < v < 10 for v in top) and abs(low - 5.272) < .01
    return ok, "light with a sideways part IS stirred for w < 1.  A: |beta|2 -> %.3f (1 - w2)2 at a pitch of k, so " \
        "(1 - w2)^(5/2) a clock; B: exp(-%.2f/(1 - w2)), steeper than any power (the full sums top at %.1f and %.1f " \
        "times exp(-S) at w = 0.85 and 0.9, for 4); C: none, f is never below nought.  At w = 1 none in any" % (
            p[2], low, *top)


def t12(m):
    """the turn, and where the bending sits"""
    gtt, null, f = einstein()
    ok1 = sp.simplify(null + 3 * W ** 2 / (1 + Y) ** 2) == 0 and sp.simplify(
        gtt - 3 * (X * sp.diff(f, X) / 2 + f - 1) / (1 + Y)) == 0
    tot = sp.integrate(1 / (X ** 2 + W ** 2) ** 2, (X, -sp.oo, sp.oo))
    share = []
    for w in (.6, .99, .999999):
        b = bb(w)
        part = quad(lambda x: (x * x + w * w) ** -2, -b, b)[0] / float(tot.subs(W, w))
        form = 2 / PI * (w * b + math.asin(b)) if m != "one side" else 2 / PI * math.asin(b)
        slope = 2 * b / 2                                                # dR/dx runs from -1 to 1; at the faces -+b
        share.append((abs(part / form - 1), form, slope))
    price = sp.simplify(3 * W ** 2 * tot * 2 * sp.pi ** 2 * W ** 3 / (8 * sp.pi) / (3 * sp.pi / 8) - sp.pi * W ** 2) == 0
    ok = ok1 and price and max(s[0] for s in share) < 1e-8 and abs(share[2][1] / (4 * share[2][2] / PI) - 1) < 1e-4
    return ok, "the least sphere lies between the faces for every w < 1, R from 1 to w and back.  Of the whole turn " \
        "the part b = sqrt(1 - w2) lies between: %.2f at 0.6, %.3f at 0.99.  Of the energy below nought on a ray, " \
        "-3w2/R4 in A, B and C alike (pi w2 E in all), (2/pi)(w b + asin b): %.2f, %.2f; near one 4b/pi.  At w = 1 " \
        "all of it is outside" % (
            share[0][2], share[1][2], share[0][1], share[1][1])


def t13(m):
    """a long signal, all in the room at one moment"""
    fs = {n: shape(n) for n in "ABC"}
    w = .6
    T = 1e6
    flat = {n: -fs[n](0., w) for n in "ABC"}                             # the slice x = 0: ds2 = -f dv2
    if m == "wrong sign":
        flat = {n: -v for n, v in flat.items()}
    long = math.sqrt(max(flat["A"], 0)) * T
    b = bb(w)
    eps = 1 / (b * b * T)                                                # C: 2 int dx/f is T, half of it near each face
    span = 4 * quad(lambda s: math.exp(s) / fs["C"](b - math.exp(s), w), math.log(eps), math.log(b), limit=400)[0]
    a = 1e-9                                                             # w = 1: X = a tan(a v/2), slope X' > f/2
    v = np.linspace(-T / 2, T / 2, 2001)
    x = a * np.tan(a * v / 2)
    good = np.all(a * a / 2 * (1 + (x / a) ** 2) > x * x / (1 + x * x) / 2)
    ok = flat["A"] > 0 and flat["B"] > 0 and flat["C"] < 0 and abs(long / (b / w * T) - 1) < 1e-9 and good and \
        abs(span / T - 1) < 1e-4 and np.max(np.abs(x)) < 1e-11
    return ok, "w < 1: yes, for any T.  A, B: x = 0 is one moment, and in A the README lies on it over (b/w) T = " \
        "k T/w mouth radii, at most 1 to 60 if the way out lasts.  C: a moment that hugs both faces to about 1/(b2 T)." \
        "  w = 1: there is no room; but there are moments with all of it as near the face as you like, part on each side"


CHECKS = [t1, t2, t3, t4, t5, t6, t7, t8, t9, t10, t11, t12, t13]
MUTANTS = [(t1, "R left out"), (t2, "wrong energy"), (t3, "flat neck"), (t4, "own time"), (t5, "no log"),
           (t6, "count with order"), (t7, "pull as D"), (t8, "no time"), (t9, "pull for weight"), (t10, "no glow"),
           (t11, "steeper"), (t11, "half as steep"), (t12, "one side"), (t13, "wrong sign")]


def main():
    start, bad = time.time(), 0
    for c in CHECKS:
        ok, text = c(None)
        bad += not ok
        print("%-4s%s  %s: %s" % (c.__name__.upper(), "ok  " if ok else "FAIL", c.__doc__, text))
    print("%d of %d checks pass" % (len(CHECKS) - bad, len(CHECKS)))
    if "--selftest" in sys.argv:
        caught = 0
        for c, name in MUTANTS:
            try:
                ok, _ = c(name)
                word = "NOT CAUGHT" if ok else "caught"
            except Exception as err:                                     # a crash proves nothing
                word = "CRASH, not a catch (%s)" % type(err).__name__
            caught += word == "caught"
            print("  mutant %-4s %-18s %s" % (c.__name__.upper(), name, word))
        print("%d of %d mutants caught" % (caught, len(MUTANTS)))
        bad += len(MUTANTS) - caught
    print("%.0f s" % (time.time() - start))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
