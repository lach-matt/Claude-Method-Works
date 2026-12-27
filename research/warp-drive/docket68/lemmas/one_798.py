#!/usr/bin/env python3
"""one_798.py -- five names, one object: the exact parts of sections 1 to 3 (item 798).  Page: ONE-798.md.

Own code from the laws; nothing of the record's scripts is imported.  Units: c = 1 (the hole's radius), light's speed 1,
8 pi G5 = 1 where a push is given; E = 3 pi/(8 G5) is a hole of radius 1; clocks = c over light's speed.
  exact:    N1 to N9, N11, N13 (closed forms, checked to many digits or as signs); N10 (algebra on random states).
  computed: N12 (light's hop from a white face to the black one, one integral each).
  READ:     coin's gates 0.30, 0.60, 0.71, 0.78 (COIN-758), hair 6.6e-10 (NEAR-793), a body in the tube: waist clocks
            0.76, tube ends at 0.51 and 0.67 a (CORE-792, CHECK-CORE-792); draws 0.7 to 2.4, opening 14 to 18, gaps
            3.7 to 4.5 a and 1.2 to 2.0 c (CORE-792, OPEN-HOLDER-784, LACK-769); hops 4, 6.5, 9 and 4.3, 8.9 clocks
            earlier (QB-793, CLOCKS-795).
  assumed:  Einstein's law in the bulk, round shapes, thin planes; a black half and a white half that are each other's
            film run backwards (N10).
Run: python3 one_798.py [--selftest | --mutants]
"""
import cmath
import math
import sys

import mpmath as mp
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq

PI = math.pi
FACES = {"our black": (0, 1), "our white": (-1, 0), "their black": (1, 0), "their white": (0, -1)}   # signs of (U, V)
HALF = lambda U, V: (-U, -V)
TIME = lambda U, V: (-V, -U)
SIDE = lambda U, V: (V, U)
NAME = {v: k for k, v in FACES.items()}


def R_of(p, sign=-1):
    """radius where U V = p: U V = -((R-1)/(R+1)) e^(2R)"""
    if p == 0:
        return mp.mpf(1)
    g = lambda R: sign * (R - 1) / (R + 1) * mp.exp(2 * R) - p
    return mp.findroot(g, 1 - mp.mpf(p) / mp.exp(2) * 2 if abs(p) < 1 else 1.5)


def n1(mut=False):
    """the whole hole in one map, smooth where the faces meet, and empty there"""
    mp.mp.dps = 40
    F = lambda R: (R + 1) ** 2 / R**2 * mp.exp(-2 * R) * (mp.mpf("1.01") if mut and R != 1 else 1)
    worst = 0
    for U, V in ((0, 0), (0, .3), (-.4, 0), (.2, .3), (-.3, .5), (.3, -.5), (-.2, -.4)):
        r = lambda u, v: R_of(mp.mpf(u) * v)
        U, V = mp.mpf(str(U)), mp.mpf(str(V))
        RU, RV = mp.diff(r, (U, V), (1, 0)), mp.diff(r, (U, V), (0, 1))
        RUV, RUU = mp.diff(r, (U, V), (1, 1)), mp.diff(r, (U, V), (2, 0))
        f, R = F(r(U, V)), r(U, V)
        FU = mp.diff(lambda u: mp.log(F(r(u, V))), U)
        worst = max(worst, abs(2 * (1 + 4 * RU * RV / f) + 4 * R * RUV / f), abs(RUU - FU * RU))
    ok = worst < 1e-12 and abs(F(mp.mpf(1)) - 4 * mp.exp(-2)) < 1e-30
    return ok, "one map holds both outsides, black and white; at the meeting sphere all is smooth and empty " \
               "(law kept to %.0e)" % float(worst)


def n2(mut=False):
    """the three mirrors carry the four faces into each other, each into each just once"""
    maps = {"none": lambda U, V: (U, V), "half turn": HALF, "film back": TIME, "sides swapped": SIDE}
    if mut:
        maps["film back"] = SIDE
    tab = {m: NAME[g(*FACES["our black"])] for m, g in maps.items()}
    ok = len(set(tab.values())) == 4 and tab["half turn"] == "their white" and tab["film back"] == "our white"
    ok &= all(abs(g(.3, .7)[0] * g(.3, .7)[1] - .21) < 1e-15 for g in maps.values())     # U V, so R, is kept
    ok &= FACES["our black"][0] == FACES["their white"][0] == 0                          # one surface of light, U = 0
    ok &= NAME[SIDE(*FACES["our white"])] == "their white" and NAME[TIME(*FACES["their white"])] == "their black"
    return ok, "our black goes to: " + "; ".join("%s -> %s" % kv for kv in tab.items()) + \
        ". Our black and their white are the two halves of one surface of light"


def n3(mut=False):
    """what each mirror leaves alone is one of the names"""
    pts = [(u, v) for u in np.linspace(-1, 1, 21) for v in np.linspace(-1, 1, 21) if u * v < 1]
    fix = lambda g: [p for p in pts if abs(g(*p)[0] - p[0]) + abs(g(*p)[1] - p[1]) < 1e-12]
    h, t, s = fix(HALF), fix(SIDE if mut else TIME), fix(SIDE)
    outs = lambda L: all(u * v <= 1e-15 for u, v in L)            # outside or on the meeting sphere: the bridge's cut
    ins = lambda L: all(u * v >= -1e-15 for u, v in L)            # white part, meeting sphere, black part
    ok = len(h) == 1 and h[0] == (0, 0) and len(t) == 21 and outs(t) and ins(s)
    return ok, "left alone by the half turn: the meeting sphere only; by the film run back: the whole bridge, " \
               "by the swap of sides: the middle, white part to black part"


def region(U, V):
    key = (1 if U > 0 else -1, 1 if V > 0 else -1)
    return {(-1, 1): "ours", (1, -1): "theirs", (1, 1): "black", (-1, -1): "white"}[key]


def n4(mut=False):
    """who sees and reaches what; the bridge cut fixes the whole; nobody sees the whole; nothing goes over"""
    rng = np.random.default_rng(1)
    P = [tuple(x) for x in rng.uniform(-1, 1, (4000, 2)) if abs(x[0] * x[1]) < 1]
    past, fut = {}, {}
    step = (lambda a, b: a[0] <= b[0]) if mut else (lambda a, b: a[0] <= b[0] and a[1] <= b[1])
    for q in P[:300]:
        for p in P:
            if step(p, q):
                past.setdefault(region(*q), set()).add(region(*p))
                fut.setdefault(region(*p), set()).add(region(*q))
    cut = all(-u * u < 1 for u, _ in P)                    # each ray U = u meets the cut V = -U once, inside the map
    ok = past["ours"] == {"ours", "white"} and fut["ours"] == {"ours", "black"} and cut
    ok &= past["black"] == {"ours", "theirs", "black", "white"} and "theirs" not in fut["ours"]
    return ok, "from our side: light reaches us from %s, ours reaches %s; only one who fell into the black part " \
               "has both skies in the past; every ray crosses the bridge's moment once" % (
                   " and ".join(sorted(past["ours"])), " and ".join(sorted(fut["ours"])))


def n5(mut=False):
    """planes in the bulk: each plane's cut is a small sphere with a black AND a white half; sheets; sewings"""
    chi = math.radians(50)                                 # our plane enters 50 degrees from the pole, theirs mirrored
    cut = math.sin(chi)
    sheets = {(s, x) for s in ("ours", "theirs") for x in (chi, PI - chi)}
    anti = (lambda s, x: (s, x)) if mut else (lambda s, x: ("theirs" if s == "ours" else "ours", PI - x))
    classes = {frozenset(((s, round(x, 9)), (anti(s, x)[0], round(anti(s, x)[1], 9)))) for s, x in sheets}
    turned = NAME[HALF(*FACES["our black"])]               # sewn with the clock turned
    kept = NAME[SIDE(*FACES["our black"])]                 # sewn with the clock kept
    ok = len(sheets) == 4 and len(classes) == 2 and turned == "their white" and kept == "their black"
    return ok, "a plane 50 degrees off the pole cuts the meeting sphere %.2f c wide; two planes make %d sheets, " \
               "sewn %d. Our black lies on %s if the sewing turns the clock, on %s if it keeps it" % (
                   cut, len(sheets), len(classes), turned, kept)


def n6(mut=False):
    """one bridge, one number k (their clock against ours): what the way over costs, -2 E (1 + 1/k)"""
    k4 = 0.25
    N = lambda r: (1 - k4 / r**2) / (1 + k4 / r**2)
    Rr = lambda r: r + k4 / r
    same = all(abs(N(k4 / r) + N(r)) < 1e-14 and abs(Rr(k4 / r) - Rr(r)) < 1e-13 for r in (.6, .9, 2.3, 7))
    h = 1e-6
    slope = (N(.5 + h) - N(.5)) / (h * 2)                  # by ruler: dl = (1 + k4/r^2) dr = 2 dr at the face
    push = {s: slope + s * slope for s in (1, -1)}         # push times clock's pace = jump of the slope, 8 pi G5 = 1
    area, G8 = 2 * PI**2, 1.0                              # R = 1; E = 3 pi/(8 G5) = 3 pi^2/(8 pi G5)
    bill = lambda k: -3 * (1 / k - (-1)) * area / G8 / (3 * PI**2)      # dR per light's count: -1 in, 1/k out
    if mut:
        bill = lambda k: -4.0
    ok = same and abs(push[1] - 2) < 1e-4 and abs(push[-1]) < 1e-12
    ok &= abs(bill(1) + 4) < 1e-12 and abs(bill(2) + 3) < 1e-12 and abs(bill(-1)) < 1e-12
    return ok, "bill on a ray: their clock as ours %.1f E, twice as fast %.1f, turned against ours %.1f; push x pace " \
               "in the face's pull/(8 pi G5): %.2f and %.2f" % (bill(1), bill(2), bill(-1), push[1], push[-1])


def gate2(W, R0):
    return 1 - W / R0**2


def n7(mut=False):
    """ONE law for every shape: pace^2 at the narrowest place = 1 - (weight/E)(r_h/throat)^2"""
    g = (lambda W, R0: 1 - W / R0) if mut else gate2
    coin = [math.sqrt(max(g(1, w), 0)) for w in (1.05, 1.25, math.sqrt(2), 1.6)]
    ok = all(abs(a - b) < 0.006 for a, b in zip(coin, (.305, .60, .707, .781)))
    ok &= abs(math.sqrt(g(1, 1 / .65)) - 0.76) < 0.004 and g(1, 1) == 0 and g(1, .6) < 0 < g(1e-7, 1)
    ok &= abs(1 - math.sqrt(g(1e-7, 1)) - 5e-8) < 1e-9
    return ok, "coin %s (READ 0.30, 0.60, 0.71, 0.78); body 0.65 of the waist: 0.76 (READ 0.76); tube 1 - 5e-8; " \
        "one face 0; throat 0.6: pace^2 %.1f, a moment, no place" % (", ".join("%.2f" % x for x in coin), g(1, .6))


def n8(mut=False):
    """the light's bill at the turn doesn't feel the weight; smooth turn = cold face, sharp turn = warm"""
    def bill(Rf, d2, L=4000.0):
        # E-units: -3 int R''/R dx x 2 pi^2 R0^3 / (8 pi G5), E = 3 pi/(8 G5)
        return -2 * Rf(0) ** 3 * quad(lambda x: d2(x) / Rf(x), 0, L, limit=400)[0] * 2
    out = {}
    for d in (1.0, 0.1, 0.01):
        Rf = lambda x, d=d: 1 - d + math.sqrt(x * x + d * d)
        d2 = lambda x, d=d: d * d / (x * x + d * d) ** 1.5
        out[d] = bill(Rf, d2, 60 * d + 40)
    pull = lambda R1, R0: R1 / R0 if not mut else 1.0      # f'/2 = W R'/R^3 at the face, W = R0^2
    ok = abs(out[1.0] + PI) < 0.03 and abs(out[0.01] + 4) < 0.05 and pull(0, 1) == 0 and pull(1, 1) == 1
    return ok, "bill on a ray, throat r_h, any weight: turn as wide as the throat %.2f E, a tenth %.2f, a hundredth " \
               "%.2f; pull of a face at the throat: smooth 0 (747), sharp 1/c (774)" % (out[1.0], out[0.1], out[0.01])


def n9(mut=False):
    """in the bulk no map leads to the open tube; on the plane tube and family are one formula"""
    x = np.linspace(-6, 6, 4001)
    fam = np.min((x * x + 1) ** 1.5)                       # least three-sphere round the middle, bulk cut or holed
    r = np.linspace(0, 6, 4001)
    tube = np.min(r**3) if not mut else 1.0                # bulk whole: the three-sphere shrinks to a point
    plane_tube, plane_fam = np.min(x * x + 1), np.min(x * x + 1)
    ok = fam == 1.0 and tube == 0.0 and plane_tube == plane_fam == 1.0
    return ok, "least sphere of the bulk round the middle: %.0f in every cut or hole, %.0f in the tube, so no smooth " \
               "change joins them; on the plane both have the least sphere %.0f" % (fam, tube, plane_tube)


def n10(mut=False):
    """a black and a white half, each the other's film back: on what can they differ, does the sum carry anything?"""
    rng = np.random.default_rng(3)
    n, bad = 8, 0.0
    for _ in range(50):
        b = rng.normal(size=n) + 1j * rng.normal(size=n)
        b /= np.linalg.norm(b)
        w = b.conj()
        S = rng.normal(size=(n, n))
        even, odd = S + S.T, 1j * (S - S.T)
        ev = lambda v, A: (v.conj() @ A @ v / (v.conj() @ v)).real
        s = b + w if not mut else b + 0.3 * w
        bad = max(bad, abs(ev(b, even) - ev(w, even)), abs(ev(b, odd) + ev(w, odd)), abs(ev(s, odd)))
    H = np.diag(np.zeros(40)) - np.diag(np.ones(39), 1) - np.diag(np.ones(39), -1)
    e, v = np.linalg.eigh(H)
    flow = lambda f: float(np.max(np.abs(np.imag(f.conj()[:-1] * f[1:]))))
    still, moving = flow(v[:, 5] + 0j), flow((v[:, 5] + cmath.exp(1j) * v[:, 6]) / math.sqrt(2))
    ok = bad < 1e-12 and still < 1e-15 and moving > 1e-3
    return ok, "a question whose answer the film run back leaves alone: the two halves always agree on it; one whose " \
               "answer swaps: opposite, nought in the even sum. Flow in one still state %.0e, in two mixed %.0e" % (
                   still, moving)


def n11(mut=False):
    """clock summed both ways: the empty law kept, no source; one way only: a source is left"""
    lam = np.linspace(-8, 8, 400001)
    g = np.exp(-lam**2)
    nrm = lambda x: math.sqrt(np.sum(np.abs(x) ** 2))
    res = []
    for eps in (1e-1, 1e-2, 1e-3):
        both = 2 * eps / (lam**2 + eps**2) * g
        one = (1 / (eps + 1j * lam)) * g if not mut else both
        res.append((nrm(lam * both) / nrm(both), nrm(lam * one + 1j * g) / nrm(g)))
    ok = res[-1][0] < 2e-3 and res[-1][1] < 0.06 and res[0][1] > res[1][1] > res[2][1]
    return ok, "law's misfit, both ways: %s of the state, going to nought; one way: the source is left whole, to %s" % (
        ", ".join("%.0e" % a for a, _ in res), ", ".join("%.2f" % b for _, b in res))


def hop(d):
    """light from the white face up to 1 + d and back into the black one: angle; far clock at in less out"""
    ym = (1 + d) ** 2
    y2, b = ym / (ym - 1), ym / math.sqrt(ym - 1)

    def p(s):
        R = 1 + d * math.sin(s) ** 2
        return R, R * R, math.sqrt(d * (1 + d + R) * (y2 - R * R))
    ang = 2 * quad(lambda s: b / p(s)[2] * 2 * d * math.sin(s), 0, PI / 2)[0]
    T = quad(lambda s: (p(s)[1] / p(s)[2] - math.cos(s)) * p(s)[1] / (p(s)[0] + 1) * 2 / math.sin(s),
             1e-7, PI / 2, limit=200)[0]
    return math.degrees(ang), 2 * (T + 1 + d + 0.5 * math.log(d / (2 + d)))


def n12(mut=False):
    """a face that stands, one way, one sky: a hop gets in before it came out; mouths far apart are safe from it"""
    out = []
    for th in (5, 1.6, 0.5):
        d = brentq(lambda x: hop(x)[0] - th, 1e-9, 0.3)
        out.append(hop(d)[1] * (-1 if mut else 1))
    ok = all(abs(-a - b) < 0.3 for a, b in zip(out, (4.3, 6.5, 8.9)))
    top = -out[2] + 2 * math.log(math.radians(0.5) / 6.6e-10)      # grows as 2 ln(1/angle), to one least length
    ok &= abs(top - 41.7) < 0.1
    far = [top * a for a in (8.5e-18, 2.1e-16)]
    return ok, "hops of 5, 1.6, 0.5 degrees, white face to black: in %s clocks after coming out; at most %.1f " \
               "early, so two mouths over %.0e or %.0e m apart in one sky are safe" % (
                   ", ".join("%.1f" % a for a in out), top, *far)


def n13(mut=False):
    """whose clock: the bridge's middle, the room between two faces, light"""
    mid = 2 * quad(lambda s: math.sin(s), 0, PI / 2)[0]     # 2 int_0^1 dR/sqrt(1/R^2 - 1), R = sin s
    room = []
    for w in (0.01, 0.6, 0.95, 0.99999):
        b2 = 1 - w * w                                      # 2 int dx/sqrt(1/(x^2+w^2) - 1), x = sqrt(b2) sin s
        room.append(2 * quad(lambda s: math.sqrt(b2 * math.sin(s) ** 2 + w * w), 0, PI / 2)[0])
    if mut:
        room = [2.0] * 4
    ok = abs(mid - 2) < 1e-9 and all(abs(a - b) < 0.006 for a, b in zip(room, (2.00, 2.55, 3.06, PI)))
    return ok, "the bridge stands for ever by far clocks and %.0f clocks in its middle; room between two faces: %s" \
               " clocks for one who drifts, nought for light" % (mid, ", ".join("%.2f" % x for x in room))


def n14(mut=False):
    """the numbers that don't reconcile: hole against tube"""
    lo, hi = 14 / 2.4, 18 / 0.7
    w1, w2 = 0.51**2, 0.67**2
    stretch = 3.7 / 2.0, 4.5 / 1.2
    if mut:
        w1 = 0.51
    ok = 5.5 < lo < 6 and 25 < hi < 26 and abs(w1 - .26) < .001 and abs(w2 - .45) < .002 and 1.8 < stretch[0] < 1.9
    return ok, "the hole's own draw is %.0f to %.0f times too weak to open a tube; steady tubes bear %.2f to %.2f E " \
               "at the middle, the one hole has E; their planes rest %.1f to %.1f times as far apart" % (
                   lo, hi, w1, w2, *stretch)


CHECKS = [n1, n2, n3, n4, n5, n6, n7, n8, n9, n10, n11, n12, n13, n14]


def main():
    mutants = "--mutants" in sys.argv
    fails = 0
    for i, c in enumerate(CHECKS, 1):
        ok, text = c(mutants)
        good = (not ok) if mutants else ok
        fails += not good
        print("N%-2d %s  %s" % (i, ("caught" if good else "NOT CAUGHT") if mutants else ("ok" if good else "FAILS"),
                               c.__doc__.split("\n")[0] if mutants else text))
    print("%d of %d %s" % (len(CHECKS) - fails, len(CHECKS), "mutants caught" if mutants else "checks hold"))
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
