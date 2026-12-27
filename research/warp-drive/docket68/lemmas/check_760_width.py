#!/usr/bin/env python3
"""check_760_width.py -- a second reader's own sums on THEOREM-760.md and OPEN-INFO-761.md (items 760, 761).

Written from the laws; it imports nothing of the two pages' scripts.  Amounts only: nothing here finds, sorts or reads
a share, couples two sides, or keeps a face quiet.
Units: r_h (a hole of the README's energy E) = c = h-bar = 1; weights in E; a clock is r_h/c.  Side i of a round, thin
throat of radius a: f = 1 - M/r^2 + c/r^4 (five dimensions), gate q = sqrt(f(a)), Q = c/a^4.  What lies inside a side's
sphere weighs a^2 (1 - q^2).  Light that goes over by e lowers q^2 here by e/a^2 and comes out q2/q1 bluer over there.
  K1  computed  the width law by running 4,000 random coins (unlike weights, unlike lines on the two sides)
  K2  computed  the README's own size in turns, plain light coming back between; and its hill
  K3  computed  a holder that keeps colours (732's soft one) at the README's own size: no face, and how much gets over
  K4  computed  the bowl under the holder, from its own law; the rule of steadiness; none without lines
  K5  exact     at Q = 1 push = -density/3 whatever the gates; so the place of rest stays
  K6  computed  the large end: least widths there
  K7  computed  what comes home, one colour (1.03, READ)
  K8  exact     lines and faces: Q >= 1 no face, room left to one; Q < 1 a face with the lines still through
  K9  computed  N bits as heat light: clocks at W = E, by weight; with the light that comes home sent again
  K10 computed  the least gate with the light's weight, and with its push on the holder too: 16/(27 pi)
  K11 estimate  turns: what a turn weighs; what their hill sends back into the README's way
  K12 read      M's words as quoted; rows called "stands" that rest on rows called "fails"; the statement's own words
READ: N = 2.5e28 bits; writes 3.7e25, 2.2e28, 9.3e28 (HILL-SUMS-751.md); r_h 8.5e-18 and 2.1e-16 m; light on light to
hadrons 4e2 nb at 10 to 110 GeV (OPEN-INFO-761.md), taken not to grow.  ASSUMED: thin holder, light on our plane.
Run: python3 check_760_width.py [--selftest]     (some 5 s with the mutants)"""
import csv
import importlib.util
import math
import os
import re
import sys
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq

sys.dont_write_bytecode = True
D68 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
N, LN2 = 2.5e28, math.log(2)
E = 1.5 * N * LN2 / (2 * math.pi)
MEMO = {}


def memo(key, make):
    if key not in MEMO:
        MEMO[key] = make()
    return MEMO[key]


# ---- books of a coin ------------------------------------------------------------------------------------------------
def go(a, u, v, W, n=400):
    """W goes from side one (gate u) to side two (gate v), grain by grain; first and last colour, gates at the end"""
    e, col = W / n, []
    for _ in range(n):
        u2 = u * u - e / a**2
        if u2 <= 0:
            return None
        x = 2 * v / (u + math.sqrt(u2))
        col.append(x)
        v, u = math.sqrt(v * v + e * x / a**2), math.sqrt(u2)
    return min(col), max(col), u, v


def k1(mut):
    rng, worst, n = np.random.default_rng(760), 9.0, 0
    while n < 4000:
        a, Q1, Q2 = rng.uniform(1, 2.2), rng.uniform(0, 2), rng.uniform(0, 2)
        u, v = rng.uniform(.3, 1.6), rng.uniform(.2, 1.6)
        M1 = (1 + Q1 - u * u) * a * a
        if M1 - Q1 * a * a < 0 and not mut:                                    # below nought inside our sphere before
            continue
        r = go(a, u, v, 1.0, 40)
        n += 1
        if r and Q2 >= 0:
            x = min(r[0], 1 / r[1])
            if x > 0:
                worst = min(worst, a * a * (1 - x * x))
    best = go(2 / math.sqrt(3), 1.0, .5, 1.0)
    ok = worst > .985 and abs(best[0] - .5) < 3e-3 and abs(best[1] - 2) < 1e-2
    return ok, "width^2 (1 - x^2) is at least %.3f over 4,000 coins; 1.155 wide: colours %.2f to %.2f" % (
        worst, best[0], best[1])


# ---- waves ----------------------------------------------------------------------------------------------------------
def leg(f, w, L, p, r0, r1, h):
    """the reflected part p of a wave, carried against the way it goes, from r0 to r1 (steps in light's own length)"""
    X = quad(lambda r: 1 / f(r), min(r0, r1), max(r0, r1), limit=400)[0]
    n = int(X / h) + 1
    h, d, r = X / n, X / n * (1 if r1 > r0 else -1), r0
    g = lambda r, p: 1j * f(r) * L / r**2 / (2 * w) * (1 + p)**2 - 2j * w * p
    for _ in range(n):
        s1 = f(r)
        s2 = f(r + d / 2 * s1)
        m = r + d / 2 * s2
        s3 = f(m)
        s4 = f(r + d * s3)
        p1 = g(r, p)
        p2 = g(m, p - h / 2 * p1)
        p3 = g(m, p - h / 2 * p2)
        r = r + d / 6 * (s1 + 2 * s2 + 2 * s3 + s4)
        p = p - h / 6 * (p1 + 2 * p2 + 2 * p3 + g(r, p - h * p3))
    return p


def over(a, u, v, Q, w, l, R=30.0, h=.05):
    """share of light (colour w here, wave l) that gets from our sky to theirs"""
    w, L = np.asarray(w, float), np.asarray(l * (l + 1.0))
    F = [lambda r, m=(1 + Q - q * q) * a * a: 1 - m / r**2 + Q * a**4 / r**4 for q in (u, v)]
    w2 = w * v / u
    z = np.sqrt(np.maximum(1 - F[1](R) * L / R**2 / w2**2, 0)) + 0j
    p = leg(F[1], w2, L, (1 - z) / (1 + z), R, a, h)
    p = leg(F[0], w, L, p, a, R, h)
    k, z = np.sqrt(np.maximum(1 - F[0](R) * L / R**2 / w**2, 1e-9)), (1 - p) / (1 + p)
    g = 1 - abs((k - z) / (k + z))**2
    return np.where((w2**2 * R * R > 1.3 * L) & (w**2 * R * R > 1.3 * L), g, 0)


def home(a, u, Q, W=1.0, w=1.03, v=None, n=8):
    """of all light sent, the share that comes home while W goes over (what comes home is sent again)"""
    v = math.sqrt(u * u - W / a**2) if v is None else v                        # like coin: turned over at the end
    s, t = u + v, 0
    for i in range(n):
        y = math.sqrt(u * u - (i + .5) / n * W / a**2)
        t += 1 / float(over(a, y, s - y, Q, w, 1))
    return 1 - n / t


def bowl(q1, q2, Q, eta, a=1.0, n=3):
    """a^2 V'' for a holder on an n-sphere (3: small end, 2: large end); density -n s/r, push' = eta density'"""
    p = n - 1
    M = [(1 + Q - q * q) * a**p for q in (q1, q2)]
    f = [lambda r, m=m: 1 - m / r**p + Q * a**(2 * p) / r**(2 * p) for m in M]
    df = [p * m / a**(p + 1) - 2 * p * Q / a for m in M]
    S0 = -n * (q1 + q2) / a
    K = df[0] / (2 * q1) + df[1] / (2 * q2) + S0 / n                           # density + push at rest
    S = lambda r: S0 + K / (1 + eta) * ((a / r)**(n * (1 + eta)) - 1)

    def V(r):
        s = -r * S(r) / n
        return f[0](r) - ((s + (f[0](r) - f[1](r)) / s) / 2)**2
    h = 2e-3 * a
    y = [V(a + i * h) for i in (-2, -1, 0, 1, 2)]
    return (-y[0] + 16 * y[1] - 30 * y[2] + 16 * y[3] - y[4]) / 12 / (h / a)**2, (K - S0) / S0


STIFF = (0, .25, .5, .75, 1)


def k2(mut):
    turns, u2, a, out = 4, .4, 1.0, []
    u = math.sqrt(u2)
    v = math.sqrt(u2 - 1 / turns)
    M = (2 - u2, 2 - v * v)
    lo, hi, low = 9, 0, 9
    for i in range(turns):
        r = go(a, u, v, 1 / turns)
        if r is None:                                                          # our gate shuts before the turn is over
            return False, "nothing comes back, and our gate shuts in turn %d" % (i + 1)
        lo, hi = min(lo, r[0]), max(hi, r[1])
        for y in np.linspace(r[2], u, 9):
            low = min(low, min(bowl(y, u + v - y, 1.0, e)[0] for e in STIFF))
        if i < turns - 1 and not mut:
            b = go(a, r[3], r[2], 1 / turns)                                   # as much plain light comes back
            u, v = b[3], b[2]
        else:
            u, v = r[2], r[3]
    back = home(a, math.sqrt(u2), 1.0, 1 / turns)
    out = [home(1.0, math.sqrt(.53), 1.0, 1 / 3)]
    ok = lo > .5 and hi < 2 and low > 0 and back < .03 and 1 - u2 > 0
    own = 2 * (math.sqrt(u2) + math.sqrt(u2 - 1 / turns))
    return ok, "own size, Q = 1, four turns: colours %.2f to %.2f, inside ours +%.2f E before, weights %.2f; %.2f E, "\
        "bowl at least %.1f for stiffness 0 to 1, holder -%.1f E, home %.0f in 100 (three turns %.0f)" % (
            lo, hi, 1 - u2, *M, low, own, 100 * back, 100 * out[0])


def soft(a, b, s, w=1.03, R=30.0, n=1500):
    """732's stand-in: r^2 = x^2 + a^2, the weight goes smoothly from s (ours, x < 0) to 1 - s; colours stay"""
    F = lambda x: 1 - (s + (1 - 2 * s) * .5 * (1 + x / math.sqrt(x * x + b * b))) / (x * x + a * a)
    G = lambda x: 1 / F(x)
    d = (quad(G, -R, 0, limit=400)[0] + quad(G, 0, R, limit=400)[0]) / n
    V = lambda x: 2 * F(x) / (x * x + a * a)
    g = lambda x, p: 1j * V(x) / (2 * w) * (1 + p)**2 - 2j * w * p
    z = math.sqrt(1 - V(R) / w**2)
    x, p = R, (1 - z) / (1 + z)
    for _ in range(n):
        s1 = F(x)
        m = x - d / 2 * F(x - d / 2 * s1)
        s3 = F(m)
        p1 = g(x, p)
        p2 = g(m, p - d / 2 * p1)
        p3 = g(m, p - d / 2 * p2)
        x -= d / 6 * (s1 + 2 * F(x - d / 2 * s1) + 2 * s3 + F(x - d * s3))
        p = p - d / 6 * (p1 + 2 * p2 + 2 * p3 + g(x, p - d * p3))
    z = (1 - p) / (1 + p)
    return min(F(y) for y in np.linspace(-3, 3, 601)), 1 - abs((1 - z) / (1 + z))**2


def k3(mut):
    r = [soft(1.0, .7, s) for s in (0, .5)] if not mut else [soft(1.0, .02, 0), (1, 0)]
    ok = r[0][0] > .3 and r[0][1] > .5 and r[1][1] > .5
    return ok, "own size, soft holder: least f %.2f at the start; %.0f and %.0f in 100 get over at the start and half "\
        "way; the colour never changes" % (r[0][0], 100 * r[0][1], 100 * r[1][1])


def k4(mut):
    rng, bad, n = np.random.default_rng(4), 0, 0
    for _ in range(400):
        x, a, e = rng.uniform(.2, .9), rng.uniform(.8, 2), rng.uniform(0, 1)
        u = 1 / (a * math.sqrt(1 - x * x))
        rule = (1 + (3 if not mut else 2) * e) * (1 + x) / (1 - x) - 8 * a * a
        if abs(rule) < .15:
            continue
        way = min(bowl(y, u * (1 + x) - y, 1.0, e, a)[0] for y in np.linspace(u * x, u, 9))
        bad += (way > 0) != (rule < 0)
        n += 1
    none = max(bowl(p / 10, q / 10, 0.0, e)[0] for p in range(2, 22, 2) for q in range(2, 22, 2) for e in STIFF)
    w = math.sqrt(1.5)
    return bad == 0 and none < 0, "the rule and the bowl agree on %d coins; no lines: best bowl %.1f; every stiffness "\
        "at x = 1/2 from %.4f wide on (at 1.22 it misses: 12 against %.2f)" % (n, none, w, 8 * 1.22**2)


def k5(mut):
    rng = np.random.default_rng(5)
    r = [bowl(*rng.uniform(.1, 1.8, 2), 1.0 if not mut else .97, .3, rng.uniform(.8, 2))[1] for _ in range(300)]
    return max(abs(x + 1 / 3) for x in r) < 1e-9, "push over density %.4f to %.4f on 300 coins" % (min(r), max(r))


def k6(mut):
    n = 2 if not mut else 3
    p = n - 1

    def need(e, x=.5):
        def good(a):
            u = math.sqrt(1 / (a**p * (1 - x * x)))
            return u <= 1 + 1e-9 and min(bowl(y, u * (1 + x) - y, 1.0, e, a, n)[0] for y in np.linspace(u * x, u, 7)) > 0
        lo, hi = 1.0, 4.0
        for _ in range(22):
            m = (lo + hi) / 2
            lo, hi = (lo, m) if good(m) else (m, hi)
        return hi
    w = [need(e) for e in (0, .3, 1)]
    return abs(w[0] - 4 / 3) < 2e-3 and w[2] > 1.4, "large end, x = 1/2, lines Q = 1: %.2f, %.2f, %.2f times the "\
        "README's size for stiffness 0, 0.3, 1" % tuple(w)


def k7(mut):
    h, r = 2**-.5, []
    for a in (2 / math.sqrt(3), math.sqrt(2)):
        r.append(home(a, 1.0, 0.0))
    for a, x in ((2 / math.sqrt(3), .5), (math.sqrt(1.5), .5), (math.sqrt(2), h), (1, .5), (1, h)):
        r.append(home(a, 1 / (a * math.sqrt(1 - x * x)), 1.0 if not mut else .3))
    a, Q = .987, 1.107
    q = [math.sqrt(1 + Q - m / a**2) for m in (.694, 1.708)]
    r.append(home(a, q[0], Q, v=q[1]))
    want = (.36, .07, .14, .06, .03, .5, .5, .52)
    return all(abs(x - y) < .021 for x, y in zip(r, want)), "home in 100: no lines 1.155, 1.41: %.0f, %.0f; Q = 1 at "\
        "1.155, 1.22, 1.41: %.0f, %.0f, %.0f; own size %.0f, %.0f; the board's %.0f" % tuple(100 * x for x in r)


def k8(mut):
    rng, face, shut = np.random.default_rng(8), 0, 0
    top = lambda M, c: M / 2 + math.sqrt(M * M / 4 - c) if M * M >= 4 * c else 0.0     # the outer face, r^2
    for _ in range(20000):
        a, Q = rng.uniform(.5, 3), rng.uniform(1 if not mut else .6, 2)
        M = rng.uniform(0, 1 + Q) * a * a                                      # the gate is open
        face += 0 < top(M, Q * a**4) <= a * a
        shut += top(M, Q * a**4) > a * a
    c = 1.1 * .99**4
    more = 2 * math.sqrt(c) - 1.69
    away = top(1.69, 0.0)**.5, top(1.69 - c / .99**2, 0.0)**.5                 # lines gone; and their energy with them
    a, Q = 2.3, .56                                                            # ordinary matter on both sides
    u = 1 / (a * math.sqrt(.75))                                               # colours 1/2 to 2
    M1 = (1 + Q - u * u) * a * a
    stands = min(bowl(y, 1.5 * u - y, Q, e, a)[0] for y in np.linspace(u / 2, u, 9) for e in STIFF)
    black = top(M1 + 1, Q * a**4)**.5
    ok = face == 0 and more > .3 and black > 1 and stands > 0 and u < 1 and top(M1, Q * a**4) == 0
    return ok, "Q >= 1: no later face in 20,000; %.2f E more shuts claim C's side; lines gathered: a face %.2f or %.2f "\
        "wide; Q = 0.56 at 2.3, steady: once let go ours has a face %.2f wide with the lines still through, theirs none"\
        % (more, *away, black)


# ---- N bits as light ------------------------------------------------------------------------------------------------
WS, LS = np.concatenate([np.linspace(.15, 2.1, 14), np.linspace(2.4, 5.4, 7)]), np.arange(1, 13)
XS = np.linspace(.02, 6, 1200)
WAYS = {"1.41": (math.sqrt(2), 0.0, 1.0, math.sqrt(.5)),
        "0.99": (.99, 1.1, math.sqrt(2.1 - .69 / .99**2), math.sqrt(2.1 - 1.71 / .99**2))}


def grids(name):
    a, Q, u, v = WAYS[name]
    w, l = np.meshgrid(WS, LS)
    return [over(a, y, u + v - y, Q, w, l, h=.02) for y in (math.sqrt(u * u - s / a**2) for s in (0, .5, 1))]


def heat(name, W, again=None):
    """clocks for N bits as heat of one temperature; again = g0: every wave of which g0 gets over is filled till what
    gets over is heat, what comes home being sent again"""
    def flow(g, T):
        n = 1 / np.expm1(XS / T)
        s, P, S, K = (1 + n) * np.log1p(n) - n * np.log(n), 0, 0, 0
        for i, l in enumerate(LS):
            t = np.interp(XS, WS, g[i], left=0)
            t = 2 * (2 * l + 1) * (t if again is None else 1.0 * (t >= again))
            P, S, K = P + t * XS * n, S + t * s, K + t * n
        return np.array([np.trapezoid(y, XS) / (2 * math.pi) for y in (P, S, K)])
    gs = memo(name, lambda: grids(name))
    mean = lambda T: sum(k * flow(g, T) for k, g in zip((1 / 6, 4 / 6, 1 / 6), gs))
    T = brentq(lambda T: (lambda r: r[0] / r[1] - W * E / (N * LN2))(mean(T)), .05, 1.4)
    r = mean(T)
    return N * LN2 / r[1], r[1] / LN2 / r[2], r[2]


def weight(name, T):
    return brentq(lambda W: math.log(heat(name, W)[0] / T), .7, 3.5)


def k9(mut):
    k = 1 if not mut else 1.5
    t = {n: heat(n, k)[0] for n in WAYS}
    again = [heat("1.41", 1, g)[0] for g in (.5, .1, .02)]
    w = [weight("1.41", T) for T in (9.3e28, 2.2e28)] + [weight("0.99", T) for T in (9.3e28, 2.2e28)]
    law = t["1.41"] / heat("1.41", 3)[0]
    short = 3 * (heat("1.41", 3)[0] / 3.7e25)**(1 / 3)
    ok = abs(t["1.41"] / 7.8e28 - 1) < .04 and abs(t["0.99"] / 1.64e29 - 1) < .04 and again[1] < .7 * t["1.41"]
    return ok, "W = E: %.2g and %.3g clocks (1.41; 0.99), three times the weight 1/%.0f; light sent again, waves with "\
        "1/2, 1/10, 1/50 over: %.1g, %.1g, %.1g; writes 9.3e28, 2.2e28 ask %.2f, %.2f E at 1.41 and %.2f, %.2f at "\
        "0.99; 3.7e25 %.0f E" % (t["1.41"], t["0.99"], law, *again, *w, short)


# ---- the least gate -------------------------------------------------------------------------------------------------
def bears(q, push, tries=70):
    """most light each way, in E a clock over q^3, that a cold side (a = 1) bears; push: the holder is at rest under the
    light's own push (the clocks' slope nought at the throat), and not only Q = 1"""
    best = 0
    for lam in np.linspace(.05, 2.2, tries):
        P = lam * q**3
        Q = 1 - q * q + P / q**2 if push else 1.0
        g = lambda r, z: 1 - z / r**2 + Q / r**4

        def rhs(r, z):
            m = 2 * P / (g(r, z[0]) * math.exp(2 * z[1]))
            return [m, m / (r * r * g(r, z[0]))]
        ev = lambda r, z: g(r, z[0]) - 1e-4 * q * q
        ev.terminal = True
        s = solve_ivp(rhs, (1, 60), [1 + Q - q * q, 0], rtol=1e-8, atol=1e-13, events=ev, method="LSODA")
        if s.status == 0:
            best = max(best, lam * math.exp(-2 * s.y[1, -1]))
    return best


def k10(mut):
    exact = 16 / (27 * math.pi)                                                # own gate g + pi P/(4 g^2), least at 2q/3
    a, b = bears(.01, False), bears(.01, not mut)
    q = [(1e-29 / k)**(1 / 3) for k in (a, b)]
    return abs(a - .277) < .004 and abs(b - exact) < .003, "a cold side bears %.3f q^3, and %.3f with the light's push "\
        "counted (16/27 pi = %.4f); W = E in 1e29: gate %.1e or %.1e; a holder kept at Q = 1 would need a push %.0e "\
        "times its density" % (a, b, exact, *q, .92 / (3 * q[0]))


def cold_hill(w, L):
    """share that one cold hill, f = (1 - 1/r^2)^2, turns back"""
    f = lambda r: (1 - 1 / r**2)**2
    z = np.sqrt(np.maximum(1 - f(30.) * L / 900 / w**2, 0)) + 0j
    p = leg(f, w, L, (1 - z) / (1 + z), 30.0, 1.015, .03)
    return np.where(w * w * 900 > 1.3 * L, abs(p)**2, 1.0)


def k11(mut):
    w, l = np.meshgrid(WS, LS)
    R = memo("hill", lambda: cold_hill(w, l * (l + 1.0)))
    one = float(cold_hill(np.array([1.03]), 2.0)[0])
    n, num, den = 1 / np.expm1(XS / .3), 0, 0
    for i, m in enumerate(LS):
        r = np.interp(XS, WS, R[i])
        num, den = num + (2 * m + 1) * (1 - r) * r * n, den + (2 * m + 1) * (1 - r) * n
    back = np.trapezoid(num, XS) / np.trapezoid(den, XS)
    q = (1e-29 * 27 * math.pi / 16)**(1 / 3)
    cross = 2 * math.pi / 4 / (2 * q / 3)                                      # both sides, at the far gate 2q/3
    met = 2 * cross * 2 * (N / 6.2) / 1e29                                     # closing at twice light's speed, turns
    hit = [met * 4e-35 / (4 * math.pi * rh**2) for rh in (8.5e-18, 2.1e-16)]
    if mut:
        hit = [h * 1e-12 for h in hit]
    # a turn n crossings long, gates between x and 1: what it weighs has to come out of the gates
    f = min((((1 + n_) / n_)**(1 / 3) * (1 + 1 / x) / 2, x, n_) for x in np.linspace(.4, .85, 46)
            for n_ in [3.38 * (1 / x**2 - 1) / (1.25 * (1 + x))] if n_ > 1)
    # one burst each way for every two crossings, each much shorter than a crossing: w = 2 cross W/T, gates x to 1
    x = .6
    g = 2 / (1 + x) * np.array([1, x])                                         # the two gates over their mean
    burst = math.pi / 2 * float((1 / g).sum()) / float(g[0]**2 - g[1]**2)      # mean gate cubed over W/(aT)
    ok = 2 < burst < 5 and back > .1 and 2e-4 < one < 2e-3 and min(hit) * one > 10 and 1.2 < f[0] < 1.8
    return ok, "their hill turns back %.0f in 100 of heat light, %.0e at 1.03; each README quantum is hit %.0e (small) "\
        "and %.0e (large) times that share; long turns: gates %.1f times the least; short bursts: mean "\
        "gate^3 = %.1f W/(aT), steady streams %.1f" % (100 * back, one, *hit, f[0], burst, 27 * math.pi / 16)


# ---- words ----------------------------------------------------------------------------------------------------------
QUOTES = ["if the math/physics demand it, and it doesn't break the theorem", "only the size that is needed",
          "any magnetism in the corridor is an active part of the corridor and not something crossing/traversing it",
          "widen the corridor to the necessary size, no more and no less", "one energy read from two sides",
          "if anything falls in it is still only every part of the one README", "contained within the corridor",
          "above-the-floor members are ruled out", "its throat holds exactly the README",
          "I would imagine that any magnetism", "There is only one exact energy needed for any given README"]


def k12(mut):
    flat = lambda s: re.sub(r"\s+", " ", s)
    m = flat(open(os.path.join(D68, "M-RULINGS-2026-10-03.md")).read())
    miss = [q for q in QUOTES + (["two sides of one coin where"] if mut else []) if q not in m]
    spec = importlib.util.spec_from_file_location("wt", os.path.join(D68, "warptheorem.py"))
    w = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(w)
    rows = {r["row"]: r for r in csv.DictReader(open(os.path.join(D68, "THEOREM-760.tsv")), delimiter="\t",
                                                quoting=csv.QUOTE_NONE)}
    lean = [k for k, r in rows.items() if r["verdict"] == "stands" and
            any(rows[b]["verdict"] == "fails" for b in w.RESTS_ON_NOW.get(k, "").split() if b in rows)]
    cond = [k for k, r in rows.items() if r["with_lines_through"].startswith("fails") and r["verdict"] == "needs a word"
            and "no face at all" in r["with_lines_through"] and k[:3] != "E1u"]
    head = flat(w.__doc__)
    says = all(s in head for s in ("the corridor is the brane hole whose horizon holds N bits",
                                   "white hole of our hole's",
                                   "its face open only for the README's release whole at the write's end"))
    quote = "two sides of the same coin" in m and "two sides of one coin" not in m
    n = sum(r["verdict"] in ("fails", "not shown") for r in rows.values())
    # As handed in: E1xs and E1x stood on rows that fail, nine laws of a hole were called false, n was 33.  The table
    # was repaired on 2026-12-27, so this now checks that the repair is in: none, none and 32.
    return not miss and lean == [] and cond == [] and says and quote and n == 32, "quotes all found; after the "\
        "repair no row stands on one that fails (%d), no law of a hole is called false for want of a hole (%d), %d "\
        "rows false or not shown; the statement and (G) name the hole and the white face" % (len(lean), len(cond), n)


CHECKS = [("K%d" % i, g) for i, g in enumerate((k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11, k12), 1)]


def main():
    good, caught = True, 0
    for n, g in CHECKS:
        ok, note = g(False)
        good &= bool(ok)
        print("%-4s %-4s %s" % ("ok" if ok else "FAIL", n, note))
        if "--selftest" in sys.argv:
            bad = not g(True)[0]
            caught += bad
            if not bad:
                print("     mutant of %s NOT caught" % n)
    if "--selftest" in sys.argv:
        print("checks %s; mutants caught %d of %d" % ("all pass" if good else "FAIL", caught, len(CHECKS)))
        good &= caught == len(CHECKS)
    return 0 if good else 1


if __name__ == "__main__":
    sys.exit(main())
