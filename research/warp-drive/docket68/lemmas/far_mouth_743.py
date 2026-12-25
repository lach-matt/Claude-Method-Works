#!/usr/bin/env python3
"""far_mouth_743.py -- item 743: does "the glow spoils the way out" apply to position n's white face, and why?
The page is FAR-MOUTH-743.md.  Units: r_h = c = hbar = 1, a clock = r_h/c, E = the README's energy, l5 = the
bulk's smallest length with l5^3 = G5 hbar/c^3.  y = R^2 - 1 (R = the sphere).  Light that leaves at age u starts at
y = c0 e^-u, c0 = 4/e^2, the age counted from where the first light meets the first inflow.
Checks: F1 any starter.  F2 only N counts.  F3 what a white mouth sends out.  F4 the sky's own noise.  F5 whose length.
F6 how strong a meeting is.  F7 what the first order leaves out.  F8 when the debt is laid down.  F9 a bent cone, rays.
F10 a bent cone, colours.  F11 the sky, in amounts.  F12 all at once.  F13 cold faces.  F14 hot here, cold there.
F15 our own glow turned back.  F16 no stress at all.  F17 one cone, but the face changed within l5.  F18 which sign.
COMPUTED HERE: all of these, own code; nothing of the record is imported.
READ in the record: the glow of one clock, 6.4e-29 E (FACE-END-726); 3.9 bits a quantum (face2_hold K4); the share of the
README's light turned back at W = E, 2.5 in 100 (CHECK-741); stirred light 2e-8 E a clock (STIRRED-734); the writes.
RECALLED: far-off graviton exchange rules meetings above the smallest length's energy; aim r_h.  ASSUMED: the README is
light strung along the inside (picture B of 734); the hole stands still but for the meetings; bent cones by three sample
laws in the frame of what rises out of the face.
Run: python3 far_mouth_743.py [--selftest | --mutants]                                           (some seconds)
"""
import math
import sys

import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
from scipy.special import zeta

N, LN2, LAM = 2.5e28, math.log(2), 6.4e-29
S, E = N * LN2, 1.5 * N * LN2 / (2 * math.pi)
RL = (4 * S / (2 * math.pi ** 2)) ** (1 / 3)                                        # the mouth in smallest lengths
C0 = 4 / math.e ** 2
GLOW, QUANT = LAM * E, 3.9 / N * E                                      # one clock's debt; one README quantum at W = E
WR = {"large l, charges": 3.7e25, "small l": 2.2e28, "large l": 9.3e28}
RH = {"small l": 8.5e-18, "large l": 2.1e-16}
CC, HB, KB = 299792458.0, 1.054571817e-34, 1.380649e-23


def ray(u, lump=0.0, rate=0.0, pull=1.0):
    """light of age u through what falls in: a lump at the start and a steady rate (shares of E, signed).  -> its gain"""
    y0 = C0 * math.exp(-pull * u)
    if lump >= y0:
        return 0.0                                                                 # shut in: the face turns black
    g = 1 - lump / y0; m = 1 + lump
    f = lambda v, s: [1 / math.sqrt(m + rate * v + math.exp(s[0])) - rate * math.exp(-s[0]), -rate * math.exp(-s[0])]
    stop = lambda v, s: s[0] - 1.0
    shut = lambda v, s: s[0] - (math.log(rate) - 5 if rate > 0 else -900)
    stop.terminal = shut.terminal = True
    o = solve_ivp(f, (0, 400), [math.log(y0 - lump), 0.0], rtol=1e-9, atol=1e-11, events=[stop, shut],
                  method="LSODA")
    return 0.0 if len(o.t_events[1]) else g * math.exp(o.y[1][-1])


def f1(mut=False):
    p = .9 if mut else 1.
    age = lambda **k: brentq(lambda u: ray(u, pull=p, **k) - 2, 40, 82)
    a = age(rate=-LAM), age(lump=-QUANT / E), age(rate=-LAM * 1e3), age(rate=-LAM * 1e-3)
    lo, hi = 40., 82.
    for _ in range(50):                                                             # one quantum of ordinary light
        mid = (lo + hi) / 2; lo, hi = (lo, mid) if ray(mid, lump=QUANT / E, pull=p) == 0 else (mid, hi)
    ok = all(abs(x - y) < .05 for x, y in zip(a + (hi,), [math.log(C0 / q) for q in (
        LAM, QUANT / E, LAM * 1e3, LAM * 1e-3, QUANT / E)]))
    return ok and abs(a[3] - a[2] - 6 * math.log(10)) < .05, \
        "colours doubled by the sky's debt at %.1f clocks, by one README quantum's worth below nought at %.1f; by a " \
        "debt 1000 times larger %.1f, smaller %.1f; one ordinary README quantum shuts the face at %.1f; ln N = %.1f" % (
            a[0], a[1], a[2], a[3], hi, math.log(N))


def f2(mut=False):
    # E/T = S (D-2)/(D-3) for an empty hole in any D: E over one quantum (a few T) hangs on N alone
    r, G, D = sp.symbols("r G D", positive=True); om = sp.symbols("Omega", positive=True)
    M = (D - 2) * om * r ** (D - 3) / (16 * sp.pi * G); T = (D - 3) / (4 * sp.pi * r)
    Sb = om * r ** (D - 2) / (4 * G) if not mut else om * r ** (D - 3) / (4 * G)
    ratio = sp.simplify(M / T / Sb)
    return sp.simplify(ratio - (D - 2) / (D - 3)) == 0, \
        "E/(k T) = %s of N ln2 in any number of directions, with any gravity: so every empty mouth with N bits gives " \
        "ln N and a little, by its own clock (4 D: %.1f folds, 5 D: %.1f, with 2.7 T a quantum)" % (
            ratio, math.log(C0 * 2 * S / 2.7), math.log(C0 * 1.5 * S / 2.7))


def f3(mut=False):
    # flux in two directions = -(1/24 pi) {before; after}: what comes out far off, for a black mouth and for the way out
    u, k, r = sp.symbols("u k r", positive=True)
    d = lambda p, n: sp.diff(p, u, n)
    sch = lambda p: sp.simplify(d(p, 3) / d(p, 1) - sp.Rational(3, 2) * (d(p, 2) / d(p, 1)) ** 2)
    black = -sch(-sp.exp(-k * u)) / (24 * sp.pi)
    white = -sch(u + 7 if not mut else -sp.exp(-k * u)) / (24 * sp.pi)               # in at v, out at u = v + const
    f = 1 - 1 / r ** 2; Tvv = -(sp.diff(f, r) ** 2 / 16 - f * sp.diff(f, r, 2) / 8) / (12 * sp.pi)
    face, far = Tvv.subs(r, 1), sp.limit(Tvv, r, sp.oo)
    ok = sp.simplify(black - k ** 2 / (48 * sp.pi)) == 0 and white == 0 and sp.simplify(face + 1 / (48 * sp.pi)) == 0
    return bool(ok and far == 0), \
        "a black mouth sends out k2/48pi; the white one sends out %s of its own; the sky's light, empty far off, " \
        "carries %s at the face" % (white, face)


def f4(mut=False):
    # vacuum noise of the debt: var = c/(48 pi2) sum of w3 |g(w)|2 over w > 0, g = the window, area 1
    c = 106.75; mean = c / (48 * math.pi)
    g1 = quad(lambda w: w ** (3 if not mut else 2) * math.exp(-w * w), 0, 20)[0]      # a window one clock wide
    g2 = quad(lambda w: w ** (3 if not mut else 2) / (1 + w * w) ** 3, 0, np.inf)[0]     # v2 e^-v, soft at the start
    r = [math.sqrt(c * g / 48) / math.pi / mean for g in (g1, g2)]
    late = [math.log(1 / x) for x in r]
    one = [math.sqrt(1 / 48 * g) / math.pi * 48 * math.pi for g in (g1, g2)]
    return abs(g1 - .5) < 1e-6 and abs(g2 - .25) < 1e-6 and .2 < min(r) < max(r) < .6, \
        "the debt of one clock jitters by %.2f to %.2f of itself with 107 kinds of light (one kind: %.0f to " \
        "%.0f times); " \
        "alone it would double or halve the colours %.1f to %.1f clocks " \
        "later" % (r[1], r[0], one[1], one[0], late[0], late[1])


def lengths(u, w1, w2):
    """the two energies, seen by one who stands, one who comes out with the README, one who falls in; the pair's own"""
    y = C0 * math.exp(-u); f = y / (1 + y); s = math.sqrt(1 - f) if f > 1e-12 else 1 - f / 2
    out, back = (1 + s) / f, 1 / (1 + s)                                             # (e +- sqrt(e2 - f))/f with e = 1
    return dict(stands=(w1 / math.sqrt(f), w2 / math.sqrt(f)), comes_out=(w1 * back, w2 * out),
                falls_in=(w1 * out, w2 * back), pair=2 * math.sqrt(w1 * w2 / f))


def f5(mut=False):
    w1, w2 = QUANT, GLOW; same = []
    for u in (10., 42., 64.):
        d = lengths(u, w1, w2); same += [2 * math.sqrt(a * b) / d["pair"] for a, b in list(d.values())[:3]]
    hit = lambda fn: brentq(lambda u: math.log(fn(lengths(u, w1, w2)) / (RL if not mut else RL ** 1.5)), 1, 150)
    a = hit(lambda d: max(d["comes_out"])), hit(lambda d: max(d["falls_in"])), hit(lambda d: min(d["stands"])), \
        hit(lambda d: d["pair"])
    d = lengths(64., w1, w2)
    far = math.log(C0 / 2 * RL)                                                    # R - 1 = l5, by the far ruler
    ok = max(abs(x - 1) for x in same) < 1e-6 and 20 < a[0] < 23 and 20 < a[1] < 23 and 41 < a[3] < 43
    return ok and d["comes_out"][0] < 1 and d["falls_in"][1] < 1, \
        "waves shorter than l5: the sky's debt after %.0f clocks for one who comes out with the README, the " \
        "README after " \
        "%.0f for one who falls in, both after %.0f for one who stands; the pair's own energy passes the smallest " \
        "length's at %.0f; the distance R - 1 passes l5 at %.0f" % (a[0], a[1], a[2], a[3], far)


def f6(mut=False):
    # gain - 1 = w2/(E y); s = 4 w1 w2/y; so gain - 1 = s/(4 E w1): strong when s ~ E, i.e. e^u ~ (r_h/l5)^3
    w1, w2 = QUANT, GLOW; s = lambda u: 4 * w1 * w2 / C0 * math.exp(u)
    a42 = math.log(RL ** 2 * C0 / 4 / w1 / w2)
    a64 = math.log(4 * E * w1 * C0 / 4 / w1 / w2); a127 = math.log(E ** (2 if not mut else 1) * C0 / 4 / w1 / w2)
    g = ray(a64, rate=-LAM); L = math.log(RL)
    phase = s(a42) / (4 * E)                                                         # turning of the wave, w1 (gain-1)
    ok = abs(g - 2) < .03 and abs(a42 / L - 2) < .05 and abs(a64 / L - 3) < .1 and abs(a127 / L - 6) < .1
    return ok, "the pair's energy: the smallest length's at %.1f clocks, strong enough to double colours at " \
        "%.1f (then " \
        "%.0e of the smallest length's energy), the hole's own at %.1f: as 2, 3, 6 times ln(r_h/l5) = %.1f; at %.0f " \
        "clocks the meeting turns the wave by %.0e only" % (a42, a64, math.sqrt(s(a64)) / RL, a127, L, a42, phase)


def f7(mut=False):
    w1, w2 = QUANT, GLOW; out = []
    for u in (42., 64.3, 127.):
        m = math.sqrt(4 * w1 * w2 / C0 * math.exp(u)); rs = math.sqrt(m / E)          # own hole of the pair, over r_h
        out.append((rs, rs ** (4 if not mut else .4), (1 / RL) ** 2 * max(1, u), 2 * rs ** 3 / (3 * math.pi)))
    ok = out[1][1] < 1e-20 and out[1][2] < 1e-15 and out[1][3] < 1e-15 and out[2][0] > .3
    return ok, "at 64 clocks the pair's own hole would be %.0e of the mouth: what the first order leaves out is " \
        "%.0e, what a " \
        "smallest length adds %.0e, the chance of a real head-on hit %.0e; at 127 the pair's hole is %.1f of " \
        "the mouth" % (
            *out[1], out[2][0])


def f8(mut=False):
    r = sp.symbols("r", positive=True); f = 1 - 1 / r ** 2
    exact = (sp.diff(f, r) ** 2 - 2 * f * sp.diff(f, r, 2)) / 4
    good = all(abs(float(exact.subs(r, sp.sqrt(1 + q))) - (1 / (1 + q)) ** 3 * (1 + 3 * q)) < 1e-12
               for q in (.1, .5, 2.))
    TT = lambda y: float((1 / (1 + y)) ** 3 * (1 + 3 * y)) if not mut else 1 / (1 + y)      # over its face value
    y1 = brentq(lambda y: TT(y) - .99, 1e-6, 1); rstar = lambda R: R + .5 * math.log((R - 1) / (R + 1))
    age = -2 * rstar(math.sqrt(1 + y1))
    w = 1 - math.exp(-1), 1 - math.exp(-3)
    return good and 1 < age < 3 and TT(1e9) < 1e-9, \
        "the sky's light has 99 parts in 100 of its debt when it is %.2f from the face, %.1f clocks after it " \
        "met the first " \
        "light; and %.0f in 100 of what counts comes in the first clock, %.0f in the first three" % (
            math.sqrt(1 + y1) - 1, age, 100 * w[0], 100 * w[1])


LAWS = {"none faster than light, A": (lambda q: 1 / math.sqrt(1 + q * q), lambda q: (1 + q * q) ** -1.5),
        "none faster than light, B": (lambda q: math.sqrt(math.tanh(q) / q) if q > 1e-4 else 1 - q * q / 6,
                                      None),
        "short waves faster": (lambda q: math.sqrt(1 + q * q), lambda q: (1 + 2 * q * q) / math.sqrt(1 + q * q))}


def bent(law, l, mut=False):
    """sky light of energy 1 that falls toward the face; space streams out at 1/x; frame energy p F(p l); dp/dt = p/x2"""
    F, G = LAWS[law]
    if G is None:
        G = lambda q: (F(q * 1.0001) * q * 1.0001 - F(q * .9999) * q * .9999) / (2e-4 * q)
    if mut:
        F = G = lambda q: 1.0
    def rhs(t, s):
        x, p = 1 + s[0], math.exp(s[1]); return [-(G(p * l) - 1 / x), 1 / x ** 2, p]
    z0 = 2.0; p0 = 1 / (1 - 1 / (1 + z0))
    away = lambda t, s: s[0] - 2.5
    into = lambda t, s: s[0] + .3
    away.terminal = into.terminal = True
    o = solve_ivp(rhs, (0, 60), [z0, math.log(p0), 0.0], rtol=1e-10, atol=1e-15, events=[away, into], max_step=.05)
    z = o.y[0]; i = int(np.argmin(z))
    t0 = o.t[np.argmax(z < .2)]
    return dict(z=z, t=o.t - t0, i=i, p=np.exp(o.y[1]), sum=o.y[2], end=o.t[-1] - t0, out=len(o.t_events[0]) > 0)


def f9(mut=False):
    l = 1 / RL; a, b, c = (bent(k, l, mut) for k in LAWS)
    turn = [d["t"][d["i"]] for d in (a, b)]; cross = c["t"][np.argmax(c["z"] < 0)]
    a2 = bent(list(LAWS)[0], l * 1e3, mut); slope = (turn[0] - a2["t"][a2["i"]]) / math.log(1e3)
    ok = a["out"] and b["out"] and not c["out"] and 11 < min(turn) < max(turn) < 18 and abs(slope - 2 / 3) < .02
    return bool(ok), "if short waves are slower, the sky's light turns back after %.1f to %.1f clocks at %.0e " \
        "to %.0e from " \
        "the face, and is gone after %.0f to %.0f; if they are faster, it goes IN through the white face after " \
        "%.0f; the time " \
        "is %.2f ln(r_h/l5)" % (min(turn), max(turn), a["z"].min(), b["z"].min(), min(a["end"], b["end"]),
                                max(a["end"], b["end"]), cross, slope)


def f10(mut=False):
    # what falls in shifts colours by its frame momentum: gain - 1 = p/(2E) (one cone: p = 2 w2/y, so w2/(E y))
    l = 1 / RL; ys = 1e-6; one = abs((GLOW / (1 - 1 / math.sqrt(1 + ys))) / (2 * E) / (GLOW / (E * ys)) - 1) < 1e-3
    worst = []
    for k in list(LAWS)[:2]:
        d = bent(k, l); worst.append(GLOW * d["sum"][-1] / (2 * E) * (1 if not mut else math.exp(43)))
    stir = 1 / 2e-8
    return one and 1e-21 < max(worst) < 1e-16 and stir < min(WR.values()) / 1e15, \
        "with slower short waves the README's colours are off by %.0e to %.0e, and it stays there for a whole " \
        "write; but " \
        "the natural bounce's stirred light still takes all of position n's E in %.0e clocks, by any cone" % (
            min(worst), max(worst), stir)


def f11(mut=False):
    out = []; ok = True
    for n, r in RH.items():
        T = HB * CC / KB / (2 * math.pi * r) * (1 if not mut else 1e-9); w = GLOW * HB * CC / r / (r / CC)
        write = WR[n] * r / CC; b2 = math.pi * (2 * r) ** 2
        nph = lambda t: 2 * zeta(3) / math.pi ** 2 * (KB * t / HB / CC) ** 3
        hit3 = nph(2.725) * CC * b2 * write; hot = 2.725 / hit3 ** (1 / 3)
        air = 2.5e25 * 500 * b2 * write; sun = 4e21 * b2 * write
        n5 = 5 * 2 * math.pi ** 2 * 6 * zeta(4) / (2 * math.pi) ** 4 * (KB * 2.725 / HB / CC) ** 4
        blk = n5 * CC * 4 * math.pi / 3 * (2 * r) ** 3 * write
        out.append("%s: the debt is %.0e W, a sky must be at %.0e K to match it; quanta that hit in a whole write: %.0e "
                   "from a sky like ours, %.0e in full sunlight, %.0e from waves of a bulk as warm, %.0e in " \
                   "air; one from a "
                   "sky at %.0e K" % (n, w, T, hit3, sun, blk, air, hot))
        ok = ok and T > 1e12 and hit3 < 1e-8
    twice = math.log(C0 / (LAM * 15))
    return ok and 60 < twice < 63, "; ".join(out) + \
        "; a sky at twice the matching heat turns the face black at %.0f" % twice


def quick(t, mu=1.0, bulk=False):
    """light that carries N bits out of a mouth of energy mu E in t of the README's clocks: energy (E), heat (1/r_h)"""
    r = math.sqrt(mu)
    if bulk:                                                                       # 5 kinds of bulk waves, aim 2 r
        a = 5 * 2 * math.pi ** 2 * 24 * zeta(5) / (2 * math.pi) ** 4 * 4 * math.pi / 3 * (2 * r) ** 3
        T = (S / (1.25 * a * t)) ** .25; return .8 * S * T / E, T
    a = math.pi ** 2 / 15 * math.pi * (2 * r) ** 2; T = (S / (4 / 3 * a * t)) ** (1 / 3); return .75 * S * T / E, T


def f12(mut=False):
    a18, a64, b64 = quick(18.)[0], quick(64.)[0], quick(64., bulk=True)[0]
    own = [brentq(lambda t: quick(t, bulk=b)[0] - t * t, 2, 1e9) for b in (False, True)]
    fold = 64. if not mut else 1e-9
    big = [brentq(lambda m: quick(fold * math.sqrt(m), m, b)[0] - m, 1, 1e14) for b in (False, True)]
    T = quick(fold * math.sqrt(big[0]), big[0])[1]
    ok = 5e8 < a64 < 2e9 and 2e6 < b64 < 1e7 and 5e3 < own[0] < 3e4 and 1e5 < big[0] < 1e7
    return ok, "N bits out in 64 clocks take %.0e E as light on the plane (18 clocks: %.0e), %.0e E in the " \
        "bulk; quanta " \
        "%.0e times bluer than the README's; such light shuts itself in unless it lasts %.0e or %.0e clocks; a " \
        "hole that " \
        "holds the bill itself must weigh %.0e or %.0e E, its mouth %.0f or %.0f READMEs wide" % (
            a64, a18, b64, quick(64.)[1] / QUANT * 2.7, *own, *big, math.sqrt(big[0]), math.sqrt(big[1])) \
        + "; its light %.0e times bluer; the debt shifts colours by %.0e within 18 clocks" % (
            2.7 * T / QUANT, ray(18., rate=-LAM * 1e12) * 1e-12 - 1e-12)


def f13(mut=False):
    # no pull: y or f falls as a power.  dx/du = -f/2.  gain - 1 = eps/(R2 f)
    def growth(f, x0, u):
        o = solve_ivp(lambda s, z: [-f(math.exp(z[0])) / 2 / math.exp(z[0]) * math.exp(s)],
                      (math.log(1e-3), math.log(u)), [math.log(x0)], rtol=1e-9, atol=1e-11, method="LSODA")
        return 1 / f(math.exp(o.y[0][-1]))
    w = .6; b = math.sqrt(1 - w * w)
    one = lambda x: x * x / (1 + x * x)
    y = lambda x: x * (2 * b + x)
    room = lambda x: y(x) ** 2 / (1 + y(x) + y(x) ** 2)
    turn = lambda x: y(x) ** 3 / ((1 + y(x)) * (1 + y(x) ** 2))
    if mut:
        room = lambda x: y(x) / (1 + y(x))
    U = 1e6 if not mut else 60.
    g = [growth(f, 1.5, U) for f in (one, room, turn)]
    p = [math.log(growth(f, 1.5, 4 * U) / v) / math.log(4) for f, v in zip((one, room, turn), g)]
    ok = abs(g[0] / (U * U / 4) - 1) < .01 and abs(p[0] - 2) < .01 and abs(p[1] - 2) < .01 and abs(p[2] - 1.5) < .01
    rate = .025 / WR["large l"]; coef = [v / U ** n for v, n in zip(g, (2, 2, 1.5))]
    end = [((n + 1) / (c * rate)) ** (1 / (n + 1)) for c, n in zip(coef, (2, 2, 1.5))]
    q = [(E / QUANT / c) ** (1 / n) for c, n in zip(coef, (2, 2, 1.5))]
    return ok, "what falls in grows as t^%.1f (one face), t^%.1f (cold room), t^%.1f (cold bounce); one README " \
        "quantum ends " \
        "them after %.0e, %.0e, %.0e clocks; the README's own light at W = E after %.0e, %.0e, %.0e" % (*p, *q, *end)


def f14(mut=False):
    # our mouth with its full glow, the far one cold: the glow's other half gathers at the far face from inside
    u = (12 / (LAM if not mut else LAM * 1e-60)) ** (1 / 3)
    return u < min(WR.values()) / 1e12, "with a glowing mouth here and a cold one there, our glow's other half " \
        "ends the way " \
        "after %.0e clocks: both have to be cold" % u


def f15(mut=False):
    # share turned back at both hills: 1 - (1-g)^2 = g(2-g), so the debt at face n is 1 to 2 times one glow's power
    g = sp.symbols("g", positive=True); part = sp.expand(1 - (1 - g) ** 2)
    if mut:
        part = 1 - (1 + g) ** 2
    ok = sp.simplify(part - g * (2 - g)) == 0 and all(1 <= (2 - v) <= 2 for v in (0., .5, 1.))
    whole = quad(lambda w: w / math.expm1(2 * math.pi * w) / (2 * math.pi), 1e-12, 8)[0]
    return ok and abs(whole * 48 * math.pi - 1) < 1e-6, \
        "our own glow, turned back here and again there, pushes the other way but never wins: the debt stays 1 to 2 " \
        "times the record's figure, and the 64 clocks move by at most %.1f" % math.log(2)


def f16(mut=False):
    out = []; ok = True
    for n, T in WR.items():
        wait = 1 / (N / 3.9 / T * (.025 if not mut else 1e-27)); end = wait + math.log(C0 * E / QUANT)
        ok = ok and end < 1e3; out.append("%.0f (%s)" % (end, n))
    return ok, "with no stress in the sky at all, the README's own first quantum turned back at W = E still " \
        "shuts the face " \
        "after " + ", ".join(out) + " clocks"


def f17(mut=False):
    # one cone for all, but within l5 of the face the shape is rounded off: f = y2/(y + d), d = (l5/r_h)2, no pull inside
    d = RL ** -2 if not mut else 1e-30; g = lambda y: LAM * (y + d) / y ** 2
    y = brentq(lambda q: math.log(g(math.exp(q))), -80, -1); y = math.exp(y); u = math.log(C0 / y) + d / y
    wall = LAM / d
    return 1e4 < u < 1e6 and wall < 1e-9, \
        "a face rounded off within a smallest length: colours doubled after %.0e clocks, still no write; a wall there " \
        "that turns all back: colours off by %.0e and no more, from %.0f clocks on" % (u, wall, math.log(C0 / d))


def f18(mut=False):
    out = []; back = {n: .025 / T for n, T in WR.items()}
    for n, b in back.items():
        net = b - LAM * (1 if not mut else 1e3)
        out.append((n, b / LAM, net > 0, math.log(C0 / abs(net))))
    ev = [math.log(C0 / (2 * 1.602e-19 / e)) for e in (1.54e19, 6.1e17)]
    trap = [ray(out[0][3] + d, rate=back["large l, charges"] - LAM) == 0 for d in (.1, -.1)] == [True, False]
    ok = out[0][2] and not out[1][2] and not out[2][2] and trap
    return ok, "the README's light turned back at W = E against the debt: " + "; ".join(
        "%s %.0e of it, %s at %.0f" % (n, r, "the face turns BLACK" if p else "colours doubled", t)
        for n, r, p, t in out) \
        + "; one photon of 2 eV at the start would do it at %.0f (small l) or %.0f (large l)" % tuple(ev)


CHECKS = [f1, f2, f3, f4, f5, f6, f7, f8, f9, f10, f11, f12, f13, f14, f15, f16, f17, f18]


def run(quiet=False):
    good = True
    for c in CHECKS:
        ok, txt = c(); good &= bool(ok)
        if not quiet:
            print("[%s] %s: %s" % ("ok" if ok else "FAIL", c.__name__.upper(), txt))
    return good


def mutants():
    left = 0
    for c in CHECKS:
        try:
            ok, _ = c(mut=True)
        except Exception as ex:
            ok = False
        print("%s mutant of %s" % ("MISSED" if ok else "caught", c.__name__.upper())); left += bool(ok)
    return left == 0


if __name__ == "__main__":
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    g = run(); print("all pass" if g else "SOMETHING FAILS")
    sys.exit(0 if g else 1)
