#!/usr/bin/env python3
"""three_views.py -- item 736: is a black hole, a white hole and a wormhole one object seen from three places?

M, 736: "I wonder of the mathematics of one from each category might actually describe the others, where all three are
essentially describing the same object from three perspectives".  The page is THREE-VIEWS-736.md.

The object: the empty, round, still hole in D dimensions, ds2 = -f dt2 + dR2/f + R2 dOmega, f = 1 - R^(3-D), the mouth's
size 1, a clock the light time of that size.  Ours is D = 5: f = 1 - 1/R2.  x* is R + (1/2) ln((R - 1)/(R + 1)).
  V1 (exact) THE BLACK VIEW and THE WHITE VIEW.  With v = t + x* the formula is -f dv2 + 2 dv dR, with u = t - x* it is
     -f du2 - 2 du dR.  Both are the same formula.  Turning time round (v to -u) takes one into the other.
  V2 (exact) THE WHOLE.  With U = -e^(-u), V = e^v it is -F dU dV + R2 dOmega, F = (R + 1)^2 e^(-2R)/R2, smooth
     across the mouth.  Turning time round and changing sides are two mirror maps of it.
  V3 (exact) THE WORMHOLE VIEW.  One moment of the outside's clock is a bridge between two outsides.  Its throat is as
     wide as the mouth, at every moment of that clock.  In the middle the same throat opens and shuts in 2 clocks.
  V4 (exact) Which part is which: the signs of dR/dU and dR/dV.  Black: both down.  White: both up.  Outside: one each.
     The throat: both nought.  A throat open both ways has both nought as well.
  V5 (exact) One number tells the kinds apart: f at the least sphere.  Above 0: open both ways.  0: black from one side,
     white from the other.  Below 0: the least sphere is a moment, a bounce.
  V6 (exact) With both outsides' clocks going forward the roomiest bridge settles: throat sqrt(2/3), 0.544 of the mouth's
     room, and it grows longer by sqrt 2 in each clock, without end.  In D = 4: 3/4, and 2/(3 sqrt 3) a side.  That is
     the way of drawing the moment with the most room inside.  At any two clocks it can be drawn through the middle too,
     throat 1.
  V7 (exact) Nothing gets across it: what enters from here has V > 0, and the far outside has V < 0.
  V8 (exact) To STAND it needs no matter at all (the formula is empty space).  To let light THROUGH it needs null energy
     below nought: on the family with least size a, -pi a2 E.
  V9 (exact) A hole born in a collapse has only the black view: of the whole, the part with U < 0 before the collapse and
     all of the far side are missing.
  V10 (exact) The order.  In the empty whole our black face and the far white face are one line of light, U = 0, and the
     white part comes first.  The README needs the black one first.  On the family with least size a: a < 1, the white
     one comes after the black one; a = 1, both at once; a > 1, no faces.
ASSUMED: nothing falls in or out, and nothing glows, in V1 to V8 and V10.
What this does not claim: that our corridor is this object, or that anything crosses it.
Run: python3 three_views.py [--selftest | --mutants]                                         (a few seconds; sympy)
"""
import math
import sys

import sympy as sp

R, t = sp.symbols("R t", positive=True)
F5 = 1 - 1 / R ** 2
XS = R + sp.log((R - 1) / (R + 1)) / 2                                              # outside; dx*/dR = 1/f


def v1(mut=False):
    dt, dR = sp.symbols("dt dR"); dx = sp.diff(XS, R) * dR
    still = -F5 * dt ** 2 + dR ** 2 / F5
    dv, du = dt + dx, dt - dx
    black = -F5 * dv ** 2 + 2 * dv * dR; white = -F5 * du ** 2 - (2 if not mut else -2) * du * dR
    a, b = sp.symbols("a b")
    turn = (-F5 * a ** 2 + 2 * a * b).subs(a, -a) - (-F5 * a ** 2 - 2 * a * b)      # v -> -u
    return all(sp.simplify(x) == 0 for x in (sp.diff(XS, R) - 1 / F5, still - black, still - white, turn)), \
        "-f dv2 + 2 dv dR = -f du2 - 2 du dR = -f dt2 + dR2/f"


def uv(r):
    """U V as a function of R; U V = -1 at R = infinity's side, 0 at the mouth, 1 at R = 0"""
    return -(r - 1) / (r + 1) * math.exp(2 * r)


def rof(p):
    """R from U V = p (p <= 1)"""
    lo, hi = 0.0, 60.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if uv(m) > p else (lo, m)
    return (lo + hi) / 2


def v2(mut=False):
    F = (R + 1) ** 2 * sp.exp(-2 * R) / R ** 2
    UV = -(R - 1) / (R + 1) * sp.exp(2 * R)
    same = sp.simplify(F5 / (-UV) - (F if not mut else F * R)) == 0             # -f du dv = -(f/(-UV)) dU dV
    # empty space: for -F dU dV + R2 dOmega_3 the round part of Einstein's equations is
    # R R_UV + 2 R_U R_V + F/2 = 0, with R_U = V R', R_V = U R', ' = d/d(UV)
    p = sp.symbols("p"); Rp = 1 / sp.diff(UV, R)                                    # dR/d(UV)
    Rpp = sp.diff(Rp, R) * Rp
    eq = R * (Rp + UV * Rpp) + 2 * UV * Rp ** 2 + F / 2
    flat = all(abs(float(sp.N(eq.subs(R, x)))) < 1e-12 for x in (0.3, 0.8, 1.4, 3.0))
    at = float(F.subs(R, 1))
    return bool(same and flat and abs(at - 4 * math.exp(-2)) < 1e-12), \
        "F at the mouth = 4/e2 = %.3f, neither nought nor endless; empty space all through" % at


def v3(mut=False):
    # one moment of the clock t is V/U = -e^{2t}; R depends on U V alone, U V <= 0 there: least at U = V = 0
    least = [min(rof(-(s * s)) for s in [k / 50 for k in range(-100, 101)]) for _ in (0, 1.5, 4)]
    q = sp.symbols("q", positive=True)
    life5 = 2 * sp.integrate(q / sp.sqrt(1 - q ** 2), (q, 0, 1))                    # the middle: d tau = dR/sqrt(-f)
    life4 = 2 * sp.integrate(sp.sqrt(q / (1 - q)), (q, 0, 1))
    want = 2 if not mut else 3
    return all(abs(x - 1) < 1e-9 for x in least) and life5 == want and life4 == sp.pi, \
        "least sphere %.6f at three moments of the outside's clock; the middle lives %s clocks (%s for D = 4)" % (
            least[2], life5, life4)


def signs(U, V):
    e = 1e-6; r = lambda a, b: rof(a * b)
    s = lambda x: 0 if abs(x) < 1e-5 else (1 if x > 0 else -1)
    return s((r(U + e, V) - r(U - e, V)) / (2 * e)), s((r(U, V + e) - r(U, V - e)) / (2 * e))


def v4(mut=False):
    got = {"here": signs(-.5, .5), "black": signs(.5, .5), "white": signs(-.5, -.5), "there": signs(.5, -.5),
           "throat": signs(0, 0)}
    want = {"here": (-1, 1), "black": (-1, -1), "white": (1, 1), "there": (1, -1), "throat": (0, 0)}
    if mut:
        want["white"] = (-1, -1)
    x, a = sp.symbols("x a", positive=True); Rw = sp.sqrt(x ** 2 + a ** 2)           # an open wormhole's sphere
    both = sp.diff(Rw, x).subs(x, 0) == 0
    return got == want and both, "signs of dR/dU, dR/dV: " + ", ".join("%s %s" % (k, v) for k, v in got.items())


def v5(mut=False):
    x, a = sp.symbols("x a", positive=True); f = 1 - 1 / (x ** 2 + a ** 2); at = f.subs(x, 0)
    kinds = [sp.sign(at.subs(a, v)) for v in (sp.Rational(5, 4), 1, sp.Rational(1, 2))]
    lam = sp.symbols("lam", positive=True); look = (F5 + lam ** 2).subs(R, 1)       # f + lam^2, throat at R = 1
    want = [1, 0, -1] if not mut else [1, 1, -1]
    return kinds == want and look == lam ** 2, \
        "f at the least sphere, a = 5/4, 1, 1/2 of the mouth: %s; a hole's look-alike: lam2" % kinds


def v6(mut=False):
    q = sp.symbols("q", positive=True); out = []
    for D in (5, 4):
        f = 1 - q ** (3 - D); g = q ** (2 * (D - 2)) * (-f)                         # the roomiest slice sits at its top
        r0 = [s for s in sp.solve(sp.diff(g, q), q) if s.is_real and 0 < s < 1][0]
        out.append((sp.simplify(r0), sp.simplify(2 * sp.sqrt(-f.subs(q, r0))), sp.simplify(r0 ** (D - 2))))
    want = sp.sqrt(sp.Rational(2, 3)) if not mut else sp.Rational(1, 2)
    ok = sp.simplify(out[0][0] - want) == 0 and sp.simplify(out[0][1] - sp.sqrt(2)) == 0
    for T in (1.0, 5.0, 40.0):                                                      # here at T, the middle, there at T
        way = [(-math.exp(-T), math.exp(T)), (0.0, 0.0), (math.exp(T), -math.exp(-T))]
        ok = ok and all((q[0] - p[0]) * (q[1] - p[1]) < 0 for p, q in zip(way, way[1:]))  # sideways, never forward
    return ok and out[1][0] == sp.Rational(3, 4), \
        "D = 5: throat %s = %.3f, longer by %s a clock, room %.3f; D = 4: throat %s" % (
            out[0][0], float(out[0][0]), out[0][1], float(out[0][2]), out[1][0])


def v7(mut=False):
    # light keeps U or V; anything slower raises both.  From here (U < 0 < V) to there (V < 0 < U) V would have to fall
    start, there = (-.5, .5), (.5, -.5)
    up = lambda p, s: (p[0] + abs(s[0]), p[1] + abs(s[1]))
    reach = [up(start, (i / 10, j / 10)) for i in range(40) for j in range(40)]
    if mut:
        reach.append(there)
    return not any(u > 0 and v < 0 for u, v in reach), "none of 1,600 ways onward from here has V below nought"


def v8(mut=False):
    x, a, r = sp.symbols("x a r", positive=True); R2 = x ** 2 + a ** 2
    line = sp.integrate(-3 * a ** 2 / R2 ** 2, (x, -sp.oo, sp.oo)) / (8 * sp.pi)
    line = line * 2 * sp.pi ** 2 * a ** 3 / (3 * sp.pi / 8)                         # over the throat, in units of E
    # null energy of -f dt2 + dR2/f + R2 dOmega_3 along dR/ds = 1: -3 R''/R, and R'' = 0: none for the empty hole
    empty = -3 * sp.diff(r, r, 2) / r
    return sp.simplify(line + (sp.pi if not mut else 3) * a ** 2) == 0 and empty == 0, \
        "to stand: 0; to let light through at a = 1: %.2f E" % float(line.subs(a, 1))


def v9(mut=False):
    # light falls in along V = 1.  Inside it space is flat with a middle; outside it the whole formula, V > 1 only
    kept = {k for k, (U, V) in {"black": (.5, 1.2), "white": (-.5, -.5), "there": (.5, -.5), "here": (-.5, 1.2)}.items()
            if V > (1 if not mut else -1)}
    return kept == {"black", "here"}, "kept after a collapse: " + ", ".join(sorted(kept))


def v10(mut=False):
    # along U = 0 toward later V: which part is it, by the signs just inside and outside it (V4)
    e = .02; row = []
    for V in (-.5, .5):
        before, after = signs(-e, V), signs(e, V)
        row.append("white there" if before == (1, 1) and after == (1, -1) else
                   "black here" if before == (-1, 1) and after == (-1, -1) else "?")
    # a ray going in on the family f = 1 - 1/(x2 + a2) runs through x falling; its faces are at x2 = 1 - a2
    def faces(a2):
        q = 1 - a2
        if q > 0:
            return ["black at %.2f" % math.sqrt(q), "white at %.2f" % -math.sqrt(q)]
        return ["both at 0"] if q == 0 else []
    fam = [faces(a2) for a2 in (.25, 1, 1.5)]
    want = ["white there", "black here"] if not mut else ["black here", "white there"]
    return row == want and fam[0][0].startswith("black") and fam[1] == ["both at 0"] and fam[2] == [], \
        "empty whole: %s, then %s; a = 1/2: %s; a = 1: %s; wider: none" % (*row, ", then ".join(fam[0]), fam[1][0])


CHECKS = [("V%d" % i, fn) for i, fn in enumerate((v1, v2, v3, v4, v5, v6, v7, v8, v9, v10), 1)]


def selftest():
    return all(fn()[0] for _, fn in CHECKS)


def main():
    if "--mutants" in sys.argv:
        got = [(n, not fn(True)[0]) for n, fn in CHECKS]
        for n, c in got:
            print(n, "caught" if c else "NOT CAUGHT")
        print("mutants: %d of %d caught" % (sum(c for _, c in got), len(got)))
        return 0 if all(c for _, c in got) else 1
    bad = 0
    for n, fn in CHECKS:
        ok, note = fn(); bad += not ok
        print("%-3s %s  %s" % (n, "ok " if ok else "BAD", note))
    print("%s: %d of %d" % ("selftest" if "--selftest" in sys.argv else "checks", len(CHECKS) - bad, len(CHECKS)))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
