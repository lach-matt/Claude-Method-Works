#!/usr/bin/env python3
"""check_clocks_795.py -- second reader's sums for CLOCKS-795.md (item 795, 796).  Page: CHECK-CLOCKS-795.md.

Own code, own road; nothing is imported from the page's script or the record.  Units: the hole's radius c = 1,
light's speed 1, five dimensions, f = 1 - 1/r^2, r* = r + ln((r-1)/(r+1))/2; v = t + r* (light going in), u = t - r*
(coming out); sewing "time kept": u = v + A; "mirror": u = 2m - v.  U = -e^-u, V = e^v are smooth on both faces.
  exact:    k1 (law of a low hop), k2, k4, k5 (orders of events), k7, k9, k10, k11, k12
  computed: k1 (light traced by steps through U, V), k3 (free fall; the paper's 4D loop), k5 (angles), k6, k8
  READ:     1611.04336 (whole): both joins v -> u = v - 2 r0, its eq. 33; N = 2.5e28 bits; l5 = c/1.52e9; a = 8.5e-18
            and 2.1e-16 m; writes 3.7e25, 2.2e28, 9.3e28 clocks; planes' rings 22 to 49 degrees up (CORE-792 C8)
  assumed:  Einstein's law outside, a round still hole, thin light; every sewing is a rule put in by hand
Closed here: how shares are found or read, coupled sides, states of light that keep a face quiet.
Run: python3 check_clocks_795.py [--selftest | --mutants]
"""
import math
import random
import sys
import time

import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq

HB, CL, EV = 1.054571817e-34, 299792458.0, 1.602176634e-19
N, L5 = 2.5e28, 1 / 1.52e9
A_M = (8.5e-18, 2.1e-16)
WR = (3.7e25, 2.2e28, 9.3e28)
K = 3 * N * math.log(2) / (4 * math.pi)                       # E a / (hbar c)
PAUSE = 2 * (math.log(2 / L5) - 1)                            # clocks: up to one least length and down again
MUT = None


def m(k):
    return MUT == k


def near(x, y, tol):
    return abs(x - y) <= tol * abs(y)


def rstar(r):
    return r + 0.5 * math.log((r - 1) / (r + 1))


# --------------------------------------------------------------------------------- light traced through both faces
def rad(w):
    """r from w = -U V = e^{2r} (r - 1)/(r + 1), smooth through the face at w = 0"""
    x = max(w, -0.5) * 2 * math.exp(-2)                       # r - 1, first guess
    for _ in range(60):
        e = math.exp(2 * (1 + x))
        g, dg = e * x / (2 + x) - w, e * (2 * x / (2 + x) + 2 / (2 + x) ** 2)
        x -= g / dg
        if abs(g) < 1e-15:
            break
    return 1 + x


def hop(deg):
    """light that leaves the white face at U = -1 (u = 0), goes round by deg and meets the black face: v there"""
    def end(q, full=False):
        # ds^2 = -F dU dV + r^2 dp^2, F = (r + 1)^2 e^{-2r}/r^2; spin per push q; start at V = 0, U = -1, r = 1
        def F(r):
            return (r + 1) ** 2 * math.exp(-2 * r) / r**2

        def rhs(_, y):
            U, V, p, a, b = y                                 # a = dU, b = dV
            r = rad(-U * V)
            Fr = F(r)
            dF = Fr * (2 / (r + 1) - 2 - 2 / r)               # by r
            dr = -Fr / 2                                      # d r / d(UV), checked in k1
            rU, rV = V * dr, U * dr
            dp = q / r**2
            return [a, b, dp, -dF * rU / Fr * a * a - 2 * r * rV * dp * dp / Fr,
                    -dF * rV / Fr * b * b - 2 * r * rU * dp * dp / Fr]
        F1 = 4 * math.exp(-2)
        b0 = q * q / F1                                       # light: F a b = q^2 with a = 1
        ev = lambda _, y: y[0]
        ev.terminal, ev.direction = True, 1
        s = solve_ivp(rhs, (0, 1e4), [-1.0, 0.0, 0.0, 1.0, b0], events=ev, rtol=1e-10, atol=1e-13, method="DOP853")
        y = s.y_events[0][0]
        return math.log(y[1]), math.degrees(y[2])
    lo, hi = math.radians(deg) * 0.3, min(math.radians(deg) * 1.5, 1.0)
    while end(hi)[1] < deg:
        hi *= 1.15
    q = brentq(lambda x: end(x)[1] - deg, lo, hi, xtol=1e-12)
    return end(q)[0]


def low(phi):
    """exact law of a low hop: near the sphere the shape is flat, F dU dV = dp^2 with F = 4/e^2"""
    return 2 * math.log(phi) + 2 - math.log(4 if not m("K1") else 2)


HOPS = {}


def hp(d):
    if d not in HOPS:
        HOPS[d] = hop(d)
    return HOPS[d]


def k1():
    r = sp.symbols("r", positive=True)
    w = sp.exp(2 * r) * (r - 1) / (r + 1)
    F = (r + 1) ** 2 * sp.exp(-2 * r) / r**2
    good = sp.simplify(1 / sp.diff(w, r) - F / 2) == 0 and sp.simplify(F.subs(r, 1) - 4 * sp.exp(-2)) == 0
    got = [hp(d) for d in (0.5, 5, 10)]
    ok = good and near(got[0], low(math.radians(0.5)), 1e-3) and near(got[1], low(math.radians(5)), 5e-3) \
        and near(got[0], -8.87, 1e-3) and near(got[1], -4.26, 2e-3)
    z = brentq(lambda d: hop(d), 30, 45, xtol=1e-3)
    pl = [hp(44.4), hp(98.2)]
    ok = ok and near(z, 38.5, 3e-3) and near(pl[0], 0.34, 0.03) and near(pl[1], 2.7, 0.03)
    return ok, "low hop: v - u = 2 ln(angle) + 2 - 2 ln 2; 0.5, 5, 10 degrees: %.2f, %.2f, %.2f; nought at %.1f; 44 " \
        "and 98 degrees: +%.2f, +%.2f" % (*got, z, *pl)


def way(r0=3.0):
    """light from r0 round the hole to r0 on the other side, by its push b"""
    def leg(b, what):
        rt = brentq(lambda r: r * r / math.sqrt(r * r - 1) - b, math.sqrt(2) + 1e-9, 50)
        D = math.sqrt(r0 - rt)

        def g(x):
            r = rt + x * x
            q = max(1 - (1 - 1 / r**2) * b * b / r**2, 1e-300)
            if x < 1e-6:
                q = x * x * 2 * (1 - 2 / rt**2) / (rt * (1 - 1 / rt**2)) + 1e-300
            return 2 * x / math.sqrt(q) * (b / r**2 if what else 1 / (1 - 1 / r**2))
        return 2 * quad(g, 1e-7, D, limit=200)[0]
    b = brentq(lambda y: leg(y, 1) - math.pi, 2.0001, 2.9)
    return leg(b, 0)


def k2():
    """the loop by hand, one bulk, faces all round, time kept, A = 5: every step forward in time, home before leaving"""
    A, h = 5.0, low(math.radians(0.5))
    t, rows, spot = 0.0, [("in, ours", 0.0)], 0
    for n in range(2):
        t += A
        rows.append(("out", t))
        t += h * (1 if not m("K2") else -1)                   # mutant: hop read as if it took time
        rows.append(("in", t))
        spot += 180
    # each hop goes from the white face to the black one: from (U<0, V=0) to (U=0, V>0), both steps forward
    fwd = all(-math.exp(-rows[i][1]) < 0 < math.exp(rows[i + 1][1]) for i in (1, 3))
    gain = -t
    loops = math.ceil((2 * rstar(3) + way() + A) / gain) if gain > 0 else None
    ok = fwd and spot == 360 and near(t, 2 * (A - 8.868), 1e-3) and loops is not None
    return ok, "A = 5: " + ", ".join("%s %.2f" % s for s in rows) + "; same spot, %.1f clocks early; after %s rounds " \
        "word is out at 3 c before the README left 3 c" % (gain, loops)


def fall(e2, dim):
    """free fall straight up out of a white face and down into the black one: v in - u out; smooth on the faces"""
    f = (lambda r: 1 - 1 / r**2) if dim == 5 else (lambda r: 1 - 1 / r)
    rm = 1 / math.sqrt(1 - e2) if dim == 5 else 1 / (1 - e2)
    e = math.sqrt(e2)
    star = rstar(rm) if dim == 5 else rm + math.log(rm - 1)

    def g(x):                                                 # r = rm - (rm - 1) x^2; du = dr / (s (e + s))
        r = rm - (rm - 1) * x * x
        s = math.sqrt(max(e2 - f(r), 0))
        return 2 * (rm - 1) * x / (s * (e + s)) if s > 0 else 2 * math.sqrt((rm - 1) / abs(
            (2 if dim == 5 else 1) / rm ** (3 if dim == 5 else 2))) / e
    return 2 * star + 2 * quad(g, 0, 1, limit=200)[0]


def k3():
    """the paper: two skies, both faces joined both ways, u = v - 2 r0 (its 27, 28); closed when v in - u out = 2 r0"""
    gap = 2.0 if not m("K3") else 0.0
    e4 = 1 / math.sqrt(brentq(lambda x: fall(x, 4) - gap, 0.02, 0.9))
    e5 = 1 / math.sqrt(brentq(lambda x: fall(x, 5), 0.02, 0.9))
    b = e4 * e4 - 1
    G = lambda k: 1 / b - math.log(b + 1) + math.log(4) + (1 + 3 * b) / (2 * b**1.5) * (
        math.pi / 2 - math.atan((b - 1) / (k * math.sqrt(b))))
    ok = near(e4, 2.7288, 1e-4) and near(e5, 3.192, 1e-3) and abs(G(2)) < 1e-6 and abs(G(1)) > 0.02
    return ok, "a body closes its loop at rest over energy %.4f (print 2.5666), five dimensions %.3f; eq. 33 is met " \
        "with its lost 2 (%.1e), not as printed (%.3f)" % (e4, e5, G(2), G(1))


# ----------------------------------------------------------------------- the mirror that is "safe", and what mends it
def k4():
    """one bulk, u = 2 mid - v, black takes only v <= mid - g, white gives only u >= mid + g; hops above a floor"""
    floor = -PAUSE                                            # a hop no lower than one least length
    rng = random.Random(2)

    def loop(g):
        hit = 0
        for _ in range(4000):
            v0 = v = -g - rng.uniform(0, 60)
            for _ in range(2):
                u = -v
                h = rng.uniform(floor, 0)
                v = u + h
                if v > -g:
                    break
            else:
                hit += v <= v0
        return hit
    h = -8.0
    v1 = -1.0
    v2 = -v1 + h                                              # in at -1, out at 1, hop -8: in at -7, out at 7, hop -8
    v3 = -v2 + h
    pause = PAUSE / 2 if not m("K4") else 5.0
    bare, mended = loop(0.0), loop(pause)
    ok = v2 <= 0 and v3 == v1 and bare > 100 and mended == 0
    return ok, "black till the middle, white after: in %.0f, out %.0f, in %.0f, out %.0f, in %.0f: closed; %d of " \
        "4000 tries early; with %.1f clocks between the two: %d" % (v1, -v1, v2, -v2, v3, bare, 2 * pause, mended)


def k5():
    """who may be black and who white: gap in angle that forbids every loop for a passage A"""
    need = {}
    for A in (-2.0, 0.0, 5.0, 10.0):
        need[A] = brentq(lambda d: hop(d) + A, 0.2, 120, xtol=1e-2) if A < 6 else math.degrees(
            2 * math.exp(-1 - A / 2))
    half = low(math.radians(1.0))                             # our half black, theirs white: 1 degree over the middle
    ok = near(need[0.0], 38.5, 3e-3) and need[-2.0] > 44.4 and half < 0 and near(need[5.0], 3.46, 0.02)
    if m("K5"):
        ok = need[-2.0] < 44.4                                # mutant: the paper's own sewing taken as harmless
    return ok, "angle needed between black and white: " + ", ".join("%.2f degrees for A = %.0f" % (v, k) for k, v in
                                                                    need.items()) + \
        "; by halves a hop of 1 degree gains %.1f clocks" % -half


def k6():
    """one bulk, sewn on the face: the README's own first light shuts the white face for what comes out later"""
    d = 1.03 / K                                              # one quantum over the whole
    g = -2 - math.log(d / 4)                                  # r* = -g/2 at the face it leaves behind, r^2 = 1 + d
    # two thin sheets of light that cross at rc: f_after * f_before = f_in f_out; is the way out still open?
    def out(gap, dd):
        z = brentq(lambda y: 1 + math.exp(y) + 0.5 * (y - math.log(2 + math.exp(y))) + gap / 2, -60, 1)
        rc = 1 + math.exp(z)
        return 1 - (1 + dd) / rc**2 > 0
    dd = 1e-6
    g6 = -2 - math.log(dd / 4)
    test = out(g6 - 0.01, dd) and not out(g6 + 0.01, dd)
    # its pull elsewhere on the ball: (lap - 3) h = -point, over the round mean
    q = math.sqrt(2)
    h = lambda c: math.sinh(q * (math.pi - c)) / math.sinh(q * math.pi) / (4 * math.pi * math.sin(c)) * 6 * math.pi**2
    mean = quad(lambda c: h(c) * 4 * math.pi * math.sin(c) ** 2, 0, math.pi)[0] / (2 * math.pi**2)

    def ring(deg):                                            # from all of our plane's ring to one spot of theirs
        la = math.radians(deg)
        c = lambda y: math.acos(-math.sin(la) ** 2 + math.cos(la) ** 2 * y)
        return quad(lambda y: h(c(y)) / 2, -1, 1)[0]
    lo, hi = g - math.log(ring(22.2)), g - math.log(ring(49.1))
    if m("K6"):
        g *= 2                                                # mutant: the pull taken at its square
    ok = test and near(g, 63, 0.01) and near(mean, 1, 1e-3) and 63 < lo < hi < 66
    return ok, "one quantum that has gone in shuts the white face to all that leaves %.0f clocks later (%.1f to %.1f " \
        "where the planes meet it); of a write %.0e gets out" % (g, lo, hi, g / WR[0])


# ------------------------------------------------------------------------------------------- sharp energy, two shares
def k7():
    one = [0.5 / K, 0.5 / K / 44] + [0.5 / K / w for w in WR]
    q = [0.5 / 1.03, 1.03 / 0.5 * 44] + [0.5 / 1.03 / w for w in WR]
    gev = [HB * CL / (2 * a) / EV / 1e9 for a in A_M]
    bits = one[0] / (2 / 3 / N) if not m("K7") else one[0] * N
    loose = 0.5 / math.sqrt(1.03 * K)
    want = (1.2e-28, 2.7e-30, 3.3e-54, 5.5e-57, 1.3e-57)
    ok = all(near(x, y, 0.03) for x, y in zip(one, want)) and near(bits, 4.53, 2e-3) and near(gev[0], 11.6, 3e-3) and \
        near(gev[1], 0.47, 3e-3) and near(loose, 8e-15, 0.05) and near(q[1], 90, 0.01) and near(q[2], 1.3e-26, 0.02)
    return ok, "E's spread: %s; %.2f and %.2f GeV, %.2f bits; a quantum's own: %.2f, 1 in %.0f, %s; loose: %.1e" % (
        ", ".join("%.1e" % x for x in one), *gev, bits, q[0], q[1], ", ".join("%.1e" % x for x in q[2:]), loose)


def k8():
    """a thing that comes in, turns and goes out, unfolded on one line: black share = still before the turn"""
    n, L = 4096, 400.0
    x = (np.arange(n) - n / 2) * L / n
    k = 2 * math.pi * np.fft.fftfreq(n, L / n)
    out = []
    for se in (0.5, 0.05, 0.0):                               # spread of E; hbar = 1
        if se:
            psi = np.exp(-(x * se) ** 2 + 5j * x)
        else:
            psi = np.exp(2j * math.pi * round(5 * L / (2 * math.pi)) * x / L)
        psi = psi / np.linalg.norm(psi)
        sh, T = [], np.linspace(-60, 60, 1201)
        for t in T:
            p = np.abs(np.fft.ifft(np.fft.fft(psi) * np.exp(-1j * k * t))) ** 2
            sh.append(p[x < 0].sum())
        sh = np.array(sh)
        both = ((sh > 0.1) & (sh < 0.9)).sum() * (T[1] - T[0])
        out.append((both, sh[0], sh[-1], both * se))
    ok = near(out[0][0], 2.56, 0.05) and near(out[1][0], 25.6, 0.02) and near(out[2][0], 120, 0.02) and \
        abs(out[2][1] - 0.5) < 1e-9 and abs(out[2][2] - 0.5) < 1e-9
    if m("K8"):
        ok = near(out[0][0], out[1][0], 0.1)                  # mutant: how long it is both taken as free of the spread
    hole = [1.28 / K / w for w in (1.0,) + WR]
    return ok, "both at once (each share over a tenth) for %.1f, %.1f clocks at spreads 0.5, 0.05: 1.3 " \
        "hbar/spread; for one clock %.1e E, a write %.0e, %.0e, %.0e; exact E: half and half always" % (
            out[0][0], out[1][0], *hole)


# ------------------------------------------------------------------------------------- whose clock; which order; ways
def k9():
    """all their universe counts against ours, one bulk: our black face sewn to itself, opposite points"""
    k, V, t, A, r3 = sp.symbols("k V t A r3", positive=True)
    free = sp.solve(sp.Eq(k * (k * V), V), k)                 # the sewing done twice must give the point back
    v = t + r3
    theirs = v - r3                                           # our reading where their instrument at 3 c meets it
    same = sp.simplify(theirs - t) == 0
    kept, against = (t + A) - t, (A - t) - t                  # their reading less ours, both kinds
    hour = sp.diff(kept, t) == 0 and sp.diff(against, t) == (-2 if not m("K9") else 0)
    wait = sp.symbols("w", positive=True)
    home = theirs - wait                                      # they wait w of their clock, send it back the same way
    early = sp.simplify(home - t) == -wait
    # nothing can go in at theirs: by their count the face lies in the past of every event outside
    return bool(free == [1] and same and hour and early), "no free number; their instrument at 3 c meets it at our " \
        "same reading; an hour's lead would change by 2 in 1; sent back after w it is home w before it left"


def k10():
    """corridors numbered so that in every sky the mouths of a lower number have shut before a higher one's open"""
    rng = random.Random(4)
    bad = {"ordered": 0, "not": 0}
    for key in bad:
        for _ in range(3000):
            n = rng.randint(2, 5)                             # a ring of n places, n corridors, any passage at all
            win = [[None, None] for _ in range(n)]
            for i in range(n):
                for end in (0, 1):
                    j = i if key == "ordered" and not m("K10") else rng.randint(0, n)
                    win[i][end] = (10 * j, 10 * j + 9)
            now = first = rng.uniform(*win[0][0])
            ok = True
            for i in range(n):
                if i:                                         # wait in that sky till corridor i takes things in
                    lo, hi = win[i][0]
                    ok &= now <= hi
                    now = max(now, rng.uniform(lo, hi))
                now = rng.uniform(*win[i][1])
            bad[key] += ok and now < first
    return bad["ordered"] == 0 and bad["not"] > 50, "rings of 2 to 5 corridors, any passage: home early %d of 3000 " \
        "when all skies agree on the order, %d when they needn't" % (bad["ordered"], bad["not"])


def k11():
    """a fifth and a sixth way.  Two mouths of one bulk, d apart, joined one way: every round takes A + d or more"""
    rng = random.Random(6)
    lost = 0
    for _ in range(4000):
        d, A, v = rng.uniform(5, 50), rng.uniform(0, 100), 0.0
        for _ in range(rng.randint(1, 6)):
            v += A + (d if not m("K11") else hp(0.5)) + rng.uniform(0, 5)   # mutant: white and black side by side
        lost += v < 0
    # a wind: ds^2 = -dt^2 + |dx - w dt|^2.  Forward in time means dt > 0, whatever w is, so t orders all
    t, z, w, s = sp.symbols("t z w s", real=True)
    g = sp.Matrix([[-1 + w**2, -w], [-w, 1]])
    inv = sp.simplify(g.inv()[0, 0]) == -1
    turned = g.subs(w, -w) - g                                # film run back: w -> -w; the same only if w = 0
    one_way = sp.solve(sp.Eq((g[0, 0] + 2 * g[0, 1] * s + s**2), 0), s)      # light along the way: w - 1, w + 1
    slots = sorted(sp.simplify(q - w) for q in one_way) == [-1, 1]
    W = lambda q: -1.5 * math.exp(-q**4)                      # blows down, faster than light within some 0.8 c
    down = quad(lambda q: 1 / (1 - W(q)), -3, 3)[0]
    up_stuck = 1 + W(0.0) < 0
    return bool(lost == 0 and inv and turned != sp.zeros(2) and slots and up_stuck and down < 6), \
        "two mouths apart: %d of 4000 early; a wind through: t orders all, 3 c to -3 c in %.1f clocks (bare 6), " \
        "nothing comes up" % (lost, down)


def k12():
    """what stands still reads the same run back, with lines, planes or spin; so each spot has both faces"""
    r, a, q = sp.symbols("r a q", positive=True)
    f = (1 - 1 / r**2) * (1 - q**2 / r**2)                    # lines of its own; and pushed out of round: f(r, spot)
    still = sp.diag(-f, 1 / f)
    J = sp.diag(-1, 1)
    both = sp.simplify(J * still * J - still) == sp.zeros(2)
    spin = sp.Matrix([[-1, a], [a, 1]])                       # t and angle: turn both
    J2 = sp.diag(-1, -1)
    spins = J2 * spin * J2 == spin
    stream = sp.Matrix([[-1, a], [a, 1]])                     # t and the way through: turning t alone changes it
    breaks = J * stream * J != stream if not m("K12") else J * stream * J == stream
    climb = rstar(3) - (1 + math.log(L5 / 2))
    held = [-(1 + w / 2 - math.log(2)) / math.log(10) for w in WR]
    ok = both and spins and breaks and near(climb, 23.5, 2e-3) and near(PAUSE, 41.7, 1e-3) and near(way(), 8.3, 5e-3)
    ok = ok and near(-held[0], 8e24, 0.01)
    return bool(ok), "still, lined or spinning: the same run back; a stream through isn't; l5 to 3 c %.1f clocks, " \
        "%.1f and %.1f there and back, round the hole %.1f; 10^%.0e c for a write" % (
            climb, PAUSE, 2 * climb, way(), held[0])


CHECKS = (k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11, k12)


def main():
    global MUT
    t0, bad = time.time(), 0
    if "--mutants" in sys.argv:
        for c in CHECKS:
            MUT = c.__name__.upper()
            ok = c()[0]                                       # a crash isn't a catch
            bad += bool(ok)
            print("%-4s mutant %s" % (MUT, "NOT CAUGHT" if ok else "caught"))
    else:
        for c in CHECKS:
            ok, s = c()
            bad += not ok
            print("%-4s %s  %s" % (c.__name__.upper(), "ok  " if ok else "FAIL", s))
    print("%d checks, %d bad, %.1f s" % (len(CHECKS), bad, time.time() - t0))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
