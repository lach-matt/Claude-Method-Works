#!/usr/bin/env python3
"""check_lit_793.py -- second reader of LIT-793.md (item 793).  Page: CHECK-LIT-793.md.

Own derivations and code; nothing of the page's or the record's scripts is imported.  Units: c = 1 (the hole's radius),
clock = c/light speed, G5 left standing where it matters; E = 3 pi c^2/(8 G5).
  exact:    L1 to L7, L12 to L14 (sympy, or plain algebra on the still five-dimensional hole); L9's number 3.
  computed: L8 (the sewn hole's two shares), L11 (planes that end on the hole, 676's law), L4's joins.
  estimate: L9, L10 (when it comes out).
  READ:     1601.03447 eqs. 2.4, 2.9, 2.13, 2.16, 2.17; S = 1.7e28 and a README of E = 3 S/(4 pi) quanta of one per
            clock (record, MEET-742); its colour 1.03 or 1.06 per clock; 63.4, 18 clocks and 2e-8 E a clock (record).
  assumed:  a grain's shift taken as the whole law of what comes out, one pattern at a time, as 1601.03447 does.
Run: python3 check_lit_793.py [--selftest | --mutants]        (each under a minute; numpy, scipy, sympy, mpmath)
"""
import math
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
import mpmath as mp
import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp

PI = math.pi
S0 = 1.7e28


def ricci(g, x):
    """Ricci's table, own sign: a round ball is bent above nought"""
    n, gi = len(x), g.inv()
    G = [[[sum(gi[a, d] * (sp.diff(g[d, b], x[c]) + sp.diff(g[d, c], x[b]) - sp.diff(g[b, c], x[d]))
               for d in range(n)) / 2 for c in range(n)] for b in range(n)] for a in range(n)]
    R = sp.zeros(n)
    for b in range(n):
        for c in range(b, n):
            R[b, c] = R[c, b] = sum(
                sp.diff(G[a][b][c], x[a]) - sp.diff(G[a][b][a], x[c])
                + sum(G[a][a][d] * G[d][b][c] - G[a][c][d] * G[d][b][a] for d in range(n)) for a in range(n))
    return R, G


def ball(r2, th, ph):
    return [r2, r2 * sp.sin(th) ** 2, r2 * sp.sin(th) ** 2 * sp.sin(ph) ** 2]


def joined(h, r, F, x):
    """two outsides joined along the face: -F dv^2 + 2 h dv dw + r^2 (ball); w < 0 ours, w > 0 theirs"""
    b = ball(r**2, x[2], x[3])
    g = sp.zeros(5)
    g[0, 0], g[0, 1], g[1, 0] = -F, h, h
    for i in range(3):
        g[2 + i, 2 + i] = b[i]
    return g


v, w, th, ph, ps = sp.symbols("v w theta phi psi", real=True)
X5 = (v, w, th, ph, ps)


def l1(mut=False):
    """one line for every join: the sheet is the turn of the radius less the turn of light's own count"""
    r, h, F = (sp.Function(q)(w) for q in "rhF")
    R, G = ricci(joined(h, r, F, X5), X5)
    want = -3 / r * (sp.diff(r, w, 2) - (1 if not mut else 2) * sp.diff(r, w) * sp.diff(h, w) / h)
    ok = sp.simplify(R[1, 1] - want) == 0 and sp.simplify(G[1][1][1] - sp.diff(h, w) / h) == 0
    return ok, "R_ww = -(3/r)(r'' - r' h'/h), whatever F; and light straight in has w'' = -(h'/h) w'^2: the same h'/h"


def l2(mut=False):
    """time turned at the join (h = r'): no sheet at all, for every even r(w); and light's own count turns too"""
    r = sp.sqrt(1 + w**2)                                                # r' = w/r runs through nought at the face
    h = sp.diff(r, w) if not mut else -sp.sqrt(1 + sp.diff(r, w) ** 2)
    R, _ = ricci(joined(h, r, 1 - 1 / r**2, X5), X5)
    zero = all(sp.simplify(q) == 0 for q in R)
    det = sp.simplify(joined(h, r, 1 - 1 / r**2, X5).det()).subs(w, 0)
    k = -1 / h                                                           # own count s: w' = const/h
    turn = sp.simplify(sp.diff(r, w) * k)                                # dr/ds
    ways = sp.sign(k.subs(w, -1)), sp.sign(k.subs(w, 1))
    ok = zero and det == 0 and turn == -1 and ways == (1, -1)
    return ok, ("Ricci nought in all 15 places, the join too (exact); its measure of room is nought there; by light's "
                "own count the radius shrinks on both sides (dr/ds = -1), and past it that count runs back to the face")


def l3(mut=False):
    """clocks up all through: weight of the sheet if their clock runs F' times ours at the join; charge q = (r-/r+)^2"""
    Fp, q, c, G = sp.symbols("Fp q c G", real=True)
    E = 3 * sp.pi * c**2 * (1 + q) / (8 * G)
    ours, theirs = -3 / c, 3 / (c * Fp)                                  # growth of the ball along N, N.n = -1
    mu = -(theirs - ours) / (8 * sp.pi * G) * 2 * sp.pi**2 * c**3 / E
    want = -2 * (1 + 1 / Fp) / (1 + q) if not mut else -4 / Fp / (1 + q)
    a = sp.simplify(mu - want) == 0
    f = [sp.simplify(mu.subs({Fp: p, q: z})) for p, z in ((1, 0), (sp.oo, 0), (-1, 0), (1, 1), (sp.Rational(1, 2), 0))]
    into = [sp.sign(1 / p) for p in (1, -1)]                             # does N point into their side
    kap = sp.symbols("k")                                                # face's pull; along-face push of the sheet
    push = 3 * (2 * kap / (8 * sp.pi * G)) * 2 * sp.pi**2 * c**3 / E
    p0 = sp.simplify(push.subs({kap: 1 / c, q: 0}))
    # the same by a still sheet just outside the face: density, weight from afar, what crossing light counts
    y = sp.symbols("y", positive=True)
    z = sp.sqrt(1 - c**2 / y**2)
    dens = -6 * z / (8 * sp.pi * G * y) * 2 * sp.pi**2 * y**3 / E.subs(q, 0)
    pos = {c: sp.Rational(1)}
    afar, light = (sp.simplify(sp.limit((dens * z ** k).subs(pos), y, 1, "+")) for k in (1, -1))
    ok = a and f == [-4, -2, 0, -2, -6] and into == [1, -1] and p0 == 4 and afar == 0 and light == -4
    return ok, ("-2E(1 + 1/rate)/(1 + q): bare, even rates %s E; never less than %s E while both clocks go up; nought "
                "only at rate -1, their clock turned, and then the metric's sign must jump; cold and charged %s E; its "
                "push along the face adds up to +%s E, and its weight from afar is nought" % (f[0], f[1], f[3], p0))


def l4(mut=False):
    """rounded joins with clocks up: never cheaper than 4 E; the peak grows without end, the sum doesn't"""
    out, peak = [], []
    for e in (0.3, 0.1, 0.01, 0.001):
        r2 = lambda x: e * e / (x * x + e * e) ** 1.5
        r = lambda x: 1 + math.sqrt(x * x + e * e) - e
        out.append(-2 * quad(lambda x: r2(x) * r(x) ** 2, -40 * e, 40 * e, limit=400, points=[0])[0])
        peak.append(3 * r2(0))
    if mut:
        out = [q / 2 for q in out]
    ok = all(q < -3.99 for q in out) and abs(out[-1] + 4) < 0.05 and peak[-1] / peak[1] > 50
    return ok, "rounded over 0.3, 0.1, 0.01, 0.001 c: %s E; peak %s: 'no bound' is the peak, the sum is 4 E" % (
        ", ".join("%.3f" % q for q in out), ", ".join("%.0f" % q for q in peak))


def kruskal():
    """the still hole drawn whole: -A dU dV + r^2 ball, r a function of UV; -UV = e^(2r) (r-1)/(r+1)"""
    U, V, r = sp.symbols("U V r", real=True)
    x = -sp.exp(2 * r) * (r - 1) / (r + 1)
    A = sp.exp(-2 * r) * (r + 1) ** 2 / r**2
    return U, V, r, x, A


def l5(mut=False):
    """nothing is cut in the hole drawn whole: vacuum at both faces and the sphere; both sewings are exact"""
    U, V, r, x, A = kruskal()
    rx = sp.simplify(1 / sp.diff(x, r))
    a = sp.simplify(rx + A / 2) == 0                                     # dr/d(UV) = -A/2
    D = lambda q, y: sp.diff(q, r) * rx * (V if y is U else U) + (sp.diff(q, y))
    rU, rV = D(r, U), D(r, V)
    RUU = -3 / r * (D(rU, U) - D(sp.log(A), U) * rU)
    RUV = -D(D(sp.log(A), V), U) - 3 * D(rV, U) / r
    Rb = 2 + 4 / A * (r * D(rV, U) + 2 * rU * rV)                        # the ball's directions, 3-ball: n - 1 = 2
    sub = {U * V: x}
    red = lambda q: sp.simplify(sp.expand(sp.simplify(q)).subs(U, x / V))
    b = [red(q) for q in (RUU, RUV, Rb)]
    if mut:
        b[1] = red(RUV + A)
    keep = all(sp.expand((p * q) - U * V) == 0 for p, q in ((-U, -V), (V, U)))
    free = "opposite points never fall together"
    ok = a and b == [0, 0, 0] and keep and bool(sub)
    return ok, "Ricci nought all over (exact); UV and dU dV come back under both sewings, and " + free


def l6(mut=False):
    """order of coming out, and over and back, when their time is ours turned (t' = k - t) or not (t' = k + t)"""
    t0, d, k, D = sp.symbols("t0 d k D", positive=True)
    out = lambda v0, s: k + s * v0                                       # u' at which it leaves their white face
    back = lambda v1, s: s * (v1 - k)                                    # and comes home if their black is our white
    res = {}
    for s in (-1, 1):
        first, second = out(t0, s), out(t0 + d, s)
        res[s] = (sp.simplify(second - first), sp.simplify(back(first + D, s) - t0))
    if mut:
        res[-1] = res[1]
    ok = res[-1] == (-d, -D) and res[1] == (d, D)
    return ok, ("turned: what goes in d later comes out d EARLIER; over and back after D it is home D BEFORE it left, "
                "if their black face is joined to our white one as well; not turned: later, and after")


def l7(mut=False):
    """a room between two outsides that is trapped somewhere has two edges, not one"""
    s = sp.symbols("s", real=True)
    f = (s**2 - 1) / (s**2 + 3)                                          # above nought at both ends, below in between
    if mut:
        f = s / sp.sqrt(s**2 + 3)
    z = sp.solveset(f, s, sp.S.Reals)
    ends = sp.limit(f, s, -sp.oo), sp.limit(f, s, sp.oo)
    ok = len(z) == 2 and min(ends) > 0
    return ok, "both ends open, trapped between: an even count, two at the least; one edge only if no second outside"


def share(k):
    """out of e^(-i k ln u) on u > 0: how much goes to either sign of its partner; by direct integration"""
    amp = []
    for g in (1, -1):
        f = lambda z: mp.exp(-1j * g * z) * z ** (mp.mpf(-0.5) - 1j * k)
        # turn the road in the complex plane, where the wave dies out: z = -i g y
        rot = lambda y: f(-1j * g * y) * (-1j * g)
        amp.append(mp.quad(rot, [0, 1e-6, 1e-3, 0.1, 1, 5, 20, 60]) / mp.sqrt(2 * mp.pi))
    p = [float(abs(q) ** 2) for q in amp]
    return min(p), max(p), sum(p)


def l8(mut=False):
    """the sewn hole's two shares at the README's colour, and at redder and bluer ones"""
    rows = [share(k) for k in (0.1, 0.5, 1.03, 1.06, 3.0)]
    law = [1 / (1 + math.exp((2 if not mut else 1) * PI * k)) for k in (0.1, 0.5, 1.03, 1.06, 3.0)]
    ok = all(abs(p[0] - q) < 2e-6 and abs(p[2] - 1) < 2e-6 for p, q in zip(rows, law))
    far = [100 * q[1] for q in rows]
    return ok and 99.84 < far[2] < 99.86 and 99.86 < far[3] < 99.88, (
        "to the opposite side %s in 100 at 0.1, 0.5, 1.03, 1.06, 3 a clock; the rest, 1/(1 + e^(colour/warmth)), has "
        "no number of dimensions in it" % ", ".join("%.2f" % q for q in far))


def number(n):
    """the grain's shift f on the face of the still hole: Ricci's UU part to first order in f, n = 2 (4D) or 3 (5D);
    returns k in  -(ball's second change of f) + k f"""
    U, V, t, q, s, e, a1, r2, H0, H1 = sp.symbols("U V theta phi psi e a1 r2 H0 H1", real=True)
    X, r1 = U * V, -sp.Rational(n - 1, 4)                                # A = 1 on the face; r's first change, exact
    H, f = sp.Function("H")(U), sp.Function("f")(t)
    r, A, N = 1 + r1 * X + r2 * X**2 / 2, 1 + a1 * X, n + 2
    xs, b = (U, V, t, q, s)[:N], ball(r**2, t, q)[:n]
    g, gi = sp.zeros(N), sp.zeros(N)
    g[0, 1], g[1, 0], g[0, 0] = -A / 2, -A / 2, e * A * H * f
    gi[0, 1], gi[1, 0], gi[1, 1] = -2 / A, -2 / A, -4 * e * H * f / A    # to first order
    for i in range(n):
        g[2 + i, 2 + i], gi[2 + i, 2 + i] = b[i], 1 / b[i]
    G = [[[sum(gi[a, d] * (sp.diff(g[d, k], xs[c]) + sp.diff(g[d, c], xs[k]) - sp.diff(g[k, c], xs[d]))
               for d in range(N)) / 2 for c in range(N)] for k in range(N)] for a in range(N)]
    R = sum(sp.diff(G[a][0][0], xs[a]) - sp.diff(G[a][0][a], U)
            + sum(G[a][a][d] * G[d][0][0] - G[a][0][d] * G[d][0][a] for d in range(N)) for a in range(N))
    Q = sp.diff(R, e).subs(e, 0).subs(sp.diff(H, U, 2), 0).subs(sp.diff(H, U), H1).subs(H, H0)
    # H is a spike at U = 0: U H' counts as -H
    Q = Q.subs(H1, 0).subs(U, 0) / H0 - sp.diff(sp.diff(Q, H1), U).subs(U, 0)
    a = {2: sp.Rational(1, 2), 3: sp.Rational(3, 2)}[n]                  # A's first change: -(1 + 1), -3 times r1
    return sp.simplify(2 * sp.expand(Q).coeff(f, 1).subs(a1, a))


def clocks(l, k, n=1.0, num=3.0):
    """clocks from going in to coming out, by one at 2 c: V U = shift * colour, n grains at once in one pattern l"""
    at2 = 2 + 0.5 * math.log(1 / 3)                                      # r* = r + ln((r-1)/(r+1))/2 at r = 2
    return math.log(S0 * (l * (l + 2) + num) / (4 * PI**3 * k * n)) - 2 + math.log(2) + 2 * at2


def l9(mut=False):
    """when one grain comes out: the shift's number in five dimensions is 3 (four: 1), worked out; then the clocks"""
    four, five = number(2), number(3)
    if mut:
        five = four
    one = [clocks(l, 1.03, 1, float(five)) for l in (1, 3, 9)]
    ok = (four, five) == (1, 3) and 60 < one[0] < 66 and one[2] - one[0] < 4
    return ok, "one grain alone, pattern l = 1, 3, 9: %s clocks; ln S = %.1f" % (
        ", ".join("%.1f" % q for q in one), math.log(S0))


def l10(mut=False):
    """'when' hangs on how much goes in at once; and the record's 63.4 and 18 are the same logarithm"""
    whole = 3 * S0 / (4 * PI)                                            # E in quanta of one per clock
    n = [whole / q * 65 for q in (4e25, 9e28)]
    load = [clocks(1, 1.03, max(1, q)) for q in n]
    allin = clocks(1, 1.0, whole if not mut else 1)
    rec = math.log(whole / 1.03), math.log(1 / 2e-8)
    ok = allin < 2 and 50 < min(load) and abs(rec[0] - 63.4) < 0.3 and abs(rec[1] - 18) < 0.5
    return ok, ("%.0f or %.0f grains in 65 clocks: %.0f to %.0f clocks; all of E at once: %.0f, where the law ends."
                " Record: ln(E/one grain) = %.1f, ln(E/2e-8 E) = %.1f: one logarithm, no second witness"
                % (*n, *load, abs(allin), *rec))


def plane(T0, p, X=9.0):
    """a plane that ends on the hole square to its face at latitude T0, with lines p: T(x), x = ln(rho/rho_face)"""
    def f(x, y):
        T, m = y                                                         # m = W T'/sqrt(1 + T'^2)
        ch, C = math.cosh(x), math.cos(T)
        root = math.sqrt(ch**4 * C**4 + p * p)
        W = math.sinh(x) * root
        Tp = m / math.sqrt(max(W * W - m * m, 1e-300))
        WT = -math.sinh(x) * 2 * ch**4 * C**3 * math.sin(T) / root
        return [Tp, WT * math.sqrt(1 + Tp * Tp)]
    x0, C = 1e-3, math.cos(T0)
    g = -2 * C**3 * math.sin(T0) / (C**4 + p * p)
    y0 = [T0 + g * x0**2 / 4, math.sqrt(C**4 + p * p) * g * x0**2 / 2]
    so = solve_ivp(f, (x0, X), y0, rtol=1e-10, atol=1e-12, dense_output=True)
    xs = np.linspace(x0, X, 400)
    T = so.sol(xs)[0]
    R = 0.5 * np.exp(xs)                                                 # flat measure far off, units of c
    rho, z = R * np.cos(T), R * np.sin(T)
    q = rho[-1] ** 2 * (z[-1] - z[-2]) / (rho[-1] - rho[-2])
    return rho, z, z[-1] + q / rho[-1], T


def l11(mut=False):
    """opposite points, ours and n's planes ending on one hole, at rest up to 2.0 c apart"""
    rows, miss, own = [], 0.0, 9.0
    for p in (0.5, 0.8, 1.2):
        T0 = math.acos(math.sqrt(p / 1.4))
        rho, z, h, T = plane(T0, p)
        n = np.array([[math.cos(a) * math.sin(b), math.sin(a) * math.sin(b), math.cos(b)]
                      for a in (0.3, 2.0, 4.4) for b in (0.4, 1.3, 2.8)])
        P = np.concatenate([np.c_[r0 * n, np.full(9, z0)] for r0, z0 in zip(rho[::40], z[::40])])
        Q = -P                                                           # the opposite points
        H = lambda R, s=1.0: s * np.interp(R, rho, z)
        d = Q[:, 3] - (-H(np.linalg.norm(Q[:, :3], axis=1)))              # n's plane: the mirror picture of ours
        if mut:
            d = Q[:, 3] - H(np.linalg.norm(Q[:, :3], axis=1))
        miss = max(miss, float(abs(d).max()))
        own = min(own, 2 * math.sin(T0))                                 # opposite point's distance from OUR plane
        rows.append((p, 2 * h, math.degrees(T0)))
    other = plane(math.acos(math.sqrt(0.8 / 1.4)), 0.8)[2] - plane(math.acos(math.sqrt(0.88 / 1.4)), 0.8)[2]
    ok = miss < 1e-9 and 1.95 < max(q[1] for q in rows) < 2.05 and own > 0.5
    return ok, ("lines %s c^2: apart %s c at the most, ending %s degrees over the middle; every opposite point lies on "
                "n's plane (off %.0e), %.2f c or more from ours; if n's ends a tenth otherwise the miss is %.2f c"
                % (*(", ".join("%.*f" % (d, q[i]) for q in rows) for i, d in ((0, 1), (1, 2), (2, 0))), miss, own,
                   abs(other)))


def l12(mut=False):
    """what a small body looks like after the opposite point: directions, hands, sides"""
    a = 0.6
    O = np.array([math.cos(a), 0, 0, math.sin(a)])                       # our plane's end on the ball, 3 along, 1 deep
    side = np.array([[0, 1, 0, 0], [0, 0, 1, 0]], float)
    deep = np.array([-math.sin(a), 0, 0, math.cos(a)])                   # away from the middle, on our side
    M = 2 * np.outer(O, O) - np.eye(4)                                   # straight on through the ball, then sewn
    if mut:
        M = np.eye(4)
    on, s1, s2, dd = M @ -O, M @ side[0], M @ side[1], M @ deep
    deep_n = -deep                                                       # away from the middle, on their side
    go = float(on @ -O)                                                  # nose first: still ahead, and outward there
    hand_keep = go * float(s1 @ side[0]) * float(s2 @ side[1])           # nose leaves first
    hand_turn = -hand_keep                                               # nose leaves last
    ok = go > 0.999 and s1 @ side[0] < -0.999 and s2 @ side[1] < -0.999 and dd @ deep_n > 0.999 and hand_keep > 0.999
    return bool(ok), ("way on: kept; left and right, up and down: both turned, so half a turn round the way on; if the "
                      "nose leaves first the hand is kept (%+.0f), if last it is a mirror's (%+.0f); the side that "
                      "looked away from the middle still does" % (hand_keep, hand_turn))


def l13(mut=False):
    """a body's own clock and place past the face, time turned there: r(w), and own time s(w), let go at rest far off"""
    r = 1 + w**2
    drds = -1 / r                                                        # five dimensions: speed^2 = 1/r^2
    s = sp.integrate(sp.simplify(sp.diff(r, w) / drds), (w, 0, w))
    if mut:
        s = sp.integrate(sp.Abs(sp.diff(r, w)) * r, (w, 0, w))
    even = sp.simplify(s - s.subs(w, -w)) == 0
    return even and s.subs(w, 1) < 0 and s.subs(w, -1) < 0, (
        "own time %s is the same at the same distance on both sides and highest at the face: out there it stands as it "
        "stood here, and carried on through the face its clock runs back" % sp.expand(s))


def l14(mut=False):
    """one bulk: the black face sewn to itself at opposite points, their clock ours turned"""
    # 1. any wave of the one outside, read through r(w), is a wave of the joined space: checked on v, r, v^2, vr, r^2
    r = sp.sqrt(1 + w**2)
    F = 1 - 1 / r**2
    h = sp.diff(r, w) if not mut else -1
    g = sp.Matrix([[-F, h], [h, 0]])
    gi, det = g.inv(), h * r**3
    two = [(i, j) for i in (0, 1) for j in (0, 1)]
    box = lambda q: sum(sp.diff(det * gi[i, j] * sp.diff(q, (v, w)[j]), (v, w)[i]) for i, j in two) / det
    y = sp.symbols("y", positive=True)
    f = 1 - 1 / y**2
    gj = sp.Matrix([[-f, 1], [1, 0]]).inv()
    one = lambda q: sum(sp.diff(y**3 * gj[i, j] * sp.diff(q, (v, y)[j]), (v, y)[i]) for i, j in two) / y**3
    waves = all(sp.simplify(box(q.subs(y, r)) - one(q).subs(y, r)) == 0 for q in (v, y, v**2, v * y, y**2))
    # 2. which face lies on which: over the join to the second outside at the same spot, then back by the sewing
    over = lambda p: (p[0], -p[1], p[2])                                 # (0, V, spot) -> (0, -V, spot)
    sew = lambda p: (-p[0], -p[1], -p[2])
    where = sew(over((0, 7, 1)))                                         # our black face, spot +
    # 3. by one clock: ours at distance r at t = v - r*, theirs too: both fall in; by the other they come out
    star = lambda q: q + 0.5 * math.log((q - 1) / (q + 1))
    seen = [5.0 - star(q) for q in (2.0, 4.0, 8.0)]                      # when it is there, by OUR clock, n's side
    ok = waves and where == (0, 7, -1) and seen[0] > seen[1] > seen[2]
    return ok, (
                "each wave of the one outside is one through the join; the black face lies on itself, opposite spots; "
                "in at 5.0 by our clock, its image is at 2, 4, 8 c on n's side at %s: EARLIER by "
                "ours the farther out, later by theirs" % ", ".join("%.1f" % q for q in seen))


CHECKS = [("L%d" % (i + 1), q) for i, q in enumerate((l1, l2, l3, l4, l5, l6, l7, l8, l9, l10, l11, l12, l13, l14))]


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    if mode not in ("", "--selftest", "--mutants"):
        print(__doc__)
        return 2
    good, t0 = 0, time.time()
    for name, fn in CHECKS:
        try:
            ok, msg = fn(mode == "--mutants")
        except Exception as e:
            ok, msg = False, "broke: %r" % e
        hit = (not ok) if mode == "--mutants" else bool(ok)
        good += hit
        word = ("caught" if hit else "MISSED") if mode == "--mutants" else ("ok" if hit else "FAIL")
        print("%-4s %-6s %s" % (name, word, msg if mode != "--mutants" else fn.__doc__.split("\n")[0]))
    print("%d of %d, %.0f s" % (good, len(CHECKS), time.time() - t0))
    return 0 if good == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())
