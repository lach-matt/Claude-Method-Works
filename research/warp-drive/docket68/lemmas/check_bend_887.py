#!/usr/bin/env python3
"""check_bend_887.py -- second reader on BEND-887.md: does the bulk's bend bring a narrow hole back to our plane?

Own code, written with the page read; g2, g4 and g5 are roads that the page doesn't have.  c = 1 in the sums, G the
bulk's own.  Two knobs are kept apart: C, the bulk's own bend (R_ab = -(D - 1) C g_ab), and K, how hard our plane's push
bends each side.  Ours is C = K^2 = 1/l^2; with other values the plane swells or sags, and every sum below still goes.
  g1  (exact) the closed-form hole on a plane, one dimension fewer, for any C and K: it solves the bulk's law; the plane
      at x = 0 is bent evenly by K; the plane's own metric knows only the weight and K^2 - C
  g2  (exact form, computed) the same hole midway between unlike bulks: a string has to hold it.  Hold = M C, whatever K:
      nought at C = 0, back at C > 0, *off* at C < 0, where the same family of leaning holes exists
  g3  (computed) the leaning hole without a string: two copies, our plane shifted, compared ring by ring: left over a^2
  g4  (exact, by hand and by machine) for any hole, any D, any K: h = DDt - C t g, t odd, with box t = D C t, is a
      disturbance at the level (D - 2) C: it takes its sign from the bulk's bend alone
  g5  (computed, no copies used) that level as an energy, for a narrow hole in 4, 5, 6 directions: E = M C d^2/2
  g6  (exact) the push off: energy -(4 pi/15) sigma d^4/r, so 4/15 d^3; our plane's own part: 2/15 r_c l/r^2 a radian
  g7  (exact; computed) rim, depth, drag, the two rates, the kick
  g8  (computed) sizes: narrowest held; the README's hole; what throws it off
  g9  (computed) how alike the sides must be, on 847's scale t; magnetic charges that would do it instead
  g10 (READ, then computed) the record's second solver: length and area of leaning holes, against the copies
  g11 (computed) which old holes are held at all: the crossing weight and life, against HEATS-891's light ones
  g12 (read) every old wording in CHECK-BEND-887.md's table stands once in its file
python3 check_bend_887.py [--selftest | --mutants]
"""
import glob
import math
import os
import re
import sys
from fractions import Fraction as F

import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
D68 = next((p for p in [os.path.join(HERE, "..")] + glob.glob("/home/user/*/research/warp-drive/docket68")
            if os.path.exists(os.path.join(p, "OTHERSIDE-684.md"))), "")
MUT = ""
PI, HB, CC, G, YR = math.pi, 1.054571817e-34, 2.99792458e8, 6.67430e-11, 3.156e7
LP, EV = math.sqrt(HB * G / CC ** 3), 1.602176634e-19
ELL = (0.667e-9, 10.607e-6)
OWN, WORST = 15 * LP, 5e-30                                        # 684, 823: our plane's own part, the wrong way


# ------------------------------------------------------------------------------------ g1 to g3: the closed-form hole
def closed_form():
    """ds^2 = [-H dt^2 + dy^2/H + dx^2/P + P dz^2]/(A (x - y))^2, P = 1 - x^2 - 2 m A x^3, H = C/A^2 - P(y); K = A"""
    t, y, x, z, m, a, c = sp.symbols("t y x z m A C")
    p = 1 - x ** 2 - 2 * m * a * x ** 3
    h = c / a ** 2 - p.subs(x, y)
    w = 1 / (a * (x - y)) ** 2
    g, q = sp.diag(-w * h, w / h, w / p, w * p), (t, y, x, z)
    gi = g.inv()
    ch = [[[sp.together(sum(gi[i, s] * (g[s, j].diff(q[k]) + g[s, k].diff(q[j]) - g[j, k].diff(q[s])) for s in range(4))
                        / 2) for k in range(4)] for j in range(4)] for i in range(4)]
    at = {y: sp.Rational(-9, 7), x: sp.Rational(2, 7), m: sp.Rational(1, 9), a: sp.Rational(3, 2), c: sp.Rational(5, 4)}
    bad = 0
    for j in range(4):
        for k in range(j, 4):
            r = sum(ch[i][j][k].diff(q[i]) - ch[i][j][i].diff(q[k])
                    + sum(ch[i][i][s] * ch[s][j][k] - ch[i][k][s] * ch[s][j][i] for s in range(4)) for i in range(4))
            bad = max(bad, abs(sp.nsimplify((r + 3 * c * g[j, k]).subs(at))))
    # the plane x = 0: bend along the outward normal over the metric, all three directions; and its own metric
    n = a * (x - y) * sp.sqrt(p)
    bend = [sp.simplify((n * sp.diff(g[i, i], x) / (2 * g[i, i])).subs(x, 0)) for i in (0, 1, 3)]
    rr = sp.symbols("r", positive=True)
    f = sp.expand((a ** 2 * rr ** 2 * h).subs(y, -1 / (a * rr)))
    return bad, bend, sp.simplify(f - (1 - 2 * m / rr - (a ** 2 - c) * rr ** 2)), a


def ring(u):
    """how long a way round the axis asks for, if nothing sits on the axis; u = m A"""
    x2 = brentq(lambda x: 1 - x * x - 2 * u * x ** 3, 0, 1)
    return 4 * PI / (2 * x2 + 6 * u * x2 * x2)


def hold(m, c, k, a=1e-3):
    """g2: bulks C(1 - 2a) on +, C(1 + 2a) on -, one plane metric, one push.  The string on + pulls the hole toward +
    by T = (1 - ring/its own)/4.  Take the leaning hole without string (shifted a/K to -) less this one: like bulks, a
    hole off by a/K to -, and a push T outward to keep it there.  Returns T/(M a/K): plus = it wants back"""
    h2 = k * k - c
    kp, km = math.sqrt(h2 + c * (1 - 2 * a)), math.sqrt(h2 + c * (1 + 2 * a))
    if MUT == "g2":
        kp, km = km, kp
    weight = m if m < 1e-3 else (1 - ring(m * k) / (2 * PI)) / 2    # from afar: the wedge that is missing on the plane
    return (1 - ring(m * km) / ring(m * kp)) / 4 / (weight * a / k)


def shifted(mu, s, big, ys):
    """g3: the surface x = -s y in the closed-form hole (l = 1), the whole blown up by big: ln clock rate and the three
    bends along the normal that points to growing x, as they stand over the ring's radius"""
    out = []
    for y in ys:
        x = -s * y
        p, pp = 1 - x * x - 2 * mu * x ** 3, -2 * x - 6 * mu * x * x
        h, hp = y * y + 2 * mu * y ** 3, 2 * y + 6 * mu * y * y
        w = 1 / (x - y)
        ty, tx = 1.0, -s                                          # along the surface
        ln = w * math.sqrt(ty * ty / h + tx * tx / p)
        ny, nx = -tx * h, ty * p                                  # g^ab of the slope of x + s y, not yet of length one
        nn = w * math.sqrt(ny * ny / h + nx * nx / p)
        ny, nx = ny / nn, nx / nn
        lwx, lwy = -w, w                                          # slopes of ln w
        kt = nx * lwx + ny * (lwy + hp / (2 * h))
        kf = nx * (lwx + pp / (2 * p)) + ny * lwy
        # third bend: -n.(T.D)T, with the sheet's own metric E dy^2 + J dx^2
        e, j = w * w / h, w * w / p
        ey, ex = e * (2 * lwy - hp / h), e * 2 * lwx
        jy, jx = j * 2 * lwy, j * (2 * lwx - pp / p)
        uy, ux = ty / ln, tx / ln
        ay = (ey * uy * uy + 2 * ex * ux * uy - jy * ux * ux) / (2 * e)
        ax = (jx * ux * ux + 2 * jy * ux * uy - ex * uy * uy) / (2 * j)
        kl = -(e * ny * ay + j * nx * ax)                         # the surface is straight in (y, x): no second slope
        out.append((math.log(big * w * math.sqrt(p)), math.log(big * w * math.sqrt(h)), kt / big, kf / big, kl / big))
    return np.array(out)


def leftover(mu, a, way=1):
    """g3: + copy 1 + a, - copy 1 - a, our plane shifted by a toward +"""
    y = -np.linspace(0.05, 0.6, 400) / (2 * mu)
    p = shifted(mu, way * a / (1 + a), 1 + a, y)
    q = shifted(mu, -way * a / (1 - a), 1 - a, y)
    lo, hi = max(p[:, 0].min(), q[:, 0].min()), min(p[:, 0].max(), q[:, 0].max())
    at = np.linspace(lo + 0.02, hi - 0.02, 40)

    def over(z, i):
        o = np.argsort(z[:, 0])
        cs = np.polynomial.chebyshev.Chebyshev.fit(z[o, 0], z[o, i], 24)
        return cs(at)
    clock = np.abs(over(p, 1) - over(q, 1)).max()
    push = max(np.abs(over(p, i) + over(q, i) + 2).max() for i in (2, 3, 4))    # each along its own way in
    return clock, push


# -------------------------------------------------------------------------------- g4, g5: the level, and as an energy
def level():
    """g4: h = DDt - C t g.  DDt is half a mere change of names, so it leaves the bulk's law; -C t g is a stretch by
    2 w = -C t: d(R + (D-1) C g) = -(D-2) DDw - g box w + 2 (D-1) C w g.  That has to be half the level times h"""
    d, c, t, dd, one = sp.symbols("D C t DDt g")
    w = -c * t / 2
    box = d * c * t if MUT != "g4" else (d + 1) * c * t
    left = -(d - 2) * (-c / 2) * dd - one * (-c / 2) * box + 2 * (d - 1) * c * w * one
    lam = (d - 2) * c
    trace = box - d * c * t                                       # no trace; no spread: d(box t) + Ric dt - C dt = 0
    spread = sp.simplify(d * c - (d - 1) * c - c)
    return sp.simplify(left - lam / 2 * (dd - c * t * one)), sp.simplify(trace), spread


def energy(dim):
    """g5: a narrow hole, radius 1, moved by 1: t = 2 u(r) cos, box t = 0, whole at the edge, u -> r.  E over M C d^2/2
    is (D - 2)/(32 pi M) times the sum over space of (DDt)^2: the second change of the action, over the heat's time"""
    n = dim - 3

    def f(r):
        return 1 - r ** -n, n * r ** (-n - 1)

    def rhs(r, v):
        q, p = f(r)
        return [v[1], -((p + (dim - 2) * q / r) * v[1] - (dim - 2) * v[0] / r ** 2) / q]
    e, far, s0 = 1e-7, 3000.0, (dim - 2) / n
    s = solve_ivp(rhs, (1 + e, far), [1 + s0 * e, s0], rtol=1e-11, atol=1e-13, dense_output=True)
    x = np.geomspace(300, far, 50)
    a = np.linalg.lstsq(np.array([x, x ** 0, 1 / x]).T, s.sol(x)[0], rcond=None)[0][0]

    def dens(r):
        u, v = 2 * s.sol(r) / a
        q, p = f(r)
        b = rhs(r, [u, v])[1]
        clock, out, side, mix = p * v / 2, q * b + p * v / 2, q * v / r - u / r ** 2, math.sqrt(q) * (v / r - u / r ** 2)
        c2 = 1 / (dim - 1)
        return ((clock ** 2 + out ** 2 + (dim - 2) * side ** 2) * c2 + 2 * mix ** 2 * (1 - c2)) * r ** (dim - 2)
    total = quad(dens, 1 + e, 30, limit=300)[0] + quad(dens, 30, far, limit=300)[0]
    return (dim - 2) * total / (32 * PI) / ((dim - 2) / (16 * PI)) * (-1 if MUT == "g5" else 1)


# ---------------------------------------------------------------------------------------- g6, g7: hollow, drag, kick
def quartic():
    """g6: energy of the plane over 4 pi sigma r^3 with p = d/r on it: r^2 cos^2 p sqrt(1 + f r^2 p'^2), fourth order"""
    def term(c, n):                                               # sum of c r^-n from 1 on
        return F(c) / (n - 1)
    # r^2 d^4/r^4 [1/3 - f/2 - f^2/8], f = 1 - r^-2
    e4 = term(F(1, 3) - F(1, 2) - F(1, 8), 2) + term(F(1, 2) + F(1, 4), 4) + term(F(-1, 8), 6)
    # our plane's own part: shifted by d its own curvature is -d^2 E^2, E^2 = 4 r^-8 (r = 1 at the edge); so the energy
    # is r_c d^2/(16 pi G5) times 4 pi times 4 times the sum of r^-6: r_c d^2/(5 G5 r)
    own = F(4 * 4, 16) * term(1, 6)
    slope = 2 * own / 3                                           # over 4 pi sigma r^2 = 3 r^2/(G5 l): 2/15 r_c l/r^2
    return -4 * e4, slope


def motion():
    """g7: sigma = 3/(4 pi G5 l), M = 3 pi r^2/(8 G5).  Rim^2 over r^3/l; depth over M (r/l)^3; drag; rates; kick"""
    push = float(quartic()[0]) * 3 / (3 * PI / 8)                 # d^3 off, over M/(l r^3): 32/(15 pi)
    rim2 = 1 / push
    dr = 3 / (3 * PI / 8)
    roots = np.roots([1, dr, 1.0])

    def out(v):
        d, u, h = 0.0, v, 2e-3
        for _ in range(40000):
            def acc(x, w):
                return -dr * w - x * (1 - x * x / rim2)
            k1, l1 = u, acc(d, u)
            k2, l2 = u + h / 2 * l1, acc(d + h / 2 * k1, u + h / 2 * l1)
            k3, l3 = u + h / 2 * l2, acc(d + h / 2 * k2, u + h / 2 * l2)
            k4, l4 = u + h * l3, acc(d + h * k3, u + h * l3)
            d, u = d + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4), u + h / 6 * (l1 + 2 * l2 + 2 * l3 + l4)
            if d > 1.2 * math.sqrt(rim2):
                return True
            if u < 0:
                return False
        return False
    lo, hi = 1.0, 8.0
    for _ in range(18):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if out(mid) else (mid, hi)
    return math.sqrt(rim2), rim2 / 4, dr, sorted(-roots.real), hi, roots


# ------------------------------------------------------------------------------------------------- g8 to g11: numbers
def mass(r, l):
    return 3 * PI * r * r * CC ** 2 / (8 * G * l)


def radius(kg, l):
    return math.sqrt(8 * G * l * kg / (3 * PI)) / CC


def net(r, l, own):
    """what is left of the hold, a part of it"""
    return 1 - 16 / (15 * PI) * own * l * l / r ** 3


def quanta(r, l, own=OWN):
    n = net(r, l, own)
    e = 15 * PI / 128 * mass(r, l) * CC ** 2 * (r / l) ** 3 * n * n
    return math.copysign(e / (HB * CC / (2 * PI * r)), n)


def narrowest(l, own=OWN, wait=1.38e10 * YR):
    ask = math.log(wait * CC / l)
    return 10 ** brentq(lambda x: quanta(10 ** x, l, own) - ask, math.log10(l) - 10, math.log10(l) - 1)


def life(kg, l):
    """weight^2, from READ OLDHOLES-887, 1: 42 kg last 16 s; 1,050 kg last 37 years"""
    return {ELL[0]: 16 * (kg / 42) ** 2, ELL[1]: 37 * YR * (kg / 1050) ** 2}[l]


def alike(r, l):
    """most a in l(1 +- a), sides unlike, before no place holds the hole"""
    return 2 / (3 * math.sqrt(3)) * math.sqrt(15 * PI / 32) * (r / l) ** 1.5


def charges(a, r, l):
    """magnetic charges that hold it between l(1 +- a): a field of e pushes, 0.8 e d - (4/15) d^3 >= (pi/8) a"""
    e = (15 / 8 * PI / 8 * a) ** (2 / 3)
    sig = 3 * CC ** 4 / (4 * PI * G * l * l)
    return e, math.sqrt(2 * e * sig / (8.8541878128e-12 * CC ** 2)) * 4 * PI * r * r / (2 * PI * HB / EV)


# READ: scratch r698/numerics/lean24.log: radius on our plane; half the hole's area over pi^2 r^3; its change; length to
# the pole; its change (each over the difference of the bulks)
LEAN = ((0.0565, 0.9676, -20.16502, 0.0877, -0.90604), (0.1072, 0.9373, -9.66869, 0.1646, -0.83509),
        (0.1975, 0.8821, -4.30920, 0.2963, -0.70358), (0.3633, 0.7819, -1.48174, 0.5193, -0.48063),
        (0.6357, 0.6382, -0.13873, 0.8316, -0.16841), (1.1290, 0.4576, 0.53570, 1.2608, 0.26077),
        (2.0949, 0.2815, 0.84067, 1.8094, 0.80938), (4.0551, 0.1534, 0.95346, 2.4440, 1.44398),
        (6.0423, 0.1042, 0.97845, 2.8371, 1.83704), (8.0582, 0.0785, 0.98768, 3.1228, 2.12266))


def leaning():
    """a copy 1 + a times as large, less a strip a wide at our plane: length l - 1; area 3 - 4 pi r^2/A"""
    s = 1 if MUT != "g10" else -1
    size = [abs(da - (3 - s * 4 / (PI * q * r))) / max(1, abs(da)) for r, q, da, _, _ in LEAN]
    length = [abs(dl - (x - s)) for *_, x, dl in LEAN]
    return size, length


def words():
    """g12: (file, old words, how often they still stand there beyond the new words)"""
    page = os.path.join(HERE, "..", "CHECK-BEND-887.md")
    if not (os.path.exists(page) and os.path.isdir(D68)):
        return []
    rows = []
    for line in open(page, encoding="utf-8"):
        m = re.match(r"\| \*\*In `([^`]+)`:\*\* \| (.*) \|\s*$", line)
        if m:
            path = next((p for p in (os.path.join(D68, m[1]), os.path.join(D68, "lemmas", m[1]),
                                     os.path.join(HERE, "..", "bend", m[1])) if os.path.exists(p)), None)
            text = " ".join(open(path, encoding="utf-8").read().split()) if path else ""
            for old, new in re.findall(r"«([^»]*)» → «([^»]*)»", m[2]):
                rows.append((m[1], old, text.count(" ".join(old.replace("¦", "|").split())) - (old in new)))
    return rows


# ------------------------------------------------------------------------------------------------------------- checks
def g1():
    bad, bend, metric, a = closed_form()
    return "g1 closed-form hole, any C and K: law left over %s, bends %s, the plane's own metric knows m and K^2 - C " \
        "only (%s)" % (bad, bend, metric), bad == 0 and all(sp.simplify(b + a) == 0 for b in bend) and metric == 0


def g2():
    sets = [(1, 1), (0, 1), (0.25, 1), (3, 1), (-0.5, 1), (1, 1.5)]
    got = [hold(1e-4, c, k) for c, k in sets]
    wide = [hold(m, 1, 1) for m in (0.01, 0.1, 1.0)]
    return "g2 hold over M at (C, K^2) " + "; ".join("(%g, %g) %+.4f" % (c, k * k, h) for (c, k), h in zip(sets, got)) \
        + "; ours, 0.02, 0.2, 2 l wide: " + ", ".join("%.3f" % w for w in wide), \
        all(abs(h - c) < 2e-3 * max(1, abs(c)) for (c, _), h in zip(sets, got)) and all(w > 0.5 for w in wide)


def g3():
    way = -1 if MUT == "g3" else 1
    r = [(leftover(m, 0.02, way), leftover(m, 0.01, way)) for m in (0.1, 0.5)]
    return "g3 leaning copies, left over at a = 0.02, 0.01: " + "; ".join(
        "clocks %.1e, %.1e, push %.1e, %.1e" % (a[0], b[0], a[1], b[1]) for a, b in r), \
        all(a[0] / b[0] > 3.5 and a[1] / b[1] > 3.5 and b[0] < 2e-3 and b[1] < 2e-2 for a, b in r)


def g4():
    r = level()
    return "g4 the level (D - 2) C, for any hole and any push: left over %s, trace %s, spread %s" % r, \
        all(x == 0 for x in r)


def g5():
    e = [energy(d) for d in (4, 5, 6)]
    return "g5 energy of a moved narrow hole over M C d^2/2, in 4, 5, 6 directions: " \
        + ", ".join("%.5f" % x for x in e), all(abs(x - 1) < 2e-3 for x in e)


def g6():
    cube, own = quartic()
    if MUT == "g6":
        cube = -cube
    return "g6 the push off: %s d^3; our plane's own part %s r_c l/r^2 a radian" % (cube, own), \
        cube == F(4, 15) and own == F(2, 15)


def g7():
    rim, deep, dr, s, kick, roots = motion()
    return "g7 rim %.4f r (r/l)^0.5; depth %.4f M (r/l)^3; drag %.4f; comes back at %.3f, %.3f c/l, no rocking; kick " \
        "%.2f c (r/l)^1.5" % (rim, deep, dr, *s, kick), abs(rim - 1.2135) < 1e-3 and abs(deep - 0.3682) < 1e-3 and \
        np.all(np.isreal(roots)) and abs(dr - 8 / PI) < 1e-9 and 3.3 < kick < 3.55


def g8():
    w = [narrowest(l) for l in ELL] + [narrowest(l, WORST) for l in ELL]
    own = [(2 * 2.5e28 * math.log(2) / PI ** 2 * LP ** 2 * l) ** (1 / 3) for l in ELL]
    n = [1 - net(r, l, OWN) for r, l in zip(own, ELL)]
    kick = motion()[4] * (own[0] / ELL[0]) ** 1.5 * CC
    ok = abs(w[0] / 4.2e-18 - 1) < 0.02 and abs(w[1] / 2.6e-15 - 1) < 0.02 and abs(n[0] - 0.060) < 2e-3
    asks = math.log(0.15 * 3e28)
    line = brentq(lambda x: quanta((2 * 2.5e28 * math.log(2) / PI ** 2 * LP ** 2 * x) ** (1 / 3), x) - asks, 1e-9, 3e-8)
    rim = motion()[0] * own[0] * math.sqrt(own[0] / ELL[0])
    return "g8 narrowest held for the age of the world %.2g; %.2g m (own part at worst %.1e; %.1e).  The README's " \
        "hole %.2g; %.2g m: own part %.3f; %.0f of the hold; at the smallest l a well of %.2g quanta, off by a kick " \
        "of %.1e m/s, rim %.1e m; held for a write below l = %.1e m" % (*w, *own, *n, quanta(own[0], ELL[0]), kick, rim,
                                                                        line), ok and 900 < n[1] < 1000 and line < 6e-9


def g9():
    foot = [radius(m, l) for m, l in zip((6e12, 5e10), ELL)]
    a = [alike(r, l) for r, l in zip(foot, ELL)]
    mine = alike(8.52e-18, ELL[0])
    if MUT == "g9":
        a = [x * 1e3 for x in a]
    lean = [charges(1 / 3, r, l) for r, l in zip(foot, ELL)]
    slide = [math.sqrt(2 * r * l / 0.01) / CC for r, l in zip(foot, ELL)]
    tuned = [q / (4 * x) for q, x in zip((6e9, 8e11), a)]          # READ, CHECK-TWINS-889, 4: a shut-in hand's unrest
    return "g9 old holes stay if the two l differ by under 1 in %.1e; %.1e, on 847's scale 1 - t under %.1e; %.1e; " \
        "the README's at the smallest l 1 in %.1e.  At t = 0.5 a field of %.2f pushes, %.1e; %.1e charges; unlike by " \
        "2 in 100 and bare, off in %.0e; %.0e s.  A hand shut in on one side: balanced to 1 in %.0e; %.0e" % (
            *(1 / (2 * x) for x in a), *(2 * x for x in a), 1 / (2 * mine), lean[0][0], lean[0][1], lean[1][1], *slide,
            *tuned), \
        8e3 < 1 / (2 * a[0]) < 1e4 and 4e8 < 1 / (2 * a[1]) < 6e8 and 6e11 < 1 / (2 * mine) < 9e11


def g10():
    size, length = leaning()
    return "g10 leaning holes of the record's second solver against the copies, ten sizes 0.06 to 8 l: area to %.0e " \
        "(smallest %.0e), length to %.0e (smallest %.0e)" % (max(size[1:]), size[0], max(length[1:]), length[0]), \
        max(size[1:]) < 2e-3 and size[0] < 1e-2 and max(length[1:]) < 4e-4 and length[0] < 7e-3


def g11():
    cross = [brentq(lambda x: net(10 ** x, l, OWN), math.log10(l) - 11, math.log10(l) - 1) for l in ELL]
    kg = [mass(10 ** x, l) for x, l in zip(cross, ELL)]
    left = [mass(narrowest(l), l) for l in ELL]
    own = OWN * (1 if MUT != "g11" else 1e-9)
    light, mother = ([1 - net(radius(m, l), l, own) for m, l in zip(w, ELL)] for w in ((2.5, 0.018), (3e-5, 5e-7)))
    off = [2 / (math.sqrt(64 / PI ** 2 + 4 * max(x - 1, 0)) - 8 / PI + 1e-30) * l / CC for x, l in zip(light, ELL)]
    return "g11 under %.1e; %.1e m, %.0f; %.0f kg, the bend holds none (left at the slip %.0f; %.0f kg); they " \
        "end in %.0f s; %.0f years.  Those gone by 0.05 s (2.5 kg; 18 g): our plane's own part %.0f; %.0e times the " \
        "hold, off by e in %.0e; %.0e s; mothers of leftovers (3e-5; 5e-7 kg): %.0e; %.0e times" % (
            *(10 ** x for x in cross), *kg, *left, life(kg[0], ELL[0]), life(kg[1], ELL[1]) / YR, *light, *off,
            *mother), \
        min(light) > 10 and 20 < kg[0] < 35 and 550 < kg[1] < 800


def g12():
    rows = words()
    bad = [(f, o[:50], n) for f, o, n in rows if n > 0]              # as seated: the old words are changed
    return "g12 old wordings changed in the seated pages: %d of %d%s" % (len(rows) - len(bad), len(rows), "; " + str(bad) if bad
                                                              else ""), not bad


ALL = (g1, g2, g3, g4, g5, g6, g7, g8, g9, g10, g11, g12)


def main():
    global MUT
    if "--mutants" in sys.argv:
        caught, names = 0, ("g2", "g3", "g4", "g5", "g6", "g9", "g10", "g11")
        for MUT in names:
            bad = not next(f for f in ALL if f.__name__ == MUT)()[1]
            caught += bad
            print("%-4s %s" % (MUT, "caught" if bad else "MISSED"))
        print("mutants: %d of %d caught" % (caught, len(names)))
        return int(caught != len(names))
    res = [f() for f in ALL]
    for text, ok in res:
        print("%-4s %s" % ("ok" if ok else "FAIL", text))
    print("selftest: %d of %d" % (sum(bool(k) for _, k in res), len(res)))
    return int(not all(k for _, k in res))


if __name__ == "__main__":
    sys.exit(main())
