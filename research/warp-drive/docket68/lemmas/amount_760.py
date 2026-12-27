#!/usr/bin/env python3
"""amount_760.py -- item 760, the amount: how much energy below nought the coin's throat takes, and what could give it.

Page: AMOUNT-760.md.  Own code; nothing of the record or of another helper is imported.
Units: lengths in r_h (a hole of the README's energy E), weights in E, a clock is r_h/c, hbar = c = 1. Round, 5D.
  E in hbar c/r_h is 3 ln2/(4 pi) N = 4.1e27.  Side i: f = 1 - M/r^2 + c/r^4.  The gate q = root of f at the throat.
EXACT here: A1 (one need by three clocks), A2 (books), A3 (light that meets light), A4 (lines and dust), B1's closed
  form in the cold limit, T1 to T3's laws in the cold limit, H2.
COMPUTED: B1's full run, B4, T1 to T4, T6, H1, H3.  ESTIMATE: B3, the numbers of T4 and T6.
READ in the record: N, sizes, reaches, writes, 4.0e27 quanta of 1.035 units (CHECK-758), r_h in l5 (HOLD-736), the counts
  of lines 3.4e13 (stiff plane) and 1.4e17, 3.6e18 (law of 676) (COLD-748, TENSION-750), ten kinds a line (HOLD-736).
  The bounce's place at a natural number, 4.4e-5 to 6.1e-5 (WHICH-742); its two clocks' powers (the bounce helper).
RECALLED: the vacuum of light in two dimensions on a bent line; light to W pairs, 80 pb; monopole ends turn waves back.
ASSUMED: a thin holder that light passes without touching; even streams; tracks counted as if spread round the sphere,
  though they lie on our plane.
Run: python3 amount_760.py [--selftest | --mutants]     (about 10 s; numpy, scipy, sympy)
"""
import math
import sys

import numpy as np
import sympy as sp
from scipy.integrate import cumulative_trapezoid, quad, solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from scipy.special import erf

PI, MUT, OUT = math.pi, None, []
NB, NQ, W1 = 2.5e28, 4.0e27, 1.035
E = 3 * math.log(2) / (4 * PI) * NB
RH, ELL, RL5 = (8.5e-18, 2.1e-16), (0.667e-9, 10.607e-6), 1.52e9          # metres; metres; r_h in l5
WRITE = {"large, charges": (3.7e25, 1), "small": (2.2e28, 0), "large": (9.3e28, 1)}       # clocks, size
TRACKS = {"stiff": (3.4e14, 3.4e14), "law of 676": (1.4e18, 3.6e19)}                      # lines times ten kinds


def say(s):
    OUT.append(s)


# ------------------------------------------------------------------ the two ways of counting
def a1():
    """one need by three clocks: own = 2a^2(q1+q2); by a far sky's clocks own x gate; on each ray own / gate"""
    rows = []
    for name, a, M1, M2, c in (("plain 1.41, start", 2**.5, 0, 1, 0), ("plain 1.41, half", 2**.5, .5, .5, 0),
                               ("claim C, start", .987, .694, 1.708, 1.107 * .987**4),
                               ("claim C, half", .987, 1.208, 1.215, 1.107 * .987**4),
                               ("cold, gate 0.1", 1, 2 - .02, 2 - .02, 1 - .01), ("cold, gate 1e-8", 1, 2, 2, None)):
        q1, q2 = [math.sqrt(1 - M / a**2 + c / a**4) if c is not None else 1e-8 for M in (M1, M2)]
        own = 2 * a * a * (q1 + q2)
        rows.append((name, own, own * q1, own * q2, own / q1, own / q2))
    # a smooth way, no thin holder: R = 1 - d + sqrt(l^2 + d^2) by the ruler, clocks e^A; three sums from Einstein's law
    l, d = np.linspace(-6, 6, 240001), .02
    R = 1 - d + np.sqrt(l * l + d * d)
    g = .1 + .9 * (1 - np.exp(-(R - 1)))                                        # the gate: 0.1 at the throat, 1 far off
    d1 = lambda y: np.gradient(y, l, edge_order=2)
    dens = 2 * R**2 * (d1(d1(R)) - d1(np.log(g)) * d1(R))                       # -(density + pull) x 2 pi^2 R^3, in E
    near = np.abs(l) < .08
    own, far, ray = [np.trapezoid(dens[near] * g[near]**k, l[near]) for k in (0, 1, -1)]
    lam = 1 / g * d1(R)                                                         # dR/d(affine) in far colours
    direct = np.trapezoid(2 * R**2 * d1(lam), l)
    allray = np.trapezoid(dens / g, l)
    if MUT == "clock":
        allray = np.trapezoid(dens, l)
    # the smooth holder: lines + dust, r'^2 = 1 - (a/r)^4 out to r_b, even clocks inside, gate q = root(1 - (a/r_b)^4)
    smooth = []
    for q in (1 - 1e-9, math.sin(1.025), .5, .1, .01):
        rb = (1 - q * q)**-.25 if q < 1 else 1e6
        x = lambda u: 1 / math.sqrt(math.cos(u))                                # cos u = 1/r^2
        own_s = 2 * quad(lambda u: 2 * PI**2 * x(u)**3 * (6 / x(u)**6) / (8 * PI) * (x(u)**3 / 2), 0,
                         math.acos(rb**-2))[0] * 8 / (3 * PI)
        smooth.append((q, own_s, 4 * math.asin(q), 4 * (1 - math.sqrt(1 - q * q)), own_s / q))
    for r in rows:
        say("  %s: own %.3g, by the far clocks %.2g and %.2g, on each ray %.2f and %.2f" % r)
    say("a smooth way with a gate of 0.1: own %.2f, far clocks %.3f, ray %.2f; whole ray %.4f, straight from light's "
        "path %.4f" % (own, far, ray, allray, direct))
    for z in smooth:
        say("  lines and dust (a = 1), gate %.3g: own %.3f (4 arcsin %.3f), as gravity counts %.4f, ray %.2f; each side "
            "weighs %.2f" % (*z, 2 * math.sqrt(1 - z[0]**2)))
    return abs(allray / direct - 1) < 2e-3 and own / far > 8 and \
        ray / own > 8 and abs(rows[1][4] - 8) < 1e-9 and max(abs(z[1] / z[2] - 1) for z in smooth) < 1e-6


def a4():
    """lines and dust, r'^2 = 1 - a^4/r^4, even clocks: in all just a field of one number, its energy turned round"""
    a, r, M, c = sp.symbols("a r M c", positive=True)
    p2 = 1 - a**4 / r**4; rpp = sp.diff(p2, r) / 2
    tt = sp.simplify(3 * (1 - p2) / r**2 - 3 * rpp / r); rr = sp.simplify(-3 * (1 - p2) / r**2)
    th = sp.simplify(2 * rpp / r - (1 - p2) / r**2)
    k = 3 * a**4 / r**6                                                         # the lines: k, -k, +k
    dust = [sp.simplify(z) for z in (tt - k, rr + k, th - k)]
    slope = sp.Symbol("s") / r**3                                               # a field that is one number, no source
    turned = [sp.simplify(z.subs(sp.Symbol("s")**2, 6 * a**4)) for z in (-slope**2 / 2, -slope**2 / 2, slope**2 / 2)]
    same = all(sp.simplify(x - y) == 0 for x, y in zip((tt, rr, th), turned))
    f = 1 - M / r**2 + c / r**4
    at = sp.simplify(sp.diff(f, r).subs(M, 2 * c / r**2))                       # dust rests where the clocks are even
    rate = sp.simplify((sp.diff(f, r, 2) / 2).subs(M, 2 * c / r**2).subs(c, a**4))
    if MUT == "dust":
        rate = rate * r**6
    say("what is left beside the lines: density %s, pushes %s, %s; the total is a turned field's slope: %s; a layer "
        "shakes at rate^2 = %s, not the same for all, so shaken layers cross" % (dust[0], dust[1], dust[2], same, rate))
    return dust == [-2 * k, 0, 0] and same and at == 0 and sp.simplify(rate - 4 * a**4 / r**6) == 0


# ------------------------------------------------------------------ claim D
def a2():
    """the breath's books, quantum by quantum, sides that weigh differently: exact for any grain"""
    c, n, w = 1.107, 400, 1 / 400
    q = [math.sqrt(1 - M + c) for M in (.694, 1.708)]                           # a = 1; the holder keeps q1 + q2
    start, sky = list(q), [1.0, 1.0]                                     # the README here; as much plain light there
    for _ in range(n):
        q1 = math.sqrt(q[0]**2 - w); q2 = q[0] + q[1] - q1                      # w goes in here
        out = q2**2 - q[1]**2; sky[0] -= w; sky[1] += out                       # and comes out there
        u = out if MUT != "sky" else w                                          # the same weight goes back from there
        if q2**2 <= u:
            return False                                                        # their gate shuts
        q2b = math.sqrt(q2**2 - u); q1b = q1 + q2 - q2b
        sky[1] -= u; sky[0] += q1b**2 - q1**2; q = [q1b, q2b]
    err = [abs(a - b) for a, b in zip(q, start)] + [abs(z - 1) for z in sky]
    say("the breath, sides of 0.694 and 1.708: after a whole README each way both mouths and both skies are off by %.0e "
        "at the most; what weighs 1 here weighs %.2f there" % (max(err), out / w))
    return max(err) < 1e-10


def a3():
    """two shells of light that meet at r: exact law f_after f_before = f_left f_right"""
    fS, u, w, r = sp.symbols("f u w r", positive=True)
    fN = (fS + u / r**2) * (fS - w / r**2) / fS
    if MUT == "meet":
        fN = fS + (u - w) / r**2
    wn, un = sp.simplify((fS + u / r**2 - fN) * r**2), sp.simplify((fN - fS + w / r**2) * r**2)
    ok = sp.simplify(wn - w * (1 + u / (r**2 * fS))) == 0 and sp.simplify(un - u * (1 - w / (r**2 * fS))) == 0
    say("light that meets light: the one going in gains %s, the one coming out loses as much (sum kept: %s)" % (
        sp.factor(wn - w), sp.simplify(wn + un - u - w) == 0))
    return bool(ok)


def stream(q, k, both=True):
    """two even matched streams on lines, thin holder at 1 without more push than density; returns far pace, far gate"""
    p = k * q**3
    mp, psip = 2 * p / q**2, 2 * p / q**4
    Q = 1 - q * q + (2 * psip * q * q - mp) / 2

    def rhs(u, y):
        r = 1 + q * math.sinh(u); dr = q * math.cosh(u); f = 1 - y[0] / r**2 + Q / r**4; e = math.exp(2 * y[1])
        return [2 * p / (e * f) * dr, 2 * p / (r * r * e * f * f) * dr]

    def shut(u, y):
        r = 1 + q * math.sinh(u)
        return 1 - y[0] / r**2 + Q / r**4 - 1e-3 * q * q
    shut.terminal = True
    s = solve_ivp(rhs, (0, math.asinh(40 / q)), [1 + Q - q * q, 0.], rtol=1e-9, atol=1e-13, events=shut)
    return (0, 0) if s.status else (p * math.exp(-2 * s.y[1, -1]), q * math.exp(-s.y[1, -1]))


FLOOR = 1.5 * (PI / 2)**(1 / 3)                                          # least own gate over the pace's cube root


def b1():
    """the light on its way sets a floor: own gate q = g + pi P/(4 g^2), g the far one; least 1.5 (pi P/2)^(1/3)"""
    rows = []
    for q in (.1, .01, .001):
        P, g = max(stream(q, k) for k in np.geomspace(.2, .9, 25))
        rows.append((q, P, q / P**(1 / 3), g / q))
    say("two matched streams, run in full: least gate over root3 of the pace %s; closed form %.4f; far gate over own "
        "%s, closed 0.667" % (", ".join("%.4f" % r[2] for r in rows), FLOOR, ", ".join("%.3f" % r[3] for r in rows)))
    for k, (T, s) in WRITE.items():
        q, g = FLOOR * T**(-1 / 3), FLOOR / 1.5 * T**(-1 / 3)
        clock = RH[s] / 2.998e8
        say("  %s: the holder's own %.1e E, ray 6 E, light on its way %.0e E, a passage takes %.0e clocks (%.0e s), "
            "blue by %.1e: %.2f of the bulk's limit; the match may slip by %.0e s; to get to 1e-13 E a write of %.0e "
            "s" % (
                k, 4 * q, 2 * g * g, PI / (2 * g), PI / (2 * g) * clock, 1 / g, W1 / g / RL5, 2 * q * q * T * clock,
                (4 * FLOOR / 1e-13)**3 * clock))
    want = FLOOR if MUT != "still" else 0.5
    return all(abs(r[2] / want - 1) < 2e-3 for r in rows) and abs(rows[-1][3] - 2 / 3) < .03


def b2():
    """how even: with D more over than back q1+q2 = 2q stays and q1-q2 = D/q, so q > root(D/2); own 2.83 root D"""
    rng = np.random.default_rng(5)
    q0, a = .01, 1.0
    D = 2 * q0**2 * .999
    q1 = q0 - D / (2 * q0)
    ok = q1 > 0 > q0 - 2 * q0**2 * 1.001 / (2 * q0)
    walks = [np.abs(np.cumsum(rng.choice((-1, 1), 40000))).max() / 200 for _ in range(200)]
    rows = {"one quantum": 1 / NQ, "by chance": np.mean(walks) / math.sqrt(NQ), "no return at all": 1.0}
    if MUT == "even":
        rows["by chance"] = 1 / NQ
    say("own energy by the match alone: " + "; ".join(
        "%s: %.0e E over, %.0e E" % (k, d, 4 * a * a * math.sqrt(d / 2)) for k, d in rows.items()))
    need = [4.5 * (PI / 2 / T)**(2 / 3) for T, _ in WRITE.values()]
    say("a match better than 1 part in %s buys nothing, for the light on its way sets the floor" % ", ".join(
        "%.0e" % (1 / n) for n in need))
    return ok and 3e-7 < 2.83 * math.sqrt(rows["by chance"]) < 6e-7 and 1e16 < 1 / need[0] < 1 / need[2] < 1e19


def b3():
    """light that hits the light coming back (estimate): W pairs, 80 pb, in a cold throat with nothing to shelter it"""
    al, cold = 1 / 137.036, {}
    for k, (T, s) in WRITE.items():
        g = FLOOR / 1.5 * T**(-1 / 3)
        met = NQ / T * PI / g
        ww = met * 80e-40 / (4 * PI * RH[s]**2)
        pair = 2 * W1 / g * .1973e-15 / RH[s]                                   # GeV, two quanta head on
        lined = met * 8 * PI * al**2 / (3.4e13 / 2) / (4 * PI)                  # W's reach cut to a track's width
        cold[k] = (met, pair, ww, lined)
        say("  %s: a quantum of the README meets %.0e on its way, at %.0e GeV a pair; W pairs %.0f times each; on plane "
            "lines that shelter it some %.0e" % (k, *cold[k]))
    for k, (T, _) in WRITE.items():
        hit = [NQ / T * 6 * 4 * PI * al**2 / (4 * W1**2) * z / (4 * PI) for z in (8.6, 48)]
        say("  gates near 1, %s: %.0e to %.0e of the README hit" % (k, *hit))
    lim = 1 if MUT != "shade" else 1e9
    return all(v[2] > lim and v[1] > 200 and v[3] < 1e-5 for v in cold.values())


def b4():
    """what the hill of one cold mouth throws back: light's easiest wave on our plane, l = 1"""
    out = {}
    for w in (.4, W1, 2 * W1):
        f = lambda r: (1 - 1 / r**2)**2
        V = lambda r: f(r) * (2 if MUT != "hill" else 40) / r**2
        s = solve_ivp(lambda x, y: [f(y[0]), y[2], (V(y[0]) - w * w) * y[1], y[4], (V(y[0]) - w * w) * y[3]], (0, 460),
                      [1 + 1e-3 * 2.5, 1, 0, 0, -w], rtol=1e-9, atol=1e-11)
        r, a, da, b, db = s.y[:, -1]
        psi, dps = a + 1j * b, da + 1j * db
        inn, back = (psi - dps / (1j * w)) / 2, (psi + dps / (1j * w)) / 2       # e^{-iwx} goes in
        out[w] = abs(back / inn)**2
    say("one cold hill throws back: " + ", ".join("%.2f units %.3f" % (k, v) for k, v in out.items()))
    return out[.4] > .5 and out[W1] < .06


# ------------------------------------------------------------------ the vacuum of charge that runs on the lines
def geo(q):
    Q = 1 - q * q
    M = 1 + Q - q * q
    return (lambda r: 1 - M / r**2 + Q / r**4), (lambda r: 2 * M / r**3 - 4 * Q / r**5)


def part(q, R, wt=0):
    """for a cold round throat, both sides out to R: the bend's own share, the light time, and int dr/f^2, per track"""
    f, fp = geo(q)
    r = lambda u: 1 + q * math.sinh(u)
    top = math.asinh((R - 1) / q)
    I = lambda g: 2 * quad(lambda u: g(r(u)) * q * math.cosh(u), 0, top, limit=400, epsabs=0, epsrel=1e-9,
                           points=[top / 4, top / 2])[0]
    sg = 1 if MUT != "sign" else -1
    bend = (sg * I(lambda x: x**-wt * (fp(x) / f(x))**2 + 2 * wt * x**(-wt - 1) * fp(x) / f(x))
            + 4 * R**-wt * fp(R) / f(R)) / (48 * PI)
    return bend, I(lambda x: 1 / f(x)), I(lambda x: x**-wt / f(x)**2)


def t1():
    """(a) lines off to two far skies: the sum on a ray is (1/48 pi) int (f'/f)^2, never below nought; 1/(12 q) cold"""
    x, e = sp.symbols("x e", positive=True)
    f = x**2 / (x**2 + 1)
    pull = (2 * sp.diff(f, x, 2) / f - (sp.diff(f, x) / f)**2) / (48 * sp.pi)
    cold = 2 * sp.integrate(sp.simplify(pull), (x, 0, sp.oo))
    rows = [(q, part(q, 2000.)[0], part(q, 2000., 2)[0], 1 / (12 * q)) for q in (.5, .1, .01, 1e-3)]
    say("(a) exactly shut (HOLD-736's case): %s a track; open at all: %s" % (cold, "; ".join(
        "gate %g: %+.3g (%+.3g weighted by the sphere; %.3g)" % r for r in rows)))
    # claim C's coin, sides unlike and each with more lines than weight
    a, c = .987, 1.107 * .987**4
    tot = 0
    q = [math.sqrt(1 - M / a**2 + c / a**4) for M in (.694, 1.708)]
    for M, k in ((.694, 1.0), (1.708, q[0] / q[1])):
        F, G = lambda r, M=M: 1 - M / r**2 + c / r**4, lambda r, M=M: 2 * M / r**3 - 4 * c / r**5
        tot += quad(lambda r: ((G(r) / F(r))**2 / r**2 + 4 / r**3 * G(r) / F(r)) / k, a, 60, limit=300)[0] / (48 * PI)
    say("    claim C's coin, weighted: %+.4f a track" % tot)
    return cold == -sp.Rational(1, 8) and all(r[1] > 0 and r[2] > 0 for r in rows) and \
        abs(rows[-1][1] / rows[-1][3] - 1) < .03


def t2():
    """(b) lines that end on a charge in each sky, R from the middle: waves turn back, one length L, -pi/(48 L^2)"""
    n = 1 if MUT != "ring" else 4
    tab = {}
    for q in (.1, 1e-2, 1e-4):
        for R in (1.2, 1.5, 2, 3, 10, 100):
            b, L, i = part(q, R)
            tab[q, R] = b - n * PI * i / (12 * L * L)
    line = lambda q: ", ".join("%g %+.2f" % (R, tab[q, R]) for R in (1.2, 1.5, 2, 3, 10, 100))
    say("(b) ends at R: " + "; ".join("gate %g: %s" % (q, line(q)) for q in (.1, 1e-2, 1e-4)))
    best = -tab[1e-4, 1.2]
    say("    so at the best some %.1f a track, however cold: %s of 4 E" % (best, ", ".join("%s %.0e, %.0e" % (
        k, best * v[0] / (4 * E), best * v[1] / (4 * E)) for k, v in TRACKS.items())))
    near = []
    for d in (.02, .01):                                                        # closer still: like two plates, as 1/d
        b, L, i = part(1e-4, 1 + d)
        near.append(-d * (b - n * PI * i / (12 * L * L)))
    say("    charges d r_h from the middle, d small: -%.3f/d a track; 3.6e19 tracks meet 4 E at d = %.0e, where "
        "the bulk's least length is %.0e" % (near[1], near[1] * 3.6e19 / (4 * E), 1 / RL5))
    return abs(near[0] / near[1] - 1) < .1 and tab[1e-4, 100] > 0 and \
        tab[1e-4, 1.5] > -.3 and abs(tab[1e-4, 1.2] / tab[1e-2, 1.2] - 1) < .05


def t3():
    """(c) a ring through two ways, or home by one sky: only a way slower than the way round gets any"""
    law = lambda s: 1 - 4 / (1 + s)**2                                   # s: the other way's light time over its own
    R, rows = 3.0, []
    for k in (1, 1.5, 3, 10):
        q1, q2 = 1e-4, 1e-4 * k
        A, B = part(q1, R), part(q2, R)
        L = A[1] + B[1] + 4
        m = 3 if MUT != "loop" else 12
        s1, s2 = A[0] - PI * A[2] / (m * L * L), B[0] - PI * B[2] / (m * L * L)
        rows.append((k, s1 * 12 * q1, law(1 / k), s2 * 12 * q2, law(k)))
    say("(c) ring through two ways, in units of 1/(12 gate): " + "; ".join(
        "second way %g times quicker: README's %+.2f (law %+.2f), the quicker %+.2f (%+.2f)" % r for r in rows))
    home = []
    for d in (0, 1e4, 3e4, 1e5):
        b, L, i = part(1e-4, R)
        home.append((d / L, (b - PI * i / (3 * (L + d)**2)) * 12e-4))
    say("    home by one sky, that way being x of the throat's light time: " + ", ".join(
        "%.2f: %+.2f" % h for h in home))
    s = sp.symbols("s", positive=True)
    both = sp.factor(1 - 4 / (1 + s)**2 + s * (1 - 4 * s**2 / (1 + s)**2))
    say("    both ways together: %s" % both)
    return all(r[3] > -.01 for r in rows) and rows[2][1] < -1 and abs(rows[2][1] - rows[2][2]) < .05 and \
        home[0][1] < -2.9 and home[-1][1] > 0


def t4():
    """what it holds if the lines close by a quick way: 4E + pi P/g^3 = c/4g; most P = c^3/(6912 pi E^2), g = c/24E"""
    out = {}
    for law_, cs in TRACKS.items():
        for k, (T, s) in WRITE.items():
            c = cs[s]; g = c / (24 * E); P = c**3 / (6912 * PI * E**2)          # hbar c/r_h a clock
            chk = (c / (4 * g) - 4 * E) * g**3 / PI
            gf = (PI / 2 / T)**(1 / 3)
            share = c / (4 * gf) / (6 * E)
            out[law_, k] = (g, E / P, T, share, 2 * g * g * E, abs(chk / P - 1))
            say("  %s, %s: gate %.0e, a README takes %.0e clocks against %.0e; %.0e of the need at claim D's floor; "
                "bears some %.0e units over at a time" % (law_, k, *out[law_, k][:5]))
    if MUT == "cube":
        return out["law of 676", "small"][1] < 2.2e28
    return all(v[5] < 1e-9 for v in out.values()) and out["law of 676", "large"][1] < 9.3e28 < \
        out["law of 676", "small"][1] and out["stiff", "large"][1] > 1e40


def t6():
    """a way back of light time L, by our sky or by the bulk: 4E + pi P/g^3 = (c/12g)(4/(1+x)^2 - 1), x = 2gL/pi < 1"""
    rows = {}
    for k, (T, s) in WRITE.items():
        P = E / T                                                           # the README's pace, both ways, hbar c/r_h
        far = lambda g: PI / (2 * g)                                            # the throat's own light time, in clocks
        gf = (PI / 2 / T)**(1 / 3)
        c_of = lambda g, L: (4 * E + PI * P / g**3) * 12 * g / max(4 / (1 + L / far(g))**2 - 1, 1e-300)
        gs = gf * np.geomspace(.05, 20, 4001)
        need = []
        for part_ in (0, .1, .5, 2.):                                       # L against the throat's time at the floor
            cs = [c_of(g, part_ * far(gf)) for g in gs if part_ * far(gf) < .999 * far(g)]
            need.append(min(cs))
        rows[k] = need
        say("  %s: the way back has to be under %.1e clocks, %.0e m, at the floor's gate; tracks asked for a way back "
            "of 0, 0.1, 0.5 and 2 of that: %s" % (k, far(gf), far(gf) * RH[s], ", ".join("%.1e" % n for n in need)))
    one, strings = 1.0, 3 * 3.6e9                                               # a bulk field's one round wave; ripples
    top = rows["large"][0]
    say("  what a bulk field that is one number brings: 1 track; ripples of 3.6e9 strings, three each: %.0e; short by "
        "%.0e and %.0e" % (strings, top / one, top / strings))
    d1 = lambda l: .5 + math.sqrt(.25 + l * (l + 2) / 4)                        # waves that turn round the sphere: heavy
    leak = [(rows_g)**(2 * d1(2) - 1) for rows_g in (1e-2, 4e-10)]
    say("  gravity's least wave turns twice round the sphere: it falls off as the gate to the power %.0f along the "
        "throat, %.0e and %.0e at gates of 1e-2 and 4e-10" % (2 * d1(2) - 1, *leak))
    if MUT == "back":
        top = 1e9
    exact = (6912 * PI * E**3 / WRITE["large"][0])**(1 / 3)
    return abs(top / exact - 1) < 1e-3 and all(n[0] < n[1] < n[2] < n[3] for n in rows.values()) and top / strings > 1e8


def t5():
    """an electron has rest mass: mass x length by the ruler counts, let through 1/cosh^2 of it; light time doesn't"""
    m, q = .511e-3 / (.1973e-15 / RH[1]), 1e-3                                  # in units of the large mouth
    f, _ = geo(q)
    ruler = 2 * quad(lambda u: q * math.cosh(u) / math.sqrt(f(1 + q * math.sinh(u))), 0, math.asinh(2 / q), limit=300)[0]
    light = part(q, 3.)[1]
    res = []
    for mu in (.3, 1., 3.):                                             # waves of next to no colour through a stretch
        s = solve_ivp(lambda x, y: [mu * y[1], mu * y[0]], (0, 1), [1, 0], rtol=1e-10, atol=1e-12)
        res.append((mu, 1 / s.y[0, -1]**2, 1 / math.cosh(mu)**2))
    stretch = ruler if MUT != "slow" else light / q
    say("    an electron in the large throat, gate 1e-3: mass x ruler %.4f, mass x light time %.2f; let through at "
        "mass x length 0.3, 1, 3: %s; so the stretch outside must be under some %.0e m" % (
            m * ruler, m * light, ", ".join("%.2f" % r[1] for r in res), .3862e-12))
    return m * stretch < .02 and all(abs(a / b - 1) < 1e-6 for _, a, b in res)


# ------------------------------------------------------------------ the other holders
def h1():
    """a wall with our plane's own push, turned round: 2q = 2 r_h/ell on a = 1; steady on lines, not without; its pace"""
    def curve(M, c, a, h=1e-3):
        f = lambda r: 1 - M / r**2 + c / r**4
        k = 2 * math.sqrt(f(a)) / a
        V = lambda r: f(r) - (k * r / 2)**2
        return (V(a + h) - 2 * V(a) + V(a - h)) / h**2, (V(a + h) - V(a - h)) / (2 * h)
    q = .01
    lined, plain = curve(2 - 4 * q * q + q * q, 1 - 2 * q * q, 1.0), curve(1, 0, 2**.5)
    say("a turned wall: rate^2 on lines %+.2f (slope %.0e), plain at 1.41 %+.2f (slope %.0e)" % (*lined, *plain))
    ok = lined[0] > 5 and abs(lined[1]) < 1e-3 and plain[0] < 0 and abs(plain[1]) < 1e-5
    res = {}
    for k, (T, s) in WRITE.items():
        g = RH[s] / ELL[s]
        res[k] = FLOOR * T**(-1 / 3) / g
        say("  %s: our plane's own push gives a gate of %.1e; claim D's floor takes %.2g times that push (736: %.0e); "
            "at that gate the match may slip by %.0e E or %.0e s" % (k, g, res[k], ELL[s] / (2 * RH[s]), 2 * g * g,
                                                                  2 * g * g * T * RH[s] / 2.998e8))
    if MUT == "wall":
        res = {k: v * 1e3 for k, v in res.items()}
    return ok and res["small"] < 1 < res["large"] < 30 and res["large, charges"] < 400


def h2():
    """the law's next term (Gauss-Bonnet), ordinary matter only: 1 + 4 alpha (1 - R'^2)/a^2 must turn, at any gate"""
    al, a, q = sp.symbols("alpha a q", real=True)
    need = sp.solve(1 + 4 * al * (1 - q**2) / a**2, al)[0]
    at = [need.subs({q: v, a: 1}) for v in (0, sp.Rational(1, 100))]
    if MUT == "bonnet":
        at[1] = at[0] / 100
    say("the law's next term: alpha = %s; cold throats don't lower it (%.4f)" % (need, at[1] / at[0]))
    a0 = PI / 2 / 9.3e28
    say("one bulk field's vacuum, a pull of some 1e-4, would hold a gate of %.0e; claim D's floor is %.0e" % (
        1e-4 * 2 * PI**2 / (4 * E), 1.5 * a0**(1 / 3)))
    return at[0] == -sp.Rational(1, 4) and abs(at[1] / at[0] - 1) < 1e-3


def h3():
    """the bounce's rule with its turn at the throat (second hand): shape = a sharp turn |t|^p blurred over the clock"""
    def mean(x, p):
        g = lambda t: math.exp(-(t - x)**2) / math.sqrt(PI) * abs(t)**p
        lo, hi = x - 7, x + 7
        cut = [(lo, 0), (0, hi)] if lo < 0 < hi else [(lo, hi)]
        return sum(quad(g, *c, epsabs=1e-12, epsrel=1e-10)[0] for c in cut)
    ok, res = True, {}
    for name, p in (("Newton clock", 1), ("push clock", .5)):
        x = np.sinh(np.linspace(0, math.asinh(400.), 900)); F = np.array([mean(v, p) for v in x]); F = F / F[0]
        x, F = np.concatenate([-x[:0:-1], x]), np.concatenate([F[:0:-1], F])
        slope = CubicSpline(x, F)(x, 1) * (1 if p == 1 else F); k = slope[-1]
        rp, dlam = slope / k, k / 2 / F**(.5 if p == 1 else 1.5)               # the ray: dr/dlam, dlam/dx
        half = (1 - erf(x)) / 2                                                 # which side's weight it feels
        gate = lambda a2, m1, m2: 1 - (m1 * half + m2 * (1 - half)) / (a2 * F)
        ray = 2 * np.trapezoid(F, rp)
        least = math.sqrt(brentq(lambda a2: gate(a2, 0, 1).min(), .3, 3))
        own = [2 * np.trapezoid(F * np.sqrt(gate(1, *m)) if MUT != "blur" else 0 * F, rp)
               for m in ((0, 1), (.5, .5), (1 - 1e-12, 1 - 1e-12))]
        g = gate(1, 0, 1); o = cumulative_trapezoid(dlam / g, x, initial=0); V = CubicSpline(o, g * 2 / F)
        back = []
        for w in (W1, 2.):
            z = solve_ivp(lambda t, y: [y[1], (V(t) - w * w) * y[0], y[3], (V(t) - w * w) * y[2]], (o[-1], o[0]),
                          [1, 0, 0, w], rtol=1e-8, atol=1e-10).y[:, -1]
            u, d = z[0] + 1j * z[2], (z[1] + 1j * z[3]) / (1j * w)
            back.append(abs((u - d) / (u + d))**2)
        res[name] = ray, least, own
        ok &= ray > 4 and least < 1 and g.min() > .25 and own[2] > 1
        say("%s: on each ray %.3f a^2 E; no face for 0 and E from a = %.3f; at a = 1 gates down to %.2f, %.2f of "
            "light at 1.035 units thrown back, %.3f at 2; own %.2f, half way %.2f, nearly cold (E and E) %.2f a^2 E" % (
                name, ray, least, math.sqrt(g.min()), *back, *own))
    nat = (4.4e-5, 6.1e-5)                                                    # its place at a natural number (READ, 742)
    say("its number goes as a^4: off nature by %.0e to %.0e at a = 1; at a natural one the ray asks %.0e to %.0e E, and "
        "light has to be over some %.1e units, which for 4e27 quanta is %.0e E" % (
            nat[1]**-4, nat[0]**-4, 4.59 * nat[0]**2, 5.66 * nat[1]**2, 1 / nat[1], NQ / nat[1] / E))
    return ok and abs(res["Newton clock"][0] - 4 * math.sqrt(2)) < 1e-3 and abs(res["push clock"][0] - 4.593) < 2e-3


CHECKS = [("A1", a1), ("A2", a2), ("A3", a3), ("A4", a4), ("B1", b1), ("B2", b2), ("B3", b3), ("B4", b4),
          ("T1", t1), ("T2", t2), ("T3", t3), ("T4", t4), ("T5", t5), ("T6", t6), ("H1", h1), ("H2", h2), ("H3", h3)]
MUTANTS = [("clock", "A1"), ("sky", "A2"), ("meet", "A3"), ("dust", "A4"), ("still", "B1"), ("even", "B2"),
           ("shade", "B3"), ("hill", "B4"), ("sign", "T1"), ("ring", "T2"), ("loop", "T3"), ("cube", "T4"),
           ("slow", "T5"), ("back", "T6"), ("wall", "H1"), ("bonnet", "H2"), ("blur", "H3")]


def main():
    global MUT
    good = True
    if "--mutants" not in sys.argv:
        for name, fn in CHECKS:
            OUT.clear(); ok = bool(fn()); good &= ok
            print("%s %s  %s" % (name, "ok  " if ok else "FAIL", fn.__doc__.split("\n")[0]))
            if "--selftest" not in sys.argv:
                print("\n".join("     " + s for s in OUT))
    if "--mutants" in sys.argv or "--selftest" in sys.argv:
        table = dict(CHECKS); caught = 0
        for m, name in MUTANTS:
            MUT = m; OUT.clear(); hit = not table[name](); MUT = None; caught += hit
            print("mutant %-7s against %s: %s" % (m, name, "caught" if hit else "MISSED"))
        good &= caught == len(MUTANTS)
        print("%d of %d mutants caught" % (caught, len(MUTANTS)))
    print("all good" if good else "NOT good")
    return 0 if good else 1


if __name__ == "__main__":
    sys.exit(main())
