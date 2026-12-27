#!/usr/bin/env python3
"""check_coin_789.py -- second reader of COIN-789 (item 789: the coin is the tube seen from the side).  Page:
CHECK-COIN-789.md.  Own derivations, nothing imported from the helper's script.

Units: the tube's radius a = 1 (the README's own size), b the lines' field, one sheet in an uncut bulk.  Balance along
the depth: sqrt(r^4 + b^2) dy/ds is the same all along, so dy/ds = sqrt((1 + b^2)/(r^4 + b^2)) and
r'' = 2 r^3 (1 + b^2)/(r^4 + b^2)^2.
  exact: C1, C5's two limits, C7, the shells of C6.   computed: C2, C3, C4, C5's sums, C10 (by rays).
  estimate: C8 (the two pulls just added), C9 (limits READ in LACK-769, 4; a tenth of a star in each cubic parsec).
  read: r_h, l and the write's length, as in the record.   assumed: thin sheets, the gap held stiff, round streams.
Run: python3 check_coin_789.py [--selftest | --mutants | --map]   (a few seconds; numpy, scipy)
  --map holds CHECK-COIN-789.tsv against chainmap.html as it stood at item 783: every "words now" on its line and there only once.
"""
import glob
import math
import os
import re
import sys

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.special import gamma, kv

sys.dont_write_bytecode = True
PI, BS = math.pi, (1.0, 1.25, 1.4)
A, ELL, T = (8.5e-18, 2.1e-16), (0.667e-9, 10.607e-6), (33 * 60, 13 * 3600)     # metres, metres, seconds
C, AU, SUN, EARTH = 299792458.0, 1.496e11, 1.989e30, 5.972e24
HERE = os.path.dirname(os.path.abspath(__file__)); TSV = os.path.join(HERE, "..", "CHECK-COIN-789.tsv")


def along(f, b, top=None):
    """integral of f(r) over the sheet's own length from the waist to r = top (none: all of it), one side"""
    g = lambda x: f(1 + x * x) * 2 * math.sqrt(((1 + x * x) ** 4 + b * b) / ((2 + x * x) * ((1 + x * x) ** 2 + 1)))
    if top:
        return quad(g, 0, math.sqrt(top - 1), limit=200)[0]
    return quad(g, 0, 1, limit=200)[0] + quad(lambda v: g(1 / v) / v ** 2, 0, 1, limit=300)[0]


pace = lambda r, b: math.sqrt((r ** 4 - 1) / (r ** 4 + b * b))                   # dr/ds
lift = lambda r, b: math.sqrt((1 + b * b) / (r ** 4 + b * b))                    # dy/ds
turn = lambda r, b: 2 * r ** 3 * (1 + b * b) / (r ** 4 + b * b) ** 2             # r''


def c1(mut=False):
    """does our plane show the length?  By one look at the lip it does"""
    bare = gamma(.25) ** 2 / (2 * math.sqrt(2 * PI)); ok = True; out = []
    for b in (0.0,) + BS:
        depth = 2 * along(lambda r: lift(r, b), b)
        lip = turn(1.0, b)                                                  # how sharply the mouth widens at its waist
        told = bare * math.sqrt(2 / lip) if not mut else bare                   # mutant: the lip says nothing
        ok = ok and abs(told / depth - 1) < 1e-8 and abs(lift(1.0, b) - 1) < 1e-12; out.append("%.2f" % depth)
    return ok, "square on our plane at the waist; depth %s a (b = 0, 1, 1.25, 1.4). It is 3.708 a / sqrt(a x the " \
        "lip's bend), so who measures the lip from our side knows the depth" % ", ".join(out)


def c2(mut=False):
    """the ruler carried through"""
    more = [2 * along(lambda r: 1 - pace(r, b), b) for b in BS]
    near = [2 * (along(lambda r: 1.0, b, 2.0) - 1) / m for b, m in zip(BS, more)]
    way = [2 * along(lambda r: 1.0, b, 2.0) for b in BS]
    want = (1.33, 1.59, 1.77) if not mut else (0, 0, 0)
    ok = all(abs(m - w) < .006 for m, w in zip(more, want)) and min(near) > .925
    return ok, "%.2f, %.2f, %.2f a more than a bare cut, %.0f in 100 or more of it within 2 a; from 2 a out to 2 a " \
        "out %.1f to %.1f a, where a cut has 2" % (*more, 100 * min(near), way[0], way[2])


def c3(mut=False):
    """the bend read as weight, against a sharp cut's"""
    out = []
    for b in BS:
        half = lambda r: ((1 - pace(r, b) ** 2) - 2 * r * turn(r, b) * (1 if not mut else -1))  # r^2 x density x 8 pi G
        out.append(along(half, b) * 2 * 4 * PI / (8 * PI) / -2.0)                # a cut: -2 a/G
    e = [16 * l / (3 * PI * a) * q for a, l in zip(A, ELL) for q in (out[2], out[0])]
    ok = .735 < out[2] < out[0] < .815 and 9e7 < e[0] < e[1] < 1.2e8 and 6e10 < e[2] < e[3] < 7.2e10
    return ok, "%.2f, %.2f, %.2f of a sharp cut's; %.1e to %.1e E or %.1e to %.1e E below nought by our plane's law" % (
        *out, *e)


def c4(mut=False):
    """a one-number wave run straight through, from far on their side back to far on ours"""
    w, S, got = 1.03, 60.0, []
    for b in BS:
        far = solve_ivp(lambda s, v: [v[1], turn(v[0], b)], (0, S), [1, 0], rtol=1e-10, atol=1e-12,
                        dense_output=True).sol
        f = lambda s, u: [u[1], (turn(far(abs(s))[0], b) / far(abs(s))[0] - w * w) * u[0]]
        u = solve_ivp(f, (S, -S), [np.exp(1j * w * S), 1j * w * np.exp(1j * w * S)], rtol=1e-8, atol=1e-10).y[:, -1]
        got.append(1 / abs((u[0] + u[1] / (1j * w)) / 2) ** 2)
    cut = w * w / (1 + w * w) if not mut else 1.0
    ok = all(abs(g - x) < .01 for g, x in zip(got, (.74, .83, .88))) and abs(cut - .515) < .002
    return ok, "%.0f, %.0f, %.0f in 100 over the tube, %.0f over a sharp cut" % (*[100 * g for g in got], 100 * cut)


def odd_even(R, D):
    """height at R on the same sheet and the shortfall on the other (l = 1), from the sheets' push-back at size 1/k"""
    m = np.linspace(0, 60 / R, 120001)[1:]; k = 1j * m; out = k * kv(1, k) / kv(2, k)
    s = lambda g: np.trapezoid(-g.imag * m * np.exp(-m * R), m) / (2 * PI ** 2 * R)
    short = s(1 / (k / np.tanh(k * D / 2) + out))
    both = s(1 / (k * np.tanh(k * D / 2) + out)) + 1 / (2 * PI * R * (1 + D))
    return (both + short) / 2, short


def c5(mut=False):
    """a weight on the other plane: how much less high, and how much less pull (the slope)"""
    rows = []
    for R, D, unit in ((.02, .001, .001 ** 2 / .02 ** 2), (.01, .0005, .0005 ** 2 / .01 ** 2),
                       (60., .05, .05 ** 2 / 60. ** 6), (90., .05, .05 ** 2 / 90. ** 6)):
        h = R * 1e-3; (p, q), (u, v), (x, y) = odd_even(R, D), odd_even(R + h, D), odd_even(R - h, D)
        rows.append((q / p / unit, (v - y) / (u - x) / unit))
    want = ((1, 2), (1, 2), (7.5, 52.5), (7.5, 52.5)) if not mut else ((1, 1), (1, 1), (7.5, 7.5), (7.5, 7.5))
    ok = all(abs(r[i] / w[i] - 1) < .07 for r, w in zip(rows, want) for i in (0, 1))
    at = [2 * 4.2 ** 2 / 1e6] + [52.5 * (4.2 * a) ** 2 * l ** 4 / 5e-5 ** 6 for a, l in zip(A, ELL)]
    return ok, "shortfall over D^2/R^2 under l: height %.2f, pull %.2f; over D^2 l^4/R^6 beyond: height %.2f, pull " \
        "%.1f. So a scale is short by 1 in %.0e at 1,000 a, %.0e, %.0e at 5e-5 m; beyond l gravity adds its 4/3" % (
            *rows[1], *rows[3], 1 / at[0], at[1], at[2])


def c6(mut=False):
    """a thousand round shells of light run in on ours and out on theirs; a far scale, a near one, and the cut's"""
    n, L = 1000, 1.0; lag = (np.arange(n) + .5) / n * L; ok = True; show = []
    for t in (0.0, .25, .5, 1.0, 3.0, 9.0):
        ours, theirs = lag - t, t - lag
        inside = lambda R: (np.sum((ours > 0) & (ours < R)) / n, np.sum((theirs > 0) & (theirs < R)) / n)
        far, near = inside(5.0), inside(.01); over = np.sum(theirs > 0) / n
        tube_far, tube_near = sum(far), sum(near); mouth = tube_far - far[0]
        cut_near = near[0] + over                                               # a cut keeps all that went in
        show.append("%.2g: %.2f, %.2f, %.2f" % (t, mouth, tube_near, cut_near))
        ok = ok and abs(mouth - (over if t < 5 else 0)) < 2e-3 and tube_near < .0201 and abs(cut_near - over) < .0101
        ok = ok and (t < 5) == (abs(tube_far - 1) < 1e-9)
        if mut:
            ok = ok and abs(tube_near - cut_near) < .012                    # mutant: "line for line", at any distance
    far = [t * C / AU for t in T]
    return ok, "time: our mouth by a far scale; by a near one, tube; the same, cut. %s. Far means over %.0f or %.0f " \
        "times the Sun's distance" % ("; ".join(show), *far)


def c7(mut=False):
    """the cut's holder, from the bend's jump on a round three-sphere: does it come from the two gravities?"""
    hold = lambda a, m1, m2: 2 * PI ** 2 * a ** 3 * -3 * (math.sqrt(1 - m1 / a ** 2) + math.sqrt(1 - m2 / a ** 2)) \
        / (8 * PI * a) / (3 * PI / 8)                                           # in E = 3 pi/(8 G5)
    r2 = math.sqrt(2); none = [hold(1, 0, 0), hold(r2, 0, 0)]; coin = [hold(1, 0, 1), hold(r2, 0, 1)]
    want = (-4, -8) if not mut else (0, 0)                                      # mutant: no weights, no holder
    ok = all(abs(x - y) < 1e-9 for x, y in zip(none, want)) and abs(coin[0] + 2) < 1e-6 and abs(coin[1] + 6.83) < .01
    return ok, "width 1 and 1.41: %.2f and %.2f E with 758's weights, %.0f and %.0f E with no weight on either side. " \
        "The cut asks for it, and not the two gravities" % (*coin, *none)


def c8(mut=False):
    """one gravity, the bulk whole outside, and still a cut: do the gates go?  Both weights felt at both mouths"""
    rows = []
    for D in (4.2, 8.4):
        a = math.sqrt(2)
        pull = (lambda m, o: math.sqrt(1 - m / a ** 2 - o / D ** 2)) if not mut else (lambda m, o: 1.0)
        rows.append((pull(1, 0) / pull(0, 1), pull(0, 1) / pull(1, 0)))
    ok = all(.70 < x < .74 and 1.36 < y < 1.42 for x, y in rows); kept = [C * t / a for a, t in zip(A, T)]
    return ok, "colours %.2f to %.2f, %.2f to %.2f for planes 4.2, 8.4 apart: gates stay while E stays in a mouth. " \
        "In the tube only %.0e of E is ever there" % (*rows[0], *rows[1], 1 / kept[0])


def c9(mut=False):
    """'a Sun or an Earth of theirs': against 785 (3), or only not here?"""
    ball = lambda R: 4 / 3 * PI * R ** 3; sat, moon = 1.4335e12, 3.844e8
    lim = ((sat, 1.7e-10 * SUN), (moon, 4e-9 * EARTH)); fill = [R * (70 / m) ** (1 / 3) for R, m in lim]
    thin = .25 * 4.2e-28 * ball(sat) / SUN; odds = .1 * ball(sat / 3.0857e16)
    room = thin / 1.7e-10 if not mut else 1e3
    ok = room < 1e-10 and odds < 1e-13 and 5e3 < fill[1] < 6e3
    return ok, "a universe of theirs a quarter as full as ours puts %.0e Suns within Saturn's path, where %.1e are " \
        "allowed; a spot picked blindly in our own galaxy has a star that near once in %.0e. 70 kg there fill a " \
        "ball of %.1f km at least round the Earth, %.0f km round the Sun" % (
            thin, 1.7e-10, 1 / odds, fill[1] / 1e3, fill[0] / 1e3)


def c10(mut=False):
    """the push on the tube, by rays: light aimed at the middle, and a broad beam"""
    x, w = np.polynomial.legendre.leggauss(20); out = []
    for b in BS:
        swing = lambda p: 2 * along(lambda r: p / (r * r * math.sqrt(1 - p * p / r / r)), b)
        out.append(sum(wi / 2 * (1 + math.cos(swing(math.sqrt((xi + 1) / 2)))) for xi, wi in zip(x, w)))
    mid = 1 + math.cos(2 * along(lambda r: 1e-6 / (r * r), 1.25)); want = 2.0 if mut else .74
    ok = abs(mid - 2) < 1e-6 and all(abs(o - want) < .02 for o in out)
    return ok, "%.2f times the light's own push if it is aimed at the middle, %.2f to %.2f for a broad beam" % (
        mid, min(out), max(out))


def rows():
    return [l.split("\t") for l in open(TSV, encoding="utf8").read().rstrip("\n").split("\n")]


def c11(mut=False):
    """the table's own state: three columns, tags in pairs, and the words for the map within their count"""
    t = rows(); ok = t[0] == ["map line", "words now", "final words"] and all(len(r) == 3 and all(r) for r in t)
    pairs = lambda s, g: len(re.findall("<%s[ >]" % g, s)) - s.count("</%s>" % g)
    for r in t[1:]:
        for g in ("li", "p", "b", "i", "a", "td", "tr", "th", "h3", "h4", "h2", "div", "table", "dt", "dd"):
            ok = ok and (r[2] == "(take out)" or pairs(r[1], g) == pairs(r[2], g))
    new = [r[2] for r in t if r[0] == "1730"][0].split("</p> <p>")[1]
    n = len(re.sub("<[^>]*>", "", new).split()); ok = ok and n <= (160 if not mut else 100)
    return ok, "%d rows; the words for the map: %d" % (len(t) - 1, n)


CHECKS = [("C%d" % (i + 1), f) for i, f in enumerate((c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11))]


def on_map():
    rec = "research/warp-drive/docket68/chainmap.html"; d = HERE; cand = []
    while os.path.dirname(d) != d:
        cand += [os.path.join(d, "chainmap.html"), os.path.join(d, rec)]; d = os.path.dirname(d)
    page = next((p for p in cand if os.path.exists(p)), None)
    if not page:
        print("map not here: nothing checked"); return 0
    text = open(page, encoding="utf8").read(); lines = text.split("\n"); bad = 0
    for r in rows()[1:]:
        if text.count(r[1]) != 1 or r[1] not in lines[int(r[0]) - 1]:
            bad += 1; print("not once on its line:", r[0], r[1][:70])
    print("CHECK-COIN-789.tsv: %d rows, %d not as given" % (len(rows()) - 1, bad)); return 1 if bad else 0


def main():
    if "--map" in sys.argv:
        return on_map()
    if "--mutants" in sys.argv:
        got = [(n, not f(True)[0]) for n, f in CHECKS]
        print("  ".join("%s %s" % (n, "caught" if c else "NOT CAUGHT") for n, c in got))
        print("mutants: %d of %d caught" % (sum(c for _, c in got), len(got)))
        return 0 if all(c for _, c in got) else 1
    bad = 0
    for n, f in CHECKS:
        ok, note = f(); bad += not ok; print("%-4s%s  %s" % (n, "ok " if ok else "BAD", note), flush=True)
    print("selftest: %d of %d" % (len(CHECKS) - bad, len(CHECKS))); return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
