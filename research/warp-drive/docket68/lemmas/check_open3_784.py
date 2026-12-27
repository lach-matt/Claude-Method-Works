#!/usr/bin/env python3
"""check_open3_784.py -- second reader of ENERGY-785 and OPEN-SHARED-784 (items 784 to 789).

Page: CHECK-OPEN3-784.md.  Own derivations and code; nothing of the read pages' scripts is imported.
Pairs of numbers: smallest and largest l (0.667 nm, 10.607 um).  E: the README's energy, r_h its hole's radius.
  exact:    A1 A3 A5 A6 A7 A8 A12.   computed: A2 A9 A10 A11 A13.   estimate: A4, A9's distance, A11's use.
  looked up: A14 (words of the two pages, the record and the table stand where the page says).
  read:     N = 2.5e28 bits, l's ends (the record); write times 33 min, 13 h (WIDTH-781) and 1e-6 s, 6e-4 s on the
            lines (ONEWAY-772, 2); gaps 4.7, 8.4 r_h and the widest ones (LACK-769, CHECK-GAP-769, WIDTH-781, W16);
            0.17 of a body's m c^2 in 100 from iron, 1.1e16 J (ENERGY-785, B9; its nuclei looked over, not redone).
  recalled: the drop's 0.711 MeV; pairs made by GeV light, 1.7e-3 m2/kg, some 40 MeV left in a body by each; 5 J/kg;
            the law of a plane in a bulk (Shiromizu, Maeda, Sasaki: G = 8 pi G T + squares - the bulk's own bend).
  assumed:  Einstein's law in the bulk; round shapes; a wet body's bits go as its weight.
What A5 to A8 say.  A sphere that is smallest in every direction of the bulk and keeps its size passes no energy in sum.
That needs: (1) Einstein's law, (2) a closed round throat that cuts the bulk in two, (3) a steady size.  "So our E stays
here and position n pays" needs a fourth: (4) two far skies, each with its own gravity, whose lines end in the throat.
Item 785 (1) has one gravity, 766 has the bulk go round outside, 789 has coin and tube as one.  Then (4) is gone.
CLOSED and not touched: how a share is found, sorted, told apart or read; how anything is read at position n.
Run: python3 check_open3_784.py [--selftest | --mutants]
"""
import math
import sys
import time
from fractions import Fraction as F
from pathlib import Path

import numpy as np
import sympy as sp

PI, G, C, HB, LN2 = math.pi, 6.67430e-11, 299792458.0, 1.054571817e-34, math.log(2)
ELL, N, KG = (0.667e-9, 10.607e-6), 2.5e28, 70.0
MC2, GEV = KG * C * C, 1.602176634e-10
S = Path(__file__).resolve().parents[1]
DOCK = S


def rh(i, n=N):
    """the hole in five dimensions whose surface holds n bits: 2 pi^2 r^3 c^3 = 4 G l hbar n ln 2"""
    return (2 * G * ELL[i] * HB * n * LN2 / (PI**2 * C**3)) ** (1 / 3)


def E(i, n=N):
    return 3 * PI * C**4 * rh(i, n) ** 2 / (8 * G * ELL[i])


def two(f, s="%.2g"):
    return " / ".join(s % f(i) for i in (0, 1))


def a1(mut):
    """energy kept: lands + stock = copy + over.  What of it is 'ours' is a name"""
    m, out = F(1), []
    for name, lands in (("E, small l", F(245, 100)), ("E, large l", F(97, 1000)), ("all of m c^2", F(1))):
        over = lands + m - m
        named = min(lands, m)                                        # as much as the copy can hold of what came over
        freed = named * (2 if mut else 1)                            # as much of the stock's is let go for it
        out.append((name, over, (lands - named) + freed == over, float(named / lands)))
    ok = all(o[1] > 0 and o[2] for o in out) and out[0][3] < 0.42 and out[1][3] == 1
    return ok, "over beside the copy, in m c^2: " + "; ".join("%s: %s, and the same if what came is " \
        "counted into the copy" % (
        o[0], float(o[1])) for o in out) + " (up to %.2f, %.0f of E).  So 'counted twice' tells (b) " \
        "from (a) in nothing" % (
            out[0][3], out[1][3])


def a2(mut):
    r = [E(i) / MC2 for i in (0, 1)]
    if mut:
        r[0] /= 4
    l0 = ELL[0] * r[0] ** 3
    law = [(E(i, 8 * N) / E(i)) / 4 for i in (0, 1)]                  # N^(2/3)
    return 2.4 < r[0] < 2.5 and 0.09 < r[1] < 0.1 and 9.5e-9 < l0 < 1e-8 and max(abs(x - 1) for x in law) < 1e-9, \
        "E = %s J, %.3f / %.4f of m c^2, alike at l = %.2g m.  All of the body's own m c^2 is %.2f / " \
        "%.1f of E, so 'its " \
        "nucleons hold the rest' fails at small l.  For E there to be m c^2 a person needs %.2f / %.1f, " \
        "and it goes as " \
        "weight^(1/3)" % (two(E, "%.3g"), *r, l0, 1 / r[0], 1 / r[1], 1 / r[0], 1 / r[1])


def a3(mut):
    """still empty bulk, light planes: action weight Int A^2 dy; strength of gravity at a plane A_n^2 G5/Int A^2"""
    rng, worst = np.random.default_rng(3), 0
    for _ in range(300):
        k, n = 1.0, 40001
        y = np.linspace(-14, 14, n)
        off = rng.uniform(-1, 1)
        A = np.exp(-k * np.abs(y - off))
        i, j = rng.integers(12000, 28000, 2)
        w = np.trapezoid(A * A, y) if hasattr(np, "trapezoid") else np.trapz(A * A, y)
        g = [A[q] ** (2 if not mut else 1) / w for q in (i, j)]
        reads = A[i] / A[j]                                          # an amount of here by the clocks of there
        worst = max(worst, abs(reads / math.sqrt(g[0] / g[1]) - 1))
    near = {g: [math.expm1(g * rh(i) / ELL[i]) for i in (0, 1)] for g in (4.7, 8.4)}
    wide = [980 * rh(0) / ELL[0], 8500 * rh(1) / ELL[1]]
    return worst < 1e-9 and near[4.7][0] < 6.1e-8 < near[8.4][0] and wide[0] > 1e-5, \
        "amount = sqrt(G/G_n) in 300 still empty bulks, to %.0e; clocks of two planes 4.7 r_h apart " \
        "differ by %.1e / %.1e " \
        "at the most, 8.4 apart %.1e / %.1e, at the widest rest gap allowed %.1e / %.1e" % (
            worst, *near[4.7], *near[8.4], *wide)


def a4(mut):
    """how much of a body's m c^2 hangs on magnetism's strength (charge): the push in its nuclei, by the drop"""
    comp = {"O": (.6135, 8, 16), "C": (.2283, 6, 12), "H": (.0999, 1, 1), "N": (.0257, 7, 14), "Ca": (.0143, 20, 40),
            "P": (.0111, 15, 31)}
    push = sum(x * .711 * z * (z - 1) / a ** (1 / 3) / (a * 931.5) for x, z, a in comp.values())
    own = .55 * 1.0 / 938.3
    tot = (push + own) * (30 if mut else 1)
    field = 1e11 * 5.05e-27 * 2.8 / (938.3 * 1.602e-13)     # a proton's own magnet, strongest field known
    return 1e-3 < tot < 2e-3 and field < 1e-5, "no charge at all would take %.1e off m c^2; the " \
        "strongest known field " \
        "moves a proton's by %.0e.  So magnetism changes what a body weighs by 2 in 1,000 or less, if " \
        "weaker than ours" % (
            tot, field)


t, l = sp.symbols("t l", real=True)


def einstein(n):
    """-A^2 dt^2 + B^2 dl^2 + r^2 (round n-sphere): G_tl, and the mass function r^(n-1) (1 - (grad r)^2)"""
    A, B, r = (sp.Function(x)(t, l) for x in "ABr")
    th = sp.symbols("q1:%d" % (n + 1))
    x = (t, l) + th
    d = [-A**2, B**2]
    for k in range(n):
        d.append(r**2 * sp.prod([sp.sin(q) ** 2 for q in th[:k]]))
    g, gi = sp.diag(*d), sp.diag(*[1 / v for v in d])
    m = n + 2
    Gm = [[[gi[i, i] * (sp.diff(g[i, j], x[k]) + sp.diff(g[i, k], x[j]) - sp.diff(g[j, k], x[i])) / 2
            for k in range(m)] for j in range(m)] for i in range(m)]

    def ric(a, b):
        return sum(sp.diff(Gm[i][a][b], x[i]) - sp.diff(Gm[i][a][i], x[b]) + sum(
            Gm[i][i][s] * Gm[s][a][b] - Gm[i][b][s] * Gm[s][a][i] for s in range(m)) for i in range(m))
    return A, B, r, sp.simplify(ric(0, 1)), ric


def a5(mut):
    out, ok = [], True
    for n in (3, 2):
        A, B, r, R, _ = einstein(n)                                   # G_tl = R_tl, the metric has no tl part
        want = -n / r * (sp.diff(r, t, l) - sp.diff(A, l) / A * sp.diff(r, t) - sp.diff(B, t) / B * sp.diff(r, l))
        ok &= sp.simplify(R - want) == 0
        rr = sp.Symbol("r0", positive=True)
        a_l, a, rt = sp.symbols("A_l A r_t")
        # at the throat r_l = 0 at every moment, so r_tl = 0 too
        there = -n / rr * (0 - a_l / a * (rt + (1 if mut else 0)))
        ok &= there.subs(rt, 0) == 0
        out.append("%d+1 directions: %s" % (n + 1, sp.sstr(there)))
    return bool(ok), "what flows at a throat (r_l = 0 always): " + "; ".join(out) + ".  Steady (r_t = " \
        "0): nought, whatever " \
        "is there, a weight on either side too.  Breathing: not nought at each moment"


def a6(mut):
    """the breath, and the skin: two far skies whose gravities are held apart"""
    A, B, r, R, ric = einstein(3)
    m = r**2 * (1 + sp.diff(r, t) ** 2 / A**2 - sp.diff(r, l) ** 2 / B**2)
    g = {0: -A**2, 1: B**2}
    # G^l_t, G^l_l by R and the trace
    Rtt, Rll = ric(0, 0), ric(1, 1)
    q = sp.simplify(ric(2, 2))
    tr = Rtt / g[0] + Rll / g[1] + 3 * q / r**2
    Glt, Gll = R / B**2, Rll / g[1] - tr / 2
    rhs = sp.Rational(2, 3) * r**3 * (Glt * sp.diff(r, l) - Gll * sp.diff(r, t))
    ident = sp.simplify(sp.diff(m, t) - rhs)
    # so at the throat (r_l = 0) what each side holds inside its fixed far weight hangs on r and r_t alone
    size = lambda x, v: x * x * (1 + v * v)                            # noqa: E731
    s = np.linspace(0, 2 * PI, 9)
    loop = size(1 + .1 * math.sin(s[-1] + (.5 if mut else 0)), .1 * math.cos(s[-1])) - size(1, .1)
    # skin at a = sqrt2 r_h: ours 0 -> E, theirs E -> 0; the push of the skin keeps sqrt f1 + sqrt f2
    k = math.sqrt(1) + math.sqrt(.5)
    w = np.linspace(0, 1, 11)
    theirs = 2 * (1 - (k - np.sqrt(1 - w / 2)) ** 2)
    rate = [-(theirs[1] - theirs[0]) / .1, -(theirs[-1] - theirs[-2]) / .1]
    return ident == 0 and abs(loop) < 1e-9 and abs(theirs[-1]) < 1e-9 and rate[0] < .8 and rate[1] > 1.3, \
        "each side's far weight can't change, and what the throat holds hangs on size and speed only: " \
        "over a whole breath " \
        "nought again (%.0e).  On the skin E goes in here and all of E comes out there (%.2f to %.2f of " \
        "each piece), their " \
        "mouth from E to %.0e" % (loop, *rate, abs(theirs[-1]))


def a7(mut):
    """one gravity, the planes D apart: what each side feels of E, before and after.  Beside it the coin's own books"""
    D = 4.7
    far = [1 / (1 + (D / R) ** 2) for R in (10, 100, 1e3, 1e6)]       # 1/R^2 near; beyond l both strengths are alike
    tube = {"ours": (1, far[2]), "theirs": (far[2] if not mut else 0, 1)}
    coin = {"ours": (1 + 0, 0 + 1), "theirs": (0 + 1, 1 + 0)}         # light in the sky + mouth, before; after
    same = all(abs(tube[k][j] - coin[k][j]) < 1e-4 for k in coin for j in (0, 1))
    return same, "felt from 1,000 radii off, in E, before and after.  Coin, gravities apart: ours 1 " \
        "(light) + 0 (mouth), " \
        "0 + 1; theirs 0 + 1, 1 + 0.  Tube, one gravity: ours 1, %.5f; theirs %.5f, 1.  The same books: " \
        "'their mouth weighs " \
        "E beforehand' is our own E, felt over there.  Off by %.0e, %.0e, %.0e at 10, 100, 1,000 radii" % (
            tube["ours"][1], tube["theirs"][0], *[1 - x for x in far[:3]])


def a8(mut):
    """in the neck the round thing at the waist is a 2-sphere on the sheet; does it cut the bulk in two?"""
    # a ring round the waist's sphere: from inside the tube to outside through the bulk w/out meeting the sheet?
    # sheet: rho = a at every depth |z| < D/2, and the two flat sheets rho > a at z = +-D/2.  Regions by a flood fill
    n, a, d = 81, 20, 12
    wall = np.zeros((n, n), bool)
    z0 = n // 2
    wall[a, z0 - d:z0 + d + 1] = True
    wall[a:, z0 - d] = wall[a:, z0 + d] = True
    if mut:
        wall[a:n, :] = True                                           # a cut: nothing outside the waist
    seen, todo = {(0, 0)}, [(0, 0)]
    while todo:
        p, q = todo.pop()
        for u, v in ((p + 1, q), (p - 1, q), (p, q + 1), (p, q - 1)):
            if 0 <= u < n and 0 <= v < n and (u, v) not in seen and not wall[u, v]:
                seen.add((u, v))
                todo.append((u, v))
    join = (n - 1, 0) in seen and (n - 1, n - 1) in seen and (0, z0) in seen
    return join, "the outer bulk above our sheet, below theirs and inside the tube is one piece: the " \
        "waist cuts nothing off, " \
        "and gravity's lines go round.  On the sheet itself (three directions) A5 still gives nought in " \
        "sum: there the " \
        "bulk's own bend shows as the counter flow (recalled law), and nobody pays it"


def a9(mut):
    """what lands: colours, a deadly dose, the reach of it in empty space"""
    col = [1.03 * HB * C / rh(i) / GEV for i in (0, 1)]
    n = [E(i) / (col[i] * GEV) for i in (0, 1)]
    dose = 5 * KG
    part = [dose / E(i) * (1e3 if mut else 1) for i in (0, 1)]
    reach = [math.sqrt(n[i] * 1.7e-3 * 0.040 * GEV / (4 * PI * 5)) / 1e3 for i in (0, 1)]
    left = [1.1e16 / E(i) for i in (0, 1)]
    return max(part) < 1e-15 and 20 < col[0] < 28 and .8 < col[1] < 1.1 and 500 < min(reach) < 1500, \
        "%s megatons; quanta of %.0f / %.2f GeV, %.1e / %.1e of them; the most a copy may take up and " \
        "live is %.0e / %.0e " \
        "of E (one degree is %.0f times that); deadly within some %.0f / %.0f km of empty space; taken " \
        "up by building from " \
        "iron %.1e / " \
        "%.1e" % (two(lambda i: E(i) / 4.184e15, "%.0f"), *col, *n, *part, 3500 * KG / dose, *reach, *left)


def a10(mut):
    slow, fast = (33 * 60., 13 * 3600.), (1e-6, 6e-4)
    p = [[E(i) / x[i] for i in (0, 1)] for x in (slow, fast)]
    see = [math.sqrt(v / (4 * PI * 1361)) / 1e3 for v in p[0]]
    if mut:
        p[1] = p[0]
    return abs(see[0] / 675 - 1) < .02 and abs(see[1] / 28 - 1) < .02 and p[1][0] / p[0][0] > 1e7, \
        "one track: %.1e / %.1e W, as strong as sunlight at %.0f / %.0f km; along the neck's own lines " \
        "%.0e / %.0e W" % (
            *p[0], *see, *p[1])


def corr(m, rs, Q=1 << 17):
    q = 2 * PI * (np.arange(Q) + .5) / Q
    w = np.sqrt(m * m + 4 * np.sin(q / 2) ** 2)
    c = [np.cos(q * r) for r in rs]
    return np.array([(v / w).mean() / 2 for v in c]), np.array([(v * w).mean() / 2 for v in c])


def ent(X, P):
    nu = np.sqrt(np.abs(np.linalg.eigvals(X @ P).real)).clip(.5)
    e = (nu - .5)[nu > .5 + 1e-14]
    return ((nu + .5) * np.log(nu + .5)).sum() - (e * np.log(e)).sum()


def kappa(D, w):
    """two layers w thick, D between them: shared nats = kappa x volume/D^3, one plain field, four directions"""
    at = np.r_[np.arange(w), np.arange(w) + w + D]
    d = np.abs(at[:, None] - at[None])
    rs, ix = np.unique(d, return_inverse=True)
    ix = ix.reshape(d.shape)
    us, h, k = np.r_[.02, .05, .1, .2, .4, .7, 1, 1.5, 2, 2.6, 3.3, 4.2, 5.2, 6.5], slice(0, w), slice(w, 2 * w)
    y = []
    for u in us:
        x, p = corr(u / D, rs)
        X, P = x[ix], p[ix]
        y.append(ent(X[h, h], P[h, h]) + ent(X[k, k], P[k, k]) - ent(X, P))
    g = np.linspace(.01, 9, 900)
    f = np.exp(np.interp(g, us, np.log(np.clip(y, 1e-15, None))))
    return (g * g * f).sum() * (g[1] - g[0]) / (2 * PI**2)


def a11(mut):
    half = kappa(8, 56)
    thin = {D: kappa(D, 1) for D in (10, 100, 600)}
    if mut:
        thin[600] = half
    part = thin[600] / 1.31e-3
    need = lambda i, k: (3 * 2 * N * LN2 * (5.5 * rh(i)) ** 3 / (k * 5) / (4 * PI)) ** (1 / 3)      # noqa: E731
    return abs(half / 1.31e-3 - 1) < .05 and .08 < part < .15, \
        "the bulk on either side of the gap: %.2e x volume/gap^3 (page 1.31e-3).  Two thin layers 10, " \
        "100, 600 of their own " \
        "thickness apart: %.2f, %.2f, %.2f of that.  So N pairs at the very most within %s m by the " \
        "page's count, %s m on " \
        "the planes " \
        "themselves" % (half, *[v / 1.31e-3 for v in thin.values()], two(lambda i: need(i, 1.31e-3), "%.1e"),
                                   two(lambda i: need(i, 1.31e-3 * part), "%.1e"))


def a12(mut):
    """who can be stronger, and who can be reached"""
    up = 0.3 if not mut else -0.3                                     # our two sides unlike: we sit on a slope
    strong = math.exp(2 * up * 1.0)
    half = LN2 / 2
    # planes as points across: in one direction the middle one is in the way, in two the way goes round
    line = np.linspace(-1, 1, 201)
    one = np.min(np.abs(line))
    phi = np.linspace(PI, 0, 201)
    round_ = np.min(np.hypot(np.cos(phi), np.sin(phi)))
    three = [3.71 * rh(i) / ELL[i] / 3 for i in (0, 1)]
    return strong > 1 and abs(half - .3466) < 1e-3 and one < 1e-9 and round_ > .99, \
        "'weaker, the deeper' and half at %.3f l hold if every plane pushes outward and our two sides " \
        "are alike; on a slope " \
        "of 0.3 the plane one l up has %.1f times our gravity.  'Two at the most' is for one direction " \
        "of depth: with two " \
        "the way goes round the plane between (nearest %.1f of the gap).  Two like planes run by one " \
        "clock because the bulk " \
        "between them isn't bent, and not because it is one bulk; of three the middle one is off by %.0e / %.0e" % (
            half, strong, round_, *three)


def a13(mut):
    earth, moon = 5.972e24, 3.844e8
    most = 4e-9 * earth / (4 * PI / 3 * moon**3)
    halo = .4 * GEV / C**2 * 1e6
    ball = [(3 * KG / (4 * PI * x)) ** (1 / 3) / 1e3 for x in (most, halo)]
    lump = 4e-9 * earth
    pull = [G * lump / x**2 for x in (1e3, 1e5, 1e7 if not mut else 1e3)]
    return 5 < ball[0] < 7 and 2.5e4 < ball[1] < 3.2e4 and pull[0] > 1 and pull[2] < 1e-6, \
        "%.0f km at the least, %.0f km if as thin as the dark matter.  A lump of %.0e kg pulls with " \
        "%.1f, %.0e, %.0e m/s2 at " \
        "1, 100, 10,000 km: near the ground it would be felt.  A quarter of our density is %.1f in 100 " \
        "of the dark matter" % (
            *ball, lump, *pull, 25 / 5.4)


SAID = (("the tube has no length dimension in our plane", "it can only be the bulk otherwise",
         "there is a different question here"),
        ("Its nucleons hold the rest.", "goes against the coin and the bridge", "It is counted twice.",
         "May the first corridor go to that one neighbour", "since both planes lie in one still bulk"))


def a14(mut):
    """M's words are in the record; the words that were wrong are gone from the seated pages"""
    import re

    def flat(*names):
        return re.sub(r"\s+", " ", " ".join((S / n).read_text(encoding="utf-8") for n in names))
    said, pages = flat("M-RULINGS-2026-10-03.md"), flat("ENERGY-785.md", "OPEN-SHARED-784.md", "OPEN-SHARED-784.tsv")
    lost = [w for w in SAID[0] if w + ("x" if mut else "") not in said]
    left = [w for w in SAID[1] if w in pages]
    rows = [x.split("\t") for x in (S / "ENERGY-785.tsv").read_text(encoding="utf-8").splitlines()[1:]]
    marks = [x[5] for x in rows]
    six = sum(x.startswith("falls by 789") for x in marks)
    return not lost and not left and len(rows) == 71 and six == 6, (
        "%d of %d of M's words found, %d wrong words left; the table has %d rows, %d of their notes fall by 789" % (
            len(SAID[0]) - len(lost), len(SAID[0]), len(left), len(rows), six))


CHECKS = [a1, a2, a3, a4, a5, a6, a7, a8, a9, a10, a11, a12, a13, a14]


def main(argv):
    t0, mut, bad = time.time(), "--mutants" in argv, 0
    for f in CHECKS:
        try:
            ok, say = f(mut)
        except (ValueError, ZeroDivisionError, TypeError) as err:
            ok, say = False, repr(err)
        bad += ok if mut else not ok
        name = f.__name__.upper()
        print("%-4s %s" % (name, "NOT CAUGHT" if ok else "caught") if mut else "%-4s %-4s %s" % (
            "ok" if ok else "FAIL", name, say), flush=True)
    print("%d of %d %s, %.0f s" % (len(CHECKS) - bad, len(CHECKS), "caught" if mut else "hold", time.time() - t0))
    return int(bad > 0)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
