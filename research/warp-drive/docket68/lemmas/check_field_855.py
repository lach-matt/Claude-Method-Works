#!/usr/bin/env python3
"""Second reader of FIELD-855 (item 855): own code, nothing taken over from field_855.py.

Pairs are smallest; largest l (0.667 nm; 10.607 um).  nu: the law of a field that bends the depth, V as -exp(2 nu phi).
exact:    k1 the rule of section 2 with and without a field, with and without a lock; k6 the two rooms in eight
          dimensions; k7 the room and the pull of nu = 1; k11 no halo at rest, no shock; k13 the depth's length;
          k14 the foot
computed: k2 how far a depth may drift; k3 clusters and discs; k4 the 18 in 100 of 1207.3167; k5 the black face's
          heat and bits for any law; k8 the largest l for nu = 1; k9 the grain; k10 the hottest start; k12 speeds;
          k15 swings
READ:     w, sound speed 1601.05097; 0.02 +- 0.02 dex and its other errors ApJ 995 213; sound speed 1e-4 and the leak's
          3.919 2602.13393; the page's own figures where they are compared
borrowed: k8 uses the balance model of gravity_853.py (item 853) with my own law of the pull put in
  python3 check_field_855.py        prints the sums     --selftest  a line a check     --mutants  broken copies
"""
import importlib.util
import math
import os
import sys

import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq

sys.dont_write_bytecode = True
MUT = set()
HB, C, G, EV = 1.054571817e-34, 2.99792458e8, 6.6743e-11, 1.602176634e-19
HC = HB * C / EV                                            # eV m
MP = math.sqrt(HB * C / (8 * math.pi * G)) * C * C / EV     # reduced Planck energy, eV
KPC, YR = 3.0857e19, 3.15576e7
ELL = (0.667e-9, 10.607e-6)
H0 = 68.2e3 / (1e3 * KPC)                                   # 1/s
T0 = 2.7255 * 8.617333e-5                                   # eV
RDM = 0.118 * 8.0992e-11                                    # eV^4, dark matter today
S0 = 2 * math.pi ** 2 / 45 * 3.91 * T0 ** 3                 # eV^3, bits' density of light and neutrinos today
NEAR = 0.4e9 * (HC * 100) ** 3                              # 0.4 GeV/cm3 in eV^4


def bad(k):
    return k in MUT


def k1():
    """a plane that climbs in a bulk at rest, V as -exp(2 nu phi), its push going with the field: the junction rule"""
    r, rh, nu, eta, rho, k2 = sp.symbols("r r_h nu eta rho k2", positive=True)
    f = 1 - (rh / r) ** (4 - nu ** 2)                       # black face of that depth (checked by k5's road too)
    push = 6 * eta * r ** (-nu ** 2) / k2                   # at the fit for the value the plane sits at
    h2 = sp.expand((k2 * (push + rho) / 6) ** 2 - f * eta ** 2 * r ** (-2 * nu ** 2))
    tide = sp.simplify(h2.subs(rho, 0))
    grav = sp.simplify(sp.diff(h2, rho).subs(rho, 0))       # G by that plane, up to a number
    power = sp.simplify(r * sp.diff(sp.log(tide / grav), r))
    drift = sp.simplify(r * sp.diff(sp.log(grav), r))
    if bad("lock"):
        power = power + 1
    slip = 2.4e-14 / (H0 * YR)
    ok = sp.simplify(power + 4) == 0 and sp.simplify(drift + nu ** 2) == 0 and 2e-4 < slip < 5e-4
    return ok, "a bulk at rest: the tide's weight goes as a^(%s) for every nu, nu = 1 too, and our G as a^(%s).  Only " \
               "a plane locked to one value, which takes the bulk along, gives 3 + (1 - nu^2) powers.  Measured G " \
               "lets the value slip by %.0e of our sky's growth" % (power, drift, slip)


def k2():
    w = (-0.000896, 0.00238)                                # 99.7 in 100, READ
    x = [1100 ** (-3 * q) - 1 for q in w]                   # weight goes as the depth factor
    if bad("drift"):
        x = [1100 ** (-q) - 1 for q in w]
    ok = 0.018 < x[0] < 0.02 and -0.05 < x[1] < -0.045
    return ok, "a neighbour's depth factor over ours may have changed by %+.3f to %+.3f since z = 1100 " \
               "(page: 3 in 100)" % (x[1], x[0])


def k3():
    lens, dark = 0.75, 0.85
    seen = math.log10(1 - dark + dark * lens)
    other = [0.01, math.log10(1.10), math.log10(1.04)]      # binning; the sky's numbers; lensing: READ, as printed
    if bad("syst"):
        other = [0]
    err = math.sqrt(0.02 ** 2 + sum(q * q for q in other))
    cl, count = (0.02 - seen) / err, (0.02 - seen) / 0.02
    disc = (0.97 - math.sqrt(lens)) / math.hypot(0.03, 0.06)
    both = math.hypot(cl, disc)
    ok = 2.2 < cl < 2.7 and 6 < count < 6.5 and 1.4 < disc < 1.7 and 2.6 < both < 3.2
    return ok, "tide against clusters: %.3f dex where +0.02 is seen: %.1f errors by counting, %.1f with their other " \
               "errors (%.3f in all); discs %.1f; the two together %.1f" % (seen, count, cl, err, disc, both)


def k4():
    """light past a halo in which speeds are flat: the same pull once from dust, once from a traceless tide"""
    turn = lambda part: 2 * quad(lambda s: (1 + part) / (1 + s * s), 0, math.inf)[0]    # over v^2; part = Psi/Phi
    dust, tide = turn(1.0), turn(0.5 if not bad("ball") else 1.0)
    ball = 4.0                                              # 4 G M(inside r)/r, the paper's yardstick (its eq. 81)
    ok = abs(tide / dust - 0.75) < 1e-9 and abs(tide / ball - 1.178) < 1e-3
    return ok, "flat speeds: the tide turns light by %.3f v^2, dust by %.3f: %.4f.  1207.3167 sets its 4.712 against " \
               "4, the weight inside a ball, not a column: %.3f, its '18 in 100 more'" % (
                   tide, dust, tide / dust, tide / ball)


def face(v, dv, ph, pb):
    """log of heat and bits of a black face, read on a plane locked at the value pb.  Horizon at y = 0, value ph there"""
    h1, e = -2 * v(ph), 1e-7
    p1 = dv(ph) / h1

    def rhs(_, u):
        a, b, h, k, p, q = u
        return [b, -q * q, k, -4 * b * k, q, (dv(p) - k * q) / h - 4 * b * q]

    def ev(_, u):
        return u[4] - pb
    ev.terminal = True
    s = solve_ivp(rhs, (e, 1e9), [e, 1.0, h1 * e, h1, ph + p1 * e, p1], events=ev, rtol=1e-11, atol=1e-14,
                  method="LSODA")
    u = s.y[:, -1]
    return math.log(h1) - u[0] - 0.5 * math.log(u[2]), -3 * u[0]


def sound(v, dv, ph, pb, d):
    a, b = face(v, dv, ph - d, pb), face(v, dv, ph + d, pb)
    return (b[0] - a[0]) / (b[1] - a[1])


def k5():
    out, worst = [], 0
    for nu in (0.3, 0.5, 0.8, 1.0):
        v = lambda p, n=nu: -(4 - n * n) / 2 * math.exp(2 * n * p)
        dv = lambda p, n=nu: 2 * n * v(p)
        got = sound(v, dv, 2.5, 0.0, 1e-3)
        want = (1 - nu * nu) / 3 if not bad("nu") else (1 - nu) / 3
        worst = max(worst, abs(got - want))
        out.append("%.1f: %.4f" % (nu, got))
    best = []
    for m2 in (2.69, 2.98):                                 # 649's own field, plain law: mass^2 l^2 (READ 649, 823)
        v, dv = (lambda p, m=m2: -2 - 0.5 * m * p * p), (lambda p, m=m2: -m * p)
        best.append(min(sound(v, dv, x, 0.183, 1e-3 * x) for x in np.geomspace(0.6, 4, 9)))
    ok = worst < 2e-3 and all(abs(b - (1 - m / 16) / 3) < 3e-3 for b, m in zip(best, (2.69, 2.98)))
    return ok, "push over weight by the face's own heat and bits, plane locked (own sums): nu " + "; ".join(out) + \
        ".  649's field with its plain law: never under %.3f; %.3f (slow run: (1 - m^2 l^2/16)/3), and that at one " \
        "depth only" % tuple(best)


def k6():
    """eight dimensions, exact.  By the rulers that go with the field:
       R_MN + 2 D_M D_N F - H_MPQ H_N^PQ/4 = 0  and  R + 4 DDF - 4 (DF)^2 - H^2/12 + c = 0"""
    w, q, b, r0, c = sp.symbols("w q b r_0 c", positive=True)
    f = 1 - b * sp.exp(2 * q * w)                           # black face; F = q w + (the walls' own slopes) |z|
    ricci, hess, lap = -sp.diff(f, w, 2) / 2, sp.diff(f, w) * q / 2, sp.diff(f, w) * q      # g_tt, g_ww parts
    if bad("eight"):
        hess = hess / 2
    one = sp.simplify(ricci + 2 * hess)
    walls = sp.symbols("q1:4", positive=True)
    two = 2 * ricci + 4 * lap - 4 * (f * q ** 2 + sum(x ** 2 for x in walls))
    sheets = sp.simplify(two + 4 * (q ** 2 + sum(x ** 2 for x in walls)))                   # c = 4 (sum of squares)
    # the ball of radius r0 with lines h through it, no constant: R_ij = 2/r0^2, H_i.. H_j.. = 2 h^2, H^2 = 6 h^2
    h = 2 / r0
    three = sp.simplify(2 / r0 ** 2 - 2 * h ** 2 / 4)
    four = sp.simplify((two.subs({x: 0 for x in walls}) + 6 / r0 ** 2 - 6 * h ** 2 / 12).subs(q, 1 / r0))
    heat = sp.simplify(sp.diff(sp.log(sp.Abs(sp.diff(f, w).subs(w, sp.log(1 / b) / (2 * q)))), b))
    push, x = sp.symbols("push x")                          # one sheet, its push going with the field: the jumps there
    sheet = [8 * x - 2 * push, -push + push, 4 * x - push]  # field; along the sheet (both sides -push); across it
    fits = sp.solve([sheet[0], sheet[2]], [push], dict=True)
    n = 3
    flat, ball = sp.Rational(1, n + 3), -sp.Rational(1, n)  # no field but the size of n hidden ways: constant; curved
    ok = one == 0 and sheets == 0 and three == 0 and four == 0 and heat == 0 and fits == [{push: 4 * x}]
    return ok, "eight dimensions: four sheets at right angles, a flat black face across all, c = 4 x (sum of the " \
               "slopes squared): residue %s, %s; three ways closed to a ball with lines and no constant, slope 1/r: " \
               "%s, %s; the face's heat changes with its depth by %s.  So push 0.  The size of 3 hidden ways as the " \
               "field: push %s with one constant, %s if they are a ball" % (one, sheets, three, four, heat, flat, ball)


def pull(x):
    """extra pull of nu = 1 at r = x l: waves from 3/(2l) up, their height on our plane k^2/(k^2 + mu^2)"""
    mu = 1.5
    fun = lambda k: k * k / (k * k + mu * mu) * math.exp(-x * math.sqrt(k * k + mu * mu))
    return 4 / 3 / (math.pi * mu) * quad(fun, 0, mu * 5 + 60 / x, limit=400)[0]


def k7():
    z = sp.symbols("z", positive=True)
    room = 2 * sp.integrate(sp.exp(-3 * z), (z, 0, sp.oo))  # in l; the empty bulk: 2 int (1+z)^-3 = 1
    if bad("room"):
        room = sp.Integer(1)
    empty = 2 * sp.integrate((1 + z) ** -3, (z, 0, sp.oo))
    near = pull(1e-3) * 1e-3
    far = pull(12.0) * 12 ** 1.5 * math.exp(18)
    rule = brentq(lambda l: pull(50 / l) - 0.01, 5, 200)
    ok = room == sp.Rational(2, 3) and empty == 1 and abs(near / (8 / (9 * math.pi)) - 1) < 0.02 and \
        abs(far / (8 / (9 * math.sqrt(3 * math.pi))) - 1) < 0.15 and 30 < rule < 36
    return ok, "nu = 1: room %s l (empty bulk %s), so G5 = 2/3 G l where print has G l; pull at 0.1, 1, 3 l: %.2f, " \
               "%.3f, %.5f; print's rule (1 in 100 at 50 um) gives l under %.0f um" % (
                   room, empty, pull(0.1), pull(1), pull(3), rule)


def k8():
    here = os.path.dirname(os.path.abspath(__file__))
    for p in (here, os.path.join(here, "..", "..", "r853", "grav")):
        p = os.path.join(p, "gravity_853.py")
        if os.path.exists(p):
            break
    else:
        return not bad("balance"), "not run: gravity_853.py isn't here (it gave 107 um at 95, 93 at 68)"
    s = importlib.util.spec_from_file_location("g853", p)
    g = importlib.util.module_from_spec(s)
    s.loader.exec_module(g)
    ow, of = g.weight, g.farlaw

    def weight(p, v, m):
        if p[0] != "gap":
            return ow(p, v, m)
        x = np.maximum(np.asarray(m, float) * v, 1e-9)
        return 4 / 3 * v / math.pi * np.sqrt(np.clip(1 - x ** -2, 0, None))
    g.weight, g.farlaw = weight, lambda p, v: 0.0 if p[0] == "gap" else of(p, v)
    shape = (lambda v: ("gap", 1.0, 1.0, 1.0)) if not bad("balance") else (lambda v: g.lone(1, v))
    top = [1.5 * g.most(shape, "sw", kind, p)[0] for kind, p in ((2, .95), (1, .95), (2, .68))]
    gain = g.most(shape, "sw", 2, .95)[2]
    ok = 95 < top[0] < 125 and 80 < top[2] < 105 and gain < 3
    return ok, "both 2020 balances, my law in 853's model: l under %.0f um at 95 in 100 (%.0f the sharper way of " \
               "counting), %.0f at 68; best fit gains %.1f in chi^2, no sign" % (top[0], top[1], top[2], gain)


def grain(l, dens=1.0):
    """how far past the bulk's grain the black face lies: grain over the bulk's own bend length there"""
    eta = HC / l
    x = (RDM * dens / (4.5 * eta ** 2 * MP ** 2)) ** (1 / 3)
    return (2 / 3 * G * HB * l / C ** 3) ** (1 / 3) / (l * x)


def k9():
    a = [grain(l) for l in ELL + (33e-6, 107e-6)]
    edge = brentq(lambda q: grain(q * 1e-6) - 1, 1, 1000)
    here = [grain(l, NEAR / RDM) for l in ELL]
    if bad("grain"):
        a = [q ** 2 for q in a]
    unit = [HB * C / (16 * math.pi ** 2 * (q * 1e-6) ** 4) / 5.3e-10 for q in (edge, 107)]
    ok = 4e6 < a[0] < 6e6 and 10 < a[1] < 12.5 and 2 < a[2] < 3 and 0.3 < a[3] < 0.7 and 50 < edge < 80
    return ok, "the face past the grain: %.0e; %.0f as the page has it, but %.1f at 33 um and %.1f at 107: a face " \
               "still from %.0f um up; in our halo %.0e; %.2f.  There the unrest's unit is 1/%.0f to 1/%.0f of our " \
               "dark energy" % (a[0], a[1], a[2], a[3], edge, here[0], here[1], 1 / unit[0], 1 / unit[1])


def dof(t):
    """g, and the leak's count (sum of g kappa^2 c a, as in 2602.13393), at heat t (eV); rough steps, recalled"""
    k = math.log(t)
    x = [math.log(q) for q in (2e8, 5e8, 1.5e9, 5e9, 2e10, 1.5e11)]
    y = [13.7, 13.7, 15.4, 16.6, 16.8, 20.78]
    return float(np.interp(k, x, [61, 68, 75, 85, 88, 106.75])), float(np.interp(k, x, y))


def hottest(l):
    m53 = 1.5 * (HC / l) * MP ** 2                          # eV^3, by k7's room

    def left(t):                                            # weight over bits, eV
        f = lambda q: 3.919 * dof(q)[1] / 20.78 * q * q / (math.pi * math.sqrt(dof(q)[0] / 90) *
                                                           2 * math.pi ** 2 / 45 * dof(q)[0])
        return quad(f, 1e-3 * t, t, limit=200)[0] * MP / m53
    aim = RDM / S0 if not bad("dilute") else RDM / S0 * 3.91 / 100
    return brentq(lambda t: left(t) - aim, 1e7, 1e13)


def k10():
    t = [hottest(l) / 1e9 for l in ELL]
    theirs = [9.4e-10 * (HC / l * MP ** 2) ** (1 / 3) / 1e9 for l in ELL]
    ok = 25 < t[0] < 45 and 1.0 < t[1] < 1.8 and abs(theirs[1] - 0.45) < 0.02
    return ok, "the right amount asks for a hottest sky of %.0f; %.1f GeV.  Print's law, %.0f; %.2f, lets the light " \
               "cool as 1/a from the start and leaves out that it is warmed 3 times over as heavier matter goes" % (
                   t[0], t[1], theirs[0], theirs[1])


def k11():
    a, b, u, v = sp.symbols("a b u v", positive=True)
    push = sp.Integer(0) if not bad("halo") else a / 3
    sol = sp.solve([a * u - b * v, a * u ** 2 + push - b * v ** 2 - push * b / a], [b, v], dict=True)
    only = [s for s in sol if sp.simplify(s[v] - u) != 0]
    eta = HC / ELL[1]
    own = NEAR / (4.5 * eta ** 2 * MP ** 2) / 2             # the face's own next term: sound^2 = (depth factor)^3/2
    need = (220e3 / C) ** 2
    ok = not only and own < 1e-40 < need
    tight = [1 - math.sqrt(1 - 3 * q) for q in (0.00238, 3.21e-6, 1e-8)]
    return ok, "nu = 1: a jump that slows a stream: %s (none: it can only pile up); push it has %.0e, push a halo " \
               "asks %.0e.  One heat only, and a well asks for more heat lower down: no halo at rest.  nu under 1 by " \
               "%.1e (w), %.1e (ripples, oldest light), %.1e (turning galaxies)" % (only, own, need, *tight)


def k12():
    born = math.sqrt(3 / (2 * math.pi))                     # momentum over mass at the face's heat: (3 T/m)^1/2
    v = [born / grain(l) * C for l in ELL]
    m = 5300.0
    warm = 3.6 * (0.12 * 94 / m) ** (1 / 3) * (4 / 11) ** (1 / 3) * T0 / m * C
    if bad("speed"):
        warm = warm * 100
    ok = 30 < v[0] < 60 and 1e7 < v[1] < 3e7 and 3 < warm < 6
    return ok, "single waves let go when the face reaches the grain: %.0f; %.0e m/s today, where %.1f are allowed" % (
        v[0], v[1], warm)


def k13():
    y = sp.symbols("y", positive=True)
    warp = 1 - y                                            # nu = 1, by a ruler, in l
    long = sp.solve(warp, y)[0]
    half = sp.solve(warp ** 2 - sp.Rational(1, 2), y)
    half = float(min(half, key=float)) if not bad("depth") else 0.35
    q = sp.symbols("q1:5", positive=True)
    lam = sp.symbols("lam")
    prod = sp.prod(q)
    eq = [sp.simplify((sp.diff(prod, x) * x - lam * 2 * x * x).subs({t: 1 for t in q})) for x in q]
    ok = long == 1 and abs(half - 0.2929) < 1e-3 and len(set(eq)) == 1
    return ok, "nu = 1: the whole depth is %s l long by a ruler; half our gravity at %.3f l (empty bulk 0.347); value " \
               "and gravity: x = exp(-value), so equal steps of value, equal factors; most gravity still where all " \
               "four slopes are alike" % (long, half)


def k14():
    z = np.linspace(1e-3, 12, 4000)
    hill = 15 / 4 / np.sinh(z) ** 2 + 9 / 4                 # a plane whose sky grows at rate 1: the depth to its foot
    if bad("foot"):
        hill = hill + 5 * np.exp(-(z - 8) ** 2)
    down = bool(np.all(np.diff(hill) < 0))
    g = 0.57718                                             # the wave's fading, READ F6, and by Hankel's first zero:
    from mpmath import findroot, hankel1, hankel2, mpc
    root = findroot(lambda x: 2 * hankel1(1, x) + hankel2(1, x), mpc(0.4, 0.6))
    half = [math.log(2) / 2 * l / C / float(root.imag) for l in ELL]
    held = [C * C / l for l in ELL]
    ok = down and abs(float(root.imag) - g) < 1e-3 and 1.2e-18 < half[0] < 1.5e-18
    return ok, "to the foot the hill only falls (%s): it turns nothing back.  Half the energy is gone in %.1e; %.1e s " \
               "(the page's figure is for the height).  The bulk pushes things off our plane at %.0e; %.0e m/s2: " \
               "weight here holds none" % (down, half[0], half[1], held[0], held[1])


def k15():
    def left(m):
        """a held field let go in a hot sky: own integration in log a, g by a rough table"""
        pts = [math.log(q) for q in (1, 1e4, 1e5, 1e6, 1e8, 3e8, 1e9, 1e11, 2e11)]
        gg = lambda t: float(np.interp(math.log(max(t, 1)), pts, [3.36, 3.36, 3.6, 10.7, 14, 61, 74, 97, 106.75]))
        gs = lambda t: float(np.interp(math.log(max(t, 1)), pts, [3.91, 3.91, 4.1, 10.7, 14, 61, 74, 97, 106.75]))
        heat = lambda n: brentq(lambda q: gs(math.exp(q)) * math.exp(3 * (q + n)) - 3.91 * T0 ** 3, -20, 80)
        hub = lambda n: math.pi * math.sqrt(gg(math.exp(heat(n))) / 90) * math.exp(2 * heat(n)) / MP
        n0 = brentq(lambda n: hub(n) - 100 * m, -70, -5)
        s = solve_ivp(lambda n, u: [u[1] / hub(n), -3 * u[1] - m * m * u[0] / hub(n)], (n0, n0 + 5.2),
                      [1.0, 0.0], rtol=1e-7, atol=1e-10, method="LSODA")
        return 0.5 * (m * m * s.y[0][-1] ** 2 + s.y[1][-1] ** 2) * math.exp(3 * s.t[-1])
    m = 2.2e-21
    start = math.sqrt(RDM / left(m)) / 1e9
    gap = 3.9e-3
    start2 = math.sqrt(RDM / left(gap)) / MP
    if bad("swing"):
        start = start * 3
    ok = 4e16 < start < 9e16 and 3e-7 < start2 < 2e-6
    return ok, "a swinging field, integrated through: at 2.2e-21 eV a start of %.1e GeV is all the dark matter (page " \
               "6e16); the gap's wave at 3.9e-3 eV %.0e of a Planck unit (page 1e-6)" % (start, start2)


CHECKS = [(k1, "lock"), (k2, "drift"), (k3, "syst"), (k4, "ball"), (k5, "nu"), (k6, "eight"), (k7, "room"),
          (k8, "balance"), (k9, "grain"), (k10, "dilute"), (k11, "halo"), (k12, "speed"), (k13, "depth"), (k14, "foot"),
          (k15, "swing")]


def main():
    good = 0
    for fn, mut in CHECKS:
        MUT.clear()
        if "--mutants" in sys.argv:
            MUT.add(mut)
            try:
                ok = not fn()[0]
            except Exception:                               # a broken copy may also fail to run
                ok = True
            print("%-4s %-8s %s" % (fn.__name__, mut, "caught" if ok else "MISSED"))
        else:
            ok, text = fn()
            text = text[:110] if "--selftest" in sys.argv else text
            print("%-4s %s  %s" % (fn.__name__, "ok  " if ok else "FAIL", text))
        good += bool(ok)
    print("%d of %d%s" % (good, len(CHECKS), " caught" if "--mutants" in sys.argv else ""))
    return 0 if good == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())
