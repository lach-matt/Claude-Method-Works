#!/usr/bin/env python3
"""check_kinds_802.py -- second reader of KINDS-802.md, its table and script (item 802).  Page: CHECK-KINDS-802.md.

Own code and other roads; nothing of kinds_802.py is imported.  Its table KINDS-802.tsv is read by c10 only.
Units: a = c = the hole's radius, clock a/light speed, unless m, s, kg are written.  Pairs: smallest, largest l.
  exact:    c1 (distance), c4 (even heat), c5 (bill, by a smooth turn), c6 (size against books), c7 (loops), c8,
            c9 (skies), c12 (sides of a door).
  computed: c2 (hung thread, leading order in its thinness), c3 (beads, one wave equation), c10 (count),
            c11 (falling ends).
  argued:   c9's 'one mouth' and c12 write out an argument, they don't compute it; c9's amounts are sums.
  recalled: the wave equation of c3; it is tested by its known edge, k r = 0.876.
  READ:     l5 = a/1.52e9, N = 2.5e28 bits, writes 2.2e28 | 3.7e25, 9.3e28 clocks (record).
  my marks: c10's own marks are judgements; the page gives the ground of each.
Run: python3 check_kinds_802.py [--selftest | --mutants]
"""
import csv
import math
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq
from scipy.special import beta, hyp2f1

PI, C, G = math.pi, 299792458.0, 6.6743e-11
L, A = (0.667e-9, 10.607e-6), (8.5e-18, 2.1e-16)
L5 = 1 / 1.52e9                                                      # in a
MOON, LY, YEAR = 3.844e8, 9.4607e15, 3.15576e7
WRITES = ((2.2e28 * A[0] / C,), (3.7e25 * A[1] / C, 9.3e28 * A[1] / C))
TSV = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "kinds", "KINDS-802.tsv")


def near(x, y, e=1e-2):
    return abs(x - y) <= e * abs(y)


def E(i):
    """the README's energy as a weight, kg: a hole of the bulk with radius a"""
    return 3 * PI * A[i] ** 2 * C * C / (8 * G * L[i])


def pr(v):
    return ", ".join("%.3g" % x for x in v)


def c1(mut=False):
    """a round hole that touches both places: its radius and weight"""
    ok, half, w = True, [], []
    for i in (0, 1):
        d = 1e-3
        rule = L[i] * math.acosh(1 + d * d / (2 * L[i] ** 2))        # distance in a space of even negative bend
        half.append(rule / 2 / A[i])
        w.append((d / 2) * C * C / (2 * G) / E(i))                   # wider than l it is a hole of our own space
        ok = ok and near(rule, (1.9e-8, 9.64e-5)[i], 5e-3)
    if mut:
        half = [h * 1e-9 for h in half]
    return ok and min(half) > 1e9, "1 mm apart: radius %s a at the least, weight %s E" % (pr(half), pr(w))


def c2(mut=False):
    """the thread hung through the depth: shape, weight, ends that fall, and what is left of it at weight E"""
    # still: r = r0 l/z.  Free energy r/4G5 x clock l/z x length l/z: the sum of z^-3 ds.  Depth from Euler's integral
    p = 3 if not mut else 2
    dz = 2 * beta((p + 1) / (2 * p), 0.5) / (2 * p)                  # d over the greatest depth
    # is that shape still?  Push it sideways a little: the sum of ds/z^3 must not change at first order
    z = np.sin(np.linspace(0.05, PI / 2 - 1e-6, 40001))              # z over the greatest depth
    x = z ** (p + 1) / (p + 1) * hyp2f1(0.5, (p + 1) / (2 * p), (p + 1) / (2 * p) + 1, z ** (2 * p))
    run = (z - z[0]) / (z[-1] - z[0])
    first = []
    for m in (1, 2, 3):
        cost = lambda e: float(np.sum(np.hypot(np.diff(x + e * np.sin(m * PI * run)), np.diff(z))
                                      * ((z[1:] + z[:-1]) / 2) ** -3.0))
        first.append(abs(cost(1e-3) - cost(-1e-3)) / 2e-3)
    each = quad(lambda q: q**-3 / 2, 1, np.inf)[0]                   # r/2G5 a length, clock l/z, length l dz/z; q = z/l
    w = [4 * each * A[i] * C * C / G / E(i) for i in (0, 1)]         # both ends, both sides, r0 = a
    fall = [PI / (2 * math.sqrt(2)) * math.sqrt(1 / (G * w[i] * E(i))) for i in (0, 1)]
    thin = [1 / w[i] / L5 for i in (0, 1)]                           # width at the plane, in l5, that weighs E
    wide = [math.sqrt(PI * A[i] / (4 * L[i])) for i in (0, 1)]       # width that has room for N bits
    room = [(1 / w[i] / wide[i]) ** 2 for i in (0, 1)]
    ok = near(1 / dz, 1.160, 2e-3) and near(w[0], 6.66e7, 0.01) and near(w[1], 4.29e10, 0.01)
    ok = ok and max(first) < 2e-3 and fall[0] < 2 and fall[1] < 0.3 and thin[0] > 1 > thin[1]
    return ok, ("deepest at %.3f d; weight %s E if a wide at the plane; the two ends, holes of our own space, meet "
                "after %s s at 1 m. A thread that weighs E is %s l5 wide and has room for %s of the bits"
                % (1 / dz, pr(w), pr(fall), pr(thin), pr(room)))


def beads(k, wall=45, n=9000):
    """greatest growth, squared, of a dent with k r0 on a string of radius r0 = 1 (2M = 1)"""
    M, mu = 0.5, k
    y = np.linspace(-wall, 45 + 12 / mu, n)                         # light's own count of the way
    r = np.empty_like(y)
    r[0] = 1 + math.exp(y[0] - 1)
    q = 1.0
    for j, v in enumerate(y):
        if v < -30:
            q = 1 + math.exp(v - 1)
        else:
            for _ in range(60):
                step = (q + math.log(max(q - 1, 1e-300)) - v) * (q - 1) / q
                q = max(q - step, 1 + (q - 1) * 0.05)
                if abs(step) < 1e-13 * q:
                    break
        r[j] = q
    f = 1 - 1 / r
    top = 24 * M * (M - r) * mu**2 + 6 * r**3 * (r - 4 * M) * mu**4
    V = f * (2 * M / r**3 + mu**2 + top / (2 * M + r**3 * mu**2) ** 2)
    h = y[1] - y[0]
    return -eigh_tridiagonal(V[1:-1] + 2 / h**2, np.full(len(y) - 3, -1 / h**2), select="i", select_range=(0, 0))[0][0]


def c3(mut=False):
    """how soon the thread beads"""
    w1, w2 = (math.sqrt(beads(k, 400, 30000)) for k in (0.84, 0.86))  # growth falls straight to nought at the edge
    edge = 0.86 + 0.02 * w2 / (w1 - w2)
    best = max(beads(k) for k in (0.36, 0.42, 0.48, 0.54, 0.6))
    grow = math.sqrt(best) if not mut else math.sqrt(best) * 3
    return near(edge, 0.876, 5e-3) and near(1 / grow, 11, 0.05), (
        "dents longer than 2 pi/%.3f r0 grow; the quickest e-fold in %.1f of the clocks of its width at the "
        "plane, alike "
        "all along by our clock. A thread of weight E: %s clocks"
        % (edge, 1 / grow, pr([1 / grow * 1.5e-8, 1 / grow * 2.3e-11])))


def c4(mut=False):
    """a still warm hole has one heat all over: how thin may the thread be if its ends are balls a wide?"""
    ball, thread = lambda c: 1 / (2 * PI * c), lambda r: 1 / (4 * PI * r)
    r = brentq(lambda q: thread(q) - ball(1.0), 1e-3, 10)
    w = [8 * L[i] / (3 * PI * A[i]) * r * (1 if not mut else 1e-9) for i in (0, 1)]
    return near(r, 0.5, 1e-9) and min(w) > 1e7, (
        "thread %.2f a wide at the plane, so the whole weighs %s E: no still warm filled shape is light" % (r, pr(w)))


def c5(mut=False):
    """the bill by a smooth turn: size R with R' from -1 to 1/k by crossing light's own count, no sheet law used"""
    out = []
    for k in (1.0, 2.0, 1e9):
        for eps in (1e-2, 1e-3):
            def f(x):
                t = math.tanh(x / eps)
                s = (1 / k + 1) / 2
                Rpp = s / eps / math.cosh(x / eps) ** 2 if abs(x / eps) < 300 else 0.0
                R = 1 + s * eps * math.log(2 * math.cosh(x / eps)) + (1 / k - 1) / 2 * x if abs(x / eps) < 300 else 1.0
                del t
                # Einstein on a ray: -3 R''/R = 8 pi G5 T; room 2 pi^2 R^3; E = 3 pi/(8 G5)
                return -3 * Rpp / R / (8 * PI) * 2 * PI**2 * R**3 / (3 * PI / 8)
            val = quad(f, -30 * eps, 30 * eps, points=[0], limit=400)[0]
        out.append(val if not mut else val / 2)
    ok = near(out[0], -4, 0.01) and near(out[1], -3, 0.01) and near(out[2], -2, 0.01)
    return ok, "their clock 1, 2, 1e9 times ours: %s E. k = 1 keeps E whole; it is a choice, not forced" % pr(out)


def c6(mut=False):
    """one shared face against the books of one universe"""
    # empty outside: size^2 = weight.  Books: ours x E, theirs (1 - x) E when a share x is over
    x = np.linspace(0, 1, 100001)
    ours, theirs = np.sqrt(x), np.sqrt(1 - x)
    same = x[np.argmin(abs(ours - theirs))]
    if mut:
        theirs = ours
    bad = float(np.mean(abs(ours - theirs) > 1e-3))
    # bridge that has its face beforehand: both weigh E; after: 2 E and nought
    after = (math.sqrt(2), 0.0)
    # what far scales read, the README's own E counted: coin's books, bridge's books
    sums = [(1 + 0 + 1, 1 + 0 + 1), (1 + 1 + 1, 2 + 0 + 1)]
    ok = bad > 0.99 and near(same, 0.5) and all(p == q for p, q in sums)
    return ok, ("the two sizes agree at one moment only, half-way (%.2f), at %.3f a. Face there beforehand on "
                "both sides: "
                "E and E, after it %.2f a and %.0f. Far scale, README counted: %d E or %d E"
                % (same, math.sqrt(same), after[0], after[1], sums[0][0], sums[1][0]))


def c7(mut=False):
    """loops with moving ends, only our black joined to their white"""
    rng = np.random.default_rng(5)
    least, never = 1e9, True
    for _ in range(20000):
        d = 10 ** rng.uniform(-1, 3)
        v = rng.uniform(-0.999, 0.999)
        now = v * d                                                  # 'at once' in the frame of an end that moves at v
        if mut:
            now = -1.01 * d
        least = min(least, (now + d) / d)
    # the mouths' own clocks held together: ours moves off at b and never turns: gain t (1 - 1/g) against the way b t
    for b in np.linspace(1e-3, 0.9999, 2000):
        never = never and 1 - math.sqrt(1 - b * b) < b
    pace = G * (5.972e24 / 6.371e6 - 7.35e22 / 1.737e6 - 5.972e24 / MOON) / C**2 + (1022.0 / C) ** 2 * -0.5
    ours_on_earth = MOON / C / pace / YEAR
    star = LY / C / (2.2e4**2 / (2 * C * C)) / YEAR
    gone = 2.2e4 * star * YEAR / LY
    ok = least > 0 and never and pace > 0 and near(ours_on_earth, 62, 0.03)
    return ok, ("out 'at once' for any end's now: home at the least %.1e of d after sending. Mouths' own clocks held "
                "together: a loop only if OUR end's clock is the slow one (we on Earth, Pn on the Moon: %.0f "
                "years; the other way round: "
                "never). An end that drifts off straight: never; at 22 km/s it is %.0f light years away when "
                "the page's %.1e "
                "years are over" % (least, ours_on_earth, gone, star))


def c8(mut=False):
    """beating light outside: a matter of the shift, and the same debt as the bill"""
    r3 = 3 + 0.5 * math.log(0.5)
    trip = 2 * r3                                                    # 3 a to 3 a, shift nought
    rows = []
    for i in (0, 1):
        d = 1.0 / A[i]
        for s in (0.0, d):
            inside, outside = trip + s, d
            both = 2 * s - 4 * -(1 + 0.5 * math.log(L5**2 / 4)) + 4 * 0     # two passes, two hops down to l5
            rows.append((inside < outside, both < 0))
    if mut:
        rows = [(not p, q) for p, q in rows]
    ok = rows[0] == (True, True) and rows[1] == (False, False) and rows[2] == (True, True) and rows[3] == (False, False)
    least = [2 * -(1 + 0.5 * math.log(L5**2 / 4)) * A[i] for i in (0, 1)]
    return ok, ("shift nought: sooner than light outside; shift d or more: no sooner, and even joined both ways "
                "no loop once "
                "d is over %s m. The bill is -4 E for every shift" % pr(least))


def c9(mut=False):
    """two skies counted as one: one place or two?"""
    # map of a two-sky hole to itself keeps the size r of every ball; so the far mouth lies where the near one lies
    far = 0.0 if not mut else 1.0
    pull = [G * E(i) / C**2 for i in (0, 1)]                         # each mouth's mark on the other's place at 1 m
    tide = [G * E(i) * A[i] ** 2 / C**2 for i in (0, 1)]
    ok = far == 0.0 and near(pull[0], 1.28e-25, 0.02) and pull[1] < 1e-26
    return ok, ("counted as one, a two-sky hole gives ONE mouth, sewn to its opposite points. Two places need "
                "two holes in each "
                "sky, and then each feels the other: %s at 1 m (clock), %s (tide)" % (pr(pull), pr(tide)))


TESTS = ("bulk", "both ends ours", "black and white", "772", "size and weight", "holder", "open for a write",
         "README out", "laws and order", "one place")
# my marks: strict 772 = nothing goes in at Pn; '?' = passes only if 772 means that nothing from Pn reaches us
MINE = {"BRIDGE-TURNED": "111?000111", "ONE-SURFACE": "111?000111", "DOOR-RIM": "111?000111",
        "BOUNCE-DEEP": "111?000110", "BARE-BRIDGE": "111?110011", "MOVING": "0111000110",
        "GROWING": "1100010100", "NO-HOLE": "1100010010", "NOTHING-BUBBLE": "1000010010", "NO-TIME": "0100010010"}


def c10(mut=False):
    """the count: how firm is its order?"""
    if not os.path.exists(TSV):
        return False, "table not found"
    rows = list(csv.DictReader(open(TSV, encoding="utf-8"), delimiter="\t"))
    ids = [r["id"] for r in rows]
    X = 1 - np.array([[int(c) for c in r["ten marks"].replace(" ", "")] for r in rows])
    ok = len(ids) == 29 and all(X[j].sum() == int(rows[j]["lacking"]) for j in range(29))
    top = {ids.index("BRIDGE-TURNED"), ids.index("ONE-SURFACE")}
    lost = []
    for t in range(10):
        s = np.delete(X, t, 1).sum(1)
        if not top >= set(np.flatnonzero(s == s.min())):
            lost.append(TESTS[t])
    rng = np.random.default_rng(3)
    W = rng.dirichlet(np.ones(10), 40000)
    first = np.argmin(W @ X.T, 1)
    share = float(np.mean(np.isin(first, list(top))))
    must = [j for j in range(29) if X[j][[0, 1, 7]].sum() == 0]      # bulk, both ends ours, README out: musts
    gate = np.array(must)[np.argmin(W @ X[must].T, 1)]
    held = float(np.mean(np.isin(gate, list(top))))
    rival = sorted({ids[j] for j in gate} - {ids[j] for j in top})
    lack = {}
    for name, marks in MINE.items():
        lack[name] = (marks.count("0"), marks.count("0") + marks.count("?"))
    if mut:
        lack["BARE-BRIDGE"] = (3, 3)
    near5 = {k: lack[k] for k in ("BRIDGE-TURNED", "ONE-SURFACE", "DOOR-RIM", "BOUNCE-DEEP", "BARE-BRIDGE")}
    ok = ok and all(near5["BARE-BRIDGE"][j] < min(v[j] for k, v in near5.items() if k != "BARE-BRIDGE") for j in (0, 1))
    ok = ok and lack["DOOR-RIM"] == lack["BRIDGE-TURNED"]
    return ok, ("page's marks: no longer alone in front if left out: %s; in front for %.0f in 100 of random weights; "
                "with bulk, both ends ours and README out as musts %.0f in 100 (else %s). With one measure for "
                "all, lacking "
                "(772 lenient, strict): %s" % (", ".join(lost) or "none", 100 * share, 100 * held, ", "
                "".join(rival), lack))


def c11(mut=False):
    """the ends let go, both of weight E, lines at 2.16 times the weight's pull: before the write is over?"""
    law = 64 / (3 * PI**2)
    out = []
    for i in (0, 1):
        g = 2 * G * E(i) * (1 + law) * (1 if not mut else 1e-3)
        # by steps: half-way fall in Kepler's parameter, t = sqrt(d^3/(2 g)) (h + sin h cos h) at h = pi/2
        out.append(math.sqrt(1 / (2 * g)) * (PI / 2))
    ok = near(out[0], 4.1e3, 0.05) and near(out[1], 2.1e4, 0.05) and out[1] < WRITES[1][1] and out[0] > WRITES[0][0]
    return ok, ("at 1 m they meet after %s s; writes take %s and %s s: with the large mouth the longest write "
                "is too long"
                % (pr(out), pr(WRITES[0]), pr(WRITES[1])))


def c12(mut=False):
    """a door cut at two far places has four sides; space flows straight through"""
    # sides: (place, front or back).  A straight way: in at the front of one, out at the back of the other
    sew = {("P1", "front"): ("Pn", "back"), ("Pn", "front"): ("P1", "back")}
    if mut:
        sew.pop(("Pn", "front"))
    back_home = [k for k, v in sew.items() if k[0] == "Pn" and v[0] == "P1"]
    return len(back_home) == 1, ("the straight flow of the door also carries from Pn's front to P1's back: "
                                 "against 772, unless "
                                 "it runs in on both sides here and out on both sides there (not worked)")


CHECKS = [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12]


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "--selftest"
    good, t0 = 0, time.time()
    for f in CHECKS:
        ok, msg = f(mode == "--mutants")
        ok = (not ok) if mode == "--mutants" else ok
        good += bool(ok)
        word = ("caught" if ok else "NOT CAUGHT") if mode == "--mutants" else ("ok" if ok else "FAIL")
        print("%-4s %-10s %s" % (f.__name__, word, "" if mode == "--mutants" else msg))
    end = "mutants caught" if mode == "--mutants" else "good"
    print("%d of %d %s, %.1f s" % (good, len(CHECKS), end, time.time() - t0))
    return 0 if good == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())
