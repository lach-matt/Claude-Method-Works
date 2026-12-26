#!/usr/bin/env python3
"""check_750.py -- a skeptic's own sums on LIGHT-750.md and TENSION-750.md.

Read from the record: E = 4.14e27 hbar c/r_h, N = 2.5e28 bits, writes of 3.7e25 to 9.3e28 clocks, the electric line's
draw of 4.3e17 / 2.7e13 N, the hill's top 0.707 hbar c/r_h at an empty hole.  Assumed: five dimensions, Einstein's law.
THE LOCK: a round thin shell of radius 1 between two empty outsides, f_i = 1 - s_i/R^2, s_i the weights in E, q_i =
sqrt(f_i) at the shell.  K(R) = -(8 pi G/3) sigma R is what the shell carries, s = 8 pi G sigma, p = 8 pi G push.
  K1  A light shell that goes by a still thin shell: v' keeps on our side, u' on theirs.  So ds1/q1 = ds2/q2, q1 + q2
      stays, and the shell is pushed inward a little.  Followed from (0, 1) to (1, 0).
  K2  The push it needs: p = sum (1/q + q).  It isn't bounded at the end, nor at the START.  Least: 5/3 of its energy.
  K3  Does it stay put?  Ripples dR grow or not by eta = dp/dsigma: least eta that holds it, and the pace at eta = 1.
      Checked by a run of the shell's own equation of motion.
  K4  A push of at most K times the energy: how much of E gets through before it caves in?
  K5  The hill.  Light must clear the hill at both mouths, and theirs gets it reddened by q2/q1.  How many quanta fit?
  K6  How long the lock takes by position n's clock, if light comes in evenly by ours.
  K7  The draw along the way at ANY still round sphere: (2 E/r)(1 - R'^2 - r R' A').  Throat, cold and warm face, and an
      empty hole, where nothing draws.
  K8  Weight of N bits with the tracks there are, against 'as many as you like'.
  K9  The count of magnetic steps from the electric line's draw, 2 pi/e^2 times as much each; and what they weigh.
Usage: python3 -B check_750.py [--selftest] [--mutants]
"""
import argparse
import math
import sys

import sympy as sp

E, N = 4.14e27, 2.5e28
WRITES = (3.7e25, 2.2e28, 9.3e28)
MUT = None


def k1():
    #  ours: ds^2 = -f dv^2 + 2 dv dR, 1 = f v'^2 - 2 v' R'.  theirs: 1 = f u'^2 + 2 u' R'
    f1, f2, d1, d2 = sp.symbols("f1 f2 d1 d2", positive=True)
    kick1 = ((f1 - d1) / f1 - 1) * sp.sqrt(f1) / 2
    kick2 = (1 - (f2 + d2) / f2) * sp.sqrt(f2) / 2
    if MUT == "kick":
        kick2 = -kick2
    sol = sp.solve(sp.Eq(kick1, kick2), d2)
    ok = len(sol) == 1 and sp.simplify(sol[0] - d1 * sp.sqrt(f2 / f1)) == 0
    s1, s2, n, out = 0.0, 1.0, 400000, 0.0
    for _ in range(n):
        d = 1 / n
        q = math.sqrt(1 - s1 - d / 2)
        o = d * (1 - q) / q
        s1, s2, out = s1 + d, s2 - o, out + o
    ok = ok and abs(out - 1) < 5e-3 and abs(s2) < 5e-3
    return ok, "ds2 = ds1 q2/q1; %.3f E out, theirs left with %.3f; each quantum pushes the throat in by ds1/(2 q1)" % (
        out, s2)


def push(q1, q2):
    return 1 / q1 + q1 + 1 / q2 + q2


def k2():
    r = [(q, push(q, 1 - q) / 3) for q in (1 - 1e-3, 0.9, 0.5, 0.1, 1e-3)]
    if MUT == "easy":
        r = [(q, 0.3) for q, _ in r]
    return min(x for _, x in r) > 1.6 and r[0][1] > 100 and r[-1][1] > 100, "push over energy: " + ", ".join(
        "%.0f at rate %.3g" % (x, q) if x > 10 else "%.2f at rate %.3g" % (x, q) for q, x in r)


def least_eta(q1, q2):
    """K'' < Q'' wanted, K'' = -(2 + 3 eta)(s + p), Q'' = -sum(3 w/q + w^2/q^3), w = 1 - q^2; s = -3(q1 + q2)"""
    sp_ = push(q1, q2) - 3 * (q1 + q2)
    Q2 = sum(3 * (1 - q * q) / q + (1 - q * q)**2 / q**3 for q in (q1, q2))
    return (Q2 / sp_ - 2) / 3, sp_, Q2


def pace(q1, q2, eta):
    _, a, Q2 = least_eta(q1, q2)
    z = (Q2 - (2 + 3 * eta) * a) / (1 / q1 + 1 / q2)
    return math.sqrt(z) if z > 0 else 0.0


def run_shell(q1, q2, eta, d0=1e-6, t=8.0):
    """R'' from K(R), with p = p0 + eta (s - s0) and s' = -3 (s + p)/R; start at rest a little off"""
    w1, w2, s0, p0 = 1 - q1 * q1, 1 - q2 * q2, -3 * (q1 + q2), push(q1, q2)
    R, V, s, h, out = 1 + d0, 0.0, s0 - 3 * (s0 + p0) * d0, 1e-3, []

    def acc(R, V, s):
        p = p0 + eta * (s - s0)
        g1, g2 = math.sqrt(1 - w1 / R**2 + V * V), math.sqrt(1 - w2 / R**2 + V * V)
        #  derivative of g1 + g2 = K, K' = (2 s + 3 p)/3
        return ((2 * s + 3 * p) / 3 - w1 / (R**3 * g1) - w2 / (R**3 * g2)) / (1 / g1 + 1 / g2), -3 * (s + p) / R * V
    for _ in range(int(t / h)):
        a, b = acc(R, V, s)
        Rm, Vm, sm = R + h / 2 * V, V + h / 2 * a, s + h / 2 * b
        a, b = acc(Rm, Vm, sm)
        R, V, s = R + h * Vm, V + h * a, s + h * b
        out.append(abs(R - 1))
        if abs(R - 1) > 1e-2:
            break
    n = len(out)
    return math.log(out[-1] / out[n // 2]) / ((n - 1 - n // 2) * h), max(out)


def k3():
    e = [least_eta(q, 1 - q)[0] for q in (0.5, 0.3, 0.1)]
    g = pace(0.5, 0.5, 1.0)
    got, _ = run_shell(0.5, 0.5, 1.0)
    calm = run_shell(0.5, 0.5, 3.0, t=20.0)[1]
    if MUT == "stiff":
        e = [x - 3 for x in e]
    wide = [(C, least_eta(C / 2, C / 2)) for C in (1.2, 1.5, 1.866)]
    ok = min(e) > 1 and abs(got / g - 1) < 0.03 and calm < 1e-4
    return ok, "holds only for dp/dsigma over %.2f (half way), %.1f, %.0f; at 1 it runs off e-fold in %.2f clocks " \
        "(run: %.2f). Wider, half way: %s" % (*e, 1 / g, 1 / got, ", ".join(
            "sum %.2f %s %.2f" % (C, "over" if x[1] > 0 else "under", x[0]) for C, x in wide))


def k4():
    out = []
    for K in (1.0, 5 / 3, 2.0, 5.0, 100.0):
        z = 3 * K - 1                                                # 1/q1 + 1/q2 = 1/(q1 q2) <= z
        disc = max(0.0, 1 - 4 / z) if 1 - 4 / z > -1e-9 else None
        lo = (1 - math.sqrt(disc)) / 2 if disc is not None else None
        out.append((K, 0.0 if lo is None else (1 - lo**2) - (1 - (1 - lo)**2)))
    if MUT == "soft":
        out[0] = (1.0, 0.5)
    return out[0][1] == 0 and out[1][1] < 1e-6 and out[2][1] < 0.6, "share of E that gets by: " + ", ".join(
        "%.2f at %.3g" % (x, K) for K, x in out)


def top(s, q):
    """light's lowest wave on our plane, V = 2 f/R^2 outside R = 1: far-off energy of the top"""
    return 1 / math.sqrt(2 * s) if s > 0.5 else math.sqrt(2) * q


def k5():
    n, tot, plain, back = 200000, 0.0, 0.0, 0.0
    for i in range(n):
        s1 = (i + 0.5) / n
        q1 = math.sqrt(1 - s1)
        q2 = 1 - q1 if MUT != "grey" else q1
        s2 = 1 - q2 * q2
        need_in, need_out = top(s1, q1), top(s2, q2) * q1 / q2
        tot += 1 / max(need_in, need_out) / n
        plain += math.sqrt(2) / n
        back += (need_out > 1.5 * need_in) / n
    return tot < 0.6 * plain, "quanta that clear both hills: %.2f of what an empty hole of weight E takes; for " \
        "%.0f in 100 of the light theirs is the higher hill by half or more" % (tot / plain, 100 * back)


def k6():
    n = 400000
    x = [math.exp(math.log(1e-28) * (1 - (i + .5) / n)) for i in range(n)]       # s1, spread evenly in its log
    val = sum(s * math.sqrt(1 - s) / (1 - math.sqrt(1 - s)) if s > 1e-12 else 2.0 for s in x) * -math.log(1e-28) / n
    if MUT == "clock":
        val = 1.0
    return val > 50 and abs(val / (2 * math.log(1e28)) - 1) < 0.1, "position n's clock counts %.0f writes for one of " \
        "ours" % val


def k7():
    r, a, G, m, Rp = sp.symbols("r a G m Rp", positive=True)
    unit = 3 * sp.pi * r / (4 * G)
    draw = unit * (1 - Rp**2 - r * Rp * a)
    f = 1 - m**2 / r**2                                              # an empty hole, at any sphere r > m
    empty = sp.simplify(draw.subs({Rp: sp.sqrt(f), a: sp.diff(f, r) / (2 * sp.sqrt(f))}))
    throat = sp.simplify(draw.subs(Rp, 0) - unit)
    if MUT == "price":
        empty = unit
    return empty == 0 and throat == 0, "a throat: 2 E/r; an empty hole: %s at every sphere, its edge too" % empty


def k8():
    free = [2 * N * math.log(2) / (math.pi * T) for T in WRITES]
    have = [3 / math.pi * (N * math.log(2))**2 / (T * n) / E for T, n in zip(WRITES, (15800, 18, 2))]
    if MUT == "tracks":
        have = [h * 1e-20 for h in have]
    return min(have) > 0.05, "with as many tracks as bits %s hbar c/r_h; with the tracks we have %s of E" % (
        ", ".join("%.2g" % q for q in free), ", ".join("%.2f" % q for q in have))


def k9():
    e2 = 4 * math.pi / 137.036
    each = [t * 2 * math.pi / e2 for t in (4.34e17, 2.73e13)]
    need = [3.62e36, 5.94e33]
    n = [a / b for a, b in zip(need, each)]
    if MUT == "stiffplane":
        n = [3.4e13, 3.4e13]
    return 1e17 < n[0] < 1.5e17 and 2.8e18 < n[1] < 3.8e18, "%.1e, %.1e steps before the mouth's bulge; over 15,800: " \
        "%.0e, %.0e" % (*n, *(q / 15800 for q in n))


CHECKS = [("K1", k1), ("K2", k2), ("K3", k3), ("K4", k4), ("K5", k5), ("K6", k6), ("K7", k7), ("K8", k8), ("K9", k9)]
MUTS = [("kick", "K1"), ("easy", "K2"), ("stiff", "K3"), ("soft", "K4"), ("grey", "K5"), ("clock", "K6"),
        ("price", "K7"), ("tracks", "K8"), ("stiffplane", "K9")]


def run():
    good = True
    for n, fn in CHECKS:
        ok, say = fn()
        good &= bool(ok)
        print("%-4s %s  %s" % ("ok" if ok else "FAIL", n, say))
    return good


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--mutants", action="store_true")
    a = ap.parse_args()
    good = run()
    if a.selftest or a.mutants:
        for MUT, n in MUTS:
            r = dict(CHECKS)[n]()
            print("%s  mutant %s at %s" % ("caught" if not r[0] else "MISSED", MUT, n))
            good &= not r[0]
    print("all well" if good else "SOMETHING FAILS")
    sys.exit(0 if good else 1)
