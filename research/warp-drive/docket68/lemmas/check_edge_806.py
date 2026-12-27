#!/usr/bin/env python3
"""CHECK-EDGE-806: second reader's sums on EDGE-806 (item 806).  Page: CHECK-EDGE-806.md.
Own code, own roads; numpy, scipy, sympy only.  Nothing of the page's script or of the record is imported.

exact:    K1 the neck's sheet with its lines, K3 gravity's tie of two lights (first order, Maxwell's stress), K4 its
          ceiling, K5 the time a swap takes, K6 one track and N bits, K9 the bill for a turn at any width, K10 the deep
          edge's two halves, K11 dark energy alone, K12 two doors, K13 dust without its own pull
estimate: K2 a plane with thickness, K7 the README in one-track streets, K8 many tracks in one lined box
READ:     r_h, l, L_H, N, the writes, the plane's thickness (MEET-742), 0.006 (CHECK-776), 140 E (RETURN-776),
          gap 3.8 a, colour 1.03 / a, 4 N clocks (CHECK-769, K8; found again here)
recalled: the most bits of one light mode, (1+n)ln(1+n) - n ln n; a cone's missing angle = 8 pi G5 x weight
assumed:  thin sheets but for K2; the strip between the planes isn't bent; lines weak (K3, K4)
Units: a = r_h = 1, c = hbar = 1, E = 3 pi a^2 / (8 G5).  484: no sum goes past an edge where the start no longer rules.
Run: --selftest, --mutants, or nothing (both).
"""
import math
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
import sympy as sp
from scipy.integrate import quad
from scipy.optimize import brentq, minimize_scalar

PI = math.pi
RH, ELL = (8.5e-18, 2.15e-16), (0.667e-9, 10.607e-6)
L_H, N = 1.66e26, 2.5e28
S = N * math.log(2)
WRITES = (3.7e25, 2.2e28, 9.3e28)
GAP, COL = 3.8, 1.03
X = [l / a for a, l in zip(RH, ELL)]                                         # l in a
G5 = 2 * PI**2 / (4 * S)                                                     # N bits on a hole of radius 1
E = 3 * PI / (8 * G5)                                                        # in hbar c / a
C5 = 8 / (3 * PI)                                                            # 1/G5 in E


def two(v, f="%.2g"):
    return ", ".join(f % x for x in v)


def near(x, y, e=1e-9):
    return abs(x - y) <= e * max(abs(y), 1e-300)


# ---- K1: our sheet as a neck, lines on it (676's law): least s x sqrt(1+z'^2) sqrt(r^4 + b^2)
def neck(b, big):
    """(straight across, along the sheet), both from big x a on ours to big x a on theirs"""
    up = math.sqrt(big - 1)
    q = lambda s: (1 + s * s) ** 4
    z = quad(lambda s: 2 * s * math.sqrt((1 + b * b) / (q(s) - 1)), 0, up, limit=400)[0]
    w = quad(lambda s: 2 * s * math.sqrt((q(s) + b * b) / (q(s) - 1)), 0, up, limit=400)[0]
    return 2 * z, 2 * w


def k1(bad=False):
    r, b = sp.symbols("r b", positive=True)
    slope = sp.sqrt((1 + b**2) / (r**4 - (0 if bad else 1)))                 # z'(r)
    kept = sp.sqrt(r**4 + b**2) * slope / sp.sqrt(1 + slope**2)              # what a least sheet keeps along r
    ok = sp.simplify(kept**2 - (1 + b**2)) == 0
    bare, one, top = neck(0, 3), neck(1, 3), neck(1.4, 3)
    far = [2.622057554 * math.sqrt(1 + q * q) for q in (0, 1, 1.4)]
    ok &= near(far[1], 3.708, 1e-3) and near(bare[0], 1.95456, 1e-4) and near(bare[1], 4.7895, 1e-4)
    ok &= near(neck(1, 200)[1] - 398, 1.334, 1e-3)                           # the record: 1.3 to 1.8 longer
    return ok, ("bare, 3 a out to 3 a out: %.2f a across (%.2f only far away), %.2f a along; with lines b = 1 to 1.4:"
                " %.2f to %.2f across, %.2f to %.2f along"
                % (bare[0], far[0], bare[1], one[0], top[0], one[1], top[1]))


# ---- K2: a plane with thickness t through the sharpest bend
def k2(bad=False):
    t = (1e-19, 1e-19)                                                       # MEET-742: 3e-23 (4e-21) to 1e-19 m
    bend = 2.0 if not bad else 200.0                                         # 1/radius of the bare waist, in 1/a
    ratio = [bend * x / a for x, a in zip(t, RH)]
    turned = [PI * x / a for x, a in zip(t, RH)]                             # it turns half a circle in all
    stir = [q * q for q in ratio]
    ok = max(ratio) < 0.03 and near(ratio[0], 0.02353, 1e-3)
    return ok, ("thickness x bend at the waist %s; inner and outer way differ by %s a at the most; share stirred "
                "across the plane under %s" % (two(ratio), two(turned), two(stir)))


# ---- K3: gravity's tie between light here and light there, from the stress of field x light
def stress(b0, e, b):
    """ten parts of the field-times-light stress, Heaviside units, metric (-,+,+,+)"""
    t = np.zeros((4, 4))
    t[0, 0] = b0 @ b
    fl = np.cross(e, b0)
    t[0, 1:] = t[1:, 0] = -fl
    t[1:, 1:] = -(np.outer(b0, b) + np.outer(b, b0)) + np.eye(3) * (b0 @ b)
    return t


def draw(t, trace=3.0):
    eta = np.diag([-1.0, 1, 1, 1])
    return np.einsum("ab,ac,bd,cd", t, eta, eta, t) - np.trace(eta @ t) ** 2 / trace


def k3(bad=False):
    b0, ok = np.array([0, 1.0, 0]), True
    for ang in (90, 60, 20, 0):                                              # way of the light against the lines
        c, s = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        k, p, q = np.array([s, c, 0]), np.array([0, 0, 1.0]), np.array([-c, s, 0])
        for e, b in ((p, np.cross(k, p)), (q, np.cross(k, q))):
            t = stress(b0, e, b)
            if bad:
                t[0, 1:] = t[1:, 0] = 0
            ok &= abs(draw(t) - 2 * s * s) < 1e-12
    # g = 8 pi G5 rho colour e^(-gamma D)/gamma; rho = push b^2/2, push = 3/(8 pi G5 l), gamma = b colour
    b, l, w = 0.01, 1e6, COL
    g = 8 * PI * G5 * (3 / (8 * PI * G5 * l) * b * b / 2) * w / (b * w)
    length = PI / 2 / g
    ok &= near(length, PI * l / (3 * b))
    return ok, ("the tie goes as sin^2 of the angle to the lines, both swings alike; a whole passage takes "
                "%.3f l/b (the record: 1.05)" % (length * b / l))


# ---- K4: the ceiling on that tie.  g = 16 pi G5 w <psi|K|psi>, psi = sqrt(lines) x light, K = e^(-gR)/(4 pi R), R >= D
def k4(bad=False):
    rng = np.random.default_rng(4)
    x = np.linspace(-12, 12, 25)
    xx, yy = [q.ravel() for q in np.meshgrid(x, x)]
    da = (x[1] - x[0]) ** 2
    r = np.sqrt((xx[:, None] - xx) ** 2 + (yy[:, None] - yy) ** 2 + (0.3 if bad else GAP) ** 2)
    best = 0.0
    for gam in (0.02, 0.15, 0.3):
        ker = np.exp(-gam * r) / (4 * PI * r)
        for wide in (0.6, 1.5, 4, 8):
            for _ in range(6):
                rho = np.exp(-(xx**2 + (yy * rng.uniform(0.3, 3)) ** 2) / wide**2) * rng.uniform(0, 1, xx.size)
                f = np.exp(-(xx**2 + yy**2) / rng.uniform(0.5, 8) ** 2) * (1 + rng.uniform(-1, 1, xx.size))
                f /= math.sqrt((f * f).sum() * da)
                psi = np.sqrt(rho) * f
                best = max(best, (psi @ ker @ psi) * da * da / (rho.sum() * da) * 4 * PI * GAP)
    # so g <= 4 G5 w W'/D for lines of weight W' a length on each sheet; street = 2 W' x pi/(2 g)
    floor = PI * GAP / (4 * COL) * C5
    ok = best < 1 and best > 0.3 and near(floor, 2 / 3 * GAP / COL)
    return ok, ("72 shapes of lines and light: the tie is at most %.2f of 4 G5 colour x (lines a length)/gap; so one "
                "street of one track has %.2f E of lines or more, (2/3) gap/colour" % (best, floor))


# ---- K5: how fast can anything be handed over by a tie of strength g
def k5(bad=False):
    rng = np.random.default_rng(5)
    ok = True
    for _ in range(300):
        g, d = rng.uniform(0.1, 3), rng.normal()
        h = np.array([[d, g], [g, -d]])
        t = rng.uniform(0, 1) * PI / 2 / g
        e, u = np.linalg.eigh(h)
        over = abs((u @ (np.exp(-1j * e * t) * u[0]))[1]) ** 2
        ok &= over <= math.sin(g * t * (0.5 if bad else 1)) ** 2 + 1e-12     # most for like paces, d = 0
    share = [PI / (2 * COL * t) for t in (WRITES[0], WRITES[2])]
    return bool(ok), "never sooner than pi hbar/2g; by time alone a tie of %s of E would do for a write" % two(share)


# ---- K6: one track, E and N bits
def k6(bad=False):
    # one track, all colours: power pi T^2/12, order flow pi T/6 (a warm stream is the best); E and S fixed
    temp = 2 * E / S
    clocks = S / (PI * temp / (6 if not bad else 3))
    ok = near(clocks, 4 * S) and near(E, 3 * S / (4 * PI))
    lanes = [max(1.0, clocks / t) for t in WRITES]
    return ok, ("E = %.2g quanta x a; one track needs %.2g clocks = 4 N for all N bits; streets side by side for a "
                "write: %s; at 140 E each %s E" % (E, clocks, two(lanes), two([140 * q for q in lanes])))


# ---- K7: the README in one-track streets, best colour
def modes(w):
    """fewest light modes of colour w that hold N bits with just E"""
    f = lambda n: ((1 + n) * math.log(1 + n) - n * math.log(n)) / n - S * w / E
    n = brentq(f, 1e-13, 1e4)
    return E / w / n, n


def best_colour(p):
    r = minimize_scalar(lambda u: math.log(modes(math.exp(u))[0]) - p * u, bounds=(-3, 1.4), method="bounded")
    return math.exp(r.x), math.exp(r.fun)


def k7(bad=False):
    w, m = best_colour(1 if bad else 2)
    n = modes(w)[1]
    ok = abs(math.log(1 + n) - 0.5 * n * math.log(1 + 1 / n)) < 1e-4         # the condition worked by hand
    need = [4 * PI / 3 * GAP * m / t for t in WRITES]
    gaps = [t / (4 * PI / 3 * m) for t in WRITES]
    ok &= need[2] > 1
    return ok, ("best colour %.2f/a, %.1e modes; lines alone %s E in the three writes at the neck's gap; under E only "
                "if the planes lie within %s a" % (w, modes(w)[0], two(need), two(gaps)))


# ---- K8: many tracks in the same lines (a lined box with mirror walls); light slowed at least by the known charges
def k8(bad=False):
    slow = math.sqrt(0.006 if not bad else 6e-6)                             # depth rate over colour
    out = []
    for t in WRITES:
        f = lambda u: math.log(3 * PI * slow * math.exp(slow * math.exp(u) * GAP) * modes(math.exp(u))[0] / t) - 3 * u
        out.append(math.exp(minimize_scalar(f, bounds=(-3, 1.4), method="bounded").fun))
    ok = 0.5 < out[2] < 2 and out[1] > 1
    return ok, "lines alone, best colour: %s E; as much again for what holds them; the mirrors not counted" % two(out)


# ---- K9: the bill for turning light, at any width
def k9(bad=False):
    x, z, l, r0, e = sp.symbols("x z l r_0 e", positive=True)
    # round: ds^2 = -dt^2 + dx^2 + R(x)^2 (three-sphere): bend along light is -3 R''/R; size 2 pi^2 R^3
    big = r0 + sp.sqrt(x**2 + e**2) - e
    total = sp.integrate(sp.diff(big, x, 2), (x, -sp.oo, sp.oo))             # slope -1 to +1
    ok = sp.simplify(total - 2) == 0
    round_bill = lambda w: 3 * 2 * w * w * 2 * PI**2 / (8 * PI) * C5         # in E, R'' packed at R = w
    # flat: ds^2 = dz^2 + e^(2A)(-dt^2 + dx^2): bend along light, own label with dz = e^(-A) dlambda, is -3 A''
    a_ = sp.Function("A")(z)
    g = sp.diag(-sp.exp(2 * a_), 1, *[sp.exp(2 * a_)] * 3)
    q = sp.symbols("t z x1 x2 x3")
    g = g.subs(z, q[1])
    gi = g.inv()
    cs = [[[sum(gi[i, m] * (sp.diff(g[m, j], q[k]) + sp.diff(g[m, k], q[j]) - sp.diff(g[j, k], q[m]))
                for m in range(5)) / 2 for k in range(5)] for j in range(5)] for i in range(5)]
    ric = lambda j, k: sum(sp.diff(cs[i][j][k], q[i]) - sp.diff(cs[i][j][i], q[k])
                           + sum(cs[i][i][m] * cs[m][j][k] - cs[i][k][m] * cs[m][j][i] for m in range(5))
                           for i in range(5))
    af = sp.Function("A")(q[1])
    along = sp.simplify(ric(0, 0) * sp.exp(-2 * af) + ric(1, 1))
    ok &= sp.simplify(along + 3 * sp.diff(af, q[1], 2)) == 0
    flat_bill = lambda w, far: 3 * 2 / far * w ** (3 if not bad else 0) * 2 * PI**2 / (8 * PI) * C5
    ok &= near(round_bill(1), 4) and near(flat_bill(1, X[0]), 4 / X[0]) and near(flat_bill(X[0], X[0]), 4 * X[0]**2)
    turn = [v ** (1 / 3) for v in X]
    ok &= all(near(flat_bill(t, v), 4) for t, v in zip(turn, X))
    rim = 4 * PI * (2 * PI) / (8 * PI) * C5                                  # a door's rim: a full turn too much
    ok &= near(rim, 8 / 3)
    return bool(ok), ("round neck of width w: 4 w^2 E; flat turn in l: 4 w^3/l E, so 4 E again at w = %s a, and %s E "
                      "for a README as wide as l; a flat door: nought in the middle, its rim %.2f w^2 E, %s E at w=l"
                      % (two(turn), two([4 * v * v for v in X]), rim, two([rim * v * v for v in X])))


# ---- K10: the deep edge's two halves in the bulk's own time (l = 1; Y = (P, V, T, X), inner -(PV'+VP')/2 - TT' + XX')
def k10(bad=False):
    rng = np.random.default_rng(10)
    least = 9.0
    for _ in range(4000):
        x, y = rng.normal(size=3) * 3, rng.normal(size=3) * 3
        least = min(least, math.sqrt(1 + x @ x) * math.sqrt(1 + y @ y) + x @ y)
    s = np.linspace(0, PI, 7)
    fall = np.sin(s)                                                         # P of a free thing from the white half on
    gap = PI if not bad else 2.0
    ok = least >= 1 and abs(math.cos(gap) + 1) < 1e-9 and fall[0] == 0 and abs(fall[-1]) < 1e-12
    return ok, "white half to black half: pi l/c by a free faller's own clock (2 l is a chord of the drawing)"


# ---- K11: dark energy alone.  Y = (y0; n) with the point O = (1; 0); our plane at y0 = cosh z0
def k11(bad=False):
    z0 = 3.0
    ch, sh = math.cosh(z0), math.sinh(z0)
    n = lambda t, x: np.array([math.sinh(t) + x * x * math.exp(t) / 2, math.cosh(t) - x * x * math.exp(t) / 2,
                               x * math.exp(t)])
    u = lambda t, x: np.array([math.cosh(t) + x * x * math.exp(t) / 2, math.sinh(t) - x * x * math.exp(t) / 2,
                               x * math.exp(t)])
    sq = lambda v: -v[0] ** 2 + v[1] ** 2 + v[2] ** 2
    ok, t = True, 0.4
    for d in (1e-3, 0.02):                                                   # places at rest in the swelling sky
        s = math.acos(1 / ch)                                                # own time to O's light cone
        land = [sh * n(t, x) * math.cos(s) + u(t, x) * math.sin(s) for x in (0.0, d)]
        ok &= all(abs(sq(v)) < 1e-9 for v in land)                           # on the cone
        apart = math.sqrt(max(sq(land[0] - land[1]), 0))
        own = sh * math.exp(t) * d                                           # distance in our sky
        ok &= near(apart, (0 if bad else 2) * own / ch, 1e-6)                # 2 l d/L_H, for l << L_H
    events = [np.concatenate([[ch], sh * n(*rng)]) for rng in np.random.default_rng(11).normal(size=(50, 2))]
    ok &= all(near(v[0], math.cosh(z0)) and near(sq(v[1:]) - v[0] ** 2, -1, 1e-6) for v in events)
    ok &= ch > 1                                                             # O . Y = -cosh z0: O is sideways of all
    shrink = [2 * l / L_H for l in ELL]
    after = [2 * l * l / L_H / 2.998e8 for l in ELL]
    close = [a / 1.52e9 / q for a, q in zip(RH, shrink)]
    return ok, ("places d apart land %s d apart, each on a ray of its own (under the least length for d < %s m); O "
                "can't be reached from our plane; the start stops ruling %s s after the edge for a faller, at O pi l/c "
                "after O"
                % (two(shrink), two(close), two(after)))


# ---- K12: two doors are open both ways alike; but what runs back along the street can be shut out
def swap(k1_, k2_, kap, way):
    h = np.array([[k1_, kap], [kap, k2_]])
    e, v = np.linalg.eigh(h)
    return v @ np.diag(np.exp(1j * e * way)) @ v.T


def k12(bad=False):
    rng = np.random.default_rng(12)
    ok = True
    for _ in range(200):
        m = np.linalg.qr(rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2)))[0]
        ok &= near(abs(m[0, 1]), abs(m[1, 0]))
    out = []
    for l in X:
        way, u = 31.8 * l, 1 / 1.00442                                       # the ring street; light's pace in it
        kap = PI / 2 / way
        v = 0.0 if bad else 200 * kap * u * u / (2 * COL * (1 - u * u))
        ahead = COL * (1 + u * v) / (u + v)                                  # lines that drift with pace v on ours
        gap_back = COL * 2 * v * (1 - u * u) / (u * u - v * v)
        go = abs(swap(0.0, 0.0, kap, way)[1, 0]) ** 2
        most = (2 * kap) ** 2 / ((2 * kap) ** 2 + gap_back**2)               # most that ever changes sides
        ok &= near(go, 1, 1e-9) and most < 1.1e-4 and ahead > 0
        out.append(v)
    return ok, ("in at one door, out at the other: alike both ways, exactly.  Lines that drift along the street at %s "
                "of light's pace on one sheet: all over ahead, under 1e-4 back" % two(out))


# ---- K13: dust that falls in, its own pull left out
def k13(bad=False):
    # neighbours at rest at first: every gap goes as cos(own time) in a bulk of even bend
    s = np.array([0.3, 1.0, 1.5])
    gaps = np.cos(s)
    layer, spread = gaps**-3.0, gaps ** (-4.0 if not bad else -3.0)
    beyond = abs(math.cos(PI / 2 + 0.5)) ** -3.0
    ok = near(spread[1] / layer[1], 1 / math.cos(1)) and beyond < 30
    return ok, ("a thin layer thickens as 1/cos^3, dust all through the bulk as 1/cos^4; without its own pull it only "
                "runs through one spot: no end and no black face by that sum")


CHECKS = [k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11, k12, k13]


def selftest():
    good = 0
    for f in CHECKS:
        ok, text = f()
        good += bool(ok)
        print("%-4s %s  %s" % (f.__name__.upper(), "ok " if ok else "BAD", text))
    print("selftest %d/%d" % (good, len(CHECKS)))
    return good == len(CHECKS)


def mutants():
    caught = 0
    for f in CHECKS:
        try:
            ok = bool(f(True)[0])
        except Exception:                                                    # a broken sum that can't run is caught too
            ok = False
        caught += not ok
        print("%-4s mutant %s" % (f.__name__.upper(), "caught" if not ok else "MISSED"))
    print("mutants %d/%d caught" % (caught, len(CHECKS)))
    return caught == len(CHECKS)


if __name__ == "__main__":
    t0 = time.time()
    arg = sys.argv[1:] or ["--selftest", "--mutants"]
    fine = True
    if "--selftest" in arg:
        fine &= selftest()
    if "--mutants" in arg:
        fine &= mutants()
    print("%.1f s" % (time.time() - t0))
    sys.exit(0 if fine else 1)
