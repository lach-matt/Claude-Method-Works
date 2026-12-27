#!/usr/bin/env python3
"""theorem_760.py -- item 760: M's two conditions for a throat wider than the README, against the register's 99 rows.

Own code.  Five dimensions, round, no spin, a thin holder of radius a that light passes without touching.  Lengths in
r_h, the radius of a hole of the README's energy E; weights in E.  Side i: f_i = 1 - M_i/r^2 + c/r^4, c = Q a^4 from
lines that run through the throat, the same on both sides (ASSUMED: that such a field is there; that it is magnetism is
NOT shown here).  Gate q_i = sqrt(f_i(a)).  eta = d(push)/d(density) of the holder.  x = the first colour, out over in.
"Like coin": theirs weighs E more than ours before.  README's colour 1.03 hbar c/r_h (READ, COIN-758.md).

  T1  exact     q1 + q2 never changes as light goes over, for any c; so on a like coin just E goes in and just E comes
                out at EVERY width, and q2 before = q1 after (the coin turned over).
  T2  exact     face and throat apart: a side that weighs E has a face only if a <= 1; a face of weight E has room for
                N, a throat a wide for a^3 N: 2.83 N at 1.41; 0.96 N at the 0.987 of the board's example.
  T3  exact     the start: x^2 = 1 - 1/((1+Q)a^2 - m), m what ours weighs before.  No lines: a > 1.  At a = 1 the start
                needs Q > m, and the colours of the 1.41 coin need Q = 1 + m.
  T4  exact     steadiness in closed form, k = 1 + 3 eta, p = q1 q2, s = q1 + q2, u = (1-Q)/p:
                a^2 V'' = -2 + 10Q + 2(1-Q)(1+k) + 6u(1-Q) - 2u^2 s^2 - 4pk ; held against V from the holder's law.
  T5  exact     NO LINES: V'' < 0 for every eta from 0 to 7/3, all weights, every width (2k(1-2p) < 2/p there).
  T6  exact     Q = 1: a^2 V'' = 8 - 4 k p, and the throat's size never changes, whatever the weights and the holder.
                A like coin stays steady all the way over if and only if k (1+x)/(1-x) < 8 a^2.
  T7  computed  the board's example (a 0.987, Q 1.107, 0.694 and 1.708 E): steady all the way for eta up to 0.47 only.
  T8  computed  light that comes home, one colour: 87, 17, 7, 3 in 100 at 1.05, 1.25, 1.41, 1.6 without lines (READ: 87,
                16, 6, 3); about half at a = 1 with Q = 1, and half in the board's example.  At the start the wave is
                over the throat's own hill only if a^2 >= sqrt(2)/w, 1.17 wide at 1.03, however many lines (exact).
  T9  exact     with the lines still through, ours is black after only if it weighs 2 sqrt(c) or more; then
                x^2 <= 1 - 1/(1 + (1 - sqrt Q)^2 a^2).  At Q = 1 never, if any light gets out.
  T10 exact     the lines hold Q a^2 E outside each mouth and draw with 2 Q a E for each r_h at the throat.  estimate:
                our 15,800 charges give Q = 2e-19 at the best (needs READ in TENSION-750.md: 3.4e13, 1.4e17, 3.6e18).
  T11 exact     the large end (four dimensions, f = 1 - M/r): the same colours take a throat TWICE r0, room 4 N.
  T12 exact     the holder's push is its density at a = 2/sqrt 3 = 1.155 without lines, colours 1/2 to 2.
  T13 exact     ORDINARY MATTER BEFOREHAND (the coordinator's new condition, got afresh): what lies inside our sphere
                before weighs m - Q a^2; if that is nought or more, q1 <= 1 and a^2 >= 1/(1-x^2): the very law of a coin
                without lines.  At a = 1 our sphere holds x^2/(1-x^2) E below nought: 0.33 E at x = 1/2, 1 E at 0.71.
  T14 exact at Q = 1, computed for other Q: the least width with lines and ordinary matter, steady all the way:
                a^2 = max(1/(1-x^2), k(1+x)/(8(1-x))): 1.155 up to eta 0.85, 1.22 for every eta to 1, at x = 1/2;
                1.41 up to 0.58, 1.71 for every eta, at x = 0.71.  With a black mouth left on our side: 1.75 to 2.24.
  T15 read      the .tsv against the register: 99 rows in order, the lines right, the counts; no row's name has the
                word throat, two have neck (E4rs, E4r), one current basis has throat (I1); eleven rows rest on MB.
It loads warptheorem.py by path and reads its lists; it never runs it.  Nothing in the repository is written.
Run: python3 theorem_760.py  |  --selftest  |  --mutants     (half a minute; sympy, scipy)
"""
import csv
import importlib.util
import math
import os
import re
import sys
from collections import Counter

import sympy as sp
from scipy.integrate import solve_ivp

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE)
ETA_MAX = 7 / 3


def f(r, M, c): return 1 - M / r**2 + c / r**4
def fp(r, M, c): return 2 * M / r**3 - 4 * c / r**5


def law(a, M1, M2, c, eta):
    """s(r) = q1 + q2 needed, as the holder's own law gives it: S + P falls as r^(-3(1+eta)); returns s and s'"""
    q1, q2 = math.sqrt(f(a, M1, c)), math.sqrt(f(a, M2, c)); S0 = -(q1 + q2) / a
    K = (fp(a, M1, c) / (2 * q1) + fp(a, M2, c) / (2 * q2) + S0) / 3; n = 3 * (1 + eta)
    S = lambda r: S0 + K / (1 + eta) * ((a / r)**n - 1)
    return (lambda r: -r * S(r)), (lambda r: -S(r) + 3 * K * (a / r)**n)


def stiff(a, M1, M2, c, eta):
    """a^2 V'' by differences of the holder's motion r'^2 = -V(r)"""
    s, _ = law(a, M1, M2, c, eta)
    V = lambda r: f(r, M1, c) - ((s(r) + (f(r, M1, c) - f(r, M2, c)) / s(r)) / 2)**2
    h = 1e-3 * a
    return (-V(a + 2 * h) + 16 * V(a + h) - 30 * V(a) + 16 * V(a - h) - V(a - 2 * h)) / (12 * h * h) * a * a


def closed(q1, q2, Q, eta):
    k, p, s = 1 + 3 * eta, q1 * q2, q1 + q2; u = (1 - Q) / p
    return -2 + 10 * Q + 2 * (1 - Q) * (1 + k) + 6 * u * (1 - Q) - 2 * u * u * s * s - 4 * p * k


def over(a, M1, M2, c, eta, n=300):
    """the README goes over, E in all, slowly; the holder keeps its law and moves to its new place of rest"""
    s, ds = law(a, M1, M2, c, eta); out = []; w = 1.0 / n
    for i in range(n + 1):
        x, y = f(a, M1, c), f(a, M2, c)
        if min(x, y) <= 0: return None
        q1, q2 = math.sqrt(x), math.sqrt(y); out.append((a, M1, M2, q1, q2, closed(q1, q2, c / a**4, eta)))
        if i == n: return out
        b = M2 - w / 2 * q2 / q1; r = math.sqrt(f(a, b, c) / f(a, M1 + w / 2, c)); M1 += w; M2 -= w * r
        G = lambda z: fp(z, M1, c) / (2 * math.sqrt(f(z, M1, c))) + fp(z, M2, c) / (2 * math.sqrt(f(z, M2, c))) - ds(z)
        for _ in range(40):
            h = 1e-6 * a; step = -G(a) * 2 * h / (G(a + h) - G(a - h)); a += step
            if abs(step) > 0.2 * a or min(f(a, M1, c), f(a, M2, c)) <= 0: return None
            if abs(step) < 1e-13: break


def gets_by(a, M1, M2, c, w1, l=1):
    """share of light's wave l, colour w1 in our sky, that gets out over there; the throat's own clock and length"""
    q1, q2 = math.sqrt(f(a, M1, c)), math.sqrt(f(a, M2, c)); w2 = w1 * q2 / q1

    def leg(M, w):
        def rhs(_, z):
            g = f(z[0], M, c); k = g * l * (l + 1) / z[0]**2 - w * w
            return [g, z[2], k * z[1], z[4], k * z[3]]
        z = solve_ivp(rhs, (0, 60 + 60 / w), [a, 1, 0, 0, 1], method="DOP853", rtol=1e-8, atol=1e-10).y[:, -1]
        k = math.sqrt(w * w - f(z[0], M, c) * l * (l + 1) / z[0]**2); t = math.sqrt(k) / 2
        return [((z[i] + z[i + 1] / (1j * k)) * t, (z[i] - z[i + 1] / (1j * k)) * t) for i in (1, 3)]
    A2, B2 = leg(M2, w2); A1, B1 = leg(M1, w1)
    u, v = B2[1], -A2[1]; d = -v * q1 / q2                                     # nothing comes in from their sky
    return abs(u * A2[0] + v * B2[0])**2 / abs(u * A1[1] + d * B1[1])**2 * q1 / q2


def home(a, m, c, w, M2=None, n=12):
    """share of all light sent that comes home while the README goes over, the throat's size kept"""
    M2 = m + 1 if M2 is None else M2; Q = c / a**4; s = math.sqrt(f(a, m, c)) + math.sqrt(f(a, M2, c)); t = 0
    for i in range(n):
        A = m + (i + 0.5) / n; y = s - math.sqrt(f(a, A, c)); t += 1 / gets_by(a, A, a * a * (1 + Q - y * y), c, w)
    return 1 - n / t


def t1(mut):
    m1, m2, a, Q, w = sp.symbols("m1 m2 a Q w", positive=True)
    q = lambda m: sp.sqrt(1 + Q - m / a**2)
    rate = sp.diff(q(m1), m1) - sp.diff(q(m2), m2) * (q(m2) / q(m1) if not mut else q(m1) / q(m2))
    ok = sp.simplify(rate) == 0; rows = []
    for aa, QQ, m in ((1.0, 1.0, 0.0), (1.41, 0.0, 0.0), (1.2, 0.7, 0.5)):
        n, A, B = 20000, m, m + 1.0; g = lambda M: math.sqrt(1 + QQ - M / aa**2); first = g(B)
        for _ in range(n):
            k = g(B) / g(A + 0.5 / n); A += 1.0 / n; B -= k / n
        rows.append(m + 1 - B); ok = ok and abs(m + 1 - B - 1) < 2e-3 and abs(g(A) - first) < 2e-3
    return ok, "the two gates keep their sum for any lines; out in all %s E for E in" % ", ".join(
        "%.3f" % r for r in rows)


def t2(mut):
    room = lambda a: a**3 if not mut else a**2
    face = lambda M: math.sqrt(M)
    ok = abs(room(math.sqrt(2)) - 2.828) < 1e-3 and face(1) < 1.41 and face(1) <= 1 and abs(room(.987) - 0.9615) < 1e-3
    return ok, "a face of E is 1 wide; room: %.2f N at 1.41, %.3f N at 0.987" % (room(math.sqrt(2)), room(0.987))


def t3(mut):
    a2, Q, m = sp.symbols("a2 Q m", positive=True)
    x2 = (1 + Q - (m + 1) / a2) / (1 + Q - m / a2)
    ok = sp.simplify(x2 - (1 - 1 / ((1 + Q) * a2 - m))) == 0
    q = sp.solve(sp.Eq(x2.subs(a2, 1), x2.subs({a2: 2, Q: 0, m: 0}) if not mut else sp.Rational(1, 3)), Q)
    ok = ok and [sp.simplify(z - 1 - m) for z in q] == [0]
    ok = ok and sp.simplify(x2.subs({a2: 1}) - (Q - m) / (1 + Q - m)) == 0
    return ok, "x^2 = 1 - 1/((1+Q)a^2 - m); at a = 1 the 1.41 coin's colours take Q = %s" % q[0]


def t4(mut):
    import random
    rng = random.Random(760); worst = 0; n = 0
    while n < 400:
        a, Q, e = rng.uniform(.8, 2.5), rng.uniform(0, 2), rng.uniform(-.9, 2)
        q1, q2 = rng.uniform(.3, 1.8), rng.uniform(.3, 1.8); c = Q * a**4
        z = stiff(a, a * a * (1 + Q - q1 * q1), a * a * (1 + Q - q2 * q2), c, e)
        y = closed(q1, q2, Q, e if not mut else e + 0.05); worst = max(worst, abs(z - y) / (1 + abs(y))); n += 1
    return worst < 3e-3, "400 coins, widths 0.8 to 2.5: closed form against the motion, worst %.0e" % worst


def t5(mut):
    p, k = sp.symbols("p k", positive=True)
    top = sp.expand(-2 + 2 * (1 + k) + 6 / p - 2 * 4 * p / p**2 - 4 * p * k)      # s^2 >= 4p
    ok = sp.simplify(top - (2 * k * (1 - 2 * p) - 2 / p)) == 0
    peak = sp.maximum(p * (1 - 2 * p), p, sp.Interval(0, sp.Rational(1, 2)))       # 2k(1-2p) < 2/p <=> k p(1-2p) < 1
    ok = ok and 1 / peak == 8 and abs((1 / float(peak) - 1) / 3 - ETA_MAX) < 1e-12
    Q = 0 if not mut else 1
    worst = max(closed(i / 40, j / 40, Q, e) for i in range(1, 121) for j in range(1, 121) for e in (0, .5, 1, 2.33))
    return ok and worst < 0, "no lines: never steady for eta from 0 to %.2f; the best of 57,600 coins %.2f" % (
        ETA_MAX, worst)


def lim(x, a=1.0):
    """at Q = 1, the stiffest holder that stays steady all the way"""
    return (8 * a * a * (1 - x) / (1 + x) - 1) / 3


def t6(mut):
    q1, q2, e = sp.symbols("q1 q2 e", positive=True); r, M, c = sp.symbols("r M c", positive=True)
    F = 1 - M / r**2 + c / r**4
    slope = sp.simplify((r * sp.diff(F, r) + 2 * F).subs(c, r**4 if not mut else r**4 / 2))   # a f' = -2 f at Q = 1
    ok = slope == 0 and sp.simplify(closed(q1, q2, sp.Integer(1), e) - (8 - 4 * (1 + 3 * e) * q1 * q2)) == 0
    move = max(abs(z[0] - 1) for e_ in (0, .1, .33, 1) for z in over(1.0, 0.0, 1.0, 1.0, e_))
    x = 0.5; M1 = 2 - 1 / (1 - x * x)
    b = [min(z[5] for z in over(1.0, M1, M1 + 1, 1.0, lim(x) + d)) for d in (-.01, .01)]
    ok = ok and move < 1e-5 and b[0] > 0 > b[1]
    return ok, "Q = 1: the size stays (run: to %.0e); own size steady for eta up to %.2f, %.2f, %.2f at x = 0.71, "\
        "0.5, 1/3" % (move, lim(2**-.5), lim(.5), lim(1 / 3))


def t7(mut):
    a, c = 0.987, 1.107 * 0.987**4; lo, hi = 0.0, 1.0
    good = lambda e: (lambda o: bool(o) and min(z[5] for z in o) > 0)(over(a, .694, 1.708, c, e, 120))
    for _ in range(12):
        mid = (lo + hi) / 2; lo, hi = (mid, hi) if good(mid) else (lo, mid)
    o = over(a, .694, 1.708, c, 0.33)
    own = max(2 * z[0]**2 * (z[3] + z[4]) for z in o)
    ok = abs(lo - 0.468) < 0.01 and abs(own - 3.46) < .02 and not good(0.6 if not mut else 0.3)
    return ok, "board's example: steady for eta up to %.2f; colours %.2f to %.2f; size %.3f to %.3f; holder -%.2f E" % (
        lo, o[0][4] / o[0][3], o[-1][4] / o[-1][3], min(z[0] for z in o), max(z[0] for z in o), own)


def t8(mut):
    w = 1.03; none = [home(a, 0, 0, w) for a in (1.05, 1.25, math.sqrt(2), 1.6)]
    near = all(abs(p - q) < .012 for p, q in zip(none, (.87, .16, .06, .03)))
    own = home(1, 0, 1 if not mut else 0.02, w); blue = home(1, 0, 1, 1.6)
    ex = home(.987, .694, 1.107 * .987**4, w, 1.708)
    least = (math.sqrt(2) / w)**.5
    ok = near and .47 < own < .56 and .46 < ex < .55 and blue < .12 and abs(least - 1.17) < .005
    return ok, "home in 100: %s; a = 1 with Q = 1 %.0f (%.0f if bluer by 1.55); board's example %.0f; over the hill at"\
        " once from %.2f on" % (", ".join("%.0f" % (100 * z) for z in none), 100 * own, 100 * blue, 100 * ex, least)


def t9(mut):
    a, Q = sp.symbols("a Q", positive=True)
    # least ours after: 2 sqrt(Q) a^2; so (1+Q)a^2 - m <= (1 - sqrt Q)^2 a^2 + 1
    gap = sp.simplify((1 + Q) * a**2 - (2 * sp.sqrt(Q) * a**2 - 1) - ((1 - sp.sqrt(Q))**2 * a**2 + 1))
    top = lambda Qv, av=1.0: math.sqrt(1 - 1 / (1 + (1 - math.sqrt(Qv))**2 * av * av))
    black = lambda M, c: M >= 2 * math.sqrt(c) if not mut else M >= math.sqrt(c)
    ex = black(1.694, 1.107 * .987**4) or black(1.0, 1.0)
    ok = gap == 0 and not ex and black(1.0, 0.0) and abs(top(1)) < 1e-9 and abs(top(0) - 2**-.5) < 1e-12
    return ok, "ours black after with lines through: x at the most %.2f, %.2f, %.2f at Q = 0, 0.5, 1 (own size); the "\
        "board's example weighs 1.69 of the 2.05 E it takes" % (top(0), top(.5), top(1))


def t10(mut):
    r, a, c = sp.symbols("r a c", positive=True)
    # M(r) = M - c/r^2 is the weight inside r; so rho 2 pi^2 r^3 = dM/dr = 2c/r^3 is the line's draw F, in E for each r_h
    F = sp.diff(-c / r**2, r); out = sp.integrate(F, (r, a, sp.oo)); Q = c / a**4
    ok = sp.simplify(out - Q * a**2) == 0 and sp.simplify(F.subs(r, a) - 2 * Q * a) == 0
    have = [(15800 / n)**2 for n in (3.4e13, 1.4e17, 3.6e18)]
    return ok and have[0] < (1e-18 if not mut else 1e-20), "outside each mouth Q a^2 E; at the throat 2 Q a E for each"\
        " r_h; our 15,800 give Q = %s" % ", ".join("%.0e" % h for h in have)


def t11(mut):
    a, Q, M = sp.symbols("a Q M", positive=True); dim = 4 if not mut else 5
    w = sp.solve(sp.Eq(1 - 1 / a**(dim - 3), sp.Rational(1, 2)), a); r = sp.symbols("r", positive=True)
    G = 1 - M / r + Q * a**2 / r**2; same = sp.simplify((a * sp.diff(G, r) + G).subs(r, a).subs(Q, 1))
    return w == [2] and same == 0, "large end: x = 0.71 takes a = %s r0, room %s N; with Q = 1 its size stays too" % (
        w[0], w[0]**2)


def t12(mut):
    q = sp.symbols("q", positive=True)
    z = sp.solve(sp.Eq((2 * (1 + q) + (1 - q**2) / q) / (3 * (1 + q)), 1 if not mut else 2), q)
    a = [sp.sqrt(1 / (1 - v**2)) for v in z]
    return z == [sp.Rational(1, 2)] and sp.simplify(a[0] - 2 / sp.sqrt(3)) == 0, "push = density at x = %s, a = %.3f" % (
        z[0], float(a[0]))


def t13(mut):
    a, Q, m, x = sp.symbols("a Q m x", positive=True)
    q1sq = 1 + Q - m / a**2; inside = m - Q * a**2 if not mut else m
    ok = sp.simplify(inside - a**2 * (1 - q1sq)) == 0                            # nought or more <=> q1 <= 1
    ok = ok and sp.simplify(1 / ((1 + Q) * a**2 - m) - 1 / (a**2 * q1sq)) == 0    # x^2 = 1 - 1/(a^2 q1^2)
    own = lambda v: v * v / (1 - v * v)                                          # a = 1: q1^2 = 1/(1-x^2)
    ex = 0.694 - 1.107 * 0.987**2
    ok = ok and abs(own(.5) - 1 / 3) < 1e-12 and abs(own(2**-.5) - 1) < 1e-12 and abs(ex + 0.384) < 1e-3
    return ok, "ordinary matter before: a at least %.3f, %.2f, %.2f for x = 0.5, 0.6, 0.71, lines or none; own size "\
        "holds -%.2f, -%.2f, -%.2f E; the board's example %.2f E" % (*[(1 - v * v)**-.5 for v in (.5, .6, 2**-.5)],
                                                                *map(own, (.5, .6, 2**-.5)), ex)


def least(x, etas, black=False, step=.01):
    """least width with lines and ordinary matter before, steady all the way at a kept size; Q in steps of 0.05"""
    a = 1.0
    while a < 4:
        q1 = 1 / (a * math.sqrt(1 - x * x))
        for j in range(1, 40 if q1 <= 1 + 1e-9 else 0):
            Q = j / 20; m = (1 + Q - q1 * q1) * a * a; s = q1 * (1 + x)
            if black and not (Q < 1 and m + 1 >= 2 * math.sqrt(Q) * a * a): continue
            way = [math.sqrt(q1 * q1 - i / 10 / a / a) for i in range(11)]
            if all(closed(y, s - y, Q, e) > 0 for y in way for e in etas): return a, Q, m
        a += step
    return 9, 0, 0


def t14(mut):
    k = lambda e: 1 + 3 * e
    w = lambda x, e: math.sqrt(max(1 / (1 - x * x), k(e) * (1 + x) / (8 * (1 - x)) if not mut else 0))
    h = 2**-.5; all_ = (0, 1 / 3, 2 / 3, 1); r = [(x, lim(x, w(x, 0)), w(x, 0), w(x, 1)) for x in (.5, .6, h)]
    scan = [least(x, all_)[0] for x in (.5, h)]; ok = all(abs(p - w(x, 1)) < .02 for p, x in zip(scan, (.5, h)))
    for x, e in ((.5, .8), (.5, 1), (h, .5), (h, 1)):
        a = w(x, e) * (1 + 1e-6); m = a * a * (2 - 1 / (a * a * (1 - x * x))); o = over(a, m, m + 1, a**4, e - .01)
        ok = ok and bool(o) and min(z[5] for z in o) > 0 and m - a * a > -1e-9
    dark = [least(.5, e, True, .02)[0] for e in ((1,), (1 / 3,), all_)]
    a = w(.5, 0); b = w(.5, 1); hm = [home(z, z * z * (2 - 1 / (z * z * .75)), z**4, 1.03) for z in (a, b)]
    ok = ok and abs(dark[0] - 1.75) < .03 and abs(dark[2] - 2.24) < .03
    return ok, "least width (stiffest there; every stiffness): %s; other Q no better (%.2f, %.2f); home at x = 0.5: "\
        "%.0f and %.0f in 100; a black mouth left from %.2f, %.2f, %.2f on" % (
            "; ".join("x %.2f: %.3f (%.2f), %.2f" % (x, p, e, q) for x, e, p, q in r), *scan, 100 * hm[0], 100 * hm[1],
            *dark)


def register():
    spec = importlib.util.spec_from_file_location("wt_read", os.path.join(D68, "warptheorem.py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def table():
    return list(csv.DictReader(open(os.path.join(D68, "THEOREM-760.tsv")), delimiter="\t", quoting=csv.QUOTE_NONE))


def t15(mut):
    m, rows = register(), table(); names = [n.split()[0] for _, n, _, _ in m.LEMMAS_NOW]
    text = open(os.path.join(D68, "WARPTHEOREM.md")).read().split("\n")
    ok = [r["row"] for r in rows] == names and len(rows) == 99
    # the table's line numbers are those of item 760; notes added to WARPTHEOREM.md since have moved the rows down
    ok = ok and all(any(re.match(r"\| [A-Z] \| %s " % re.escape(r["row"]), x) for x in text[int(r["line"].split(":")[1]) - 1:])
                    for r in rows)
    word = lambda w: [n.split()[0] for _, n, _, _ in m.LEMMAS_NOW if w in n]
    ok = ok and word("throat") == [] and word("neck") == ["E4rs", "E4r"]
    ok = ok and [k for k in names if "throat" in m.CURRENT_BASIS[k]] == ["I1"]
    mb = [k for k in names if "MB" in m.RESTS_ON_NOW.get(k, "").split()]
    v = Counter(r["verdict"] for r in rows)
    size = [r for r in rows if not r["says_of_size"].startswith("none")]
    cause = [r["row"] for r in rows if r["cause"] == "width"]; bad = [r for r in rows if r["cause"] == "width"
                                                                       and r["verdict"] == "fails"]
    more = [r["row"] for r in rows if r["with_lines_through"].startswith("fails") and r["verdict"] != "fails"]
    ok = ok and len(mb) == 11 and v == Counter({"stands": 35, "needs a word": 32, "fails": 22, "not shown": 10})
    ok = ok and cause == ["G1", "H1", "I1", "G0s", "GMID"] and len(bad) == (0 if not mut else 1) and len(more) == 8
    vs = Counter(r["verdict"] for r in size)
    why = Counter((r["verdict"], r["cause"]) for r in rows if r["cause"] != "-")
    said = lambda r: next((w for w in ("fails", "not shown", "needs a word", "stands")
                           if r["with_lines_through"].startswith(w)), r["verdict"])
    lined = Counter(said(r) for r in rows)
    ok = ok and lined["fails"] == 28 and [r["row"] for r in rows if "139 (2)" in r["own_size_below_nought"]] == ["Z3a"]
    return ok, "99 rows: %s; %d name a size: %s; the width alone asks a word of %s and fails none; by cause %s; lines "\
        "through fail %d more: %s; on MB: %s" % (dict(v), len(size), dict(vs), ", ".join(cause), dict(why), len(more),
                                                 ", ".join(more), ", ".join(mb))


CHECKS = [("T%d" % i, g) for i, g in enumerate((t1, t2, t3, t4, t5, t6, t7, t8, t9, t10, t11, t12, t13, t14, t15), 1)]


def main():
    if "--mutants" in sys.argv:
        got = [(n, not g(True)[0]) for n, g in CHECKS]
        print("\n".join("%-4s %s" % (n, "caught" if c else "NOT CAUGHT") for n, c in got))
        print("%d/%d mutants caught" % (sum(c for _, c in got), len(got))); return 0 if all(c for _, c in got) else 1
    res = [(n,) + g(False) for n, g in CHECKS]
    for n, ok, note in res:
        print("%-5s %-4s %s" % ("ok" if ok else "FAIL", n, note))
    print("theorem: %d/%d" % (sum(r[1] for r in res), len(res))); return 0 if all(r[1] for r in res) else 1


if __name__ == "__main__":
    sys.exit(main())
