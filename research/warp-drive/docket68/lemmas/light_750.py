#!/usr/bin/env python3
"""light_750.py -- item 750: what goes through when nothing is lost and nothing gained, and a mouth with no edge yet.

M, 750: "in a one way corridor, nothing from position n should be lost, and we should gain nothing other than quantum
field information that adjusts for the potential absence of the geometry leaving our spacetime"; "how does light
traverse a wormhole that no matter/mass can traverse only quantum information?"  The page is LIGHT-750.md.  Own code;
the longer sums are passage_750.py.

Units: c = hbar = 1, the throat's radius w = 1, energies in E = 3 pi w^2/(8 G5), what an empty mouth of radius w weighs.
  L1 (exact) A SUM OF NOUGHT IS NOTHING.  Free light: whatever goes along, a state in which one quantum of energy e is
     surely there weighs e or more, and the chance of finding it is at most (weight on balance)/e.  Random states and
     one squeezed one, whose light is below nought in places and above it on balance.
  L2 (both bounds recalled) WHAT N BITS COST at the least in a write, with as many tracks as bits and with the tracks
     there are, against what a cold face stands.
  L3 (exact sum, the glow recalled) THE PULL THAT PAYS.  An edge of pull k lets k^2/(48 pi) a clock and track go by at
     nought on balance.  For all of E in a write k is about 1: the pull of an empty hole.
  L4 (exact) THE DRAW ALONG THE WAY at any still round sphere is (2 E/r)(1 - R'^2 - r R' A'), R' how fast the way
     widens, A the clocks.  At a throat it is 2 E/r, whatever the clocks do.  At an empty hole it is nought everywhere,
     its edge too: there heat times room fills the sum, and nothing draws.
  L5 (exact, first look) THE LOCK.  A throat of fixed width with our mouth weightless and theirs just short of E.  Light
     goes in, ours grows and theirs shrinks, and neither has a face.  The two clock rates at the throat add up to the
     same always, so theirs ends at nought just when ours has got what theirs had.  Below nought at the throat: -2 E or
     a little more, kept all the way.  If theirs were at E in full, its first quantum would stand still at the throat.
  L6 (exact) WHAT THE LOCK DOES TO COLOUR.  Each quantum comes out with its colour times (their rate)/(our rate): from
     nought to without end.  A wider throat is gentler and costs more.
  L7 (computed) THE LAST QUANTUM'S DELAY: sums over the ray, against a write; and how near to the end the throat's own
     push stays under one per l5.
  L8 (exact) THE THROAT'S OWN PUSH, that keeps its width, has to follow the README: it goes as rate1 + 1/rate1 on each
     side, least half way, without end at the ends.
  L9 (exact, linear, thin and round) IT DOESN'T STAY PUT.  A little off, the throat runs away unless its push answers by
     more than 7/3 times its density's change.  With light's own stiffness, 1, it runs off e-fold in 0.71 clocks.
     Checked by running the shell's own equation of motion.
  L10 (exact; the record's own since 318, pair_math.py P1) ITS RAYS ARE BELOW NOUGHT. Light that goes in closing up
     and comes out opening: what it meets adds up to -3 times the sum of (R'/R)^2 along the ray, below nought whatever
     the shape. Tried on two shapes, against Einstein's tensor.
"""
import argparse
import math
import sys

import numpy as np
import sympy as sp
from scipy.integrate import quad

MUT = None
PI = math.pi
E, N = 4.14e27, 2.5e28                                              # hbar c/r_h; bits (record)
WRITES = (3.7e25, 2.2e28, 9.3e28)                                    # clocks (record)
STANDS = (3.0e-48, 8.5e-54, 4.7e-55)                                 # of E, passage_750 V7, plain count


def l1():
    n, rng = 14, np.random.default_rng(750)
    a = np.diag(np.sqrt(np.arange(1, n)), 1)
    num, one = np.diag(np.arange(n)), np.eye(n)
    e1, e2 = 1.0, 0.37
    H = e1 * np.kron(num, one) + e2 * np.kron(one, num)
    worst, surely = 0., 9.
    for _ in range(300):
        v = rng.normal(size=n * n) + 1j * rng.normal(size=n * n)
        v *= np.exp(-rng.uniform(0, 4) * np.diag(H))
        v /= np.linalg.norm(v)
        net = (v.conj() @ H @ v).real
        there = np.sum(np.abs(v.reshape(n, n)[1:])**2)
        worst = max(worst, there * e1 / net)
        u = v.reshape(n, n).copy()
        u[0] = 0
        u /= np.linalg.norm(u)
        surely = min(surely, (u.ravel().conj() @ H @ u.ravel()).real)
    #  a squeezed wave: its density over one turn, and its sum
    r = 0.6
    dens = [math.sinh(r)**2 - math.sinh(r) * math.cosh(r) * math.cos(t) for t in np.linspace(0, 2 * PI, 721)[:-1]]
    if MUT == "dip":
        dens = [d for d in dens if d < 0]
    ok = worst <= 1 + 1e-9 and surely >= e1 - 1e-9 and min(dens) < 0 < np.mean(dens)
    return ok, "chance x energy / weight at most %.3f; surely there: %.3f or more of its energy; a squeezed wave dips" \
        " to %.2f and weighs %.2f" % (worst, surely, min(dens), np.mean(dens))


def l2():
    cost = [2 * N * math.log(2) / (PI * T) for T in WRITES]
    if MUT == "free":
        cost = [c * 1e-30 for c in cost]
    short = [c / (s * E) for c, s in zip(cost, STANDS)]
    have = [3 / PI * (N * math.log(2))**2 / (T * n) / E for T, n in zip(WRITES, (15800, 18, 2))]
    return min(short) > 1e20 and 0.1 < min(have) < max(have) < 0.4, "all N bits cost %s hbar c/r_h; a cold face stands" \
        " that / %s; with the tracks there are, %s of E" % (", ".join("%.2g" % c for c in cost), ", ".join(
            "%.0e" % s for s in short), ", ".join("%.2f" % h for h in have))


def l3():
    ks = [math.sqrt(48 * PI * E / (n * T)) for n, T in ((15800, 3.7e25), (18, 2.2e28))]
    if MUT == "glow":
        ks = [k * 100 for k in ks]
    return all(0.5 < k < 2 for k in ks), "for all of E in a write the pull is %.2f (15,800 tracks) or %.2f (18)" % (
        ks[0], ks[1])


def ricci(g, xs):
    n, gi = len(xs), g.inv()
    G = [[[sum(gi[a, d] * (sp.diff(g[d, b], xs[c]) + sp.diff(g[d, c], xs[b]) - sp.diff(g[b, c], xs[d]))
          for d in range(n)) / 2 for c in range(n)] for b in range(n)] for a in range(n)]
    return sp.Matrix(n, n, lambda b, c: sum(
        sp.diff(G[a][b][c], xs[a]) - sp.diff(G[a][b][a], xs[c])
        + sum(G[a][a][d] * G[d][b][c] - G[a][c][d] * G[d][b][a] for d in range(n)) for a in range(n)))


def l4():
    t, x, a, b, c = xs = sp.symbols("t x a b c")
    A, R = sp.Function("A")(x), sp.Function("R")(x)
    g = sp.diag(-sp.exp(2 * A), 1, R**2, R**2 * sp.sin(a)**2, R**2 * sp.sin(a)**2 * sp.sin(b)**2)
    Rc = ricci(g, xs)
    gi = g.inv()
    scal = sum(gi[i, i] * Rc[i, i] for i in range(5))
    Gxx = sp.simplify(Rc[1, 1] - scal / 2)
    r, G5 = sp.symbols("r G5", positive=True)
    at = sp.simplify(Gxx.subs(sp.diff(R, x), 0).doit())
    at = sp.simplify(at.subs(R, r))
    tension = sp.simplify(-at / (8 * sp.pi * G5) * 2 * sp.pi**2 * r**3)
    want = 2 * (3 * sp.pi * r**2 / (8 * G5)) / r
    if MUT == "throat":
        want = want / 2
    ok = sp.simplify(tension - want) == 0
    anywhere = sp.simplify(-Gxx * R**2 / 3 - (1 - sp.diff(R, x)**2 - R * sp.diff(R, x) * sp.diff(A, x))) == 0
    m = sp.symbols("m", positive=True)
    f = 1 - m**2 / r**2
    hole = sp.simplify(1 - f - r * sp.sqrt(f) * sp.diff(f, r) / (2 * sp.sqrt(f)))
    return ok and anywhere and hole == 0, "along a still throat: %s = 2 E/r, whatever the clocks do; at an empty hole" \
        " %s at every sphere" % (tension, hole)


def l5():
    G, w, s1, s2 = sp.symbols("G w s1 s2", positive=True)
    f = lambda s, r: 1 - s * w**2 / r**2                             # empty round space in 5D, weight s E
    r = sp.symbols("r", positive=True)
    t, a, b, c = sp.symbols("t a b c")
    g = sp.diag(-f(s1, r), 1 / f(s1, r), r**2, r**2 * sp.sin(a)**2, r**2 * sp.sin(a)**2 * sp.sin(b)**2)
    empty = sp.simplify(ricci(g, (t, r, a, b, c))) == sp.zeros(5)
    #  thin shell at r = w, still: S_tt from the jump of the angular bending, sqrt(f)/w on each side
    q1, q2 = sp.sqrt(1 - s1), sp.sqrt(1 - s2)
    sigma = -3 * (q1 + q2) / (8 * sp.pi * G * w)
    weighs = sp.simplify(sigma * 2 * sp.pi**2 * w**3 / (3 * sp.pi * w**2 / (8 * G)))    # in E
    same = sp.simplify(weighs + 2 * (q1 + q2)) == 0
    #  light goes by the shell without touching it: one energy e in the shell's own clock, so ds1 = e q1, ds2 = -e q2
    keeps = sp.simplify(sp.diff(weighs, s1) * q1 - sp.diff(weighs, s2) * q2) == 0
    #  quantum by quantum, d short of full at either end
    n, d = 200000, 1e-3
    u1, u2, got = 0., 1. - d, 0.
    C = 1 + math.sqrt(d)
    e_in, off, faces = (1. - d) / n, 0., 0
    for i in range(n):
        e_out = e_in * math.sqrt(1 - u2 + e_in / 2) / math.sqrt(1 - u1 - e_in / 2)
        if MUT == "colour":
            e_out = e_in
        u1, u2, got = u1 + e_in, u2 - e_out, got + e_out
        off = max(off, abs(math.sqrt(1 - u1) + math.sqrt(1 - u2) - C))
        faces += u1 >= 1 or u2 >= 1
    ok = empty and same and keeps and off < 2e-3 and not faces and abs(u2) < 3e-3 and abs(got - (1 - d)) < 3e-3
    #  light leaves theirs at dr/dt = 1 - m/r^2, m all that theirs weighs before it goes: where it is after 30 clocks
    far = []
    for m in (1., 1 - d):
        r_, h = 1., 1e-3
        for _ in range(30000):
            r_ += h * (1 - m / r_**2)
        far.append(r_)
    ok = ok and far[0] == 1 and far[1] > 20
    return ok, "empty outside both; at the throat -2 (rate1 + rate2) E, kept as light goes by; ours 0 to" \
        " %.3f E, theirs %.3f to %.3f E, %.3f E came out, no face at any time" % (u1, 1 - d, u2, got)


def l6():
    ratio = lambda s, C: (C - math.sqrt(1 - s)) / math.sqrt(1 - s)
    part = lambda k: (1 - (1 - 1 / (1 + 1 / k))**2, (1 / (1 + k))**2)
    # rate1 + rate2 = 1: out/in = 1/rate1 - 1.  Under 1/k: rate1 > k/(1+k).  Over k: rate1 < 1/(1+k)
    first = 1 - (10 / 11)**2
    last = (1 / 11)**2
    ok = abs(ratio(first, 1) - 0.1) < 1e-12 and abs(ratio(1 - last, 1) - 10) < 1e-9 and abs(ratio(0.75, 1) - 1) < 1e-12
    rows = []
    for wide in (1, 1.5, 2, 4):
        b = 1 / wide**2                                              # E over what the wider throat could take
        q = math.sqrt(1 - b)
        rows.append((wide, q, 1 / q if q else math.inf, 2 * wide**2 * (1 + q)))
    if MUT == "gentle":
        rows = rows[::-1]
    ok = ok and all(x[1] < y[1] and x[3] < y[3] for x, y in zip(rows, rows[1:]))
    return ok, "a tenth or less for the first %.0f%%, tenfold or more for the last %.1f%%, unchanged at 75%%; throat" \
        " %s" % (100 * first, 100 * last, "; ".join("x%.2g: colour %.2f to %.2f, -%.1f E" % r for r in rows))


def l7():
    rows = []
    for left in (1e-4, 1e-6, 1e-8):                                  # what is still missing of E
        f = lambda z: 1 / (1 - (1 - left) / (1 + z)**2) - 1
        edge = math.sqrt(left)
        d = quad(f, 0, edge * 100, limit=500, points=[edge])[0] + quad(f, edge * 100, 5, limit=500)[0]
        rows.append((left, d, d / math.log(1 / left)))
    thin = rows[-1][2]
    if MUT == "slow":
        thin = 1e30
    late = 0.5 * math.log(E) + 2                                     # thin throat: a log
    smooth = PI / 2 * math.sqrt(E)                                   # round throat, r^2 = x^2 + w^2: 1/sqrt
    chk = quad(lambda x: (x * x + 1) / (x * x + 1e-8), 0, 1e-2, limit=500, points=[1e-4])[0] * 1e-4
    ok = 0.3 < thin < 0.7 and abs(chk - PI / 2) < 0.05 and smooth < 1e-10 * WRITES[0]
    push = lambda left: 1 / (8 * PI) / math.sqrt(left) / 1.5e9       # (1/8 pi G5 w)/rate1, in 1/l5^4 with G5 = l5^3
    least = (1 / (8 * PI * 1.5e9))**2
    ok = ok and abs(push(least) - 1) < 1e-9
    return ok, "the last quantum is late by %.0f clocks (thin throat) or %.0e (smooth), a write is 4e25 or more; the" \
        " push stays under one per l5 until %.0e of E is missing" % (late, smooth, least)


def l8():
    r, q = sp.symbols("r q", positive=True)
    f = 1 - (1 - q**2) / r**2
    push = 2 * sp.sqrt(f) / r + sp.diff(f, r) / (2 * sp.sqrt(f))     # 8 pi G5 w times the push of one side
    if MUT == "push":
        push = 2 * sp.sqrt(f) / r
    side = sp.simplify(push.subs(r, 1))
    # the same from work done: d(energy) = -push d(room)
    s0 = -3 * sp.sqrt(f) / r
    book = sp.simplify((-sp.diff(s0 * r**3, r) / (3 * r**2)).subs(r, 1))
    ok = sp.simplify(side - q - 1 / q) == 0 and sp.simplify(book - side) == 0
    total = lambda q1: 1 + 1 / q1 + 1 / (1 - q1)
    ok = ok and total(.5) == 5 and total(.5) < total(.4) and total(.01) > 100
    return ok, "push of a side %s; both together %.0f half way, %.0f with a tenth of the rate left, %.0f with a" \
        " hundredth" % (side, total(.5), total(.1), total(.01))


def l9():
    def grow2(q1, q2, eta):                                          # from the junction, sigma' = -3 (sigma + p)/r
        C, Q = q1 + q2, 1 / q1 + 1 / q2
        bend = sum(-3 * (1 - q * q) / q - (1 - q * q)**2 / q**3 for q in (q1, q2))
        return (-(Q - 2 * C) * (2 + 3 * eta) - bend) / Q

    def run(q, eta, off=1e-7, h=1e-4):                               # like sides, 2 sqrt(f + v^2) = -(8 pi G/3) sigma r
        s0, p0, w = -6 * q, 2 * (q + 1 / q), 1 - q * q               # 8 pi G sigma, 8 pi G p at rest
        r, v, sg = 1 + off, 0., s0 - 3 * (s0 + p0) * off
        T, seen = 0., []
        while T < 6:
            acc = lambda r, sg: ((-sg * r / 3) * (2 * sg + 3 * (p0 + eta * (sg - s0))) / 3 / 2 - 2 * w / r**3) / 2
            a = acc(r, sg)
            r2, v2 = r + h * v / 2, v + h * a / 2
            sg2 = sg - 3 * (sg + p0 + eta * (sg - s0)) / r * v * h / 2
            r, v, sg = r + h * v2, v + h * acc(r2, sg2), sg - 3 * (sg2 + p0 + eta * (sg2 - s0)) / r2 * v2 * h
            T += h
            seen.append(abs(r - 1))
        n = len(seen)
        return math.log(seen[-1] / seen[n // 2]) / (h * (n - 1 - n // 2))
    g = math.sqrt(grow2(.5, .5, 1.))
    ran = run(.5, 1.)
    need = 7 / 3
    if MUT == "steady":
        need = 1.
    ok = abs(g - math.sqrt(2)) < 1e-12 and abs(ran / g - 1) < 0.02 and abs(grow2(.5, .5, need)) < 1e-12
    return ok, "a ripple grows e-fold in %.2f clocks at light's stiffness (a run: %.2f); it holds only over %.2f" % (
        1 / g, 1 / ran, need)


def l10():
    x = sp.symbols("x", real=True)
    out = []
    for R in (sp.sqrt(x**2 + 1), sp.Rational(1, 2) + sp.sqrt(x**2 + sp.Rational(1, 4))):
        met = -3 * sp.diff(R, x, 2) / R                              # what a radial ray meets, clocks alike
        a = quad(sp.lambdify(x, met), -np.inf, np.inf)[0]
        b = -3 * quad(sp.lambdify(x, (sp.diff(R, x) / R)**2), -np.inf, np.inf)[0]
        t, u, v, w = sp.symbols("t u v w")
        g = sp.diag(-1, 1, R**2, R**2 * sp.sin(u)**2, R**2 * sp.sin(u)**2 * sp.sin(v)**2)
        Rc = ricci(g, (t, x, u, v, w))
        same = sp.simplify(Rc[0, 0] + Rc[1, 1] - met) == 0
        out.append((a, b, same))
    if MUT == "above":
        out = [(-a, b, c) for a, b, c in out]
    ok = all(abs(a - b) < 1e-6 and a < 0 and c for a, b, c in out)
    return ok, "what a ray meets adds up to %.2f and %.2f on two shapes, below nought" % (out[0][0], out[1][0])


CHECKS = [("L1", l1), ("L2", l2), ("L3", l3), ("L4", l4), ("L5", l5), ("L6", l6), ("L7", l7), ("L8", l8), ("L9", l9),
          ("L10", l10)]
MUTANTS = [("dip", "L1"), ("free", "L2"), ("glow", "L3"), ("throat", "L4"), ("colour", "L5"), ("gentle", "L6"),
           ("slow", "L7"), ("push", "L8"), ("steady", "L9"),
           ("above", "L10")]


def run():
    good = True
    for k, fn in CHECKS:
        r = fn()
        good = good and bool(r[0])
        print("%s %s  %s" % ("ok  " if r[0] else "FAIL", k, r[1]))
    return good


def mutants():
    global MUT
    fns, good = dict(CHECKS), True
    for m, k in MUTANTS:
        MUT = m
        r = fns[k]()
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
