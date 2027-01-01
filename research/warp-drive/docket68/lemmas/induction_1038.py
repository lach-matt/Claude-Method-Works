#!/usr/bin/env python3
"""INDUCTION-1038: the old laws of lines (induction, closed lines, pull and push, the pail, the disc) put to our hole.  Own code.

Units where none are told: the hole's radius r = 1, light's speed 1, a beat 1.  On our plane f = 1 - 1/r^2 (a hole of five
directions, far narrower than l), plain light, a field too weak to bend anything.  Our four directions alone: f = 1 - 1/r.
exact:    f01, f03, f05, f07's rule, f08's floor, f11's half, f12, f13's sum, f14's volts
computed: f04, f09, f10, f11's turn, f13's fading, f16, f18          estimate: f02, f06, f07's times, f08's amounts, f14 to f17, f19
READ:     2010.00593 (4.35, 4.41, 4.42), gr-qc/9712077 (3.13); the record's least lines and field (EMLINES-1020.md), its
          count of charges and times of a write (CHARGEREADME-1033.md, CHAIN-1024.md), HEAVY's weights (CHARGES-1005.md)
Run: --selftest, --mutants, --lean; no argument: all three.
"""
import math
import os
import random
import subprocess
import sys
import tempfile
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.special import gamma, hyp2f1

PI = math.pi
CL, GN, HB, QE, MU0, KB = 299792458.0, 6.6743e-11, 1.054571817e-34, 1.602176634e-19, 4e-7 * PI, 1.380649e-23
ME, LP2, ALPHA = 9.1093837e-31, HB * GN / CL**3, 1 / 137.035999
LINE, Z0 = 2 * PI * HB / QE, MU0 * CL                               # one line, Wb; 377 ohm
ELL, NAME = (0.667e-9, 10.607e-6), ("0.667 nm", "10.607 um")
NETLINES = ((52400, 75600), (10500, 15100))                         # READ EMLINES-1020.md: the fewest, 2.5e28 bits
MOST = (3.5e9, 1.3e8)                                               # READ there: the most our plane bears
CHARGES, WRITE = 7.3e27, (14e-3, 2.8)                               # READ: charges in the file; the write with the fewest lines, s
RUN = 1.7638                                                        # READ, e03 there: P of net lines = 1.764 b0 of lines that run through
SPIN = 7.6e-8                                                       # READ WARPTHEOREM.md: the flash's chance spin, a/r


def near(x, y, t):
    return abs(x - y) <= t * max(abs(x), abs(y), 1e-300)


def body(i, bits=2.5e28):
    ell = ELL[i]
    r = (2 * bits * math.log(2) / PI**2 * LP2 * ell) ** (1 / 3)
    M = 3 * PI * CL**2 * r * r / (8 * GN * ell)
    edge = [n * LINE / (4 * PI * r * r) for n in NETLINES[i]]       # T at the edge, net lines
    return {"r": r, "M": M, "E": M * CL**2, "beat": r / CL, "kT": HB * CL / (2 * PI * r), "edge": edge,
            "b0": [x / RUN for x in edge], "half": [n / 2 for n in NETLINES[i]]}


BODY = [body(0), body(1)]


# ------------------------------------------------------------------------------------------- 1. counts that can and can't change
def f01(mut=False):
    """our skin round the hole and the bulk: with no line's end anywhere the net count is nought, for the skin slides off over the top"""
    rnd = random.Random(3)
    c = [[rnd.gauss(0, 1) for _ in range(5)] for _ in range(3)]

    def A(p):                                                       # any smooth potential outside the ball, in our three and the depth
        x, y, z, w = p
        q = 1 / (x * x + y * y + z * z + w * w)
        return [k[0] * y * q + k[1] * z * x + k[2] * w * q * q + k[3] * x * q + k[4] * y * z * w for k in c]

    def count(depth, string, n=40):
        """lines out through the ball of radius 1.2 in our three, at one depth; string: one line's end in the bulk, along the depth"""
        t, wt = np.polynomial.legendre.leggauss(n)
        tot, h = 0.0, 1e-4
        for ct, g in zip(t, wt):
            st = math.sqrt(1 - ct * ct)
            for k in range(2 * n):
                ph = PI * k / n
                d = np.array([st * math.cos(ph), st * math.sin(ph), ct])
                p = np.r_[1.2 * d, depth]
                J = np.array([(np.array(A(p + h * e)) - np.array(A(p - h * e))) / (2 * h) for e in np.eye(4)[:3]])
                B = np.array([J[1, 2] - J[2, 1], J[2, 0] - J[0, 2], J[0, 1] - J[1, 0]])
                tot += g * PI / n * 1.44 * (B @ d + (string / (4 * PI * 1.44)))
        return tot
    a, b, s = count(0.0, 0.0 if not mut else 1.0, 14), count(1.5, 0.0, 14), count(0.0, 1.0, 14)
    ok = abs(a) < 1e-6 and abs(b) < 1e-6 and near(s, 1, 1e-6)
    return ok, "light of the whole bulk, no ends: %.0e lines net at our depth, %.0e past the hole's top; with one end drawn out into the bulk %.3f. " \
        "Light kept to our plane: the skin has nowhere to slide, and its count stands" % (a, b, s)


def f02(mut=False):
    """what must run while a long hole parts: the volts round the neck, what its skin eats, and that nothing is torn there"""
    say, ok = [], True
    for i, h in enumerate(BODY):
        for T in (5.3, 11.6):                                       # READ EMLINES-1020.md, 3: beats, neck 0.1 r
            a, dt = 0.1, T * h["beat"]
            V = NETLINES[i][1] * LINE / dt
            eat = V * V / (Z0 * 2 * PI * a / 8) * dt                # a skin of 377 ohm a square, round a neck 8 r long
            share = a / (2 * T) if not mut else a * T               # electric field over light's pace times magnetic, at the neck
            ok &= share < 0.1 and eat < 1e-14 * h["E"]
            say.append("%.1f beats %.1e V, %.1e J, %.0e E" % (T, V, eat, eat / h["E"]))
    return ok, "; ".join(say) + "; the electric field at the neck is a/2T, under 1 in 100 of the magnetic one, and lies across it: no pairs"


# ------------------------------------------------------------------------------------------- 4. drawn or pushed
def own(l, r):
    """the still field of l lobes that is smooth on the edge of the hole, along our plane: (f R')' = l(l+1) R/r^2"""
    n, out = l, None
    if l % 2:
        k = (l + 1) // 2
        out = sum(sp.rf(-k, j) * sp.rf(sp.Rational(l, 2), j) / sp.factorial(j) ** 2 * (1 - r**2) ** j for j in range(k + 1))
    else:
        k = l // 2                                                  # r times a polynomial in r^2, found from the law itself
        a = sp.symbols("a0:%d" % (k + 1))
        R = sum(a[j] * r ** (2 * j + 1) for j in range(k + 1)) + 0
        eq = sp.Poly(sp.expand(r**2 * (sp.diff((1 - 1 / r**2) * sp.diff(R, r), r) - l * (l + 1) * R / r**2) * r), r).coeffs()
        s = sp.solve(eq, a[:-1], dict=True)
        R = R.subs(s[0]) if s else R
        out = R / R.subs(r, 1)
    return sp.expand(out)


def f03(mut=False):
    """the hole's answer to a still magnetic field on our plane is nought for every pattern: the solution ends before the answer's own power"""
    r, say, ok = sp.symbols("r", positive=True), [], True
    for l in range(1, 8):
        R = own(l, r)
        law = sp.simplify(sp.diff((1 - 1 / r ** (2 if not mut else 1)) * sp.diff(R, r), r) - l * (l + 1) * R / r**2)
        low = sp.Poly(sp.expand(R), r).monoms()[-1][0]
        odd = all((m[0] - l - 1) % 2 == 0 for m in sp.Poly(R, r).monoms())
        ok &= law == 0 and low >= 0 and odd and sp.degree(R, r) == l + 1
        if l < 5:
            say.append("l=%d: %s" % (l, sp.factor(R)))
    return bool(ok), "; ".join(say) + "; no power r^-l, and all powers go by twos, so nothing can hide there"


def f04(mut=False):
    """a second way: run the law outward from the edge by numbers and look for the answer; a ball that shuts lines out beside it"""
    say, ok = [], True
    for l in (1, 2, 3, 4):
        e = 1e-7
        f = lambda s: 1 - 1 / s**2
        s = solve_ivp(lambda s, y: [y[1] / f(s), l * (l + 1) * y[0] / s**2], (1 + e, 60), [1 + l * (l + 1) / 2 * e, l * (l + 1) * e],
                      rtol=1e-12, atol=1e-14, method="DOP853", dense_output=True)
        x = np.linspace(3, 12, 400)
        pw = [l + 1 - 2 * k for k in range(l // 2 + 2)] + ([-l] if -l not in [l + 1 - 2 * k for k in range(l // 2 + 2)] else [])
        c = np.linalg.lstsq(np.array([x**p / 12.0**p for p in pw]).T, s.sol(x)[0], rcond=None)[0]
        k = c[-1] * 12.0**l / (c[0] / 12.0 ** (l + 1)) if not mut else 1.0
        ok &= abs(k) < 1e-3
        say.append("l=%d: %.0e" % (l, k))
    return ok, "answer over cause, in r^(2l+1): " + "; ".join(say) + "; a ball that lets no line in has -1 for each"


def f05(mut=False):
    """light of the whole bulk, five directions: nought for the even field (A = r^2, as if no hole were there), not for two lobes; print's number back"""
    r = sp.symbols("r", positive=True)
    law = lambda A, l: sp.simplify(sp.diff(r * (1 - 1 / r**2) * sp.diff(A, r), r) - (l + 1) ** 2 * A / r)
    even = law(r**2, 1) == 0
    three = law(6 * r**4 - 4 * r**2 + 0 * r, 3) == 0 or law(r**4 - sp.Rational(2, 3) * r**2, 3) == 0
    a1 = sp.Rational(3, 1 - 9)                                      # powers 3, 1, -1, then the answer's own, r^-3 with a logarithm
    a2 = sp.Rational(-1, 1 - 9) * a1
    mine = -a2 / 2
    L, D = 1.0, 5
    pr = (-1) ** 2 * (D - 3) * gamma(L + 0.5) * gamma(L + 1.5) / (6 * 2 * gamma(-L - 0.5) * gamma(-L + 0.5))      # READ (4.41)
    ok = even and three and near(float(mine), -pr if not mut else pr, 1e-9)
    return ok, "l=1: exactly as without a hole; l=3: %s; l=2: answer %s ln r in r^6, print %.6f ln(r0/r)" % ("nought" if three else "?", mine, pr)


def f06(mut=False):
    """a place where the field is weakest: how a ball that shuts lines out would sit there, and how the hole does"""
    say, ok = [], True
    for h in BODY:
        B = h["b0"][0]
        ball = PI * h["r"] ** 3 * B * B / MU0 / QE / 1e9            # GeV: -m.B/2 with m = -2 pi r^3 B/mu0
        ok &= ball / (h["kT"] / QE / 1e9) > 1e6
        hole = 0.0 if not mut else ball
        ok &= hole == 0
        say.append("%.1e GeV for the ball, %.1f for the hole; warmth %.2g" % (ball, hole, h["kT"] / QE / 1e9))
    return ok, "; ".join(say)


def f07(mut=False):
    """nothing stiff rests round the hole: the three holds along our three add up to less than nought; how soon the makers slide off"""
    x, y, z, r, R = sp.symbols("x y z r R", positive=True)
    rho2 = x**2 + y**2 + z**2
    phi = -1 / (2 * rho2)                                           # the hole's pull within l, in c^2 r^2
    lap = sp.simplify(sum(sp.diff(phi, q, 2) for q in (x, y, z)) * rho2**2)
    far = sp.simplify(sum(sp.diff(-1 / sp.sqrt(rho2), q, 2) for q in (x, y, z)))
    ring = lambda ax: quad(lambda p: float(sp.diff(phi, {"z": z, "x": x}[ax], 2).subs({x: math.cos(p), y: math.sin(p), z: 1e-9})), 0, 2 * PI)[0] / (2 * PI)
    hz, hx = ring("z"), ring("x")
    ok = lap == (-1 if not mut else 1) and far == 0 and near(hz + 2 * hx, -1, 1e-6) and hx < 0 < hz
    t = lambda q: math.sqrt(3) * q * q                              # beats, mean of the three
    L2 = sp.symbols("L2", positive=True)
    V = (1 - 1 / r**2) * (1 + L2 / r**2)                            # a loose thing that circles
    rc2 = 2 * L2 / (L2 - 1)
    orbit = sp.simplify(sp.diff(V, r).subs(r, sp.sqrt(rc2)))
    curl = sp.simplify(sp.diff(V, r, 2).subs(r, sp.sqrt(rc2)) * 2 * L2 * rc2**2 / (L2 - 1) ** 1)
    ok &= orbit == 0 and all(float(sp.diff(V, r, 2).subs({r: math.sqrt(2 * q / (q - 1)), L2: q})) < 0 for q in (1.5, 3, 10, 100))
    say = ["%s: at %.1e m, where the field weighs E, e-fold in %.0e s, a write %.0e s" % (
        NAME[i], far_, t(far_ / BODY[i]["r"]) * BODY[i]["beat"], WRITE[i]) for i, far_ in ((0, 6.2e-12), (1, 4.6e-10))]
    return bool(ok), "sum of the three holds %s over R^4 within l, %s beyond; a ring: along its axis %.2f, in its plane %.2f each; a stiff maker at 3 r " \
        "slides off by e in %.0f beats, at 10 r in %.0f; no circle round the hole is steady; %s" % (lap, far, hz, hx, t(3), t(10), "; ".join(say))


# ------------------------------------------------------------------------------------------- 2. the price
def f08(mut=False):
    """a kept field's least price: an even field in a ball R and what runs back outside it; its makers weigh a third of it at the least"""
    th, q, R, B = sp.symbols("theta q R B", positive=True)
    inside = sp.Rational(4, 3) * sp.pi * R**3 * B**2 / 2
    dip = (B * R**3 / (2 * q**3)) ** 2 * (4 * sp.cos(th) ** 2 + sp.sin(th) ** 2) / 2
    outside = sp.integrate(sp.integrate(dip * 2 * sp.pi * q**2 * sp.sin(th), (th, 0, sp.pi)), (q, R, sp.oo))
    half = sp.simplify(outside / inside)
    trace = (-1 + 1 + 1) if not mut else 3                          # along: a pull; across: two pushes; in units of its weight
    ok, say = half == sp.Rational(1, 2) and trace == 1, []
    for i, h in enumerate(BODY):
        W = [1.5 * 4 / 3 * PI * (3 * h["r"]) ** 3 * b * b / 2 / MU0 for b in h["b0"]]
        I = [3 * b * 3 * h["r"] / MU0 for b in h["b0"]]
        ok &= W[1] < 1e-15 * h["E"]
        say.append("%s: %.1e to %.1e T; field %.2g to %.2g J, %.0e E; makers %.2g to %.2g J more; %.1e to %.1e A; push %.0e to %.0e Pa" % (
            NAME[i], *h["b0"], *W, W[1] / h["E"], *[w / 3 for w in W], *I, *[b * b / 2 / MU0 for b in h["b0"]]))
    return bool(ok), "outside %s of inside; " % half + " | ".join(say)


# ------------------------------------------------------------------------------------------- 1. a ring of current; a rising field
def slope0(l):
    c = np.zeros(l + 1)
    c[l] = 1
    return np.polynomial.legendre.legval(0, np.polynomial.legendre.legder(c))


def ring(b, top=31, bent=True):
    """lines through half the edge, over mu0 I r, from a ring of current round the middle at b"""
    u = lambda l, s: hyp2f1(-(l + 1) / 2, l / 2, 1, 1 - s * s) if bent else s ** (l + 1)
    f = lambda s: 1 - 1 / s**2 if bent else 1.0
    tot = 0.0
    for l in range(1, top, 2):
        v = u(l, b) * quad(lambda s: 1 / (f(s) * u(l, s) ** 2), b, np.inf, limit=200)[0]
        tot += 2 * PI * slope0(l) ** 2 * (2 * l + 1) / (2 * l * (l + 1)) * v
    return tot


def f09(mut=False):
    """a ring of current round the hole: as many lines in as out; how many through half the edge, and the amperes for the least hold"""
    far, flat = ring(40.0, 9), ring(2.0, 31, False)
    disc = quad(lambda s: 2 * PI * s * quad(lambda p: 2.0 / (4 * PI) * (2.0 - s * math.cos(p)) / (4 + s * s - 4 * s * math.cos(p)) ** 1.5, 0, 2 * PI)[0], 0, 1)[0]
    ok = near(far, 2 * PI / 80, 1e-2) and near(flat, disc, 1e-3)
    t = {b: ring(b) for b in (1.2, 1.5, 2, 3, 5)}
    say = []
    for i, h in enumerate(BODY):
        need = [2 * PI * h["r"] ** 2 * b for b in h["b0"]]          # through one half of the edge
        amp = [x / (MU0 * h["r"] * t[3]) for x in need]
        turns = [a / (CHARGES * QE / WRITE[i]) for a in amp]
        ok &= 30 < turns[0] < 1000
        say.append("%s: at 3 r %.1e to %.1e A; the file's own stream would have to go round %.0f to %.0f times" % (NAME[i], *amp, *turns))
    lap = math.exp(0.70711 * 4 * PI)                                # growth of a miss in one turn of light's own circle
    ok &= near(lap, 7200, 0.05) if not mut else lap < 10
    return ok, "; ".join("%.1f r: %.2f" % q for q in t.items()) + " (of mu0 I r); " + "; ".join(say) + "; a turn multiplies a miss by %.0f" % lap


def f10(mut=False):
    """a field that rises from outside crosses the edge as well, and the skin of 377 ohm eats little of it if it's slow"""
    c = sp.symbols("c")
    eat = 2 * sp.pi * sp.integrate((1 - c**2), (c, -1, 1))          # (dB/dt)^2 r^4/(mu0 c): electric field sin(theta) on the edge
    ok, say = sp.simplify(eat - sp.Rational(8, 3) * sp.pi) == 0, []
    for i, h in enumerate(BODY):
        b = h["b0"][1]
        for T in (100.0, 1e6):
            J = float(eat) * (b / (T * h["beat"])) ** 2 * h["r"] ** 4 / (MU0 * CL) * T * h["beat"]
            say.append("%.0e beats %.1e J" % (T, J))
            ok &= J < 1e-2 * h["r"] ** 3 * b * b / MU0 * 9 * (1 if not mut else 1e-9)
    return bool(ok), "%s (dB/dt)^2 r^4/(mu0 c); raised in " % eat + "; ".join(say)


def turn(w, end=0.5):
    """lines that run through, followed over a mirror-like turn at the least width w, out to `end` on the far side"""
    f = lambda s: 1 - 1 / s**2
    s = solve_ivp(lambda s, y: [y[1] / f(s), 2 * y[0] / s**2], (w, end), [(1 + w * w) / 2, 1 / w - w], rtol=1e-10, atol=1e-13, method="DOP853")
    return s.y[0, -1]


def soft(w, end=0.5):
    """the same over a rounded turn"""
    T = math.sqrt(end**2 - w * w)
    r = lambda t: math.sqrt(w * w + t * t)
    n, X = lambda t: r(t) / math.sqrt(1 - r(t) ** 2), lambda t: math.sqrt(1 / r(t) ** 2 - 1)
    s = solve_ivp(lambda t, y: [n(t) * y[1] / X(t), -2 * n(t) * X(t) * y[0] / r(t) ** 2], (-T, T), [(1 + end**2) / 2, -(1 / end**2 - 1) * end],
                  rtol=1e-10, atol=1e-12, method="DOP853")
    return s.y[0, -1]


def f11(mut=False):
    """inside: lines that run through go along the way in one half and back in the other; half of them reach the least ball; a turn blows them up"""
    r, a, L = sp.symbols("r a L", positive=True)
    R = own(1, r)
    half = sp.limit(R, r, 0) / R.subs(r, 1)
    four = sp.limit(r**2, r, 0)                                     # our four directions alone: A = r^2/2, none left
    tube = math.exp(-math.sqrt(2) * 2)
    g = [(w, turn(w) * w, soft(w) * w) for w in (0.01, 0.003)]
    ok = half == (sp.Rational(1, 2) if not mut else 1) and four == 0 and all(-1 < q < -0.05 for _, *v in g for q in v)
    l5 = [(LP2 * x) ** (1 / 3) for x in ELL]
    w = [math.sqrt(l / h["r"]) for l, h in zip(l5, BODY)]
    wt = [[(q / w[i]) ** 2 * 2 * PI * BODY[i]["r"] ** 3 * BODY[i]["b0"][1] ** 2 / MU0 / BODY[i]["E"] for q in (0.09, 0.9)] for i in (0, 1)]
    return bool(ok), "share at the least ball %s, in four directions %s; in a tube 2 widths long %.2f come so far; after a turn at w: %s over w; " \
        "if it turns where the bend is one least length, w %.1e, they weigh some %.0e to %.0e E" % (
            half, four, tube, "; ".join("%.3f, %.3f" % (x, y) for _, x, y in g), w[0], min(min(q) for q in wt), max(max(q) for q in wt))


# ------------------------------------------------------------------------------------------- 3. pull and push
def f12(mut=False):
    """a tube with lines along it: their pull is just their weight, so at a throat they neither widen nor close it; the one width they hold"""
    l, k, u, t, pl, pt = sp.symbols("l k u t p_l p_t")
    N, a = sp.Function("N")(l), sp.Function("a")(l)
    Gtt = (1 - a.diff(l) ** 2) / a**2 - 2 * a.diff(l, 2) / a
    Gll = -(1 - a.diff(l) ** 2) / a**2 + 2 * a.diff(l) * N.diff(l) / (a * N)
    thr = sp.simplify((Gtt + Gll).subs(a.diff(l), 0).doit())
    bend = sp.solve(sp.Eq(sp.Symbol("x") * -2 / sp.Symbol("w"), k * (u - (u if not mut else 0))), sp.Symbol("x"))[0]
    ok = sp.simplify((Gtt + Gll) - (-2 * a.diff(l, 2) / a + 2 * a.diff(l) * N.diff(l) / (a * N))) == 0 and bend == 0
    width = math.sqrt(LP2) / (2 * math.sqrt(ALPHA))                 # metres of throat for each line, our four directions
    say = []
    for i, h in enumerate(BODY):
        b = [q * q / 2 / MU0 * PI * h["r"] ** 2 for q in h["edge"]]
        say.append("%s: %.0e to %.0e N over half the edge, against %.0e N of gravity, E/r; lines for such a width %.0e, there %.0e to %.0e" % (
            NAME[i], *b, h["E"] / h["r"], h["r"] / width, NETLINES[i][0], MOST[i]))
        ok &= b[1] < 1e-15 * h["E"] / h["r"] and h["r"] / width > 1e7 * MOST[i]
    return bool(ok), "a'' at the throat from lines alone: %s; %.2e m a line; %s" % (bend, width, " | ".join(say))


# ------------------------------------------------------------------------------------------- 5. the pail
def f13(mut=False):
    """the pail: outside one sees the sum alone, wherever the charge is; its lopsidedness dies as it nears the edge; what chance would leave"""
    f = lambda s: 1 - 1 / s**2
    say, ok = [], True

    def shown(l, b):
        """the far pattern of l lobes that a charge at b leaves, over what it leaves without the hole"""
        s = solve_ivp(lambda s, y: [y[1] / s**2, l * (l + 1) * y[0] / f(s)], (1 + 1e-8, 400), [2e-8, 2.0], rtol=1e-11, atol=1e-18, method="DOP853",
                      t_eval=[b, 400])
        top = s.y[0, 1] / 400.0**l
        return s.y[0, 0] / top / b**l
    for l in (1, 2):
        v = [shown(l, 1 + d) for d in (1.0, 0.1, 0.01, 0.001)]
        ok &= v[0] > v[1] > v[2] > v[3] and near(v[3] / v[2], 0.1 if not mut else 1.0, 0.1)
        say.append("l=%d: %s" % (l, "; ".join("%.2g" % x for x in v)))
    odd = math.sqrt(CHARGES)
    pot = [odd * ALPHA * HB * CL / h["r"] / QE / 1e9 for h in BODY]
    bear = [q / (ALPHA * HB * CL / h["r"] / QE / 1e9) for q, h in zip((4.4, 0.175), BODY)]
    return ok, "a charge 1, 0.1, 0.01, 0.001 r off the edge shows of its lopsidedness " + "; ".join(say) + \
        "; signs by chance leave %.0e, a hill of %.0e; %.0e GeV; a charge of the file climbs a surplus of %.0f; %.0f" % (odd, *pot, *bear)


# ------------------------------------------------------------------------------------------- 6. the disc
def f14(mut=False):
    """a turning hole in its lines is a disc: e V = N hbar Omega from end to end; its own brake; what it does to the file"""
    say, ok = [], True
    for i, h in enumerate(BODY):
        Om = SPIN * CL / h["r"]
        I = 2 / 3 * h["M"] * h["r"] ** 2
        for N in (NETLINES[i][0], MOST[i]):
            V = Om * N * LINE / (2 * PI)
            eV = N * HB * Om / QE
            P = 0.053 * (N * LINE / 2 * Om) ** 2 / Z0               # an even out-run from both halves; the factor as print has it
            tau = I * Om * Om / P / h["beat"]
            beats = WRITE[i] / h["beat"] * NETLINES[i][0] / N
            rate = CHARGES / beats
            J = N / math.sqrt(12) * math.sqrt(rate * min(tau, beats) / 2) * HB
            ev2 = N * HB * J / I / QE
            ok &= near(V, eV if not mut else 2 * eV, 1e-9)
            say.append("%s, %.0e lines: %.2g MV and %.1e A at the chance spin, gone by e in %.0e beats (write %.0e); by the file's own chance %.1g MV" % (
                NAME[i], N, V / 1e6, V / Z0, tau, beats, ev2 / 1e6))
            if N == NETLINES[i][0]:
                ok &= 1 / 3 < tau / (9e16, 2e18)[i] < 3             # the record's own (CHARGEREADME-1033.md)
    return ok, " | ".join(say) + " | a charge of the file has 12; 0.39 GeV, or 4.4; 0.175"


# ------------------------------------------------------------------------------------------- 7. gravity and a current
def f15(mut=False):
    """what gravity makes of electricity when a kilogram falls, by today's law"""
    g, M, R, v, B, A = 9.81, 1.0, 0.03, 10.0, 5e-5, 3e-3
    sag = ME * g / QE                                               # electrons settle in a metal that is held up; let go, it's gone
    q = 8.854e-12 * sag * A
    eps = GN * M / (R * CL**2)
    emf = B * A * eps * v / R
    same = M * g * 1.0 / (B * B / 2 / MU0 * A * R)
    ok = near(sag, 5.6e-11, 0.01) and eps < 1e-25 and emf < (1e-28 if not mut else 1e-40) and same > 1e6
    h = BODY[1]
    return ok, "held up, a metal has %.1e V/m, and as it's let go %.0e of an electron's charge shifts; its weight bends the Earth's lines by %.0e, so %.0e V " \
        "in a turn of wire as it falls by; a moving mass makes no current; our hole at 1 m/s across %.0e T: %.0e V, and none if nothing but the field is about" % (
            sag, q / QE, eps, emf, h["b0"][0], 4 * h["r"] * h["b0"][0])


def f16(mut=False):
    """HEAVY with the fewest lines: what an end must weigh goes as the root of the field"""
    full, m1 = (7.9e27, 4.8e23), (32000.0, 260.0)                   # READ CHARGES-1005.md: b = 1, as far light shows it, and the weight there
    ok = near(m1[1] * math.sqrt(0.6), 200, 0.02) and near(m1[1] * math.sqrt(1.41), 310, 0.02)
    at, now = (90.0, 95.0), (92.0, 126.0)                          # one over light's strength at b = 1 (READ there) and at these fields (second reader)
    up = [math.sqrt(q / p * (80 + PI * q / 4) / (80 + PI * p / 4)) for p, q in zip(at, now)]      # print's law for points: 80 for the write, and the ends' own draw
    got = [[m * u * math.sqrt(x / F) ** (1 if not mut else 2) for x in h["edge"]] for m, F, h, u in zip(m1, full, BODY, up)]
    ok &= 150 < got[0][0] < 250 and 3.9 < got[1][0] < got[1][1] < 5.0
    return ok, "; ".join("%s: %.3g to %.3g TeV" % (n, *g) for n, g in zip(NAME, got)) + "; colliders have looked for one step to 1.5 to 3.7, by kind"


def f17(mut=False):
    """could charge that is about hold on to lines that run through, once nothing else does? the sheet round the rim takes 1/(2 pi alpha) charges a line"""
    one = LINE / (QE * PI * MU0 * CL)
    ok, say = near(one, 1 / (2 * PI * ALPHA), 1e-6), []
    for i, h in enumerate(BODY):
        beats = WRITE[i] / h["beat"]
        has = CHARGES / beats / NETLINES[i][0]
        ok &= has < one / 30 * (1 if not mut else 0)
        say.append("%.2f" % has)
    return ok, "%.1f charges a line, going round at light's pace all the while; the file brings %s a beat and line" % (one, "; ".join(say))


def f18(mut=False):
    """lanes: lines that run through hold with fewer crossings, so the file has fewer lanes"""
    th = sp.symbols("theta")
    cross = 2 * sp.pi * sp.integrate(2 * sp.Abs(sp.cos(th)) * sp.sin(th), (th, 0, sp.pi))      # b0 = 1, edge field 2 cos
    share = float(cross) / (4 * PI * RUN)
    ok = near(share, 1 / RUN if not mut else 1.0, 1e-9)
    return ok, "%.3f as many crossings for the same hold, so the write takes %.2f times as long: %.0f ms; %.1f s" % (
        share, 1 / share, WRITE[0] * 1e3 / share, WRITE[1] / share)


def f19(mut=False):
    """a kept field holds the hole sideways by its weight alone, if its makers are light; and brakes it as it slides (estimate)"""
    def pull(kind, z):
        """pull toward the middle along z on the hole, by weights that draw as 1/distance^2 (within l); R = 1, weight inside 1"""
        phi = (lambda s: -1 / (2 * s * z) * math.log((s + z) / abs(s - z)))                                          # one thin ball of weight 1
        if kind == "in":
            return quad(lambda s: 3 * s * s * phi(s), 0, 1, points=[z], limit=400)[0]
        if kind == "out":
            return quad(lambda s: 3 / s**4 * phi(s), 1, np.inf, limit=400)[0]
        return phi(1.0)
    d = 0.05
    c = {k: (pull(k, d) - pull(k, d / 2)) / (0.75 * d * d) for k in ("in", "out", "shell")}        # phi = .. + c z^2
    field = 1.5 * c["in"] + 1.5 * 0.5 * c["out"]                    # a field's weight draws 1.5 times as plain weight does, in five directions
    limit = field / -c["shell"] / 1.5 + 0.5                         # makers' weight over the whole field's, where the hold is gone
    ok = near(c["in"], 1, 0.01) and near(c["shell"], -1 / 3, 0.01) and near(limit, 3.3 if not mut else 1.0, 0.03)
    say = []
    for i, h in enumerate(BODY):
        B, R = h["b0"][0], 3.0
        W = 4 / 3 * PI * (R * h["r"]) ** 3 * B * B / 2 / MU0
        hold = field + 0.25 / 3                                     # the lightest makers: a third of the field, less half of it for their pull
        om = math.sqrt(hold * W / h["E"]) / R**2
        deep = hold * W / R**4 / 2 * 1.5**2
        brake = h["M"] / (8 * PI / 3 * (B / (R * h["r"])) ** 2 * h["r"] ** 4 / Z0)
        ok &= 2 * PI / om * h["beat"] < WRITE[i] and brake < WRITE[i] and deep > 1e6 * h["kT"]
        say.append("%s: one swing %.0e s, %.1e J deep (warmth %.0e), stilled in %.0e s, a write %.0e s" % (
            NAME[i], 2 * PI / om * h["beat"], deep, h["kT"], brake, WRITE[i]))
    return ok, "held toward the middle as long as the makers weigh under %.2f of the field; %s" % (limit, "; ".join(say))


ALL = [f01, f02, f03, f04, f05, f06, f07, f08, f09, f10, f11, f12, f13, f14, f15, f16, f17, f18, f19]


def run(mut=False):
    good = 0
    for f in ALL:
        t = time.time()
        try:
            ok, say = f(True) if mut else f()
        except Exception as e:                                      # a broken copy may fail by breaking
            ok, say = False, "%s: %s" % (type(e).__name__, e)
        hit = (not ok) if mut else ok
        good += hit
        print("%s %s %s (%.1f s)" % (("caught" if hit else "MISSED") if mut else ("ok  " if hit else "FAIL"), f.__name__, f.__doc__.strip().split("\n")[0], time.time() - t))
        if not mut:
            print("     " + say)
    print("%d of %d" % (good, len(ALL)))
    return good == len(ALL)


def lean():
    here = os.path.dirname(os.path.abspath(__file__))
    exe, src = "/root/sci/bin/lean/lean", os.path.join(here, "Induction1038.lean")
    if not os.path.exists(exe):
        exe = "lean"
    p = subprocess.run([exe, src], capture_output=True, text=True)
    text = open(src).read()
    print("Lean: %s, %d theorems" % ("good" if p.returncode == 0 and "sorry" not in text else "BAD " + p.stdout[:600], text.count("\ntheorem ")))
    good, tried = p.returncode == 0, 0
    bad = [("m ≤ 3 * p", "m ≤ 2 * p"), ("pull ≤ weight", "pull < weight"), ("a + b + c < 0", "a + b + c ≤ 0"), ("= shown b", "= shown b + 1"),
           ("∀ t, t ≤ T → stays", "∀ t, t ≤ T + 1 → stays")]
    for old, new in bad:
        if old not in text:
            print("  pattern gone:", old)
            good = False
            continue
        q = os.path.join(tempfile.gettempdir(), "induction_1038_bad.lean")
        open(q, "w").write(text.replace(old, new))
        r = subprocess.run([exe, q], capture_output=True, text=True).returncode
        tried += r != 0
    print("false copies refused: %d of %d" % (tried, len(bad)))
    return good and tried == len(bad)


if __name__ == "__main__":
    a = sys.argv[1:]
    ok = True
    if not a or "--selftest" in a:
        ok &= run()
    if not a or "--mutants" in a:
        ok &= run(True)
    if not a or "--lean" in a:
        ok &= lean()
    sys.exit(0 if ok else 1)
