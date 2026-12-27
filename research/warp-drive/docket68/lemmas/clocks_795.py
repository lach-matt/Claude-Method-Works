#!/usr/bin/env python3
"""clocks_795.py -- when did it come out?  Item 795, seen from position n.  Page: CLOCKS-795.md.

Own code from the laws; nothing of the record's scripts is imported.  Units: the hole's radius c = 1, a clock = 1, five
dimensions, f = 1 - 1/r^2, r* = r + ln((r-1)/(r+1))/2.  Labels: v = t + r* of light going in, u = t - r* of light
coming out; "passage A" means u = v + A (A = 0: as straight through the middle of empty space).
  exact:    T1, T2 (the still slices, the sphere), T4 (exact energy, a toy that shows it), T6 (the joins), T9 (hop and
            delay are one number), T10, T11 (order of events), T14, T15
  computed: T3, T5, T7, T8 (light and free fall from the white face into the black one), T12, T13
  READ:     N = 2.5e28 bits, l5 = c/1.52e9, a = 8.5e-18 and 2.1e-16 m, writes 3.7e25, 2.2e28, 9.3e28 clocks (record);
            planes 1.2 to 2.0 c apart, field at the face to 1.4 (CORE-792 C8); the loop number of 1611.04336, eq. 33
  assumed:  Einstein's law outside, a round hole, c = a, the README's light as thin light; every sewing is by hand
Closed here: how shares are found or read, coupled sides, states of light that keep a face quiet.
Run: python3 clocks_795.py [--selftest | --mutants]
"""
import math
import random
import sys
import time

import numpy as np
import sympy as sp
from scipy.integrate import quad
from scipy.optimize import brentq

HB, CL, GN, EV = 1.054571817e-34, 299792458.0, 6.674e-11, 1.602176634e-19
N, L5 = 2.5e28, 1 / 1.52e9
A_M = (8.5e-18, 2.1e-16)
WR = ((3.7e25, 1), (2.2e28, 0), (9.3e28, 1))                 # clocks, which mouth
K = 3 * N * math.log(2) / (4 * math.pi)                      # E a/(hbar c): E = (3/2) T N ln 2, T = hbar c/(2 pi a)
MUT = None


def m(k):
    return MUT == k


def near(x, y, tol):
    return abs(x - y) <= tol * abs(y)


def rs(r):
    return r + 0.5 * math.log((r - 1) / (r + 1))


def rs_h(rho):
    """r* at a ruler's height rho above the face, rho small"""
    return 1 + math.log(rho / 2)


# ------------------------------------------------------------------------------------------------- the still slices
def t1():
    r, t, X, T = sp.symbols("r t X T", positive=True)
    k = sp.Rational(1, 2) if m("T1") else 1                  # mutant: the pace of a hole of four dimensions
    f = 1 - 1 / r**2
    rst = r + sp.log((r - 1) / (r + 1)) / 2
    F = f * sp.exp(-2 * k * rst) / k**2                      # ds^2 = F (dX^2 - dT^2) + r^2 dO
    at = sp.limit(sp.powsimp(F.rewrite(sp.exp), force=True), r, 1, "+")
    tt = sp.symbols("tt", real=True)
    Xo, To = sp.exp(rst) * sp.cosh(tt), sp.exp(rst) * sp.sinh(tt)
    line = sp.simplify(To / Xo - sp.tanh(tt)) == 0           # each reading: a straight line through X = T = 0
    # the still shift, X -> X ch + T sh: only X = T = 0 stays where it is, for every shift
    s = sp.symbols("s", positive=True)
    M = sp.Matrix([[sp.cosh(s), sp.sinh(s)], [sp.sinh(s), sp.cosh(s)]])
    fixed = sp.simplify((M - sp.eye(2)).det().rewrite(sp.exp)) != 0
    empty = [sp.simplify(e) for e in (sp.diff(f, r, 2) + 3 * sp.diff(f, r) / r, 2 * (1 - f) - r * sp.diff(f, r))]
    ok = line and fixed and empty == [0, 0] and at.is_finite and sp.simplify(at - 4 * sp.exp(-2)) == 0
    return bool(ok), "each reading t is the line T = X tanh t; all meet in one sphere, smooth there (F = %s)" % at


def t2():
    rng = random.Random(1)
    ok, inside = True, 0
    for _ in range(4000):
        t, x = rng.uniform(-60, 60), rng.uniform(-30, 30)
        U, V = -math.exp(x - t), math.exp(x + t)             # our outside: r* = x
        if m("T2"):
            U = -U                                           # mutant: events inside taken for outside ones
        ok &= U * V < 0                                      # apart from the sphere in place, never before or after it
        b = rng.uniform(-0.999, 0.999)                       # a body through the sphere, dX/dT = b
        ok &= (-1 - b * -1) * (-1 + b * -1) > 0 and (-1 - b * -1) < 0
        inside += (1 - b) > 0 and (1 + b) > 0
    first = min(math.exp(v) for v in (-60, 0, 60)) > 0       # light sent in at a finite reading passes at V > 0
    return ok and first and inside == 4000, \
        "no outside event lies before or after the sphere; a body on it came from the white inside, goes to the black"


def t3():
    s = 1.0 if m("T3") else 0.5                              # mutant: the logarithm of four dimensions
    R = lambda r: r + s * math.log((r - 1) / (r + 1))
    d = 1e-6                                                 # check the ruler's law against the sum itself
    r0 = 1 / math.sqrt(1 - d * d / (1 + d * d))
    climb = R(3) - rs_h(L5)
    ok = abs(R(r0) - rs_h(d)) < 1e-3 and near(climb, 23.5, 3e-3) and near(-math.log(L5), 21.1, 3e-3)
    sec = [2 * climb * a / CL for a in A_M]
    return ok, "from one least length to 3 c %.1f clocks; in and out by a turn there %.1f: %.1e, %.1e s" % (
        climb, 2 * climb, *sec)


# ------------------------------------------------------------------------------------------- sharp energy, no moment
def t4():
    """two quanta; the sum of their energies made exact.  Mean moment: even over all; the way between them: kept"""
    n = 128
    w = np.arange(n)
    g = np.exp(-(w - 40.0) ** 2 / (2 * 8.0**2))
    gap = 17
    A = np.outer(g, g * np.exp(2j * math.pi * w * gap / n))
    I, J = np.meshgrid(w, w, indexing="ij")
    keep = (I - J == 0) if m("T4") else (I + J == 80)        # mutant: the difference made exact instead
    out = []
    for B in (A, A * keep):
        P = np.abs(np.fft.fft2(B)) ** 2
        P /= P.sum()
        rel = np.array([sum(P[i, (i + d) % n] for i in range(n)) for d in range(n)])
        out.append((P.sum(axis=1), rel))
    flat = out[1][0].max() / out[1][0].min()
    was = out[0][0].max()
    peak, top = int(np.argmax(out[1][1])), out[1][1].max() / out[0][1].max()
    same = int(np.argmax(out[0][1]))
    ok = abs(flat - 1) < 1e-9 and was > 5 / n and peak == same and top > 0.95
    return ok, "sum exact: every moment as likely as the next (%.6f), where one had stood out %.0f times; the gap " \
        "between the two stays" % (flat, was * n)


def t5():
    clock = 0.5 / K
    bit = (2 / 3) / N * (math.log(2) if m("T5") else 1)      # E goes as N^(2/3); mutant: a nat for a bit
    per_bit = clock / bit
    one = 0.5 / 1.03
    free = 0.5 * math.sqrt(K / 1.03) / K
    ev = [HB * CL / (2 * a) / EV / 1e9 for a in A_M]
    E = [K * HB * CL / a for a in A_M]
    ok = near(clock, 1.2e-28, 0.02) and near(per_bit, math.pi / math.log(2), 1e-9) and near(E[0], 1.54e19, 0.01) \
        and near(E[1], 6.2e17, 0.02)
    return ok, "one clock: %.2e E = %.1f, %.2f GeV; one write: %s E; one bit of E: %.2f clocks; a quantum: %.2f of " \
        "its own; loose quanta: %.1e E" % (clock, *ev, ", ".join("%.1e" % (clock / w) for w, _ in WR), per_bit, one,
                                           free)


# ------------------------------------------------------------------------------------------------ joins and their order
def t6():
    V, k, s = sp.symbols("V k s", positive=True)
    mirror, kept = -k * V, (-k * V if m("T6") else -k / V)   # white face's V as set by the black one's
    lam = sp.exp(s)
    # the still shift: V -> lam V here, V -> lam V there (one flow of the drawn hole) or, for clocks that both run up,
    # V_theirs -> V_theirs/lam
    st1 = sp.simplify(mirror.subs(V, lam * V) - lam * mirror) == 0
    st2 = sp.simplify(kept.subs(V, lam * V) - kept / lam) == 0
    cone1, cone2 = sp.diff(mirror, V), sp.diff(kept, V)      # sign: does "later along the face" stay later?
    u1 = -sp.log(-mirror)
    u2 = -sp.log(-kept)
    o1 = sp.simplify(sp.diff(u1, V) * V)                     # du/dv
    o2 = sp.simplify(sp.diff(u2, V) * V)
    ok = st1 and st2 and cone1.is_negative and cone2.is_positive and (o1, o2) == (-1, 1)
    return bool(ok), "mirror: du/dv = %s, later turns to earlier along the face; kept: du/dv = %s, cones fit" % (
        o1, o2)


def hop(rt):
    """light out of the white face, turning at rt, into the black one: (v in - u out, angle gone round)"""
    D, b2 = rt - 1, rt**4 / (rt * rt - 1)

    def q(s):
        r = rt - D * s * s
        return r, math.sqrt((rt + r) * D * (rt * rt / (rt * rt - 1) - r * r)) / r**2
    ft = lambda s: b2 / q(s)[0] ** 2 / (q(s)[1] * (1 + s * q(s)[1])) * 2 * D
    fp = lambda s: math.sqrt(b2) / (q(s)[0] ** 2 * q(s)[1]) * 2 * D
    top = 0 if m("T7") else rs(rt)                           # mutant: the turn's own depth left out
    return 2 * (top + quad(ft, 0, 1, limit=300)[0]), 2 * quad(fp, 0, 1, limit=300)[0]


def at_angle(deg):
    x = brentq(lambda y: hop(1 + math.exp(y))[1] - math.radians(deg), -25, math.log(0.4142))
    return hop(1 + math.exp(x))[0]


def t7():
    g = [at_angle(d) for d in (0.5, 1.6, 5, 10)]
    try:
        zero = math.degrees(hop(brentq(lambda x: hop(x)[0], 1.0001, 1.41))[1])
    except ValueError:
        zero = float("nan")
    # planes 1.2 to 2.0 c apart meet the face at 22 to 49 degrees from the middle (CORE-792, C8)
    lat = [math.degrees(math.acos(math.sqrt(p / 1.4))) for p in (1.2, 0.6)]
    far = [at_angle(2 * x) for x in lat]
    ok = near(g[2], -4.26, 0.01) and near(g[0], -8.87, 0.01) and near(zero, 38.5, 5e-3) and far[0] > 0.2
    return ok, "hops of 0.5, 1.6, 5, 10 degrees come in %.1f, %.1f, %.1f, %.1f clocks before they left; nought at " \
        "%.1f; from plane to plane (%.0f to %.0f) %.1f to %.1f after" % (*[-x for x in g], zero, 2 * lat[0],
                                                                       2 * lat[1], *far)


def fall(e2, dim=5):
    """free fall straight out of the white face and back into the black one: (v in - u out, own time)"""
    e = math.sqrt(e2)
    if dim == 5:
        rm = 1 / math.sqrt(1 - e2)
        q = lambda r: math.sqrt((rm + r)) / (r * rm)
        top = rs(rm)
    else:
        rm = 1 / (1 - e2)
        q = lambda r: 1 / math.sqrt(r * rm)
        top = rm + math.log(rm - 1)
    D = rm - 1
    I = lambda s: 2 * math.sqrt(D) / ((e + s * math.sqrt(D) * q(rm - D * s * s)) * q(rm - D * s * s))
    J = lambda s: 2 * math.sqrt(D) / q(rm - D * s * s)
    return 2 * (top + quad(I, 0, 1)[0]), 2 * quad(J, 0, 1)[0]


def t8():
    e5 = brentq(lambda x: fall(x)[0], 1e-3, 0.99)
    e4 = brentq(lambda x: fall(x, 4)[0] - 2, 1e-3, 0.99)     # their clocks count from r - r0, so 2 r0 in ours
    G = lambda b, k: 1 / b - math.log(b + 1) + math.log(4) + (1 + 3 * b) / (2 * b**1.5) * (
        math.pi / 2 - math.atan((b - 1) / (k * math.sqrt(b))))
    k = 1 if m("T8") else 2                                  # mutant: their eq. 33 as printed
    b = brentq(lambda y: G(y, k), 2, 20)
    printed = math.sqrt(1 + brentq(lambda y: G(y, 1), 2, 20))
    ok = near(math.sqrt(1 + b), 1 / math.sqrt(e4), 1e-6) and near(printed, 2.5666, 1e-4)
    return ok, "a closed free fall: rest over energy %.3f in five dimensions, %.2f clocks of its own each hop; in " \
        "four %.4f, where print has %.4f (a 2 lost in its eq. 33)" % (1 / math.sqrt(e5), fall(e5)[1],
                                                                    1 / math.sqrt(e4), printed)


def t9():
    """straight up and down by light to height rho gains 2|r*|; a turn at rho delays by 2|r*|: the same number"""
    ok, rows = True, []
    for A in (0.0, 5.0, 41.7, 200.0):
        rho = 2 * math.exp(-1 - A / 2)                       # the height whose turn delays by A
        low, high = 2 * rs_h(rho / 3), 2 * rs_h(rho * (1 / 9 if m("T9") else 3))   # mutant: a lower hop called higher
        ok &= A + low < 0 < A + high
        rows.append(rho)
    d = -2 * rs_h(L5)
    return ok and near(d, 41.7, 2e-3), \
        "a passage of any finite length on a still face leaves loops, by hops lower than a turn of that delay; at " \
        "one least length %.1f clocks" % d


def around(r1=3.0):
    """light from r1 round the hole to the opposite r1"""
    def one(rt):
        D, b2 = r1 - rt, rt**4 / (rt * rt - 1)
        r = lambda s: rt + D * s * s
        W = lambda x: math.sqrt((x * x - rt * rt) * (x * x - rt * rt / (rt * rt - 1))) / x**2
        T = quad(lambda s: 2 * D * s / ((1 - 1 / r(s) ** 2) * W(r(s))), 1e-9, 1, limit=200)[0]
        P = quad(lambda s: 2 * D * s * math.sqrt(b2) / (r(s) ** 2 * W(r(s))), 1e-9, 1, limit=200)[0]
        return 2 * T, 2 * P
    return one(brentq(lambda x: one(x)[1] - math.pi, 1.4143, 2.9))[0]


def t10():
    """one bulk, their reading minus ours: u = 2 mid - v"""
    way = around()
    rng = random.Random(3)
    hit = [0, 0]
    for held in (0, 1):
        for _ in range(4000):
            mid = rng.uniform(-50, 50)
            last = mid if held and not m("T10") else mid + 200        # mutant: held, but it goes on taking in
            v = rng.uniform(mid - 200, last)
            back = 2 * mid - v - rs(3) + 2 * rs(3) + way     # out at 3 c at t = u + r*, then round to us
            hit[held] += back < v - rs(3)                    # before it left 3 c on our side
    return hit[0] > 1000 and hit[1] == 0, \
        "a still mirror in one bulk hands us %d of 4000 before we sent them (round the hole: %.1f clocks); black " \
        "till the middle, white after: %d" % (hit[0], way, hit[1])


def t11():
    """two skies, one corridor over and one back; each takes things in during a window; try all orders"""
    rng = random.Random(5)
    n = {"both stand, mirror": 0, "same order in both skies": 0, "one at a time, orders crossed": 0}
    for _ in range(3000):
        T, B1, B2 = 50.0, rng.uniform(-20, 20), rng.uniform(-20, 20)
        v = rng.uniform(0, T)
        u = B1 - v                                           # out in their sky
        w = u + rng.uniform(0, 200)                          # waits there, then goes in at the second
        back = B2 - w
        n["both stand, mirror"] += back < v
        for key in ("same order in both skies", "one at a time, orders crossed"):
            u = rng.uniform(0, 50)                           # any passage at all, within its window
            w = rng.uniform(50, 100)                         # the return goes in after all has come out over there
            late = key[0] == "s" and not m("T11")            # mutant: the order in our sky isn't asked
            back = rng.uniform(T, 2 * T) if late else rng.uniform(-T, 0)
            n[key] += back < v
    return n["both stand, mirror"] > 1000 and n["same order in both skies"] == 0 and \
        n["one at a time, orders crossed"] == 3000, "back before leaving, of 3000: " + "; ".join(
            "%s %d" % kv for kv in n.items())


# ------------------------------------------------------------------------------------- what stood there; what picks it
def t12():
    # a lump d in at v and light out at u meet where r* = (v - u)/2; there f = 4 e^-2 e^-(u - v); shut when d/E = f
    f = lambda g: 4 * math.exp(-2 - g * (0.5 if m("T12") else 1))      # mutant: half the squeezing
    d = 1.03 / K
    g = brentq(lambda x: f(x) - d, 0, 300)
    r = brentq(lambda y: rs(1 + math.exp(y)) + 5.0, -30, 0)            # check f against the sum itself at g = 10
    ok = near(1 - 1 / (1 + math.exp(r)) ** 2, f(10), 1e-3) and 62 < g < 64
    M = [K * HB / (a * CL) for a in A_M]
    pull = [GN * x for x in M]
    drop = [math.pi / 2 / math.sqrt(2 * p) / 3600 for p in pull]
    year = [(3.156e7 * 2 * math.sqrt(2 * p) / math.pi) ** (2 / 3) for p in pull]
    return ok, "one quantum that waits shuts it after %.0f clocks; %.0f, %.1f kg; at a metre %.1e, %.1e m/s2; from a " \
        "metre in %.1f, %.1f h; a year clears %.0f, %.0f m; a hair open it takes %.0e quanta at once" % (
            g, *M, *pull, *drop, *year, L5**2 / d)


def t13():
    chance = N * math.log10(2)
    bits = [w / N for w, _ in WR]
    note = [HB / 2 / t / EV for t in (A_M[0] / CL, A_M[1] / CL, 1.0)]
    flash = [1.9e-17 * CL / a for a in A_M]
    ok = near(chance, 7.5e27, 0.01) and near(note[0], 1.16e10, 0.01) and near(note[2], 3.3e-16, 0.01)
    if m("T13"):
        ok = near(HB / 2 / (A_M[1] / CL) / EV, note[0], 0.01)          # mutant: the large mouth's clock for the small
    return ok, "chance throws it out 1 time in 10^%.1e; a bit takes %s clocks; a note to one clock %.1f, %.2f GeV, " \
        "to a second %.1e eV; our sharpest flash %.0e, %.0e clocks" % (chance, ", ".join("%.4f" % b for b in bits),
                                                                    note[0] / 1e9, note[1] / 1e9, note[2], *flash)


def t14():
    g = sp.Rational(1, 2)                                    # d(n): their gravity over ours
    pace = sp.sqrt(g) if not m("T14") else g                 # mutant: the pace taken as the strength itself
    E, T = 1 / pace, pace                                    # a reading of energy; of a time
    ok = sp.simplify(E * T) == 1 and near(float(T), 0.7071, 1e-3)
    return bool(ok), "d(n), one still bulk: a time reads %.2f, E reads %.2f, E times moment the same; c(n): 1, 1, 1" % (
        float(T), float(E))


def t15():
    """held for D clocks beyond the bare way = turned at the height 2 e^(-1 - D/2)"""
    top = -2 * rs_h(L5)
    exps = [(w / 2 + 1) / math.log(10) for w, _ in WR]
    share = [top / w for w, _ in WR]
    r0 = 1 + 1e-9
    law = 2 * math.exp(-1 + rs(r0) * (2 if m("T15") else 1))           # mutant: one way for two
    ok = near(law, math.sqrt(2e-9), 1e-3) and near(top, 41.7, 2e-3)
    return ok, "with no inside, no longer than %.1f clocks above a least length; for a whole write 10^-%.0e c; so at " \
        "most %.0e of the README is under way at once" % (top, exps[0], max(share))


CHECKS = (t1, t2, t3, t4, t5, t6, t7, t8, t9, t10, t11, t12, t13, t14, t15)


def main():
    global MUT
    t0, bad = time.time(), 0
    if "--mutants" in sys.argv:
        for c in CHECKS:
            MUT = c.__name__.upper()
            ok = c()[0]                                      # a crash isn't a catch
            bad += bool(ok)
            print("%-4s mutant %s" % (MUT, "NOT CAUGHT" if ok else "caught"))
    else:
        for c in CHECKS:
            ok, s = c()
            bad += not ok
            print("%-4s %s  %s" % (c.__name__.upper(), "ok  " if ok else "FAIL", s))
    print("%d checks, %d bad, %.1f s" % (len(CHECKS), bad, time.time() - t0))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
