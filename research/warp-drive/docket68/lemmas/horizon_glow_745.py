#!/usr/bin/env python3
"""horizon_glow_745.py -- item 745: can the glow be the event horizon, or particles deflecting off a dense stream there?

M, 745: "can this glow be the event horizon? Or rather particles deflecting off the dense stream of mass that is the
event horizon?"  The page is HORIZON-GLOW-745.md.  Own code; nothing of the record is imported.

Units: the mouth's radius r_h = 1, a clock its light time, c = hbar = 1.  Five dimensions: f = 1 - 1/R^2 outside,
E = 3 pi r_h^2/(8 G5), area 2 pi^2 r_h^3, N = area/(4 G5) (natural units; bits are N/ln 2), l5^3 = G5, r_h = 1.5e9 l5.
The pull k is 1 for an empty hole, and the heat is T = k/(2 pi).
  E1 (exact) THE EDGE WITHOUT A GLOW.  Along the corridor R^2 = x^2 + a^2 (throat a) the stream runs at v = 1/R.  Its top
     speed is 1/a and the pull at a face is sqrt(1 - a^2).  At a = 1 it just reaches light's speed: an edge, no pull.
  E2 (exact) THE STREAM IS THE HOLE'S WEIGHT, AND NOTHING IS IN IT.  v^2 R^2 = 8 G5 E/(3 pi), at every R.  The space it
     runs through is flat, and the density of matter that whoever rides it reads is nought.
  E3 (exact, straight sum, one kind) WHERE THE GLOW IS.  The part that runs out is f^2 (3 - 2 f) of its far value: nought
     at the edge, half at R = sqrt 2, nine tenths at 2.26.  At the edge there is only a flow inward, below nought.
     The net flow is the same everywhere.
  E4 (estimate: a free gas at the local heat) WHAT A HOT LAYER AT THE EDGE COULD HOLD.  Cut at a depth d it holds
     N x (d1/d)^3, d1 = 0.070 l5 for one kind.  At d = l5 and 5 bulk kinds 0.17 percent of N.  For all of N it takes
     some 3,000 kinds, or a depth of 0.12 l5.  A layer with all N would weigh 8/15 E from far off (4D: 3/8, known).
  E5 (exact) DEFLECTION.  A mirror at rest, in steady motion or evenly speeding up gives nothing in an empty sky.  One
     that runs away so that each clock dims by e gives just the glow, k^2/(48 pi).  In a hole that formed by falling the
     part of that mirror is played by the centre of what fell, not by the edge.
  E6 (computed) THE GAIN.  Of such a deflected wave the share that comes out is more than what went in, by n.  For the
     runaway mirror the two amplitudes stand as e^(pi w/k), which is the heat T = k/2 pi.
  E7 (exact) NOTHING DENSE CAN STAND AT THE EDGE.  A still shell with the whole mass, whose pressure is no more than its
     energy, can stand no nearer than R = sqrt(16/15) = 1.033 (4D: 25/24, known).  Made of light, no nearer than 1.155.
  E8 (exact) WHAT ONE MEETS WHO FALLS THROUGH: a stretch of 3 along the way and a squeeze of 1 in each of three
     directions, per r_h^2, adding to nought.
  E9 (estimate, an old argument) 551 AS M CONFIRMED IT.  Two waves that meet head on with the joint energy w show each
     other 1/w, until the hole they make is wider.  The least of it is 0.95 l5.  So the smallest length between two
     things comes out of gravity itself, and a single wave needs no limit.
  E10 (estimate, order only) WHAT REALLY STREAMS AT OUR MOUTH, AND WHAT DEFLECTS OFF IT.  The README's light goes in
     against the glow that comes out.  At 3.7 GeV without charges one of its quanta in 100 to 10,000 is knocked aside.
     At 0.15 GeV 15,100 lines of charge send out 530 to 6,200 charged particles a clock, and one quantum in 40 to 500
     is.  The lines' own strength is what lets the rest by: without it, one in 10 to two in 3.
Assumed: fields that don't feel each other, the plain five-dimensional hole, an empty sky.  Not covered: what the bulk's
own quantum law does within l5 of the edge.
"""
import argparse
import cmath
import math
import sys

import sympy as sp

MUT = None
ZETA5 = 1.0369277551433699
L5 = 1 / 1.5e9


def e1():
    x, a = sp.symbols("x a", positive=True)
    R = sp.sqrt(x**2 + a**2)
    v = 1 / R if MUT != "speed" else 1 / R**2
    face = sp.sqrt(1 - a**2)
    pull = sp.simplify(sp.Abs(sp.diff(v, x)).subs(x, face))
    half_fp = sp.simplify((sp.diff(1 - 1 / (x**2 + a**2), x) / 2).subs(x, face))   # the pull by its own definition
    ok = sp.simplify(sp.diff(v, x).subs(x, face) ** 2 - half_fp**2) == 0
    top = sp.simplify(v.subs(x, 0))
    cold = sp.simplify(half_fp.subs(a, 1))
    ok = ok and sp.simplify(half_fp - sp.sqrt(1 - a**2)) == 0 and sp.simplify(top - 1 / a) == 0 and cold == 0
    ks = {q: math.sqrt(1 - q * q) for q in (0.5, 0.9, 0.99, 1.0)}
    return ok, "pull = sqrt(1 - a^2), top speed 1/a; a: pull " + ", ".join("%g: %.2f" % i for i in ks.items()), pull


def e2():
    t, R, th, ps, ph, G, E = sp.symbols("t R theta psi phi G E", positive=True)
    v = sp.sqrt(8 * G * E / (3 * sp.pi)) / R
    if MUT == "weight":
        v = sp.sqrt(8 * G * E / (3 * sp.pi)) / R**2
    X = [t, R, th, ps, ph]
    # -dt^2 + (dR + v dt)^2 + R^2 dOmega_3
    g = sp.zeros(5, 5)
    g[0, 0] = -1 + v**2
    g[0, 1] = g[1, 0] = v
    g[1, 1] = 1
    g[2, 2], g[3, 3] = R**2, R**2 * sp.sin(th) ** 2
    g[4, 4] = R**2 * sp.sin(th) ** 2 * sp.sin(ps) ** 2
    gi = sp.simplify(g.inv())
    Ga = [[[sp.simplify(sum(gi[i, m] * (sp.diff(g[m, j], X[k]) + sp.diff(g[m, k], X[j]) - sp.diff(g[j, k], X[m]))
                            for m in range(5)) / 2) for k in range(5)] for j in range(5)] for i in range(5)]

    def ricci(j, k):
        s = 0
        for i in range(5):
            s += sp.diff(Ga[i][j][k], X[i]) - sp.diff(Ga[i][j][i], X[k])
            s += sum(Ga[i][i][m] * Ga[m][j][k] - Ga[i][k][m] * Ga[m][j][i] for m in range(5))
        return sp.simplify(s)
    nought = all(ricci(j, k) == 0 for j in range(5) for k in range(j, 5))
    rh2 = sp.simplify(v**2 * R**2)
    return (nought and sp.simplify(rh2 - 8 * G * E / (3 * sp.pi)) == 0,
            "v^2 R^2 = 8 G5 E/(3 pi) at every R; Einstein's equations hold there with no matter at all")


def e3():
    R = sp.symbols("R", positive=True)
    f = 1 - 1 / R**2
    fp, fpp = sp.diff(f, R), sp.diff(f, R, 2)
    vac = (f * fpp - fp**2 / 2) / (96 * sp.pi)            # the shape's part, along either family (textbook)
    far = sp.Rational(1, 1) / (48 * sp.pi)
    if MUT == "need":
        far = far / 2
    out, inn = vac + far, vac
    share = sp.simplify(out * 48 * sp.pi)
    ok = sp.simplify(share - f**2 * (3 - 2 * f)) == 0
    ok = ok and sp.simplify(out.subs(R, 1)) == 0 and sp.simplify(share.subs(R, sp.sqrt(2)) - sp.Rational(1, 2)) == 0
    ok = ok and sp.simplify(out - inn - far) == 0 and sp.simplify(inn.subs(R, 1) * 48 * sp.pi) == -1
    lo, hi = 1.0, 9.0
    for _ in range(80):
        m = (lo + hi) / 2
        q = 1 - 1 / m**2
        lo, hi = (m, hi) if q * q * (3 - 2 * q) < 0.9 else (lo, m)
    return ok and abs(lo - 2.26) < 0.01, "outward part f^2 (3 - 2 f): 0 at the edge, 1/2 at R = 1.414, 0.9 at %.2f" % lo


def layer(dim, g, d, gn=1.0):
    """bits (natural units) over N, and weight over T S, of a gas at the local heat outside a depth d; dim = 4 or 5"""
    n = dim - 1                                                     # space dimensions (3 or 4)
    zeta = {4: ZETA5, 3: math.pi**4 / 90}[n]
    omega = 2 * math.pi ** (n / 2) / math.gamma(n / 2)              # the unit sphere in n dimensions
    u0 = omega / (2 * math.pi) ** n * math.gamma(n + 1) * zeta      # energy density over T^(n+1), one kind
    s0 = u0 * (n + 1) / n if MUT != "gas" else u0
    per_area = g * s0 / ((2 * math.pi) ** n * (n - 1) * d ** (n - 1))
    weight_over_ts = u0 / s0                                        # u sqrt(f) over T s, the same depth integral
    return per_area * 4 * gn, weight_over_ts


def e4():
    one, w5 = layer(5, 1, 1.0)                                      # G5 = l5^3 = 1
    d1 = one ** (1 / 3)
    share5, _ = layer(5, 5, 1.0)
    kinds = 1 / one
    depth5 = (5 * one) ** (1 / 3)
    _, w4 = layer(4, 1, 1.0)
    # T S over E: 5D (1/2 pi)(2 pi^2/4)/(3 pi/8) = 2/3; 4D 1/2
    e_5, e_4 = w5 * 2 / 3, w4 / 2
    s4 = (2 * math.pi**2 / 45) * 107 / (2 * (2 * math.pi) ** 3) * 4 * math.pi / L5**2   # our plane's kinds, d = l5
    bits = (2 * math.pi**2 / 4) / L5**3
    ok = abs(e_4 - 3 / 8) < 1e-9 and abs(e_5 - 8 / 15) < 1e-9 and 0.0015 < share5 < 0.002 and 2500 < kinds < 3500
    return ok, ("one kind fills N at d = %.3f l5, five at %.3f; at l5 five kinds hold %.4f of N, and it takes %.0f "
                "kinds; our plane's 107 kinds %.0e of N; full layer weighs %.3f E (4D %.3f)" % (
                    d1, depth5, share5, kinds, s4 / bits, e_5, e_4))


def e5():
    u, k, D, w = sp.symbols("u k D w", positive=True)

    def flux(p):
        p1 = sp.diff(p, u)
        return sp.simplify(-(sp.diff(p, u, 3) / p1 - sp.Rational(3, 2) * (sp.diff(p, u, 2) / p1) ** 2) / (24 * sp.pi))
    steady, even = flux(D * u), flux(-1 / (w * u))
    away = flux(-sp.exp(-k * u) if MUT != "mirror" else -sp.exp(-k * u**2))
    ok = steady == 0 and even == 0 and sp.simplify(away - k**2 / (48 * sp.pi)) == 0
    # a shell that falls at light's speed: a ray that passes the centre and leaves at u came in at p(u)
    # outside r* = R + ln((R-1)/(R+1))/2, u = t - r*; the shell is at v = 0; inside p = -2 R at the crossing
    out = []
    for U in (6.0, 10.0, 14.0):
        lo, hi = 1e-15, 5.0
        for _ in range(200):
            m = math.sqrt(lo * hi)
            rs = 1 + m + 0.5 * math.log(m / (2 + m))
            lo, hi = (m, hi) if -2 * rs > U else (lo, m)
        out.append(lo)
    slope = -(math.log(out[2]) - math.log(out[1])) / 4.0
    return ok and abs(slope - 1) < 1e-3, ("still, steady, evenly speeding: 0; running away: k^2/(48 pi); the falling "
                                          "shell's centre runs away at %.4f a clock" % slope)


def e6():
    rows, ok = [], True
    for w in (0.05, 0.16, 0.5):
        amp = []
        for sign in (1, -1):
            eta, eps, wp = 1e-3, 1e-3, 1.0
            s, h, n = 0j, 0.002, 0
            U = -9.2
            while U < 9000 * 0.002 * 60 and n < 700000:
                U += h
                n += 1
                x = math.exp(-U)
                s += cmath.exp(-1j * w * U - eps * max(U, 0) - (eta + sign * 1j * wp) * x) * h
                if U > 30 and h < 0.05:
                    h = 0.05
            # the long tail oscillates as e^(-i w U); close it exactly
            s += cmath.exp(-1j * w * U - eps * U) / (1j * w + eps)
            amp.append(abs(s))
        r = max(amp) / min(amp)
        want = math.exp(math.pi * w) if MUT != "heat" else math.exp(2 * math.pi * w)
        ok = ok and abs(r / want - 1) < 0.03
        rows.append("w %.2f: %.3f (e^pi w = %.3f), n = %.2f" % (w, r, want, 1 / (math.exp(2 * math.pi * w) - 1)))
    return ok, "; ".join(rows)


def e7():
    s, n = sp.symbols("s n", positive=True)                         # s = sqrt f at the shell, n = D - 2
    # sigma = n (1 - s)/(8 pi G R); p = ((n - 1)(s - 1) + R f'/(2 s))/(8 pi G R); R f' = (n - 1)(1 - s^2)
    lean = 1 if MUT != "shell" else sp.Rational(5, 4)
    ratio = sp.simplify((((n - 1) * (s - 1) + (n - 1) * (1 - s**2) / (2 * s) * lean)) / (n * (1 - s)))
    r5 = sp.solve(sp.Eq(ratio.subs(n, 3), 1), s)
    r4 = sp.solve(sp.Eq(ratio.subs(n, 2), 1), s)
    l5_ = sp.solve(sp.Eq(ratio.subs(n, 3), sp.Rational(1, 3)), s)
    near5 = 1 / sp.sqrt(1 - r5[0] ** 2)
    near4 = 1 / (1 - r4[0] ** 2)
    light = 1 / sp.sqrt(1 - l5_[0] ** 2)
    ok = near4 == sp.Rational(25, 24)
    return ok, "5D: no nearer than %s = %.4f; of light %.4f; 4D %s" % (near5, float(near5), float(light), near4)


def e8():
    R = sp.symbols("R", positive=True)
    f = 1 - 1 / R**2
    along = -sp.diff(f, R, 2) / 2                                   # the stretch along the way
    across = -sp.diff(f, R) / (2 * R)                               # each of three
    if MUT == "tide":
        across = -across
    a, b = along.subs(R, 1), across.subs(R, 1)
    return a == 3 and b == -1 and a + 3 * b == 0, "stretch %s along, %s in each of three directions, sum %s" % (
        a, b, a + 3 * b)


def e9():
    def seen(w):
        hole = math.sqrt(8 * w / (3 * math.pi)) if MUT != "nohole" else 0.0
        return max(1 / w, hole)
    ws = [10 ** (-3 + 0.0001 * i) for i in range(60001)]
    best = min(ws, key=seen)
    return abs(seen(best) - 0.947) < 0.002 and 0.9 < best < 1.2, "least %.3f l5, at a joint energy of %.2f/l5" % (
        seen(best), best)


def e10():
    alpha, me, gev2 = 1 / 137.036, 0.511e-3, 0.3894e-31              # 1/GeV^2 in m^2
    kn = lambda s: 2 * math.pi * alpha**2 / s * (math.log(s / me**2) + 0.5)          # Compton, high energy, 1/GeV^2
    # (a) 3.7 GeV: 0.39 quanta a clock, some 0.7 charged; light at 10 heats against 13 GeV
    r = 8.5e-18
    col = lambda nu, rh, r0: 2 * nu / (4 * math.pi * rh**2 * r0)                    # head on, from r0 (in r_h) outward
    near = col(0.39 * 0.7, r, 1.0) * kn(4 * 13 * 10 * 3.7 / 3) * gev2 / 3
    far = col(0.39 * 8, r, 13 / 0.2 * 0.2e-15 * 5 / r) * 1.15e-32 * 2 / 3                # showers, past some 60 fm
    # (b) 0.15 GeV with charges: each line and kind sends T ln2/pi particles a clock, 1/(48 pi) of energy
    rh = 2.1e-16
    inv = 0.19733e-15 / rh                                          # 1/r_h in GeV
    T = inv / (2 * math.pi)
    per = math.log(2) / (2 * math.pi**2)
    lo = 15100 * per
    hi = lo * 1163 / (15100 / (48 * math.pi))
    Ee = math.pi**2 / 12 / math.log(2) * T
    out = {}
    for name, nu, w in (("low", lo, 13 * 3 * T), ("high", hi, 25 * 3 * T)):
        s = 4 * Ee * w
        eB = 15100 / 2 * inv**2                                      # at the mouth; falls as 1/R^2
        Rc = math.sqrt(2 * eB / s) if MUT != "lines" else 1.0
        # past Rc the plain rule; inside it the lines hold the electron and the rate goes as (s/2eB)^2
        out[name] = (2 * nu / (4 * math.pi) * kn(s) * inv**2 / Rc * (1 + (1 - Rc**-3) / 3),
                     2 * nu / (4 * math.pi) * kn(s) * inv**2, Rc)
    a, b = out["low"], out["high"]
    ok = 500 < lo < 560 and 5500 < hi < 6500 and 1e-5 < near < 1e-3 and 1e-3 < far < 3e-2
    ok = ok and 1e-3 < a[0] < 5e-3 and 1e-2 < b[0] < 5e-2
    return ok, ("3.7 GeV: %.0e near, %.0e by showers; 0.15 GeV, %.0f to %.0f a clock: %.4f to %.3f, and without the "
                "lines' strength %.2f to %.2f (it lets go at %.0f to %.0f r_h)" % (
                    near, far, lo, hi, a[0], b[0], a[1], b[1], a[2], b[2]))


CHECKS = [("E1", e1), ("E2", e2), ("E3", e3), ("E4", e4), ("E5", e5), ("E6", e6), ("E7", e7), ("E8", e8), ("E9", e9),
          ("E10", e10)]
MUTANTS = [("speed", "E1"), ("weight", "E2"), ("need", "E3"), ("gas", "E4"), ("mirror", "E5"), ("heat", "E6"),
           ("shell", "E7"), ("tide", "E8"), ("nohole", "E9"), ("lines", "E10")]


def run(show=True):
    good = True
    for k, fn in CHECKS:
        r = fn()
        good = good and bool(r[0])
        if show:
            print("%s %s  %s" % ("ok  " if r[0] else "FAIL", k, r[1]))
    return good


def mutants():
    global MUT
    fns, good = dict(CHECKS), True
    for m, k in MUTANTS:
        MUT = m
        r = fns[k]()                                                # a crash is no catch: it goes through and is seen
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
