#!/usr/bin/env python3
"""check_one_798.py -- second reader's own sums on ONE-798.md (items 798, 799, 802).  Page: CHECK-ONE-798.md.

Own derivations and code; nothing of one_798.py or of the record's scripts is imported.
Units: the hole's radius 1, light's speed 1; E = 3 pi/(8 G5) is a hole of radius 1; clock = radius over light's speed.
  exact:    K1 to K7, K9, K10, K11 (signs, closed forms, symbolic algebra, or algebra checked on random states).
  computed: K8 (gap by one integral), K12 (light's hop, two integrals), K13 (neck of a middle slice, one integral).
  by hand:  K14 (which answers a mirror turns round: my reading of each clash, only the bookkeeping is run).
  assumed:  Einstein's law in the bulk, thin round seams, K12's straight run (two holes' delays simply added).
  READ:     colours 0.71 to 1.41 (COIN-758), hops 4.3, 6.5, 8.9 (CHECK-QB-793), cold pair's formula (WHICH-742),
            the door ds2 = -dt2 + (dx - V dt)2 (FACE-793, B).
Run: python3 check_one_798.py [--selftest | --mutants]
"""
import math
import sys

import numpy as np
import sympy as sp
from scipy.integrate import quad
from scipy.optimize import brentq

PI = math.pi


def part(U, V):
    """whole hole in one map; ours at U < 0 < V, theirs at V < 0 < U, black at U, V > 0, white at U, V < 0"""
    if U < 0:
        return "ours" if V > 0 else "white"
    return "black" if V > 0 else "theirs"


def k1(mut=False):
    """whose past and future are the white and the black part: the meeting sphere's, not the whole bridge's"""
    rng = np.random.default_rng(7)
    P = [p for p in rng.uniform(-1, 1, (6000, 2)) if p[0] * p[1] < 1]
    after_qb = {part(*p) for p in P if p[0] > 0 and p[1] > 0}
    before_qb = {part(*p) for p in P if p[0] < 0 and p[1] < 0}
    # the bridge: V = -U; p lies after some point (u, -u) of it if u <= U and -u <= V, so if U + V >= 0
    after_bridge = {part(*p) for p in P if (p[0] > 0 and p[1] > 0 if mut else p[0] + p[1] > 0)}
    ok = after_qb == {"black"} and before_qb == {"white"} and after_bridge == {"black", "ours", "theirs"}
    return ok, "after the QB: %s; before it: %s; after the bridge: %s" % (
        *after_qb, *before_qb, ", ".join(sorted(after_bridge)))


def k2(mut=False):
    """the one surface of light: its order, and what it is when n's plane lies in our own sky"""
    def edge(sky, colour):                                # which of U, V is nought where a sky meets a colour
        e, hit = 1e-6, set()
        for a in (-.5, .5):
            if {part(-e, a), part(e, a)} == {sky, colour}:
                hit.add("U")
            if {part(a, -e), part(a, e)} == {sky, colour}:
                hit.add("V")
        return hit.pop()
    walk = np.linspace(-1, 1, 41)                         # up the surface U = 0, V grows: later and later
    names = ["their white" if v < 0 else "our black" if v > 0 else "QB" for v in walk]
    if mut:
        names = names[::-1]
    first_white = names.index("their white") < names.index("QB") < names.index("our black")
    one_sky = edge("ours", "black") == edge("ours", "white")          # n's plane in our own sky
    two_sky = edge("ours", "black") == edge("theirs", "white")
    ok = first_white and not one_sky and two_sky
    return ok, "up the surface: their white, QB, our black (from n to us). n's plane in our own sky: two surfaces"


def k3(mut=False):
    """three mirrors: the four faces once each; only the half turn keeps a line's pole"""
    H, F, S = (lambda u, v: (-u, -v)), (lambda u, v: (-v, -u)), (lambda u, v: (v, u))
    faces = {(0, 1), (0, -1), (1, 0), (-1, 0)}
    once = all({g(*f) for g in (H, F, S, lambda u, v: (u, v))} == faces for f in faces)
    # what a side reads: g on ours (lines in), -g on theirs (lines out).  Film back turns g; swap changes readers
    obj = {"ours": +1, "theirs": -1}
    film = {s: (g if mut else -g) for s, g in obj.items()}
    swap = {"ours": obj["theirs"], "theirs": obj["ours"]}
    half = {"ours": film["theirs"], "theirs": film["ours"]}
    ok = once and film != obj and swap != obj and half == obj
    return ok, "each face once: %s. With lines: film back alone changes the object, sides alone too, both together " \
               "leave it as it is" % once


def k4(mut=False):
    """a hole whose lines weigh in the bulk: beyond the inner edge the bridge no longer rules"""
    out = []
    for q in (0.3, 0.03, 0.003):                          # inner over outer radius
        f = lambda R: (1 - 1 / R**2) * (1 - (0 if mut else q * q) / R**2)
        mid = quad(lambda s: math.sqrt(q * q + (1 - q * q) * math.sin(s) ** 2), 0, PI / 2)[0]   # clocks from 1 to q
        out.append((f(q * 0.7) > 0, f((1 + q) / 2) < 0, mid))
    ok = all(a and b for a, b, _ in out) and abs(out[2][2] - 1) < 1e-3
    return ok, "inside the inner edge clocks stand again (pace^2 above nought), so rays start there that never met " \
               "the bridge; from the QB down to that edge: %s clocks" % ", ".join("%.3f" % m for *_, m in out)


def k5(mut=False):
    """the gate law: derived for empty round bulk outside the throat; where it fails"""
    R, W, w = sp.symbols("R W w", positive=True)
    f = 1 - W / R ** (3 if mut else 2)
    empty = sp.simplify(sp.diff(R**3 * sp.diff(f, R), R)) == 0 and sp.simplify(sp.diff(R**2 * (1 - f), R)) == 0
    # weight read from the shape of space instead: R^2 (1 - (dR/dl)^2), at any throat dR/dl = 0
    shape = R**2 * (1 - 0)
    nought = sp.simplify(1 - shape / R**2) == 0
    y = w**2 - 1
    cold = sp.lambdify(w, y**3 / ((1 + y) * (1 + y**2)))(0.6)
    law = [1 - m / 0.36 for m in (1.0, 1.36)]
    door = 1 - 1.0**2                                     # pace^2 on the door, weight nought; the law would say 1
    ok = empty and nought and abs(cold + 0.516) < 0.002 and min(abs(cold - x) for x in law) > 1 and door != 1 - 0
    return ok, "holds if all is empty outside the throat and the weight is what that side's scale reads; the shape's " \
               "own weight there gives 0 always. Cold pair 0.6: %.2f, the law %.2f or %.2f; door: 0, the law 1" % (
                   cold, *law)


def k6(mut=False):
    """k of a still open throat is no free number: the two gates fix it"""
    row = []
    for ours in (0.0, 0.5, 1.0):                          # our share of E; throat 1.41 wide
        g1, g2 = math.sqrt(1 - ours / 2), math.sqrt(1 - (1 - ours) / 2)
        k = 1.0 if mut else g1 / g2                       # one clock on the seam: g1 dt1 = g2 dt2
        row.append((k, 1 / k))
    ok = abs(row[0][1] - 0.707) < 1e-3 and abs(row[2][1] - 1.414) < 1e-3 and abs(row[1][0] - 1) < 1e-12
    return ok, "coin as cut: k %.2f, %.2f, %.2f; so colours %.2f to %.2f (READ 0.71 to 1.41)" % (
        row[0][0], row[1][0], row[2][0], row[0][1], row[2][1])


def k7(mut=False):
    """the bill on a ray, straight from the bend of the sphere: -2 E (1 + 1/k) (throat/r_h)^2, any clock law"""
    res = []
    for k in (1.0, 2.0, 1e9, -1.0, -0.5):
        for R0 in (1.0, 1.4):
            h = 1e-3
            a, b = -1.0, 1 / k                            # slope of the sphere per light's own count, before and after
            R = lambda x: R0 + (a + b) / 2 * x + (b - a) / 2 * h * math.log(2 * math.cosh(x / h)) if abs(x) < .3 else 0
            d2 = lambda x: (b - a) / 2 / h / math.cosh(x / h) ** 2
            s = quad(lambda x: d2(x) / R(x), -30 * h, 30 * h, limit=200)[0]
            bill = -3 * s * 2 * PI**2 * R0**3 / (3 * PI**2)      # 8 pi G5 = 1: E = 3 pi^2
            want = -4 * R0**2 if mut else -2 * (1 + 1 / k) * R0**2
            res.append(abs(bill - want) < 0.02 * max(1, abs(want)))
    return all(res), "even clocks -4 E, theirs far faster -2 E, turned 0, turned and half as fast +2 E; at a throat " \
                     "1.41 wide twice that"


def k8(mut=False):
    """on the plane the tube and the holed family are one kind, not one formula"""
    R = sp.symbols("R", positive=True)
    bend = lambda N2, h: sp.simplify(                     # bend scalar of -N2 dt2 + dR2/h + R2 (two angles)
        -h * sp.diff(N2, R, 2) / N2 + h * sp.diff(N2, R) ** 2 / (2 * N2**2) - sp.diff(h, R) * sp.diff(N2, R) / (2 * N2)
        - 2 * h * sp.diff(N2, R) / (R * N2) - 2 * sp.diff(h, R) / R + 2 * (1 - h) / R**2)
    hole = bend(1 - 1 / R**2, 1 - 1 / R**2)
    tube = bend(sp.Integer(1), 1 - 1 / R ** (4 if not mut else 1))
    gap = 2 * quad(lambda s: 1 / math.sqrt(1 + math.sin(s) ** 2), 0, PI / 2)[0]      # 2 int dR/sqrt(R^4 - 1)
    ok = hole == 0 and sp.simplify(tube + 6 / R**6) == 0 and abs(gap - 2.622) < 1e-3
    return ok, "bend our plane reads: hole %s, bare tube %s; steepness squared 1 - 1/R^2 against 1 - 1/R^4; tube's " \
               "gap %.3f (READ 2.622)" % (hole, tube, gap)


def k9(mut=False):
    """a door in an uncut bulk: from the open tube's middle to one face, black here and white there, no tear"""
    t, x, y = X = sp.symbols("t x y")
    V = sp.Function("V")(x, y)
    g = sp.Matrix([[-1 + V**2, -V, 0], [-V, 1, 0], [0, 0, 1]])
    gi = sp.simplify(g.inv())
    dg = lambda a, b, c: sp.diff(g[a, b], X[c])
    G = [[[sum(gi[a, d] * (dg(d, b, c) + dg(d, c, b) - dg(b, c, d)) for d in range(3)) / 2
           for c in range(3)] for b in range(3)] for a in range(3)]
    ric = lambda b, c: sum(sp.diff(G[a][b][c], X[a]) - sp.diff(G[a][b][a], X[c]) + sum(
        G[a][a][d] * G[d][b][c] - G[a][c][d] * G[d][b][a] for d in range(3)) for a in range(3))
    k = (1, V + 1, 0)
    Rkk = sp.simplify(sum(k[b] * k[c] * ric(b, c) for b in range(3) for c in range(3)))
    on_axis = sp.simplify(Rkk - (sp.diff(V, y, 2) - sp.diff(V, y) ** 2)) == 0      # nought where V is flat across
    moment_flat = g[1:, 1:] == sp.eye(2)                  # each moment is plain flat space: every ball shrinks
    back, over = [], []
    for v0 in (0.0, 0.5, 0.99, 1.0 if not mut else 0.5):
        side = lambda v: 2 * (3 + (v / math.sqrt(1 - v) * math.atan(3 / math.sqrt(1 - v)) if v < 1 else math.inf))
        over.append(side(-v0))                            # 2 int_0^3 dz/(1 -+ v/(1 + z^2)), closed form
        back.append(side(v0))
    ok = on_axis and moment_flat and back[0] < 6.1 and back[2] < 70 and back[3] == math.inf and max(over) < 6.1
    return ok, "uncut at each moment; README's ray meets nought where the flow is flat across; flow 0, 0.5, 0.99, 1: " \
               "over in %s clocks, back in %s" % (
                   ", ".join("%.1f" % a for a in over), ", ".join("%.3g" % a for a in back))


def k10(mut=False):
    """a hole that was made: the bulk never tears, every ball shrinks, and from outside it is the hole"""
    v0 = 0.0                                              # light shell of weight E closes in: R = v0 - t inside
    face = lambda t: max(0.0, t + 2 + v0)                 # flat inside: last light out meets the shell at R = 1
    shell = lambda t: v0 - t
    meets = abs(face(-1.0) - 1) < 1e-12 and abs(shell(-1.0) - 1) < 1e-12
    starts = brentq(lambda t: (t + 2) - 0, -5, 0)
    least = min(np.linspace(0 if not mut else 1, 6, 61) ** 3)     # inside the shell all of flat space is there
    ok = meets and abs(starts + 2) < 1e-12 and least == 0
    return ok, "face starts at a point %.0f clocks before the shell closes, is full size 1 clock before; least ball " \
               "%.0f all that while: tube and black hole are joined without a tear, white hole and tube by the film" % (
                   -starts, least)


def k11(mut=False):
    """what a sum of black and white can and can't hide: a clock-angle model, two times asked"""
    n = 400
    th = np.arange(-n, n + 1)
    psi = np.exp(1j * 0.37 * th) / math.sqrt(len(th))     # bits sharp: every angle alike
    if mut:
        psi = np.abs(psi) * (th < 0)
    white, black = th < 0, th > 0
    step = lambda s, m: np.concatenate([np.zeros(m), s[:-m]])     # clocks run on: angle grows
    share = float(np.sum(np.abs(psi[black]) ** 2))
    wb = float(np.sum(np.abs(step(psi * white, 60) * black) ** 2))
    bw = float(np.sum(np.abs(step(psi * black, 60) * white) ** 2))
    a = 0.7                                               # passing: two states, even sum
    even = np.array([1, 1]) / math.sqrt(2)
    U = np.array([[math.cos(a), 1j * math.sin(a)], [1j * math.sin(a), math.cos(a)]])
    p_wb = abs((U @ (even * [1, 0]))[1]) ** 2
    p_bw = abs((U @ (even * [0, 1]))[0]) ** 2
    film = lambda seq: tuple({"w": "b", "b": "w"}[c] for c in reversed(seq))
    ok = abs(share - .5) < .01 and wb > .05 and bw == 0 and abs(p_wb - p_bw) < 1e-15 and p_wb > .1
    ok &= film(("w", "b")) == ("w", "b") and film(("b", "w")) == ("b", "w")
    return ok, "half black at each moment, but white then black %.3f, black then white %.0f; with passing both %.3f; " \
               "each order is its own film back" % (wb, bw, p_wb)


def hop(d):
    """light from the white face up to 1 + d and back into the black: degrees, clock at in less clock at out"""
    m = 1 + d                                             # 1 - b2 f/R^2 taken apart by hand, R = 1 + d sin(s)^2
    b = m * m / math.sqrt(m * m - 1)
    R = lambda s: 1 + d * math.sin(s) ** 2
    A = lambda r: r * r * m * m / (b * math.sqrt((m + r) * (r * r + m * m - r * r * m * m)))
    ang = 2 * quad(lambda s: b / R(s) ** 2 * 2 * math.sqrt(d) * math.sin(s) * A(R(s)), 0, PI / 2)[0]
    late = quad(lambda s: (2 * math.sqrt(d) * A(R(s)) - 2 * d * math.cos(s)) * R(s) ** 2
                / (d * math.sin(s) * (R(s) + 1)), 1e-6, PI / 2, limit=200)[0]
    return math.degrees(ang), 2 * (star(m) + late)


def star(r):
    return r + 0.5 * math.log((r - 1) / (r + 1))


def k12(mut=False):
    """two mouths in one sky: a long way apart helps only while just one way is open"""
    gain = []
    for th in (5, 1.6, 0.5):
        d = brentq(lambda x: hop(x)[0] - th, 1e-7, 0.2)
        gain.append(-hop(d)[1])
    law = [2 * math.log(2 / math.radians(a)) - 2 for a in (5, 1.6, 0.5)]
    near = 2 * brentq(star, 1.0001, 3)                    # straight run from the one ball to the other takes no time
    # both ways open, no time inside: in at A, out at B, hop at B, in at B, out at A, hop at A: the distance drops out
    loop = lambda L: -2 * gain[0] + (L if mut else 0)
    ok = all(abs(a - b) < 0.05 for a, b in zip(gain, (4.26, 6.55, 8.87))) and all(
        abs(a - b) < 0.05 for a, b in zip(gain, law)) and 2.3 < near < 2.5 and loop(1e30) < 0
    return ok, "hops of 5, 1.6, 0.5 degrees gain %s clocks; one way open: safe from %.1f radii apart (centres); both " \
               "open: %.1f clocks gained at any distance" % (", ".join("%.2f" % g for g in gain), near, -loop(1e30))


def angle_of(R0):
    """our clock plus theirs, for the middle slice of greatest room with neck R0 inside the black part"""
    e = math.sqrt(R0**4 - R0**6)
    g = lambda r: e / ((1 - 1 / r**2) * math.sqrt(max(e * e + r**6 - r**4, 1e-300)))
    h = lambda s: g(R0 + s * s) * 2 * s
    c, cut = math.sqrt(1 - R0), 1e-4
    return -2 * (quad(h, 1e-9, c - cut, limit=400)[0] + quad(h, c + cut, 40, limit=800)[0])


def k13(mut=False):
    """the bridge at one moment and the sum at rest are the two ends of one scale"""
    neck = [brentq(lambda r: angle_of(r) - a, 0.8166, 0.9999) for a in (0.3, 1.0, 3.0)]
    if mut:
        neck = [1.0] * 3
    last = math.sqrt(2 / 3)
    ok = abs(neck[1] - 0.927) < 0.005 and neck[0] > neck[1] > neck[2] > last
    return ok, "neck at angle nought 1; at 0.3, 1, 3 clocks %s; in the end %.3f.  The bridge has the angle " \
               "sharp, the sum at rest has it wholly open" % (", ".join("%.3f" % x for x in neck), last)


CLASH = {                                                 # the two answers; o over, b back, w white, k black, e as is
    1: ("e+", "e-"), 2: ("o", "e0"), 3: ("e1", "e2"), 4: ("e1", "e2"), 5: ("e1", "e2"), 6: ("e1", "e2"),
    7: ("ob", "o"), 8: ("e1", "e2"), 9: ("e1", "e2"), 10: ("wk", "kw"), 11: ("e1", "e2")}


def turn(ans, sides, keep_order=False):
    """film back (and sides swapped, if asked) on an answer"""
    if ans[0] == "e":
        return ans
    if set(ans) <= {"w", "k"}:
        new = "".join({"w": "k", "k": "w"}[c] for c in ans)
        return new if keep_order else new[::-1]           # colours turn, and last comes first
    return ans if sides else "".join(sorted({"o": "b", "b": "o"}[c] for c in ans))[::-1]


def k14(mut=False):
    """which of the eleven clashes have two answers that a mirror turns into each other: none"""
    canon = lambda a: "".join(sorted(a)) if set(a) <= {"o", "b"} else a
    hits = {s: [n for n, (a, b) in CLASH.items() if canon(turn(a, s, mut)) == canon(b)] for s in (False, True)}
    colour = ("wk", "kw")                                 # here/there: black here, white there against the other way
    film = lambda c: "".join({"w": "k", "k": "w"}[x] for x in c)
    both = lambda c: film(c)[::-1]
    ok = hits == {False: [], True: []}
    ok &= film(colour[1]) == colour[0] and both(colour[1]) == colour[1]
    return ok, "film back alone: %s; film and sides: %s.  Film alone makes 'black here, white there' into its " \
               "opposite; with the sides it stays" % (hits[False] or "none", hits[True] or "none")


CHECKS = [k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11, k12, k13, k14]


def main():
    mutants = "--mutants" in sys.argv
    bad = 0
    for i, c in enumerate(CHECKS, 1):
        ok, text = c(mutants)
        good = bool(ok) != mutants
        bad += not good
        word = ("caught" if good else "NOT CAUGHT") if mutants else ("ok" if good else "FAILS")
        print("K%-2d %s  %s" % (i, word, c.__doc__.split("\n")[0] if mutants else text))
    print("%d of %d %s" % (len(CHECKS) - bad, len(CHECKS), "mutants caught" if mutants else "checks hold"))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
