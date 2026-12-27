#!/usr/bin/env python3
"""pass_807.py -- what a light speed of each universe's own does to the README's way over, to the ten places and to the
record's rows and pages (items 807 to 812).  Beside PASS-807.md and PASS-807.tsv.

  exact:    L1 (one length gives time, light, gravity), L2 (the same law on an own metric), L3 (two causes of a length),
            L4 (three ways to half our gravity), L6 (a step of speed alone, head on), L10 (push), L12 (whole steps),
            L14, L16, L18, L21 (gravity's whole wave: its height at a plane, its step there), L22 (three grains)
  computed: L5, L7 (the hole's hills), L8 (delay), L9 (the open tube, light with one lobe, 676's law), L11 (one hole
            between two planes)
  estimate: L13 (own drop, five recalled terms), L15, L17
  READ:     l; a wall's reach; 2.5e28 bits; writes; 47 clocks; shares of light over; warmth 0.33 to 0.45
  assumed:  metres across are alike in both metrics; k goes back to 1 at a still face as slowly as it may, or at once
  L19, L20: the table names each of the register's 99 rows once, and every sentence it quotes stands in the record
Closed here, not used: how anything is read or sorted there; coupled sides; quiet states at a face.
Run: python3 pass_807.py [--selftest | --mutants]
"""
import csv
import importlib.util
import math
import os
import re
import sys
import time

sys.dont_write_bytecode = True
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np  # noqa: E402
import sympy as sp  # noqa: E402
from scipy.integrate import quad, solve_ivp  # noqa: E402
from scipy.interpolate import PchipInterpolator  # noqa: E402
from scipy.optimize import brentq  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE)                                              # the record: this file sits in its lemmas/
C, HB, G, EV = 2.99792458e8, 1.054571817e-34, 6.6743e-11, 1.602176634e-19
ELL, BITS, WRITE = (0.667e-9, 10.607e-6), 2.5e28, (2.2e28, 9.3e28)
KS = (0.9, 0.5, 0.31)


def near(a, b, t):
    return abs(a - b) <= t * max(abs(a), abs(b), 1e-300)


def l1(mut=False):
    """h G/c^4 is the bulk's.  Light at k c: G' = k^4 G by shared seconds"""
    k, h, g, c = sp.symbols("k h g c", positive=True)
    gs, cn = k**(4 if not mut else 3) * g, k * c
    ln, tn = sp.sqrt(h * gs / cn**3), sp.sqrt(h * gs / cn**5)
    lp, tp = sp.sqrt(h * g / c**3), sp.sqrt(h * g / c**5)
    z = [ln**2 / lp**2 - k, tn**2 / tp**2 - 1 / k, ln * tn / (lp * tp) - 1, ln / tn / cn - 1]
    kg, s = 1 / k, 1 / k                                                 # their kilogram, second in ours; metre alike
    own_g, own_c = gs * kg * s**2 / g, cn * s / c
    ok = all(sp.simplify(v) == 0 for v in z) and sp.simplify(own_g - k) == 0 and sp.simplify(own_c - 1) == 0
    row = "; ".join("l %.3f: t %.3f, light %.2f, gravity %.2f" % (x, 1 / x, x * x, x * x)
                    for x in (.949, .7071, .5568, .5, .4472))
    return ok, "own length x gives time 1/x, light and gravity at rest x^2; by their own metres and seconds c is c. " \
        + row


def l2(mut=False):
    """the smallest atom on an own metric with our law letter for letter: width, bond, pulls"""
    k, a, m, r = sp.symbols("k a m r", positive=True)                    # h = c = 1 ; m our rest energy
    rest = k * m
    e = k**2 / (2 * rest * r**2) - a * k / r                             # (p c_n)^2/2 rest ; pull a h c_n / r
    if mut:
        e = k**2 / (2 * rest * r**2) - a / r
    r0 = sp.solve(sp.diff(e, r), r)[0]
    width, bond = sp.simplify(r0 * a * m), sp.simplify(e.subs(r, r0) / (-a**2 * m / 2))
    grav = sp.simplify(rest**2 / k / m**2)                               # (G/c^4) rest^2 over h c_n
    return width == 1 and bond == k and grav == k, "same law on an own metric: atoms as wide (%s), bonds and rest " \
        "energies %s times by our joules, light's strength as ours, gravity between two things at rest %s times" \
        % (width, bond, grav)


def l3(mut=False):
    """l_n^2 = k_n x (what gravity's waves read); that is l5^3 x 2/(l + l') for two planes side by side"""
    def lengths(k, bend_n, side):
        read = (2 / (1 + bend_n), 2 / (1 + bend_n)) if side else (1.0, 1 / bend_n)
        return read[0], (k if not mut else 1) * read[1]
    own_bulk, beside = lengths(1, 2, False), lengths(1, 2, True)
    light = lengths(.5, 1, True)
    ok = near(own_bulk[1] / own_bulk[0], .5, 1e-12) and near(beside[1] / beside[0], 1, 1e-12) and \
        near(light[1] / light[0], .5, 1e-12)
    return ok, "half of l_P^2 by the bend needs a bulk of its own (%.2f; side by side %.2f). Side by side all of " \
        "an own length is light's speed: %.2f at k = 1/2. In a bulk of its own light is c (l_n/l_P)^2 l'/l, and " \
        "gravity at rest is (l_n/l_P)^2 either way" % (own_bulk[1], beside[1] / beside[0], light[1] / light[0])


def ways():
    """their metre, second, kilogram over ours; G for things at rest by our units; does a slow thing fall slower"""
    p = math.sqrt(.5)
    return {"bend of its own": (1, 1, 1, .5, 1, 0), "deeper, or lighter matter": (1 / p, 1 / p, p, 1, 1, 1),
            "own Planck length 0.71": (1, 2, 2, .5**4, .5**2, 1)}


def l4(mut=False):
    out = {}
    for n, (L, S, M, g, fall, felt) in ways().items():
        if mut and n.startswith("own"):
            S = 1
        out[n] = dict(G=g * M * S * S / L**3, E=S * S / (M * L * L), lasts=1 / S, colour=S,
                      pull=(1 if felt else .5) * fall * S * S / L**3, earth=9.82 * felt * fall * S * S / L)
    v = out["own Planck length 0.71"]
    ok = all(near(o["G"], .5, 1e-9) for o in out.values()) and near(v["E"], 2, 1e-9) and near(v["earth"], 9.82, 1e-9) \
        and near(out["deeper, or lighter matter"]["earth"], 13.9, .003) and near(v["pull"], 1, 1e-9) \
        and near(out["deeper, or lighter matter"]["pull"], .71, .01)
    return ok, "; ".join("%s: gravity %.2f, E reads %.2f, lasts %.2f, colour %.2f, power %.2f, pull at 1 m %.2f, our "
                         "Earth %.1f" % (n, o["G"], o["E"], o["lasts"], o["colour"], o["E"] / o["lasts"], o["pull"],
                                         o["earth"]) for n, o in out.items())


def hole(i):
    g5 = G * ELL[i]
    a = (BITS * math.log(2) * 4 * g5 * HB / (2 * math.pi**2 * C**3)) ** (1 / 3)
    e = 3 * math.pi * C**4 * a * a / (8 * g5)
    return dict(a=a, E=e, gev=1.03 * HB * C / a / EV / 1e9, s=WRITE[i] * a / C, body=e / (70 * C * C))


def l5(mut=False):
    h, rows = (hole(0), hole(1)), []
    for k in KS:
        q = k if not mut else 1 / k
        rows.append("k %.2f: %.0f s, %.1f h; a grain %.0f, %.2f GeV; E/(m c^2) %.1f, %.2f; wave %.2f as long; E in own "
                    "Planck energies and a in own Planck lengths %.2f" % (
                        k, h[0]["s"] * q, h[1]["s"] * q / 3600, h[0]["gev"] / k, h[1]["gev"] / k, h[0]["body"] / k,
                        h[1]["body"] / k, k, k**-.5))
    ok = near(h[0]["s"], 623, .01) and near(h[1]["s"] / 3600, 18.4, .01) and near(h[0]["s"] * (.5 if not mut else 2),
                                                                                  312, .01)
    return ok, "here %.0f s, %.1f h, %.0f, %.2f GeV, %.1f, %.3f. " % (
        h[0]["s"], h[1]["s"] / 3600, h[0]["gev"], h[1]["gev"], h[0]["body"], h[1]["body"]) + "; ".join(rows)


def flat(k, al, width, w=1.03):
    """share sent home, head on: speed 1 to k, strength 1 to al over a width (in the hole's radii)"""
    def g(x, y):
        u = min(max(x / width, 0), 1)
        kk, aa = 1 + (k - 1) * u, 1 + (al - 1) * u
        return [y[1] / (kk * aa), -w * w * aa / kk * y[0]]
    y = solve_ivp(g, [width, 0], np.array([1, 1j * w * al], complex), rtol=1e-10, atol=1e-13).y[:, -1]
    a, b = (y[0] + y[1] / (1j * w)) / 2, (y[0] - y[1] / (1j * w)) / 2
    return abs(b / a) ** 2


def l6(mut=False):
    """our law on an own metric leaves the strength alone; a pull held in our joules makes it 1/k"""
    alone = [flat(k, 1 if not mut else 1 / k, d) for k in KS for d in (1e-6, 1.)]
    held = [100 * flat(.5, 2, d) for d in (1e-6, 1., 3.)]
    weak = [100 * flat(k, k, 1e-6) for k in (.5, .31, .2)]
    ok = max(alone) < 1e-9 and near(held[0], 100 / 9, .001) and held[2] < held[1] < held[0] and near(weak[1], 27.7, .01)
    return ok, "speed alone, sharp or one radius wide: %.0e at most sent home. If the pull is held in joules " \
        "(strength 2 at half speed): %.1f sharp, %.1f over one radius, %.1f over three. Strength 0.5, 0.31, 0.20: " \
        "%.0f, %.0f, " \
        "%.0f" % (max(alone), *held, *weak)


def pace2(r):
    return 1 - 1 / r**2


def back(k):
    """the slowest return to 1 at a still face: 1 - k^2 goes as the clock's pace squared"""
    return lambda r: math.sqrt(1 - (1 - k * k) * pace2(r))


def hill(w, k):
    """light on a plane through the hole, one lobe, from the face out to a far sky with light at k"""
    kr, R, eps = back(k), max(80, 30 / w), 1e-7

    def g(s, y):
        r = 1 + math.exp(s)
        kk, n = kr(r), pace2(r)
        return [(r - 1) * y[1] / (kk * n), (r - 1) * (2 * kk / r**2 - w * w / (kk * n)) * y[0]]
    z = w / kr(R) * R
    y = np.array([np.exp(1j * z) * (1 + 1j / z), w * np.exp(1j * z) * (1j - 1 / z - 1j / z**2)])
    y = solve_ivp(g, [math.log(R - 1), math.log(eps)], y, rtol=1e-8, atol=1e-11, method="DOP853").y[:, -1]
    a, b = (y[0] + y[1] / (1j * w)) / 2, (y[0] - y[1] / (1j * w)) / 2
    return 1 / abs(a) ** 2, abs(b / a) ** 2


def l7(mut=False):
    ours = {w: hill(w, 1)[0] for w in (.85, 1.03, 1.2)}
    rec = [100 * ours[w] ** 2 for w in ours]
    home = {k: 100 * (1 - ours[1.03] * hill(1.03, k if not mut else 1)[0]) for k in KS}
    s = sum(hill(1.03, .5))
    ok = near(rec[0], 81, .01) and near(rec[1], 95.5, .01) and near(rec[2], 98.8, .01) and abs(s - 1) < 1e-6 \
        and home[.5] < 3.2 and home[.31] <= home[.5] < home[.9] < 100 - rec[1]
    return ok, "both hills ours: %.1f, %.1f, %.1f in 100 over at colours 0.85, 1.03, 1.2 (the record's). At 1.03 " \
        "sent home %.1f; with their light at %s" % (
            *rec, 100 - rec[1], ", ".join("%.2f: %.1f" % v for v in home.items()))


def l8(mut=False):
    """clocks more from the face to 3 radii, by the shared clock"""
    d = {k: quad(lambda r: (1 / (back(k)(r) if not mut else k) - 1) / pace2(r), 1 + 1e-9, 3)[0] for k in KS}
    ok = near(d[.5], 1.31, .01) and d[.31] < 2.1
    return ok, "later by %s clocks: 47 becomes %s; by their own seconds %s" % (
        ", ".join("%.1f" % v for v in d.values()), ", ".join("%.1f" % (47 + v) for v in d.values()),
        ", ".join("%.0f" % (k * (47 + v)) for k, v in d.items()))


def tube(w, b2, k, al, rs, R=45.):
    """light with one lobe, electric side along the lines, through the open tube of 676's law.  Lines weigh k/al there,
    the change-over at radius rs on the side where they weigh more"""
    Bt = k / al * b2
    own, Q2 = Bt <= b2, 1 + min(Bt, b2)

    def rp(r, B):
        return math.sqrt(max(1 - Q2 / (r**4 + B), 0))

    def f(th):
        B, kk, aa = (Bt, k, al) if th else (b2, 1., 1.)

        def g(s, y):
            r = y[0].real
            p = math.sqrt(1 + B / r**4)
            return [y[1], 2 * r**3 * Q2 / (r**4 + B) ** 2, y[3] / (kk * aa * p),
                    (kk * 2 * aa / (r * r * p) - w * w * aa * p / kk) * y[2]]
        return g
    z = w / k * R
    y = np.array([R, rp(R, Bt), np.exp(1j * z) * (1 + 1j / z), al * w * np.exp(1j * z) * (1j - 1 / z - 1j / z**2)],
                 complex)

    def e1(s, y):
        return (y[0].real - 1) * (-1 if y[1].real < 0 else 1) + rs - 1 if own else y[0].real - rs

    def e2(s, y):
        return (y[0].real - 1) * (-1 if y[1].real < 0 else 1) + R - 1
    for th, e in ((True, e1), (False, e2)):
        e.terminal = True
        s = solve_ivp(f(th), [0, -4 * R], y, events=e, rtol=1e-8, atol=1e-10, method="DOP853", max_step=.3)
        y = s.y[:, -1]
        if th:
            y[1] = rp(rs, b2) * (-1 if own else 1)
    z = w * y[0].real

    def far(q):
        return np.exp(q * 1j * z) * (1 + q * 1j / z), -w * np.exp(q * 1j * z) * (q * 1j - 1 / z - q * 1j / z**2)
    a, b = np.linalg.solve(np.array([far(-1), far(1)]).T, y[2:4])
    return al / abs(a) ** 2, abs(b / a) ** 2


def edge(w, mu, b2=1.5625):
    """where a skin of edge mu rests when their lines weigh w of ours"""
    c2 = 1 + min(b2, w * b2)

    def f(r):
        return math.sqrt(max(r**4 + b2 - c2, 0)) - math.sqrt(max(r**4 + w * b2 - c2, 0)) - 2 * mu * r
    return brentq(f, 1, 4) if f(1) > 0 else 1.0


def l9(mut=False):
    old = [100 * tube(1.03, b, 1, 1, 1.1)[0] for b in (1., 1.5625, 2.25)]
    light = [100 * tube(1.03, 1.5625, 1, q, r)[1] for q, r in ((.5, 1.1), (.31, 1.4))]
    rows, top = [], 0
    for k in KS:
        rs = [edge(k, m) for m in (.05, .3)]
        h = [100 * tube(1.03, 1.5625, k, 1 if not mut else k * k, max(r, 1.0001))[1] for r in rs]
        top = max(top, *h)
        rows.append("%.2f: change-over at %.2f to %.2f a, home %.1f to %.1f" % (k, min(rs), max(rs), min(h), max(h)))
    ok = near(old[0], 76, .01) and near(old[1], 99, .01) and near(old[2], 92, .01) and near(light[0], 4.1, .02) \
        and near(light[1], 15.2, .02) and top < 11
    return ok, "alike %.0f, %.0f, %.0f over at b = 1, 1.25, 1.5, strength 0.5 and 0.31 send %.0f, %.0f home (all the " \
        "record's). Speed alone, b = 1.25 (alike 0.9 home): " % (*old, *light) + "; ".join(rows)


def l10(mut=False):
    """what a change of speed leaves with the thing that makes it, in E/c, light head on, none sent home"""
    push = {k: 1 - 1 / k for k in KS}
    part = 1 + 1 / 9 - (8 / 9) / .5                                      # with a ninth sent home: CHECK-FIELD-804, C12
    hold = {k: (1 + 1 / k) / 2 for k in KS}
    th = np.linspace(0, math.pi, 20001)                                  # a README that comes in evenly from all sides
    even = float(np.sum(np.cos(th) * np.sin(th))) * (th[1] - th[0]) + (0 if not mut else .1)
    ok = near(part, -2 / 3, 1e-9) and abs(even) < 1e-9 and near(push[.5], -1, 1e-9)
    return ok, "a beam: %s E/c, against the beam (with 11 in 100 home %.2f); even from all sides: 0. An uneven one " \
        "pushes a tube %s times as hard as with one speed" % (", ".join("%.2f" % v for v in push.values()), part,
                                                              ", ".join("%.2f" % v for v in hold.values()))


def lane(T0, P, wt, push, R=300.):
    """a thin still plane out of a round hole (radius 1), square to it at latitude T0, lines P that weigh wt(r)"""
    def g(r, T):
        c, p = math.cos(T), push(r)
        F = math.sqrt(p * p * (r * c) ** 4 + p * wt(r) * P * P)
        return F, -2 * p * p * r**4 * c**3 * math.sin(T) / F

    def go(s, y):
        r = 1 + math.exp(s)
        F, FT = g(r, y[0])
        a = math.sqrt((r - 1) * (r + 1))
        x = y[1] / (F * a)
        q = math.sqrt(max(1 - x * x, 1e-300))
        return [(r - 1) * x / (a * q), (r - 1) * FT / q]
    s0 = -14.
    y = solve_ivp(go, [s0, math.log(R - 1)], [T0, g(1., T0)[1] * math.exp(s0)], rtol=1e-7, atol=1e-10).y[:, -1]
    a = math.sqrt(R * R - 1)
    x = y[1] / (g(R, y[0])[0] * a)
    d, rho = x / math.sqrt(1 - x * x), (R + a) / 2
    c, s = math.cos(y[0]), math.sin(y[0])
    q = (rho * c) ** 2 * (s + c * d) / (c - s * d)
    return rho * s + q / (rho * c), 4 * math.pi * q * push(R)


_L = {}


def curve(P, wt, push, tag):
    if (P, tag) not in _L:
        top = math.acos(math.sqrt(P * math.sqrt(wt(1.) / push(1.)) / 1.4))
        u = np.linspace(0, 1, 11)
        v = np.array([(0., 0.)] + [lane(x * top, P, wt, push) for x in u[1:]])
        _L[P, tag] = PchipInterpolator(u, v[:, 0]), PchipInterpolator(u, v[:, 1])
    return _L[P, tag]


def flat_push(r):
    return 1.


def rests(wt, tag, Ps, push=flat_push):
    """the widest gap at which the hole rests between our plane and theirs: gap, its share on our side"""
    best = None
    for P in Ps:
        if P * math.sqrt(wt(1.) / push(1.)) >= 1.4:
            continue
        (h1, f1), (h2, f2) = curve(P, flat_push, flat_push, "ours"), curve(P, wt, push, tag)
        w = np.linspace(0, 1, 161)
        for u in np.linspace(.05, 1, 61):
            f = float(f1(u))
            g = f2(w) - f
            for i in np.nonzero(g[:-1] * g[1:] <= 0)[0]:
                v = brentq(lambda s: float(f2(s)) - f, w[i], w[i + 1])
                a, b = float(h1(u, 1)), float(h2(v, 1))
                if f > 0 and a > 0 and b > 0 and float(f1(u, 1)) / a + float(f2(v, 1)) / b > 0:
                    D = float(h1(u) + h2(v))
                    if best is None or D > best[0]:
                        best = (D, float(h1(u)) / D)
    return best


PLACES = {"d, own length 0.71": (.5, 1, 1, (.7, .8, .9, 1.1)), "e, light weak only": (1, .31, 1, (.65, .7, .73)),
          "e, as fast as strong": (.31, .31, 1, (.65, .7, .73)), "b, light weak only": (1, .2, 1, (.6, .61)),
          "b, as fast as strong": (.2, .2, 1, (.6, .61)), "a, l 0.50, strength ours": (.25, 1, 1, (.8, 1., 1.2)),
          "a, l 0.71, strength 1/2": (.5, .5, 1, (.6, .7, .8)), "a, l 0.50, strength 1/4": (.25, .25, 1, (.6, .65)),
          "d, half push too": (.5, .5, .5, (.6, .7, .8, .9))}


def l11(mut=False):
    out, alike = {}, rests(lambda r: 1., "alike", (.6,))
    for n, (k, al, s, Ps) in PLACES.items():
        if mut and n == "d, own length 0.71":
            k = 1
        far = rests(lambda r: k / al, n + "far", Ps + (.6,), lambda r: s)
        out[n] = far, rests(lambda r: back(k)(r) / al, n + "near", Ps, lambda r: s)
    ride = [rests(back(k), "ride%.1f" % k, (.6, .8, 1., 1.2), lambda r: back(k)(r) / k) for k in (.9, .5)]
    d, e = out["d, own length 0.71"], out["e, light weak only"]
    ok = near(alike[0], 2, .01) and abs(alike[1] - .5) < .005 and near(e[0][0], 1.30, .01) and abs(e[0][1] - .75) < .01
    ok &= d[0][1] < .36 and d[1][1] < .42 and 1.38 < d[0][0] < 1.5 and near(out["e, as fast as strong"][0][1], .5, 1e-6)
    ok &= ride[1] is None and ride[0] is not None
    say = lambda v: "none" if v is None else "%.2f, %.2f" % (v[1], v[0])
    return ok, "the hole's place from our side and the widest gap, if k holds up to the face / if it goes back to 1 " \
        "there. Alike %s. " % say(alike) + "; ".join(
            "%s: %s / %s" % (n, say(v[0]), say(v[1])) for n, v in out.items()) + \
        ". If their push rides on their own metric: k = 0.9 %s; k = 0.5 %s" % (say(ride[0]), say(ride[1]))


def l12(mut=False):
    """a(n): whole means steps, and a step's turn round our line has neither c nor l in it"""
    want, rows, ok = (.25, .5, 1.), [], True                             # 691: e-e, e-p, p-p by our joules x metres
    for x, al in ((1., .25), (.5**.5, .5), (.5, 1.)):
        k = x * x
        ne, npr = (1, 2) if not mut else (1, 1)
        joule = [al * k * u * v for u, v in ((ne, ne), (ne, npr), (npr, npr))]
        pure = [al * u * v for u, v in ((ne, ne), (ne, npr), (npr, npr))]
        ok &= all(near(u, v, 1e-9) for u, v in zip(joule, want)) and npr == 2 * ne
        rows.append("own length %.2f, light %.2f as fast, a step's pull by their metric %.2f of ours: pushes by our "
                    "joules %.2f, %.2f, %.2f (691's), by their own %.2f, %.2f, %.2f" % (x, k, al, *joule, *pure))
    return ok, "electron one step, proton two, whole at any length. " + "; ".join(rows)


def bind(z, a, q):
    pair = 12 / math.sqrt(a) * (1 if z % 2 == 0 and a % 2 == 0 else -1 if z % 2 and (a - z) % 2 else 0)
    return 15.75 * a - 17.8 * a ** (2 / 3) - .711 * q * z * (z - 1) / a ** (1 / 3) - 23.7 * (a - 2 * z) ** 2 / a + pair


def life(z, a, q):
    if z < 4 or a < 8:
        return 1e99
    Q = bind(z - 2, a - 4, q) + 28.3 - .9 * (q - 1) - bind(z, a, q)
    if Q <= 0:
        return 1e99
    r, b = 1.2 * ((a - 4) ** (1 / 3) + 4 ** (1 / 3)), 2 * (z - 2) * q * 1.44 / Q
    x = min(r / b, 1)
    g = 2 * math.sqrt(2 * 3727 * (a - 4) / a * Q) / 197.327 * b * (math.acos(math.sqrt(x)) - math.sqrt(x * (1 - x)))
    return 7e-22 * math.exp(min(g, 200))


def last(q):
    d, top = .782 - .75 * (q - 1), 0
    for z in range(1, 121):
        for a in range(max(z + 1, 2), 3 * z + 4):
            h = bind(z, a, q)
            if h > 0 and bind(z + 1, a, q) - h + d <= 0 and (z == 1 or bind(z - 1, a, q) - h - d <= 0) \
                    and life(z, a, q) > 3e16:
                top = z
    return top


def l13(mut=False):
    v = [last(q) for q in ((1, 2, 4) if not mut else (1, 1, 1))]
    return 88 <= v[0] <= 98 and 20 <= v[1] <= 30 and v[2] < 16, "protons that push 1, 2, 4 times as hard: the last " \
        "element that keeps a billion years is %d, %d, %d" % tuple(v)


def l14(mut=False):
    """weak light: strength = pull/(h c_n).  With our pull that is light 1/q as fast"""
    rows, ok = [], True
    for q in (.31, .2):
        k = 1 / q if not mut else q
        ok &= near(1 / k, q, 1e-12) and k > 1
        rows.append("%.2f: light %.1f as fast, own length %.2f, gravity at rest %.1f; or strength %.2f with light as "
                    "fast as it is strong: length %.2f" % (q, k, k**.5, k, q, q**.5))
    return ok, "from inside, by light alone, weak light and fast light are one (exact); " + "; ".join(rows)


def l15(mut=False):
    """776's hand-over: the two lights have to run alike to 1 in 2e7 or 1e10"""
    fit, rows = (5e-8, 1e-10), []
    for k in KS:
        off = 1 / k - 1 if not mut else 1e-9
        rows.append((k, *(1 / (1 + (off / f) ** 2) for f in fit), math.sqrt(1 / k**2 - 1)))
    least = 1 / math.sqrt(1 + 1.4**2)
    ok = all(r[1] < 1e-10 for r in rows) and near(least, .581, .002)
    return ok, "of the light over, with alike lines: " + "; ".join("k %.2f %.0e, %.0e (our lines would have to slow "
                                                                   "ours at b = %.2f)" % r for r in rows) + \
        "; lines snap at 1.4, so none under k = %.2f" % least


def l16(mut=False):
    """N bits in a hole far wider than l, by their own kilograms"""
    half = .5
    bend = math.sqrt(1 / half)                                           # M (G/G_n)^(1/2), row FACE2
    own = 1 / half if not mut else bend                      # gravity's own length is ours: E there, read 1/k
    return near(own / bend, math.sqrt(2), 1e-9), "half gravity by the bend: the same bits weigh %.2f; by an own " \
        "Planck length %.2f (row FACE2's root holds for the bend alone). Row B6: k_n/k = %.1f by the bend, 1 by an " \
        "own length" % (bend, own, half)


def l17(mut=False):
    """their empty sky's heat: weight goes as T^4/c_n^3 at one beat"""
    r = {k: [t * k**(.75 if not mut else 0) for t in (.33, .45)] for k in KS}
    ok = r[.5][0] < .21
    return ok, "warmth allowed beside us, over ours: " + "; ".join("k %.2f: %.2f to %.2f by our count, %.2f to %.2f by "
                                                                   "theirs" % (k, *v, v[0] / k, v[1] / k)
                                                                   for k, v in r.items())


def l18(mut=False):
    """a sky with a rest of stiffness lam: 3 H^2 (1 + 3 lam/2) = K rho; the null sum of matter and of the rest"""
    lam, K, rho, p, k = sp.symbols("lam K rho p k", positive=True)
    H2 = K * rho / (3 * (1 + sp.Rational(3, 2) * lam))
    Hdot = -K * (rho + p) / (2 * (1 + sp.Rational(3, 2) * lam))
    rest = sp.simplify((-2 * Hdot / K - (rho + p)) / (rho + p))
    whole = sp.simplify(rest + 1)
    both = sp.simplify((1 / (k * (1 + sp.Rational(3, 2) * lam))).subs(lam, sp.Rational(2, 3) * (1 / k**2 - 1)))
    at = rest.subs(lam, 2 if not mut else 0)
    return at == -sp.Rational(3, 4) and whole.is_positive and both == k and H2.is_positive, \
        "the rest alone has a null sum of %s of matter's at lam = 2, below nought; both together 1/4, above. " \
        "That lam brings the growing sky's gravity from 1/k to k" % at


def l21(mut=False):
    """gravity's whole wave: its height at a plane over the whole, and the step in its slope there (811)"""
    l, a = sp.symbols("l a", positive=True)
    whole = 16 * l * a**3 * sp.Rational(1, 120)                          # sum of (1 + y/l + ...)^-6 over 16 corners
    eight = sp.simplify(sp.Rational(15, 512) * (4 / l) * (4 / a) ** 3 * whole)

    def side(bend):                                                      # our plane (1) and theirs, a hair apart
        all_ = (1 + bend) / 2
        return 1 / all_, 1 / all_, 1.0, (1 / bend if not mut else 1.0)
    h1, h2, s1, s2 = side(2)
    deep = math.log(2) / 2
    ok = eight == 1 and h1 == h2 and near(s2 / s1, .5, 1e-12) and near(math.exp(-2 * deep), .5, 1e-12)
    return ok, "eight: 1/whole = 15/512 x the four steps (exact). Side by side with a plane of half our push: height " \
        "%.2f, %.2f, one for both; steps 1 and %.2f. Alone in a bulk height and step are one number. At %.2f l down " \
        "or %.2f a along a wall, the height is a half" % (h1, h2, s2, deep, deep)


REACH = (1.53, 6.0)                                                         # a wall's reach over l5 (READ, 637, 727)


def l22(mut=False):
    """the three grains (812): l5^3 = l_P^2 l ; l8^6 = l_P^2 V, V = 2 l a^3/15 ; count N = V/l8^4"""
    lp, rows, ok = math.sqrt(HB * G / C**3), [], True
    for i in (0, 1):
        l5_ = (lp**2 * ELL[i]) ** (1 / 3)
        a = REACH[i] * l5_ if not mut else hole(i)["a"]            # the mutant: the hole's radius for the reach
        V = 2 * ELL[i] * a**3 / 15
        l8 = (lp**2 * V) ** (1 / 6)
        n = V / l8**4
        ok &= near(l8 / math.sqrt(n), lp, 1e-9) and .8 < l8 / l5_ < 1.8 and a < hole(i)["a"] < ELL[i]
        rows.append("l5 %.1e, l8 %.1e, a wall's reach %.1e, V^(1/4) %.1e m, N %.0e, l8/l_P %.0e, the README's hole %.1e"
                    % (l5_, l8, a, V**.25, n, math.sqrt(n), hole(i)["a"]))
    return ok, "; ".join(rows) + ". A hole narrower than the reach counts by l8^6, up to l by l5^3 (the README's), " \
        "wider by l_P^2"


def rows99():
    spec = importlib.util.spec_from_file_location("wt807", os.path.join(D68, "warptheorem.py"))
    m = importlib.util.module_from_spec(spec)
    sys.path.insert(0, D68)
    spec.loader.exec_module(m)
    sys.path.pop(0)
    return [n for _, n, _, _ in m.LEMMAS_NOW]


def table():
    with open(os.path.join(D68, "PASS-807.tsv"), encoding="utf-8") as f:
        return list(csv.reader(f, delimiter="\t", quoting=csv.QUOTE_NONE))


VERDICTS = {"stands", "wants a word", "wants a new sum", "narrowed", "reading falls"}


def l19(mut=False):
    """the table against the register: one line missing"""
    have = {n.split()[0]: n for n in rows99()}
    mine = [r for r in table()[1:] if r[0].startswith("row ")]
    if mut:
        mine = mine[1:]

    def tidy(s):
        return " ".join(s.split())
    names = [r[0][4:] for r in mine]
    bad = [r[0] for r in mine if tidy(r[1].split('"')[1]) not in tidy(have.get(r[0][4:], ""))]
    n = {v: sum(r[2] == v for r in mine) for v in VERDICTS}
    ok = len(have) == 99 and sorted(names) == sorted(have) and not bad and all(r[2] in VERDICTS for r in mine)
    return ok, "99 rows, each once: %d stand, %d want a word, %d want a new sum; unlike the register: %s" % (
        n["stands"], n["wants a word"], n["wants a new sum"], bad or "none")


def l20(mut=False):
    """the table against the pages: one sentence altered"""
    def tidy(s):
        return re.sub(r"\s+", " ", s.replace("*", "").replace("&#x27;", "'"))
    files, bad, n = {}, [], 0
    for r in table()[1:]:
        if len(r) != 4:
            bad.append(r[0])
            continue
        if r[0].startswith("row "):
            continue
        name = r[1].split(" ")[0].strip(",:;")
        quotes = re.findall(r'"([^"]+)"', r[1])
        path = os.path.join(D68, name)
        if name not in files:
            files[name] = tidy(open(path, encoding="utf-8").read()) if os.path.isfile(path) else ""
        for q in quotes:
            n += 1
            if tidy(q + ("x" if mut and n == 1 else "")) not in files[name]:
                bad.append((name, q[:60]))
        if not quotes or r[2] not in VERDICTS:
            bad.append((name, "no quote, or a strange verdict"))
    md = os.path.join(D68, "PASS-807.md")
    page = open(md, encoding="utf-8").read().split("\n") if os.path.isfile(md) else [""]
    long = [i + 1 for i, v in enumerate(page) if len(v) > 121 and not v.startswith("|")]
    ok = not bad and len(page) <= 142 and not long   # 135, and a dated note for items 818 and 819
    return ok, "%d sentences quoted from %d files, all found: %s; the page has %d lines, too long: %s" % (
        n, len(files), bad or "yes", len(page) - 1, long or "none")


CHECKS = [l1, l2, l3, l4, l5, l6, l7, l8, l9, l10, l11, l12, l13, l14, l15, l16, l17, l18, l19, l20, l21, l22]


def main():
    t0, bad = time.time(), 0
    mutants = "--mutants" in sys.argv
    for f in CHECKS:
        ok, text = f(mutants)
        good = bool(ok) != mutants
        bad += not good
        name = f.__name__.upper()
        if mutants:
            print("%s %s" % (name, "caught" if good else "NOT CAUGHT"))
        else:
            print("%s %s: %s" % (name, "ok" if good else "FAILS", text))
    print("%s in %.0f s" % ("all good" if not bad else "%d bad" % bad, time.time() - t0))
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
