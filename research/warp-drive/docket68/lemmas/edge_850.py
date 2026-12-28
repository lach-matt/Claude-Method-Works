#!/usr/bin/env python3
"""Item 850: does the README itself keep position n's white edge open until it is out?

usage: python3 edge_850.py [--selftest | --mutants]
exact:    e1 (room law given), e2 (best schedule under the room law), e3's 18, 4 and 2, e4's crossing, e5, e6's 4/3,
          e8, e9's 1/27 and 0.6, e11's power, e12's formula
computed: the clocks of e3, e4, e7, e10, e13 from the amounts below
READ:     N = 2.5e28 bits; clocks 2.8e-26; 7.0e-25 s; lines through the hole's edge on position n's plane 0.96 to 1.9e9;
          3.8 to 7.6e7 (check_flip_841, COMPARE-800); ten; six kinds of charge a line (CHECK-INSTANT-830, 4); ordinary
          glow 6.4e-29 E a clock (FACE-END-726); shortest writes 4e19; 9e20 clocks (INSTANT-830); life of a hole with
          15,800 lines 1.2 to 15 s (OUR-MOUTH-743); the skin's lean one e-fold in 2e18 clocks at one least length, 10
          borne (CHECK-SKIN-797); turned round where rest mass returns 1e-5; 3e-4 of the README, at 4,900; 38 radii
          (CHECK-772, F5); E left when the planes come off (ONEHOLE-834, no second reader yet)
assumed:  a hole five-dimensional and round; one light cone; a lane carries at most sqrt(pi x power/3) nats
Units: light's speed = hbar = 1, the hole's radius c = 1 at the start, so a clock is 1.  Pairs: smallest; largest l.
Closed here, not touched: how shares are found or read, coupled sides, states of light that keep a face quiet."""
import math
import sys
import time
import numpy as np
import sympy as sp

PI, LN2 = math.pi, math.log(2)
S = 2.5e28 * LN2                                            # the README in nats
T0 = 1 / (2 * PI)                                           # heat of the empty hole, c = 1
E = 1.5 * T0 * S                                            # its energy, 4.1e27 units
CLOCK = (2.8e-26, 7.0e-25)
LINES = ((1.9e9, 9.6e8), (7.6e7, 3.8e7))                    # on one plane
KINDS = (10, 6)
LANES = [[n * k for n in e] for e, k in zip(LINES, KINDS)]  # out on position n's plane
C0 = 4 / math.e**2                                          # R^2 - m = C0 e^-t where light aged t meets the first stray
GLOW, WRITE = 6.4e-29, (4e19, 9e20)
LEAN, BORNE = 2e18, 10.0
BACK, EDGE = (1e-5, 3e-4), (4900.0, 38.0)


def near(a, b, tol):
    return abs(a / b - 1) < tol


def rk4(f, y, t0, t1, n):
    h, t, y = (t1 - t0) / n, t0, np.array(y, float)
    for _ in range(n):
        a = f(t, y); b = f(t + h / 2, y + h * a / 2); c = f(t + h / 2, y + h * b / 2); d = f(t + h, y + h * c)
        y, t = y + h * (a + 2 * b + 2 * c + d) / 6, t + h
    return y


def e1(mut=False):
    """the floor: a part x of the bits needs a hole x^(1/3) wide that weighs x^(2/3); price of the next bit"""
    r, G, x = sp.symbols("r G x", positive=True)
    room, weight = 2 * sp.pi**2 * r**3 / (4 * G), 3 * sp.pi * r**2 / (8 * G)
    heat = sp.simplify(sp.diff(weight, r) / sp.diff(room, r))
    size = sp.solve(sp.Eq(room.subs(r, r), x * room.subs(r, 1)), r)[0]
    part = sp.simplify(weight.subs(r, size) / weight.subs(r, 1))
    ok = sp.simplify(heat - 1 / (2 * sp.pi * r)) == 0 and sp.simplify(size - x**sp.Rational(1, 3)) == 0
    ok = ok and sp.simplify(part - x**sp.Rational(2 if not mut else 1, 3)) == 0
    half = float(part.subs(x, sp.Rational(1, 2)))
    return ok, "x of the bits: width x^(1/3), weight x^(2/3) (half the bits still ask %.2f E); price of a bit: " \
        "heat, x^(-1/3) dearer as it empties" % half


def leave(G, n=20000):
    """clocks x lanes / S for a leaving that has spent G(y) of E when a part y of the bits is out"""
    y = np.linspace(0, 1, n + 1)
    e = np.diff(G(y)) * n                                    # energy for each unit of bits
    return float(np.sum(3 * S / (PI * E) / e) / n * S)       # one lane: power = 3 s^2/pi, so s = pi (E e/S)/3


def e2(mut=False):
    """how fast can it leave on the lines if the hole always keeps room and weight for what is still in it?"""
    floor = lambda y: 1 - (1 - y)**(2 / 3)
    best, even = leave(floor) / S, leave(lambda y: y) / S
    rng, worst = np.random.default_rng(850), 9e9
    grid = np.linspace(0, 1, 41)
    for _ in range(400):                                     # any schedule that never spends more than the floor lets it
        g = np.sort(rng.random(39)); g = np.r_[0, g, 1]
        if not mut:
            g = np.minimum(g, floor(grid) * (0.3 + 0.7 * rng.random()))
            g[-1] = 1
        g = np.maximum.accumulate(g) + 1e-9 * grid
        worst = min(worst, leave(lambda y: np.interp(y, grid, g / g[-1]), 4000) / S)
    breaks = max(y - floor(y) for y in grid)
    if mut:
        worst = min(worst, even)
    ok = near(best, 4.5, 2e-3) and near(even, 4.0, 1e-9) and worst > 4.49 and breaks > 0.1
    t = [[4.5 * S / n for n in e] for e in LANES]
    return ok, "clocks x lanes = 4.5 S (exact 9/2) where an even stream has 4 S and breaks the floor by up to %.2f " \
        "E; none of 400 other schedules under the floor is faster (best %.2f).  Out in %.1e to %.1e; %.1e to %.1e " \
        "clocks, %.2f to %.2f us; %.2f to %.2f ms" % (breaks, worst, *t[0], *t[1], *(1e6 * CLOCK[0] * v for v in t[0]),
                                              *(1e3 * CLOCK[1] * v for v in t[1]))


def e3(mut=False):
    """the same hole black: its own glow along its own lines"""
    def gone(lanes):                                         # clocks until 1 - 1e-6 of the bits' room is gone
        n, t, x = 40000, 0.0, np.linspace(1, 1e-9, 40001)
        m = (x[1:] + x[:-1]) / 2
        heat = T0 * m**(-1 / 3) if not mut else T0 * np.ones(n)
        return float(np.sum(heat * S * (1 / n) / (lanes * PI * heat**2 / 12)))
    one = gone(1.0) / S
    nats = (PI * T0 / 6) / (PI * T0**2 / 12) * T0            # nats out for each nat of room lost
    test = [gone(15800 * k) * CLOCK[1] for k in (6, 2)]      # the record: 1.2 to 15 s
    life = [[gone(2 * n) for n in e] for e in LANES]         # both planes hold the hole: twice the lanes
    part = [[t / w for t in e] for e, w in zip(life, WRITE)]
    ok = near(one, 18, 1e-3) and near(nats, 2, 1e-12) and 1.2 < test[0] < test[1] < 15 and max(part[0] + part[1]) < 1
    return ok, "18 S over one plane's lanes, 4 times the best leaving; 2 nats out for each lost.  15,800 lines: " \
        "%.1f to %.1f s (record 1.2 to 15).  The one hole, both planes: %.1e to %.1e; %.1e to %.1e clocks = %.2f to " \
        "%.2f us; %.2f to %.2f ms = %.2f to %.2f; %.2f to %.2f of a shortest write" % (
            one * S * CLOCK[1] / (15800 * 6), test[1], *life[0], *life[1], *(1e6 * CLOCK[0] * v for v in life[0]),
            *(1e3 * CLOCK[1] * v for v in life[1]), *part[0], *part[1])


def debt(lanes):
    """what an empty sky leaves short at an edge with a pull, in E a clock, on so many lanes"""
    return lanes / (48 * PI) / E


def e4(mut=False):
    """what waits at a white edge, and when it spoils or shuts it"""
    d, e, R, m = sp.symbols("d e R m")
    f = lambda mass: 1 - mass / R**2                         # four pieces round a crossing: P, I (e in), O (d out), F
    after = sp.solve(sp.Eq(f(m) * f(sp.Symbol("F")), f(m + e) * f(m + d)), sp.Symbol("F"))[0]
    left = sp.simplify((after - m - e) - d * (1 - e / (R**2 - m)))   # what the leaving light has afterwards
    # the ray: light aged t meets the first stray at r* = -t/2
    star = lambda r: r + 0.5 * math.log((r - 1) / (r + 1))
    lo, hi = 1 + 1e-13, 2.0
    for _ in range(200):
        mid = math.sqrt((lo - 1) * (hi - 1)) + 1
        lo, hi = (mid, hi) if star(mid) < -10 else (lo, mid)
    ray = (hi * hi - 1) * math.exp(20)
    plain = math.log(C0 / GLOW)
    clocks = [[math.log(C0 / (debt(n) if not mut else GLOW)) for n in v] for v in LANES]
    amount = [[debt(n) for n in v] for v in LANES]
    ok = left == 0 and near(ray, C0, 1e-3) and near(plain, 64.3, 2e-3) and 44 < clocks[0][0] < clocks[0][1] < 46 \
        and 47 < clocks[1][0] < clocks[1][1] < 50
    return ok, "leaving light keeps 1 - e/(R^2 - m) of itself past a stray e (exact; bluer if e is below nought); " \
        "the stray is e-fold nearer each clock.  Empty sky, no lines: colours doubled at %.1f.  On position n's own " \
        "lines %.1e to %.1e; %.1e to %.1e E a clock are short: %.1f to %.1f; %.1f to %.1f clocks" % (
            plain, *amount[0], *amount[1], *clocks[0], *clocks[1])


def e5(mut=False):
    """the colour: an edge that gets smaller while only plain stuff goes over it is white"""
    u, r = sp.symbols("u r", positive=True)
    m = sp.Function("m")(u)
    f = 1 - m / r**2
    # outgoing light (-f du^2 - 2 du dr): rays u = const go out, rays dr/du = -f/2 go in
    s = -1 if not mut else 1                                 # +1: ingoing light, v in place of u
    other = s * f / 2
    stands = sp.simplify(other.subs(r, sp.sqrt(m)))          # the other ray at the edge
    white = sp.diff(other, r).subs(r, sp.sqrt(m))            # it closes just outside if the edge is white
    # Einstein: G_uu = -/+ (3/2) m'/r^3 for out/in: compute
    x = [u, r] + list(sp.symbols("a b c", positive=True))
    g = sp.diag(0, 0, r**2, r**2 * sp.sin(x[2])**2, r**2 * sp.sin(x[2])**2 * sp.sin(x[3])**2)
    g[0, 0] = -f; g[0, 1] = g[1, 0] = s
    gi = g.inv()
    gam = [[[sum(gi[i, l] * (sp.diff(g[l, j], x[k]) + sp.diff(g[l, k], x[j]) - sp.diff(g[j, k], x[l]))
                 for l in range(5)) / 2 for k in range(5)] for j in range(5)] for i in range(5)]
    ric = sum(sp.diff(gam[i][0][0], x[i]) - sp.diff(gam[i][0][i], x[0]) for i in range(5)) + \
        sum(gam[i][i][k] * gam[k][0][0] - gam[i][0][k] * gam[k][i][0] for i in range(5) for k in range(5))
    flux = sp.simplify(ric)                                  # 8 pi G5 x energy that runs along the light
    k = sp.simplify(flux * 2 * r**3 / sp.diff(m, u))
    ok = stands == 0 and k == -3 and sp.simplify(white * sp.sqrt(m)) == -1
    return ok, "with light going out the edge r^2 = m is white (what comes in stands still there, exact) and its " \
        "flux is %s m'/(2 r^3): above nought only if it shrinks.  A black edge with plain stuff falling in only " \
        "grows" % k


def e6(mut=False):
    """does shrinking with the README buy time?  what waits gains e in each present clock"""
    def gain(T):                                             # up to 0.9 T, by a ray that waits at the edge
        m = (lambda u: math.sqrt(1 - u / T)) if not mut else (lambda u: 1.0)            # weight on the floor
        rhs = lambda u, y: np.array([-0.5 * (1 - m(u) / y[0]**2), m(u) / y[0]**3])
        return rk4(rhs, [1.0 + 1e-6, 0.0], 0, 0.9 * T, 6000)[1] / (4 * T / 3 * (1 - 0.1**0.75))
    a, b = gain(50.0), gain(400.0)
    one = 63.4                                               # one quantum waiting at an edge that keeps its size (READ)
    folds = [4 / 3 * 4.5 * S / v[0] for v in LANES]
    ok = abs(1 - b) < 0.006 < abs(1 - a) < 0.05
    return ok, "full to the last bit the edge is (1 - t/T)^(1/4) wide, and what waits gains e^(4T/3), not e^T " \
        "(exact; by the ray %.3f and %.3f of it for T = 50 and 400).  One quantum waiting: %.0f clocks in place of " \
        "%.0f. For the whole leaving less than e^-%.1e; e^-%.1e of E may wait: nothing at all" % (
            a, b, one * 3 / 4, one, *folds)


def e7(mut=False):
    """from when on do known light and 'no lighter than what is in it asks' contradict each other?"""
    out = []
    for v in LANES:
        n = v[0]
        rate = 4 * debt(n)                                   # E a clock going out at the start, on the floor (heat 2 T0)
        bit = T0 * LN2 / E
        grow = 1.0 if not mut else 0.0
        t = 0.0
        while rate * debt(n) / C0 * math.exp(grow * t) * (1 if grow else t) < bit and t < 200:
            t += 0.01
        out.append(t)
    ok = 20 < out[0] < 24 and 27 < out[1] < 32
    return ok, "light that leaves on the floor can't be given anything: by known law the empty sky has given it a " \
        "bit's worth after %.0f; %.0f clocks, and from there one of the two laws has to give" % tuple(out)


def e8(mut=False):
    """no room left: can a full hole refuse?"""
    brings = E / (T0 * S) * (1 if not mut else 0.5)          # room for each bit of the README's mix
    till = brings**-3                                        # a smaller hole is hotter, x^(-1/3): then it brings less
    e, d, R, m, F = sp.symbols("e d R m F")                  # Einstein's rule for a crossing: what does it ask for?
    f = lambda mass: 1 - mass / R**2
    after = sp.solve(sp.Eq(f(m) * f(F), f(m + e) * f(m + d)), F)[0]
    asks = {str(s) for s in after.free_symbols}
    shut = C0 * math.exp(-20)                                # e = R^2 - m
    ok = near(brings, 1.5, 1e-9) and near(till, .296, .01) and asks == {"e", "d", "R", "m"} and near(shut, 1.1e-9, .05)
    return ok, "stuff of the README's own mix brings %.2f times the room it asks (less than it asks once under %.2f " \
        "of the README is left): a full black hole takes it.  A white one takes nothing, full or blank, and is shut " \
        "from outside, by %.1e E waiting for light aged 20 clocks: the rule holds weights and a place, no count " \
        "of bits" % (
            brings, till, shut)


def e9(mut=False):
    """the one known case where what still comes out keeps its own edge white: gone within 5.2 clocks"""
    p = 2 if not mut else 1
    z = np.linspace(1e-4, 0.5, 400001)
    beta = float(np.max(z**p * (1 - 2 * z)))**(1 / p)        # hole beta x (time left): inward light at z x (time left)
    life = 1 / beta
    each = 4.5 * LN2 / life
    lack = [each * 2.5e28 / v[0] for v in LANES]
    ok = near(beta**2, 1 / 27, 1e-6) and near(life, 3 * math.sqrt(3), 1e-6) and near(each, .600, 2e-3)
    return ok, "width falling faster than %.4f of light's speed, all gone in %.2f clocks: nothing that waits " \
        "catches up.  For the whole README that asks %.2f lanes for each bit; the lines have too few by %.0e; %.0e" % (
            beta, life, each, *lack)


def e10(mut=False):
    """797's skin with the README as its count: the lean while it shrinks"""
    folds = lambda n, x: 18 * S / n / LEAN * (1 - x**(1 / 3)) if not mut else 4 * S / n / LEAN * (1 - x)
    # by hand: d(folds) = dt (1/LEAN)/x, dt = 6 S/n x^(1/3) dx
    w = (np.arange(20000) + 0.5) / 20000                     # x = w^3
    check = float(np.sum(6 * S / LANES[0][0] * w / w**3 * 3 * w * w) / 20000) / LEAN
    kept = [[4 * S / n / LEAN for n in v] for v in LANES]
    full = [[folds(n, 0) for n in v] for v in LANES]
    left = (1 - BORNE / full[0][1])**3
    ok = near(check, full[0][0], 2e-3) and full[0][0] < BORNE < full[0][1] and near(full[0][0] / kept[0][0], 4.5, 1e-6)
    return ok, "size kept: %.1f to %.1f; %.0f to %.0f e-folds (record).  Shrinking with the README: %.1f to %.1f; " \
        "%.0f to %.0f, with %.0f borne: at the smallest l all of it, or all but %.0f in 100, is out in time" % (
            *kept[0], *kept[1], *full[0], *full[1], BORNE, 100 * left)


def e11(mut=False):
    """the one hole: how much of the order is still in it when the planes come off"""
    left = {2.0: .99, 1.6: .63, 1.2: .36, 0.8: .16, 0.5: .06}
    power = 1.5 if not mut else 1.0
    bits = {d: v**power for d, v in left.items()}
    tear = 0.45**power
    ok = near(bits[1.6], .50, .01) and near(tear, .30, .01) and near(bits[0.5], .0147, .01)
    return ok, "lines tear with 0.45 E left: %.2f of the bits.  No still sheet reaches the hole from (planes apart: " \
        "bits) %s on" % (tear, ", ".join("%.1f: %.2f" % kv for kv in bits.items()))


def e12(mut=False):
    """the load that holds (2006.00011, eq. 7 and 9): own run of the smallest case, and the time that school names"""
    C, out = 0.2, []
    for mu in (0.0, 2.5) if not mut else (2.5, 0.0):
        H = np.array([[mu, C], [C, 0.0]])                    # the lump's share here and gone; mu: what the load adds
        w, v = np.linalg.eigh(H)
        t = np.linspace(0, 200, 40001)
        amp = np.abs((v[1] * v[0]) @ np.exp(-1j * np.outer(w, t)))**2
        out.append(float(amp.max()))
    law = 4 * C * C / (4 * C * C + 2.5**2)
    wait = [S * c for c in CLOCK]
    times = [v[0] / 4.5 for v in LANES]
    ok = near(out[0], 1, 1e-4) and near(out[1], law, 1e-3) and 450 < wait[0] < 520 and 3.2 < wait[1] / 3600 < 3.6
    return ok, "without a load all of it goes, with it %.3f (their formula %.3f): the load ties the thing to where " \
        "it is, against leaving.  Bits then start to come after S clocks, %.0f s; %.1f h, %.0e; %.0e times the " \
        "leaving on the lines" % (out[1], law, wait[0], wait[1] / 3600, *times)


def e13(mut=False):
    """the README's own part that turns round far out, if the sky's debt were gone"""
    rows = []
    for v, b, R in zip(LANES, BACK, EDGE):
        T = 4.5 * S / v[0]
        a = b / T if not mut else GLOW * 1e-20
        rows.append((a * E / 0.5, 2 * R + math.log(C0 / a), 14 / 3 / T * 7e27))
    ok = 9e3 < rows[0][1] < 1.1e4 and 120 < rows[1][1] < 140 and rows[0][0] > 1e3
    return ok, "%.0e; %.0e quanta a clock come home along the lines, from 4,900; 38 radii: by themselves they'd " \
        "shut the edge, black, after %.0e; %.0f clocks.  An edge with no pull at all would bear %.0e; %.0e of them " \
        "in a whole leaving (roof of WHITE-KINDS-756)" % (
            rows[0][0], rows[1][0], rows[0][1], rows[1][1], rows[0][2], rows[1][2])


CHECKS = [e1, e2, e3, e4, e5, e6, e7, e8, e9, e10, e11, e12, e13]


def main():
    t0, name = time.time(), lambda f: f.__name__.upper()
    if "--mutants" in sys.argv:
        caught = 0
        for f in CHECKS:
            try:
                bad = not f(True)[0]
            except Exception:                                # a broken copy may break the sum itself
                bad = True
            caught += bool(bad)
            print("%-4s %s" % (name(f), "caught" if bad else "NOT CAUGHT"))
        print("%d of %d broken copies caught, %.1f s" % (caught, len(CHECKS), time.time() - t0))
        return 0 if caught == len(CHECKS) else 1
    good = True
    for f in CHECKS:
        ok, msg = f()
        good &= bool(ok)
        print("%-4s %s %s" % (name(f), "ok  " if ok else "FAIL", msg))
    print("%s, %.1f s" % ("all good" if good else "FAILED", time.time() - t0))
    return 0 if good else 1


if __name__ == "__main__":
    sys.exit(main())
