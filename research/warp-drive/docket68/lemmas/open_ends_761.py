#!/usr/bin/env python3
"""open_ends_761.py -- item 761, lot "ends": what lets the README out, who pays, and what shuts the coin (O009, O011, O014 to
O017, O021, O023, O092), worked for the coin of 758 first and for what 760 needs.

Own code; nothing of the record is imported.  Units: r_h (a hole of the README's energy E) = c = E = 1, five dimensions,
round.  Side i has f_i = 1 - M_i/r^2 + c_i/r^4, c from lines through the throat; q_i = sqrt(f_i(a)) is that side's gate.
The holder is a thin shell that light passes without touching; its law is P = P0 + eta (S - S0), eta its stiffness.
COMPUTED or EXACT here:
  E1  (exact, sympy) one finite quantum through a holder at rest: e2/e1 = q2/q1, q1 + q2 keeps its sum, and the holder
      is pushed INWARD at e1/(2 a^2 q1), whichever way the quantum goes.
  E2  (exact) theirs weighs what it weighed, plus what came in from its own sky, less what went out.  From nought, with
      nothing coming in, it ends below nought: -1.34 E at a^2 = 2.
  E3  (exact) one energy read from two sides: the same holder reads as (0, E) and as (E, 0).  E at theirs is E of
      theirs that fell in and rests in the throat (1.17 E as weighed there, at a^2 = 2).
  E4  (computed) the breath: as much light back for each quantum over.  Both sides end as they began, to about one
      quantum.  If the way back runs late by a share x, x (and one step) is all that theirs is ever short of.
  E5  (exact; computed) equal sides: M/a^2 + (H/4a^2)^2 = 1 + Q.  And the least gate a breath can have, since light
      is slow near a shut gate and what is on its way weighs: 1.7e-8 to 1.3e-9 E for the holder.
  E6  (estimate, the record's own rule) light on light when the whole README's weight streams the other way.
  E7  (computed) what the hills of a thin coin throw back of light's easiest wave.
  E8  (computed; WKB) a thin throat's corner throws back as colour^-6; a smooth one falls off as an exponential.
  E9  (computed) claim C's coin: up to which stiffness it stays steady; how much more shuts ours.
  E10 (exact; computed) the coin that shuts with the README's own last quantum: ours 2 sqrt c - E, theirs 2 sqrt c.
  E11 (computed) a coin without lines let go after the README: it falls in, after some 51 to 65 clocks.
  E12 (exact) charges we drop into the throat end our side's lines and not theirs; ours then shuts by its own weight.
  E13 (estimate) what could feed theirs by itself: sky, sunlight, air, rock, a star's core.
READ: writes 3.7e25, 2.2e28, 9.3e28 clocks, 4e27 quanta, colour 1.035 units, the rule for light on light (check_758);
E = 171 and 6.8 kg (WHITE-756); the bulk's limit of 1.5e9 units a grain (CHECK-758).  ASSUMED: thin, round, no spin;
lines that spread in all five dimensions.  NOT READ and closed: how anybody sorts or reads what comes out.
Run: python3 open_ends_761.py | --selftest | --mutants      (under a minute; numpy, scipy, sympy)
"""
import math
import sys
import warnings

import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq

sys.dont_write_bytecode = True
warnings.filterwarnings("ignore")
MUT = None
WRITE = {"shortest": 3.7e25, "small": 2.2e28, "longest": 9.3e28}
NQ, COL = 4.0e27, 1.035
CC = (0.99, 0.69, 1.71, 1.1 * 0.99**4)                                         # claim C of 760: a, ours, theirs, c


def on(k):
    return MUT == k


# ---- the thin coin --------------------------------------------------------------------------------------------------
class Coin:
    def __init__(s, a, m1, m2, c, eta):
        s.a, s.c, s.eta = a, c, eta
        q1, q2 = s.f(a, m1)**.5, s.f(a, m2)**.5
        slope = (2 * m1 / a**3 - 4 * c / a**5) / (2 * q1) + (2 * m2 / a**3 - 4 * c / a**5) / (2 * q2)
        s.S0 = -(q1 + q2) / a                                                  # k sigma
        s.P0 = (slope - 2 * s.S0) / 3                                          # k p at rest
        s.K = s.S0 + s.P0

    def f(s, r, m):
        return 1 - m / r**2 + s.c / r**4

    def sides(s, r, m1, m2):
        n = 3 * (1 + s.eta)
        t = -r * (s.S0 + s.K / (1 + s.eta) * ((s.a / r)**n - 1))               # sqrt(f1 + v^2) + sqrt(f2 + v^2)
        d = (s.f(r, m1) - s.f(r, m2)) / t
        return (t + d) / 2, (t - d) / 2

    def V(s, r, m1, m2):
        return s.f(r, m1) - s.sides(r, m1, m2)[0]**2                           # v^2 = -V

    def V1(s, r, m1, m2):
        h = 2e-4 * r
        return (s.V(r + h, m1, m2) - s.V(r - h, m1, m2)) / (2 * h)

    def V2(s, r, m1, m2):
        h = 2e-4 * r
        return (s.V(r + h, m1, m2) - 2 * s.V(r, m1, m2) + s.V(r - h, m1, m2)) / h**2


def write(co, m1, m2, W=1.0, n=100):
    """W goes over so slowly that the throat keeps to its resting place.  Stops where it can't rest, or a gate shuts."""
    a, w, rows = co.a, W / n, []
    for k in range(n + 1):
        f1, f2 = co.f(a, m1), co.f(a, m2)
        if min(f1, f2) <= 0:
            return rows, "shut", k * w
        rows.append((k * w, a, m1, m2, f1**.5, f2**.5, co.V2(a, m1, m2)))
        if rows[-1][6] <= 0:
            return rows, "runs off", k * w
        x, y = co.f(a, m2 - w / 2 * (f2 / f1)**.5), co.f(a, m1 + w / 2)
        if min(x, y) <= 0:
            return rows, "shut", (k + 1) * w
        m1, m2 = m1 + w, m2 - w * (x / y)**.5
        try:
            a = brentq(lambda r: co.V1(r, m1, m2), a * .985, a * 1.015)
        except ValueError:
            return rows, "runs off", (k + 1) * w
    return rows, "stands", W


# ---- light through it -----------------------------------------------------------------------------------------------
def thrown_back(a, m1, m2, c, w1, L=2, far=60.0):
    """light's wave l = 1 on our plane, colour w1 by our far clock: shares of quanta that come back, that get over"""
    f = lambda r, m: 1 - m / r**2 + c / r**4
    q1, q2 = f(a, m1)**.5, f(a, m2)**.5
    om = w1 / q1

    def side(m, w):
        k = lambda r: math.sqrt(w * w - f(r, m) * L / r**2)
        got, R = [], a + far + 3 * far / max(w, .3)
        for y0 in ((1., 0.), (0., 1.)):
            z = solve_ivp(lambda r, y: [y[1] / f(r, m), (f(r, m) * L / r**2 - w * w) * y[0] / f(r, m)], (a, R), y0,
                          method="DOP853", rtol=1e-11, atol=1e-13).y[:, -1]
            K, g = k(R), f(R, m)**2 * L / R**3 / (2 * k(R)**2)
            got.append(((z[1] + (1j * K + g) * z[0]) / (2j * K) * K**.5,
                        ((1j * K - g) * z[0] - z[1]) / (2j * K) * K**.5))
        return got
    s1, s2 = side(m1, q1 * om), side(m2, q2 * om)
    v = -s2[0][1] / (q2 * s2[1][1])                                            # nothing comes in from their sky
    over = s2[0][0] + q2 * v * s2[1][0]
    back, sent = s1[0][0] - q1 * v * s1[1][0], s1[0][1] - q1 * v * s1[1][1]
    return abs(back / sent)**2, abs(over / sent)**2 * q1 / q2


def corner(a, m1, m2, c, w1, L=2):
    """the share a thin throat's corner throws back of very blue light (exact limit)"""
    tot = 0.0
    for m in (m1, m2):
        f, fp = 1 - m / a**2 + c / a**4, 2 * m / a**3 - 4 * c / a**5
        tot += (fp / a**2 - 2 * f / a**3) / f**.5
    om = w1 / (1 - m1 / a**2 + c / a**4)**.5
    return (L * tot / (8 * om**3))**2


# ---- the checks -----------------------------------------------------------------------------------------------------
def E1():
    """a finite quantum through a holder at rest"""
    q1, q2, x, r = sp.symbols("q1 q2 x r", positive=True)                      # x = e1/r^2: f1 falls by x
    y = x * q2 / q1 if not on("E1") else x * q1 / q2                           # f2 rises by y
    # crossing light, the far clock's rate dT/dtau of the holder (1/q) is smooth; then v = (f T' - 1/T')/2 outward
    v1 = ((q1**2 - x) / q1 - q1) / 2                                           # ours: ingoing light
    v2 = (q2 - (q2**2 + y) / q2) / 2                                           # theirs: outgoing light
    s1, s2 = q1 - x / (2 * q1), q2 + y / (2 * q2)                              # sqrt(f + v^2) after
    ok = sp.simplify(v1 - v2) == 0 and sp.simplify(s1 + s2 - q1 - q2) == 0
    ok = ok and sp.simplify(s1**2 - (q1**2 - x + v1**2)) == 0 and sp.simplify(s2**2 - (q2**2 + y + v2**2)) == 0
    return ok and sp.simplify(v1 + x / (2 * q1)) == 0, "push = -e1/(2 a^2 q1), the same seen from either side"


def over(a, m1, m2, W, n=20000, c=0.0):
    out, w = 0.0, W / n
    for _ in range(n):
        x = w * ((1 - m2 / a**2 + c / a**4) / (1 - (m1 + w / 2) / a**2 + c / a**4))**.5
        m1, m2, out = m1 + w, m2 - x, out + x
    return m1, m2, out


def E2():
    a = 2**.5
    _, m2, out = over(a, 0., 0., 1.)
    want = 2 * (1 - (2 - .5**.5)**2)
    keeps = abs(m2 + out) < 1e-12 if not on("E2") else abs(m2 - out) < 1e-12
    wide = [over(A, 0., 0., 1.)[1] for A in (1.05, 2., 6.)]
    return keeps and abs(m2 - want) < 1e-3, "theirs ends at %.3f E at 1.41 wide; %.2f, %.2f, %.2f at 1.05, 2, 6" % (
        m2, *wide)


def E3():
    a, q = 2**.5, lambda m: (1 - m / 2)**.5
    H = lambda m1, m2: -2 * a * a * (q(m1) + q(m2))
    same = H(0, 1) == H(1, 0)
    n, m, rest = 20000, 0.0, 0.0                                               # E falls in from theirs, stays there
    for _ in range(n):
        rest += 1 / n / q(m + .5 / n) if not on("E3") else 1 / n
        m += 1 / n
    path = [over(a, 0., 1., s) for s in np.linspace(.01, 1, 100)]
    top = max(p[0] + p[1] for p in path)
    ok = same and abs(rest - (H(0, 1) - H(0, 0))) < 1e-6 and top < 1.1 and abs(path[-1][1]) < 1e-3
    return ok, "holder %.2f E before and after; bare %.2f E; the stuff weighs %.3f E there; both sides add to 1-%.3f" % (
        H(0, 1), H(0, 0), rest, top)


def breath(a, m1, m2, c, n, late=0):
    g = lambda m: (1 - m / a**2 + c / a**4)**.5
    A, B, e, low, line = m1, m2, 1 / n, m2, []
    for k in range(n + late):
        if k < n:
            x = e * g(B) / g(A)
            A, B = A + e, B - x
            line.append(x)
            low = min(low, B)
        if k >= late and not (on("E4") and k % 2):
            y = line.pop(0)
            A, B = A - y * g(A) / g(B), B + y
    return A - m1, B - m2, m2 - low


def E4():
    rows, ok = [], True
    for nm, z in (("1.41 wide", (2**.5, 0., 1., 0.)), ("claim C", CC)):
        d = [breath(*z, n) for n in (400, 4000)]
        late = breath(*z, 2000, 100)
        ok = ok and abs(d[1][1]) < 1e-9 and abs(d[0][0] * 400 / (d[1][0] * 4000) - 1) < .02 and late[2] < .06
        rows.append("%s: ours %.2f quanta up, theirs even; 5 in 100 late: theirs down %.3f E at the most" % (
            nm, d[1][0] * 4000, late[2]))
    return ok, "; ".join(rows)


def gate_floor(T, a=1.0):
    """least gate^2 at a cold throat (lines, c = a^4) through which a write and its breath can pass"""
    def wait(d):                                                               # one side, by the far clock
        return quad(lambda y: d**.5 * math.cosh(y) / ((1 - 1 / (1 + d**.5 * math.sinh(y))**2)**2 + d), 0,
                    math.asinh(1 / d**.5), limit=400)[0]
    g = lambda s: s - math.log(4 * wait(math.exp(s)) / T if not on("E5") else 4 * wait(math.exp(s)) / T / 1e3)
    return math.exp(brentq(g, math.log(1e-28), math.log(1e-3)))


def E5():
    ok = True
    for Q, m, a in ((0, .3, 1.41), (1.1, 1.4, .99), (2.4, 2.0, 1.)):
        H = -4 * a * a * (1 - m / a**2 + Q)**.5
        ok = ok and abs(m / a**2 + (H / (4 * a * a))**2 - 1 - Q) < 1e-12
    rows = []
    for k, T in WRITE.items():
        d = gate_floor(T)
        ok = ok and abs(d / (math.pi / T)**(2 / 3) - 1) < .06
        rows.append("%s: gate %.1e, holder -%.1e E, local colour %.1e units" % (k, d**.5, 4 * d**.5, COL / d**.5))
    return ok, "; ".join(rows)


def E6():
    al, rows, ok = 1 / 137.036, [], True
    kinds = 3 + 3 * (2 * 16 + 3) / 81
    for nm, a, m, c, q in (("2 wide (the record's)", 2., 1., 0., .866), ("1.41 wide", 2**.5, .5, 0., .866),
                           ("claim C", .99, 1.2, CC[3], .92)):
        f = lambda r: 1 - m / r**2 + c / r**4
        path = 4 * quad(lambda r: 1 / f(r), a, a + 1)[0]
        hit = 4 * math.pi * al**2 / (4 * (COL / q)**2) * kinds * 23 / (4 * math.pi * a * a)
        v = [NQ / T * path * hit * (1 if not on("E6") else 30) for T in WRITE.values()]
        ok = ok and v[0] < 1 and v[1] < 2e-3
        rows.append("%s %.2f, %.0e, %.0e" % (nm, *v))
    return ok, "share spoilt, shortest, small, longest: " + "; ".join(rows)


def E7():
    p = thrown_back(2**.5, 1., 1.828, 0., 1.03)
    rec = abs(p[0] - .5446) < 2e-3
    a, m1, m2, c = CC
    end = write(Coin(a, m1, m2, c, 0.), m1, m2)[0]
    z = [thrown_back(2**.5, 0., 1., 0., COL), thrown_back(2**.5, 1., 0., 0., COL)]
    C = [thrown_back(end[k][1], end[k][2], end[k][3], c, COL) for k in (0, 25, 50, 75, 100)]
    blue = thrown_back(a, m1, m2, c, 2.0)
    ok = rec and all(abs(x + y * (1 if not on("E7") else .5) - 1) < 3e-3 for x, y in z + C + [p, blue])
    ok = ok and C[0][0] > .8 and C[4][0] < .03 and z[0][0] < .2
    return ok, "1.41 wide %.2f first, %.3f last; claim C at 0, 25, 50, 75, 100 in 100 over: %s; twice as blue %.3f" % (
        z[0][0], z[1][0], ", ".join("%.2f" % x[0] for x in C), blue[0])


def E8():
    w = (6., 10.)
    got = [thrown_back(1., 0., 0., 0., x)[0] for x in w]
    law = [corner(1., 0., 0., 0., x) for x in w]
    ok = all(abs(g / b - 1) < .02 for g, b in zip(got, law)) and abs(
        math.log(got[0] / got[1]) / math.log(w[1] / w[0]) - (6 if not on("E8") else 4)) < .05
    thin = NQ**(1 / 6)                                                         # corner = 1/w^6 here

    def wkb(x):
        y = math.sqrt(1 - 2 / x**2)
        return -4 * quad(lambda t: math.sqrt(max(x * x - 2 / (1 - t * t), 0)), 0, y)[0]
    smooth = brentq(lambda x: wkb(x) + math.log(NQ), 3, 60)
    return ok, "for under one quantum back: thin %.0e units, smooth and as long as wide some %.0f" % (thin, smooth)


def E9():
    a, m1, m2, c = CC

    def whole(e):
        return write(Coin(a, m1, m2, c, e), m1, m2)[1] == "stands"
    lo, hi = .2, .8
    for _ in range(9):
        lo, hi = ((lo + hi) / 2, hi) if whole((lo + hi) / 2) else (lo, (lo + hi) / 2)
    start = brentq(lambda e: Coin(a, m1, m2, c, e).V2(a, m1, m2), .3, .9)
    r, how, s = write(Coin(a, m1, m2, c, 1 / 3), m1, m2, 1.5, 300)
    cold = 2 * c**.5
    ok = abs(lo - .468) < .01 and abs(start - .634) < .01 and how == "shut" and abs(m1 + s - cold) < .02
    more = cold - m1 - 1 if not on("E9") else cold - m1
    return ok and abs(more - .366) < 2e-3, "steady all through up to stiffness %.2f (%.2f at the start); ours shuts " \
        "at %.3f E, %.2f E after the README; theirs is then at %.2f E" % (lo, start, cold, more, r[-1][3])


def E10():
    rows, ok = [], True
    for a, Q in ((1., 2.8), (1.5, 2.4), (2.5, 1.6)):
        c = Q * a**4
        m1, m2 = 2 * c**.5 - 1.002, 2 * c**.5 - .002
        if on("E10"):
            m2 -= .3
        lo, hi = 0., 1.
        for _ in range(8):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if write(Coin(a, m1, m2, c, mid), m1, m2, 1., 40)[1] == "stands" else (lo, mid)
        z = write(Coin(a, m1, m2, c, 0.), m1, m2, 1., 200)[0]
        q = z[0][5] / z[0][4]
        ok = ok and abs(z[-1][2] - m2) < 2e-3 and abs(z[-1][3] - m1) < 4e-3 and lo > .04
        rows.append("a %.1f, Q %.1f: ours %.2f to %.2f, theirs %.2f to %.2f, colours %.2f to %.2f, holder %.1f E, "
                    "stiffness up to %.2f" % (a, Q, m1, z[-1][2], m2, z[-1][3], q, z[-1][5] / z[-1][4],
                                              -2 * a * a * (z[0][4] + z[0][5]), lo))
    return ok, "; ".join(rows)


def E11():
    a, rows, ok = 2**.5, [], True
    kick = 1 / NQ / (2 * a * a * .5**.5)
    for eta in (0., 1 / 3, 1.):
        co = Coin(a, 1., 0., 0., eta)
        rate = (-co.V2(a, 1., 0.) / 2)**.5
        ev = lambda t, y: y[0] - .02
        ev.terminal = True
        s = solve_ivp(lambda t, y: [y[1], -co.V1(y[0], 1., 0.) / 2], (0, 80), [a, -1e-6 if not on("E11") else 1e-6],
                      method="LSODA", rtol=1e-10, atol=1e-13, events=ev, max_step=.5)
        ok = ok and s.y[0, -1] < .1 and .8 < rate < 1.5
        face = np.interp(-1., -s.y[0], s.t)
        rows.append("stiffness %.2f: %.2f e-folds a clock, %.0f clocks, end %.1f after our face" % (
            eta, rate, math.log(1 / kick) / rate, s.t[-1] - face))
    pace = [1 / T / (2 * a * a * .5**.5) for T in WRITE.values()]
    return ok and max(pace) < 1e-25, "; ".join(rows) + "; the README's own stream pushes with %.0e at most" % max(pace)


def E12():
    end = write(Coin(*CC, 0.), CC[1], CC[2])[0][-1]
    a, m1, m2, c = end[1], end[2], end[3], CC[3]
    gate = lambda left: 1 - m1 / a**2 + c * left**2 / a**4                     # c goes as the square of the lines
    left = brentq(gate, .3, 1.)
    n = np.ones(41)                                                            # lines through spheres, throat at 20
    for k in range(20):                                                        # a charge from our sky rests there
        n[k] -= (1 - left) if not on("E12") else 0
    ok = abs(n[0] - left) < 1e-12 and n[30] == 1. and gate(1.) > 0 > gate(left - .01) and c * left**2 < a**4
    return ok and m2 < 2 * c**.5, "ours shuts when %.0f in 100 of its lines are ended; theirs keeps all of them, and " \
        "weighs %.2f E against %.2f E for a cold hole" % (100 * (1 - left), m2, 2 * c**.5)


def E13():
    C, rad = 2.998e8, 7.566e-16
    rows, best = [], 0
    for nm, r, T, kg in (("small", 8.5e-18, 2.2e28, 171.), ("longest", 2.1e-16, 9.3e28, 6.8)):
        need = kg / (T * r / C)
        light = lambda t: math.pi * 4 * r * r * rad * t**4 / C / need          # caught within twice the radius
        dust = lambda rho, v: math.pi * r * r * rho * C * C / v / need         # slow things: L < r_h c
        z = light(5772.), dust(1.2, 500.), dust(3e3, 500.), dust(5e17 if not on("E13") else 5e27, 1e8)
        best = max(best, *z)
        rows.append("%s, %.1e W: sunlight %.0e, air %.0e, rock %.0e, a neutron star's core %.0e" % (
            nm, need * C * C, *z))
    return best < 1, "share of the need: " + "; ".join(rows)


CHECKS = {f.__name__: f for f in (E1, E2, E3, E4, E5, E6, E7, E8, E9, E10, E11, E12, E13)}


def main(argv):
    global MUT
    if "--mutants" in argv or "--selftest" in argv:
        bad = 0
        if "--selftest" in argv:
            for k, f in CHECKS.items():
                ok, note = f()
                bad += not ok
                print("%-4s %-4s %s" % ("ok" if ok else "FAIL", k, note))
        caught = 0
        for k, f in CHECKS.items():
            MUT = k
            try:
                caught += not f()[0]
            except (ValueError, IndexError, ZeroDivisionError):
                caught += 1
            MUT = None
        n = len(CHECKS)
        print("ends: %d/%d checks, %d/%d mutants caught" % (n - bad, n, caught, n))
        return int(bad or caught < len(CHECKS))
    for k, f in CHECKS.items():
        print("%-4s %s\n     %s" % (k, f.__doc__ or "", f()[1]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
