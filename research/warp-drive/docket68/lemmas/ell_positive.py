#!/usr/bin/env python3
"""ell_positive.py -- item 669.  M: "Consider our works in positive geometry, what can those concepts of higher
dimensional geometry say to are current questions?"  The positive-geometry index (paper/pirm) put to what 667 and 668
left open: the other side of our plane, the number of copies, the light field, the walls' angles and ell.
Worked in the conversation (computed, stdlib + numpy + scipy + sympy; READ where marked; deduced where marked);
2026-12-23.  Built on ell_copies.py (667), ell_law.py (665) and paper/pirm/check.py.  Checked by an agent (P9).
Sources, READ: [MS] Mohammadi and Seemann, 2510.11614v1; [K] Karp, 1805.06004, abstract; [ABP] Arkani-Hamed, Benincasa
and Postnikov, 1709.02813, abstract; [DILY] Di Ubaldo, Iliesiu, Lin and Yan, 2605.05305, abstract.

  P0 (read) M's words 669.
  P1 (computed, exact; READ) The leaks are a positive geometry.  Take our plane's two sides of one size.  Then its energy
     sees n leaks only through their first four power sums, and no leak may go below 2 - nu (665).  The set of sums that
     can occur is what [MS] call a Vandermonde cell.  For six leaks it has 8 faces of the top size, the number of the
     cyclic polytope on six points in three dimensions.  Inside the cell the leaks can still move, in n - 4 ways if four
     of them differ.  On its edge they are fixed: "the preimages are unique up to permutation of coordinates" [MS].  So
     667's least number, five, is a statement of positivity: ordered points of the moment curve have positive
     determinants.
  P2 (computed; AGENT) How many light fields there can be.  Sides of one size: six leaks move in two ways.  One is the
     light field.  In the other rest is a saddle, so nothing else may move the leaks.  Position 2's bulk on the other
     side: the bending weighs each side by itself, which fixes five sums and not four, and leaves one way.  It is the
     light field's.
  P3 (computed; READ) The ring needs the two sides.  Take a pattern with two parts, sent round n walls by one step.  All
     its determinants can be positive only when it comes back with its sign turned.  For three walls that is six steps
     of a sixth of a turn.  [K]: "There is a unique totally nonnegative fixed point, given by taking n equally spaced
     points on ... the symmetric moment curve (if k is even)".
  P4 (computed, exact; READ; AGENT; the record) Edge or cut.  With a leak b on our plane the half space gives the form of
     a cosmological polytope [ABP] plus a part that splits into a piece for each point over (k + b).  A field that passes
     through gives the same first part and half the second.  So an image alone does not tell an edge from a cut; that
     nothing gets across does.  Six copies need an edge for the separate field, and no ruling says so.  [Corrects 667's
     table, which took 214 to mean one side.  "They ... are not mirror images of each other" speaks of two bulks.]
  P5 (computed, exact; AGENT) Alike in which chart.  The index's second check: a chart moves the function and not the
     form.  In each bulk's own units the two sides differ (213, B6).  In the flat chart a leak is beta - 3/(2 l).  If the
     two sides' leaks agree there, the third wave leaves every witness's logarithm, whatever the two sizes are.  They
     agree by themselves when our plane's own law is the same both ways and the fields end on it without a scale, with an
     edge term of 3/16.  That edge is a choice and not derived.
  P6 (computed; AGENT) So the six copies can stand on our side and position 2's, if our plane's inside is a mirror to one
     part in l/t.  Then everything larger than hbar c/l^4 is still unmoved.  What is left repeats three times a turn, not
     six.  For r = 2 its far part is 0.002 to 0.13.  The part from our plane's inside is two to three times larger, and a
     shape of the leak that is odd by one part in l/t can turn its sign.  So the height is not predicted, and 667's
     8.8 um holds for sides of one size only.
  P6b (computed, exact) Position 2's place in the 8D shape.  Give the depth l on our side and r l on the other, and let
     the three walls run straight through.  Each side solves the 8D bulk's equation with its own pull, 1/l^2 + 3/a^2 and
     1/(r l)^2 + 3/a^2; the two sides fit along our plane; and each wall's push is the same on both.  So position 2's
     bulk can be the other side of our plane.  The pull is not then one constant for both sides (641), and the difference
     is what 660's second wave has to make.
  P6c (computed; AGENT) What that costs.  With unlike sides our plane's mirror is broken by the bending, one part in l/t.
     So the symmetries forbid a direct push exactly only to the second power.  The third is allowed, with that one factor
     against it.  At a cost of t/l for each power it would be 3e4 times the dark energy at 8.24 um, where 667's sixth
     power was 1e-25 of it.  So nothing but the leaks may feel the light field.  And the two universes share a mean leak
     and a swing, which strains 650's "each cell has its own".
  P7 (computed, exact) What it says of the dark energy.  Its integrand is the potential of the form of an interval, from
     where the light field is to where it rests.  Such heights add, and they carry no scale.  So l is not in it: the
     index's fourth check, measurement decides.
  P8 (computed; READ) What it does not say.  A linear map carries any four crossing planes to any other four and leaves
     the form alone, so positive geometry does not see the walls' angles.  Nor does it forbid the sixth power.  A
     different positivity, that of gravity's own path integral, points the other way [DILY].
  P9 (the record; AGENT; deduced) No register row changes.

python3 ell_positive.py [--selftest | --mutants]
"""
import importlib.util
import itertools
import math
import os
import sys
import warnings
from multiprocessing import Pool

import numpy as np
import sympy as sp
from scipy.integrate import quad
from scipy.special import kve

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ell_copies as ec  # noqa: E402
import ell_law as law  # noqa: E402
import ell_leak as el  # noqa: E402

warnings.filterwarnings("ignore")
MUT, CACHE = {}, {}
WORDS = ("Consider our works in positive geometry,", "dimensional geometry say to")
CUTS = ((1e-9, 0.5), (0.5, 3), (3, 15), (15, 100), (100, 3000))


def index():
    """our own positive-geometry index, imported and not copied: the cyclic polytope on six points of the moment curve"""
    p = os.path.join(HERE, "..", "..", "paper", "pirm", "check.py")
    spec = importlib.util.spec_from_file_location("pirm_check", p)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    facets, faces = m.cyclic_polytope_faces()
    odd = [set(t) for t in itertools.combinations(range(6), 3) if frozenset(t) not in faces]
    return len(facets), odd


def halves():
    """P1: the two triples of leaks, taken in order of size, that the index finds to span no face.  Do they each hold
    every wall once?  Leak k of the ring belongs to wall k mod 3"""
    _, odd = index()
    got = []
    for theta in (0.05, 0.4, 0.9, 2.0, 3.3, 5.1):
        order = sorted(range(6), key=lambda k: math.cos(theta + math.pi * k / 3))
        got.append(all({order[i] % 3 for i in t} == {0, 1, 2} for t in odd))
    return odd, all(got)


def cell(n, d=4):
    """P1: faces of top size of [MS]'s cell, from their Theorem 2.1: d - 1 different values, other places 1"""
    m = d - 1
    one = [v for v in itertools.product(range(0, n + 1), repeat=m + 1) if sum(v) == n and all(
        v[i] == 1 for i in range(1, m + 1, 2)) and all(v[i] >= 1 for i in range(2, m + 1, 2))]
    two = [v for v in itertools.product(range(1, n + 1), repeat=m) if sum(v) == n and all(
        v[i] == 1 for i in range(1, m, 2))]
    return len(one) + len(two), 2 * (n - 2)


def ways(n):
    """P1: the free ways of n leaks, away from rest: n less the rank of the four sums"""
    b = [2.3 + 0.9 * math.cos(0.3 + 2 * math.pi * k / n) for k in range(n)]
    return n - int(np.linalg.matrix_rank(np.array([[p * x ** (p - 1) for x in b] for p in range(1, 5)]), tol=1e-9))


def shut(x, nu):
    return x * kve(abs(nu - 1), x) / kve(nu, x) + nu - 2


def saddle(b, a, m2):
    """P2: the dark energy's change for each pair of equal leaks split by e, over e^2, the four sums held.  Keeping the
    other pair w whole while v splits moves prod(S + b_k) by -e^2 P''(-v)(S + w)/(2(w - v))"""
    nu, out = math.sqrt(4 + m2), []
    ring = [b + a * math.cos(math.pi * k / 3) for k in range(6)]
    for v, w in ((b + a / 2, b - a / 2), (b - a / 2, b + a / 2)):
        rest = math.prod(q - v for q in (b + a, b - a, w, w))
        k = (1 if MUT.get("split") else -1) * rest / (w - v)

        def f(x, w=w):
            return x ** 3 * (shut(x, nu) + w) / math.prod(shut(x, nu) + q for q in ring)
        out.append(k * sum(quad(f, p, q, limit=200)[0] for p, q in CUTS))
    return out


def unlike():
    """P2: three leaks on each side of unlike size.  The bending weighs each side's sum and sum of squares by itself; the
    cubes come in together.  The ways left, and how far the light field's turn is from that way"""
    x = [0.3 + 2 * math.pi * i / 3 for i in range(3)]
    p, q = [2.3 + math.cos(v) for v in x], [2.3 - math.cos(v) for v in x]
    j = np.array([[1] * 3 + [0] * 3, [0] * 3 + [1] * 3, p + [0] * 3, [0] * 3 + q, [v * v for v in p + q]])
    turn = np.array([math.sin(v) for v in x] + [-math.sin(v) for v in x])
    return 6 - int(np.linalg.matrix_rank(j)), float(np.abs(j @ turn).max())


def cubic(t, l, lo, odd, hat=0.85, m2=-3.05):
    """P6: the cube of the leak's move in ln det for one side, of radius l, of our plane with its real inside: the flat
    chart's Riccati equation to third order, with a flat edge at the centre.  odd: an odd part in the leak's shape"""
    nu, s0, mid = math.sqrt(4 + m2), 0.5 * (1 / l + 1 / lo), -0.5 * (1 / l - 1 / lo)
    big = hat + 0.75 * (1 / l + 1 / lo)
    k = np.concatenate([np.linspace(1e-3, 20, 200), np.geomspace(20.2, 120 / t, 700)])
    n, h = 8000, 16.0 / 8000

    def bend(s):
        return math.exp(t * (mid * s - s0 * math.log(math.cosh(s))))

    def f(s, w):
        o, th, se = bend(s), math.tanh(s), 1 / math.cosh(s) ** 2
        m = o * o * (big * se / t + m2 / l ** 2 * th * th - 1.5 * s0 * se / t + 3.75 * (mid - s0 * th) ** 2)
        g = o * o * se / t * (1 + odd * th)
        return t / o * np.array([w[0] ** 2 - k * k - m, 2 * w[0] * w[1] - g, 2 * w[0] * w[2] + w[1] ** 2,
                                 2 * w[0] * w[3] + 2 * w[1] * w[2], -w[3]])
    z = l / bend(16.0)
    w = np.array([k * kve(abs(nu - 1), k * z) / kve(nu, k * z) + (nu - 0.5) / z] + [0 * k] * 4)
    for i in range(n):
        s = 16.0 - i * h
        a = f(s, w)
        b = f(s - h / 2, w - h / 2 * a)
        c = f(s - h / 2, w - h / 2 * b)
        w = w - h / 6 * (a + 2 * b + 2 * c + f(s - h, w - h * c))
    y = k ** 3 * (w[3] / w[0] - w[1] * w[2] / w[0] ** 2 + w[1] ** 3 / 3 / w[0] ** 3 + w[4])
    return 1.5 * float(np.sum((y[1:] + y[:-1]) / 2 * np.diff(k)))


def inside(a):
    """P6: the light field's height over the cube of its swing, V(0) less V(60 degrees), for sides l and 2 l"""
    t, odd = a
    one, two = cubic(t, 1.0, 2.0, odd), cubic(t, 2.0, 1.0, -odd)
    return t, odd, one, one - two


def thin(hat=0.85, m2=-3.05):
    nu = math.sqrt(4 + m2)

    def f(k):
        return k ** 3 / 3 * ((shut(k, nu) + 1.5 + hat) ** -3 - ((shut(2 * k, nu) + 1.5) / 2 + hat) ** -3)
    return 1.5 * sum(quad(f, p, q, limit=200)[0] for p, q in CUTS)


def ring(n):
    """P3: steps, in degrees, that carry two-part vectors round n walls with every determinant positive, for a return
    with the sign kept and with it turned"""
    got = {}
    for sign in (1, -1):
        steps = [2 * math.pi * j / n if sign > 0 else math.pi * (2 * j + 1) / n for j in range(n)]
        good = [s for s in steps if min(math.sin((k - i) * s) for i in range(n) for k in range(i + 1, n)) > 1e-9]
        got[sign] = [round(math.degrees(s), 6) for s in good]
    return got


def image():
    """P4, exact: the exchange between two points at depths weighted by x1 and x2, in a half space with a leak b"""
    x1, x2, k, b = sp.symbols("x1 x2 k b", positive=True)
    back = 1 if MUT.get("image") else (k - b) / (k + b)
    whole = (1 / ((x1 + x2) * (x1 + k)) + 1 / ((x1 + x2) * (x2 + k)) + back / ((x1 + k) * (x2 + k))) / (2 * k)
    form = 1 / ((x1 + x2) * (x1 + k) * (x2 + k))
    return sp.simplify(whole - form - 1 / ((x1 + k) * (x2 + k) * (k + b)))


def chart():
    """P5, exact: the third wave left in the witness's logarithm (665's polynomial, 667's sides) in the flat chart, and
    the leak in that chart from our plane's own law: Int of (3/2)A'' over a half of the plane, outward"""
    h, h2, a, m, m2, r, z, l1, l2, big = sp.symbols("h h2 A m m2 r z l1 l2 B", positive=True)
    w = sp.Rational(-1, 2) + sp.sqrt(3) * sp.I / 2

    def side(sign, q, hat, mass):
        out = 0
        for k in range(3):
            x = (hat + sp.Rational(3, 2) / q + sign * a * (z * w ** k + w ** (3 - k) / z) / 2) * q - sp.Rational(3, 2)
            mu = mass + sp.Rational(15, 4)
            out += (2 * x ** 4 - 4 * x ** 2 * mu - 4 * x * mu + mu ** 2 - 3 * mu) / 8 / q ** 4
        return out
    left = sp.simplify(2 * sp.expand(side(1, 1, h, m) + side(-1, r, h2, m2)).coeff(z, 3))
    mid = (1 / l2 - 1 / l1) / 2                              # A' at our plane's centre, towards side 1
    flat = [big + sp.Rational(3, 2) * (-1 / x - s * mid) for x, s in ((l1, 1), (l2, -1))]
    plain = [f + sp.Rational(3, 2) * s * mid for f, s in zip(flat, (1, -1))]
    return (sp.simplify(left - sp.Rational(3, 4) * a ** 3 * (h - h2)), sp.simplify(left.subs(h2, h)),
            sp.simplify(flat[0] - flat[1]), sp.simplify(flat[0] - big + sp.Rational(3, 4) * (1 / l1 + 1 / l2)),
            sp.simplify(plain[0] - plain[1] + sp.Rational(3, 2) * (1 / l1 - 1 / l2)))


def place():
    """P6b, exact: g = eta/H^2, H = 1 + k0 y0 + sum k_i y_i.  Ricci plus 7 |k|^2 g; the metric on y0 = 0 less its value
    for another k0; and a wall's bending, n.grad of ln(1/H) in proper length, for two values of k0"""
    y, k = sp.symbols("y0:8", real=True), sp.symbols("k0:4", positive=True)
    h = 1 + sum(p * q for p, q in zip(k, y[4:]))                               # y[4] is the depth, y[5:] the walls'
    eta = sp.diag(-1, *[1] * 7)
    u = -sp.log(h)                                                             # g = exp(2u) eta, eight dimensions
    d1 = [sp.diff(u, q) for q in y]
    box = sum(eta[i, i] * sp.diff(u, q, 2) for i, q in enumerate(y))
    sq = sum(eta[i, i] * d1[i] ** 2 for i in range(8))
    ricci = [[-6 * (sp.diff(u, p, q) - d1[i] * d1[j]) - (box + 6 * sq) * eta[i, j] for j, q in enumerate(y)]
             for i, p in enumerate(y)]
    left = {sp.simplify(ricci[i][j] + 7 * sum(q ** 2 for q in k) * eta[i, j] / h ** 2) for i in range(8)
            for j in range(8)}
    other = h.subs(k[0], k[0] / 2)
    bend = [sp.simplify(-sp.diff(sp.log(1 / f), y[5]) * f) for f in (h, other)]
    return left, sp.simplify((h - other).subs(y[4], 0)), [sp.simplify(b - k[1]) for b in bend]


def wave(r, hat, a, m2, theta):
    """P6: the far part of the energy, in hbar c/16 pi^2 l^4, from theta = 0: three walls on a side of radius l with
    leaks hat + a cos, and three on a side of radius r l with hat - a cos, in the flat chart"""
    nu, c = math.sqrt(4 + m2), a ** 3 / 4
    d = c * (math.cos(3 * theta) - 1)

    def f(k):
        p, q = shut(k, nu) + 1.5 + hat, (shut(k * r, nu) + 1.5) / r + hat
        one, two = (x ** 3 - 0.75 * a * a * x for x in (p, q))
        one, two = one + c, two - c
        return k ** 3 * math.log1p(d * ((q - p) * (q * q + p * q + p * p - 0.75 * a * a) - 2 * c - d) / (one * two))
    return sum(quad(f, p, q, limit=300)[0] for p, q in CUTS)


def far(r, m2=-3.05):
    nu, out = math.sqrt(4 + m2), []
    for hat in (0.65, 0.8):
        edge = min(hat + nu - 0.5, hat + (nu - 0.5) / r)
        for part in (0.3, 0.5, 0.8, 0.99):
            v = [wave(r, hat, part * edge, m2, math.pi * q / 12) for q in range(5)]
            out.append((hat, part, max(v) - min(v), max(range(5), key=lambda i: abs(v[i]))))
    return out


def interval():
    """P7, exact: the integrand of 665's height is minus the potential of the form of the interval from c = cos v to 1"""
    t, c, m = sp.symbols("T c m", positive=True)
    form = 1 / (t - c) - 1 / (t - 1)
    height = sp.log((t - c) / (t - 1))
    add = sp.log((t - c) / (t - m)) + sp.log((t - m) / (t - 1)) - height
    return sp.simplify(sp.diff(height, t) - form), sp.simplify(sp.expand_log(add, force=True))


def angles():
    """P8: four planes crossing at any angles are the four coordinate planes seen through a linear map"""
    g = np.random.default_rng(4).normal(size=(4, 4))
    return float(np.abs(g @ np.linalg.inv(g) - np.eye(4)).max()), abs(float(np.linalg.det(g))) > 1e-3


def compute():
    if "o" in CACHE and not MUT:
        return CACHE["o"]
    text = el._item(669)
    o = {"words": all(w in text for w in WORDS), "halves": halves(), "cell": [cell(n) for n in (5, 6, 7, 8)],
         "ways": [ways(n) for n in (4, 5, 6, 7)], "saddle": [saddle(b, a, -3.05) for b, a in (
             (2.15, 1.12), (2.27, 0.98), (2.4, 0.82))], "ring": {n: ring(n) for n in (3, 4, 5, 6)},
         "unlike": unlike(),
         "group": len({tuple(ec.act(g, v) for v in ec.orbits()[[x[0] for x in ec.orbits()].index((1, 0, "*", "*"))][1])
                       for g in ec.group()}),
         "image": image(), "chart": chart(), "place": place(), "interval": interval(),
         "far": {r: far(r) for r in (1.0, 2.0)}, "third": [ec.direct(x, 4) for x in (ec.eh.BOTTOM, ec.eh.ELL)],
         "exact": sorted({ec.felt(w) for _, q in ec.orbits() for w in ec.patterns(q) if w.shape[1] == 2}),
         "angles": angles(), "law": law.height(6, 0.65 + 1.5, 0.99 * (0.65 + math.sqrt(0.95) - 0.5), -3.05, math.pi)}
    if "inside" not in CACHE:
        with Pool(3) as pool:
            CACHE["inside"] = pool.map(inside, [(0.01, 0.0), (0.005, 0.0), (0.01, 0.02)], chunksize=1)
    o["inside"], o["thin"] = CACHE["inside"], thin()
    if not MUT:
        CACHE["o"] = o
    return o


def checks(o):
    r = [("P0", "read", "M's words 669", o["words"])]
    r.append(("P1", "computed, exact", "top faces of the cell for 5 to 8 leaks and of the cyclic polytope: %s; "
              "free ways of 4 to 7 leaks: %s; the index's two triples %s each hold every wall once: %s" % (
                  o["cell"], o["ways"], [sorted(x + 1 for x in t) for t in o["halves"][0]], o["halves"][1]),
              all(p == q for p, q in o["cell"]) and o["ways"] == [0, 1, 2, 3] and o["halves"][1]
              and [sorted(t) for t in o["halves"][0]] == [[0, 2, 4], [1, 3, 5]]))
    r.append(("P2", "computed", "the dark energy as the upper pair splits, and the lower: %s" % "; ".join(
        "%.3f, %.3f" % tuple(q) for q in o["saddle"]), all(p < 0 < q and p + q > 0 for p, q in o["saddle"])))
    r.append(("P2b", "computed", "with sides of unlike size six leaks have %d way; the light field's turn "
              "misses it by %.0e" % o["unlike"], o["unlike"][0] == 1 and o["unlike"][1] < 1e-12))
    r.append(("P3", "computed", "steps with every determinant positive, sign kept and sign turned: %s; the ring's "
              "group: %d" % ("; ".join("%d walls %s %s" % (n, q[1], q[-1]) for n, q in o["ring"].items()), o["group"]),
              all(q[1] == [] and q[-1] == [180 / n] for n, q in o["ring"].items()) and o["group"] == 12))
    r.append(("P4", "computed, exact", "the half space less a polytope's form and a split part: %s" % o["image"],
              o["image"] == 0))
    r.append(("P5", "computed, exact", "third wave less 3A^3(h1 - h2)/4: %s; with the leaks equal in the flat chart: "
              "%s; from our plane's law they differ by %s; less B - 3(1/l1 + 1/l2)/4: %s; with a plain edge, less "
              "3(1/l1 - 1/l2)/2: %s" % o["chart"], o["chart"] == (0, 0, 0, 0, 0)))
    one, two = o["far"][1.0], o["far"][2.0]
    r.append(("P6", "computed", "far part, r = 1: %s; r = 2: %s; 665's height at the first's end %.4f" % (
        ", ".join("%.4f" % q[2] for q in one), ", ".join("%.4f" % q[2] for q in two), o["law"]),
        abs(one[3][2] / o["law"] - 1) < 0.02 and all(q[3] == 4 for q in two) and all(q[3] == 2 for q in one)
        and 1e-3 < min(q[2] for q in two) and max(q[2] for q in two) < 0.2))
    q = o["inside"]
    r.append(("P6a", "computed", "height over the swing's cube, sides 1 and 2: far part %.3f; with our plane's inside "
              "%.3f at t/l = %g and %.3f at %g; one side alone %.1f; with an odd part of %g in the leak's shape %.2f" % (
                  o["thin"], q[0][3], q[0][0], q[1][3], q[1][0], q[1][2], q[2][1], q[2][3]),
              abs(o["thin"] + 0.102) < 1e-3 and -0.36 < q[1][3] < q[0][3] < -0.29 and q[1][2] > 40 and q[2][3] > 0.5))
    r.append(("P6b", "computed, exact", "Ricci plus 7 K g: %s; the two sides' metrics on our plane differ by %s; each "
              "wall's bending less 1/a: %s" % o["place"], o["place"] == ({0}, 0, [0, 0])))
    r.append(("P6c", "computed", "two-part patterns are first felt at powers %s; the third with one factor of the "
              "bending, over the dark energy: %.0e at the window's bottom and %.0e at 8.24 um" % (
                  o["exact"], *o["third"]),
              o["exact"] == [3, 6] and o["third"][1] > 1e4))
    r.append(("P7", "computed, exact", "the integrand less an interval's potential: %s; two heights less their sum: "
              "%s" % o["interval"], o["interval"] == (0, 0)))
    r.append(("P8", "computed", "four crossing planes sent to the coordinate planes, to %.0e" % o["angles"][0],
              o["angles"][0] < 1e-9 and o["angles"][1]))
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
    for name, tag in (("image", "P4"), ("split", "P2")):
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
