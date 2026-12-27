#!/usr/bin/env python3
"""kinds_802.py -- which kind of hole or bridge serves a corridor with both ends in our own universe (item 802).
Page: KINDS-802.md; table: KINDS-802.tsv.  Own code, nothing of the record imported.

Units: m, s, kg where said; else the hole's radius c = a and its clock a/light speed.  Pairs: smallest, largest l.
  exact:    K1 (weight), K2 (shortest way through the depth), K4 (the bill), K5 (hands), K6 (lines against weight),
            K7 (books), K8 (loops), K10 (one sky or two), the length at which a string prefers to bead in K3.
  computed: K3 (the hanging hole: leading order in its thinness), K9's amounts, K11 (count of what is lacking).
  READ:     N = 2.5e28 bits, l5 = a/1.52e9, writes 3.7e25, 2.2e28, 9.3e28 clocks, lines at b = 1 1.9e9 and 7.7e7,
            doors 64 and 4e10 clocks, rim -4.6 to -17 E (record); strings bead for k r < 0.9 (2603.12332, p. 10);
            loop energy goes as exp(-d/2a) (1908.03273, eq. 2.20).
  recalled: a string beads e-fold in some 10 clocks.
  assumed:  Einstein's law in the bulk, one thin still plane with like sides, the bulk of 638 down to l.
Run: python3 kinds_802.py [--selftest | --mutants]
"""
import csv
import math
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
import sympy as sp
from scipy.integrate import quad

PI, C, G, HB = math.pi, 299792458.0, 6.6743e-11, 1.054571817e-34
L = (0.667e-9, 10.607e-6)
A = (8.5e-18, 2.1e-16)
ALPHA = 1 / 137.035999
L5 = 1 / 1.52e9                                                      # in units of a
LY = 9.4607e15
D = (("1 mm", 1e-3), ("1 m", 1.0), ("the Moon", 3.844e8), ("1 light year", LY))
WRITE = ((2.2e28 * A[0] / C,), (3.7e25 * A[1] / C, 9.3e28 * A[1] / C))  # s
LINES = (1.9e9, 7.7e7)
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def near(x, y, e=1e-2):
    return abs(x - y) <= e * abs(y)


def weight(i):
    """kg: 3 pi a^2 / (8 G5), G5 = G l"""
    return 3 * PI * A[i] ** 2 * C**2 / (8 * G * L[i])


def rs(r):
    """light's own measure of the way at a five-dimensional hole of radius 1"""
    return r + 0.5 * math.log((r - 1) / (r + 1))


def rsh(h):
    """the same at a height h by ruler, h small"""
    return 1 + 0.5 * math.log(h * h / 4)


def pr(v):
    return ", ".join("%.3g" % x for x in v)


# ------------------------------------------------------------------ the checks
def k1(mut=False):
    """weight and bits of a hole of the bulk with c = a"""
    M = [weight(i) * (1 if not mut else 4 / 3) for i in (0, 1)]
    bits = [2 * PI**2 * A[i] ** 3 / (4 * G * L[i] * HB / C**3 * math.log(2)) for i in (0, 1)]
    ok = near(M[0], 171, 0.02) and near(M[1], 6.7, 0.03)
    ok = ok and all(near(b, 2.5e28, 0.06) for b in bits)
    clock = [a / C for a in A]
    return ok, "E is %s kg, N %s bits, a clock %s s; 4 E is %s J" % (
        pr(M), pr(bits), pr(clock), pr([4 * m * C * C for m in M]))


def k2(mut=False):
    """the shortest way between two places of our plane through the depth, by ruler; light on it is never quicker"""
    rows, ok = [], True
    for i in (0, 1):
        l = L[i]
        for name, d in D:
            R = math.hypot(l, d / 2)
            t0 = math.asin(l / R)
            arc = 2 * quad(lambda s: l * math.exp(s) / math.sin(math.exp(s)), math.log(t0), math.log(PI / 2))[0]
            rule = 2 * l * math.asinh(d / (2 * l)) if not mut else 2 * l
            light = R * (PI - 2 * t0) / d
            ok = ok and near(arc, rule, 1e-6) and light >= 1
            rows.append((rule, light))
    # any path that dips, z = l + h sin: the squeeze is alike in time and length, so light's time is its flat length
    dip = lambda h: quad(lambda x: math.sqrt(1 + (h * PI * math.cos(PI * x)) ** 2), 0, 1)[0]
    ok = ok and dip(0.1) > 1 and dip(0) == 1 and near(rows[1][0], 28.2e-9, 0.02) and near(rows[7][0], 1.02e-3, 0.02)
    near_a = [rows[0][0] / A[0], rows[4][0] / A[1]]
    return ok and min(near_a) > 1e8, (
        "by ruler, through the depth, 1 mm, 1 m, Moon, 1 light year: %s m (small l), %s m (large); light on it "
        "takes %.2f d or more. Even 1 mm is %s radii: one round hole can't touch both places"
        % (pr([r[0] for r in rows[:4]]), pr([r[0] for r in rows[4:]]), rows[1][1], pr(near_a)))


def k3(mut=False):
    """a still thin hole (ball of two dimensions times a line) hung from P1 into the depth and up at Pn, on both sides"""
    p = 3 if not mut else 2                                          # free energy goes as (l/z)^p along the flat length
    m = 2 * 3
    I1 = quad(lambda u: u**3 / math.sqrt(1 - u**m), 0, 1)[0]
    I0 = quad(lambda u: 1 / math.sqrt(1 - u**m), 0, 1)[0]
    # shape z'^2 = (zm/z)^2p - 1; test the balance of forces: tension r/4G5 x bend = density r/2G5 x fall
    worst = 0.0
    for z in (0.2, 0.5, 0.8, 0.95):
        zp = math.sqrt(z ** (-2 * p) - 1)
        zpp = -p * z ** (-2 * p - 1)
        bend = zpp / (1 + zp**2) ** 1.5                              # flat bend, normal toward +z
        nz = 1 / math.sqrt(1 + zp**2)
        # metric (1/z)^2 (dx^2 + dz^2): bend = z (bend_flat) + nz (from the stretch); fall = -nz (away from the plane)
        k = z * bend + nz
        fall = -nz
        worst = max(worst, abs(0.5 * k + 1.0 * -fall * 1.0) / nz)
    d_zm, way = 2 * I1, I0 / I1
    out = []
    for i in (0, 1):
        r0 = 1.0
        out.append([8 * L[i] / (3 * PI * A[i]) * r0] + [L[i] * d_zm / d for _, d in D] + [d_zm * L[i] / L5])
    mouth = [A[i] * C**2 / (2 * G) for i in (0, 1)]                  # each end read as a hole of our own space
    bead = 27 * PI / 16                                              # equal weight: ball's area over string's
    S = lambda x: (PI**2 / 2) * (4 * x / (3 * PI)) ** 1.5 / (PI * x)
    rN = [math.sqrt(PI * A[i] / (4 * L[i])) for i in (0, 1)]         # as thick as N bits ask
    wN = [8 * L[i] / (3 * PI * A[i]) * rN[i] for i in (0, 1)]
    ok = worst < 1e-9 and near(d_zm, 0.862, 2e-3) and near(way, 2.816, 2e-3) and near(S(bead), 1, 1e-9)
    ok = ok and all(near(out[i][0], 2 * mouth[i] / weight(i), 1e-9) for i in (0, 1))
    return ok, (
        "forces balance to %.0e; deepest at %.3f d; along it %.2f d of light's way. As wide as the README at the "
        "plane it weighs %s E, each end a hole of our own space of %s kg; at its deepest it is %s times thinner (1 m; "
        "small, large l), %s (Moon). It is thinner than l5 "
        "past %s m. It prefers beads past %.1f radii of length. With just N bits: %s a wide, %s E"
        % (worst, 1 / d_zm, way, pr([o[0] for o in out]), pr(mouth), pr([1 / o[2] for o in out]),
           pr([1 / o[3] for o in out]),
           pr([o[5] for o in out]), bead, pr(rN), pr(wN)))


def k4(mut=False):
    """the sheet on the shared face, their clock k times ours: turn of the ball's radius less turn of light's count"""
    c, g5, k = sp.symbols("c G5 k", nonzero=True)
    E = 3 * sp.pi * c**2 / (8 * g5)
    jump = (1 / k) - (-1 if not mut else 1)                          # dr by light's own count: -1 before, 1/k after
    sheet = -sp.Rational(3) / (8 * sp.pi * g5) * jump / c * 2 * sp.pi**2 * c**3
    ratio = sp.simplify(sheet / E)
    ok = sp.simplify(ratio + 2 * (1 + 1 / k)) == 0 and ratio.subs(k, 1) == -4 and ratio.subs(k, -1) == 0
    pace = 6.674e-11 * (5.972e24 / 6.371e6 - 7.35e22 / 1.737e6 - 5.972e24 / 3.844e8) / C**2
    return ok and near(pace, 6.6e-10, 0.05), (
        "bill = %s E: -4 E with one clock for both ends, nought only if one runs backward. Earth to Moon the paces "
        "differ by %.1e, so -4 E to a few in 1e9; colours come out off by as much" % (ratio, pace))


def k5(mut=False):
    """what goes in at n along -n goes out at R n along R n: turned, or a mirror image?"""
    rng = np.random.default_rng(1)
    ok, note = True, []
    for dim in (3, 4):
        n = rng.normal(size=dim)
        n /= np.linalg.norm(n)
        H = np.eye(dim) - 2 * np.outer(n, n)
        opp = -np.eye(dim)
        x = np.eye(dim)[0]
        mir = np.eye(dim) - (2 if not mut else 0) * np.outer(x, x)
        keep = np.eye(dim)
        dets = [round(float(np.linalg.det(R @ H))) for R in (keep, opp, mir)]
        note.append(dets)
        straight = np.allclose(mir @ (np.eye(dim) - 2 * np.outer(-x, -x)), np.eye(dim))
        ok = ok and straight and dets[2] == 1
    ok = ok and note[0] == [-1, 1, 1] and note[1] == [-1, -1, 1]
    return ok, ("hand kept (+1) or mirrored (-1), on our plane / in the bulk: same point %d/%d, opposite point %d/%d, "
                "mirror point %d/%d. With the mirror point it goes straight on, unturned" % tuple(
                    v for pair in zip(*note) for v in pair))


def k6(mut=False):
    """a line's two poles in one universe draw each other; the two ends fall together"""
    rat = [LINES[i] ** 2 * HB * C / (4 * ALPHA) / (G * weight(i) ** 2) for i in (0, 1)]
    law = 64 / ((3 if not mut else 6) * PI**2)                       # lines at b = 1, half a push 3/(8 pi G l^2)
    ok = all(near(r, law, 0.12) for r in rat)
    t = [[PI / (2 * math.sqrt(2)) * math.sqrt(d**3 / (2 * (1 + rat[i]) * G * weight(i))) for _, d in D] for i in (0, 1)]
    bare = [PI / (2 * math.sqrt(2)) * math.sqrt(1 / (2 * G * weight(i))) for i in (0, 1)]
    stop = [(WRITE[i][-1] / t[i][1]) ** (2 / 3) for i in (0, 1)]
    return ok and near(t[0][1], 4100, 0.05), (
        "lines at b = 1 draw %s times as hard as weight (exact %.2f), so let go they meet after %s s (1 mm, 1 m, Moon, "
        "light year; small) and %s s (large); by weight alone %s s at 1 m. The longest write, %.3g and %.3g s, is over "
        "first from %s m on" % (pr(rat), law, pr(t[0]), pr(t[1]), pr(bare), WRITE[0][-1], WRITE[1][-1], pr(stop)))


def k7(mut=False):
    """one universe has one sum of weights and one centre of weight"""
    E, Mn, M1, d = sp.symbols("E M_n M_1 d", positive=True)
    before = (Mn * d, E + Mn + M1)                                   # README at P1 (place 0), mouths at 0 and d
    after = (E * d + (Mn - E if not mut else Mn) * d, E + (M1 + E if not mut else M1) + (Mn - E if not mut else Mn))
    ok = all(sp.expand(p - q) == 0 for p, q in zip(before, after))
    return ok, ("sum and centre stay only if our mouth gains E and theirs loses E: theirs weighs E or more before, "
                "ours is left with E. If neither changes the centre jumps by E d over all the weight")


def k8(mut=False):
    """loops in time with two far ends in one bulk: over with shift s, home through space"""
    # outside a still hole v = t + r* and u = t - r* never fall along a path in time (exact).  One way only: in at v,
    # out at u = v + s, and home from Pn to P1 costs d at least; no hop at Pn helps, its black face isn't joined
    rng = np.random.default_rng(2)
    one_way, d = 1e9, 50.0
    for _ in range(5000):
        s, wait = rng.uniform(-d * (1 if not mut else 3), 5), rng.exponential(1.0, 3)          # random waits
        v = rsh(10 ** rng.uniform(-9, -1)) + wait[0]
        one_way = min(one_way, (v + s + wait[1] + d + wait[2]) - (v - wait[0]))
    hop = -2 * rsh(L5)                                               # out of a white face, back in the black one, l5 up
    two = 2 * hop                                                    # if their black were joined to our white as well
    both = lambda h, s: 2 * s + 2 * 2 * rsh(h)
    ok = one_way > 0 and both(1e-3, 0) < 0 and near(hop, 41.7, 3e-3) and near(two, 83.4, 3e-3)
    g, ve = 9.80665, 2.2e4
    stand = (C / g, 3.844e8 / C / 6.6e-10, LY / C / (ve**2 / (2 * C**2)))
    ret = (3.844e8 * 1022 / C**2, LY * ve / C**2)
    yr = 3.15576e7
    return ok and near(stand[0] / yr, 0.97, 0.01), (
        "one way only: none for any shift down to -d (word home %.1f clocks after sending, at the least). Joined both "
        "ways at once: always, unless a pass takes %.1f clocks or more. An open pair may stand %.2f years (one end "
        "above the other on Earth, any height), %.0f years (Moon), %.1e years (1 light year, 22 km/s). A return "
        "must wait %.1e s (Moon), %.0f s (1 light year, 22 km/s) at the most"
        % (one_way, hop, stand[0] / yr, stand[1] / yr, stand[2] / yr, *ret))


def k9(mut=False):
    """energy below nought that runs round the loop, against the bill"""
    p = 1 if not mut else 0                                          # mutant: the bill as one quantum a line
    ex = [[d / (2 * A[i]) / math.log(10) for _, d in D] for i in (0, 1)]
    bill = [4 * weight(i) * C * C if p else LINES[i] * HB * C / A[i] for i in (0, 1)]
    side = [LINES[i] * HB * C / (16 * A[i]) / bill[i] for i in (0, 1)]    # ends side by side
    cold = [[LINES[i] * PI * HB * C / (12 * d) / bill[i] for _, d in D] for i in (0, 1)]
    ok = max(side) < 1e-19 and min(min(e) for e in ex) > 1e11 and cold[0][1] < 1e-36
    return ok, ("side by side it is %s of the bill; warm and 1 mm apart, down by 10^-%s more; cold, at 1 mm, 1 m, Moon, "
                "light year: %s (small), %s (large)" % (pr(side), pr([e[0] for e in ex]), pr(cold[0]), pr(cold[1])))


def k10(mut=False):
    """one sky or two: the turning-over map of the full hole, time kept or turned"""
    T, X, c = sp.symbols("T X c", real=True)
    F = sp.Function("F")
    s = X**2 - T**2
    maps = {"kept": (T, -X), "turned": (-T, -X) if not mut else (T, X)}
    ok, says = True, []
    for name, (T2, X2) in maps.items():
        J = sp.Matrix([[sp.diff(T2, T), sp.diff(T2, X)], [sp.diff(X2, T), sp.diff(X2, X)]])
        eta = sp.diag(-1, 1)
        iso = J.T * eta * J == eta and sp.simplify(F(X2**2 - T2**2) - F(s)) == 0
        xi = J * sp.Matrix([X, T])                                   # the still clock's direction, carried over
        same = sp.simplify(xi - sp.Matrix([X2, T2])) == sp.zeros(2, 1)
        up = J[0, 0] == 1
        says.append((name, bool(iso), bool(same), bool(up)))
        ok = ok and iso
    ok = ok and says[0][2:] == (False, True) and says[1][2:] == (True, False)
    return ok, ("both maps leave the whole hole as it is. Time kept: up stays up, the still clock's label turns over. "
                "Time turned: the label stays, up becomes down, so one universe so joined has no before and after")


MARKS = {
    # bulk, both ends ours, black and white in one, one way, size and weight, holder known, open for a write, README out,
    # order in time and laws in force, faces meet in one place
    "BRIDGE-TURNED": "1111100111", "ONE-SURFACE": "1111100111", "DOOR-RIM": "1111000111",
    "BOUNCE-DEEP": "1111100110", "BARE-BRIDGE": "1110110011", "SHARED-STATE": "1110110011", "SEWN": "1010111011",
    "HAIR-OUTSIDE": "1100100111", "LOOP-FIELDS": "1110100011", "TIME-TURNED": "1100111001", "HUNG-HOLE": "1110010011",
    "COLD-TUBE": "1110010011", "ONE-PLACE-BOUNCE": "1011100110", "COIN": "1100100110", "MASSLESS-CHARGE": "1100010110",
    "ZERO-LENGTH": "1100110010", "NECK": "1000110110", "CHARGED": "1111010000", "BORN-PAIR": "0110010011",
    "SPINNING": "1111010000", "RING-SPINNING": "1110010001", "SMOOTH-MIDDLE": "1111000000", "OTHER-LAW": "1100010100",
    "MOVING": "0101000110", "GROWING": "1000010110", "NOTHING-BUBBLE": "1000010010", "NO-HOLE": "1100010010",
    "BULK-BEND": "1100100110",
    "NO-TIME": "0000010010",
}


def k11(mut=False):
    """the table's order: by how few of ten things are lacking"""
    marks = dict(MARKS)
    if mut:                                                          # mutant: the skin taken as found
        marks["BRIDGE-TURNED"] = "1111110111"
    lack = {k: v.count("0") for k, v in marks.items()}
    ok = min(lack.values()) == 2 and [k for k in lack if lack[k] == 2] == ["BRIDGE-TURNED", "ONE-SURFACE"]
    f = os.path.join(HERE, "KINDS-802.tsv")
    seen = "table not found"
    if os.path.exists(f):
        rows = list(csv.DictReader(open(f, encoding="utf-8"), delimiter="\t"))
        order = [int(r["lacking"]) for r in rows]
        same = {r["id"]: r["ten marks"].replace(" ", "") for r in rows} == marks
        ok = ok and same and order == sorted(order) and all(int(r["lacking"]) == lack[r["id"]] for r in rows)
        seen = "table agrees: %s" % same
    else:
        ok = False
    return ok, "%d kinds; lacking nothing or one thing: none; two: %s; %s" % (
        len(lack), ", ".join(k for k in lack if lack[k] == 2), seen)


def k12(mut=False):
    """the trip by our one clock: from 3 radii off P1 to 3 radii off Pn, face joined to face with shift s"""
    trip = 2 * rs(3.0) if not mut else 2 * 3.0
    # sent at t = v - r*(3), seen at t' = u + r*(3), u = v + s: the endless parts of both clocks drop out
    v = 7.3
    seen = (v + rs(3.0)) - (v - rs(3.0))
    sec = [trip * a / C for a in A]
    lead = [d / C for _, d in D]
    door = [64 / 2.2e28, 64 / 3.7e25, 4e10 / 3.7e25, 4e10 / 9.3e28]
    ok = near(trip, 5.307, 1e-3) and near(seen, trip, 1e-12) and max(sec) < 1e-22 and door[2] < 1e-14
    return ok, ("our clock counts %.1f clocks + the shift, %s s: 'never gets there' at the one end and 'always was on "
                "its way' at the other cancel. Light outside takes %s s. Open for %s of a write (warm), %s (cold)"
                % (trip, pr(sec), pr(lead), pr(door[:2]), pr(door[2:])))


CHECKS = [k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11, k12]


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "--selftest"
    good, t0 = 0, time.time()
    for f in CHECKS:
        ok, msg = f(mode == "--mutants")
        ok = (not ok) if mode == "--mutants" else ok
        good += bool(ok)
        word = ("caught" if ok else "NOT CAUGHT") if mode == "--mutants" else ("ok" if ok else "FAIL")
        print("%-4s %-10s %s" % (f.__name__.upper(), word, "" if mode == "--mutants" else msg))
    end = "mutants caught" if mode == "--mutants" else "good"
    print("%d of %d %s, %.1f s" % (good, len(CHECKS), end, time.time() - t0))
    return 0 if good == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())
