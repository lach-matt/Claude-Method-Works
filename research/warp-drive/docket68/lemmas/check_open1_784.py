#!/usr/bin/env python3
"""check_open1_784.py -- second reader of OPEN-FIELDS-784 (N1, N2, B78, B57, B51) and OPEN-REST-784, 3.
Page: CHECK-OPEN1-784.md.  Own derivation and code; nothing of the pages' scripts is imported.
  exact:    W1 (which leaks a second plane shows the strip), W4's 2 A^3 mass, W8, W9, the closed forms below.
  computed: W2, W3, W5, W6, W7.   looked up: W10 (the words the page wants changed stand where it says).
  read:     l, r_h, the gap 3.71 r_h; mean leaks, M^2 and heights of a lone plane (INSIDE-702, 3); the law of the leaks
            (OURPLANE-660, 1: cos^2 u; LIGHTLAW-665, 2; OPEN-FIELDS-761, O079: strength ((1 +- sin u)/2)^2).
  recalled: 5.25e-10 J/m^3 of dark energy, m_e, 1/137.
  assumed:  six copies, three a side, leaks m +- A cos(t + 120 k); thin flat planes; a strip that isn't bent.
How the sums go.  For each wave p a copy adds p^3 ln(R + leak), R the bulk's own part.  A strip with like leaks on both
planes is two such: R = q tanh(qD/2) and q coth(qD/2), q^2 = p^2 + M^2.  Over three copies the product of (1 + x z_k),
z_k = cos(t + 120 k), is 1 - 3x^2/4 + x^3 cos(3t)/4 (exact), so with y(x) = (x^3/4)/(1 - 3x^2/4):
  lone plane: height = -Int p^3 ln(1 - y^2);   neck: height = 4 Int p^3 [y(R out) - (y(R even) + y(R odd))/2] (atanh y)
Heights in hbar c/(16 pi^2 l^4), lengths in l.  Pairs of numbers: smallest and largest l.
Run: python3 check_open1_784.py [--selftest | --mutants]        (some seconds each; numpy, scipy, sympy)
"""
import math
import sys
from fractions import Fraction as F
from pathlib import Path

import numpy as np
import sympy as sp
from scipy.optimize import brentq
from scipy.special import kv, kve

PI, C, G, HC, EV = math.pi, 299792458.0, 6.6743e-11, 1.054571817e-34 * 299792458.0, 1.602176634e-19
ELL, RH, RHO = (0.667e-9, 10.607e-6), (8.5e-18, 2.1e-16), 5.25e-10
GAP = [3.71 * RH[i] / ELL[i] for i in (0, 1)]                                   # the neck's gap, in l
LONE = {.2: (3.51, -2.51, 4.2e-8), .5: (3.24, -2.74, 1.4e-5), .8: (2.85, -2.95, 3.9e-4), 1.0: (2.64, -2.98, .0022),
        1.2: (2.46, -2.95, .0095), 1.3: (2.38, -2.92, .020)}                    # swing: mean leak, M^2, height (702)
HERE = Path(__file__).resolve().parent
two = lambda v, s="%.0e": " / ".join(s % x for x in v)
_X, _W = np.polynomial.legendre.leggauss(24)
y = lambda x: (x ** 3 / 4) / (1 - .75 * x * x)
at = np.arctanh


def grid(cuts):
    c = np.asarray(cuts, float); a, b = c[:-1, None], c[1:, None]
    return ((b - a) / 2 * _X + (a + b) / 2).ravel(), ((b - a) / 2 * _W).ravel()


def out(p, m2):
    """the bent bulk's own part, leaks counted in the flat chart (mean leak less 1.5)"""
    nu, x = math.sqrt(4 + m2), np.minimum(p, 300.)
    return np.where(p > 300, p + (m2 + 3.75) / (2 * p), x * kve(abs(nu - 1), x) / kve(nu, x) + nu - .5)


def lone(A):
    b, m2, _ = LONE[A]; p, w = grid([0, .001, .01, .05, .2, .6, 1.5, 4, 10, 30, 100, 400, 3000])
    return float((w * p ** 3 * -np.log1p(-y(A / (out(p, m2) + b - 1.5)) ** 2)).sum())


def neck(A, D, strip=None):
    """like leaks on both planes: three copies outside, the other three in the strip; strip: their mass^2 there"""
    b, m2, _ = LONE[A]; m = b - 1.5; p, w = grid([0] + list(np.geomspace(1e-3, 1e4 * max(1 / D, 1), 110)))
    q = np.sqrt((p * p + (m2 if strip is None else strip)).astype(complex)); h = q * D / 2
    e, o = (q * np.tanh(h)).real, (q / np.tanh(h)).real
    return float((w * p ** 3 * 2 * (2 * at(y(A / (out(p, m2) + m))) - at(y(A / (e + m))) - at(y(A / (o + m))))).sum())


def thin(A, m):
    """the neck's height x D^2 as the gap goes to nought: 4 Int s atanh y(A/(s + m)) ds"""
    s, w = grid([0] + list(np.geomspace(1e-4, 1e6, 90)))
    return float((w * 4 * s * at(y(A / (s + m)))).sum())


def pair(A, D, k):
    """any second plane: its leaks swing by k times ours (1: as on a neck, -1: turned).  One end less the other"""
    b, m2, _ = LONE[A]; m = b - 1.5; p, w = grid([0] + list(np.geomspace(1e-3, 1e4 / D, 130)))
    q, r = np.sqrt((p * p + m2).astype(complex)), out(p, m2) + m
    n = -np.expm1(-2 * q * D); S = 4 * q * m + (q - m) ** 2 * n                  # n = 1 - e^(-2qD)
    al = -A * (1 + k) * (2 * q - (q - m) * n) / S; be = A * A * k * n / S       # strip: 1 + al z + be z^2
    d = np.sqrt(al * al / 4 - be)
    f = at(y(A / r)) + at(y(k * A / r)) + (at(y(al / 2 + d)) + at(y(al / 2 - d))).real
    return float((w * p ** 3 * 2 * f).sum())


def turned(A, D):
    """k = -1: what the strip adds, end to middle of a wave (the outer faces are a lone plane's)"""
    b, m2, _ = LONE[A]; m = b - 1.5; p, w = grid([0] + list(np.geomspace(1e-3, 1e4 / D, 110)))
    q = np.sqrt((p * p + m2).astype(complex)); n = -np.expm1(-2 * q * D)
    Y = (A * A * n / (4 * q * m + (q - m) ** 2 * n)).real
    return float((w * p ** 3 * -np.log1p(-Y ** 3 / 16 / (1 - .75 * Y) ** 2)).sum())


def w1(mut=False):
    """each copy's leak on each wall, first order: Int strength x wave dx, s = sin u = tanh x, dx = ds/(1-s^2)"""
    s = sp.symbols("s", real=True); wall = {"ours": (1, 1), "on": (-1, -1), "back": (-1, 1)}   # signs of sin u, cos u
    got = {}
    for law in ("cos2", "cos"):
        for name, (a, c) in wall.items():
            wave = (1 - s ** 2) if law == "cos2" else c * sp.sqrt(1 - s ** 2)
            for copy, e in (("P", 1), ("Q", -1)):
                g = ((1 + e * a * s) / 2) ** 2
                got[law, name, copy] = sp.simplify(sp.integrate(sp.expand(g) * wave / (1 - s ** 2), (s, -1, 1))) * e
    if mut:
        got["cos2", "on", "P"] *= -1
    lives = {n: (a, -a) for n, (a, c) in wall.items()}                          # which copy lives over / under the wall
    P = lambda law, n: got[law, n, "P"]; Q = lambda law, n: got[law, n, "Q"]
    ok = lives["ours"][0] == lives["on"][1] == lives["back"][1] == 1            # P over ours, under the second
    ok &= all(P("cos2", n) == sp.Rational(2, 3) and Q("cos2", n) == -sp.Rational(2, 3) for n in wall)
    ok &= P("cos", "back") == P("cos", "ours") == 3 * sp.pi / 8 and P("cos", "on") == -P("cos", "ours")
    return bool(ok), ("by the law as written (cos^2 u) a second plane shows the strip the SAME three copies with the "
                      "SAME leaks, whichever way it turns, joined or not. Only if a leak went as cos u, and the second "
                      "plane turned on the same way, would they be opposite; a neck joins only planes that turn back")


def w2(mut=False):
    a = {A: lone(A) for A in LONE}; ok = all(abs(a[A] / LONE[A][2] - 1) < .04 for A in LONE); t = []
    for A in (.5, .8, 1.0):
        t.append(thin(A, LONE[A][0] - 1.5)); ok &= all(abs(-neck(A, D) * D * D / t[-1] - 1) < .02 for D in (1e-2, 1e-4))
    z = lambda A, c, n: sum((LONE[A][0] - 1.5 - A * math.cos((c + 2 * PI * j) / n)) ** 2 * math.log(
        LONE[A][0] - 1.5 - A * math.cos((c + 2 * PI * j) / n)) for j in range(n))
    ok &= abs(abs(z(1.0, 0, 3) - z(1.0, PI, 3)) / t[2] - 1) < 1e-3 * (1 if not mut else 1e-9)
    six = abs(z(1.0, 0, 6) - z(1.0, PI, 6)); low = thin(1.0, 2.64)
    return ok, ("a lone plane: 702's six heights again. A neck: %s /gap^2 at swings 0.5, 0.8, 1, the page's own; with "
                "the strip's mean leak not shifted by the bend %.2f. Six a face, light: %s times too much" % (
                    ", ".join("%.3f" % v for v in t), low, two([six / a[1.0] / D ** 2 for D in GAP])))


def w3(mut=False):
    c, u = thin(1.0, 1.14) * (1 if not mut else 30), [HC / (16 * PI ** 2 * (ELL[i] ** 2 * GAP[i]) ** 2) for i in (0, 1)]
    e = [c * v for v in u]; t = [C / math.sqrt(8 * PI * G / 3 * v / C ** 2) / C for v in e]
    k = [c / lone(1.0) / D ** 2 for D in GAP]; mass = [math.sqrt(2 / ELL[i] ** 2 / GAP[i]) * HC / EV for i in (0, 1)]
    ok = abs(k[0] / 1e17 - 1) < .1 and abs(k[1] / 4.3e22 - 1) < .1 and 20 < t[0] < 35 and 1.8e6 < mass[0] < 2.1e6
    return ok, ("too hard by %s; %s J/m^3 against 5e-10; run down in %.0f s / %.0f days; the light copies %.1f MeV / "
                "%.1f keV; an area less than %s m across wouldn't move the light field" % (
                    two(k), two(e), t[0], t[1] / 86400, mass[0] / 1e6, mass[1] / 1e3, two([C * v for v in t])))


def w4(mut=False):
    """heavy copies in the strip: per plane A^3/2 Int (1 - x^3/(1+x^2)^1.5) dx x mass = A^3 mass"""
    x = sp.symbols("x", positive=True); f = x - (x ** 2 + 2) / sp.sqrt(1 + x ** 2)
    ok = sp.simplify(sp.diff(f, x) - (1 - x ** 3 / (1 + x ** 2) ** sp.Rational(3, 2))) == 0
    each = sp.limit(f, x, sp.oo) - f.subs(x, 0)
    D = 1e-4; h = lambda v: neck(1.0, D, (v / D) ** 2) * D
    ok &= each == 2 and all(abs(h(v) / v - (2 if not mut else 1)) < .02 for v in (5, 10, 20))
    x0 = brentq(h, .5, 1); slope = (h(1.02 * x0) - h(.98 * x0)) / .04
    return bool(ok) and .7 < x0 < .78, ("2 A^3 x mass, exact; still %s times too hard at 1/gap; the one mass where it "
                                        "cancels, %.2f/gap, must be right to %s" % (
                                            two([h(1.) / lone(1.0) / D for D in GAP]), x0,
                                            two([lone(1.0) * D / slope for D in GAP])))


def w5(mut=False):
    far = abs(neck(1.0, 30., 0.)) if not mut else 0.; r = {}
    for A in (.5, .8, 1.0):
        b, m2, _ = LONE[A]; k = math.sqrt(-m2); r[A] = 2 / k * math.atan((b - 1.5 - A) / k)
    b = np.interp(1.23, (1.2, 1.3), (2.46, 2.38)); c = b - 1.5 - 1.23
    t = [math.sqrt(ELL[i] ** 2 * GAP[i] / 2 / abs(c)) / C for i in (0, 1)]
    return far / lone(1.0) > 50 and .08 < r[1.0] < .1 and c < 0 < b - 1.23, (
        "no gap at rest mends it: from %.2f, %.2f, %.2f l on (swings .5, .8, 1) the least copy in the strip runs off; "
        "were it without mass there, however wide the gap still %.0f times too much. At swing 1.23 the least leak is "
        "%.2f: off in %s s. (Not if the mean leak isn't shifted by the bend: %.2f)" % (
            *r.values(), far / lone(1.0), c, two(t), b - 1.23))


def w6(mut=False):
    """the turn: opposite swing on ONE plane, mean leak kept; and how exact it must be"""
    n = [turned(A, D) / lone(A) for A in (.8, 1.0, 1.2) for D in (1e-3, 1e-4)]; ok = max(n) < 4e-3
    ok &= abs(pair(1.0, 1e-3, 1.) / neck(1.0, 1e-3) - 1) < 1e-3 and abs(pair(1.0, 1e-3, -1. if not mut else -.5)) < 1e-6
    half = abs(pair(1.0, 1e-4, 0.)) * 1e-8                                       # no swing at all on theirs
    k = [abs(pair(1.0, D, -1 + 1e-6)) * D / 1e-6 for D in (1e-2, 1e-4)]          # x miss / gap, and its log
    lean = [k[1] + (k[1] - k[0]) / 2 * (-4 - math.log10(D)) for D in GAP]
    tol = [lone(1.0) * D / v for D, v in zip(GAP, lean)]
    return ok and half > .04 and tol[0] < 1e-9, (
        "leaks m + A z on ours, m - A z on theirs, on both faces of each: a lone plane's height to 1 part in 1e7 or "
        "better. No swing at all on theirs isn't enough (still %.2f/gap^2). The two swings must match to %s, or what "
        "is over is as large as the dark energy" % (half, two(tol)))


def w7(mut=False):
    """left to itself the strip wants the two planes alike"""
    A, v = 1.0, []; b, m2, _ = LONE[A]; m = b - 1.5; t = 1 if not mut else -1
    for D in (1e-2, 1e-3, 1e-4):
        p, w = grid([0] + list(np.geomspace(1e-3, 60 / D, 110))); q = np.sqrt((p * p + m2).astype(complex)); s = 0
        n = -np.expm1(-2 * q * D); f = lambda c, d: ((q + c) * (q + d) - (q - c) * (q - d) * (1 - n)) / q
        for j in range(6):
            z = math.cos(PI / 3 * j)
            s = s + .5 * np.log((f(m - A * z, m - t * A * z) / f(m - A * z, m + t * A * z)).real)
        v.append(float((w * p ** 3 * s).sum()) * D * D)
    g = v[2] - v[1]; at_gap = [v[2] + g * (-4 - math.log10(D)) for D in GAP]
    J = [abs(at_gap[i]) * HC / (16 * PI ** 2 * (ELL[i] ** 2 * GAP[i]) ** 2) for i in (0, 1)]
    hold = [3 * C ** 4 / (8 * PI * G * ELL[i] ** 2) * GAP[i] for i in (0, 1)]
    ok = v[0] < 0 and abs(g / (1.5 * math.log(10)) + 1) < .02 and max(J[i] / hold[i] for i in (0, 1)) < 1e-20
    return ok, (
        "alike lies lower than turned, by %s J/m^3 (it grows as 3/2 A^2 ln(1/gap)): so nothing turns by itself. Beside "
        "what a gap's holder weighs that is %s" % (two(J), two([J[i] / hold[i] for i in (0, 1)])))


def w8(mut=False):
    """N2: the tie B* l ~ sqrt(push), and gravity's tests with a second plane 3.71 or 8.4 r_h off"""
    part = {"lone": (.70, 1.), "half": (.35, .5), "third": (.7 / 3, 1 / 3)}
    r = {n: tuple(math.sqrt(v) for v in p) for n, p in part.items()}; dev = []
    for i in (0, 1):
        for g in (3.71, 8.4):
            D, l = g * RH[i] * (1 if not mut else 1e8), ELL[i]
            f = lambda k: k * kv(1, k * l) / kv(2, k * l)
            c = lambda k: k / math.tanh(k * D)
            R = lambda k: 2 * f(k) * (f(k) + c(k)) / (f(k) ** 2 + 2 * f(k) * c(k) + k * k)
            dev.append(abs(R(1 / 25e-6) * (1 + D / l) - 1))
    ok = abs(r["half"][1] - .7071) < 1e-3 and r["half"][1] < r["lone"][0] and max(dev) < 1e-6
    return ok, ("B* l, in a lone plane's most: whole %.2f to 1, half %.2f to %.2f, one of three %.2f to %.2f. A second "
                "plane changes gravity's law at 25 um by under %.0e: the window of l stays" % (
                    r["lone"][0], *r["half"], *r["third"], max(max(dev), max(GAP) * 8.4 / 3.71)))


def w9(mut=False):
    """a row of n planes that necks can join: one push each; a neck between i and i+1 opens stretch i-1 into i+1"""
    n = 3 if not mut else 2; s = [1 - F(2 * i, n) for i in range(n + 1)]
    first = (s[0] ** 2, s[2] ** 2); skin = (abs(s[0]) - abs(s[2])) / 2      # least wall: half the pushes' difference
    con = lambda j, N: (1 - F(2 * j, N)) ** 2
    big = {N: [i for i in range(1, N) if con(i - 1, N) == con(i + 1, N)] for N in range(2, 7)}
    half = [math.log(2) / 2 / D for D in GAP]; same = [math.expm1(2 * 5.5 * RH[i] / ELL[i]) for i in (0, 1)]
    ok = first == (1, F(1, 9)) and skin == F(1, n) and big[2] == [1] and big[3] == [] and big[4] == [2]
    return ok, ("three in a row: a third of the push each; the hole of a neck joins a stretch of constant %s to one of "
                "%s, and a skin across it pulls %s of a lone plane's, as hard as each plane. Only the middle neck of "
                "an even row is free of it. In depth a neighbour's gravity is ours to %s; half of it asks a bend %s "
                "times ours" % (*first, skin, two(same, "%.1e"), two(half)))


def w10(mut=False):
    """the old words are gone from the seated tables (they stood there when this was checked); and B78's numbers"""
    tab = {n: (HERE.parent / ("OPEN-%s-784.tsv" % n.upper())).read_text() for n in ("fields", "rest")}
    old = [("fields", "That sum is for our plane alone, or for two planes with nothing joining them. On the neck it"),
           ("fields", "On the neck it shuts half of the field's copies in between the two planes"),
           ("fields", "that costs far more than the neck itself unless that field's reach is tiny. Two planes that"),
           ("fields", "Behind a coin nothing stops it short of 6×10⁴⁴ times ours, where an electron would be a hole"),
           ("fields", "a plane that stands alone gives one number for the two together, and half a pair gives 0.71"),
           ("fields", "We have a law that gives our shape exactly, for walls of any thickness, and it holds still."),
           ("rest", "There can be two such neighbours at the most, one on each side, with gravity as strong as ours."),
           ("rest", "its lines and what holds them weigh 140 READMEs or more.")]
    miss = [w for n, w in old[:-1] if w in tab[n]] + (["mutant"] if mut else [])
    x = HC / (G * 9.1093837e-31 ** 2); cap = [(X - math.sqrt(2) / X) / (math.sqrt(2) - 1) for X in (2, 10)]
    return not miss and 5.6e44 < x < 5.8e44 and cap[0] < 3.2, (
        "%d passages put right, %d still standing. Strength: %.1e with no conjecture, %.1e by it; on the coin %.0f or "
        "%.0f times if colours may shift 2 or 10 times (761's own rule, again)" % (
            len(old) - 1 - len(miss), len(miss), x, x / 137.036, *cap))


CHECKS = [("W%d" % i, globals()["w%d" % i]) for i in range(1, 11)]


def main():
    mut, good = "--mutants" in sys.argv, 0
    for n, f in CHECKS:
        ok, say = f(mut); hit = bool(ok) != mut; good += hit
        word = ("caught" if hit else "MISSED") if mut else ("ok" if hit else "BAD")
        print("%-4s%s  %s" % (n, word, "" if mut else say))
    print("%d of %d %s" % (good, len(CHECKS), "mutants caught" if mut else "checks pass"))
    return int(good != len(CHECKS))


if __name__ == "__main__":
    sys.exit(main())
