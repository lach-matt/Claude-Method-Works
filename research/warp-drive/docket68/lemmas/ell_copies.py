#!/usr/bin/env python3
"""ell_copies.py -- item 667.  M, of the number of copies: "we need to derive it. And we need to identify the
symmetries of the bulk".  The symmetries of the adopted bulk (638), and the number of copies they allow the law of 665.
Worked in the conversation (computed, stdlib + numpy + scipy + sympy; READ where marked; deduced where marked);
2026-12-23.  Built on ell_law.py (665) and ell_heavy.py (659).  Checked by an agent in this session (K9).
Sources, READ (668, LITERATURE-668.md): [K] Kaloper, hep-th/0403208, p. 17; [DH] Das and Hook, 2006.10767; [AU] Alonso
and Urbano, 1706.07415, eq. 35; [DG] Delaunay and Greljo, 2607.06774; [DGQR] Di Luzio and others, 2102.00012v2, p. 15.

  K0 (read) M's words 667.
  K1 (computed, exact) Turning and sliding.  The empty 8D bulk can be moved in 36 ways that leave it as it was.  One wall
     leaves 28, two 21, three 15, and our plane 10.  The ten are those of our own spacetime, and no four-dimensional
     spacetime can have more.  It is 641's chain of pulls, read as symmetry.
  K2 (computed, exact; READ) Mirrors and exchanges.  The outside has four directions: the depth and the three across the
     walls.  Each may be mirrored and the three walls exchanged: 96 ways in all.  Done again and again, each returns to
     the start after 1, 2, 3, 4 or 6 steps.  None takes five.  Our plane can't be exchanged with a wall, since l is not
     a; nor our own four directions with the outside four (611), since one of ours is time.  For two like walls the
     same list, mirrors and turns about the crossing, is published [K].
  K3 (computed, exact) What the copies have to do.  Our plane's own energy holds the leaks to the first four powers.  If
     those four sums stay fixed while the leaks move, and the copies share one mass, at least five leaks must differ,
     whatever law they follow.  Five is the dimensions of our spacetime and one more.  So it is the dimensions of the
     theorem's bulk; and in five dimensions, and no other number, gravity has as many parts as there are dimensions.
     That is why the fives met.
  K4 (computed; READ) The number.  A field may sit at our place, on one side of it, or pass through, in each of the four
     directions.  Every way was tried against the 96.  Only one kind leaves a light field free: the field keeps to one
     side of our plane, and tells the three outside directions apart.  The smallest such set is three walls times two
     sides: six.  The larger ones carry the same six leaks more than once.  With one wall unlike the other two, none.
     The power that first feels it is the method of [DH]: "The degree of this polynomial gives the degree of
     suppression".
  K4b (AGENT; computed) A second way, without our plane's sides: a field that also points along an outside direction, and
     is a separate one in each of the eight corners between the walls.  24 fields, and still six different leaks.
  K5 (computed, exact; AGENT) What comes with it.  The pattern has two parts, so the light field is an angle by itself.
     The step from a copy to the next is a turn of the outside directions, one sixth of a full turn.  Going from wall to
     wall is a plain rotation, part of gravity's own symmetry.  Going from side to side turns the heavy field about as
     well (u to -u), which its law allows and no rotation does.
  K6 (computed, exact) Why not gravity's five parts.  They do cycle: turn our space by a fifth of a turn, and the five
     parts take the five fifth-roots of one.  But that is a turn of our own space.  Nothing may depend on it, so the
     light field would have no height and there would be no dark energy.
  K7 (computed, exact; the record) What our plane's other side has to be.  Three comes from the walls alone.  The two
     needs our plane's sides to be alike and to hold separate fields.  638's shape has them alike.  But 213 says our bulk
     and position 2's are not mirror images, 275 puts the two planes together everywhere, and B6 gives position 2's bulk
     twice our l.  And in 214 each side sees its own reflection, which is no second place.  With our own reflection only
     three copies are left, and the third power drags the light field (l/t) times too hard.  With position 2's bulk on
     the other side that part still cancels, but a part of 9 A^3 (r - 1)/(8 r) for r = 2 stays in every witness's
     logarithm, so witnesses would not agree (654).  A field that passes through feels only the sum of its two sides.
  K8 (computed; READ) 665's strongest objection.  A direct push on the light field, not through the leaks, is forbidden
     to the fifth power, however strong.  The sixth is allowed: "the lowest-dimensional PQ-violating operator ... is S^N"
     [DGQR].  It has to be weaker than 1e-63 of our plane's push.  If each power costs t/l, as a leak does, it is 1e-88.
     But gravity's own estimate [AU] is exp(-0.7/F) for a reach of F Planck units, and it would need exp(-283).  That is
     far too strong for any F the motion needs.  The estimate is four-dimensional and its throats are far shorter than l,
     where our gravity is not; nobody has done it for this bulk.  Not settled.  And the copies shorten the light field's
     wave [DG]: a whole turn is six waves, so its reach for a whole turn is six times the reach for one.
  K9 (computed) What six gives.  The longest l is 8.80 um, under the window's top; 5.11 on the second branch.  A quarter
     turn from rest the longest is 7.40.  If each leak is carried twice, the longest is 10.1.  [Corrects 665's "an l
     above 8.8 um means exactly five copies": that needs each leak carried once.]
  K10 (the record; AGENT; deduced) No register row changes.  Not derived: that the copies are the bulk's own; which side
     K7 has; that each leak follows one wave (665); what holds the swing A, which our plane's own energy pushes on, since
     the sum of the squares holds A^2; where the light field is; and l.

python3 ell_copies.py [--selftest | --mutants]
"""
import itertools
import math
import os
import sys
import warnings
from multiprocessing import Pool

import numpy as np
import sympy as sp
from scipy.optimize import fsolve

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ell_fourth as ef  # noqa: E402
import ell_heavy as eh  # noqa: E402
import ell_law as law  # noqa: E402
import ell_leak as el  # noqa: E402
import ell_thick as et  # noqa: E402

warnings.filterwarnings("ignore")
MUT, CACHE = {}, {}
WORDS = ("we need to derive it.", "symmetries of the")
OURS = (0, 1, 1, 1)                                          # the depth, then the three alike directions
G, C = 6.6743e-11, 2.99792458e8


def chain(ell=1.0, a=0.3):
    """K1: how many of so(2,7) keep the first j planes.  A plane of the bulk is a flat cut N.X = const of the
    hyperboloid; in the chart zeta = L(1 + k.y) the plane y_i = 0 is q_i.tau + k_i zeta/|k| = k_i L/|k|"""
    eta = np.diag([-1.0, -1.0] + [1.0] * 7)
    gens = []
    for i, j in itertools.combinations(range(9), 2):
        m = np.zeros((9, 9))
        m[i, j], m[j, i] = 1, -1
        gens.append(m @ eta)
    k = np.array([1 / ell, 1 / a, 1 / a, 1 / a])
    q = np.linalg.qr(np.column_stack([k / np.linalg.norm(k), np.eye(4)[:, 1:]]))[0]
    q[:, 0] *= np.sign(q[:, 0] @ k)

    def normal(i):
        cov = np.zeros(9)
        cov[6:9] = q[i, 1:]
        cov[0] = cov[2] = -q[i, 0] / np.linalg.norm(k)
        return np.linalg.inv(eta) @ cov
    cuts = [normal(i) for i in (1, 2, 3, 0)]
    return [len(gens) - (int(np.linalg.matrix_rank(np.array([[g @ n for n in cuts[:j]] for g in gens]).reshape(
        36, -1), tol=1e-9)) if j else 0) for j in range(5)]


def group(kind=OURS):
    n = len(kind)
    return [(p, s) for p in itertools.permutations(range(n)) if all(kind[p[i]] == kind[i] for i in range(n))
            for s in itertools.product((1, -1), repeat=n) if not (MUT.get("mirror") and s[0] < 0)]


def act(g, v):
    out = [None] * len(v)
    for i, x in enumerate(v):
        out[g[0][i]] = x if x in ("*", 0) else x * g[1][i]
    return tuple(out)


def steps(g):
    v = tuple(range(1, len(g[0]) + 1))
    w, n = act(g, v), 1
    while w != v:
        w, n = act(g, w), n + 1
    return n


def orbits(kind=OURS):
    """every way to place a field: 0 on that plane, + or - to one side of it, * passing through it"""
    g, seen, out = group(kind), set(), []
    for v in itertools.product((0, "*", 1, -1), repeat=len(kind)):
        if v not in seen:
            o = sorted({act(x, v) for x in g}, key=str)
            seen |= set(o)
            out.append((v, o))
    return out


def pointing(kind=OURS):
    """fields that also point along one of the three outside directions, kept to every place: a leak goes with the
    field's square, so a mirror turns the place and not the leak"""
    return [((v, "points"), sorted({(act(g, v), g[0][i]) for g in group(kind) for i in (1, 2, 3)}, key=str))
            for v, _ in orbits(kind)]


def patterns(o, kind=OURS):
    """the irreducible patterns of leaks over the places o: the eigenspaces of a random matrix averaged over the group"""
    rng, at = np.random.default_rng(7), {x: i for i, x in enumerate(o)}

    def go(g, x):
        return (act(g, x[0]), g[0][x[1]]) if isinstance(x[0], tuple) else act(g, x)
    moves = {tuple(at[go(g, x)] for x in o) for g in group(kind)}
    m = rng.normal(size=(len(o), len(o)))
    m, tot = m + m.T, np.zeros((len(o), len(o)))
    for p in moves:
        tot[np.ix_(p, p)] += m
    w, v = np.linalg.eigh(tot / len(moves))
    cut = [0, *(i for i in range(1, len(w)) if w[i] - w[i - 1] > 1e-7), len(w)]
    return [v[:, i:j] for i, j in zip(cut, cut[1:])]


def felt(v, most=12):
    """the first power whose sum over the places feels a turn inside the pattern"""
    rng = np.random.default_rng(3)
    c = rng.normal(size=(v.shape[1], 8))
    x = v @ (c / np.linalg.norm(c, axis=0))
    return next((p for p in range(1, most + 1) if np.ptp((x ** p).sum(axis=0)) > 1e-9), most + 1)


def census(kind=OURS, among=orbits):
    """K4: the places that leave a light field free: (place, how many, parts of the pattern, first power, leaks)"""
    got = []
    for v, o in among(kind):
        for w in patterns(o, kind):
            if w.shape[1] > 1 and felt(w) >= 5:
                x = w @ np.random.default_rng(5).normal(size=w.shape[1])
                got.append((v, len(o), w.shape[1], felt(w), len({round(float(q), 8) for q in x})))
    return len(orbits(kind)), got


def least():
    """K3, exact: four sums of powers fixed, four different leaks b_j each carried m_j times: sum m_j b_j^(p-1) db_j = 0
    has only db = 0, since its determinant is a Vandermonde one.  And gravity's parts against the dimensions"""
    b, m = sp.symbols("b1:5"), sp.symbols("m1:5")
    det = sp.Matrix(4, 4, lambda p, j: m[j] * b[j] ** p).det()
    van = sp.prod(m) * sp.prod(b[j] - b[i] for i, j in itertools.combinations(range(4), 2))
    return sp.simplify(det - van), [d for d in range(3, 30) if d * (d - 3) // 2 == d]


def turn():
    """K5: the step from one half-wall to the next as a proper rotation: a cycle of the three, and every sign turned"""
    m = np.zeros((4, 4))
    m[0, 0] = -1
    for i in range(3):
        m[1 + (i + 1) % 3, 1 + i] = -1
    n = next(k for k in range(1, 50) if np.allclose(np.linalg.matrix_power(m, k), np.eye(4)))
    g = ((0, 2, 3, 1), (-1, -1, -1, -1))
    seen, v = [], (1, 0, "*", "*")
    for _ in range(6):
        seen.append(v)
        v = act(g, v)
    return round(float(np.linalg.det(m))), n, len(set(seen)), v == seen[0]


def fifth():
    """K6: gravity's five parts under a fifth of a turn of our space, and a leak matrix pointing some way: its energy
    can't see which way.  L: spin 2"""
    lz = np.diag([2.0, 1, 0, -1, -2])
    up = np.diag([math.sqrt(6 - q * (q + 1)) for q in (1, 0, -1, -2)], 1)
    lx = (up + up.T) / 2
    roots = sorted(round(q * 72) % 360 for q in (2, 1, 0, -1, -2))
    move = [np.linalg.eigvalsh(2.4 * np.eye(5) + 0.4 * (math.cos(t) * lz + math.sin(t) * lx)) for t in (0.0, 0.9)]
    return roots, float(np.abs(move[0] - move[1]).max())


def through(theta):
    """K7: three walls, the leak +d on one side and -d on the other.  Kept apart, six; passing through, the two sum"""
    two = [[2.4 + s * 0.8 * math.cos(theta + 2 * math.pi * i / 3) for s in (1, -1)] for i in range(3)]
    return (sum(math.log((p - 1) * (q - 1)) for p, q in two), sum(math.log(p + q - 2) for p, q in two))


def sides():
    """K7, exact: the third wave left in the witness's logarithm (665's polynomial) when the other side's bulk is of
    radius r l, a leak b/(l t) being b r in that bulk's own units; and with one side only"""
    b, a, m, r, z = sp.symbols("b A m r z")                   # z = exp(i theta), w a third of a turn
    w = sp.Rational(-1, 2) + sp.sqrt(3) * sp.I / 2

    def side(sign, q):
        out = 0
        for k in range(3):
            x = (b + sign * a * (z * w ** k + w ** (3 - k) / z) / 2) * q - sp.Rational(3, 2)
            mu = m * q ** 2 + sp.Rational(15, 4)
            out += (2 * x ** 4 - 4 * x ** 2 * mu - 4 * x * mu + mu ** 2 - 3 * mu) / 8 / q ** 4
        return out

    def third(e):
        return 2 * sp.expand(e).coeff(z, 3)
    return (sp.simplify(third(side(1, 1) + side(-1, 1))), sp.simplify(third(side(1, 1)) - 3 * a ** 3 * (2 * b - 3) / 8),
            sp.simplify(third(side(1, 1) + side(-1, r)) + 9 * a ** 3 * (r - 1) / (8 * r)))


def direct(ell, p):
    """K8: our plane's push times (t/l)^p, over the dark energy"""
    t = eh.HC / (eh.push4(ell) * 0.5 ** 0.25)
    return 3 * C ** 4 / (4 * math.pi * G * ell ** 2) * (t / ell) ** p / ef.RHO


def wormhole(f):
    """K8: [AU]'s action, eq. 35, sqrt(3 pi) n M_Pl (1 - 2/pi)/(8 f_a), for a reach of f reduced Planck masses a radian
    of the wave (n = 6 of theta, whose own f_a is 6 f): and what the dark energy would need"""
    own = math.sqrt(3 * math.pi) * 6 * math.sqrt(8 * math.pi) / (8 * 6 * f) * (1 - 2 / math.pi)
    return own, math.log(1.956082e9 ** 4 / (ef.HC ** 3 * ef.RHO))                         # Planck's energy, J


def reach(a):
    """K9: the longest l when each of the six leaks is carried c times"""
    c, start = a
    if "poly" not in ef.CACHE:
        ef.setup()
    grav = law.MASSLESS * ef.part(0, 0.0)[0]

    def both(p):
        b, m2 = p
        if m2 <= -4 or b <= 2 - math.sqrt(4 + m2) + 1e-6:
            return [9.0, 9.0]
        six = law.leaks(6, b, (b - 2 + math.sqrt(4 + m2)) * (1 - 1e-9), 0.0)
        return [c * sum(et.run(x, m2) for x in six) + law.MASSLESS * 27 / 128,
                grav + c * sum(ef.part(x, m2)[0] for x in six)]
    b, m2 = fsolve(both, start, xtol=1e-9)
    s = (b - 2 + math.sqrt(4 + m2)) * (1 - 1e-9)
    top = c * law.height(6, b, s, m2, math.pi)
    return c, float(b), float(m2), float(s), law.LONG * (top / 16 / math.pi ** 2) ** 0.25, max(map(abs, both((b, m2))))


def compute():
    if "o" in CACHE and not MUT:
        return CACHE["o"]
    kind = (0, 1, 1, 2) if MUT.get("wall") else OURS
    text, g = el._item(667), group(kind)
    many = [steps(x) for x in g]
    o = {"words": all(w in text for w in WORDS), "chain": chain(), "size": len(g),
         "steps": sorted(set(many)), "alike": sorted({steps(x) for x in group((1, 1, 1, 1))}), "least": least(),
         "census": census(kind), "pointing": census(kind, pointing)[1], "turn": turn(), "fifth": fifth(),
         "through": [abs(p - q) for p, q in zip(through(0.0), through(0.5))], "sides": sides(),
         "direct": {(x, p): direct(x, p) for x in (eh.BOTTOM, eh.ELL) for p in (0, 4, 5, 6)},
         "wormhole": wormhole(1.0)}
    if "reach" not in CACHE:
        with Pool(3) as pool:
            CACHE["reach"] = pool.map(reach, [(1, (2.15, -3.04)), (1, (1.85, -3.34)), (2, (2.17, -3.14))])
    o["reach"] = CACHE["reach"]
    if not MUT:
        CACHE["o"] = o
    return o


def checks(o):
    r = [("K0", "read", "M's words 667", o["words"]),
         ("K1", "computed, exact", "empty bulk, one wall, two, three, and our plane: %s" % o["chain"],
          o["chain"] == [36, 28, 21, 15, 10]),
         ("K2", "computed, exact", "mirrors and exchanges: %d; steps to return: %s; if our plane were a fourth like "
          "wall: %s" % (o["size"], o["steps"], o["alike"]),
          o["size"] == 96 and o["steps"] == [1, 2, 3, 4, 6] and o["alike"] == [1, 2, 3, 4, 6, 8]),
         ("K3", "computed, exact", "the determinant less its product form: %s; gravity's parts equal the dimensions in "
          "%s" % o["least"], o["least"] == (0, [5]))]
    n, got = o["census"]
    small = [q for q in got if q[1] == min((x[1] for x in got), default=0)]
    r.append(("K4", "computed", "%d kinds of place, %d leave a light field free; smallest: %s; all: parts %s, first "
              "power felt %s, leaks %s, places %s" % (
                  n, len({q[0] for q in got}), [q[0] for q in small], *(sorted({q[i] for q in got}) for i in (2, 3, 4)),
                  sorted({q[1] for q in got})),
              n == 30 and bool(got) and all(q[0][0] in (1, -1) and q[2] == 2 and q[3] == 6 for q in got)
              and small[0][1] == 6 and (1, 0, "*", "*") in [q[0] for q in small]
              and {q[4] for q in got} <= {6, 12} and not census((0, 1, 1, 2))[1]))
    free = [q for q in o["pointing"] if q[0][0][0] in (0, "*")]
    r.append(("K4b", "computed", "a field that points outside, without our plane's mirror: %s" % [
        (q[0][0], q[1], q[3], q[4]) for q in free],
        {q[0][0] for q in free} == {(0, 1, 1, 1), ("*", 1, 1, 1)} and all(q[1:] == (24, 2, 6, 6) for q in free)))
    r.append(("K5", "computed, exact", "the step: determinant %d, back after %d, it visits %d half-walls and closes: %s"
              % o["turn"], o["turn"] == (1, 6, 6, True)))
    r.append(("K6", "computed, exact", "gravity's five parts turned by a fifth: %s degrees; the leaks move by %.0e when "
              "the light field turns" % o["fifth"], o["fifth"][0] == [0, 72, 144, 216, 288] and o["fifth"][1] < 1e-12))
    r.append(("K7", "computed, exact", "the light field moves six halves by %.1e and three whole walls by %.0e; the "
              "third wave left: %s with alike sides, 3A^3(2b - 3)/8 with one side (less: %s), -9A^3(r - 1)/8r with r l "
              "on the other (less: %s)" % (*o["through"], *o["sides"]),
              o["through"][0] > 1e-3 and o["through"][1] < 1e-12 and o["sides"] == (0, 0, 0)))
    d, w = o["direct"], o["wormhole"]
    r.append(("K8", "computed", "a direct push over the dark energy, fourth, fifth and sixth power: %.0e, %.0e, %.0e at "
              "8.24 um and %.0e, %.0e, %.0e at the window's bottom; at full strength %.0e; gravity's own action %.2f at "
              "a reach of one, %.0f needed" % (
                  *(d[x, p] for x in (eh.ELL, eh.BOTTOM) for p in (4, 5, 6)), d[eh.ELL, 0], *w),
              0.69 < w[0] < 0.71 and 280 < w[1] < 285 and d[eh.ELL, 4] > 1 > d[eh.BOTTOM, 6] > d[eh.ELL, 6]
              and d[eh.BOTTOM, 5] > 1 and d[eh.ELL, 0] > 1e62))
    q = o["reach"]
    r.append(("K9", "computed", "longest l: %.2f um, %.2f on the second branch, %.2f with each leak twice; a quarter "
              "turn out %.2f; M^2 %.3f" % (*(x[4] * 1e6 for x in q), q[0][4] * 1e6 / 2 ** 0.25, q[0][2]),
              max(x[5] for x in q) < 1e-5 and abs(q[0][4] - 8.80e-6) < 2e-8 and abs(q[1][4] - 5.11e-6) < 2e-8
              and abs(q[2][4] - 10.05e-6) < 5e-8))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    compute()
    caught = 0
    for name, tag in (("wall", "K4"), ("mirror", "K4")):
        MUT[name] = True
        bad = [x[0] for x in checks(compute()) if not x[3]]
        MUT.clear()
        caught += tag in bad
        print("  mutant %-6s %s" % (name, "caught by " + ", ".join(bad) if tag in bad else "MISSED " + str(bad)))
    print("%d/2 caught" % caught)
    return caught == 2


if __name__ == "__main__":
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    sys.exit(0 if selftest() else 1)
