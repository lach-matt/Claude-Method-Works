#!/usr/bin/env python3
"""cold_748.py -- item 748: what keeps both faces cold; and Zeno's paradox at the faces.

M, 748: "Continue, and work out what keeps both faces cold. I also want us to look at the Zeno paradox and how it both
describes and breaks under physics."  The pages are COLD-748.md and ZENO-748.md.  Own code.

Units: the mouth's radius 1, a clock its light time, hbar = c = 1.  Five dimensions, Einstein's equations, round shapes:
ds^2 = -f e^(2h) dt^2 + dx^2/f + R(x)^2 dOmega_3.  E = 3 pi/(8 G5), the hole that just holds the README; natural count
E = 4.14e27.  k is the pull of a face, 1 for an empty hole; cold is k = 0.  l5^3 = G5, the mouth 1.5e9 l5.
  C1 (exact) WHAT STANDS ON THE FACE DECIDES.  k R R' = 1 - (8 pi G5/3) rho R^2 there, rho the energy density on the
     face (h set to nought on it).  And the push along the corridor is -rho there: a pull as strong as the energy.  So a
     face where the way still widens (R' not 0, a pair of faces) is cold just when rho = 3/(8 pi G5 r_h^2).  That is
     energy above nought.  Right at a throat R' = 0: that energy is there whatever the pull is.  A single face with an
     outside on both sides is cold because f touches nought and doesn't cross it.
  C2 (exact) IN ALL IT IS A PULL OF 2 E FOR EACH MOUTH RADIUS along the corridor, the same at both faces and for every
     throat.
  C3 (exact) NOTHING ROUND THE FACE DOES IT.  With empty space at the face, k = 1 by its own clock.  A thin still shell
     outside, whose pressure is no more than its energy, slows it for far clocks by less than 4 times.
  C4 (computed) HOW MUCH THE THINGS WE HAVE GIVE.  Our plane, which runs through the mouth: (4/pi) r_h/l of the need.
     Whole magnetic charges with their lines through it: 2.2e13.  Strings of the pull 1/l5^2: 2.4 for each l5 in the
     mouth's radius, 3.5e9 in all.
  C5 (exact, at a fixed throat) ONE QUANTUM OF LIGHT WARMS IT: k = sqrt(D) for the share D of E.
  C6 (exact, where no energy is below nought) A COLD FACE CAN'T TAKE ENERGY IN AND KEEP ITS SIZE.  What it takes in stays
     as weight, and only a face with a pull gives any back, as glow.  At the balance of today's write that pull is 1.
     So with the README going through, either the mouth grows, or as much energy below nought goes in with the light.
  C7 (computed; the pace an estimate) SIDE AND WHOLE (749).  The balance has to be right to a share (60/T)^2 of E.  In
     equal steps that is 4e47 to 2e54 of them.  One face has room for 2.5e28 bits, but that is no cap on what a holder
     is made of: it needn't live on the face.  Pairs with one bit from each side there are 6e56, and at any time only
     2.5e28 of them.  Smallest cells of space and time in the room of 747: 1.3e47.  What rules pieces out is the pace.  A
     step that small takes 1e20 clocks or more to tell, and the README brings its quanta at a dozen a clock to one in 15.
  C8 (exact near the face) A FLATTER FACE TAKES A QUANTUM BETTER.  Where f goes as the p-th power of the width, a share D
     gives k = (p/2) D^(1 - 1/p).  For p = 2 one quantum is far too much.  From p = 9 it does no harm in the shortest
     write; in the longest no p is enough.  The whole README, D about 1, is too much for any p.
  C9 (exact near the face) A MOUTH THAT GROWS ISN'T COLD EITHER.  A face of the p-th power, a x^p/2 near it, that moves
     out at the rate s parts light as if it had the pull p s/x0, x0 = (2 s/a)^(1/p).  For p = 2 that is sqrt(2 a s) (743,
     H12).  Growing by 0.22 of its radius over a write (1 E, strings) it spoils the way out unless p is some 26 to 32
     or more.
  Z1 (exact) ZENO AT A FACE WITH A PULL.  By our clock the way left shrinks by the same share each clock, without end.
     By the traveller's own the steps add up to a finite time: Zeno's sum.
  Z2 (exact) ZENO AT A COLD FACE.  By our clock the way left goes as 1/t.  By a ruler the face is endlessly far.  One who
     only drifts never arrives by their own clock either.  One who falls does.
  Z3 (computed) THE HALVES STOP.  From the mouth's radius to l5 there are 30.5 halvings, 21 clocks at a face with a pull.
  Z4 (computed) A WATCH IS A MIRROR.  A wave asked "are you past yet?" more and more often is turned back.
"""
import argparse
import cmath
import math
import sys

import sympy as sp

MUT = None
E_NAT = 4.14e27
L5 = 1 / 1.5e9


def einstein_at_face():
    """the tt part of Einstein's equations for the general round shape, worked from the metric"""
    t, x, a, b, c = sp.symbols("t x a b c")
    f, h, R = (sp.Function(n)(x) for n in ("f", "h", "R"))
    X = [t, x, a, b, c]
    g = sp.diag(-f * sp.exp(2 * h), 1 / f, R**2, R**2 * sp.sin(a) ** 2, R**2 * sp.sin(a) ** 2 * sp.sin(b) ** 2)
    gi = g.inv()
    G = [[[sum(gi[i, m] * (sp.diff(g[m, j], X[k]) + sp.diff(g[m, k], X[j]) - sp.diff(g[j, k], X[m]))
               for m in range(5)) / 2 for k in range(5)] for j in range(5)] for i in range(5)]

    def ric(j, k):
        s = 0
        for i in range(5):
            s += sp.diff(G[i][j][k], X[i]) - sp.diff(G[i][j][i], X[k])
            s += sum(G[i][i][m] * G[m][j][k] - G[i][k][m] * G[m][j][i] for m in range(5))
        return sp.simplify(s)
    d = [ric(i, i) for i in range(5)]
    S = sp.simplify(sum(gi[i, i] * d[i] for i in range(5)))
    return x, f, h, R, sp.simplify(gi[0, 0] * d[0] - S / 2), sp.simplify(gi[1, 1] * d[1] - S / 2)


def c1():
    x, f, h, R, Gt, Gx = einstein_at_face()
    F1, R0, R1 = sp.symbols("F1 R0 R1", positive=True)
    at = lambda e: sp.simplify(e.subs(sp.diff(f, x, 2), 0).subs(sp.diff(f, x), F1).subs(sp.diff(R, x), R1).subs(
        R, R0).subs(f, 0))
    rho, push = -at(sp.expand(Gt)), at(sp.expand(Gx))               # each over 8 pi G5
    k = F1 / 2
    lean = 3 if MUT != "count" else 2
    ok = sp.simplify(k * R0 * R1 - (1 - rho * R0**2 / lean)) == 0 and sp.simplify(rho + push) == 0
    return ok, "k R R' = 1 - (8 pi G5/3) rho R^2; the push along it is -rho"


def c2():
    G, r = sp.symbols("G r", positive=True)
    rho = 3 / (8 * sp.pi * G * r**2)
    area = 2 * sp.pi**2 * r**3 if MUT != "area" else 4 * sp.pi * r**2
    E = 3 * sp.pi * r**2 / (8 * G)
    n = sp.simplify(rho * area * r / E)
    newton = [2 * 1.54e19 / 8.5e-18, 2 * 6.1e17 / 2.1e-16]
    return n == 2, "pull along the corridor: %s E for each mouth radius, %.1e and %.1e newtons" % (n, *newton)


def c3():
    so, si = sp.symbols("so si", positive=True)
    # 8 pi G5 R s = 3 (si - so); 8 pi G5 R p = -2 (si - so) + (1 - so^2)/so - (1 - si^2)/si
    lean = 2 if MUT != "shell" else 1
    ratio = sp.simplify((-lean * (si - so) + (1 - so**2) / so - (1 - si**2) / si) / (3 * (si - so)))
    ok = sp.simplify(ratio - (1 / (so * si) - 1) / 3) == 0          # p <= s: so si >= 1/4, and so/si >= 1/4
    worst = min(max(0.25 / q, 1e-9) / q for q in [i / 1000 for i in range(501, 1001)])
    return ok and abs(worst - 0.25) < 1e-9, "p/s = (1/(s_out s_in) - 1)/3; the pull is slowed %.2f times at the most" % (
        1 / worst)


def c4():
    al = 1 / 137.036
    need = 2 * E_NAT                                                # the pull, in hbar c/r_h^2
    if MUT == "need":
        need = E_NAT / 2
    n = math.sqrt(8 * al * need)                                    # the lines' pull is n^2/(8 alpha r^2)
    strings = 3 * math.pi / 4 / L5
    plane = [4 / math.pi * 8.5e-18 / 0.667e-9, 4 / math.pi * 2.1e-16 / 10.607e-6]
    ok = 2.1e13 < n < 2.3e13 and 3.4e9 < strings < 3.7e9 and abs(need * L5**2 / strings - 1) < 0.1
    say = "plane %.1e and %.1e of it; %.1e magnetic charges; %.1e strings, %.2f for each l5"
    return ok, say % (plane[0], plane[1], n, strings, 3 * math.pi / 4)


def c5():
    D, x = sp.symbols("D x", positive=True)
    m = 1 + D if MUT != "light" else 1 + D**2
    f = 1 - m / (x**2 + 1)
    k = sp.simplify((sp.diff(f, x) / 2).subs(x, sp.sqrt(m - 1)))
    return sp.limit(k / sp.sqrt(D), D, 0) == 1, "k = sqrt(D) for small D; one quantum %.1e" % math.sqrt(1 / E_NAT)


def c6():
    """the balance: what comes in at the rate P stays unless glow takes it out, dD/dt = P - g k^4, k^2 = D near cold"""
    P, g = 1e-3, 1e-2
    D = 0.0
    glow = (lambda k: g * k**4) if MUT != "coldglow" else (lambda k: P)
    for _ in range(200000):
        D += 0.05 * (P - glow(math.sqrt(D)))
    k = math.sqrt(D)
    return abs(k / (P / g) ** 0.25 - 1) < 1e-2, "fed steadily, it warms till its glow is the feed: k = %.3f here" % k


def c7():
    N, q = 2.5e28, 1.52034e9                                        # bits of a face; the mouth in l5
    Ts = (3.7e25, 9.3e28)
    n = [(T / 60.0) ** 2 for T in Ts]
    pairs, cells = N * N, math.pi**2 / 2 * q**5 * math.pi           # a ball of the mouth's size, for pi clocks
    tell = [k / E_NAT if MUT != "pace" else 1e-3 for k in n]        # a step of energy E/n takes n/E clocks to tell
    comes = [T / E_NAT * (0.65 * 13 if T == Ts[0] else 0.65) for T in Ts]                # clocks from quantum to quantum
    ok = n[0] > 1e47 and n[1] < pairs and 1e47 < cells < 2e47 and all(t > 1e15 * c for t, c in zip(tell, comes))
    say = "steps %.0e to %.0e; pairs %.0e; cells %.1e; to tell a step %.0e to %.0e clocks, a quantum every %.2f to %.0f"
    return ok, say % (
        n[0], n[1], pairs, cells, tell[0], tell[1], comes[0], comes[1])


def c8():
    D = 1 / E_NAT
    k = lambda p: p / 2 * D ** (1 - 1 / p) if MUT != "steep" else p / 2 * D ** (1 / p)
    first = {T: next((p for p in range(2, 4000) if k(p) * T < 60), None) for T in (4e25, 9e28)}
    # the rule against a sum: f = u^p - D
    p, d = 5, 1e-6
    u = d ** (1 / p)
    ok = abs((p * u ** (p - 1) / 2) / (p / 2 * d ** (1 - 1 / p)) - 1) < 1e-12
    ok = ok and first[4e25] == 9 and first[9e28] is None
    return ok, "first p that takes one quantum: %s in the shortest write, %s in the longest" % (
        first[4e25], first[9e28])


def c9():
    rate = lambda p, s, a=2.0: p * s / (2 * s / a) ** (1 / p) if MUT != "still" else p * s
    a, s, p = 4.0, 1e-4, 2                                          # against a run: two rays beside the balance point
    x0 = (2 * s / a) ** 0.5
    d, h = 1e-9, 0.05
    for _ in range(4000):
        q = x0 + d
        d += h * (a * q * q / 2 - s)
    run_ = math.log(d / 1e-9) / 200
    ok = abs(run_ / rate(p, s, a) - 1) < 0.01
    need = [next((p for p in range(2, 200) if rate(p, 0.22 / T) * T < 60), 0) for T in (4e25, 9e28)]
    two = [rate(2, 0.22 / T) for T in (4e25, 9e28)]
    ok = ok and 20 <= need[0] <= 40 and all(k * T > 1e10 for k, T in zip(two, (4e25, 9e28)))
    return ok, "growing: k = %.0e to %.0e at p = 2; flat enough from p = %s (shortest), %s (longest write)" % (
        two[1], two[0], need[0], need[1] or "none")


def fall(kind, e, t_end, n=40000):
    """steps of a runner going in at x > 0 to the face, by the far clock: place and own time"""
    w2 = 1.0 if kind == "cold" else 0.0
    f = lambda x: 1 - 1 / (x * x + w2) if w2 else 1 - 1 / (x * x)
    x, own, t, out = (2.0, 0.0, 0.0, [])
    dt = t_end / n
    for i in range(n):
        q = f(x)
        v = lambda y: -f(y) * math.sqrt(max(0.0, e * e - f(y))) / e
        k1 = v(x)
        k2 = v(x + dt * k1 / 2)
        x += dt * k2
        own += dt * q / e
        t += dt
        if (i + 1) % (n // 10) == 0:
            out.append((t, x - (0.0 if w2 else 1.0), own))
    return out


def z1():
    s = fall("pull", 1.0, 13.0)
    rate = -math.log(s[-1][1] / s[-3][1]) / (s[-1][0] - s[-3][0])
    # the way left in R goes as e^(-2 k t), by the ruler as e^(-k t)
    want = 1.0 if MUT == "slow" else 2.0
    tail = s[-1][2] - s[-3][2]
    return abs(rate - want) < 0.02 and s[-1][2] < 3.0 and tail < 1e-6, (
        "the way left falls e^2-fold a clock in width, e-fold by the ruler; own time stops at %.3f clocks" % s[-1][2])


def z2():
    s = fall("cold", 1.0, 4000.0)
    prod = [t * x for t, x, _ in s[-3:]]
    ok = abs(prod[-1] / prod[0] - 1) < 0.02 and s[-1][2] < 5
    # one who drifts, e -> 0, between two cold faces: own time as the ends are neared
    room = lambda c: sum(math.sqrt(1 + y + y * y) / y for y in [c + (0.3 - c) * (i + 0.5) / 3000 for i in range(3000)]
                         ) * (0.3 - c) / 3000
    r = [room(c) for c in (1e-2, 1e-3)]
    grows = r[1] - r[0] > 1.5 if MUT != "arrives" else r[1] - r[0] < 0.1
    return ok and grows, "way left times the time: %.3f, %.3f; own time %.2f; the drifter's %.1f, then %.1f, ..." % (
        prod[0], prod[-1], s[-1][2], r[0], r[1])


def z3():
    n = math.log2(1 / L5) if MUT != "tenths" else math.log10(1 / L5)
    return abs(n - 30.5) < 0.1, "%.1f halvings, %.1f clocks; colours doubled after 64 clocks, %.0f halvings" % (
        n, math.log(1 / L5), 64 / math.log(2))


def watch(looks, steps=1600, n=320):
    """a packet on a ring of sites, sent at a line; after every steps/looks steps whatever is past it is taken away"""
    psi = [cmath.exp(-((j - 90) / 16.0) ** 2 + 1j * 0.9 * j) for j in range(n)]
    norm = math.sqrt(sum(abs(p) ** 2 for p in psi))
    psi = [p / norm for p in psi]
    line, dt, gone = 180, 0.1, 0.0
    a = 0.5j * dt / 2
    for s in range(1, steps + 1):
        for off in (0, 1, 0):                                       # split step: pairs of neighbours, exactly
            g = dt / 2 if off == 0 else dt
            cs, sn = math.cos(g * 0.5), 1j * math.sin(g * 0.5)
            for j in range(off, n - 1, 2):
                p, q = psi[j], psi[j + 1]
                psi[j], psi[j + 1] = cs * p + sn * q, sn * p + cs * q
        if looks and s % (steps // looks) == 0:
            gone += sum(abs(p) ** 2 for p in psi[line:])
            psi = psi[:line] + [0j] * (n - line)
    back = sum(abs(p) ** 2 for p in psi[:line])
    return back, gone


def z4():
    few, many = watch(16)[0], watch(1600)[0]
    if MUT == "blind":
        many = few
    return few < 0.2 and many > 0.5, "turned back: %.2f with 16 looks, %.2f with 1600" % (few, many)


CHECKS = [("C1", c1), ("C2", c2), ("C3", c3), ("C4", c4), ("C5", c5), ("C6", c6),
          ("C7", c7), ("C8", c8), ("C9", c9), ("Z1", z1), ("Z2", z2), ("Z3", z3), ("Z4", z4)]
MUTANTS = [("count", "C1"), ("area", "C2"), ("shell", "C3"), ("need", "C4"), ("light", "C5"),
           ("coldglow", "C6"), ("pace", "C7"), ("steep", "C8"), ("still", "C9"), ("slow", "Z1"),
           ("arrives", "Z2"), ("tenths", "Z3"), ("blind", "Z4")]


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
