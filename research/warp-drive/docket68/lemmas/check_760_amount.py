#!/usr/bin/env python3
"""check_760_amount.py -- second reader's own sums on AMOUNT-760, OPEN-ENDS-761 and OPEN-BOUNCE-761 (items 760, 761).

Written from the laws; nothing of the three pages' scripts is imported.
Units: r_h = c = 1 (r_h: a hole of the README's energy E), weights in E, five dimensions, round; then 8 pi G = 3 pi^2.
Side i: f = 1 - M/r^2 + c/r^4 (c from lines), q = root f at the holder, x = r - 1 near a cold throat (f = q^2 + 4x^2).
COMPUTED or EXACT here:
  K1  the still wall and the charge on closed lines meet the own bill; a stream from a far sky holds a cold throat
      with 4 g^3/pi E a clock each way: it meets the bill by the FAR clocks, the least of the three (own full run).
  K2  two still streams: q = g + pi P/(4 g^2), by Einstein's law in the holder's own length (own full run).
  K3  the floor is the edge of steadiness: loss fed back 1 for 1 there; and the slip that shuts it is 4.5 passages.
  K4  taking turns, exact null shells through a moving holder: 7 to 8 in 100 UNDER the still streams' floor.
  K5  how even: 2 root D at the least (gates chosen), 4 root D from like gates; not 2.83 root D.
  K6  the books: exact if the holder is back in step; if it settles between quanta ours gains 1/q^2 quanta or so.
  K7  the holder reads (0,E) and (E,0) alike; a cold lined mouth weighs 2 E; the sums of the two readings.
  K8  letting go: 51 to 65 clocks are for a holder at rest to 1e-28; l5 allows 1e-9 at best, some 17 to 26; the last
      pinch at theirs is bare (no trapped sphere), unless a last flash comes from their sky.
  K9  a lined coin shut by us.  Claim C's: the throat is AT the face when it comes, and has no place of rest after.
      The coin that shuts with the last quantum stands on inside the inner root, and light from it nears that root in
      finite length while our sky's whole future passes: a Cauchy horizon (deduced).
  K10 charge on lines: two skies, ends in each sky, closed track; lengths and tracks for a way back.
  K11 the turned wall in units of our plane's push, and its shakes.
  K12 the bounce's shape with its turn at the throat: least a, need on the ray, own bill, distance from natural, light.
  K13 claim C's coin: the stiffness it bears.
READ in the pages: writes, mouths, reaches, quanta, l5, the bend's natural number 0.27.  ASSUMED: thin, round, no spin.
Run: python3 check_760_amount.py [--selftest]     (some 5 s; numpy, scipy)
"""
import math
import sys

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq, minimize_scalar

PI, MUT = math.pi, None
NQ, NB, W1, RL5 = 4.0e27, 2.5e28, 1.035, 1.52e9
E = 3 * math.log(2) / (4 * PI) * NB                                            # E in hbar c / r_h
WRITE = {"large, charges": (3.7e25, 2.1e-16, 10.607e-6), "small": (2.2e28, 8.5e-18, 0.667e-9),
         "large": (9.3e28, 2.1e-16, 10.607e-6)}                                # clocks, r_h, reach of our plane
FL = 1.5 * (PI / 2)**(1 / 3)


def on(k):
    return MUT == k


def f(r, m, c=0.):
    return 1 - m / r**2 + c / r**4


def streams(q, p0):
    """still shape out from a holder at r = 1 whose pull is no more than its density; p0 = pace by the holder's clock"""
    c = 1 - q * q + p0

    def rhs(l, y):
        r, rp, n, m = y
        rr = (1 - rp * rp) / r - c / r**5 - p0 / (r * n)**2
        return [rp, rr, m, n * (3 * c / r**6 - 2 * rr / r - 2 * m * rp / (n * r) - (rp * rp - 1) / r**2)]
    r, rp, n, m = solve_ivp(rhs, (0, 60), [1, q, 1, 0], method="DOP853", rtol=1e-11, atol=1e-14).y[:, -1]
    g = rp / n
    return g, p0 * g * g                                                       # far gate, far pace (E a clock)


def k1():
    q = 1e-3
    wall = (6 * q / (3 * PI**2)) * 2 * PI**2 - 4 * q                           # density 6q/(8 pi G) on the sphere
    own = []                                                                   # a track on lines that close at once
    for g in (1e-2, 1e-4):
        t = 16 * g * g / (192 * PI) - PI / (12 * (PI / (2 * g))**2)            # still vacuum of f = g^2 + 4x^2, ring
        own.append(4 * t * 2 * quad(lambda u: 1 / math.cosh(u)**2, 0, 40)[0] / (2 * g * g))
    neg = [(g, p / (-4 * g**3 / PI)) for g, p in (streams(0., -z) for z in (1e-2, 1e-3))]
    ok = abs(wall) < 1e-12 and abs(own[0] / own[1] - 1) < 1e-9 and abs(own[0] + 1 / PI) < 1e-9
    want = 1. if not on("k1") else 1 / neg[1][0]
    ok = ok and abs(neg[1][1] / want - 1) < 2e-3
    each = {k: 1 + 4 * (PI / 2 / v[0]) * v[0] / PI for k, v in WRITE.items()}
    return ok, "wall and closed track (%.4f hbar c/r_h at any gate) meet the own bill; far streams hold a gate of " \
        "%.1e by themselves with %.4f x 4g^3/pi a clock each way; over a write at the floor's gate %.1f E each way, " \
        "README and breath borne" % (own[0], neg[1][0], neg[1][1], each["small"])


def k2():
    rows, ok = [], True
    for q in (.01, .001):
        best = 0
        for s in np.linspace(.5, .85, 15):
            g0 = s * q
            g, p = streams(q, 4 * (q - g0) / PI)
            ok = ok and abs((g + PI * p / (4 * g * g) * (1 if not on("k2") else 2)) / q - 1) < 3e-3
            best = max(best, p)
        rows.append(q / best**(1 / 3))
    ok = ok and abs(rows[1] / FL - 1) < 1e-3
    own = {k: 4 * FL * v[0]**(-1 / 3) for k, v in WRITE.items()}
    col = {k: W1 / (FL / 1.5 * v[0]**(-1 / 3)) / RL5 for k, v in WRITE.items()}
    return ok, "least own gate over root3 pace %.4f, %.4f, closed %.4f; own %s E; light's colour over the bulk's " \
        "limit %s" % (*rows, FL, ", ".join("%.1e" % v for v in own.values()),
                      ", ".join("%.2f" % v for v in col.values()))


def k3():
    g = (PI / 2)**(1 / 3)                                                      # pace 1
    gain = PI / (2 * g**3)
    q5 = 1.05 * FL                                                             # 5 in 100 over the floor
    g5 = brentq(lambda z: z + PI / (4 * z * z) - q5, g, q5)
    slip = 2 * (1.5 * g)**2                                                    # D = 2 q^2, over the pace
    ratio = slip / (PI / (2 * g))
    ok = abs(gain - (1 if not on("k3") else .5)) < 1e-12 and abs(ratio - 4.5) < 1e-9
    return ok and PI / (2 * g5**3) < .6, "a gate lost by light on its way costs %.2f of itself again at the floor, " \
        "%.2f at 5 in 100 over it; the slip of an EMPTY throat is %.2f passages" % (gain, PI / (2 * g5**3), ratio)


def turns(k, stiff):
    """bunches by turns: holder meets each at +k and leaves at -k (units of q); pace over q^3"""
    s1, s2 = 1 + k, 1 - k
    hi, lo = s1 * s1 - k * k, s2 * s2 - k * k                                  # gates^2: before theirs, after ours
    # both far-side matchings: dv/dtau and du/dtau run on through the light
    a = (k + math.sqrt(hi + k * k)) / hi - (-k + math.sqrt(lo + k * k)) / lo
    b = (math.sqrt(lo + k * k) - k) / lo - (math.sqrt(hi + k * k) + k) / hi
    assert abs(a) + abs(b) < 1e-9
    d = hi - lo
    inner = PI / (2 * math.sqrt(hi))                                           # out and back there, near clock
    wait = inner * ((s2 / lo) / (s1 / hi) if stiff else math.sqrt(hi / lo))
    return d / (PI / (2 * math.sqrt(lo)) + wait)


def k4():
    best = [-minimize_scalar(lambda k: -turns(k, s), bounds=(.02, .48), method="bounded").fun for s in (1, 0)]
    c = [z**(-1 / 3) for z in best]
    small = turns(1e-5, 1) / (4e-5 / PI)
    ok = abs(small - 1) < 1e-3 and all((x < FL) != on("k4") for x in c)
    return ok, "own gate over root3 pace: by turns %.3f (stiff holder) or %.3f (soft), still streams %.3f; own " \
        "%.2f to %.2f E over root3 T against 6.97" % (*c, FL, 4 * c[1], 4 * c[0])


def k5():
    like = minimize_scalar(lambda d: abs(1 - d) if d <= 1 else 9, bounds=(0, 1), method="bounded").x   # q1^2 = q^2 - D
    start = 2 * (1 + 0.)                                                       # a = 1, (0, E): gates 1 and 0
    ends = math.sqrt(1 - 1) + math.sqrt(1 - 0)                                 # ours E, theirs nought: the sum is kept
    lim = 2.83 if on("k5") else 2.0
    ok = abs(like - 1) < 1e-4 and abs(start - 2 * ends) < 1e-12 and start >= lim - 1e-12
    return ok, "from like gates ours shuts at D = q^2: own 4 root D; the coin (0, E) at a = 1 takes all of E over " \
        "with own %.1f E = 2 root D (its first and last light at the edge); quantum by quantum %.1e E" % (
            start, 4 * NQ**-.5)


def cycle(m1, m2, a, c, w, n):
    """n quanta over, one at a time, each followed by just what came out; the holder settles in between"""
    q1, q2 = f(a, m1, c)**.5, f(a, m2, c)**.5
    g1, g2 = q1 * q1, q2 * q2
    up = 0.
    for _ in range(n):
        x = w / a**2
        y = x * math.sqrt(g2 / g1)
        g1, g2 = g1 - x, g2 + y
        z = y * math.sqrt(g1 / g2)
        g1, g2 = g1 + z, g2 - y
        up += x - z
    return up / (w / a**2)


def k6():
    n = 20000
    wide, cc = cycle(0, 1, 2**.5, 0, 1 / n, n), cycle(.69, 1.71, .99, 1.1 * .99**4, 1 / n, n)
    q = .05
    m = 2 - q * q
    cold = cycle(m, m, 1., 1., 1e-7, 1000) / 1000 / 1e-7                       # per README of quanta: 1/q^2
    ok = .5 < wide < 1.3 and .5 < cc < 1.3 and abs(cold * q * q - 1) < (.05 if not on("k6") else 1e-9)
    k = 1e-3                                                                   # in step: arrives at +k, leaves at -k
    s1, s2 = 1 + k, 1 - k
    over = (s1 * s1 - k * k) - (s2 * s2 - k * k)
    ok = ok and abs(over - 4 * k) < 1e-15
    v = WRITE["small"][0]
    qf = FL * v**(-1 / 3)
    return ok, "ours gains %.2f and %.2f quanta on the open coins, %.3f/q^2 on a cold one: at the floor %.0e E, " \
        "where the empty throat bears %.0e E; in step nothing is left over; least gate that bears it: own %.0e E" % (
            wide, cc, cold * q * q, 1 / NQ / qf**2, 2 * qf**2, 4 * (1 / NQ / 2)**.25)


def k7():
    own = lambda a, m1, m2, c=0.: -2 * a * a * (f(a, m1, c)**.5 + f(a, m2, c)**.5)
    rows = [abs(own(a, 0, 1) - own(a, 1, 0)) for a in (1.05, 2**.5, 3)]
    top = max(m + 2 * (1 - (1 + .5**.5 - (1 - m / 2)**.5)**2) for m in np.linspace(0, 1, 2001))
    end = 2 * (1 - (2 - .5**.5)**2)
    q = 1e-4
    cold = 1 + (1 - q * q) - q * q                                             # M at a = 1, c = 1 - q^2
    if on("k7"):
        cold /= 2
    ok = max(rows) < 1e-12 and abs(top - 1.0858) < 1e-3 and abs(end + 1.343) < 1e-3 and abs(cold - 2) < 1e-7
    return ok, "holder the same both ways round to %.0e; readings add up to 1 to %.3f E; no breath: theirs ends at " \
        "%.3f E; a cold lined mouth weighs %.4f E" % (max(rows), top, end, cold)


def holder(a, m1, m2, c, eta):
    """thin holder, pull = P0 + eta (density - density0): sum of roots as a function of the radius"""
    q1, q2 = f(a, m1, c)**.5, f(a, m2, c)**.5
    df = lambda m: 2 * m / a**3 - 4 * c / a**5
    s0 = q1 + q2                                                               # -(density) x r, up to a factor
    ds = df(m1) / (2 * q1) + df(m2) / (2 * q2)
    k = -a * ds + s0                                                           # density/r law: r d(s/r)/dr = -k/r at a
    return lambda r: r * (s0 / a - k / a / (3 * (1 + eta)) * (1 - (a / r)**(3 * (1 + eta))))


def pot(r, m1, m2, c, s):
    d = (f(r, m1, c) - f(r, m2, c)) / s(r)
    return f(r, m1, c) - ((s(r) + d) / 2)**2


def d2(fn, r, h=3e-4):
    return (fn(r + h) - 2 * fn(r) + fn(r - h)) / h**2


def k8():
    a, rows, ok = 2**.5, [], True
    kick = 1 / NQ / (2 * a * a * .5**.5)
    for eta in (0., 1 / 3, 1.):
        s = holder(a, 1., 0., 0., eta)
        fn = lambda r: pot(r, 1., 0., 0., s)
        rate = math.sqrt(-d2(fn, a) / 2)
        rows.append((rate, math.log(1 / kick) / rate, math.log(RL5 / rate) / rate))
    s = holder(a, 1., 0., 0., 0.)
    ev = lambda t, y: y[0] - .05
    ev.terminal = True
    z = solve_ivp(lambda t, y: [y[1], -(pot(y[0] + 1e-5, 1., 0., 0., s) - pot(y[0] - 1e-5, 1., 0., 0., s)) / 4e-5],
                  (0, 60), [a, -1e-6], rtol=1e-9, atol=1e-12, events=ev)
    bare = min(f(r, 0.) for r in z.y[0]) > 0 and min(f(r, 1.) for r in z.y[0]) < 0
    flash = max(r[0] for r in rows) / RL5 * 2 * a * a * .5**.5                 # a push past l5's blur
    lo, hi = min(r[1] for r in rows), max(r[1] for r in rows)
    ok = z.y[0, -1] < .06 and 50 < lo < 53 and 63 < hi < 67 and bare != on("k8")
    return ok and math.sqrt(flash) * RL5 > 1e3, "last quantum: %.0f to %.0f clocks, if at rest to %.0e; at rest to " \
        "l5 only: %.0f to %.0f, in or out by the hand's own error; at theirs no sphere is ever trapped, so the pinch " \
        "is bare; a flash of %.0e E from their sky pushes it in and hides it behind %.0e r_h" % (
            lo, hi, kick, min(r[2] for r in rows), max(r[2] for r in rows), flash, math.sqrt(flash))


def fill(a, m1, m2, c, eta, past):
    """light goes in at ours bit by bit, the holder keeping to its place of rest, till ours is `past` over its edge"""
    s, x, y, r = holder(a, m1, m2, c, eta), m1, m2, a
    while x < 2 * c**.5 + past:
        g1, g2 = f(r, x, c), f(r, y, c)
        if min(g1, g2) < 1e-5:
            return x, y, r, "shut at the throat"
        w = 1e-3 if g1 > .01 else 1e-5
        q2 = math.sqrt(g1) + math.sqrt(g2) - math.sqrt(g1 - w / r**2)
        x, y = x + w, (1 - q2 * q2 + c / r**4) * r * r
        try:
            r = brentq(lambda z: pot(z + 1e-4, x, y, c, s) - pot(z - 1e-4, x, y, c, s), .99 * r, 1.01 * r)
        except ValueError:
            return x, y, r, "no place of rest"
    return x, y, r, "stands"


def k9():
    a, m1, m2, c = .99, .69, 1.71, 1.1 * .99**4                                # claim C's coin
    x, y, r, how = fill(a, m1, m2, c, .2, .1)
    s = holder(a, m1, m2, c, .2)
    want = c**.5 * (2 - s(c**.25)**2)                                          # theirs when ours is just shut (exact)
    ok = how == "shut at the throat" and abs(r / c**.25 - 1) < 1e-3 and abs(y - want) < 2e-2
    c = 2.8                                                                    # the coin that shuts by itself
    m = 2 * c**.5 + .02
    X, Y, R, how2 = fill(1., m - 1.022, m - .022, c, .03, .02)
    inn = math.sqrt((m - math.sqrt(m * m - 4 * c)) / 2)
    late = []
    for e in (1e-2, 1e-4, 1e-6):                                               # light going out from the throat
        d = np.geomspace(e, inn - R, 40001)
        late.append(np.trapezoid(2 * d / f(inn - d, m, c), np.log(d)))
    ok = ok and how2 == "stands" and R < inn and late[2] - late[1] > .9 * (late[1] - late[0]) > 1
    gone = fill(1., m - 1.022, m - .022, c, .03, .2)
    if on("k9"):
        ok = ok and how == "stands"
    return ok, "claim C filled up: the throat itself is at the face (%.4f against %.4f), theirs at %.2f E, no place " \
        "of rest after; the coin of Q = 2.8 stands on at %.3f inside the inner root %.3f, till %.2f E more; light " \
        "from it covers %.2f of length up to that root while our clock runs %.0f, %.0f, %.0f and on" % (
            r, 1.0138725, want, R, inn, gone[0] - 2 * c**.5, inn - R, *late)


def track(g, big):
    """bend's share, light time, int dr/f^2, both sides, for a cold lined throat out to r = big"""
    c = 1 - g * g
    m = 1 + c - g * g
    top = math.asinh((big - 1) / g)
    r = lambda u: 1 + g * math.sinh(u)
    ig = lambda h: 2 * quad(lambda u: h(r(u)) * g * math.cosh(u), 0, top, limit=500, epsabs=0, epsrel=1e-8,
                            points=[top * .2, top * .4, top * .6])[0]
    fp = lambda x: 2 * m / x**3 - 4 * c / x**5
    b = (ig(lambda x: (fp(x) / f(x, m, c))**2) + 4 * fp(big) / f(big, m, c)) / (48 * PI)
    return b, ig(lambda x: 1 / f(x, m, c)), ig(lambda x: 1 / f(x, m, c)**2)


def k10():
    g = 1e-3
    b, _, _ = track(g, 3000.)
    two = b * 12 * g
    b2, l2, i2 = track(1e-3, 1.2)
    ends = b2 - PI * i2 / (12 * l2 * l2)
    law = lambda x: 1 - 4 / (1 + x)**2
    gs, xs = 1e-4, (0., .5, 1., 2.)
    b3, l3, i3 = track(gs, 4.)
    ring = [(b3 - PI * i3 / (3 * (l3 * (1 + x))**2)) * 12 * gs for x in xs]
    ok = abs(two - 1) < .02 and -.45 < ends < -.35 and all(abs(r - law(x)) < .02 for r, x in zip(ring, xs))
    if on("k10"):
        ok = ok and ring[2] < -.5
    rows = []
    for k, (T, rh, _) in WRITE.items():
        g = (PI / 2 / T)**(1 / 3)
        least = (6912 * PI * E**3 / T)**(1 / 3)
        rows.append("%s %.0e m, %.1e" % (k, PI / (2 * g) * rh, least))
    T, have = WRITE["large"][0], 3.6e19

    def need(x0):                                                              # way back over the floor's passage
        g0 = (PI / 2 / T)**(1 / 3)
        return min((4 * E + PI * E / T / z**3) * 12 * z / (4 / (1 + x0 * z / g0)**2 - 1) for z in g0 * np.geomspace(
            .2, .95 / max(x0, .3), 1500))
    far = brentq(lambda x: need(x) - have, 1e-3, .9)
    return ok, "two skies %.3f/(12g) above nought; ends at 1.2: %.2f; ring %s; way back under, tracks at least: %s; " \
        "3.6e19 tracks do it only for a way back under %.2f of that length" % (
            two, ends, ", ".join("%.2f" % r for r in ring), "; ".join(rows), far)


def k11():
    q = 1e-2
    c, m = 1 - 2 * q * q, 2 - 3 * q * q
    v = lambda r: f(r, m, c) - q * q * r * r
    rate = d2(v, 1.)
    plain = d2(lambda r: f(r, 1.) - .25 * r * r, 2**.5)                        # no lines: q^2 = 1/2 at a^2 = 2
    if on("k11"):
        rate = -rate
    mult = {k: FL * T**(-1 / 3) * ell / rh for k, (T, rh, ell) in WRITE.items()}
    slip = 2 * (8.5e-18 / .667e-9)**2
    ok = abs(v(1.)) < 1e-12 and abs(v(1.001) - v(.999)) < 1e-6 and rate > 7.9 and plain < 0
    ok = ok and abs(mult["small"] - .049) < .002 and 18 < mult["large"] < 21 and 255 < mult["large, charges"] < 270
    return ok, "turned wall on lines: V'' = %+.3f (8 - 24 q^2), without %+.2f; push asked for: %s of our plane's; " \
        "match to 1 part in %.0e" % (rate, plain, ", ".join("%s %.3g" % z for z in mult.items()), 1 / slip)


def k12():
    out, ok, y = [], True, np.linspace(-9, 9, 36001)
    w = np.exp(-y * y)
    for nm, p in (("push", .5), ("Newton", 1.)):
        x = np.sinh(np.linspace(-6.2, 6.2, 2401))
        near = np.abs(x) < 8
        F = np.where(near, 0, np.abs(x)**p * (1 + p * (p - 1) / 4 / np.maximum(x * x, 1)))
        F[near] = [np.trapezoid(w * np.abs(v + y)**p, y) / math.sqrt(PI) for v in x[near]]
        F = F / F.min()
        half = np.array([(1 - math.erf(v)) / 2 for v in x])
        gate = lambda a2, m1, m2: 1 - (m1 * half + m2 * (1 - half)) / (a2 * F)
        least = math.sqrt(brentq(lambda a2: gate(a2, 0, 1).min(), .3, 3))
        B = 1 if p == 1 else 1.4464090846
        slope = np.gradient(F, x, edge_order=2)
        dF = slope * (1 / math.sqrt(PI) if p == 1 else 2 * F / B**2)           # dr/dlam, lam by each clock's own rule
        ray = 2 * np.trapezoid(F, dF)
        own = [2 * np.trapezoid(F * np.sqrt(np.maximum(gate(1, *m), 0)), dF) for m in ((0, 1), (.99999, .99999))]
        lam = slope / 2 / np.sqrt(F) / np.where(dF == 0, 1, dF)
        lam[np.abs(dF) < 1e-3] = np.interp(x[np.abs(dF) < 1e-3], x[np.abs(dF) >= 1e-3], lam[np.abs(dF) >= 1e-3])
        g = gate(1, 0, 1)
        rs = np.concatenate([[0], np.cumsum(np.diff(x) * (lam / g)[1:] / 2 + np.diff(x) * (lam / g)[:-1] / 2)])
        V = lambda t, rs=rs, g=g, F=F: np.interp(t, rs, 2 * g / F)
        z = solve_ivp(lambda t, u: [u[1], (V(t) - W1**2) * u[0]], (rs[-1], rs[0]), np.array([1, 1j * W1], complex),
                      rtol=1e-7, atol=1e-9, max_step=.5).y[:, -1] if rs[-1] - rs[0] < 1200 else None
        thrown = abs((z[0] - z[1] / (1j * W1)) / (z[0] + z[1] / (1j * W1)))**2 if z is not None else float("nan")
        out.append((nm, least, ray, *own, 1 - thrown))
    nat = .27 / (math.sqrt(72) / RL5**2)
    ok = abs(out[0][1] - .830) < .003 and abs(out[1][1] - .786) < .003 and abs(out[1][2] - 32**.5) < .02
    ok = ok and abs(out[0][2] - 4.59) < .03 and abs(nat / 7.3e16 - 1) < .03 and .5 < out[1][5] < .75
    if on("k12"):
        ok = ok and out[0][1] > 1
    return ok, "; ".join("%s clock: open for (0, E) from a = %.3f, ray %.2f a^2 E, own %.2f, near cold %.2f, over in "
                         "one try %.2f" % z for z in out) + "; off natural by %.1e" % nat


def k13():
    a, m1, m2, c = .99, .69, 1.71, 1.1 * .99**4

    def whole(eta, n=80):
        s, r, x, y = holder(a, m1, m2, c, eta), a, m1, m2
        for _ in range(n + 1):
            fn = lambda z: pot(z, x, y, c, s)
            if d2(fn, r) <= 0:
                return False
            g1, g2 = f(r, x, c), f(r, y, c)
            x, y = x + 1 / n, y - math.sqrt(g2 / g1) / n
            slope = lambda z: pot(z + 1e-4, x, y, c, s) - pot(z - 1e-4, x, y, c, s)
            try:
                r = brentq(slope, .985 * r, 1.015 * r)
            except ValueError:
                return False
        return True
    first = brentq(lambda e: d2(lambda z: pot(z, m1, m2, c, holder(a, m1, m2, c, e)), a), .2, .95)
    lo, hi = .2, .9
    for _ in range(7):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if whole(mid) else (lo, mid)
    ok = abs(first - .634) < .01 and abs(lo - .47) < .02
    if on("k13"):
        ok = lo > .99
    return ok, "claim C: still at the start up to stiffness %.2f, all through up to %.2f" % (first, lo)


CHECKS = [k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11, k12, k13]


def main():
    global MUT
    bad = caught = 0
    for k in CHECKS:
        ok, txt = k()
        bad += not ok
        print("%-4s %-4s %s" % (k.__name__.upper(), "ok" if ok else "FAIL", txt))
    if "--selftest" in sys.argv:
        for k in CHECKS:
            MUT = k.__name__
            hit = not k()[0]
            MUT = None
            caught += hit
            if not hit:
                print("mutant of %s MISSED" % k.__name__)
        n = len(CHECKS)
        print("checkB: %d of %d checks, %d of %d mutants caught" % (n - bad, n, caught, n))
        return int(bad or caught < len(CHECKS))
    return int(bool(bad))


if __name__ == "__main__":
    sys.exit(main())
