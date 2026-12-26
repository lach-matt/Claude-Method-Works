#!/usr/bin/env python3
"""hill_751.py -- item 751: the hill at position n, what else can climb it, and what of that behaves like light.

M, 751: "Yes, work out the hill at position n. But look not only at light but whatever else can and may climb that hill.
And what of those behaves like light".  The page is HILL-751.md.  The board's own code, apart from the longer sums
(hill_sums_751.py, line_sums_751.py).

Units: r_h = c = hbar = 1, so an energy is in hbar c/r_h: 23.2 GeV at the small mouth, 0.94 GeV at the large.  An empty
mouth in five dimensions, f = 1 - 1/r^2, our plane through its middle.  A wave of one shape obeys psi'' + (w^2 - V) psi
= 0 along light's own distance; V is the hill.
  H1 (computed) THE HILLS and what they turn back: light, a plain spin-0 field, spin 1/2, the wiggle of a string.
     Checked by what gets by and what comes back adding up to one.
  H2 (exact) LIGHT ALWAYS HAS A HILL.  V = l(l + 1) f/R^2 for every still round mouth and l is 1 at the least, so no
     shape has none.  A spin-0 wave and a string's wiggle have V = R''/R: also never nought, but lower.
  H3 (exact) ON A MAGNETIC LINE THERE IS NO HILL.  A charged kind of spin 1/2 has one state for each line that doesn't
     turn; its V is nought at every mouth shape.  With rest mass its wall is m^2 f, highest far off: just its rest mass.
  H4 (exact) A PATTERN RUNS OUT ALONG THE LINES at light's speed, any form in angle and time, with nothing sent back,
     at every still round mouth: Maxwell's equations with charge that feels no force.  It asks for charge on the lines
     that goes along at light's speed.  Without charge the pattern is light, and has its hill.
  H5 (computed; the bound recalled) WHAT THE BITS COST on tracks with no hill: 0.12 E on the 15,800 lines of the large
     mouth in its write; and how many lines would do for E at the small mouth, which has none.
  H6 (computed; known masses recalled) WHERE CHARGED KINDS HAVE NO REST MASS.  e B r^2 = q/2 for q lines, whatever
     light's strength.  Where e B is over the Higgs' mass squared its value is nought.  How far that reaches, and how
     many lines it takes to cover the hill.
  H7 (computed) GETTING THE REST MASS BACK far out turns next to nothing back.
  H8 (exact hill; the cost an estimate) THE WIGGLE IN THE SHAPE THAT STRINGS MAKE THEMSELVES, f = (1 - 1/r)^2: the hill
     is 1/(4 sqrt 2) = 0.177 units, a quarter of light's.  What it costs to bring the README out on 3.6e9 strings, three
     ways to swing each, with less than one quantum turned back.  In that same shape light's own hill is twice the
     wiggle's.
  H9 (exact pull; the pace computed) SUCH STRINGS DON'T STAY PUT.  Two strings side by side, as heavy as they pull, draw
     each other by 2(D - 4)/(D - 2): not at all in four dimensions, by 2/3 in five.  A bundle spread evenly, in the shape
     it makes, bunches up: for patterns finer than the mouth the wall is f f'/r - (2/3) 3 f/r^3, below nought
     everywhere.  Its lowest state gives the pace.  (Lines of force push each other apart sideways, and don't.)
"""
import argparse
import math
import sys

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.optimize import minimize_scalar

MUT = None
PI = math.pi
E, N = 4.14e27, 2.5e28
HC = 0.1973269804                                                    # GeV fm
RH = {"small": 8.5e-3, "large": 0.21}                                # fm
LINES = {"small": 0, "large": 15800}                                 # the small mouth has no charges (720)
COLD = {"small": 1.4e17, "large": 3.6e18}                            # lines that would make the mouth cold (item 750)
M_H, M_W, M_E = 125.2, 80.37, 0.000511                               # GeV, recalled


def through(V, w, x0=-14., x1=400.):
    """(gets by, comes back): a wave that runs up to the mouth from far off; y = ln(r - 1) is carried along"""
    def rhs(x, s):
        e = math.exp(s[4])
        r = 1 + e
        f = e * (2 + e) / r**2
        v = V(r, f) - w * w
        return [s[2], s[3], v * s[0], v * s[1], f / e]
    c, sn = math.cos(w * x0), math.sin(w * x0)
    s = solve_ivp(rhs, (x0, x1), [c, -sn, -w * sn, -w * c, 2 * (x0 - 1) + math.log(2)], rtol=1e-9, atol=1e-12,
                  method="DOP853")
    a, b = s.y[0, -1] + 1j * s.y[1, -1], s.y[2, -1] + 1j * s.y[3, -1]
    into, back = (a + 1j * b / w) / 2, (a - 1j * b / w) / 2
    return 1 / abs(into)**2, abs(back / into)**2


WALLS = {"light": lambda r, f: 2 * f / r**2,
         "spin 0": lambda r, f: 2 * f / r**4,
         "spin 1/2": lambda r, f: f / r**2 + math.sqrt(f) * (f / r**2 - 1 / r**4)}


def h1():
    out, ok = [], True
    for name, V in WALLS.items():
        if MUT == "flat" and name == "light":
            V = WALLS["spin 0"]
        top = math.sqrt(-minimize_scalar(lambda r: -V(r, 1 - 1 / r**2), bounds=(1.0001, 6), method="bounded").fun)
        got = [through(V, w) for w in (.43, .647, .99, 1.72)]
        ok = ok and all(abs(a + b - 1) < 2e-3 for a, b in got)
        out.append((name, top, [b for _, b in got]))
    ok = ok and abs(out[0][1] - math.sqrt(.5)) < 1e-6 and 0.85 < out[0][2][0] < 0.91
    return ok, "; ".join("%s: top %.3f (%.3g and %.2g GeV), back at 10, 15, 23, 40 GeV %s" % (
        n, t, t * HC / RH["small"], t * HC / RH["large"], ", ".join("%.2g" % b for b in bs)) for n, t, bs in out)


def h2():
    x, l, t, T0 = sp.symbols("x l t T0", positive=True)
    R, f = sp.Function("R")(x), sp.Function("f")(x)
    # light: d_t^2 and d_x^2 on a wave a(t, x) Y_l in ds^2 = f(-dt^2 + dx^2) + R^2 dOmega: Maxwell in two dimensions
    # leaves psi_tt - psi_xx + l(l+1) f/R^2 psi = 0; the l = 0 part of the field can't move (div E = 0)
    lam = sp.symbols("lam")
    r = sp.Function("r")(t)
    flux = r**2 * sp.symbols("E0")                                   # l = 0: r^2 E is the charge inside, and stays
    still = sp.diff(sp.symbols("Q0"), t) == 0
    top = sp.simplify((lam * f / R**2).subs(lam, l * (l + 1)))
    # string along x, wiggle y = R theta: L = (R^2 theta_t^2 - R^2 theta_x^2)/2 in light's own distance
    th = sp.Function("th")(x, t)
    psi = sp.Function("psi")(x, t)
    eom = sp.diff(R**2 * sp.diff(th, x), x) - R**2 * sp.diff(th, t, 2)
    got = sp.simplify(eom.subs(th, psi / R).doit() / R - (sp.diff(psi, x, 2) - sp.diff(psi, t, 2)))
    wall = sp.simplify(-got / psi)
    want = sp.diff(R, x, 2) / R if MUT != "slack" else 0
    ok = still and sp.simplify(wall - want) == 0 and top != 0
    # empty mouth: R''/R = f f'/r = 2 f/r^4
    rr = sp.symbols("rr", positive=True)
    ff = 1 - 1 / rr**2
    ok = ok and sp.simplify(ff * sp.diff(ff, rr) / rr - 2 * ff / rr**4) == 0
    return ok, "light l(l+1) f/R^2 with l from 1; a string's wiggle R''/R, at an empty mouth 2 f/r^4, as spin 0 has"


def h3():
    x, k, m = sp.symbols("x k m", real=True)
    R, f = sp.Function("R", positive=True)(x), sp.Function("f", positive=True)(x)
    # Dirac: G' = -K G + (w + m sqrt f) F, F' = K F - (w - m sqrt f) G; K = k sqrt(f)/R; k^2 = (j + 1/2)^2 - (q/2)^2
    j, q = sp.symbols("j q", positive=True)
    k2 = (j + sp.Rational(1, 2))**2 - (q / 2)**2
    lowest = sp.simplify(k2.subs(j, q / 2 - sp.Rational(1, 2)))
    if MUT == "turns":
        lowest = sp.Integer(1)
    K = sp.sqrt(lowest) * sp.sqrt(f) / R
    w = sp.symbols("w", positive=True)
    F, G = sp.Function("F")(x), sp.Function("G")(x)
    G2 = sp.diff(-K * G + w * F, x).subs({sp.diff(G, x): -K * G + w * F, sp.diff(F, x): K * F - w * G})
    none = sp.simplify(G2 + w**2 * G) == 0
    # with rest mass 0.1 of the wave's energy: what is turned back
    back = []
    for ratio in (.5, .1, .02):
        w_ = 1.
        m_ = ratio

        def rhs(x_, s):
            e = math.exp(s[4])
            r = 1 + e
            fr = e * (2 + e) / r**2
            sf = m_ * math.sqrt(fr)
            return [(w_ + sf) * s[2], (w_ + sf) * s[3], -(w_ - sf) * s[0], -(w_ - sf) * s[1], fr / e]
        c, sn = math.cos(w_ * -14.), math.sin(w_ * -14.)
        s = solve_ivp(rhs, (-14., 300.), [c, -sn, -sn, -c, -30 + math.log(2)], rtol=1e-9, atol=1e-12, method="DOP853")
        a, b = s.y[0, -1] + 1j * s.y[1, -1], s.y[2, -1] + 1j * s.y[3, -1]
        z = math.sqrt((w_ + m_) / (w_ - m_))
        into, bk = (a + 1j * b * z) / 2, (a - 1j * b * z) / 2
        back.append(abs(bk / into)**2)
    ok = none and back[0] < .05 and back[1] < back[0] / 10 and back[2] < back[1] / 10
    return ok, "no wall for the state that doesn't turn; with rest mass 0.5, 0.1, 0.02 of the energy %s comes back" % (
        ", ".join("%.1e" % b for b in back))


def h4():
    u, r, a, b = sp.symbols("u r a b", real=True)
    q = sp.symbols("q", positive=True)
    f = sp.Function("f")(r)
    z = sp.Function("z")(u, a, b)                                    # any pattern, u the outgoing light clock
    xs = (u, r, a, b)
    g = sp.Matrix([[-f, -1, 0, 0], [-1, 0, 0, 0], [0, 0, r**2, 0], [0, 0, 0, r**2 * sp.sin(a)**2]])
    gi = g.inv()
    F = sp.zeros(4)
    F[2, 3] = q * sp.sin(a)
    F[2, 0], F[3, 0] = sp.diff(z, a), sp.diff(z, b)                  # q dOmega + dz ^ du
    for i in range(4):
        for j in range(i):
            if F[j, i] != 0:
                F[i, j] = -F[j, i]
    for i in range(4):
        for j in range(i):
            if F[i, j] != 0:
                F[j, i] = -F[i, j]
    if MUT == "both":                                                # the same with a wave that runs in as well
        F[2, 1] += sp.diff(z, a)
        F[1, 2] -= sp.diff(z, a)
    closed = all(sp.simplify(sp.diff(F[j, k], xs[i]) + sp.diff(F[k, i], xs[j]) + sp.diff(F[i, j], xs[k])) == 0
                 for i, j, k in ((0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)))
    up = gi * F * gi.T
    root = r**2 * sp.sin(a)
    J = [sp.simplify(sum(sp.diff(root * up[i, j], xs[j]) for j in range(4)) / root) for i in range(4)]
    force = [sp.simplify(sum(F[i, j] * J[j] for j in range(4))) for i in range(4)]
    null = sp.simplify(sum(g[i, j] * J[i] * J[j] for i in range(4) for j in range(4)))
    ok = closed and all(x == 0 for x in force) and null == 0
    return ok, "any pattern in angle and time, any f: no force on the charge, and the charge's flow is at light's speed"


def h5():
    cost = lambda n, T: 3 / PI * (N * math.log(2))**2 / (n * T) / E
    one, few = cost(15800, 3.7e25), [cost(1, T) for T in (3.7e25, 2.2e28)]
    if MUT == "tracks":
        one = 1 / one
    return .1 < one < .2 and few[1] > 1, "on 15,800 lines N bits cost %.2f of E at the least; E is enough from %.0f" \
        " lines in a write of 3.7e25 clocks, from %.0f in one of 2.2e28" % (one, few[0], few[1])


def h6():
    rows, ok = [], True
    for k in RH:
        u = HC / RH[k]
        at = lambda n: math.sqrt(n / 2) * u
        far = lambda n: at(n) / M_H
        need = [2 * (x * M_H / u)**2 for x in (math.sqrt(2), 3)]
        if MUT == "weak":
            need = [n / 1e4 for n in need]
        rows.append((k, at(LINES[k]), far(COLD[k]), far(COLD[k]) * RH[k] * 1e-15, need[0], need[1]))
        ok = ok and at(LINES[k]) < M_H and far(COLD[k]) > 1e6 and need[0] > max(100, 4 * LINES[k])
    return ok, "; ".join("%s mouth: field %.0f GeV with the lines we have; with those for a cold mouth no rest mass out"
                         " to %.0e mouth radii (%.1e m); to cover the hill's top %.0f lines, to 3 radii %.0f" % r
                         for r in rows)


def h7():
    # rest mass m0 comes back over a width d: m(x) = m0 (1 + tanh(x/d))/2; spin 1/2 in one line
    out = []
    for ratio, d in ((.5, 1.), (.5, 10.), (.05, 1.), (.05, 10.)):
        def rhs(x, s):
            m = ratio * (1 + math.tanh(x / d)) / 2
            return [(1 + m) * s[2], (1 + m) * s[3], -(1 - m) * s[0], -(1 - m) * s[1]]
        L = 25 * d + 25
        c, sn = math.cos(L), math.sin(-L)
        s = solve_ivp(rhs, (-L, L), [c, -sn, -sn, -c], rtol=1e-10, atol=1e-13, method="DOP853")
        a, b = s.y[0, -1] + 1j * s.y[1, -1], s.y[2, -1] + 1j * s.y[3, -1]
        z = math.sqrt((1 + ratio) / (1 - ratio))
        out.append(abs((a - 1j * b * z) / (a + 1j * b * z))**2)
    if MUT == "sharp":
        out = [1.] * 4
    ok = max(out) < 1e-2 and out[1] < out[0] and out[2] < out[0]
    return ok, "turned back %s for half and a twentieth of the energy as rest mass, over 1 and 10 waves" % ", ".join(
        "%.0e" % max(o, 1e-20) for o in out)


def h8():
    u = sp.symbols("u", positive=True)                               # u = 1/r: V = f f'/r
    V = 2 * (1 - u)**3 * u**3
    top = [V.subs(u, r) for r in sp.solve(sp.diff(V, u), u) if 0 < r < 1][0]
    hill = sp.sqrt(top)
    tracks, out = 3 * 3.6e9, []
    if MUT == "one way":
        tracks = 1.
    for T in (3.7e25, 9.3e28):
        # quanta thinly spread over the places at colours just over c: each brings log2(e/p) bits, p its odds
        c, quanta = 1., 1e27
        for _ in range(200):
            c = math.log(quanta) / 25                                # what comes back falls as e^(-25 w) (LINE-SUMS-751)
            width = .15
            places = tracks * T * width / (2 * PI)
            p = quanta / places
            quanta = .5 * quanta + .5 * N / max(math.log2(math.e / p) if p < 1 else 1, 1e-9)
        out.append(quanta * (c + width / 2) / E)
    light = sp.sqrt(max(sp.simplify((2 * u**2 * (1 - u)**2).subs(u, r)) for r in sp.solve(
        sp.diff(2 * u**2 * (1 - u)**2, u), u)))
    ok = sp.simplify(hill - 1 / (4 * sp.sqrt(2))) == 0 and .3 < out[1] < out[0] < .8 and light == 2 * hill
    return ok, "hill %s = %.3f units; the README costs about %.2f E in the shortest write, %.2f in the longest" % (
        hill, float(hill), out[0], out[1])


def h9():
    D = sp.symbols("D")
    # source: density rho, tension rho along z.  Pull on what stands still: ((D-3) rho + sum of p)/(D-2);
    # a string beside it feels it through its weight and, by the boost along z, once more through its tension
    pull = 2 * ((D - 3) - 1) / (D - 2)
    ok = pull.subs(D, 4) == 0 and pull.subs(D, 5) == sp.Rational(2, 3)
    share = 2 / 3 if MUT != "apart" else -2 / 3
    # lowest state of -psi'' + V psi in light's own distance x = r + 2 ln(r - 1) - 1/(r - 1)
    n, a, b = 6000, -260., 260.
    xs = np.linspace(a, b, n)
    y = np.linspace(-9, 6, 400000)
    r = 1 + np.exp(y)
    x_of = r + 2 * y - np.exp(-y)
    rr = np.interp(xs, x_of, r)
    f = (1 - 1 / rr)**2
    V = f * 2 * (1 - 1 / rr) / rr**2 / rr - share * 3 * f / rr**3
    h = xs[1] - xs[0]
    from scipy.linalg import eigh_tridiagonal
    low = eigh_tridiagonal(2 / h**2 + V, -np.ones(n - 1) / h**2, select="i", select_range=(0, 0))[0][0]
    pace = 1 / math.sqrt(-low) if low < 0 else math.inf
    ok = ok and np.all(V <= 1e-12) and 3 < pace < 20
    return ok, "strings side by side draw each other by %s in 5D and %s in 4D; a bundle bunches e-fold in %.1f" \
        " clocks" % (pull.subs(D, 5), pull.subs(D, 4), pace)


CHECKS = [("H1", h1), ("H2", h2), ("H3", h3), ("H4", h4), ("H5", h5), ("H6", h6), ("H7", h7), ("H8", h8),
          ("H9", h9)]
MUTANTS = [("flat", "H1"), ("slack", "H2"), ("turns", "H3"), ("both", "H4"), ("tracks", "H5"), ("weak", "H6"),
           ("sharp", "H7"), ("one way", "H8"), ("apart", "H9")]


def run():
    good = True
    for k, fn in CHECKS:
        r = fn()
        good = good and bool(r[0])
        print("%s %s  %s" % ("ok  " if r[0] else "FAIL", k, r[1]))
    return good


def mutants():
    global MUT
    fns, good = dict(CHECKS), True
    for m, k in MUTANTS:
        MUT = m
        r = fns[k]()
        MUT = None
        print("%s mutant %s at %s" % ("caught" if not r[0] else "MISSED", m, k))
        good = good and not r[0]
    return good


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--mutants", action="store_true")
    a = ap.parse_args()
    sys.exit(0 if (mutants() if a.mutants else run()) else 1)
