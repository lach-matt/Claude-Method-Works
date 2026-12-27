#!/usr/bin/env python3
"""open_info_761.py -- item 761, lot "info": the hole's information, and what the coin of 758 and 760 needs of it.

Amounts only: bits, energy, width, time.  Nothing here finds, sorts or reads a share, and nothing crosses by coupling.
Units: lengths in r_h (a hole of the README's energy E), h-bar = c = 1, weights in E, five dimensions, round, thin
holder of radius a that light passes without touching.  Side i: f_i = 1 - M_i/r^2 + c/r^4, gate q_i = sqrt(f_i(a)),
Q = c/a^4.  The README: N = 2.5e28 bits; E = 1.5 N ln2/(2 pi) h-bar c/r_h.  A clock is r_h/c.
COMPUTED  I1 room by area; I2 what a coin with no face glows; I3 the least time for N bits as light (thirteen lowest
  waves, transmissions solved); I4 light on light, with hadrons; I5 the least gate when light goes both ways (full
  back-reaction of two steady streams); I6 steadiness near the cold end; I7 lines and a later face; I8 the ringing of a
  five-dimensional hole and how far feeding holds it off its shape; I9 Page's sum; I10 the drafted words against the
  old ones; I11 the two weights added; I12 a long inside mapped onto few states (exact states); I13 Page's date.
READ  the record's figures: smallest length r_h/1.5e9, the writes, 23.2 and 0.94 GeV a unit of colour
  (OUR-MOUTH-743, CHECK-758); the rows' words (LEMMAS_NOW, 2026-12-27).
  the measured light-to-hadrons rate, 362 to 464 nb from 10 to 110 GeV (hep-ex/9906039, table 3).
RECALLED  its fit 211 s^0.0808 + 215 s^-0.4525 nb; the ringing law of a round hole in five dimensions.
ASSUMED  the board's thin holder; light as plain heat of one temperature; lines that light passes.
Run: python3 open_info_761.py | --selftest | --mutants      (numpy, scipy; one process; some 10 s)"""
import math
import os
import sys
for _k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(_k, "1")
import numpy as np  # noqa: E402
from scipy.integrate import quad, solve_ivp  # noqa: E402
from scipy.linalg import eig  # noqa: E402
from scipy.optimize import brentq  # noqa: E402

N = 2.5e28
LN2 = math.log(2)
E = 1.5 * N * LN2 / (2 * math.pi)
L5 = 1 / 1.5e9
MUT, OUT, MEMO = None, {}, {}


def near(x, y, tol):
    return abs(x / y - 1) < tol


# ---- I1, I2 -------------------------------------------------------------------------------------------------------
def i1():
    """a throat a times as wide has room for a^3 N by its area; what is in it at one time is 10^20 times less"""
    p = 3 if MUT != "i1" else 2
    room = {a: a**p for a in (0.99, 1.0, math.sqrt(2), 2.0)}
    need = [x**(1 / p) for x in (2.9, 5.0)]                                    # 734: least room with nothing shared
    transit = N / 7.8e28 * 2 * (3 + 1.5)                                       # both sides out to three radii, W = E
    OUT["room in N by width"] = {round(k, 3): round(v, 3) for k, v in room.items()}
    OUT["width for 2.9 and 5 N"], OUT["bits in the coin at one time"] = need, transit
    return near(room[0.99], .9703, 1e-3) and near(room[math.sqrt(2)], 2.8284, 1e-3) and near(need[0], 1.426, 1e-2) \
        and transit < 1e-20 * N, "a = 0.99, 1.41: %.2f, %.2f N; in it at one time some %.0f bits" % (
            room[.99], room[math.sqrt(2)], transit)


def i2():
    """no face, no glow: clocks whose ratio changes by a factor 2 over the write give off next to nothing (1e4 kinds)"""
    T = 7.8e28 if MUT != "i2" else 1.0
    k = LN2 / T                                                                # how fast the ratio of clocks changes
    kinds = 100 * 100
    out = kinds * (k * k * T + 2 * 2 * k) / (48 * math.pi)
    OUT["glow of a coin with no face, whole write, of E"] = out / E
    return out / E < 1e-50, "%.0e of E in a whole write" % (out / E)


# ---- I3: transmissions and pace -----------------------------------------------------------------------------------
LS = np.arange(1, 14)[:, None]
WS = np.concatenate([np.linspace(.12, 2., 15), np.linspace(2.3, 6, 9)])[None, :]


def through(a, M1, M2, c, R=45.0, n=2600):
    """share of each wave (l, w on our clock) that gets from our far sky to theirs; light, with V = f l(l+1)/r^2"""
    f = lambda r, M: 1 - M / r**2 + c / r**4
    q1, q2 = math.sqrt(f(a, M1)), math.sqrt(f(a, M2))
    L = LS * (LS + 1.0)
    w1, w2 = WS * np.ones_like(L), WS * q2 / q1 * np.ones_like(L)

    def march(y, r0, r1, M, w):
        g = lambda r, y: (y[1] / f(r, M), (f(r, M) * L / r**2 - w * w) * y[0] / f(r, M))
        rs = np.linspace(r0, r1, n)
        h = rs[1] - rs[0]
        for r in rs[:-1]:
            k1 = g(r, y)
            k2 = g(r + h / 2, (y[0] + h / 2 * k1[0], y[1] + h / 2 * k1[1]))
            k3 = g(r + h / 2, (y[0] + h / 2 * k2[0], y[1] + h / 2 * k2[1]))
            k4 = g(r + h, (y[0] + h * k3[0], y[1] + h * k3[1]))
            y = tuple(y[i] + h / 6 * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i]) for i in (0, 1))
        return y
    k = np.sqrt(np.maximum(w2**2 - L / R**2, 1e-4))
    y = march((1 / np.sqrt(k) + 0j, 1j * np.sqrt(k)), R, a, M2, w2)
    y = march((y[0], -y[1] * q1 / q2), a, R, M1, w1)
    k = np.sqrt(np.maximum(w1**2 - L / R**2, 1e-4))
    A = (y[0] * np.sqrt(k) + 1j * y[1] / np.sqrt(k)) / 2
    G = (q1 / q2) / np.abs(A)**2
    return np.where(w1**2 * R**2 > 1.5 * L, np.where(w2**2 * R**2 > 1.5 * L, np.minimum(G, 1), 0), 0)


def flows(G, th):
    x = np.linspace(.02, 6, 900)
    g = sum(2 * (2 * l + 1) * np.interp(x, WS[0], G[l - 1], left=0) for l in LS[:, 0])
    n = 1 / np.expm1(x / th)
    s = (1 + n) * np.log1p(n) - n * np.log(n + 1e-300)
    return [np.trapezoid(g * y, x) / (2 * math.pi) for y in (x * n, s, n)]      # power, entropy, quanta a clock


def theirs(s, a2):
    q = 1 + math.sqrt(1 - 1 / a2) - math.sqrt(1 - s / a2)
    return a2 * (1 - q * q)


COINS = {"1.41": (math.sqrt(2), 0.0, [(s, theirs(s, 2.0)) for s in (0, .5, 1)]),
         "0.99, lines": (.99, 1.1 * .99**4, [(.69, 1.71), (1.19, 1.24), (1.69, .72)])}


def pace(name, WE):
    a, c, st = COINS[name]
    if name not in MEMO:
        MEMO[name] = [through(a, m1, m2, c) for m1, m2 in st]
    mean = lambda z: (z[0] + 4 * z[1] + z[2]) / 6
    tot = lambda th: [mean(z) for z in zip(*[flows(G, th) for G in MEMO[name]])]
    want = WE * E / (N * LN2) * (1 if MUT != "i3" else 2)
    th = brentq(lambda t: (lambda r: r[0] / r[1] - want)(tot(t)), .06, 1.3)
    P, S, K = tot(th)
    return dict(heat=th, clocks=N * LN2 / S, bits=S / LN2 / K, rate=K, colour=P / K)


def i3():
    """with just E of light N bits take 8e28 clocks at 1.41 and 1.6e29 at 0.99 with lines; and as 1/W^3"""
    r = {(n, w): pace(n, w) for n in COINS for w in (1, 3)}
    OUT["pace"] = {k: {x: float("%.3g" % y) for x, y in v.items()} for k, v in r.items()}
    A, B = r["1.41", 1]["clocks"], r["0.99, lines", 1]["clocks"]
    law = r["1.41", 1]["clocks"] / r["1.41", 3]["clocks"]
    big = 3 * (r["1.41", 3]["clocks"] / 3.7e25)**(1 / 3)
    OUT["weight of light for the shortest write, E"] = big
    return near(A, 7.8e28, .05) and near(B, 1.57e29, .06) and 20 < law < 35 and near(big, 12.2, .05), \
        "%.2g and %.2g clocks at W = E; three times the weight, 1/%.0f of the time; 3.7e25 clocks ask %.0f E" % (
            A, B, law, big)


# ---- I4: light on light -------------------------------------------------------------------------------------------
def pairs(s, m):
    if s <= 4 * m * m:
        return 0.0
    b, al = math.sqrt(1 - 4 * m * m / s), 1 / 137.036
    lg = 2 * math.log((1 + b) * math.sqrt(s) / (2 * m))
    return math.pi * al**2 / 2 / m**2 * (1 - b * b) * ((3 - b**4) * lg - 2 * b * (2 - b * b)) * .3893794e6


def hadrons(s):
    return (211 * s**.0808 + 215 * s**-.4525 if s > 1 else 300. * (s > .08)) * (1 if MUT != "i4" else 0)


def spoilt(unit, rate, col, a, M1, M2, c=0.0):
    """share of README quanta hit if as much light runs the other way; pairs and hadrons (nb); quanta met near by"""
    A = (.1973270 / unit * 1e-15)**2 / 1e-37
    f = lambda r, M: 1 - M / r**2 + c / r**4
    tot = lambda s: [sum(pairs(s, m) for m in (.000511, .10566, 1.777)), hadrons(s)]
    hit = lambda r, M, i: 2 * rate / (4 * math.pi * r * r * f(r, M)) * tot(4 * (col * unit)**2 / f(r, M))[i] / A
    return [sum(quad(hit, a, 200, args=(M, i), limit=200)[0] for M in (M1, M2)) for i in (0, 1)]


def i4():
    """hadrons are 100 times what CHECK-758 counted at the small mouth; light both ways at once spoils 1 to 30 in 100"""
    r1, r3 = pace("1.41", 1), pace("1.41", 3)
    m = theirs(.5, 2.0)
    small = [spoilt(23.2, r["rate"], r["colour"], math.sqrt(2), .5, m) for r in (r1, r3)]
    large = [spoilt(.94, r["rate"], r["colour"], math.sqrt(2), .5, m) for r in (r1, r3)]
    Nq = N / 4.9
    short = spoilt(.94, Nq / 3.7e25, 12.2 * E / Nq, math.sqrt(2), .5, m)
    OUT["share hit, as much light coming back: small at E, 3 E; large at E, 3 E, 12 E (pairs, hadrons)"] = \
        [["%.1e" % v for v in x] for x in small + large + [short]]
    s0 = sum(small[0])
    fit = near(hadrons(45.**2), 414, .1) and near(hadrons(15.**2), 362, .1)    # measured, 35-55 and 10-20 GeV
    sizes = .004 < s0 < .012 and .2 < sum(small[1]) < .5 and .01 < sum(short) < .06
    return fit and small[0][1] > 50 * small[0][0] and sizes, \
        "small mouth %.3f at W = E, %.2f at 3 E; large mouth %.0e at E, %.2f in the shortest write" % (
            s0, sum(small[1]), sum(large[0]), sum(short))


# ---- I5, I6: light both ways, and small gates ---------------------------------------------------------------------
def strip(a, q, Q, L):
    """one side from the throat out, two steady streams of power L (far clock, in E a clock), their weight counted"""
    c, M0 = Q * a**4, (1 + Q - q * q) * a * a

    def rhs(r, y):
        f = 1 - y[0] / r**2 + c / r**4
        m = 2 * L / (f * math.exp(2 * y[1])) * (1 if MUT != "i5" else 0)
        return [m, m / (r * r * f), math.exp(-y[1]) / f]
    ev = lambda r, y: 1 - y[0] / r**2 + c / r**4 - 1e-3 * q * q
    ev.terminal = True
    s = solve_ivp(rhs, (a, 60 * a), [M0, 0, 0], rtol=1e-8, atol=1e-14, events=ev, method="LSODA")
    return s.status == 0, L * math.exp(-2 * s.y[1, -1]), s.y[2, -1]


def most(a, q, Q=1.0):
    return max([o[1] for o in (strip(a, q, Q, g) for g in np.geomspace(.02, 20, 50) * q**3) if o[0]])


def i5():
    """a cold gate takes 0.79 a/q clocks to cross on each side, and bears 0.28 a q^3 of E a clock"""
    k = {q: most(1.0, q) / q**3 for q in (.03, .01, .003)}
    t = strip(1.0, .003, 1.0, 0.0)[2] * .003
    phi = {n: W / T for n, W, T in (("W = E, 7.8e28 clocks", 1, 7.8e28), ("12 E, 3.7e25 clocks", 12.2, 3.7e25))}
    gate = {n: (p / .278)**(1 / 3) for n, p in phi.items()}
    say = lambda g: ("%.1e" % g, "%.1e" % (4 * g))
    OUT["least gate, and the holder's own energy 4 q E, at a = 1"] = {n: say(g) for n, g in gate.items()}
    more = {W: (W**4 / 1.1e29 / .278)**(1 / 3) for W in (1, 10, 100, 1000)}    # two-way light of W E: T = 1.1e29/W^3
    OUT["two-way light of W E, in turns: clocks, least gate, holder"] = {W: ("%.0e" % (1.1e29 / W**3),) + say(g)
                                                                         for W, g in more.items()}
    OUT["smallest length over r_h"] = L5
    one = math.sqrt(1 / 4e27)                                                  # the root of one quantum's weight
    OUT["quanta over at one time at a gate of 1.5e-14"] = .051 * 2 * .785 / one
    return all(near(v, .278, .03) for v in k.values()) and near(t, .785 + .003 * 60, .05) and \
        min(gate.values()) > 1e4 * one, "%.3f, %.3f, %.3f a q^3; gates of at least %.1e and %.1e, not %.1e" % (
            *k.values(), *gate.values(), one)


def bowl(q1, q2, Q, eta, b=0.0):
    """second slope of the holder's hill at a = 1 (above nought: it stands), stiffness eta; own code"""
    f = lambda r, m: 1 - m / r**2 + Q / r**4
    m1, m2 = 1 + Q - q1 * q1, 1 + Q - q2 * q2
    s0 = q1 + q2
    s1 = (2 * m1 - 4 * Q) / (2 * q1) + (2 * m2 - 4 * Q) / (2 * q2)
    # s = -r S; S' = -3 (S + P)/r; P' = eta S'.  At r = 1: S = -s0, s1 = -S + 3 (S + P)
    SP = (s1 - s0) / 3
    s2 = 3 * SP - 9 * (1 + eta) * SP                                           # derivative of -S + 3 (S + P)
    h = 1e-3 * min(q1, q2)

    def V(r):
        s = s0 + s1 * (r - 1) + s2 * (r - 1)**2 / 2
        A = (s + (f(r, m1) - f(r, m2)) / s) / 2
        return f(r, m1) - A * A
    return (V(1 + h) - 2 * V(1) + V(1 - h)) / h**2, abs(SP + s0) / s0


def i6():
    """near the cold end, with lines of Q = 1, the holder stands for every stiffness 0 to 1, and its push is modest"""
    Q = 1.0 if MUT != "i6" else 0.0
    rows = {(q, e): bowl(q, q, Q, e)[0] for q in (.3, .1, .03) for e in (0, .33, 1)}
    push = [bowl(.03, .03, x, 1)[1] for x in (Q, .9)]
    OUT["bowl near the cold end, Q = 1"] = {k: round(v, 2) for k, v in rows.items()}
    return min(rows.values()) > 4 and near(push[0], 1 / 3, .01) and push[1] > 30, \
        "least second slope %.1f (above nought: stands); push over density %.2f, and %.0f at Q = 0.9" % (
            min(rows.values()), *push)


# ---- I7: lines and a later face -----------------------------------------------------------------------------------
def i7():
    """with Q >= 1 no weight that leaves the gate open can ever make a face, so our side doesn't close by itself"""
    rng, bad, shut = np.random.default_rng(3), 0, 0
    for _ in range(20000):
        a, Q = rng.uniform(.5, 3), rng.uniform(.0, 2.0)
        c, m = Q * a**4, rng.uniform(0, 1 + Q)
        M = m * a * a
        disc = M * M / 4 - c
        rp = math.sqrt(M / 2 + math.sqrt(disc)) if disc >= 0 else 0.0
        if rp > a:
            continue                                                           # it has a face already
        if Q >= (1 if MUT != "i7" else 0.5):
            bad += disc >= 0
        elif disc >= 0:
            shut += 1
    c = 1.1 * .99**4
    OUT["the coin of claim C: ours after, and what a face would ask"] = (1.69, 2 * math.sqrt(c))
    return bad == 0 and shut > 100 and 1.69 < 2 * math.sqrt(c), \
        "claim C's coin: ours 1.69 E after, a face asks %.2f E" % (2 * math.sqrt(c))


# ---- I8: a hole that grows ----------------------------------------------------------------------------------------
def ring(kind, l, n=48):
    """slowest ringing of an empty five-dimensional hole, r_h = 1: exp(-i w t).  y = 1/r from 0 to 1, Chebyshev points"""
    j = np.arange(n + 1)
    x = np.cos(np.pi * j / n)
    cc = np.r_[2, np.ones(n - 1), 2] * (-1)**j
    X = np.tile(x, (n + 1, 1)).T
    D = np.outer(cc, 1 / cc) / (X - X.T + np.eye(n + 1))
    D = D - np.diag(D.sum(1))
    y, D = (x + 1) / 2, 2 * D
    f = 1 - y**2
    if kind == "scalar":
        m, z = l * (l + 2) - 3, y**2
        H = m + 6 * z
        Qz = 1296 * z**3 + 12 * (52 * m - 12) * z**2 - 36 * (12 - m) * m * z + 16 * m**3 + 60 * m**2
        U = Qz / (16 * H * H)
    else:
        jj = dict(tensor=0, vector=2)[kind]
        U = l * (l + 2) + .75 + (1 - jj * jj) * 9 / 4 * y**2
    # psi = exp(i w r) ((r-1)/(r+1))^(-i w/2) phi(y).  d/dr* = -y^2 f d/dy;  the front factor has d/dr* = i w g,
    g = f - y**2 if MUT != "i8" else f                                         # f (1 - 1/(r^2 - 1)) = f - y^2
    gp = -4 * y if MUT != "i8" else -2 * y
    a2, a1 = np.diag(y**2 * f), np.diag(2 * y * f + y**2 * (-2 * y))
    K0 = a2 @ D @ D + a1 @ D - np.diag(U)                                      # all divided by y^2 f
    K1 = -2j * np.diag(g) @ D - 1j * np.diag(gp)
    K2 = np.diag((1 - g * g) / np.where(y * y * f < 1e-14, 1, y * y * f))
    lim = lambda yy: (1 - (1 - 2 * yy * yy)**2) / (yy * yy * (1 - yy * yy))    # 4 (1 - y^2)/(1 - y^2) = 4
    K2 = np.diag(np.full(n + 1, 4.0)) if MUT != "i8" else K2
    assert abs(lim(.3) - 4) < 1e-9
    Z, I = np.zeros((n + 1, n + 1)), np.eye(n + 1)
    ev = eig(np.block([[K0, K1], [Z, I]]), np.block([[Z, -K2], [I, Z]]), right=False)
    ev = ev[np.isfinite(ev)]
    ev = ev[(ev.imag < -.05) & (ev.real > .3) & (abs(ev) < 6)]
    return ev[np.argmax(ev.imag)] if len(ev) else 0j


def i8():
    """a hole fed at 2.7 times its glow settles: ringing dies in 4 clocks; the feed holds it 1e-27 off its shape"""
    w = {k: ring(k, 2) for k in ("tensor", "vector", "scalar")}
    known = dict(tensor=1.5106 - .3575j, vector=1.1340 - .3275j, scalar=.9477 - .2561j)   # recalled
    slow = min(-v.imag for v in w.values())
    life = 9.6e27
    drift = 1.7 / (2 * life) / slow                                            # growth a clock over the damping
    grain = math.sqrt(4e27 / 1.6e28 / (2 * slow)) / 4e27                       # quanta coming in at random
    OUT["ringing, l = 2"] = {k: complex(np.round(v, 4)) for k, v in w.items()}
    OUT["off its shape: drift, grains"] = (drift, grain)
    return all(abs(w[k] - known[k]) < 2e-3 for k in w) and drift < 1e-27 and grain < 1e-26, \
        "slowest damping %.3f a clock; off by %.0e (feed) and %.0e (grains)" % (slow, drift, grain)


# ---- I9, I10: the split -------------------------------------------------------------------------------------------
def page(m, n):
    """Page's mean entropy of a part of m states against n, m <= n, exact sum"""
    k = np.arange(n + 1, m * n + 1)
    return float((1 / k).sum() - (m - 1) / (2 * n)) if MUT != "i9" else math.log(m) * .5


def i9():
    """claim 3's curve needs stirring and not the island formula: stirred, a hole is within half a nat of its count"""
    gap = [math.log(min(2**a, 2**(16 - a))) - page(min(2**a, 2**(16 - a)), max(2**a, 2**(16 - a))) for a in range(1, 16)]
    OUT["largest gap to the count, nats, 16 bits in all"] = max(gap)
    return 0 <= min(gap) and max(gap) < .51, "largest gap %.3f nats of %.1f" % (max(gap), 8 * LN2)


OLD = {
    "I3s": "our universe's information over the hole's life at the small end: after the write the face's fine-grained "
           "entropy never exceeds its area's, the information leaving in its radiation; the island inside our face a "
           "scrambling time back, on the classical interior; nothing crossing; the end holding at most its own 176 "
           "bits, its charge out before it (694)",
    "I3": "our universe's information over the hole's life at the large end: the same, E^3 falling linearly, Page at "
          "0.568 tau from a pure start, the surface at most 0.18/N of r0 inside the event horizon; the face "
          "shrinking through the middle into I3s's end, with the charges that end needs (697)"}
NEW = {
    "I3as": "our universe's information over the hole's life at the small end, by count: after the write the face's "
            "fine-grained entropy never exceeds its area's, the information leaving in its radiation; nothing "
            "crossing; the end holding at most its own 176 bits, its charge out before it (694)",
    "I3bs": "the island at the small end, on the island formula: the island inside our face a scrambling time back, on "
            "the classical interior",
    "I3a": "our universe's information over the hole's life at the large end, by count: the same, E^3 falling "
           "linearly, Page at 0.568 tau from a pure start; the face shrinking through the middle into I3as's end, "
           "with the charges that end needs (697)",
    "I3b": "the island at the large end, on the island formula: the surface at most 0.18/N of r0 inside the event "
           "horizon"}


def i10():
    """every clause of the two old rows stands in the four new ones, word for word"""
    cut = lambda s: [x.strip() for x in s.replace(";", ",").split(",")]
    new = dict(NEW)
    if MUT == "i10":
        new["I3bs"] = "the island at the small end"
    norm = lambda s: s.replace(", by count", "").replace("I3as's", "I3s's")
    miss = [p for o, halves in (("I3s", ("I3as", "I3bs")), ("I3", ("I3a", "I3b"))) for p in cut(OLD[o])
            if not any(p in norm(new[h]) for h in halves)]
    return not miss, "clauses missing: %s" % (miss or "none")


# ---- I11, I12, I13 ------------------------------------------------------------------------------------------------
def i11():
    """before and after, the two weights add up to just E, the README's; half way a thin holder has it 9 in 100 more"""
    s = np.linspace(0, 1, 201)
    m2 = np.array([theirs(x, 2.0) for x in s])
    tot = s + m2 if MUT != "i11" else s + 1
    soft = (1 - s / 2) + (1 - (1 - s) / 2)                                     # soft holder: the squares keep one sum
    OUT["sum of the weights at 0, 1/2, 1 of the way"] = [round(float(x), 4) for x in tot[[0, 100, 200]]]
    ends = near(tot[0], 1, 1e-12) and near(tot[-1], 1, 1e-12)
    return ends and near(tot.max(), 1.0858, 1e-3) and np.ptp(soft) < 1e-12, \
        "%.3f, %.3f, %.3f E" % tuple(tot[[0, 100, 200]])


def ent(rho):
    v = np.linalg.eigvalsh(rho)
    v = v[v > 1e-14]
    return float(-(v * np.log2(v)).sum())


def i12():
    """a long inside mapped onto a hole of B bits (README 2, partners of the glow 4): whole only
    from room 6 = 2 + 4 on, which is picture A's count"""
    rng, got = np.random.default_rng(5), {}
    n, g = 2, 4 if MUT != "i12" else 1
    for B in range(3, 9):
        tot = []
        for _ in range(12):
            d = 2**max(B, n + g)
            z = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
            U = np.linalg.qr(z)[0][:2**B, :2**(n + g)]                         # keep B bits: loses length when B < n + g
            psi = U.reshape(2**B, 2**n, 2**g)
            psi = psi / np.linalg.norm(psi)
            rb = np.einsum("bnr,cnr->bc", psi, psi.conj())
            rr = np.einsum("bnr,bmr->nm", psi, psi.conj())
            rg = np.einsum("bnr,bns->rs", psi, psi.conj())
            tot.append((ent(rb) + ent(rr) - ent(rg)) / 2)                      # README still told by the hole alone
        got[B] = float(np.mean(tot))
    OUT["README bits (of 2) the hole alone holds, by room"] = {k: round(v, 2) for k, v in got.items()}
    return got[3] < .8 and got[5] < 1.7 and got[6] > 1.95, " ".join("%d:%.2f" % kv for kv in got.items())


def i13():
    """a hole left by a coin starts blank: its glow has to start giving at 0.526 (0.418 with charges) of its life"""
    r = 4 / 3 if MUT != "i13" else 1.0
    t = 1 - (r / (1 + r))**(4 / 3)
    t2 = 1 - (2 / 3)**(4 / 3)
    return near(t, .52581, 1e-4) and near(t2, .4176, 1e-3), "%.3f and %.3f of the life" % (t, t2)


def i14():
    """on an open coin no wave gets shorter than half its length; at a hole's face one reaches the end in 21 clocks"""
    ok, worst = True, 0
    for n, (a, c, st) in COINS.items():
        for m1, m2 in st:
            for m in (m1, m2):
                worst = max(worst, 1 / math.sqrt(1 - m / a**2 + c / a**4))
    hole = math.log(1 / L5) if MUT != "i14" else 1.0
    OUT["shortest wave on an open coin, in its far length"] = 1 / worst
    OUT["gate at which light of one unit is as short as the smallest length"] = L5
    return ok and worst < 2 and near(hole, 21.1, .02), "at most %.2f times shorter; at a face, l5 after %.0f clocks" % (
        worst, hole)


CHECKS = dict(i1=i1, i2=i2, i3=i3, i4=i4, i5=i5, i6=i6, i7=i7, i8=i8, i9=i9, i10=i10, i11=i11, i12=i12, i13=i13, i14=i14)


def run(names=CHECKS, show=True):
    good = True
    for n in names:
        ok, why = CHECKS[n]()
        good &= bool(ok)
        if show:
            print("%-4s %-4s %s\n          %s" % (n, "ok" if ok else "FAIL", CHECKS[n].__doc__.strip(), why))
    return good


def main():
    global MUT
    if "--mutants" in sys.argv or "--selftest" in sys.argv:
        good = run(show="--selftest" in sys.argv)
        caught = 0
        for n in CHECKS:
            MUT = n
            try:
                bad = not CHECKS[n]()[0]
            except Exception:
                bad = True
            MUT = None
            caught += bad
            if not bad:
                print("mutant not caught:", n)
        print("checks %s; mutants caught %d of %d" % ("all pass" if good else "FAIL", caught, len(CHECKS)))
        return 0 if good and caught == len(CHECKS) else 1
    good = run()
    print()
    for k, v in OUT.items():
        print("%s: %s" % (k, v))
    return 0 if good else 1


if __name__ == "__main__":
    sys.exit(main())
