#!/usr/bin/env python3
"""odd_motion.py -- item 698, row O3: does a large hole stay on our plane when it is moved off it?

With the same bulk on both sides (684) every small disturbance splits into two parts that never mix: alike on the two
sides, or opposite, where what one side gains the other loses.  Published work covers the first part.  A hole moving off
our plane is the second.

  D1 (computed, exact) The split.  For the opposite part our plane's own metric and its law are untouched at first order,
     and an opposite part squared is an alike part.
  D2 (computed, exact) Our plane with no hole: an opposite disturbance obeys K_2(p l) = 0, p^2 = k^2 + s^2 with s the
     rate it grows at.  K_2 has no zeros with Re p >= 0, so none grows.  Counted here round a large half circle; the
     nearest zeros are at p l = -1.281 +- 0.429 i.  In print: 1504.07580, eq. 4.13 with n = 3 (READ).
  D3 (computed, exact; and numerical with a horizon) Growth can only be steady.  The energy of motion of a disturbance
     is an integral of N k_ij k^ij, never below nothing, and a part at our plane, N kappa (d_n zeta)^2.  kappa is the
     bend of our plane seen from the bulk that is kept, summed over its directions: +3/l on our side of it, -3/l had
     the other side been kept.  So on our side the energy of motion is never below nothing, and a disturbance that
     grows does so at a real rate, with no rocking.  (Where that part has the wrong sign, outside round walls, runaways
     are in print: 1504.07580, READ.)  The part at our plane comes from one identity, tested here on both sides of a
     flat plane and round a hole: the integral of N (e_ij e^ij - e^2) is -N kappa (d_n zeta)^2 at the plane, with
     e_ij = D_i D_j zeta - zeta D_i D_j N/N and zeta nought at the plane and at the horizon.  AGENT: a sceptic in this
     session got the same coefficient from four growing disturbances outside round walls.
  D8 (computed, numerical) Nothing grows at 1.13 l.  brane_modes.py is given growth at a set rate and looks for a
     disturbance that fits, which would be a level at nothing.  The rate runs from 0 to 3 of the hole's own steps, in
     half steps (one step is the rate at which the hole's edge stretches things).  All levels are well above nothing.
     At 0.36 l and 4.1 l the same at 1, 2 and 3 steps.
  D4 (computed, numerical) None stays put at any size.  As the hole's size is changed, growth could only begin where
     some disturbance stays put, which is a level at nothing at rest.  The lowest level is 3/l^2 at seven sizes from
     0.2 l to 8.1 l, and more for those that are not round (l = 0, 1, 2, and 3 and 4 at two sizes).  So with D8 nothing
     begins to grow at any size between them.
  D7 (computed, AGENT) A second code, written apart in this session, has the same round level at nine sizes from 0.107 l
     to 20 l.  And it has the reason for the 3: h_ab = D_a D_b t - t g_ab with box t = 5 t/l^2 has no trace, no
     divergence and the level 3/l^2 exactly, in any bulk of ours.  The hole's own lowest disturbance is 0.9998 that
     one at 1.13 l, and for small holes it is the hole moving off our plane.
  D5 (computed, numerical) The part alike on both sides, by the same solver, at the six sizes up to 4.1 l: one
     disturbance below nothing, round, as in print.  It is the hole's heat running the wrong way and is no motion.
     There is none that is not round, and that part is not in print.  Its lowest levels lie at nothing: the hole moved
     along our plane, and the long waves of ordinary gravity.  At 8.1 l this grid is too coarse for the alike part.
  D6 (estimate; AGENT) A small hole on a thin plane comes back without rocking: s^2 l^2 + (8/pi) s l + K = 0 with K =
     1.07 (684's 0.42; exactly 1 by item 887, BEND-887.md).  The second code reads K from whole holes between
     slightly unlike bulks, by how far they lean:
     1.20 at 0.107 l and 1.10 at 0.057 l.

READ: Figueras, Lucietti and Wiseman 2011 (1104.4489), the limit of a very large hole: with our plane's own metric held
fixed "our solution cannot have negative modes which respect the static axisymmetry"; Figueras and Wiseman 2011
(1105.2558), the alike part, round, by the same step: no static disturbance at any size, so none begins to grow; Andrade,
Kelly, Marolf and Santos 2015 (1504.07580), walls of fixed shape.

WHAT THIS IS NOT.  It is first order: how far a large hole can be thrown before it no longer comes back is not worked.
Our plane is taken as thin.  Its thickness pushes holes below some 4.5e31 bits off at the largest l, and charges hold
those (684, 697).  No motion in time was followed; D3 and D8 stand in for that.  Rates between the half steps and above
3, and degrees above 4, are deduced from the trend.  Our plane bends alike in all its directions, so the fast runaways
that fixed walls can have don't arise here (AGENT, leading order).

python3 odd_motion.py [--selftest | --mutants]
"""
import json
import math
import os
import re
import sys

import mpmath as mp
import numpy as np
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import brane_modes as bm  # noqa: E402

MUT = {}
RULINGS = os.path.join(HERE, "..", "M-RULINGS-2026-10-03.md")
BACK = 0.42                                                       # 684, alike_sides A10
AGENT = {0.107: 2.944, 0.197: 2.965, 0.363: 2.985, 0.636: 2.996, 1.129: 3.000, 2.095: 3.000, 4.057: 3.000, 10.03: 3.000,
         20.02: 3.001}                                            # width: level, twice its own number
LEAN = {0.107: 0.835, 0.057: 0.906}                               # its holes' lean over the difference of the bulks


def words():
    with open(RULINGS, encoding="utf-8") as f:
        text = re.sub(r"\s+", " ", f.read())
    return 'Shall I work on O3 next?"), M, verbatim: "Yes please"' in text


def split():
    """D1: a disturbance u(y) on one side of our plane at y = 0 and -u(-y) on the other: what our plane itself sees (it
    has to be one value from both sides), the jump of the slope there, which our plane's push would have to answer, and
    whether its square is the same on the two sides"""
    y, a = sp.symbols("y"), sp.symbols("a0:4")
    u, way = sum(c * y ** n for n, c in enumerate(a)), 1 if MUT.get("alike") else -1
    other = way * u.subs(y, -y)
    same = sp.solve(sp.Eq((u - other).subs(y, 0), 0), a[0], dict=True) or [{}]
    u, other = u.subs(same[0]), other.subs(same[0])
    return u.subs(y, 0), sp.diff(u - other, y).subs(y, 0), sp.expand(u ** 2 - other.subs(y, -y) ** 2)


def zeros():
    """D2: the number of zeros of K_2(z) z^2 with Re z > 0 and |z| < 60, and the nearest zero"""
    f = lambda z: mp.besselk(2, z) * z ** 2 * mp.exp(z)           # noqa: E731
    line = [mp.mpc(0, 60 - 0.2 * k) for k in range(601)] + [60 * mp.expjpi(-0.5 + k / 200) for k in range(201)]
    line = [z if abs(z) > 1e-9 else mp.mpc(1e-6) for z in line]
    v = np.array([complex(f(z)) for z in line])
    turn = np.angle(v[1:] / v[:-1]).sum() / (2 * math.pi)
    return turn, complex(mp.findroot(lambda z: mp.besselk(2, z), mp.mpc(-1.3, 0.4)))


def side(ours=True):
    """D3 on a flat plane at z = l = 1 in the space ds^2 = (dx^2 + dz^2)/z^2, N = 1/z: both sides of the identity"""
    z, u, k = sp.symbols("z u k", positive=True)
    zeta = ((z - 1) / z ** 6 if ours else (1 - z) * z ** 6) * sp.cos(k * u)
    lhs = sp.expand(identity(zeta, 1 / z, sp.eye(4) / z ** 2, (u, *sp.symbols("v w"), z)))
    mean = {sp.cos(k * u) ** 2: sp.Rational(1, 2), sp.sin(k * u) ** 2: sp.Rational(1, 2)}    # over one wave along x
    lhs = sp.integrate(sp.expand(lhs.subs(mean)), (z, 1, sp.oo) if ours else (z, 0, 1))
    kappa = (3 if ours else -3) * (-1 if MUT.get("wrong_side") else 1)
    slope = (z * sp.diff(zeta, z)).subs(z, 1) ** 2                # d_n zeta, squared; N = 1 and the area is 1 at z = 1
    return sp.simplify(lhs + kappa * slope.subs(mean)), kappa


def identity(zeta, lapse, g, coord):
    """N (e_ij e^ij - e^2) sqrt(g)"""
    n, gi = len(coord), g.inv()
    gam = [[[sum(gi[a, d] * (sp.diff(g[d, b], coord[c]) + sp.diff(g[d, c], coord[b]) - sp.diff(g[b, c], coord[d]))
                 for d in range(n)) / 2 for c in range(n)] for b in range(n)] for a in range(n)]

    def hess(f):
        return sp.Matrix(n, n, lambda i, j: sp.diff(f, coord[i], coord[j])
                         - sum(gam[a][i][j] * sp.diff(f, coord[a]) for a in range(n)))
    e = gi * (hess(zeta) - zeta / lapse * hess(lapse))
    return lapse * ((e * e).trace() - e.trace() ** 2) * sp.sqrt(g.det())


def hole():
    """D3 round a hole in the bulk: r from the horizon at 1 to a round wall at 2, zeta = N (2 - r) cos(theta)"""
    r, a, c, d = sp.symbols("r a c d", positive=True)
    f = 1 + r ** 2 - 2 / r ** 2
    g = sp.diag(1 / f, r ** 2, r ** 2 * sp.sin(a) ** 2, r ** 2 * sp.sin(a) ** 2 * sp.sin(c) ** 2)
    zeta = sp.sqrt(f) * (2 - r) * sp.cos(a)
    lhs = sp.lambdify((r, a, c), identity(zeta, sp.sqrt(f), g, (r, a, c, d)), "numpy")
    y, w = np.polynomial.legendre.leggauss(40)
    rr, aa = 1.5 + y[:, None] / 2, math.pi / 2 * (1 + y[None, :])
    got = (lhs(rr, aa, math.pi / 2) * w[:, None] * w[None, :]).sum() / 2 * math.pi / 2
    root = sp.sqrt(f)
    edge = root * 3 * root / r * (root * sp.diff(zeta, r)) ** 2 * r ** 3 * sp.sin(a) ** 2
    return float(got), -float(sp.integrate(sp.expand(edge.subs(r, 2)), (a, 0, sp.pi)))


def small(k=BACK * 8 / math.pi):
    """D6: the two rates at which a small hole comes back, in c/l"""
    return np.roots([1, 8 / math.pi, k])


def compute(live=True):
    o = {"words": words(), "split": split(), "ours": side(), "other": side(False), "small": small()}
    if live:
        o["zeros"], o["hole"] = zeros(), hole()
    for key, name in (("rows", bm.DATA), ("grown", bm.GROWTH)):
        with open(name, encoding="utf-8") as f:
            o[key] = json.load(f)
    if MUT.get("mirror"):                                         # the alike part read as if it were the opposite one
        for row in o["rows"]:
            row["levels"]["0 opposite"] = row["levels"]["0 alike"]
    return o


def checks(o):
    r = [("D0", "read", "M's word 698", o["words"])]
    h, jump, odd = o["split"]
    r.append(("D1", "computed, exact", "the opposite part at our plane: value %s, jump of its slope %s; its square "
              "differs on the two sides by %s" % (h, jump, odd), h == 0 and jump == 0 and odd == 0))
    a, b = o["ours"], o["other"]
    r.append(("D3", "computed, exact", "the identity at a flat plane, what is left over: %s on our side with kappa "
              "%+d/l, %s on the other with %+d/l" % (a[0], a[1], b[0], b[1]), a == (0, 3) and b == (0, -3)))
    rows = o["rows"]
    low = {way: {l: [row["levels"]["%d %s" % (l, way)] for row in rows if "%d %s" % (l, way) in row["levels"]]
                 for l in range(5)} for way in ("opposite", "alike")}
    first = {l: [q[0][0] for q in low["opposite"][l]] for l in range(5)}
    r.append(("D4", "computed, numerical", "holes %s l wide, the lowest opposite level times l^2: " % ", ".join(
        "%.2f" % row["wide"] for row in rows) + "; ".join("l = %d %s" % (l, " ".join("%.2f" % q for q in v))
                                                          for l, v in first.items()),
              len(rows) == 7 and all(len(first[l]) == 7 for l in (0, 1, 2))
              and all(len(first[l]) >= 2 for l in (3, 4))
              and min(min(v) for v in first.values()) > 2.9))
    kept, trace = {}, []
    for row in o["grown"]:
        for key, levels in row["levels"].items():
            trace += [q[3] for q in levels if q[0] < 0]
            kept.setdefault((round(row["wide"], 1), float(key.split()[1])), []).append(
                min(q[0] for q in levels if q[0] > 0))
    r.append(("D8", "computed, numerical", "with growth, the lowest level times l^2: " + "; ".join(
        "%.1f l wide, %s" % (w, ", ".join("%g steps %.1f" % (q, min(v)) for (a, q), v in sorted(kept.items()) if a == w))
        for w in sorted({a for a, _ in kept})) + ".  Set aside: %d below nothing that are %.0f percent trace or more, "
              "which no disturbance of gravity is" % (len(trace), 100 * min(trace + [1])),
              len(o["grown"]) == 4 and min(min(v) for v in kept.values()) > 2 and min(trace + [1]) > 0.85))
    below = {l: [[q for q in level if q[0] * row["wide"] ** 2 < -0.5 and bm.true(q)]
                 for level, row in zip(low["alike"][l], rows[:6])] for l in (0, 1, 2)}
    r.append(("D5", "computed, numerical", "alike: true levels below nothing, by size: " + "; ".join(
        "l = %d: %s" % (l, " ".join(str(len(q)) for q in v)) for l, v in below.items()) + "; the round one times r_h^2: "
              + " ".join("%.2f" % (q[0][0] * row["wide"] ** 2) if q else "-" for q, row in zip(below[0], rows)),
              [len(q) for q in below[0]] == [1] * 6 and not any(q for l in (1, 2) for q in below[l])))
    s = o["small"]
    r.append(("D6", "estimate", "a small hole comes back at %s c/l, so in about %.1f l/c, and does not rock below K = "
              "%.2f; K here is %.2f, and %s by the second code's leaning holes" % (
                  " and ".join("%.2f" % q for q in s), -1 / max(s), (4 / math.pi) ** 2, BACK * 8 / math.pi,
                  " and ".join("%.2f at %.3f l" % (1 / v, w) for w, v in LEAN.items())),
              all(np.isreal(s)) and max(s.real) < 0 and 1.07 < 1 / LEAN[0.057] < 1 / LEAN[0.107] < 1.25))
    near = [np.interp(math.log(row["wide"]), [math.log(q) for q in AGENT], list(AGENT.values())) for row in rows]
    r.append(("D7", "computed, numerical; AGENT", "the second code's lowest round opposite level: " + ", ".join(
        "%.3f at %.3g l" % (v, w) for w, v in AGENT.items()),
              all(abs(a / q - 1) < 0.05 for a, q in zip(near, first[0]))))
    if "zeros" not in o:
        return r
    turn, z = o["zeros"]
    r.append(("D2", "computed, numerical; the rule exact", "zeros of K_2 with Re p > 0: %.6f; the nearest is at %.3f "
              "%+.3f i" % (abs(turn), z.real, z.imag), abs(turn) < 1e-3 and abs(z - complex(-1.281, 0.429)) < 2e-3))
    got, want = o["hole"]
    r.append(("D3b", "computed, numerical", "the identity round a hole: %.8f and %.8f" % (got, want),
              abs(got / want - 1) < 1e-8))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    """alike: the part alike on both sides put for the opposite one; wrong_side: the bulk on the other side of our plane
    kept; mirror: the mirror put back, so that the hole's own round level is taken for a motion"""
    caught = 0
    for m, tag in (("alike", "D1"), ("wrong_side", "D3"), ("mirror", "D4")):
        MUT[m] = True
        bad = [x[0] for x in checks(compute(live=False)) if not x[3]]
        MUT.clear()
        caught += tag in bad
        print("  [%s] %s: %s" % ("caught" if tag in bad else "MISSED", m, ", ".join(bad)))
    print("mutants: %d/3" % caught)
    return caught == 3


if __name__ == "__main__":
    sys.exit(0 if (mutants() if "--mutants" in sys.argv else selftest()) else 1)
