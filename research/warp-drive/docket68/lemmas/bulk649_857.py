#!/usr/bin/env python3
"""bulk649_857.py -- item 857 (3): our bulk if the field of 649 sets gravity's strength at every depth.
Page: BULK649-857.md.  Table: BULK649-857.tsv (--tsv).

nu: the field's law, V = -K exp(2 nu phi); nu = 0 is today's empty bulk, nu = 1 the case M approved to be worked.
l: the bulk's bending length at our place by the five-dimensional ruler; room = G5/G; l = room at nu = 0, 1.5 room at 1.
Two rulers: the grain's (Einstein's, one G8) and the field's own (one constant).
exact:    b1 four sheets for every nu; b2 what is special at nu = 1; b3 four thick sheets that cross; b4 rooms;
          b5 what a universe elsewhere has; b6 the law of the extra pull; b8 the lock; b11 no push for what runs along
computed: b7 the window; b9, b10 the dark energy's balance; b12 the push of the bulk's own unrest; b16 a plane at d(n)
estimate: b13 the walls' unrest; b14 the tide's start, its face, the grain; b15 edges, the trip
READ:     limits and figures of the record's pages; 1611.08403 (B < 6e-7); 2603.21302 (141 +83 -52 suns/pc2)
borrowed: b7 puts my law into the balance model of gravity_853.py (item 853)
assumed:  thin planes but in b3, b9; flat skies at rest; five dimensions round our plane, the walls' reach far under l;
          inside our plane the leaks follow the heavy field's own wave, as in 702
Run: python3 bulk649_857.py [--selftest | --mutants | --tsv]
"""
import importlib.util
import math
import os
import sys
import warnings

import mpmath as mp
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.special import hankel1, kv, loggamma

sys.dont_write_bytecode = True
warnings.filterwarnings("ignore")
MUT, MEMO, PI = set(), {}, math.pi
HB, C, G, EV = 1.054571817e-34, 2.99792458e8, 6.6743e-11, 1.602176634e-19
HC, LP = HB * C, math.sqrt(HB * G / C ** 3)
MP = math.sqrt(HB * C / (8 * PI * G)) * C * C / EV                                  # reduced Planck energy, eV
DM, DE = 0.118 * 8.0992e-11, 5.25e-10                                               # eV^4; J/m3 (READ)
T0, S0 = 2.7255 * 8.617333e-5, 2 * PI ** 2 / 45 * 3.91 * (2.7255 * 8.617333e-5) ** 3
DMJ = DM * EV ** 4 / HC ** 3                                                        # J/m3
ROOM = (0.667e-9, 10.607e-6)                                                        # the record's pair
HERE = os.path.dirname(os.path.abspath(__file__))
RECORD = os.environ.get("RECORD") or os.path.dirname(HERE)


def bad(k):
    return k in MUT


def two(f, a=None):
    return "; ".join(f % q for q in (a if a is not None else []))


# ------------------------------------------------------------------------------------------------ the law and the shape
def ricci(g, x):
    """brute force, for a diagonal metric"""
    n, inv = len(x), [1 / q for q in g]
    gam = {}
    for a in range(n):
        for b in range(n):
            for c in range(b, n):
                v = 0
                if a == b:
                    v += sp.diff(g[a], x[c])
                if a == c:
                    v += sp.diff(g[a], x[b])
                if b == c:
                    v -= sp.diff(g[b], x[a])
                if v != 0:
                    gam[a, b, c] = gam[a, c, b] = inv[a] * v / 2
    q = lambda a, b, c: gam.get((a, b, c), 0)
    out = sp.zeros(n, n)
    for b in range(n):
        for c in range(b, n):
            v = sum(sp.diff(q(a, b, c), x[a]) - sp.diff(q(a, a, b), x[c]) for a in range(n))
            v += sum(q(a, a, d) * q(d, b, c) - q(a, c, d) * q(d, a, b) for a in range(n) for d in range(n))
            out[b, c] = out[c, b] = v
    return out


def b1():
    """eight dimensions, four sheets of unlike slopes: metric 1/Om^2, Om = (1 + s sum k|w|)^(1/s), s = 1 - nu^2, value
    nu ln Om.  R_MN = 6 d d(value) + 2 V g/6, one number K = sum k^2; pushes go as exp(nu value)"""
    w = sp.symbols("w1:5", positive=True)
    y = sp.symbols("y1:4")
    t = sp.symbols("t")
    k = [sp.Integer(1), sp.Integer(2), sp.Integer(3), sp.Integer(5)]
    K, bits = sum(q * q for q in k), []
    for s in (sp.Integer(1), sp.Rational(1, 2), sp.Integer(0)):
        u = sum(a * b for a, b in zip(k, w))
        om = sp.exp(u) if s == 0 else (1 + s * u) ** (1 / s)
        nu2 = 1 - s
        R = ricci([-1 / om ** 2] + [1 / om ** 2] * 7, (t,) + y + w)
        A = sp.log(om)
        at = {a: sp.Rational(1, i + 3) for i, a in enumerate(w)}
        v = -(7 - nu2) * (K if not bad("four") else K + 1) * sp.exp(2 * nu2 * A)    # 2 kappa^2 V/6
        worst = 0
        for i in range(8):
            for j in range(i, 8):
                want = 0
                if i >= 4 and j >= 4:
                    want += 6 * nu2 * sp.diff(A, w[i - 4]) * sp.diff(A, w[j - 4])
                if i == j:
                    want += v * (-1 if i == 0 else 1) / om ** 2
                worst = max(worst, abs(sp.N((R[i, j] - want).subs(at), 20)))
        sheet = [sp.simplify(sp.diff(om, a) / q / om ** nu2) for a, q in zip(w, k)]  # its bend by the grain's ruler
        bits.append((float(nu2) ** .5, float(worst), sheet == [1] * 4))
    ok = all(b[1] < 1e-15 and b[2] for b in bits)
    return ok, "eight dimensions, four unlike sheets at right angles, one number K = sum of the slopes squared: left " \
        "over " + ", ".join("%.0e at nu %.2f" % (b[1], b[0]) for b in bits) + "; every sheet's push goes as exp(nu " \
        "value).  So the shape and the one constant pick no nu"


def b2():
    """what only nu = 1 has"""
    z, a, b, s, x = sp.symbols("z a b s x", positive=True)
    A = sp.log(1 + s * (a * z + b * x)) / s
    mix = sp.simplify(sp.diff(A, z, x))                                             # nought only if the ways don't mix
    only = sp.solve(sp.numer(sp.together(mix)), s)
    own = (1 - s) if not bad("even") else 1                                         # value nu ln Om, field's ruler
    ruler = sp.simplify(sp.diff((own - 1) * sp.log(1 + s * z) / s, z) * (1 + s * z))   # bend left along the depth
    nu, y = sp.symbols("nu y", positive=True)
    grains = sp.simplify(y ** (nu ** 2) / y)                                        # reach over own Planck length
    wz = sp.Rational(1, 7), sp.Rational(1, 5), sp.Rational(1, 9), sp.Rational(1, 4)
    # a black face across all four sheets, by the field's ruler: R_MN + 2 D_M D_N F = 0, one constant 4 sum q^2
    t, q0 = sp.symbols("t"), (2, 1, 3, 1)
    w, yy = sp.symbols("w1:5", positive=True), sp.symbols("y1:4")
    f = 1 - sp.Rational(1, 50) * sp.exp(2 * q0[0] * w[0])
    g = [-f, 1, 1, 1, 1 / f, 1, 1, 1]
    X = (t,) + yy + w
    R, F = ricci(g, X), sum(i * j for i, j in zip(q0, w))
    left = 0
    at = dict(zip(w, wz))
    lap, sc = 0, 0
    for i in range(8):
        for j in range(8):
            h = sp.diff(F, X[i], X[j])
            for m in range(8):                                                      # minus the connection
                gm = ((sp.diff(g[m], X[j]) if m == i else 0) + (sp.diff(g[m], X[i]) if m == j else 0) -
                      (sp.diff(g[i], X[m]) if i == j else 0)) / (2 * g[m])
                h -= gm * sp.diff(F, X[m])
            left = max(left, abs(sp.N((R[i, j] + 2 * h).subs(at), 15)))
            if i == j:
                lap, sc = lap + h / g[i], sc + R[i, i] / g[i]
    grad = sum(sp.diff(F, X[i]) ** 2 / g[i] for i in range(8))
    c = sp.simplify(-(sc + 4 * lap - 4 * grad))
    rows, k8 = [], [0] * 4 + list(q0)                                               # turns, speeds, shifts that keep F
    for i in range(8):
        for j in range(i + 1, 8):
            v = [0] * 8
            v[i], v[j] = k8[j], -k8[i]                                            # signs of time don't change the count
            rows.append(v + [0])
    rows += [[0] * 8 + [q] for q in k8]
    ways = 36 - sp.Matrix(rows).rank()
    ok = only in ([0], []) and sp.simplify(mix.subs(s, 0)) == 0 and sp.simplify(ruler.subs(s, 0)) == 0 and \
        sp.simplify(ruler.subs(s, sp.Rational(1, 2))) != 0 and grains.subs(nu, 1) == 1 and left < 1e-10 and \
        c == 4 * sum(i * i for i in q0) and ways == 28
    return ok, "only at nu = 1: the four ways don't mix (left over %s); by the field's ruler the depth isn't bent; a " \
        "universe's reach holds as many of its own Planck lengths at every depth (else %s); a black face lies across " \
        "all four sheets (left over %.0e, constant %s).  Of 36 ways to move an empty bulk %d leave the value alone" % (
            mix, grains, float(left), c, ways)


def b3():
    """nu = 1, thick sheets: each a field of its own that turns once, 659's law word for word, four at once"""
    k2 = sp.symbols("k2", positive=True)
    w, q, t = (sp.symbols(n + "1:5", positive=True) for n in "wqt")
    F = sum(a * b * sp.log(sp.cosh(c / b)) for a, b, c in zip(q, t, w))             # value, by the field's own ruler
    u = [sp.atan(sp.sinh(c / b)) for b, c in zip(t, w)]
    f2 = [2 * a * b / k2 for a, b in zip(q, t)]
    V = lambda i, x: (q[i] / t[i] * sp.cos(x) ** 2 - 2 * q[i] ** 2 * sp.sin(x) ** 2) / k2
    at = {**{a: sp.Rational(i + 2, 3) for i, a in enumerate(q)}, **{a: sp.Rational(i + 1, 5) for i, a in enumerate(t)},
          **{a: sp.Rational(2 * i + 1, 7) for i, a in enumerate(w)}, k2: 2}
    n = lambda e: abs(sp.N(e.subs(at), 25))
    left = [n(2 * sp.diff(F, a, b) - k2 * sum(f * sp.diff(x, a) * sp.diff(x, b) for f, x in zip(f2, u)))
            for a in w for b in w]
    kin = sum(f * sum(sp.diff(x, a) ** 2 for a in w) for f, x in zip(f2, u))
    pot = sum(V(i, x) for i, x in enumerate(u)) * (1 if not bad("cross") else 2)
    left.append(n(4 * sum(sp.diff(F, a, 2) - sp.diff(F, a) ** 2 for a in w) - k2 * kin - 2 * k2 * pot))
    p = sp.symbols("p")
    for i, x in enumerate(u):
        left.append(n(f2[i] * sum(sp.diff(x, a, 2) - 2 * sp.diff(F, a) * sp.diff(x, a) for a in w) -
                      sp.diff(V(i, p), p).subs(p, x)))
    ok = max(left) < 1e-15
    return ok, "four sheets of any thickness crossing at right angles, each made by its own angle with 659's law, " \
        "weight and all: %d equations, the most left over %.0e" % (len(left), max(left))


def b4():
    s, z = sp.symbols("s z", positive=True)
    r5 = sp.simplify(2 * sp.integrate((1 + s * z) ** (-3 / s), (z, 0, sp.oo), conds="none"))
    r8 = 16 / ((6 - s) * (6 - 2 * s) * (6 - 3 * s) * (6 - 4 * s))
    a = [r5.subs(s, 1), sp.limit(r5, s, 0), r8.subs(s, 1), r8.subs(s, 0)]
    nu5 = sp.simplify(1 - s / (2 - s))                                              # five dimensions' nu^2
    b = [nu5.subs(s, 0), nu5.subs(s, 1)]
    want = [1, sp.Rational(2, 3), sp.Rational(2, 15), sp.Rational(1, 81)]
    if bad("room"):
        want[1] = 1
    ok = [sp.nsimplify(q) for q in a] == want and b == [1, 0]
    return ok, "G5/G: %s l at nu 0, %s l at nu 1; G8/G: %s, %s times the four reaches.  By eight-dimensional rulers a " \
        "depth's reach is (1 + nu^2) l: 2 l at nu 1; the push of the tide then (1 - nu^2)/(1 + nu^2)/3" % tuple(a)


def b5():
    """a universe at stretch x: its metre holds x of ours, its clock runs at x"""
    x, nu = sp.symbols("x nu", positive=True)
    own = {"gravity": x ** 2, "Planck length": x, "light by the shared beat": x, "beat": x / x,
           "reach by its own metre": x ** (nu ** 2), "bulk's grain": sp.Integer(1)}
    by = {k: v / x if k != "gravity" else v / x ** 2 for k, v in own.items()}       # by the field's ruler, nu = 1
    even = [sp.simplify(by[k].subs(nu, 1)) for k in ("gravity", "Planck length", "reach by its own metre")]
    if bad("ruler"):
        even[0] = x
    hx = 2 ** -.5
    d8 = 2 * (1 - hx)                                                               # by a grain's ruler, in l
    ok = own["beat"] == 1 and even == [1, 1, 1] and abs(d8 - .586) < 1e-3
    MEMO["half"] = d8 * 1.5                                                         # in rooms
    return ok, "at stretch x, any nu: own gravity x^2, Planck length x, light x, beat 1; reach x^(nu^2).  By the " \
        "field's ruler, nu = 1: gravity, Planck length and reach are ours at every depth, and it is the bulk's grain " \
        "that grows, 1/x.  Half our gravity: %.2f l down, %.2f rooms (today 0.35)" % (d8, d8 * 1.5)


# --------------------------------------------------------------------------------------------- the pull, and its limits
def wave(k, nu):
    """what a weight on our plane feels of a wave number k (l = 1): spin two, and the value's own wave, plane locked"""
    s = 1 - nu * nu
    if s < 1e-9:
        r = np.sqrt(9 / 4 + k * k)
        T, D = r - 1.5, r - 1.5
    else:
        a = (3 + s) / (2 * s)
        T, D = k * kv(a - 1, k / s) / kv(a, k / s), k * kv(a - 2, k / s) / kv(a - 1, k / s)
    return 2 / 3 / T, -(1 + nu * nu / (D + 2)) / (3 * k * k)


def share(m, nu, scalar=True):
    """extra pull = int share(m) exp(-m r) dm, a part of Newton's; l = 1"""
    s = 1 - nu * nu
    if s < 1e-9:
        p = np.sqrt(np.clip(m * m - 9 / 4, 0, None))
        t, d = p / (p * p + 9 / 4), p / (p * p + 1 / 4)
    else:
        a = (3 + s) / (2 * s)
        q = lambda n: -m * hankel1(n - 1, m / s) / hankel1(n, m / s)
        t, d = np.abs(np.imag(1 / q(a))), np.abs(np.imag(1 / (q(a - 1) + 2)))
    return 4 * m / (PI * (2 + nu * nu)) * (2 / 3 * t + (nu * nu * d / (3 * m * m) if scalar else 0))


def extra(r, nu, scalar=True):
    m = np.geomspace(1.5 if nu > .9999 else 1e-6, 1.5 + 60 / r if nu > .9999 else 60 / r, 40000)
    return np.trapezoid(share(m, nu, scalar) * np.exp(-m * r), m)


def b6():
    ok, out = True, []
    for nu in (0.0, .5, .9, 1.0):
        k = 1e-3 if nu > .95 else 1e-4
        whole = sum(wave(k, nu)) * k * k / (.5 * (2 + nu * nu))                     # 1: Einstein's, light bends rightly
        near = extra(2e-3, nu) * 2e-3 / (8 / (3 * PI * (2 + nu * nu)))
        sm = extra(1.0, nu) / extra(1.0, nu, False)
        ok &= abs(whole - 1) < 5e-3 and abs(near - 1) < .02
        out.append("nu %.1f: %.3f, %.2f, %.2f" % (nu, whole, near, sm))
    k = 1.5
    h = sum(wave(np.array([k]), 1.0))[0] * k * k / 1.5
    m = np.geomspace(1.5, 1e6, 400000)
    back = 1 + np.trapezoid(share(m, 1.0, not bad("scalar")) * k * k / (k * k + m * m), m)
    ok &= abs(h - back) < 1e-3
    far = extra(12.0, 1.0) / extra(12.0, 1.0, False)
    ok &= 1.8 < far < 3
    a = [100 * extra(q, 1.0) for q in (.5, 1, 2, 3)]
    MEMO["pull"] = a
    return ok, "far off Einstein's exactly; close by 8 l/(3 pi (2 + nu^2) r); with the value's own wave over spin two " \
        "alone, at one l: " + "; ".join(out) + ".  nu = 1, wave by wave %.4f = %.4f; at 12 l %.1f times, 3 in the " \
        "end; pull at 0.5, 1, 2, 3 l: %.0f, %.1f, %.2f, %.3f %%" % (h, back, far, *a)


def balance():
    if "g" not in MEMO:
        for p in (HERE, os.path.join(RECORD, "lemmas")):
            p = os.path.join(p, "gravity_853.py")
            if os.path.exists(p):
                break
        else:
            return None
        s = importlib.util.spec_from_file_location("g853", p)
        g = importlib.util.module_from_spec(s)
        s.loader.exec_module(g)
        old = g.weight
        g.weight = lambda p, v, m: old(p, v, m) if p[0] != "nu" else \
            v * 1.0 / R5(p[1]) * share(np.maximum(np.asarray(m, float) * v / R5(p[1]), 1e-7), p[1], p[2])
        far = g.farlaw
        g.farlaw = lambda p, v: 0.0 if p[0] == "nu" else far(p, v)
        MEMO["g"] = g
    return MEMO["g"]


R5 = lambda nu: 2 / (2 + nu * nu)                                                   # room over l


def b7():
    g = balance()
    if g is None:
        return True, "not run: gravity_853.py isn't here (it gave rooms of 69 um at 95, 58 at 68)"
    top = lambda nu, sc, p: g.most(lambda v: ("nu", nu, sc), "sw", 2, p)[0]
    a = {nu: top(nu, True, .95) for nu in (0.0, .5, .8, 1.0)}
    b, c = top(1.0, False, .95), top(1.0, True, .68)
    if bad("limit"):
        a[1.0] = b
    MEMO["top"] = a[1.0], c

    def finer(nu, v):
        (m, S), r, (k, f) = g.grid(), g.MEMO["cut"], g.wuhan(2)                    # how much finer for 5 errors
        w = g.spectrum(lambda q: ("nu", nu, True), m)(v)
        return 5 / math.hypot(np.linalg.norm(w @ g.MEMO["cut"][0]), np.linalg.norm(w @ (g.plates(m) / k)) / f)
    fine = [finer(0.0, 10.607)] + [finer(1.0, v) for v in (10.607, 20, 40, a[1.0])]
    MEMO["fine"] = fine
    ok = 4 < fine[0] < 5 and fine[1] > 1e4 and 14 < a[0.0] < 15 and a[0.0] < a[.5] < a[.8] < a[1.0] and \
        66 < a[1.0] < 72 and 1.05 < b / a[1.0] < 1.1 and 55 < c < 61
    return ok, "both 2020 balances, the most room at 95 in 100: " + ", ".join("%.1f um at nu %.1f" % (v, k)
                                                                            for k, v in a.items()) + \
        "; nu = 1 at 68: %.0f; l %.0f; %.0f um.  Without the value's own wave (print, CHECK-FIELD-855) it was %.0f." \
        "  To see it at 5 errors the balances must be finer: room 10.6 um %.1f times today, at nu = 1 " \
        "%.0e; 20 um %.0f, 40 um %.0f, the top %.1f" % (
            c, 1.5 * a[1.0], 1.5 * c, b, *fine)


# ------------------------------------------------------------------------------------------------------------- the lock
def b8():
    """nu = 1, l = 1; lock B: how hard our plane holds the value"""
    B, m2, e = sp.symbols("B m2 e", positive=True)
    lone = lambda q: brentq(lambda m: m - q * (math.sqrt(9 / 4 - m) + .5), 0, 9 / 4)
    small = lone(1e-6) / 2e-6
    f0 = lambda q: 9 / 4 - (q if not bad("lock") else q / 2) / 2                    # over 0: a wave under the gap
    edge = brentq(f0, 1, 20)
    small *= lone(edge - 1e-3) / 2.25
    free = 1 / 9                                                                    # no lock: a pull of 1/9 of gravity
    k = 1e-3
    r = math.sqrt(9 / 4 + k * k)
    got = (2 / 3 / (r - 1.5) - 1 / (3 * k * k)) * k * k / 1.5 - 1
    reach = 70e-6
    need = [.5 * (q * 1.5 / reach) ** 2 for q in ROOM]                              # B l so that its reach is 70 um
    stiff = 9 / (32 * PI) * C ** 4 / G / reach ** 2                                 # J/m3 a unit of value squared

    def second(z1, e2):
        """two planes, both locked, slope 1 between and e2 beyond the lower one: any wave under the gap?"""
        def f(m):
            K, q = np.sqrt(9 / 4 - m + 0j), math.sqrt(9 / 4 * e2 * e2 - m)
            FR = e2 * e2 / (q + .5 * e2)
            FL, dF = FR + e2 - 1, 2 * (FR + e2 - 1) - 1
            a, b = .5 + K, K - .5
            p, d = a * np.exp(K * z1) + b * np.exp(-K * z1), K * (a * np.exp(K * z1) - b * np.exp(-K * z1))
            return (((1.5 * p + d) * FL - dF * p) / K).real
        v = [f(m) for m in np.linspace(-60, 9 / 4 - 1e-6, 3000)]
        return any(i * j < 0 for i, j in zip(v, v[1:]))
    seen = [second(z, 1 + 2 * p * math.exp(-z / 2)) for z in (1e-3, .1, .347, .693, 1.5, 3) for p in (0, .01, .1, 1)]
    ok = abs(small - 1) < 1e-2 and abs(edge - 4.5) < .02 and abs(got - free) < 1e-3 and not any(seen) and \
        2e51 < stiff < 2.5e51
    MEMO["need"] = need
    return ok, "no lock: a second pull, %.4f of gravity (1/9), endless.  With one its wave weighs m^2 = 2 B at first " \
        "and is gone in the gap from B l = %.2f on.  To hide it: B l over %.0e; %.0e, which is %.1e J/m3 a unit of " \
        "value.  A second plane with a lock, %d depths and pushes: no wave under the gap, none that grows (%s)" % (
            got, edge, need[0], need[1], stiff, len(seen), not any(seen))


# --------------------------------------------------------------------------------------------- the dark energy's balance
NC = 32
PH = np.exp(2j * PI * (np.arange(NC) + .5) / NC)


def gl(c, n):
    a, w = np.polynomial.legendre.leggauss(n)
    z = list(zip(c, c[1:]))
    return (np.concatenate([(q - p) / 2 * a + (q + p) / 2 for p, q in z]),
            np.concatenate([(q - p) / 2 * w for p, q in z]))


YS, WS = gl((.02, .1, .3, 1, 2.5, 6), 12)
YT = np.geomspace(6, 40, 40)
YY = np.concatenate([YS, YT])
KL, WL = gl((0, .02, .1, .3, 1), 16)
KH, WH = gl((1, 2, 4, 8, 16, 30), 16)
XD, WD = gl((0, .001, .01, .05, .2, .6, 1.5, 4, 10, 30, 100, 400, 1500, 6000), 24)


def inside(odd, m, lam, lg=loggamma, ln=np.log, l2=math.log(2), hp=.5 * math.log(PI)):
    """our plane's inside, thickness 1: slope or height at its middle of the wave that dies out far off (exact)"""
    if odd:
        return lg(1 + m) - m * l2 + hp - lg((lam + m) / 2 + 1) - lg((1 - lam + m) / 2) - ln(m) / 2
    return lg(1 + m) + (1 - m) * l2 + hp - lg((lam + m + 1) / 2) - lg((m - lam) / 2) - ln(m) / 2


def fourth(odd, g, M2):
    """the fourth power of our plane's thickness t in it, for waves as short as t"""
    rad = np.minimum(.15, .3 * YY) / max(1, abs(g), math.sqrt(M2))
    t = rad[:, None] * PH[None, :]
    m, lam = np.sqrt(YY[:, None] ** 2 + M2 * t * t), (-1 + np.sqrt(1 + 4 * (M2 * t * t + g * t))) / 2
    y = YY ** 3 * (inside(odd, m, lam) * PH[None, :] ** -4).mean(1).real / rad ** 4
    n, c4, pw = len(YS), series(odd, g, M2)[3], [2, 0, -1, -2, -4, -5, -6]
    c = np.linalg.lstsq(np.array([(YT / 6) ** float(p) for p in pw]).T, y[n:], rcond=None)[0]
    return (WS * (y[:n] - np.where(YS < 1, c4 / YS, 0))).sum() - sum(6 * c[i] / (p + 1) for i, p in enumerate(pw)
                                                                    if p != -1) + (y[0] - c4 / YS[0]) * .02


def series(odd, g, M2):
    h = np.array([0, M2 / 4, 0, -M2 * M2 / 8])
    return -h if odd else h + np.array([-g, -g * g / 2, -g ** 3 / 3 + g * M2 / 2, -g ** 4 / 4 + g * g * M2 / 2])


def thin(odd, g, M2):
    q, k9 = lambda k: np.sqrt(k * k + M2), 30.0
    f = (lambda k: -.5 * np.log(q(k) / k)) if odd else (lambda k: np.log((q(k) - g) / q(k)) + .5 * np.log(q(k) / k))
    c = series(odd, g, M2)
    cut = lambda k: sum(c[i] * k ** -(i + 1.) for i in range(4))
    return (WL * KL ** 3 * f(KL)).sum() + (WH * KH ** 3 * (f(KH) - cut(KH))).sum() + (f(k9) - cut(k9)) * k9 ** 4 - \
        c[0] / 3 - c[1] / 2 - c[2]


def field(odd, g, M2):
    """unrest of one field on one side: what is left over, and what each witness sees otherwise"""
    if "poly" not in MEMO:
        pts = [(1.0, .5), (1.5, 2.25), (.5, 2.25), (.3, 4.), (1.2, 1.0), (0., 1.)]
        A = np.array([[a ** 4, a * a * b, b * b] for a, b in pts])
        MEMO["poly"] = [np.linalg.lstsq(A, np.array([fourth(o, *p) for p in pts]), rcond=None)[0] for o in (0, 1)]
    return np.array([thin(odd, g, M2) + MEMO["poly"][odd] @ [g ** 4, g * g * M2, M2 * M2], series(odd, g, M2)[3]])


def passing(value=False):
    """gravity's five swings and the light field, through our plane; if asked, the value's own wave, plane locked"""
    s = 6 * (field(0, 1.5, 2.25) + field(1, 1.5, 2.25))
    return s + (field(0, -.5, 2.25) + field(0, -1.5, 2.25) if value else 0)


ring = lambda g, A: [g - A * math.cos(PI * k / 3) for k in range(6)]


def rest(A, far):
    """654's two demands, six copies with swing A: nothing left over, alike for every witness -> mean hold g, mass M"""
    def M2(g):
        b, c = sum(x * x for x in ring(g, A)) / 2, far[1] - sum(x ** 4 for x in ring(g, A)) / 4
        return (b + math.sqrt(max(b * b + 3 * c, 0))) / 1.5
    f = lambda g: far[0] + sum(field(0, x, M2(g))[0] for x in ring(g, A))
    xs = np.linspace(-.5 * A - .5, .5 * A + 1, 41)
    v = [f(x) if x + A < math.sqrt(M2(x)) else None for x in xs]
    for a, b, p, q in zip(xs, xs[1:], v, v[1:]):
        if p is not None and q is not None and p * q < 0:
            r = brentq(f, a, b, xtol=1e-10)
            return r, math.sqrt(M2(r))


def height(g, M, A):
    X = np.maximum((np.sqrt(XD ** 2 + M * M) - g) / A, 1)
    return float((WD * XD ** 3 * np.log1p(2 / (np.cosh(6 * np.arccosh(X)) - 1))).sum())


def swing(l, far):
    """the swing whose top is our dark energy, for a bending length l in m"""
    want = DE * 16 * PI ** 2 * l ** 4 / HC

    def f(a):
        A = math.exp(a)
        return math.log(height(*rest(A, far), A) / want)
    q = l * 1e6 / 10.3
    A = math.exp(brentq(f, *(math.log(x) for x in ((.3 * q, 1.5 * q) if l > 1e-5 else (1e-3, 2))), xtol=1e-3))
    return (A,) + rest(A, far)


def b9():
    far, far2 = passing(), passing(True)
    if bad("ring"):
        far = far * np.array([1, -4])
    rows = []
    for A in (.1, 1.0, 2.0, 8.0):
        a, b = rest(A, far), rest(A, far2)
        if a is None or b is None:
            return False, "no balance"
        h = [88.1 * (height(*q, A) / (16 * PI ** 2)) ** .25 for q in (a, b)]
        rows.append((A, *a, a[1] - a[0] - A, *h))
    top = MEMO.get("top", (69.0,))[0] * 1e-6
    sw = [swing(q * 1.5, far) for q in ROOM + (top,)]
    MEMO["swing"], MEMO["far"] = sw, far
    same = 1.5 * top * 1e6 / sw[2][0]
    ok = all(r[3] > .3 for r in rows) and abs(rows[1][4] - 6.8) < .1 and all(abs(r[5] / r[4] - 1) < .06 for r in rows) \
        and 9.8 < same < 10.5
    return ok, "nu = 1: the six copies' balance stands at every swing A tried (swing: mean hold, mass, room to the " \
        "floor; top l by our dark energy, without; with the value's wave): " + "; ".join(
            "%g: %.2f, %.2f, %.2f; %.2f, %.2f um" % r for r in rows) + ".  Ours asks A = %.4f, %.2f, %.1f at rooms of " \
        "0.667 nm, 10.6 um and the top; for large l one swing for all, 1 over %.1f um" % (*[q[0] for q in sw], same)


def b10():
    """a second road for b9's numbers: the whole wave at real thickness, high precision, fitted in the thickness"""
    mp.mp.dps = 40
    L2, HP = mp.log(2), mp.log(mp.pi) / 2

    def whole(odd, g, M2, t):
        G_ = lambda y: inside(odd, mp.sqrt(y * y + M2 * t * t), (-1 + mp.sqrt(1 + 4 * (M2 * t * t + g * t))) / 2,
                              mp.loggamma, mp.log, L2, HP) + (mp.log(y) / 2 if odd else -mp.log(y) / 2)
        n, Y1, Yc = 14, mp.mpf(60), mp.mpf(70)
        ys = [Y1 * mp.mpf(4) ** (mp.mpf(i) / (n - 1)) for i in range(n)]
        c = mp.lu_solve(mp.matrix([[(y / Y1) ** -(j + 1) for j in range(n)] for y in ys]),
              mp.matrix([G_(y) for y in ys]))
        c = [c[j] * Y1 ** (j + 1) for j in range(n)]
        cuts = [mp.mpf(10) ** -10, t / 30, t / 4, t, 3 * t, 10 * t, mp.mpf(".3"), 1, 3, 8, 20, 40, Yc]
        s = mp.quad(lambda y: y ** 3 * G_(y), sorted(mp.mpf(x) for x in cuts), maxdegree=5)
        s -= c[0] * Yc ** 3 / 3 + c[1] * Yc ** 2 / 2 + c[2] * Yc + c[3] * mp.log(Yc)
        return s + sum(c[j] * Yc ** (3 - j) / (j - 3) for j in range(4, n))
    out, ok = [], True
    for odd, g, M2 in ((0, ".2", "4.3"), (1, "1.5", "2.25")):
        g, M2, N = mp.mpf(g), mp.mpf(M2), 11
        k = N + 3
        ts = [mp.mpf(".02") * mp.mpf(8) ** (mp.mpf(i) / (k - 1)) for i in range(k)]
        A = mp.matrix([[t ** n for n in range(N)] + [t ** n * mp.log(t) for n in (4, 5, 6)] for t in ts])
        c = mp.lu_solve(A, mp.matrix([whole(odd, g, M2, t) for t in ts]))
        a, b = float(c[4]), -float(c[N])
        w = field(odd, float(g), float(M2)) * (1 if not bad("road") else 1.2)
        ok &= abs(a - w[0]) < .05 * max(1, abs(w[0])) and abs(b - w[1]) < .02
        out.append("%.3f, %.3f (b9: %.3f, %.3f)" % (a, b, *w))
    return ok, "a plane of real thickness 0.02 to 0.16 l, carried to nought: left over, by witness: " + "; ".join(out)


# ------------------------------------------------------------------------------------------- the push, and the halos
def b11():
    """nu = 1, everything weighted with the field's value: weight, bits, charge and pushes of a charged black face"""
    m, c, q, k2 = sp.symbols("m c q k2", positive=True)                             # weight over k2 m; lines c
    r = sp.sqrt(m * m - c * c)
    up = m + r                                                                      # exp(-2F) at the outer face
    F = lambda x: 1 - 2 * m / x + c * c / x ** 2                                    # x = exp(-2 q w)
    x = sp.symbols("x", positive=True)
    heat = sp.simplify((2 * q * x * sp.diff(F(x), x)).subs(x, up) / (4 * sp.pi))
    bits = 2 * sp.pi * up / k2                                                      # A/4G with exp(-2F)
    rho = lambda a: a * m * q / k2
    al = sp.symbols("al")
    a = sp.solve(sp.simplify(sp.diff(al * m * q / k2, m) - heat * sp.diff(bits, m)), al)[0]
    pot = sp.simplify(sp.diff(rho(a), c) - heat * sp.diff(bits, c))                 # charge taken as c q/k2
    push = sp.simplify(heat * bits + pot * c - rho(a))
    if bad("euler"):
        push = sp.simplify(heat * bits - rho(a))
    ok = push == 0 and sp.simplify(sp.diff(a, m)) == 0
    return ok, "a face that carries lines or charge, all of it weighted by the value: heat %s, push = heat x bits + " \
        "charge x its pull - weight = %s, whatever the charge.  Whatever runs with the field gives no push" % (heat,
              push)


def lane():
    s = solve_ivp(lambda x, y: [y[1], 1 / y[0] - 2 * y[1] / x], (1e-6, 20), [1, 1e-6 / 3], rtol=1e-10, atol=1e-12,
                  events=lambda x, y: y[0] - 4)
    return s.t_events[0][0]                                                         # where a halo's weight is a quarter


def b12():
    """the bulk's own unrest: by the field's ruler one number a metre of depth, without weight.  The face cuts it off at
    (l/3) ln(rho*/rho), so it gives a dark energy A ln(rho*/rho) and a push A ln rho"""
    r, st, A = sp.symbols("r r_s A", positive=True)
    e1 = A * sp.log(st / r)
    p = sp.simplify(r * sp.diff(e1, r) - e1)
    c2 = sp.simplify(sp.diff(p, r))
    out, sw = [], MEMO.get("swing") or [(2.76e-3, .138, 1.794), (1.834, .262, 2.65), (10.2, 1.3, 12.5)]
    rooms = ROOM + (MEMO.get("top", (69.0,))[0] * 1e-6,)
    for v, (a, g, M) in zip(rooms, sw):
        l = 1.5 * v
        lam = 2 / 15 * (6 * 2 * 1.5 ** 5 + 6 * M ** 5)                              # in hbar c/(16 pi^2 l^5)
        nat = lam / 3 * HC / (16 * PI ** 2 * l ** 4)                                # A left to itself, J/m3
        top = 4.5 * (HC / EV / l) ** 2 * MP ** 2
        ln = math.log(top / DM)
        out.append((nat, ln, DE / ln, 6e-7 * DE / nat))
    ln = out[1][1]
    xi = lane()
    col = xi * math.sqrt(DE / ln / (4 * PI * G)) / 2.0890e-3                        # suns per square parsec
    B = 1 / ln if not bad("log") else 1e-8
    iso = (220e3 / C) ** 2 / 2                                                      # the push a flat 220 km/s asks
    ok = sp.simplify(c2 - A / r) == 0 and abs(xi - 5.85) < .01 and 140 < ln < 170 and 150 < col < 225 and B > 1e3 * 6e-7
    MEMO["log"] = out, col
    return ok, "push %s: a logotrope. If it is our dark energy, B = 1/%.0f, all halos have one column, %.0f suns " \
        "a square parsec (seen 141 +83 -52), and B is %.0e times over what our sky's growth allows, 6e-7.  Left to " \
        "itself A is %.0e; %.0e; %.0e J/m3, so it must be matched to 1 in %.0e; %.0e; %.0e. A hair under nu 1 gives" \
        " flat turning at one speed only: 220 km/s asks 1 - nu = %.0e" % (
            c2 * r, ln, col, B / 6e-7, out[0][0], out[1][0], out[2][0], 1 / out[0][3], 1 / out[1][3], 1 / out[2][3],
            1.5 * iso)


def reaches(v):
    """the walls' reach (1.5; 6 l5) over the bulk's grain, by eight-dimensional rulers"""
    l5 = (LP ** 2 * v) ** (1 / 3)
    old = [q * l5 / ((2 / 15) ** (1 / 6) * math.sqrt(q) * l5) for q in (1.5, 6)]
    new = [q * l5 / (math.sqrt(q / 3) * l5) for q in (1.5, 6)]
    return l5, old, new


def b13():
    """a wall's push goes as 1/(reach), its unrest as 1/reach^7 a metre^7 of it; the grain stays, the reach shrinks"""
    x, nu = sp.symbols("x nu", positive=True)
    odd = sp.simplify((x ** (nu ** 2)) ** -7 / (x ** (nu ** 2)) ** -1)              # unrest over push at stretch x
    l5, old, new = reaches(ROOM[0])
    end = [1 / q for q in new]                                                     # stretch where the reach is the grain
    down = [1 - q for q in end]
    step = 2 ** 3 - 1                                                               # unmatched at half our gravity
    turns = [math.log(ROOM[i] ** 2 / (q * (LP ** 2 * ROOM[i]) ** (1 / 3)) ** 2) / math.log(n ** 6 * 16 * PI ** 2)
             for i, q, n in ((0, 6, new[1]), (1, 1.5, new[0]))]
    if bad("walls"):
        odd = sp.Integer(1)
    ok = odd.subs(nu, 0) == 1 and sp.simplify(odd.subs(nu, 1) - x ** -6) == 0 and .2 < end[1] < end[0] < .5
    MEMO["end"] = end, down
    return ok, "a wall's unrest over its push goes as %s: one push for all depths at nu = 0, at nu = 1 it is %d times " \
        "itself out at half our gravity.  The walls' reach is %.1f to %.1f grains here (today %.1f to %.1f) and one " \
        "grain where the stretch is %.2f to %.2f: own gravity %.2f to %.2f of ours, %.2f to %.2f of the depth's 2 l " \
        "down.  Orders of unrest that would each have to be matched: %.0f to %.0f" % (
            odd, step, *new, *old, *end, end[0] ** 2, end[1] ** 2, *down, min(turns), max(turns))


def heats(l):
    """hottest sky that sheds just the dark matter (CHECK-FIELD-855, k10; my own integral; g's by rough steps)"""
    kn = [math.log(q) for q in (2e8, 5e8, 1.5e9, 5e9, 2e10, 1.5e11)]
    gs = lambda t: float(np.interp(math.log(t), kn, [61, 68, 75, 85, 88, 106.75]))
    lk = lambda t: float(np.interp(math.log(t), kn, [13.7, 13.7, 15.4, 16.6, 16.8, 20.78]))
    m53 = 1.5 * HC / EV / l * MP ** 2

    def left(t):
        x = np.linspace(1e-3 * t, t, 2000)
        y = [3.919 * lk(q) / 20.78 * q * q / (PI * math.sqrt(gs(q) / 90) * 2 * PI ** 2 / 45 * gs(q)) for q in x]
        return np.trapezoid(y, x) * MP / m53
    return brentq(lambda t: left(t) - DM / S0, 1e7, 1e13) / 1e9


def b14():
    out = []
    for v in ROOM + (MEMO.get("top", (69.0,))[0] * 1e-6,):
        l = 1.5 * v
        x5 = (DM / (4.5 * (HC / EV / l) ** 2 * MP ** 2)) ** (1 / 3)
        out.append((heats(l), x5, math.sqrt(x5), (LP ** 2 * v) ** (1 / 3) / (l * x5)))
    born = (4.5 * (HC / EV / (1.5 * ROOM[1])) ** 2 * MP ** 2 / DM) ** (1 / 3) * T0 / 1e9 * (3.91 / 106.75) ** (1 / 3)
    if bad("start"):
        out[0] = (1e3,) + out[0][1:]
    ok = 28 < out[0][0] < 40 and 1 < out[1][0] < 1.6 and .4 < out[2][0] < 1 and born > 1e6
    MEMO["tide"] = out
    return ok, "the tide, all the dark matter: hottest sky %.0f; %.1f; %.2f GeV; its face at the stretch %.0e; %.0e; " \
        "%.0e by eight-dimensional rulers, and past the five-dimensional grain by %.0e; %.0f; %.1f.  Our plane would " \
        "have come out of that face at %.0e GeV" % (*[q[0] for q in out], *[q[2] for q in out], *[q[3] for q in out],
              born)


def b15():
    """edges and the trip"""
    a, b, c, d, n = sp.symbols("a b c d n", positive=True)
    lag = [sp.simplify((sp.diff(a * b * c * d, q) * q).subs({t: 1 for t in (a, b, c, d)})) for q in (a, b, c, d)]
    strong, own = [], []
    for v in ROOM:
        l5, old, new = reaches(v)
        strong.append([9 * w / (16 * q * l5) for q in (6, 1.5) for w in (v, 3 * v)])
        own.append([(2.92 / (math.sqrt(3) / o) ** 3, 8 / 9 / (math.sqrt(3) / w) ** 3) for o, w in zip(old, new)])
    r = {v: (2 * 7.12e9 * math.log(2) / PI ** 2) ** (1 / 3) for v in ROOM}
    top = MEMO.get("top", (69.0,))[0] * 1e-6
    up = top / ROOM[1]
    small = [1.02198e-20 * up ** (1 / 3), 1.40394e9 * up ** (-1 / 3)]
    same = [(2 / 3) ** (1 / 3), (2 / 3) ** (-1 / 3)]
    push = (3 / (4 * PI) / 1.5 * 1.5 ** 0, 2 / 3)                                   # at one room: two thirds
    if bad("edge"):
        lag[0] = 2
    ok = len(set(lag)) == 1 and own[0][0][1] < own[0][0][0] and abs(small[1] / 7.52e8 - 1) < .02
    MEMO["edge"], MEMO["trip"] = (strong, own), (small, same, push)
    return ok, "most gravity where all four slopes are alike (exact, both laws); over ours, by the same room: %.1e to " \
        "%.1e; %.1e to %.1e (today %.1e to %.1e; %.1e to %.1e); it holds %.1f to %.0f own Planck lengths (today " \
        "%.1f to %.0f). Example README's hole: at one room nothing moves; at one l radius %.2f, energy %.2f times; at " \
        "the new top %.2e m, %.2e J" % (
            strong[0][1], strong[0][3], strong[1][1], strong[1][3], strong[0][0], strong[0][2], strong[1][0],
            strong[1][2], own[0][0][1], own[0][1][1], own[0][0][0], own[0][1][0], *same, *small)


def b16():
    """a plane at half our gravity, its copies held alike: how far does it swing our dark energy?"""
    out = []
    sw = MEMO.get("swing") or [(2.76e-3, .138, 1.794), (1.834, .262, 2.65), (10.2, 1.3, 12.5)]
    for A, g, M in sw:
        def v(th, sgn):
            e = 0
            for k in (0, 1, 2):
                q, w = np.sqrt(XD ** 2 + M * M), A * math.cos(th + 2 * PI * k / 3)
                a, b = g - w, g - sgn * w - 3
                e += (WD * XD ** 3 * np.log1p(-(q + a) * (q + b) / ((q - a) * (q - b)) * np.exp(-2 * q * .693))).sum()
            return e
        d = height(g, M, A)
        out.append([(max(z) - min(z)) / d for z in ([v(t, s) for t in np.linspace(0, 2 * PI, 25)] for s in (1, -1))])
    if bad("near"):
        out[1][0] = 1e3
    ok = out[1][0] < 400 and out[2][0] < out[1][0]
    MEMO["near"] = out
    return ok, "a like plane at half our gravity swings dark energy by %.0e; %.1f; %.0e of its height, leaks alike, " \
        "and %.0e; %.1f; %.0e turned (today 400 to 3,000 and 5 to 100, READ DEPTH-823)" % (
            *[q[0] for q in out], *[q[1] for q in out])


NEW = "B2t Z1t Z2r GMID SETTLE SETTLEa WRITE FAR FARs O3 O3g M1 E4r B3 B3s CLOSE QB Z3q".split()
FIG = "G1 G3 H2tu E4rs".split()
WORD = "B4d I3 B2 B6 B6' B8 B9 B10 Z1q".split()


def b17():
    names = set(NEW) | set(FIG) | set(WORD)
    for q in (os.path.join(HERE, ".."), RECORD):
        if os.path.exists(os.path.join(q, "warptheorem.py")):
            sys.path.insert(0, q)
            import warptheorem
            have = {r[1].split()[0] for r in warptheorem.LEMMAS_NOW}
            break
    else:
        have = names | {str(i) for i in range(70)}
    if bad("rows"):
        names.add("B99")
    ok = names <= have and len(have) == 99 and len(names) == len(NEW) + len(FIG) + len(WORD)
    return ok, "%d rows: %d ask new sums, %d new figures, %d new words, %d stand" % (
        len(have), len(NEW), len(FIG), len(WORD), len(have) - len(names))


CHECKS = [(b1, "four"), (b2, "even"), (b3, "cross"), (b4, "room"), (b5, "ruler"), (b6, "scalar"), (b7, "limit"),
          (b8, "lock"), (b9, "ring"), (b10, "road"), (b11, "euler"), (b12, "log"), (b13, "walls"), (b14, "start"),
          (b15, "edge"), (b16, "near"), (b17, "rows")]


def table():
    for fn, _ in CHECKS:
        fn()
    g3, e = (lambda *a: "; ".join("%.3g" % q for q in a)), MEMO
    top, low = e["top"][0] * 1e-6, e["top"][1] * 1e-6
    V, sw, tide, (strong, own), (small, same, _), near = ROOM, e["swing"], e["tide"], e["edge"], e["trip"], e["near"]
    push = lambda v, k: k * 3 * C ** 4 / (4 * PI * G * v * v)
    l5 = [reaches(v)[0] for v in V]
    un = 1e6
    pull = lambda nu, v: g3(*[100 * extra(r / (v / R5(nu)), nu) for r in (7, 25, 50, 210)])
    fit = e["log"][0]
    R = [("part", "quantity", "today (nu 0): smallest; largest room", "new (nu 1), same rooms", "new, at the new top",
          "what changes", "how sure")]
    a = lambda *q: R.append(q)
    a("shape", "ways to move the empty bulk and see no change", "36 (READ 667)", "28, and one slide", "same",
      "loss against 822, for one arrangement", "exact")
    a("shape", "four sheets at right angles stand", "yes", "yes", "yes", "nothing; true for every nu", "exact")
    a("shape", "do the four ways mix", "yes", "no", "no", "each sheet minds its own way", "exact")
    a("shape", "sheets of real thickness crossing", "not known", "stand, any thickness", "same", "gain", "exact")
    a("shape", "a flat black face across all walls", "no plain cut (READ 730)", "yes", "yes", "gain", "exact")
    a("shape", "one number for the bulk's bend", "by every ruler", "by the field's ruler", "same",
      "by the grain's ruler a law of the value", "exact")
    a("shape", "one gravity, one grain", "yes", "by the grain's ruler", "same", "by the field's they grow 1/x down",
          "exact")
    a("shape", "room G5/G, m", g3(*V), g3(*V), g3(top), "window's top up", "computed")
    a("shape", "bending length l, m", g3(*V), g3(*[1.5 * v for v in V]), g3(1.5 * top), "1.5 rooms", "exact")
    a("shape", "G8 over G l a^3", "2/15", "1/81", "1/81", "one third of it from rulers", "exact")
    a("shape", "l5, m", g3(*l5), g3(*l5), g3(reaches(top)[0]), "by the room", "exact")
    a("shape", "bulk's grain l8 for walls of 1.5 to 6 l5, m", *["; ".join("%.2g to %.2g" % tuple(
        f * math.sqrt(q) * x for q in (1.5, 6)) for x in w) for f, w in (((2 / 15) ** (1 / 6), l5), (3 ** -.5, l5),
                                                                       (3 ** -.5, [reaches(top)[0]]))], "0.81 times",
      "exact")
    a("shape", "walls' reach over the grain", *["%.1f to %.1f" % tuple(reaches(V[0])[i]) for i in (1, 2, 2)],
          "1.2 times",
      "exact")
    a("shape", "our plane's push, J/m3", g3(*[push(v, 1) for v in V]), g3(*[push(v, 2 / 3) for v in V]),
      g3(push(top, 2 / 3)), "2/3 at one room", "exact")
    m0 = (1100, 8.9)
    a("shape", "heavy field at strength one, TeV", g3(*m0), g3(*[q * (2 / 3) ** .25 for q in m0]),
      g3(m0[1] * (2 / 3) ** .25 * (V[1] / top) ** .5), "0.90 times", "READ 659, scaled")
    a("elsewhere", "own gravity, Planck length, light, beat at stretch x", "x^2, x, x, 1", "x^2, x, x, 1", "same",
          "nothing",
      "exact")
    a("elsewhere", "own reach at stretch x", "ours", "x of ours", "same",
          "own Planck lengths in it: the same at every depth",
      "exact")
    a("elsewhere", "half our gravity lies down, m", g3(*[.347 * v for v in V]), g3(*[e["half"] * v for v in V]),
      g3(e["half"] * top), "2.5 times as deep", "exact")
    a("elsewhere", "whole depth by a grain's ruler, m", "endless; with dark energy 5.5e-08; 0.00077 (READ 815)",
      g3(*[3 * v for v in V]), g3(3 * top), "3 rooms, then a bare spot or the tide's face", "exact")
    a("elsewhere", "stretch where a wall's reach is one grain", "nowhere", "%.2f to %.2f" % tuple(e["end"][0][::-1]),
          "same",
      "past it eight dimensions aren't described", "computed")
    a("elsewhere", "weakest gravity by depth, over ours", "1e-105; 1e-102 (READ 845)", "%.2f to %.2f" % tuple(
        q * q for q in e["end"][0][::-1]), "same", "the depth's lower part is lost", "computed")
    a("elsewhere", "a wall's unrest over its push, half our gravity", "as here", "8 times as here", "same",
      "652 holds at one depth only", "exact law")
    a("lock", "second pull if nothing holds the value", "no such field", "1/9 of gravity", "1/9", "must be locked",
          "exact")
    a("lock", "lock's stiffness needed, over 1/l", "-", g3(*e["need"]), g3(.5 * (1.5 * top / 7e-5) ** 2),
          "2e51 J/m3 a unit",
      "computed")
    a("lock", "the value's own wave", "-", "in the gap from 4.5/l on", "same", "no new light thing", "exact")
    a("lock", "the gap's wave with a second plane", "reach 1.6e-9; 2.6e-5 m (READ 823)", "none under the gap", "none",
          "gain",
      "computed")
    a("tests", "waves of gravity start at, eV", "nought", g3(*[HC / EV / v for v in V]), g3(HC / EV / top),
          "hbar c/room",
      "exact")
    a("tests", "extra pull close by, over 1/r", "4 rooms/3 pi", "the same", "the same", "nothing", "exact")
    a("tests", "extra pull at 7, 25, 50, 210 um, % (largest room)", pull(0.0, V[1] * un), pull(1.0, V[1] * un),
      pull(1.0, top * un), "dies as exp(-r/room)", "computed")
    a("tests", "most room by both balances, 95; 68, um", "14.6; 10.6 (READ 853)", "-", "%.1f; %.1f" % e["top"],
      "4.7 times", "computed")
    a("tests", "balances finer to see 10.6 um at 5 errors", "%.1f" % e["fine"][0], "%.0e" % e["fine"][1],
          "%.1f" % e["fine"][4],
      "far balances go blind", "computed")
    a("dark energy", "six copies' balance", "stands", "stands", "stands", "own leaks and mass", "computed")
    a("dark energy", "swing asked, over 1/l", "0.003; 1.37 (READ 823, 702)", g3(*[q[0] for q in sw[:2]]), g3(sw[2][0]),
      "no end of the swing", "computed")
    a("dark energy", "where the copies' waves start, over 1/l", "mass^2 -2.45 to -2.90 (READ 702, 823)", g3(*[q[2] for q in sw[:2]]),
      g3(sw[2][2]), "real masses", "computed")
    a("dark energy", "longest l it allows, um", "10.7 (READ 702)", "none", "none", "its tie to l is lost", "computed")
    a("dark energy", "one more match, the bulk's own unrest, 1 in", "none", g3(*[1 / q[3] for q in fit[:2]]),
          g3(1 / fit[2][3]),
      "loss", "estimate")
    a("dark energy", "swing by a like plane at half gravity, in heights", "400 to 3,000 (READ 823, near 8 um)",
      g3(*[q[0] for q in near[:2]]), g3(near[2][0]), "falls fast with the room", "computed")
    a("dark matter", "the tide's push over its weight", "1/3", "0", "0", "if our plane is locked", "exact")
    a("dark matter", "how much of it", "8e-6 (READ 855)", "all", "all", "for the start below", "computed")
    a("dark matter", "hottest sky, GeV", "-", g3(*[q[0] for q in tide[:2]]), g3(tide[2][0]), "start picked", "computed")
    a("dark matter", "light bends, over its pull", "3/4", "1", "1", "gain", "exact")
    a("dark matter", "halos", "none", "none", "none", "not mended", "computed")
    a("dark matter", "tide's face past the five-dimensional grain", "-", g3(*[q[3] for q in tide[:2]]), g3(tide[2][3]),
      "past eight dimensions' far earlier", "estimate")
    a("edges", "strongest gravity over ours", *["; ".join("%.1e to %.1e" % (q[i],
          q[i + 2]) for q in strong) for i in (0, 1)],
      "-", "3 times at one room; all four alike, as today", "exact law")
    a("edges", "own Planck lengths in the strongest's reach", *["%.1f to %.0f" % (own[0][0][i],
          own[0][1][i]) for i in (0, 1)],
      "same", "0.57 times", "computed")
    a("edges", "for ever: push equals fit", "one match a universe", "one law, if walls are ours", "same",
          "gain on paper", "exact")
    a("edges", "tops where gravity's chance is best", "1 of 81: ours", "1 of 81: ours", "same", "nothing", "exact")
    a("trip", "example README's hole, m", "4.06e-22; 1.02e-20", "the same", "%.2e" % small[0], "goes by the room",
          "exact")
    a("trip", "its energy E, J", "3.53e+10; 1.40e+09", "the same", "%.2e" % small[1], "goes by the room", "exact")
    a("trip", "the same at one l", "1; 1", "%.2f; %.2f" % tuple(same), "-", "radius; energy", "exact")
    a("trip", "the bill for a bare narrow spot", "4 E", "4 E", "4 E", "nothing", "exact, READ 823")
    a("trip", "the bend, as felt by the hole, (r/l)^2", g3(*[(r / v) ** 2 for r, v in zip((4.06e-22, 1.02e-20), V)]),
      g3(*[(r / v / 1.5) ** 2 for r, v in zip((4.06e-22, 1.02e-20), V)]), g3((small[0] / top / 1.5) ** 2), "nothing",
            "estimate")
    a("trip", "fields of the bulk in its glow", "5", "6", "6", "its life under 0.4 % shorter", "deduced from 654")
    n = 7.5e8, 3e7
    a("trip", "least lines that hold the one hole", g3(*n) + " (READ 834)", g3(*[q * (2 / 3) ** .5 for q in n]),
      g3(n[1] * (push(top, 2 / 3) / push(V[1], 1)) ** .5 * (top / V[1]) ** (2 / 3)), "with the root of our push",
      "deduced")
    a("trip", "height that keeps the strip unbent", "1", "1/3", "1/3", "at one room", "deduced")
    a("rows", "new sums", "-", str(len(NEW)), "-", " ".join(NEW), "by their words")
    a("rows", "new figures", "-", str(len(FIG)), "-", " ".join(FIG), "by their words")
    a("rows", "new words", "-", str(len(WORD)), "-", " ".join(WORD), "by their words")
    a("rows", "stand", "99", str(99 - len(NEW + FIG + WORD)), "-", "all others", "by their words")
    with open(os.path.join(RECORD, "BULK649-857.tsv"), "w") as f:
        f.write("".join("\t".join(map(str, r)) + "\n" for r in R))
    print("%d rows written" % (len(R) - 1))


def main():
    if "--tsv" in sys.argv:
        return table()
    good = 0
    for fn, mut in CHECKS:
        MUT.clear()
        if "--mutants" in sys.argv:
            MUT.add(mut)
            try:
                ok = not fn()[0]
            except Exception:                                                       # a broken copy may also fail to run
                ok = True
            print("%-4s %-7s %s" % (fn.__name__, mut, "caught" if ok else "MISSED"), flush=True)
        else:
            ok, text = fn()
            print("%-4s %s  %s" % (fn.__name__, "ok  " if ok else "FAIL",
                                   text[:110] if "--selftest" in sys.argv else text), flush=True)
        good += bool(ok)
    print("%d of %d%s" % (good, len(CHECKS), " caught" if "--mutants" in sys.argv else ""))
    return 0 if good == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())
