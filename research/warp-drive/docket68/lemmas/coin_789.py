#!/usr/bin/env python3
"""coin_789.py -- item 789, "the coin is the tube as it appears from the side".  The page is COIN-789.md.

The tube is LACK-769's neck: one round sheet of radius a = 1 at its waist, held by lines of 676's law of strength b, in
a bulk that isn't cut.  Its half curve has dr/ds = sqrt((r^4 - 1)/(r^4 + b^2)), dy/ds = sqrt((1 + b^2)/(r^4 + b^2)): s
runs along the sheet, r along our plane, y off it.  The coin of 758 is two bulks, cut and joined on a three-sphere.
  exact: S1 the shadow; S5's two laws in their limits; S6, S7 the books.   computed: S2 the ruler; S3 what the bend
  reads as; S4 waves; S5 the two pulls.   estimate: S8.
  read: r_h, l, E, the write (WIDTH-781, ENERGY-785, OPEN-WAY-784); 83 in 100 (LACK-769), used as a cross-check only.
  assumed: thin sheets, Einstein's law, bulk between the sheets unbent and outside bent with reach l (LACK-769, 1), the
  gap held (its own shake, gone beyond 5e-14 or 3e-11 m by GAP-769, 1, is left out).
Run: python3 coin_789.py [--selftest | --mutants | --map]     (some 5 s each; numpy, scipy)
  --map holds the words of COIN-789.tsv against chainmap.html as it stood at item 783; it reads and writes nothing else.
"""
import glob
import math
import os
import sys

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.special import gamma, kv

sys.dont_write_bytecode = True
PI = math.pi
A, ELL = (8.5e-18, 2.1e-16), (0.667e-9, 10.607e-6)                              # metres, smallest and largest l
E_J, WRITE_S = (1.53e19, 6.1e17), (33 * 60, 13 * 3600)                          # README's energy, a write with just E
C = 299792458.0
BS = (1.0, 1.25, 1.4)


def out(f):
    """integral over r from 1 to infinity, with the square-root end at 1 taken out"""
    g = lambda u: f(1 + u * u) * 2 * u
    return quad(g, 0, 1, epsabs=1e-11)[0] + quad(lambda v: g(1 / v) / v ** 2, 0, 1, epsabs=1e-11, limit=200)[0]


rp2 = lambda r, b: (r ** 4 - 1) / (r ** 4 + b * b)                              # (dr/ds)^2
rpp = lambda r, b: 2 * r ** 3 * (1 + b * b) / (r ** 4 + b * b) ** 2             # d2r/ds2
ds = lambda r, b: 1 / math.sqrt(rp2(r, b)) if r > 1 else 0.0                    # ds/dr


def s1(mut=False):
    """the tube's shadow on our plane: nothing inside a, the waist without width, all of its length off the plane"""
    ok = True; notes = []
    for b in (0.0,) + BS:
        y0 = [1.0, 0.0, 0.0]                                                    # r, dr/ds, y at the waist
        tilt = 0.0 if not mut else 0.3
        f = lambda s, v: [v[1], rpp(v[0], b), math.sqrt((1 + b * b) / (v[0] ** 4 + b * b))]
        w = solve_ivp(f, (0, 400), [y0[0], y0[1] + tilt, y0[2]], rtol=1e-10, atol=1e-12, max_step=1.0)
        r, dr, y = w.y; gap = 2.62205755 * math.sqrt(1 + b * b)
        square = abs(dr[0]) < 1e-9 and abs(w.y[2][1] / w.t[1] - 1) < 1e-3       # at the waist it runs straight off
        ok = ok and square and r.min() >= 1 and np.all(np.diff(r) > 0) and abs(2 * y[-1] / gap - 1) < 1e-2
        notes.append("%.2f" % (2 * y[-1]))
    return ok, "at the waist the sheet stands square on our plane; its shadow never comes inside a, and covers the " \
        "rest once from each side; the length off the plane is %s a (b = 0, 1, 1.25, 1.4)" % ", ".join(notes)


def s2(mut=False):
    """one who walks through with a ruler: how much longer than a cut at r = a"""
    more = lambda b, x: 2 * (out(lambda r: ds(r, b) - 1 if r > 1 else 0) if x == 1 else
                             quad(lambda r: ds(r, b) - 1, x, np.inf)[0])
    bare = more(0.0, 1); closed = 2 * (1 - math.sqrt(PI) * gamma(.75) / gamma(.25))
    if mut:
        closed = 0.0                                                            # "no length by the ruler either"
    t = [more(b, 1) for b in BS]; far = [more(b, 2) / more(b, 1) for b in BS]
    ok = abs(bare - closed) < 1e-6 and 1.3 < t[0] < t[1] < t[2] < 1.8 and max(far) < .08
    return ok, "along the sheet the way through is longer than a bare cut by %.2f a with no lines, %.2f, %.2f, " \
        "%.2f a at b = 1, 1.25, 1.4; all but %.0f in 100 of that lies within 2 a of the middle" % (
            bare, *t, 100 * max(far))


def s3(mut=False):
    """what one reads who knows our plane only: 8 pi G x density = half the bend; by the sheet's own bends too"""
    ok = True; amount, ray = [], []
    for b in BS:
        half = lambda r: (1 - rp2(r, b)) / r ** 2 - 2 * rpp(r, b) / r
        k2 = lambda r: math.sqrt((1 + b * b) / (r ** 4 + b * b)) / r            # dy/ds over r
        k1 = lambda r: -rpp(r, b) / math.sqrt((1 + b * b) / (r ** 4 + b * b))   # the bend along; off flat bulk
        for r in (1.0, 1.3, 2.7):
            ok = ok and abs(half(r) - (2 * k1(r) * k2(r) + k2(r) ** 2 * (1 if not mut else -1))) < 1e-9
        amount.append(2 * out(lambda r: half(r) * 4 * PI * r * r * ds(r, b)) / (-16 * PI))  # a sharp cut: -16 pi a
        ray.append(2 * out(lambda r: -2 * rpp(r, b) / r * ds(r, b)) / -4)       # and -4/a on a ray through the middle
    inE = [[16 * l / (3 * PI * a) * q for q in amount] for a, l in zip(A, ELL)]  # 2a/G over 3 pi a^2/(8 G5), G5 = G l
    ok = ok and .74 < amount[2] < amount[0] < .82 and .79 < min(ray) and max(ray) < .83
    return ok, "the bend reads as less than nothing: %.2f, %.2f, %.2f of what a sharp cut of two flat skies reads, " \
        "on a ray %.2f to %.2f of it; by our plane's own law that is %.1e to %.1e E or %.1e to %.1e E, and it is " \
        "only bend" % (
            *amount, min(ray), max(ray), inE[0][2], inE[0][0], inE[1][2], inE[1][0])


def through(w, b, lobes, cut=False):
    """a wave over the waist, from its even and its odd half; cut: two flat skies joined at r = 1.  What gets over"""
    S = 60.0 if w > .3 else 1500.0
    if cut:
        R, sides = 1.0, None
    else:
        q = solve_ivp(lambda s, v: [v[1], rpp(v[0], b)] + [v[3], (lobes * (lobes + 1) / v[0] ** 2 + rpp(v[0], b) / v[0]
                      - w * w) * v[2], v[5], (lobes * (lobes + 1) / v[0] ** 2 + rpp(v[0], b) / v[0] - w * w) * v[4]],
                      (0, S), [1, 0, 1, 0, 0, 1], rtol=1e-9, atol=1e-11, method="DOP853").y[:, -1]
        R, sides = q[0], ((q[2], q[3]), (q[4], q[5]))
    g = lambda r: np.exp(1j * w * r) * ((1 + 1j / (w * r)) if lobes else 1)
    dg = lambda r: np.exp(1j * w * r) * ((1j * w - 1 / r - 1j / (w * r * r)) if lobes else 1j * w)
    refl = []
    if cut:                                                                     # u' jumps by 2u for a one-number field
        jump = 1.0 if lobes == 0 else 0.0
        for even in (True, False):
            top = (np.conj(dg(R)) - jump * np.conj(g(R))) if even else np.conj(g(R))
            bot = (dg(R) - jump * g(R)) if even else g(R)
            refl.append(-top / bot)
    else:
        for u, du in sides:
            refl.append(-(du * np.conj(g(R)) - u * np.conj(dg(R))) / (du * g(R) - u * dg(R)))
    return abs((refl[0] - refl[1]) / 2) ** 2


def s4(mut=False):
    """is it a coin to waves?  One-number field, light on a sharp cut; the width for long waves; a field at rest"""
    w = 1.03; cut = through(w, 0, 0, True); tube = [through(w, b, 0) for b in BS]; light = through(w, 0, 1, True)
    wide = [2 / (2 * out(lambda r: ds(r, b) / r ** 2)) for b in BS]             # a cut's radius with the same slow flow
    long = through(.02, 1.25, 0) / .02 ** 2; want = wide[1] ** 2 if not mut else 1.0
    rest = [quad(lambda r: ds(r, 1.25) / r ** 2, 10, np.inf)[0] * wide[1] / 2 * 100, 50.0]
    ok = abs(cut - w * w / (1 + w * w)) < 1e-9 and abs(tube[1] - .83) < .01 and abs(long / want - 1) < .01
    return ok, "at the README's colour a one-number field gets over a sharp cut with %.0f in 100, over the tube with " \
        "%.0f, %.0f, %.0f; light over a sharp cut with %.0f; to long waves the tube is a cut %.2f, %.2f, %.2f times " \
        "as wide; a still field that goes from our value to theirs is half-way at the waist, %.0f in 100 of the way " \
        "at 10 a" % (
            100 * cut, *[100 * t for t in tube], 100 * light, *wide, rest[0])


RATIO = lambda z: kv(1, z) / kv(2, z)                                            # the bulk outside, bent, reach 1


def pull(r, D):
    """static pull's height at r on the same sheet and on the other, l = 1, times 4 pi r (1 + D): sheets D apart"""
    def odd_even(k):
        t = np.tanh(k * D / 2); o = k * RATIO(k); return 1 / (k * t + o), 1 / (k / t + o)
    x, wg = np.polynomial.legendre.leggauss(16); hi = 60 / r; ed = np.linspace(0, hi, 260); s = np.zeros(2)
    for p, q in zip(ed[:-1], ed[1:]):
        m = (q - p) / 2 * x + (p + q) / 2; e, o = odd_even(1j * m); f = -m * np.exp(-m * r) * (q - p) / 2 * wg
        s += [np.sum(f * e.imag), np.sum(f * o.imag)]
    even, odd = s / (2 * PI ** 2 * r); even += 2 / (1 + D) / (4 * PI * r); n = 4 * PI * r * (1 + D)
    return (even + odd) / 2 * n, (even - odd) / 2 * n


def s5(mut=False):
    """a weight on our sheet and the same on theirs: how alike do they pull on one who stands on ours?"""
    law = (lambda r, D: D * D / (r * r + D * D)) if not mut else (lambda r, D: 1.0)   # mutant: each feels its own only
    near = [(1 - pull(r, D)[1] / pull(r, D)[0]) / law(r, D) for r, D in ((.02, .002), (.03, .001))]
    far = [(1 - pull(r, D)[1] / pull(r, D)[0]) / (7.5 * D * D / r ** 6) for r, D in ((40., .05), (60., .05))]
    one = pull(200., .02); D = [4.2 * a for a in A]
    at = [d * d / R / R for d, R in zip(D, (1e3 * A[0], 1e3 * A[1]))]
    met = [7.5 * d * d * l ** 4 / 5e-5 ** 6 for d, l in zip(D, ELL)]
    ok = max(abs(n - 1) for n in near) < .1 and max(abs(f - 1) for f in far) < .05 and abs(one[1] - 1) < 1e-3
    return ok, "a weight on theirs pulls on ours less by D^2/(R^2 + D^2) at R under l (sums over law %.2f, %.2f), by " \
        "7.5 D^2 l^4/R^6 beyond l (%.2f, %.2f): 1 part in %.0e at 1,000 a, and %.0e, %.0e at 5e-5 m" % (
            *near, *far, 1 / at[0], *met)


def seen(t, R, L, ours):
    """README light on one sheet inside R, in E; the front meets the mouth at t = 0, the last at t = L (c = 1)"""
    lo, hi = (max(0, -t), L - t) if ours else (max(0, t - L), t)
    return max(0.0, min(hi, R) - min(lo, R)) / L if hi > lo else 0.0


def s6(mut=False):
    """each sky's own books: the scale at R reads what is on both sheets; a mouth 'weighs' what isn't seen as light"""
    R, L = 5.0, 1.0; ok = True; rows = []
    both = 1 if not mut else 0                                                 # mutant: each sheet's gravity held apart
    for t in np.linspace(0, 4.9, 50):
        o, n = seen(t, R, L, True), seen(t, R, L, False)
        ours, theirs = o + both * n, n + both * o
        ok = ok and abs(ours - 1) < 1e-12 and abs(theirs - 1) < 1e-12           # neither sky's weight ever changes
        m1, m2 = ours - o, theirs - n
        ok = ok and abs(m1 - min(t, 1)) < 1e-12 and abs(m2 - max(1 - t, 0)) < 1e-12
    for t in (0.0, .5, 1.0, 4.9, 5.5, 6.1):
        o, n = seen(t, R, L, True), seen(t, R, L, False); rows.append("%.1f: %.1f, %.1f" % (t, n * both, o * both))
    gone = seen(6.1, R, L, False) == 0; r = .01
    near = [seen(t, r, L, False) for t in (.2, .5, .9)]; ok = ok and gone and max(abs(q - r) for q in near) < 1e-12
    return ok, "far weights: E in both skies, all along. What each takes its mouth to weigh, time: ours, theirs: %s " \
        "(their light passes the scale at 5 to 6); a scale nearer than the stream is long reads R/L throughout" % \
        "; ".join(rows)


def s7(mut=False):
    """758's coin beside it, own steps: ours 0, theirs E, a cut of width a in a bulk of its own on each side"""
    rows = []; ok = True
    for a in (1.41421356, 3.0, 30.0):
        n = 40000; m1, m2 = 0.0, 1.0; first = last = mid = None
        for k in range(n):
            f1, f2 = 1 - (m1 + .5 / n) / a ** 2, 1 - m2 / a ** 2
            if mut:
                f1 = f2 = 1 - 1 / a ** 2                                       # one gravity: both sides read one weight
            x = math.sqrt(f2 / f1); first = first or x; last = x; m1 += 1 / n; m2 -= x / n
            if k == n // 2 - 1:
                mid = m1 + m2
        ok = ok and abs(m2) < 1e-3; rows.append((a, first, last, mid))
    ok = ok and abs(rows[0][1] - .7071) < 1e-3 and rows[0][3] > 1.08 and abs(rows[2][3] - 1) < 1e-3
    return ok, "with two gravities held apart: %s. Same ends at every width; the colours and the surplus come from " \
        "the two gravities alone, for if both sides read one weight the two gates are one and no colour moves" % \
        "; ".join(
            "width %.2f, colours %.2f to %.2f, half-way %.3f E in all" % q for q in rows)


def s8(mut=False):
    """amounts: the weight that nobody sees fly off, the stream's length, what a near scale reads, the gate's change"""
    kg = [e / C ** 2 for e in E_J]; far = [t * C for t in WRITE_S]; near = [k / f for k, f in zip(kg, far)]
    clocks = [t * C / a for t, a in zip(WRITE_S, A)]; gate = [1 / c for c in clocks]
    show = [4.2 * a / l for a, l in zip(A, ELL)]
    ok = 160 < kg[0] < 180 and 6 < kg[1] < 7.5 and max(gate) < (1e-24 if not mut else 1e-30) and max(show) < 1e-7
    return ok, "%.0f or %.1f kg run off over there, seen here as weight without light; the stream is %.0e or %.0e m " \
        "long, so within a metre a scale reads %.0e or %.0e kg; the light on its way moves the gates by some %.0e, " \
        "%.0e; the length D shows in our gravity's strength as %.0e, %.0e" % (*kg, *far, *near, *gate, *show)


CHECKS = [("S1", s1), ("S2", s2), ("S3", s3), ("S4", s4), ("S5", s5), ("S6", s6), ("S7", s7), ("S8", s8)]


def table():
    """the words of COIN-789.tsv against the map: each 'now' has to stand on its line"""
    here = os.path.dirname(os.path.abspath(__file__)); rec = "research/warp-drive/docket68/chainmap.html"
    cand = []; d = here
    while os.path.dirname(d) != d:
        cand += [os.path.join(d, "chainmap.html"), os.path.join(d, rec)]; d = os.path.dirname(d)
    page = next((p for p in cand if os.path.exists(p)), None); tsv = os.path.join(here, "..", "COIN-789.tsv")
    if not page or not os.path.exists(tsv):
        print("map or table not here: nothing checked"); return 0
    lines = open(page, encoding="utf8").read().split("\n"); bad = n = 0
    for row in open(tsv, encoding="utf8").read().rstrip("\n").split("\n")[1:]:
        c = row.split("\t"); n += 1; first = int(c[0].split("-")[0]); last = int(c[0].split("-")[-1])
        if len(c) != 4 or c[1] not in "\n".join(lines[first - 1:last]):
            bad += 1; print("not on its line:", c[0], c[1][:70])
    print("COIN-789.tsv: %d rows, %d not found as given" % (n, bad)); return 1 if bad else 0


def main():
    if "--map" in sys.argv:
        return table()
    if "--mutants" in sys.argv:
        got = [(n, not f(True)[0]) for n, f in CHECKS]
        print("  ".join("%s %s" % (n, "caught" if c else "NOT CAUGHT") for n, c in got))
        print("mutants: %d of %d caught" % (sum(c for _, c in got), len(got)))
        return 0 if all(c for _, c in got) else 1
    bad = 0
    for n, f in CHECKS:
        ok, note = f(); bad += not ok; print("%-3s %s  %s" % (n, "ok " if ok else "BAD", note), flush=True)
    print("selftest: %d of %d" % (len(CHECKS) - bad, len(CHECKS))); return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
