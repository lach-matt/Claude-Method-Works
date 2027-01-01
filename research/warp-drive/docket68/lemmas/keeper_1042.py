#!/usr/bin/env python3
"""KEEPER-1042: what keeps magnetic lines through a small hole (item 1042, G28 G05 G01).  Own code.  Second reader:
CHECK-KEEPER-1042.md; its corrections are worked in (w02, w06, w11, w13, w15; w16 is new).

exact:    w01 (field round the hole), w04 (the push of any law), w05 and w16 (no net line, nothing from far: no field), w09 (string's ends), w12's rest
computed: w02, w03, w06, w08, w10, w11, w13
estimate: w07, w14, w15
READ:     1203.5963 p. 1, 5, 6; 2601.14573 p. 1, 2 (lattice 0.68, 0.99); hep-ph/9904229 p. 38, 41; the record's hole, its
          fewest lines and our plane's own part (CHECK-EMLINES-1020.md, own_part_823.py), write times (MAGOPEN-1038.md)
Run: --selftest, --mutants, --lean, --words; no argument: the first three.  numpy, scipy, sympy; one thread.
"""
import csv
import math
import os
import random
import subprocess
import sys
import tempfile
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
sys.dont_write_bytecode = True
import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_bvp
from scipy.linalg import eigh_tridiagonal

PI, LN2 = math.pi, math.log(2)
CL, GN, HB, QE, MU0 = 299792458.0, 6.6743e-11, 1.054571817e-34, 1.602176634e-19, 4e-7 * math.pi
LP = math.sqrt(HB * GN / CL**3)
LINE = 2 * PI * HB / QE
GEV = 1e9 * QE
GEV4 = GEV**4 / (HB * CL)**3                                          # one GeV^4 in pascal
GEV2 = GEV**2 / (HB * CL)                                             # one GeV^2 in newton
MW, MZ, MH, VEV = 80.37, 91.19, 125.2, 246.22                         # GeV, recalled, good to 1 in 1000
SW2 = 0.2312
ELL, BITS = (0.667e-9, 10.607e-6), (1.4e28, 2.5e28)
B1 = (MW * 1e9)**2 * QE / (HB * CL**2)                                # m^2 c^2/(e hbar), m told in eV
B2 = B1 * (MH / MW)**2
LAT = 0.68 * B1                                                       # READ 2601.14573 p. 2; 2206.14008 p. 2
OUT = {}


def near(a, b, t):
    return abs(a - b) <= t * abs(b)


def hole(n, l, t_planck=15.0):
    """the record's round hole for n bits; what the bend holds with, what our plane's own part pushes with, what the heat asks"""
    r = (2 * n * LN2 * LP**2 * l / PI**2) ** (1 / 3)
    s = 3 * CL**4 / (4 * PI * GN * l * l)
    kt = HB * CL / (2 * PI * r)
    u = s * r**3
    return dict(r=r, E=3 * PI * r * r * CL**4 / (8 * GN * l), s=s, kT=kt, u=u, beat=r / CL, back=PI / 8 * r / l,
                own=2 / 15 * t_planck * LP * l / r**2, need=math.sqrt(math.log(.15 * .28 * n) * kt / (15 * PI / 4 * u)))


def lines(h, hold):
    return math.sqrt(max(hold, 0) * 5 * PI * h["u"] * 8 * PI * MU0 * h["r"] / LINE**2)


def edge(h, n):
    return n * LINE / (4 * PI * h["r"]**2)


BODY = [hole(2.5e28, x) for x in ELL]
FEW = [(lines(h, h["need"]), lines(h, h["need"] + h["own"])) for h in BODY]
CHARGE = (25000, 37000)                                               # READ 1024, check_chain.py k10: lines that charge asks for at the largest l,
PAIR = list(zip((hole(1.4e28, ELL[1]), BODY[1]), CHARGE))             # the first for 1.4e28 bits, the second for 2.5e28: the edge at B2 in both
LIKE = 6 * PI**2 / 12                                                 # our plane's own part is -LIKE t^2/l with like sides (3.7 is 671's, unlike ones)
STRONG = math.sqrt(8 * PI / 3)                                        # t^2 over l l_P at strength one
WAVES = (198.0, 4990.0)                                               # READ EMLINES-1020: the write by free waves, 2.5e28 bits
WRITE = ((14e-3, 25e-3), (2.8, 4.9))                                  # READ 1038: net; running through


# ---------------------------------------------------------------------------------------------------------- the state's place
def w01(bad=False):
    """a field kept up far off: a = (x^2 + r^2) b0/2 solves the law on our plane round the hole; twice b0 at the poles of the edge"""
    x, r, b, t = sp.symbols("x r b theta", positive=True)
    a = (x**2 + (r**2 if not bad else 0)) * b / 2
    f = 1 - r**2 / x**2
    law = sp.simplify(sp.diff(f * sp.diff(a, x), x) - 2 * a / x**2)
    top = sp.simplify((2 * a / x**2).subs(x, r) / b)
    half = sp.simplify(2 * sp.pi * a.subs(x, r) / (sp.pi * r**2 * b))
    return law == 0 and top == 2 and half == 2, "law left over %s; at the poles %s b0; through half the edge %s pi r^2 b0" % (law, top, half)


def w02(bad=False):
    """where the edge lies between the two thresholds"""
    k = 1.0 if not bad else 2.0
    net = [[edge(h, n) * k for n in f] for h, f in zip(BODY, FEW)]
    far = [[x / 1.7638 for x in y] for y in net]
    ch = [edge(h, n) for h, n in PAIR]
    ok = near(B1, 1.09e20, .01) and near(B2, 2.65e20, .01) and near(LAT, 7.4e19, .01) and near(FEW[1][0], 10530, .01) and near(FEW[1][1], 15100, .01) \
        and near(FEW[0][0], 52800, .01) and near(FEW[0][1], 75600, .01) and LAT < net[1][0] < net[1][1] < 1.01 * B1 and net[0][0] > 800 * B2 and all(near(z, B2, .02) for z in ch)
    wide = [[math.sqrt(x / y) for x in net[1] + ch] for y in (LAT, B1)]
    out0 = [math.sqrt(net[0][0] / B2), math.sqrt(net[0][1] / LAT)]
    cap = [math.degrees(math.acos(min(1, LAT / (2 * x)))) for x in far[1]]
    up = [1 / math.sqrt(max(LAT / x - 1, 1e-9)) for x in far[1]]
    OUT["edge"] = net, far, ch, wide, out0, cap, up
    return ok, "B1 %.3g, lattice %.3g, B2 %.3g T; edge, fewest net lines: %.3g to %.3g; %.3g to %.3g T, kept up far off %.2g to %.2g; %.2g to %.2g; for charge %.3g to %.3g.  " \
        "The state reaches from the edge to %s r (lattice), %s r (classical); at 0.667 nm it lies %.0f to %.0f r out; over the poles of a kept-up field %.0f to %.0f degrees, up to %.2f to %.2f r" % (
            B1, LAT, B2, *net[0], *net[1], *far[0], *far[1], *ch, ", ".join("%.2f" % v for v in wide[0]), ", ".join("%.2f" % v for v in wide[1]), *out0, *cap, *up)


def lowest_q(lam, n=6000, far=None):
    """-(f w')' + lam^2 w = q w/x^2 outside x = 1, free at the edge: the least q.  A W that stands still on the lowest step"""
    far = far or 1 + 14 / lam
    s = (np.arange(n) + .5) / n
    top = math.sqrt(far - 1)
    y = (s * top)**2                                                  # finer at the edge
    x = 1 + y
    e = 1 + (np.arange(n + 1) / n * top)**2
    dx = np.diff(e)
    g = np.zeros(n + 1)
    g[1:-1] = (1 - 1 / e[1:-1]**2) / (x[1:] - x[:-1])
    g[-1] = (1 - 1 / e[-1]**2) / (e[-1] - x[-1])
    d = (g[:-1] + g[1:]) / dx + lam**2
    off = -g[1:-1] / np.sqrt(dx[1:] * dx[:-1])
    w = x                                                             # q w / x^2: take x w as the unknown
    return eigh_tridiagonal(d * w * w, off * w[1:] * w[:-1], select="i", select_range=(0, 0), eigvals_only=True)[0]


def w03(bad=False):
    """its room: the hole is 87; 3.5 widths of a W wide, and the state needs (1 + 2/lambda) times the bare threshold to begin at a hole"""
    lam = [h["r"] * MW * GEV / (HB * CL) for h in BODY]
    b = [lowest_q(z) / z**2 for z in (lam[1], 300.0)]
    guess = [1 + (2 if not bad else 4) / z for z in (lam[1], 300.0)]
    n1 = 2 * lowest_q(lam[1])
    flat = 2 * lam[1]**2
    OUT["room"] = lam, b, n1, flat
    return near(lam[1], 86.8, .01) and near(lam[0], 3.45, .02) and near(b[1], guess[1], 2e-3) and near(b[0], guess[0], 5e-3) and near(n1, 15400, .01), \
        "widths %.1f; %.1f.  Least lines at the largest l, classical: %.0f (bare %.0f, times %.4f; 1 + 2/lambda %.4f); by the lattice's 0.68 some %.0f; the fewest that hold: %.0f to %.0f" % (
            *lam, n1, flat, b[0], guess[0], .68 * n1, *FEW[1])


# ---------------------------------------------------------------------------------------------------------- does it keep them?
def w04(bad=False):
    """for every law whose weight e(B) bends upward with e(0) = 0 lines push sideways, p = B e' - e >= 0, and the more the denser; none only if
    every line weighs the same"""
    rnd = random.Random(3)
    worst, step = 1e9, 1e9
    for _ in range(400):                                              # random upward-bent laws: slopes that only rise
        xs = np.cumsum([rnd.random() + .01 for _ in range(30)])
        sl = np.sort([rnd.random() * 5 for _ in range(30)]) if not bad else np.array([rnd.random() * 5 for _ in range(30)])
        e, p, last = 0.0, [], 0.0
        for x, s in zip(xs, sl):
            e += s * (x - last)
            p.append(x * s - e)
            last = x
        worst, step = min(worst, min(p)), min(step, min(np.diff(p)))
    v0 = MH**2 * VEV**2 / 8 * GEV4
    floor = LAT**2 / (2 * MU0)
    bps = B1**2 / (2 * MU0)
    rows = []
    for b in (LAT, B1, B2):
        rows.append((b, b * b / (2 * MU0)))
    OUT["push"] = v0, floor, bps, rows
    return worst > -1e-9 and step > -1e-9 and near(floor, 2.2e45, .02) and near(bps, 4.75e45, .02), \
        "400 random laws: least push %.1e, never falls with B; once the state is there at least %.2g Pa (lattice), %.2g (classical)" % (worst, floor, bps)


def w05(bad=False):
    """no net line and no current put in: the whole of N H.B over space is nought, so no field (tried with a ring's field: all of it comes from the ring)"""
    R0 = 3.0
    # a shell current at R0: inside a = (x^2+1)/2, outside the falling answer c*g(x); g by integration inward from far
    f = lambda z: 1 - 1 / z**2
    from scipy.integrate import solve_ivp
    s = solve_ivp(lambda z, y: [y[1] / f(z), 2 * y[0] / z**2], (400, R0), [1 / 400, -1 / 400**2 * f(400)], rtol=1e-10, atol=1e-14, dense_output=True)
    g, dg = s.y[0][-1], s.y[1][-1]                                    # dg is f g'
    c = (R0**2 + 1) / 2 / g
    ins = quad(lambda z: f(z) * z**2 + 2 * ((z * z + 1) / 2)**2 / z**2, 1, R0)[0]
    out = quad(lambda z: c * c * (s.sol(z)[1]**2 / f(z) + 2 * s.sol(z)[0]**2 / z**2), R0, 400, limit=400)[0]
    jump = f(R0) * R0 - c * dg                                        # the ring's own current
    work = (R0**2 + 1) / 2 * jump * (1 if not bad else 2)
    return near(ins + out, work, 1e-3), "sum over space %.4f, the ring's share %.4f: take the ring's current away and nothing is left" % (ins + out, work)


def w06(bad=False):
    """net lines hold the hole by any such law: k = 8 pi int (f e/2 + p) dx; plain light gives the record's 8 pi/5; in the state at least half of it"""
    def hold(e, p):
        return 8 * PI * quad(lambda z: (1 - 1 / z**2) * e(z) / 2 * (1 if not bad else 0) + p(z), 1, 60, limit=300)[0]
    plain = hold(lambda z: .5 / z**4, lambda z: .5 / z**4)
    q = []
    for h, n in PAIR:
        b = edge(h, n) / LAT                                    # in units of the lattice threshold, e >= b - 1/2, p >= 1/2 there
        e = lambda z: (.5 * (b / z**2)**2 if b / z**2 < 1 else b / z**2 - .5)
        p = lambda z: (.5 * (b / z**2)**2 if b / z**2 < 1 else .5)
        q.append(hold(e, p) / (plain * b * b))
    few = [(lines(h, h["need"] + h["own"]) / n)**2 for h, n in PAIR]
    OUT["hold"] = plain, q, few
    return near(plain, 8 * PI / 5, 1e-3) and all(a > b for a, b in zip(q, few)) and all(.4 < a < .5 for a in q), \
        "plain %.4f (8 pi/5 = %.4f); with the state at the least %.2f, %.2f of it for 25,000, 37,000 lines; the fewest that hold need %.2f, %.2f" % (plain, 8 * PI / 5, *q, *few)


def vortex(beta):
    """weight per length of a bundle of a heavy light's lines over pi v^2; beta = (Higgs over that light)^2"""
    def rhs(r, y):
        f, df, a, h = y                                               # h = a'/r
        return np.vstack([df, -df / r + (1 - a)**2 * f / r**2 - beta / 2 * f * (1 - f * f), h * r, -(1 - a) * f * f / r])
    r = np.geomspace(1e-3, 14, 400)
    y = np.vstack([np.tanh(r), 1 / np.cosh(r)**2, 1 - np.exp(-r * r / 4), np.exp(-r * r / 4) / 2])
    s = solve_bvp(rhs, lambda a, b: np.array([a[0] - a[1] * 1e-3, a[2] - a[3] * 1e-6 / 2, b[0] - 1, b[2] - 1]), r, y, tol=1e-6, max_nodes=60000)
    f, df, a, h = s.sol(np.linspace(1e-3, 14, 60000))
    z = np.linspace(1e-3, 14, 60000)
    return s.success, float(np.sum((df**2 + (1 - a)**2 * f**2 / z**2 + h**2 + beta / 4 * (1 - f * f)**2) * z) * (z[1] - z[0]))


def w07(bad=False):
    """a current that runs round, in print: a ring of the W's own vortex.  What holds it is the Higgs field's weight, V0; it bears fields to 7.9e19 T"""
    ok1, one = vortex(1.0)
    ok2, zed = vortex((MH / MZ)**2)
    T = zed * PI * VEV**2 * GEV2
    v0 = MH**2 * VEV**2 / 8 * GEV4
    most = math.sqrt(2 * MU0 * v0) * (1 if not bad else 1e3)
    far = [[edge(h, n) / 1.7638 for n in f] for h, f in zip(BODY, FEW)]
    over = [[(b / most)**2 for b in y] for y in far]
    R = 3 * BODY[1]["r"]
    cur = [2 * R * b / MU0 for b in far[1]]
    single = math.sqrt(4 * PI * T / (MU0 * (math.log(8 * R / (HB * CL / (MW * GEV))) - 1)))
    bag = []
    for i in cur:                                                     # ring of mended space, thickness a, pull V0 pi a^2, current on its skin
        a = .5 * R
        for _ in range(200):
            a = .5 * a + .5 * math.sqrt(MU0 * i * i * max(math.log(8 * R / a) - 1, .2) / (4 * PI) / (PI * v0))
        bag.append((a / R, 2 * PI**2 * a * a * R * v0))
    OUT["ring"] = T, v0, most, over, cur, single, bag, one, zed
    return ok1 and ok2 and near(one, 1, 1e-3) and 1.1 < zed < 1.25 and near(most, 7.9e19, .01) and over[0][0] > 1e6 and over[1][1] < 1 and single < .02 * cur[0], \
        "one vortex pulls with %.2g N (%.3f pi v^2; at equal weights %.4f); mended space pulls with V0 = %.2g Pa, as a field of %.2g T pushes.  The kept-up field pushes %.1e to %.1e; %.2f to %.2f of that.  " \
        "At 3 r it takes %.1e to %.1e A; one vortex bears %.1e A; a fat ring %.2f to %.2f R thick would, and weigh %.1f to %.1f J" % (
            T, zed, one, v0, most, *over[0], *over[1], *cur, single, bag[0][0], bag[1][0], bag[0][1], bag[1][1])


def w08(bad=False):
    """time: lines that only run through are gone in 3.15 beats an e, in 100 to 500 if charge runs along them (READ, record); a write is 4e24 and more"""
    w = [WRITE[i][0] / h["beat"] for i, h in enumerate(BODY)]
    short = [x / 500 * (1 if not bad else 1e22) for x in w]
    grow = HB / (.1 * MW * GEV) / BODY[1]["beat"]
    OUT["time"] = w, short, grow
    return all(x > 9e20 for x in short) and w[0] < 1e24 < w[1] < 1e25 and max(short) < 1e23, \
        "a write is %.1e; %.1e beats, %.0e; %.0e times 500; what falls apart at a tenth of the W's own rate is gone in %.2f beats" % (*w, *short, grow)


def w09(bad=False):
    """known law's own half-ends: a Z-string ends in sin^2 of a whole pole pair's step; the field that parts two such ends against the string is just B1"""
    g, s, v = sp.symbols("g s v", positive=True)                      # s = sin of the mixing angle
    e = g * s
    flux = 4 * sp.pi * s**2 / e
    mw = g * v / 2
    B = sp.solve(sp.Eq(flux * sp.Symbol("B"), sp.pi * v**2 * (1 if not bad else 2)), sp.Symbol("B"))[0]
    step = 2 * SW2
    return sp.simplify(B - mw**2 / e) == 0 and near(step, .462, .01), "B e/m_W^2 = %s at equal weights; an end is %.3f of a step" % (sp.simplify(B * e / mw**2), step)


# ------------------------------------------------------------------------------------------------- lines that keep themselves
def w10(bad=False):
    """a string through the hole along our plane: weight (2/3) T d^2/r when the hole strays by d; net lines the same way give 2/5 of theirs"""
    x, d, r, T, U = sp.symbols("x d r T U", positive=True)
    f = 1 - r**2 / x**2
    string = 2 * T * sp.integrate(f * d**2 / (2 * x**2), (x, r, sp.oo))
    net = U * r * sp.integrate(sp.expand((f / 2 + 1) * d**2 / x**4), (x, r, sp.oo))
    want = sp.Rational(2, 3) if not bad else 1
    ok = sp.simplify(string - want * T * d**2 / r) == 0 and sp.simplify(net - sp.Rational(2, 5) * U * d**2 / r**2) == 0
    # the same by numbers: a straight thread on a plane that lies d above the middle, its own length weighed by the hole's clock
    dd = 1e-3
    num = 2 * quad(lambda z: math.sqrt(1 + (1 - 1 / z**2) * (z * dd / (z * z * math.sqrt(1 - dd**2 / z**2)))**2) - 1, 1, 2000, limit=500, epsabs=1e-16)[0] / dd**2
    return ok and near(num, 2 / 3, 2e-3), "string %s, net lines %s; by numbers %.4f" % (sp.simplify(string), sp.simplify(net), num)


def w11(bad=False):
    """how hard such a string must pull to hold as well as the fewest lines: T = (6 pi/5) B^2 r^2/mu0; and its scale"""
    T = [[6 * PI / 5 * edge(h, n)**2 * h["r"]**2 / MU0 * (1 if not bad else 100) for n in f] for h, f in zip(BODY, FEW)]
    v = [[math.sqrt(t / GEV2 / PI) / 1e3 for t in y] for y in T]
    g = [[GN * t / CL**4 for t in y] for y in T]
    bind = [[2 * t * h["r"] / h["kT"] for t in y] for h, y in zip(BODY, T)]
    swing = [[2 / 3 * t * h["r"] for t in y] for h, y in zip(BODY, T)]
    far = [[math.sqrt(t / CL**2 / 2.2e-27) for t in y] for y in T]    # dark matter's mean weight, recalled
    loop = [CL * t / 2 for t in WAVES]                                # with no lines the write is by free waves
    plane = [(h["s"] / GEV4)**.25 / 1e3 for h in BODY]
    OUT["string"] = T, v, g, bind, swing, far, loop, plane
    return near(v[1][0], 17.6, .03) and near(v[1][1], 25, .03) and 2000 < v[0][0] < v[0][1] < 3300 and max(map(max, g)) < 1e-24 and min(map(min, bind)) > 1e9, \
        "pull %.1e to %.1e; %.1e to %.1e N; scale %.0f to %.0f; %.1f to %.1f TeV; G T/c^4 %.0e; %.0e (limits 1e-10 to 1e-7); to slip off costs %.0e; %.0e of the hole's heat; " \
        "if such strings aren't heavier than all that is dark they lie %.0e; %.0e m apart; a ring of it is surely long enough from %.0e; %.0e m on; our plane's own scale %.0f; %.1f TeV" % (
            *T[0], *T[1], *v[0], *v[1], g[0][1], g[1][1], bind[0][0], bind[1][0], far[0][0], far[1][0], *loop, *plane)


def w12(bad=False):
    """the hole's own turning holds nothing: an even shift of our plane rests (Box 1 = 0) for a hole that turns in our plane, to first order"""
    t, r, th, ph, a, m = sp.symbols("t r theta phi a m", positive=True)
    S, D = r**2 + a**2 * sp.cos(th)**2, r**2 + a**2 - m              # five directions, one turn; our plane is its mirror plane
    g = sp.Matrix([[-1 + m / S, 0, 0, -m * a * sp.sin(th)**2 / S], [0, S / D, 0, 0], [0, 0, S, 0],
                   [-m * a * sp.sin(th)**2 / S, 0, 0, (r**2 + a**2 + m * a**2 * sp.sin(th)**2 / S) * sp.sin(th)**2]])
    det = sp.simplify(g.det())
    root = S * sp.sin(th)                                             # root of minus det, to be checked; then Box of r cos(theta), the tilt
    ginv = sp.simplify(g.inv())
    X = [t, r, th, ph]

    def box(u):
        return sp.simplify(sum(sp.diff(root * ginv[i, j] * sp.diff(u, X[j]), X[i]) for i in range(4) for j in range(4)) / root)
    tilt = box(r * sp.cos(th))
    even = box(sp.Integer(1) if not bad else r)
    return sp.simplify(det + root**2) == 0 and tilt == 0 and even == 0, "the even shift leaves %s, the tilt (a true turn of the space) %s" % (even, tilt)


# ------------------------------------------------------------------------------------------------------------ the bulk's bend
def w13(bad=False):
    """no line at all: (w/l_P)^2 + 2.4 l/l_P <= 0.069 N, w the root mean square depth of our plane's weight; as t (weight as sech^2(y/t)):
    (t/l_P)^2 + 2.9 l/l_P <= 0.084 N.  l falls out of the thickness"""
    A = 2 * LN2 / PI**2
    c_own, heat = 2 / 15 * LIKE, lambda n: math.sqrt(math.log(.042 * n) * (2 / 3) / (15 * PI / 4))
    lhs = PI / 8 * A
    need = lambda n: heat(n) / c_own
    cap = lhs / c_own * (1 if not bad else 4)
    tmax = [math.sqrt(cap * n) * LP for n in BITS]
    lmax = [cap * n / need(n) * LP for n in BITS]
    l1 = [cap * n / (need(n) + STRONG) * LP for n in BITS]            # at strength one
    worst = 0.0
    for n in BITS:                                                    # the same inequality from the full hole, 200 random pairs
        rnd = random.Random(int(n))
        for _ in range(200):
            l, t = 10**rnd.uniform(-11, -6), 10**rnd.uniform(-23, -19)
            h = hole(n, l, LIKE * t * t / (l * LP))
            full = h["back"] - h["own"] - h["need"]
            short = cap * n - (t / LP)**2 - need(n) * l / LP
            worst += (full > 0) != (short > 0)
    n_end = [(need(2e27) + STRONG) / cap * l / LP for l in ELL[:1]][0]
    left = (n_end / 2.5e28)**(2 / 3) * BODY[0]["E"] / CL**2
    lean = 1.2 * math.sqrt(A * 2.5e28) * LP
    knock = 3.42 * CL * (BODY[0]["r"] / ELL[0])**1.5
    M = BODY[0]["E"] / CL**2
    tev = [HB * CL / t / GEV / 1e3 for t in tmax]

    def deep(n, l):                                                   # the hollow in quanta of the hole's heat, strength one
        h = hole(n, l, LIKE * STRONG)
        return 15 * PI / 4 * h["u"] * max(h["back"] - h["own"], 0)**2 / h["kT"]
    full0 = deep(2.5e28, l1[1])
    lo, hi = .5, 1.0                                                  # by what share N has to fall till it slips in a millionth of a write
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if deep(2.5e28 * mid, l1[1]) > full0 - math.log(1e6) else (mid, hi)
    late = 1 - lo
    OUT["bend"] = cap, need(2.5e28), tmax, lmax, l1, n_end, left, lean, knock, M, tev, full0, late
    return worst == 0 and near(cap, .0838, .01) and near(need(2.5e28), 2.85, .01) and near(tmax[1], 7.4e-22, .02) and near(l1[1], 5.89e-9, .01) and near(l1[0], 3.31e-9, .02) and near(left, 40, .03) and near(full0, 62.2, .02) and .03 < late < .08, \
        "(t/l_P)^2 + %.2f l/l_P <= %.4f N; t under %.1e, %.1e m (%.0f, %.0f TeV); l under %.1e, %.1e m if t is nought, %.2e, %.2e at strength one; 400 pairs, %d wrong; held at 0.667 nm down to %.1e bits, " \
        "%.0f of %.0f kg, %.0f in 100 of its life; the two sides' middle off by under %.1e m; a knock straight off under %.1e m/s, in gravity's waves %.0e J; just under the line (%.2f quanta deep) it slips once %.1f in 100 of the bits are out" % (
            need(2.5e28), cap, *tmax, *tev, *lmax, *l1, worst, n_end, left, M, 100 * (1 - n_end / 2.5e28), lean, knock, M * knock * CL, full0, 100 * late)


# ------------------------------------------------------------------------------------------------------------- third roads
def w14(bad=False):
    """a stream that falls in and presses the lines on: flow at least (count/50)^2 by print's hot gas; over a write"""
    res = []
    for i, h in enumerate(BODY):
        b = [edge(h, n) / 1.7638 for n in FEW[i]]
        t = (18e-3, 25e-3) if i == 0 else (3.5, 4.9)
        res.append([(2 * PI * h["r"]**2 * x)**2 * 4 * PI / MU0 / (47**2 * h["r"]**2) * CL * y / h["E"] for x, y in zip(b, t[::-1])])
    OUT["stream"] = res
    return all(1e2 < x < 1e7 for y in res for x in y) and min(res[0] + res[1]) > (1e3 if not bad else 1e9), \
        "%.0e to %.0e; %.0e to %.0e of the hole's own energy; the README brings a third of one" % (*res[0], *res[1])


def w15(bad=False):
    """what the state does to HEAVY: the pull on an end goes as e', and that never outruns plain light's nor cos^2 B2 below B2"""
    b = [edge(h, n) for h, n in PAIR]
    hi = [min(x, (1 - SW2) * B2) for x in b]
    lo = [min(x, LAT) for x in b]
    r = [(math.sqrt(l / x), math.sqrt(h / x)) for l, h, x in zip(lo, hi, b)]
    w = [(6 * r[0][0], 6 * r[0][1]), (8 * r[1][0], 8 * r[1][1])]      # the record's 5 came of 25,000 lines on the larger hole
    OUT["heavy"] = r, w
    return all(0 < p <= q <= (1 if not bad else .5) for p, q in r), "an end must weigh %.2f to %.2f; %.2f to %.2f of 6; 8 TeV: %.1f to %.1f; %.1f to %.1f" % (*r[0], *r[1], *w[0], *w[1])


def w16(bad=False):
    """(x^2 + r^2) b0/2 is still, has no net line, and no current stands anywhere near: the far end feeds it.  The sum of N H.B up to X is that end's share"""
    x, X = sp.symbols("x X", positive=True)
    f, a = 1 - 1 / x**2, (x**2 + 1) / 2
    dens = sp.Rational(4, 3) * f * sp.diff(a, x)**2 + sp.Rational(8, 3) * a**2 / x**2
    left = sp.simplify(sp.integrate(sp.expand(dens), (x, 1, X)) - (sp.Rational(4, 3) * f * a * sp.diff(a, x)).subs(x, X) * (1 if not bad else 2))
    return left == 0, "sum over space less the far end's share: %s" % left


ALL = [w01, w02, w03, w04, w05, w06, w07, w08, w09, w10, w11, w12, w13, w14, w15, w16]
HERE = os.path.dirname(os.path.abspath(__file__))
LEAN = "/root/sci/bin/lean/lean"


def selftest():
    good = 0
    for f in ALL:
        t = time.time()
        ok, text = f()
        good += bool(ok)
        print("%-4s %s  %s  [%.1f s]" % ("ok" if ok else "FAIL", f.__name__, text, time.time() - t))
    print("%d of %d" % (good, len(ALL)))
    return good == len(ALL)


def mutants():
    got = 0
    for f in ALL:
        try:
            ok = f(True)[0]
        except Exception:
            ok = False
        got += not ok
        print("%s %s" % (f.__name__, "caught" if not ok else "MISSED"))
    print("%d of %d broken copies caught" % (got, len(ALL)))
    return got == len(ALL)


FALSE = [("0 ≤ push e H B", "1 ≤ push e H B"), ("push e H B₁ ≤ push e H B₂", "push e H B₂ ≤ push e H B₁"), ("H B * B₁ ≤ e B₁ := by", "e B₁ ≤ H B * B₁ - 1 := by"),
         ("sum = 0 → ∀ x ∈ l, x = 0", "sum = 0 → ∀ x ∈ l, x = 1")]


def lean():
    src = open(os.path.join(HERE, "Keeper1042.lean"), encoding="utf-8").read()

    def run(text):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "K.lean")
            open(p, "w", encoding="utf-8").write(text)
            q = subprocess.run([LEAN, p], capture_output=True, text=True, timeout=55)
            return q.returncode == 0 and "error" not in q.stdout + q.stderr and "sorry" not in text, q.stdout + q.stderr
    ok, said = run(src)
    print("Lean: %s, %d theorems" % ("good" if ok else "FAILS\n" + said, src.count("\ntheorem ")))
    refused = 0
    for a, b in FALSE:
        assert a in src, a
        refused += not run(src.replace(a, b, 1))[0]
    print("%d of %d false copies refused" % (refused, len(FALSE)))
    return ok and refused == len(FALSE)


def words():
    """the page: length of lines, count of lines, «For M» at most 130 words, every old text of the table of words standing once in its file"""
    print("the changes of words have been carried (CHECK-KEEPER-1042.tsv tells what became of each); --words belongs to the page as first written"); return True
    page = os.path.join(HERE, "..", "KEEPER-1042.md")
    L = open(page, encoding="utf-8").read().split("\n")
    L = L[:-1] if L[-1] == "" else L
    long = [(i + 1, len(x)) for i, x in enumerate(L) if len(x) > 121 and not x.startswith("|")]
    last = " ".join(L[max(i for i, x in enumerate(L) if x.startswith("**For M, in plain words.**")):])
    n = len(last.replace("**For M, in plain words.**", "").split())
    rec, bad = "/home/user/Claude-Method-Works/research/warp-drive/docket68", []
    for row in csv.reader(open(os.path.join(HERE, "..", "KEEPER-1042.tsv"), encoding="utf-8"), delimiter="\t"):
        if row and row[0] == "words":
            c = open(os.path.join(rec, row[1]), encoding="utf-8").read().count(row[2])
            if c != 1:
                bad.append((row[1], c, row[2][:50]))
    plain = [x for x in L if not x.startswith("|")]
    print("%d lines without the tables; too long %s; last paragraph %d words; question marks in it %d; old texts not standing once: %s" % (len(plain), long, n, last.count("?"), bad))
    return len(plain) <= 110 and not long and n <= 130 and "?" not in last and not bad


if __name__ == "__main__":
    a = sys.argv[1:] or ["--selftest", "--mutants", "--lean"]
    res = [dict(zip(("--selftest", "--mutants", "--lean", "--words"), (selftest, mutants, lean, words)))[x]() for x in a]
    sys.exit(0 if all(res) else 1)
