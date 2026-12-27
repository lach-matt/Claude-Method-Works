#!/usr/bin/env python3
"""open_way_784.py -- item 784, lot WAY: short sums behind OPEN-WAY-784.md.  Own code; nothing of the record imported.

Units: a = r_h (the README's own size) = 1, hbar = c = 1, a clock = a/c; a pull counts in half pushes s x a^2.
Pairs: smallest and largest l.  Thin round sheets with 676's lines, F = b a^2; the bulk between is flat.
  exact:    W1's law of balance; W9's counts; W10 on the record's E and r_h.
  computed: W2, W3 (thin shells of weight, a still neck at each place of the shell, not followed in time); W4, W5 (a
            field that is one number, run through the neck, and how it answers when the mouth stands a little aside).
  estimate: W6, W7 (kicks taken as unrelated to each other); W8 (a hot ball of known particles, poles that drift in it).
  read:     r_h 8.49e-18, 2.135e-16 m; N 2.5e28 bits; the bulk's least length r_h/1.5e9; 1.4e9 or 5.4e7 lines for b = 1;
            6.94e28 clocks for E with all its bits on one lane (CHECK-772, F3); 3.26 and 3.9 clocks to shut, 2 to 18 for
            the pull to fade (ONEWAY-775 and its check); weights let go: 184, 928 clocks (CHECK-EVEN-781, Q9); given off
            3.7e-7, 6e-10 E, a sixth with the lines (ONEWAY-775, 3); a pole 51,700 or 410 TeV (CHECK-778); a body 70 kg.
  assumed:  the README comes in evenly from all round; lines that tear leave their poles near the mouths.
Run: python3 open_way_784.py [--selftest | --mutants]      (each under a minute; numpy, scipy)
"""
import math
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
from scipy.special import ellipkinc, spherical_jn, spherical_yn

PI, AL = math.pi, 1 / 137.036
HC, C, GEV, LP2 = 3.16152677e-26, 2.99792458e8, 1.602177e-10, 2.61228e-70        # J m, m/s, J, hbar G/c^3 in m^2
NLN = 2.5e28 * math.log(2)
E0 = 3 / (4 * PI) * NLN                                                          # E r_h/(hbar c)
RH, ENDS = (8.49e-18, 2.135e-16), ("smallest", "largest")
ELL = [PI ** 2 * r ** 3 / (2 * LP2 * NLN) for r in RH]                           # from N ln 2 = area/(4 G5), G5 = G l
LINES, LANE, POLE = (1.4e9, 5.4e7), 6.94e28, (5.17e7, 4.1e5)                     # at b = 1; clocks; GeV
K1 = 1.03                                                                        # the README's colour
MUT = None


# ---- the neck's shape: r^4 + F^2 = W^2, slope C/sqrt(W^2 - C^2) between loads, C = sqrt(a^4 + F^2) inside the shell
def lem(y):
    return float(ellipkinc(math.asin(min(1.0, y)), -1))                          # int_0^y dt/sqrt(1 - t^4)


def inside(a, F, R):
    return math.hypot(a * a, F) / a * (lem(1) - lem(a / R))


def outside(c, F, R):
    k = c * c - F * F
    if k > 0:
        return c / k ** 0.25 * lem(k ** 0.25 / R)
    return c * quad(lambda x: 1 / math.sqrt(1 - k * x ** 4), 0, 1 / R)[0]


def need(a, F, R, gap):
    """the pull, over 4 pi s, that a throat a asks of a shell at R when the planes rest `gap` apart"""
    h, top = gap / 2 - inside(a, F, R), math.hypot(R * R, F) * (1 - 1e-12)
    if h <= 0:
        return -math.inf
    if outside(top, F, R) < h:
        return math.inf
    return brentq(lambda c: outside(c, F, R) - h, 1e-9, top) - math.hypot(a * a, F)


def draw(a, F, R):
    d = 2 * inside(a, F, R)
    return 1 / (d * (d * d + 4 * R * R)) if MUT != "W2" else 1e-3 * d            # two like shells, one on each plane


def steady(k, R, F, gap, n=300):
    """still necks that come back when changed in width: more pull than need on the narrow side, less on the wide one"""
    A = np.linspace(0.5, min(R * 0.995, 2.2), n)
    s = [1 if (v := k * draw(a, F, R) - need(a, F, R, gap)) > 0 else -1 for a in A]
    return [A[i] for i in range(n - 1) if s[i] > 0 > s[i + 1]], sum(s) / n


def w1():
    x = 4 * PI if MUT != "W1" else 2 * PI
    p = [x * need(1, b, 3.16, 8.4) for b in (1.25, 1.4)]
    bare = [2 * inside(1, b, 1e9) for b in (1.25, 1.4)]
    ok = abs(p[0] - 76) < 1 and abs(p[1] - 71) < 1 and abs(bare[0] - 4.2) < 0.05 and abs(bare[1] - 4.51) < 0.02
    return ok, "the record's need again: %.1f, %.1f half pushes at a rest gap of 8.4; no pull at %.2f, %.2f" % (
        *p, *bare)


CASES = ((1.25, 5.2, 3.16), (1.4, 5.9, 3.16), (1.4, 5.0, 3.16), (1.25, 4.6, 1.7), (1.4, 4.8, 1.7))


def w2():
    out = []
    for b, gap, R in CASES:
        k = need(1, b, R, gap) / draw(1, b, R)
        r, _ = steady(k, R, b, gap)
        for x in np.arange(0.002, 0.3, 0.002):
            q, over = steady(k, R * (1 - x), b, gap)
            if not q:
                break
        out.append((bool(r) and abs(min(r, key=lambda v: abs(v - 1)) - 1) < 0.02, x, over))
    slip = max(o[1] for o in out)
    t = [T * math.sqrt(slip * 3.16 / (3.16 - 1.6)) for T in (184, 928)]          # as a fall that starts from rest
    ok = all(o[0] and o[2] > 0.99 for o in out) and slip < 0.05
    return ok, "steady to begin with; slipped in by %s of its place no still neck is left, and the pull beats the need" \
        " at every width: it opens.  The slip takes some %.0f, %.0f clocks; shutting wants the pull gone in 2 to 18" % (
            ", ".join("%.3f" % o[1] for o in out), *t)


def w3():
    b, gap, R = CASES[0]
    p = need(1, b, R, gap)
    m = [math.sqrt(4 * PI * p / PI ** 2 * r / l / draw(1, b, R)) for r, l in zip(RH, ELL)]      # pull = E m m'/(...)
    j = [2 * v * E0 * HC / r * (1 if MUT != "W3" else 1e3) for v, r in zip(m, RH)]
    ok = 1.7e-3 < m[0] < 2.5e-3 and 7e-5 < m[1] < 1e-4 and 5e16 < j[0] < 9e16
    return ok, "the weight on each plane, rest gap %.1f: %.1e, %.1e E; on both %.1e, %.1e J, let out for each README" % (
        gap, *m, *j)


# ---- a one-number field through the neck ------------------------------------------------------------------------------
def waves(w, l, F, far=60.0):
    """home and over, for one wave sent in on our side; r = 1 + t^2, ds the length along the sheet"""
    def ds(t):
        r = 1 + t * t
        return 2 * math.sqrt((r ** 4 + F * F) / ((2 + t * t) * (1 + r * r)))

    def rhs(t, y):
        r = 1 + t * t
        return [ds(t) * y[1] / r ** 2, ds(t) * (l * (l + 1) - w * w * r * r) * y[0]]
    T, z, res = math.sqrt(far - 1), w * far, []
    j, y, dj, dy = (f(l, z, d) for d in (False, True) for f in (spherical_jn, spherical_yn))
    o, i, do, di = j + 1j * y, j - 1j * y, w * (dj + 1j * dy), w * (dj - 1j * dy)
    for y0 in ([1, 0], [0, 1]):                                                  # alike and unlike on the two sheets
        s = solve_ivp(rhs, (0, T), y0, rtol=1e-9, atol=1e-11).y[:, -1]
        p, dp = s[0], s[1] / far ** 2
        res.append((i * dp - p * di) / (p * do - o * dp) * (-1) ** (l + 1))
    return (res[0] + res[1]) / 2, (res[0] - res[1]) / 2


def hold(w, F):
    """share over; spring over power/(c a): over nought, the light draws the mouth into its focus"""
    (h0, g0), (h1, g1) = waves(w, 0, F), waves(w, 1, F)
    x = -2 / 3 * w * (1j * (h0.conjugate() * h1 + g0.conjugate() * g1)).real
    return abs(g0) ** 2, abs(h0) ** 2 + abs(g0) ** 2, x if MUT != "W5" else abs(x)


def w4():
    r = [hold(w, 1.25) for w in (K1, 1.5 * K1)]
    ok = abs(r[0][0] - 0.83) < 0.01 and r[1][0] > (0.98 if MUT != "W4" else 1) and all(abs(v[1] - 1) < 1e-5 for v in r)
    return ok, "one-number field: %.0f in 100 over at the README's colour, %.0f half as blue again; lost %.0e" % (
        100 * r[0][0], 100 * r[1][0], max(abs(v[1] - 1) for v in r))


def w5():
    w = (0.3, 0.6, 0.8, 0.9, 1.03, 1.15, 1.3, 1.5, 2.0)
    t = {b: [hold(v, b)[2] for v in w] for b in (1.0, 1.25, 1.4)}
    small = -(1j * complex(-math.cos(0.02), -math.sin(0.02)).conjugate()).real    # a weak drawing thing: must be held
    ok = small > 0 and all(v < 0 for v in t[1.0]) and all(max(q) < 0.12 and q[0] < 0 and q[-1] < -1 for q in t.values())
    return ok, "spring over power/(c a) at colours %s: %s; under nought it pushes the mouth out of the light" % (
        ", ".join("%g" % v for v in w),
        "; ".join("b %g: %s" % (b, ", ".join("%.2f" % v for v in q)) for b, q in t.items()))


# ---- the README's own kicks -------------------------------------------------------------------------------------------
def neck(b=1.25):
    """weight in half pushes x a^3, and in 1/a (hbar = c = 1) at both ends"""
    s = 8 * PI * lem(1) / 3 * (1 + 3 * b * b)
    return s, [s * r / l / PI ** 2 * E0 for r, l in zip(RH, ELL)]


def kicks():
    s, M = neck()
    n, T = E0 / K1, [LANE / (1.25 * v) for v in LINES]
    return s, M, n, T


def w6():
    s, M, n, T = kicks()
    if MUT == "W6":
        M = [m * 1e9 for m in M]
    p = math.sqrt(2 * n) * K1
    v = [p / m for m in M]
    away = [q * t / math.sqrt(3) * r for q, t, r in zip(v, T, RH)]
    gone = [(math.sqrt(3) * m * math.sqrt(t) / p) ** (2 / 3) / t for m, t in zip(M, T)]
    push = [1.0 * K1 * n / t / (m / s) for m, t in zip(M, T)]                    # a spring of 1 x power/(c a), in s a
    ok = 1e-5 < away[0] < 1e-3 and away[1] > 1 and max(gone) < 1e-6 and max(push) < 1e-8
    return ok, "a loose neck weighs %.0e, %.0e E; by the README's own grain it runs at %.0e, %.0e c in the end, %.0e, " \
        "%.0f m off, and is out of the light after %.0e, %.0e of the write (%.0e, %.0e s).  A hold of %.0e, %.0e s a " \
        "beats the light's push" % (*(m / E0 for m in M), *v, *away, *gone, *(t * r / C for t, r in zip(T, RH)), *push)


def w7():
    s, M, n, T = kicks()
    heat = [K1 ** 2 * n / m for m in M]
    slow = [math.sqrt(K1 * n / t / m) for m, t in zip(M, T)]                     # how slowly a mouth just held swings
    part = [h / q / n * (1 if MUT != "W7" else 1e15) for h, q in zip(heat, slow)]
    ok = max(part) < 1e-11
    return ok, "all kicks leave %.0e, %.0e E in the mouth's swing; it can give off a trace of one quantum in %.0e, " \
        "%.0e at the most" % (*(h / E0 for h in heat), *(1 / v for v in part))


def w8():
    """poles and opposite poles in a hot ball: rate 4 pi alpha_m n/(C T^2) x size, C the drag of known charges"""
    out = []
    for r, m, q, g in zip(RH, POLE, LINES, (3.7e-7, 6e-10)):
        u = HC / r / GEV
        U = E0 * u * g / 6 / 2
        for d in (1, 10, 100):
            for drag in (5, 17, 40):
                R = d / u
                V = 4 / 3 * PI * R ** 3
                T = (U / V / (PI ** 2 / 30 * 106.75)) ** 0.25
                k = 4 * PI / (4 * AL) * 1.25 * q / V / (drag * T * T) * R
                out.append((1 / (1 + (k if MUT != "W8" else 1e4 * k)), T / m))
    lo, hi = min(o[0] for o in out), max(o[0] for o in out)
    ok = 0.01 < lo < 0.05 and 0.5 < hi < 0.9 and max(o[1] for o in out) < 0.1
    return ok, "of the torn lines' ends %.0f to %.0f in " \
        "100 don't meet their opposite and fly off, as many norths as souths on each side" % (100 * lo, 100 * hi)


def w9():
    s, M = neck()
    blur = [math.sqrt(1 / (2 * m * 0.3)) for m in M]                             # it rings at some 0.3 c/a
    l5 = (1 / 1.5e9) ** (3 if MUT != "W9" else 0.1)
    ok = max(blur) < 1e-8 and l5 < 1e-27
    return ok, "the neck's own quantum blur is %.0e, %.0e of its width; gravity's first quantum part there is of " \
        "order %.0e" % (*blur, l5)


def w10():
    e = [E0 * HC / r for r in RH]
    b = 70 * C * C * (1 if MUT != "W10" else 2)
    l = ELL[0] * (E0 * HC / b / RH[0]) ** 3
    ok = abs(e[0] / b - 2.4) < 0.1 and abs(e[1] / b - 0.097) < 0.005 and 8e-9 < l < 1.2e-8
    return ok, "E is %.0f, %.1f kg, that is %.2f, %.3f of a 70 kg body's rest energy; the two are one number at " \
        "l = %.1e m" % (*(v / C / C for v in e), *(v / b for v in e), l)


def w11():
    s = [[t * r / C for r in RH] for t in (3.26, 3.9)]
    T = [[LANE / (q * f) * r / C for f in (1, 1.5)] for q, r in zip(LINES, RH)]
    code = 1 - (2 if MUT != "W11" else 1) * 0.24
    ok = abs(s[0][0] - 9e-26) < 1e-26 and 0.9e-6 < T[0][1] < T[0][0] < 1.5e-6 and abs(code - 0.52) < 1e-9
    return ok, "shut in %.0e, %.0e s (both let go), %.0e, %.0e (each in turn); written on the lines in %.1e to %.1e " \
        "or %.1e to %.1e s; with 24 in 100 not over a code keeps %.2f" % (
            *s[0], *s[1], T[0][1], T[0][0], T[1][1], T[1][0], code)


CHECKS = {"W%d" % i: f for i, f in enumerate((w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11), 1)}


def main():
    global MUT
    if "--mutants" in sys.argv:
        bad = 0
        for k, f in CHECKS.items():
            MUT = k
            try:
                ok = f()[0]
            except (ValueError, ZeroDivisionError, OverflowError):
                ok = False
            bad += ok
            print("%-4s %s" % (k, "MISSED" if ok else "caught"))
        print("%d of %d mutants caught" % (len(CHECKS) - bad, len(CHECKS)))
        return bad
    bad = 0
    for k, f in CHECKS.items():
        ok, s = f()
        bad += not ok
        print("%-4s %s  %s" % (k, "ok  " if ok else "FAIL", s))
    print("l: %.2e, %.2e m.  %d checks, %d failed" % (*ELL, len(CHECKS), bad))
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
