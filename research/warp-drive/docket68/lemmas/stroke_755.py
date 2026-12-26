#!/usr/bin/env python3
"""stroke_755.py -- item 755: can the whole README go over at one stroke with no bond between its quanta?

M, 755: "look for what takes the whole README across", by "potential energy and wave frequency resonance"; and of 754's
numbers, "what if those numbers represent the tension between t[w]o planes and not necessarily the walls".  The page
is STROKE-755.md.  Own code.  Units: hbar = c = 1; n = 4.14e27 quanta (752); a clock is r_h/c.

  K1 (exact) ALL OVER WITH NO BOND.  Quanta that each go over with the chance T are all over with T^n.  That is nought
     for any plain hill, and it is one when T is one.  How near to one it has to be: 1 - T under 1/n.
  K2 (exact) A TIMED HALF-TURN in step.  Two places of one energy, tied with strength g for the time pi/(2 g): each
     quantum is over for certain, whoever the others are.  Off by a part d in time or strength, (pi d/2)^2 stays
     behind.  So for n of them d has to be under 1e-14.  Out of step by D, the most that gets over is g^2/(g^2 + D^2/4).
  K3 (exact, checked by running it) A SWEPT PASSAGE.  The step between the two places is swept from one side to the
     other while the tie rises and fades: 1 - T = sech^2(pi B tau/2), at B = 2 g.  It asks for no fine timing.  To have
     not one quantum left behind takes B tau of 22.1 for a chance of 99 in 100 (at 21 it is only 69), some ten times
     the time of the half-turn.  [Item 757: the collaboration worked this chance; our first word was "21".]
  K4 (exact, by running it) INSIDE A HOLE THE WAY THROUGH IS A MOMENT.  A wave whose beat changes in time in any way
     keeps |over|^2 - |stirred up|^2 = 1.  Nothing of it can be turned back.  It can only be added to.
  K5 (computed) M'S NUMBERS AS A TENSION BETWEEN TWO PLANES.  The corridor needs the pull 3/(8 pi G5 r^2) for each area.
     A field that gives it is 4 to 22 times heavier than our plane's at strength one, not 10^4 to 10^5.  The walls'
     number is that of a corridor about one smallest length wide.
Run: python3 stroke_755.py   |   --selftest   |   --mutants          (some seconds; numpy, scipy)
"""
import math
import sys

import numpy as np
from scipy.integrate import solve_ivp

sys.dont_write_bytecode = True
N = 4.14e27


def k1(mut):
    plain = 0.95; lg = N * math.log10(plain)
    need = 1 / N if mut != "K1" else 1 / math.sqrt(N)
    left = [math.exp(-N * need * x) for x in (0.01, 1, 100)]
    return lg < -1e25 and left[0] > 0.98 and abs(left[1] - math.exp(-1)) < 1e-9, "T = 0.95: all over with the chance "\
        "10^(%.0e); 1 - T = 1/(100 n), 1/n, 100/n: %.2f, %.2f, %.0e" % (lg, left[0], left[1], left[2])


def two(g, step, t0, t1):
    """a quantum here at t0; the chance that it is still here at t1.  g(t) the tie, step(t) the step between them"""
    def rhs(t, y):
        a, b = y[0] + 1j * y[1], y[2] + 1j * y[3]
        da = -1j * (step(t) / 2 * a + g(t) * b); db = -1j * (g(t) * a - step(t) / 2 * b)
        return [da.real, da.imag, db.real, db.imag]
    y = solve_ivp(rhs, (t0, t1), [1, 0, 0, 0], rtol=1e-11, atol=1e-13, method="DOP853").y[:, -1]
    return y[0] ** 2 + y[1] ** 2


def k2(mut):
    g = 1.0; T = math.pi / (2 * g)
    even = two(lambda t: g, lambda t: 0.0, 0, T)
    d = 1e-3; off = two(lambda t: g, lambda t: 0.0, 0, T * (1 + d))
    want = (math.pi * d / 2) ** 2 if mut != "K2" else (math.pi * d) ** 2
    D = 1.0; best = 1 - min(two(lambda t: g, lambda t: D, 0, x) for x in np.linspace(1.2, 1.6, 41))
    dn = 2 / math.pi / math.sqrt(N)
    return even < 1e-18 and abs(off / want - 1) < 1e-3 and abs(best - 1 / (1 + D * D / 4)) < 1e-3, (
        "in step all of it is over (%.0e left); a part 0.001 too long leaves %.1e; for n quanta the part is %.0e; "
        "out of step by g: %.2f at most" % (even, off, dn, best))


def k3(mut):
    rows = []; ok = True
    for Bt in (1.0, 2.0, 4.0):
        tau = 1.0; B = Bt / tau; g = B / 2
        left = two(lambda t: g / math.cosh(t / tau), lambda t: B * math.tanh(t / tau), -22, 22)
        want = 1 / math.cosh(math.pi * Bt / 2) ** 2 if mut != "K3" else 1 / math.cosh(math.pi * Bt) ** 2
        ok = ok and abs(left - want) < 1e-6 + 1e-3 * want; rows.append("%g: %.1e" % (Bt, left))
    rough = two(lambda t: 1.1 * 2.0 / math.cosh(t), lambda t: 4 * math.tanh(t), -22, 22)
    whole = lambda x: math.exp(N * math.log1p(-1 / math.cosh(math.pi * x / 2) ** 2))
    Bt = math.log(4 * N / -math.log(0.99)) / math.pi
    return ok and abs(whole(Bt) - 0.99) < 1e-6 and abs(whole(21) - 0.69135) < 1e-5 and rough < 5e-3, "left behind "\
        "at B tau = %s; a tie ten in 100 too strong leaves %.0e; all n over: %.0f in 100 at B tau = 21, "\
        "99 in 100 at %.1f" % ("; ".join(rows), rough, 100 * whole(21), Bt)


def k4(mut):
    out = []
    for w in (lambda t: 1 + 3 * math.exp(-t * t), lambda t: 1.5 + math.tanh(3 * t), lambda t: 1 + 0.9 * math.sin(4 * t)
              * math.exp(-t * t / 9)):
        f = (lambda t, y: [y[2], y[3], -w(t) ** 2 * y[0], -w(t) ** 2 * y[1]]) if mut != "K4" else (
            lambda t, y: [y[2], y[3], -w(t) ** 2 * y[0] - 0.1 * y[2], -w(t) ** 2 * y[1] - 0.1 * y[3]])
        a, b = w(-15), w(15)
        y = solve_ivp(f, (-15, 15), [1 / math.sqrt(2 * a), 0, 0, -math.sqrt(a / 2)], rtol=1e-10, atol=1e-12,
                      method="DOP853").y[:, -1]
        u, v = y[0] + 1j * y[1], y[2] + 1j * y[3]
        al = math.sqrt(b / 2) * (u + 1j * v / b); be = math.sqrt(b / 2) * (u - 1j * v / b)
        out.append((abs(al) ** 2, abs(be) ** 2))
    return all(abs(x - y - 1) < 1e-6 for x, y in out) and max(y for _, y in out) > 1e-3, "three beats that change in "\
        "time: over %s, stirred up %s; the difference is 1 each time" % (", ".join("%.4f" % x for x, _ in out),
                                                                   ", ".join("%.4f" % y for _, y in out))


def k5(mut):
    hc, lP = 1.973269804e-16, 1.616255e-35; rows = []
    for ell in (0.667e-9, 10.607e-6):
        l5 = (lP ** 2 * ell) ** (1 / 3); r = 1.52e9 * l5
        pull = (3 / (8 * math.pi * l5 ** 3 * r ** 2)) ** 0.2 * hc
        plane = (3 / (8 * math.pi * l5 ** 3 * ell)) ** 0.25 * hc                      # M^4 = sigma/2, strength one
        rows.append((pull, plane, pull / plane))
    small = []
    for a in (1.53, 6.0):
        l8 = (2 * a ** 3 / 15) ** (1 / 6); s = (12 / (8 * math.pi) * l8 / a) ** (1 / 7) / l8          # in 1/l5
        small.append(math.sqrt(3 / (8 * math.pi) / s ** 5) if mut != "K5" else 1 / s)
    ok = 3 < rows[0][2] < 6 and 15 < rows[1][2] < 30 and 0.3 < small[0] < 0.6 and 1.5 < small[1] < 3
    return ok, (
        "the corridor's pull asks for a field of %.0e and %.0e GeV, %.0f and %.0f times our plane's %.0e and %.0e; "
        "the walls' number is that of a corridor %.1f to %.1f l5 wide" % (
            rows[0][0], rows[1][0], rows[0][2], rows[1][2], rows[0][1], rows[1][1], small[0], small[1]))


CHECKS = [("K1", k1), ("K2", k2), ("K3", k3), ("K4", k4), ("K5", k5)]


def main():
    if "--mutants" in sys.argv:
        ok = 0
        for n, f in CHECKS:
            caught = not f(n)[0]; ok += caught; print("mutant of %-4s %s" % (n, "caught" if caught else "MISSED"))
        print("%d/%d mutants caught" % (ok, len(CHECKS))); return 0 if ok == len(CHECKS) else 1
    rs = [(n, *f(None)) for n, f in CHECKS]
    for n, good, text in rs:
        print(("ok    " if good else "FAIL  ") + "%-4s" % n + text)
    print("stroke_755: %d/%d" % (sum(bool(g) for _, g, _ in rs), len(rs)))
    return 0 if all(g for _, g, _ in rs) else 1


if __name__ == "__main__":
    sys.exit(main())
