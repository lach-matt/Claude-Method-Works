#!/usr/bin/env python3
"""allow_804.py -- may position n's light have another speed than ours, or only seem to (item 804).  Beside ALLOW-804.md
and ALLOW-804.tsv (the ten places of items 800 and 801).

  exact:    A2 (638's shape, eight dimensions), A3, A4 (flat, still bulk with weight or charge), A5 (still, even bulk;
            two depths), A8's zero wave, A9 (light's law of 676), A12, A13, A15 to A18
  computed: A7, A8 (own cells across the plane), A10 (light tied to a heavy field, small swings), A14 (the record's own
            drop, three_tables.py, imported)
  estimate: A4's and A5's sizes, A6 (flat planes past a round hole), A11 (a tangle of lines), A20
  READ:     l; 2.5e28 bits; the heavy field's 8.9 and 1,100 TeV (HEAVY-659); 0.30 of a neutrino's share left for light
            from the bulk (WAVE-753); -3e-15 to 7e-16 (GW170817, copy/carrier.py); gaps, lines, light: COMPARE-800.tsv
  assumed:  676's law; one bulk for all planes (212); own gravity is own strength (771); strong force and masses kept
Closed here, not used: how anything is read or sorted there; coupled sides; quiet states at a face.
Run: python3 allow_804.py [--selftest | --mutants | --write]
"""
import csv
import math
import os
import re
import sys
import time

sys.dont_write_bytecode = True
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np  # noqa: E402
import sympy as sp  # noqa: E402
from scipy.linalg import eigh_tridiagonal  # noqa: E402

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # docket68, the record
REC = HERE
COMP = os.path.join(HERE, "places800", "compare", "COMPARE-800.tsv")
C, HB, G, MU0 = 2.99792458e8, 1.054571817e-34, 6.6743e-11, 1.25663706e-6
ELL, BITS = (0.667e-9, 10.607e-6), 2.5e28                              # small and large l; a body's README
H0, LIGHTS, NEUTRINO = 2.18e-18, 5.4e-5, 0.2271                       # growth 1/s; light's share; a neutrino over light
NAMES = ["x(n)", "y(n)", "z(n)", "a(n)", "b(n)", "c(n)", "d(n)", "e(n)", "other side", "far place"]
MUT = None
_M = {}


def mu(k):
    return MUT == k


def near(a, b, t=1e-9):
    return abs(a - b) <= t * max(abs(a), abs(b), 1e-300)


def least(i):
    """the bulk's least length and the README's hole, from its bits: N ln2 = 2 pi^2 a^3/(4 l5^3)"""
    l5 = (HB * G * ELL[i] / C**3) ** (1 / 3)
    return l5, (2 * BITS * math.log(2) / math.pi**2) ** (1 / 3) * l5


def k5(i):
    """8 pi G5/c^2 with G5 = G l, metres per kilogram: times a density it is a slope per metre"""
    return 8 * math.pi * G * ELL[i] / C**2


def push(i):
    return 3 * C**4 / (4 * math.pi * G * ELL[i] ** 2)


def places():
    """light, lines borne, widest gap and hole's place, per place, out of the record's comparison"""
    if "places" not in _M:
        with open(COMP, encoding="utf-8") as f:
            t = {r[1]: r[2:] for r in csv.reader(f, delimiter="\t", quoting=csv.QUOTE_NONE)}

        def num(s, p, d):
            m = re.search(p, s)
            return float(m.group(1)) if m else d
        _M["places"] = [dict(light=num(t["differs"][i], r"light ([0-9]\.[0-9]+)", 1.0),
                             bear=num(t["lines"][i], r"bears ([0-9.]+) as many",
                                      1 / num(t["lines"][i], r"theirs ([0-9.]+) times", 1.0)),
                             mid=num(t["place"][i], r"([0-9]\.[0-9]+) from us", 0.5),
                             gap=num(t["place"][i], r"gap (?:up to )?([0-9]\.[0-9]+)", 2.0)) for i in range(10)]
    return _M["places"]


# ------------------------------------------------------------------------------------------------------ A1 M's words
WORDS = {93: "Light speed is relative to each dimension. We only need appear to move faster than the speed of light",
         138: "The difference is the relative laws of physics to that universe", 654: '"Yes"',
         227: "it varies from our universe by Planck length", 552: "Agreed and thank you",
         324: "everything that can exist with or without mass is subject to relativity",
         431: "1 - baez's list, unless we have legitimately defined additional universal constants",
         587: "the time it takes for a wave in the primordial field of gravity to pass through one planck length",
         627: "Yes, the register needs to carry the T5 clause",
         755: "the light cone only applies relatively to the README only and not the mouths or corridor",
         804: "whose speed of light is different than ours, or perhaps appears different than ours"}


def a1():
    with open(os.path.join(REC, "M-RULINGS-2026-10-03.md"), encoding="utf-8") as f:
        lines = f.read().split("\n")
    items, at = {}, None
    for s in lines:
        m = re.match(r"(\d+)\. ", s)
        at = int(m.group(1)) if m else at
        if at is not None:
            items[at] = items.get(at, "") + " " + s.strip()
    words = dict(WORDS)
    if mu("A1"):
        words[627] = "every universe has a light speed of its own"
    miss = [n for n, w in words.items() if w not in " ".join(items.get(n, "").split())]
    with open(os.path.join(REC, "..", "paper", "constants26", "PAPER.md"), encoding="utf-8") as f:
        d1 = [s for s in f if s.startswith("**D1 (")][0]
    return not miss and "couplings" in d1 and "speed" not in d1, (
        "eleven sayings stand in the rulings word for word (not found: %s); the list of 26 has light's strength in it, "
        "and no speed" % (miss or "none"))


# ------------------------------------------------------------------------------- A2 the adopted shape: one label speed
def a2():
    z, w1, w2, w3, l, a, s, v, u = sp.symbols("z w1 w2 w3 l a s v u", positive=True)
    om = 1 + z / l + (w1 + w2 + w3) / a
    clock = om if not mu("A2") else om**2
    # along x at speed u, on a plane that leans (dz = s dx) and moves (dz = v dt)
    null = -(1 / clock**2) + (u**2 + (s * u + v) ** 2) / om**2
    flat = [sp.simplify(x) for x in sp.solve(null.subs({s: 0, v: 0}), u)]
    lean = sp.simplify(sp.solve(null.subs(v, 0), u)[-1] - 1 / sp.sqrt(1 + s**2)) == 0
    move = sp.simplify(sp.solve(null.subs(s, 0), u)[-1] - sp.sqrt(1 - v**2)) == 0
    grow = [H0 * ELL[i] / C for i in (0, 1)]
    tilt = [2 * least(i)[1] / 8.8e26 for i in (0, 1)]                  # a gap's width over our whole sky
    ok = flat == [1] and lean and move
    return ok, ("638's shape: every plane that lies as ours does has light at 1 by the labels, at any depth and along "
                "any wall; one that leans by t at cos t, one that moves at v at sqrt(1 - v^2). Our own growth moves us "
                "at %.0e, %.0e of light: %.0e, %.0e slower. A neighbour that keeps within a gap over our sky leans "
                "%.0e, %.0e at most" % (*grow, *(g * g / 2 for g in grow), *tilt))


# ------------------------------------------------------------------ A3 a plane's cone is the bulk's, cut by the plane
def a3():
    rng, worst, out = np.random.default_rng(804), 0.0, 0
    for _ in range(300):
        q = rng.normal(size=(8, 8))
        g = q.T @ np.diag([-1.0] + [1.0] * 7) @ q                      # any bulk shape at a place
        e = rng.normal(size=(8, 4))                                    # any plane through it
        h = e.T @ g @ e
        if mu("A3"):
            h = h + 0.05 * np.outer(e[0], e[0])                        # a second shape for the plane alone
        ev, U = np.linalg.eigh(h)
        if ev[0] >= 0 or ev[1] <= 0:
            continue
        n = rng.normal(size=3)
        d = np.r_[1 / math.sqrt(-ev[0]), n / math.sqrt(float(n * n @ ev[1:]))]
        x = e @ (U @ d)                                                # light on the plane, seen in the bulk
        worst = max(worst, abs(x @ g @ x) / (np.abs(x) @ np.abs(g) @ np.abs(x)))
        out += 1
    return out > 40 and worst < 1e-12, (
        "light on %d random planes in random bulk shapes is light in the bulk, to %.0e" % (out, worst))


# -------------------------------------------------------------------------------- A4 weight or charge down in the bulk
def a4():
    r, l, m, q, e = sp.symbols("r l m q e", positive=True)
    f = r**2 / l**2 - m / r**2 + q**2 / r**4
    c2 = sp.expand(f * l**2 / r**2)                                    # light's label speed squared, 1 far up
    slope = sp.simplify(sp.diff(c2, r) - (4 * m * l**2 / r**5 - 6 * q**2 * l**2 / r**7)) == 0
    bare = sp.solve(sp.diff(c2, r), r)                                 # a bare plane with like sides: no slope
    # empty bulk beside a weight: no weight or push at hand, and yet a slope
    n, a = sp.sqrt(f.subs(q, 0)), r
    flux = sp.simplify(n * a**3 * n * sp.diff(sp.log(n / a), r))       # n a^3 d ln c/d(true depth)
    y = sp.series(sp.sqrt((1 - 4 * e) / (1 - e)), e, 0, 2).removeO()   # half gravity: r^2 half, r^-4 four times
    coef = -float(sp.diff(y, e)) if not mu("A4") else 0.5
    eps = [(ELL[i] * H0 / C) ** 2 * LIGHTS * NEUTRINO * 0.30 for i in (0, 1)]
    gap = [2 * eps[i] * 2 * least(i)[1] / ELL[i] for i in (0, 1)]      # slope 2 eps/l over a gap of 2 a
    _M["weight"] = [coef * x for x in eps]
    ok = slope and len(bare) == 1 and sp.simplify(bare[0] ** 2 - 3 * q**2 / (2 * m)) == 0 and flux == 2 * m
    return ok and near(coef, 1.5), (
        "c^2 by the labels is 1 - m l^2/r^4 + q^2 l^2/r^6: weight makes deeper light slower, a charge whose lines run "
        "down faster. In empty bulk the flow of the slope is 2 m, the same at every depth, and not nought. Bare planes "
        "with like sides: one depth only. Our sky leaves %.0e, %.0e at our place: half gravity 0.35 l down %.1e, %.1e "
        "slower, across a gap %.0e, %.0e" % (*eps, *_M["weight"], *gap))


# ----------------------------------------------------------------------------- A5 what makes unlike light: weight + push
def ricci(g, x):
    n, gi = len(x), g.inv()
    G_ = [[[sum(gi[i, s] * (sp.diff(g[s, j], x[k]) + sp.diff(g[s, k], x[j]) - sp.diff(g[j, k], x[s]))
                for s in range(n)) / 2 for k in range(n)] for j in range(n)] for i in range(n)]
    return lambda j, k: sum(sp.diff(G_[i][j][k], x[i]) - sp.diff(G_[i][j][i], x[k])
                            + sum(G_[i][i][s] * G_[s][j][k] - G_[i][k][s] * G_[s][j][i] for s in range(n))
                            for i in range(n))


def a5():
    t, x1, x2, y, w = X = sp.symbols("t x1 x2 y w")
    n, a, b, d = (sp.Function(s, positive=True)(y, w) for s in "nabd")
    g = sp.diag(-(n**2), a**2, a**2, b**2, d**2)
    R = ricci(g, X)
    left = R(0, 0) / g[0, 0] - R(1, 1) / g[1, 1]                       # = -k (rho + p), by Einstein's law
    vol, ln = n * a**2 * b * d, sp.log(n / a) if not mu("A5") else sp.log(n)
    box = (sp.diff(vol * sp.diff(ln, y) / b**2, y) + sp.diff(vol * sp.diff(ln, w) / d**2, w)) / vol
    ok = sp.simplify(left + box) == 0
    size = {s: [0.5 * k5(i) * q * 2 * least(i)[1] for i in (0, 1)]
            for s, q in (("sky", 2.7e-27), ("water", 1e3), ("neutron star", 5e17))}
    _M["matter"] = size
    return ok and size["water"][1] < 1e-43 and size["neutron star"][1] < 1e-28, (
        "(wave sum over the depths of ln c) = k (rho + p), exact: vacuum, bare planes and still fields give no unlike "
        "light. Matter does. Light two radii off runs faster by "
        + ", ".join("%s %.0e, %.0e" % (s, *v) for s, v in size.items()))


# ------------------------------------------------------------------------------------------- A6 the hole both run into
def a6():
    x, out = 10.0, []
    for q in places():
        ours, theirs = q["mid"] * q["gap"], (1 - q["mid"]) * q["gap"]
        if mu("A6"):
            theirs = ours + 1.0
        out.append(1 / (x * x + ours**2) - 1 / (x * x + theirs**2))    # 1 - a^2/r^2, theirs less ours
    r = sp.symbols("r", positive=True)
    f = 1 - 1 / r**2
    both = f.subs(r, 1) == 0 and near(float(f.subs(r, 10)), 0.99)
    _M["hole"] = out
    hand = [-(q["gap"] ** 2) * (2 * q["mid"] - 1) / x**4 for q in places()]
    ok = both and out[0] == 0 and all(near(u, v, 0.03) for u, v in zip(out, hand))
    return ok, ("by a far clock light toward the hole runs at 1 - a^2/r^2, nought at the face, 0.99 at ten radii, on "
                "both planes; theirs less ours there: " + ", ".join("%s %.0e" % (n, v) for n, v in zip(NAMES, out) if v))


# ------------------------------------------------------------------------------------ A7 one still clock, two paces
def a7():
    half = math.sqrt(0.5) if not mu("A7") else 0.5
    depth = 0.5 * math.log(2)                                          # in l, where gravity is half
    n = math.exp(-depth)                                               # clocks and rulers, one number at each depth
    metre = second = 1 / n                                             # theirs, in labels
    own, mixed = (1 / metre) / (1 / second), 1 / metre                 # by their own; their metres in our seconds
    gaps = {s: [q["gap"] * least(i)[1] / ELL[i] for i in (0, 1)] for s, q in zip(NAMES, places())}
    _M["gaps"] = gaps
    ok = near(half, mixed, 1e-9) and own == 1.0 and gaps["x(n)"][0] < 3e-8
    return ok, ("half our gravity, %.3f l down: %.3f of light's speed if their metres are counted by our seconds, %.0f "
                "by their own or by the labels. Beside us, 2 radii off, the two differ by %.1e, %.1e at most" % (
                    depth, half, own, *gaps["x(n)"]))


# -------------------------------------------------------------------------- A8 light held in a plane of real thickness
def wave(k, h, ratio, n=1600, top=7.0):
    """lowest wave in the depth: -(h na A')' + k^2 h (n/a) A = w^2 h (a/n) A.  Returns w/k and int h a/n, int h n/a"""
    y = (np.arange(n) + 0.5) * 2 * top / n - top
    d = 2 * top / n
    edge = np.arange(1, n) * d - top
    H, R, W = h(y), ratio(y), h(y) / ratio(y)
    na = h(edge) * ratio(edge) / d**2
    main = k * k * H * R
    main[:-1] += na
    main[1:] += na
    s = np.sqrt(W)
    w = eigh_tridiagonal(main / W, -na / (s[1:] * s[:-1]), select="i", select_range=(0, 0), eigvals_only=True)[0]
    return math.sqrt(w) / k, float(W.sum() * d), float((H * R).sum() * d)


def a8():
    thin, thick = (lambda y: np.cosh(y) ** -2.0), (lambda y: np.cosh(y / 3.2) ** -2.0)               # 675's fading
    even = (lambda y: np.ones_like(y))
    tilt = (lambda y: 1 + 0.2 * np.tanh(y) ** 2) if not mu("A8") else (lambda y: 1.4 + 0 * y)
    still = [wave(k, f, even)[0] for k in (0.3, 3.0, 30.0) for f in (thin, thick)]
    slow, e, b = wave(0.01, thin, tilt)
    fast = [wave(k, thin, tilt)[0] for k in (1.0, 10.0, 60.0)]
    mean = math.sqrt(b / e)
    strength = 2.0 / (2.0 * 3.2)                                       # one over the held weight, int sech^2(y/t) = 2 t
    ok = max(abs(x - 1) for x in still) < 1e-6 and near(slow, mean, 1e-4) and 1 < min(fast) and max(fast) < mean < 1.2
    ok &= fast[2] < fast[1] < fast[0]
    return ok, ("clocks and rulers alike through the thickness: %.7f of the bulk's at every colour, thin or 3.2 times "
                "as thick, though the strength falls to %.2f. Not alike (1 in the middle, 1.2 outside): %.4f for long "
                "waves, the mean sqrt(<n/a>/<a/n>) = %.4f, and %.4f, %.4f, %.4f for shorter ones; never above 1.2" % (
                    max(still), strength, slow, mean, *fast))


# -------------------------------------------------------------------------------------- A9 strong lines, the plane's law
def a9():
    e, b, B = sp.symbols("e b B", positive=True)
    law = (lambda F: -sp.sqrt(1 + 2 * F)) if not mu("A9") else (lambda F: -(1 + F))
    out = []
    for F in ((-(e**2) + (B + b) ** 2) / 2, (-(e**2) + B**2 + b**2) / 2):     # its magnetic side along, across
        L = law(F)
        ee = sp.diff(L, e, 2).subs({e: 0, b: 0})
        bb = sp.diff(L, b, 2).subs({e: 0, b: 0})
        out.append(sp.simplify(-bb / ee))
    ok = sp.simplify(out[0] - 1 / (1 + B**2)) == 0 and out[1] == 1
    top = [math.sqrt(MU0 * push(i)) for i in (0, 1)]
    tiny = [(1e11 / t) ** 2 / 2 for t in top]
    spot = [math.sqrt((1 + 0.6**2) / (1 + (0.6 / q["bear"]) ** 2)) for q in places()]
    _M["spot"] = spot
    ok &= near(top[1] * ELL[1], 6.026e18, 1e-3) and near(tiny[1], 1.5e-26, 0.05) and 0.75 < spot[7] < 0.82
    return ok, ("across lines of strength b the swing whose magnetic side lies along them runs at 1/sqrt(1 + b^2), the "
                "other at 1: %.2f to %.2f at b = 1 to 1.4, where lines snap. A magnetar slows it by %.0e, %.0e. In the "
                "same lines (0.6 on our plane) theirs over ours: %s" % (
                    2**-0.5, 2.96**-0.5, *tiny, ", ".join("%s %.2f" % v for v in zip(NAMES, spot) if v[1] < 0.999)))


# ------------------------------------------------------------------------------------- A10 the front of slowed light
def a10():
    b2, out = 1.0, []                                                  # b^2 = (g B/M)^2, heavy mass 1
    for k in (1e-3, 1.0, 30.0, 3000.0):
        # light and heavy field, tied by one slope only: w^2 = the least eigenvalue of [[k^2, bk], [bk, k^2 + 1 + b^2]]
        M = np.array([[k * k, math.sqrt(b2) * k], [math.sqrt(b2) * k, k * k + 1 + b2]])
        if mu("A10"):
            M[0, 0] *= 0.9
        low = 2 * np.linalg.det(M / k) / (np.trace(M / k) + math.sqrt(np.trace(M / k) ** 2 - 4 * np.linalg.det(M / k)))
        out.append(math.sqrt(low / k))
    ok = near(out[0], 1 / math.sqrt(1 + b2), 1e-4) and near(out[-1], 1, 1e-3) and out == sorted(out)
    return ok, ("light tied to the heavy field: long waves %.3f, at 1, 30 and 3000 heavy masses %.3f, %.4f, %.6f. The "
                "front, the shortest waves, keeps the bulk's cone" % tuple(out))


# ------------------------------------------------------------------------------ A11 a whole universe slowed by magnetism
def a11():
    t = (np.arange(20000) + 0.5) / 20000                               # cos of the angle, evenly over all directions
    b = 1e-3
    lag = 0.5 * float((1 - 1 / np.sqrt(1 + b * b * (1 - t * t))).mean())           # half the swings
    share = lag / b**2 if not mu("A11") else 0.5
    rho = [3e-15 * push(i) / C**2 for i in (0, 1)]
    fall = [math.sqrt(3 / (8 * math.pi * G * r)) for r in rho]
    sky = [8.5e-10 / 3 / push(i) for i in (0, 1)]
    return near(share, 1 / 6, 1e-3) and fall[1] < 1e-6 and sky[1] < 1e-62, (
        "a tangle of lines slows light by b^2/6 and weighs b^2/2 of the push. One part in 1e15: %.0e, %.0e kg/m^3, and "
        "that sky runs off or falls in within %.0e, %.0e s. A sky as light as ours bears %.0e, %.0e" % (
            *rho, *fall, *sky))


# ------------------------------------------------------------------------------------------- A12 how many free numbers
def a12():
    h2 = sp.Rational(1, 2)                                             # powers of metre, second, kilogram
    dims = {"c": (1, -1, 0), "h": (2, -1, 1), "G": (3, -2, -1), "e": (3 * h2, -1, h2), "g": (3 * h2, -1, h2),
            "lP": (1, 0, 0), "tP": (0, 1, 0)}
    D = sp.Matrix(list(dims.values())).T
    ties = sp.Matrix([[1, 1, 0, -1, -1, 0, 0], [3, -1, -1, 0, 0, 2, 0], [1, 0, 0, 0, 0, -1, 1]])     # 2eg = hc; lP; tP
    if mu("A12"):
        ties = ties[1:, :]
    free = len(dims) - D.rank() - ties.rank()
    clean = sp.simplify(D * ties.T).is_zero_matrix
    e = math.sqrt(HB * C / 137.035999)
    g, lp = HB * C / 2 / e, math.sqrt(HB * G / C**3)
    back = (2 * G * e * g / lp**2) ** 0.25
    return free == 1 and clean and near(back, C, 1e-12), (
        "seven quantities, three units, three ties: %d free pure number, light's strength e^2/(h c). c^4 = 2 G e g/"
        "l_P^2 gives %.8e m/s back" % (free, back))


# ----------------------------------------------------------------------------------- A13 the readings of 803, ten places
def reading(G_, eg, c=1.0):
    """Planck constant, Planck length, Planck time over ours, by l_P^2 = 2 G e g/c^4"""
    lp = math.sqrt(G_ * eg) / c**2
    return eg / c, lp, lp / c


def a13():
    c_half = 0.5 if not mu("A13") else 0.25
    r = {"a, h half": reading(1, 0.5), "a, c half": reading(1, 0.5, c_half), "a, step two": reading(1, 1),
         "d alone": reading(0.5, 1), "all others": reading(1, 1)}
    want = {"a, h half": (0.5, 0.7071, 0.7071), "a, c half": (1, 2.8284, 5.6569), "a, step two": (1, 1, 1),
            "d alone": (1, 0.7071, 0.7071), "all others": (1, 1, 1)}
    ok = all(near(x, y, 1e-4) for k in r for x, y in zip(r[k], want[k]))
    # the turn of a wave once round one shared line: charge x flux/(2 pi h).  No light speed in it
    turn = {"h half": 0.5 / 0.5, "c half": 0.5 / 1.0, "step two": 0.5 * 2 / 1.0}
    pole = 0.5 * c_half / (1.0 * c_half)                               # Gaussian: g = c x flux: 2eg/(hc) a half still
    l5 = {"h half": 0.5 ** (1 / 3), "c half": (1 / 0.125) ** (1 / 3)}
    ok &= turn == {"h half": 1.0, "c half": 0.5, "step two": 1.0} and pole == 0.5 and near(l5["c half"], 2)
    return ok, ("(h, l_P, t_P over ours) " + "; ".join("%s %.3g %.3f %.3f" % (k, *v) for k, v in r.items())
                + ". One shared line turns their wave by " + ", ".join("%s %.1f" % v for v in turn.items())
                + "; d(n) with our Planck length and our h: light %.3f; the bulk's least length at a(n): %.2f or %.2f"
                % (0.5 ** (1 / 3), l5["h half"], l5["c half"]))


# ------------------------------------------------------------------------------ A14 a(n)'s two halves are one universe
def a14():
    def pure(hb, c, e_el=0.5):
        hc, bohr, lp = hb * c, hb**2 / e_el**2, math.sqrt(hb / c**3)
        return 1 / hc, e_el / hc, e_el**2 / hc, 1 / hc, lp / bohr
    one, two = pure(0.5, 1.0), pure(1.0, 0.5 if not mu("A14") else 0.7)
    sys.path.insert(0, os.path.join(REC, "lemmas"))
    import three_tables as tt
    d = tt.Drop(tt.table()[0])
    last = {q: max(z for z in range(3, 121) if d.lasts(z, q, lead=False)) for q in (1.0, one[0])}
    bar = d.split(82, 126)
    firm = max(z for z in range(3, 121) if any(d.split(z, n, one[0]) <= bar for n in d.steady(z, one[0])))
    ok = all(near(a, b, 1e-12) for a, b in zip(one, two)) and one[:3] == (2, 1, 0.5) and last[1.0] == 90
    return ok and last[2.0] < 30, (
        "h half and c half give the same pure numbers: nucleus on nucleus %.0f, nucleus on electron %.0f, electron on "
        "electron %.1f, gravity %.0f times ours. With nuclei that push twice as hard the last element that keeps is %d "
        "(splitting alone: %d), with ours %d" % (*one[:4], last[2.0], firm, last[1.0]))


# ------------------------------------------------------------------------------- A15 light's speed by atoms: 1/strength
def a15():
    h, m, e, c = sp.symbols("h m e c", positive=True)
    width, beat = h**2 / (m * e**2), h**3 / (m * e**4)
    if mu("A15"):
        beat = h**3 / (m * e**2)
    ok = sp.simplify(c / (width / beat) - h * c / e**2) == 0           # one over light's strength
    r = {n: 1 / q["light"] for n, q in zip(NAMES, places())}
    r["a(n)"], half = 1 / 0.25, 1 / 0.5                                # by electron on electron, A14
    _M["atoms"] = r
    ok &= near(r["e(n)"], 3.226, 1e-3) and near(r["b(n)"], 5, 1e-9) and r["d(n)"] == 1
    return ok, "atoms' widths per atom's beat: " + ", ".join("%s %.0f" % (n, 137.036 * v) for n, v in r.items()) + (
        "; a(n) by either half %.0f" % (137.036 * half))


# ------------------------------------------------------------------------- A16 if their push itself went by an own cone
def a16():
    k, rho, s, e = sp.symbols("k rho s e", real=True)                  # s = (own light over the bulk's)^2, p = -s rho
    p = -s * rho
    T = -rho + 3 * p
    space, clock = -k * (p - T / 3) / 2, -k * (-rho - T / 3) / 2       # Israel, like sides: a'/a and n'/n
    ratio = sp.simplify(clock / space)                                 # r f'/(2 f); f = r^2 - e/r^2 at r = 1, l = 1
    sol = sp.solve(sp.Eq(ratio, (1 + e) / (1 - e)), e)[0]
    half, bit, fast = (float(sol.subs(s, v)) for v in (sp.Rational(1, 4), sp.Rational(81, 100), sp.Rational(121, 100)))
    ok = sp.simplify(sol - 3 * (s - 1) / (3 * s - 1)) == 0 and sol.subs(s, 1) == 0
    ok &= (half > 1 if not mu("A16") else half < 1) and bit < 0 < fast < 1
    return ok, ("weight down the bulk that lets such a plane stand still, over the greatest: 3(s - 1)/(3 s - 1). Light "
                "at 0.9: %.2f, below nought; at half: %.0f, no still plane; at 1.1: +%.2f, a black hole down there" % (
                    bit, half, fast))


# ---------------------------------------------------------------------------------- A17 two cones have one rest frame
def a17():
    v, s = sp.symbols("v s", positive=True)
    g = 1 / sp.sqrt(1 - v**2)
    L = sp.Matrix([[g, -g * v], [-g * v, g]])                          # a walker's change that keeps the bulk's cone
    new = (L.T * sp.diag(-s if not mu("A17") else -1, 1) * L).applyfunc(sp.simplify)
    val = {s: sp.Rational(1, 4), v: sp.Rational(3, 10)}
    both = sorted(abs(x) for x in np.roots([float(sp.S(x).subs(val)) for x in (new[1, 1], 2 * new[0, 1], new[0, 0])]))
    ok = sp.simplify(new[0, 1].subs(s, 1)) == 0 and near(both[0], (0.5 - 0.3) / (1 - 0.15)) and both[1] - both[0] > 0.1
    return ok, ("light at half the bulk's speed runs at %.2f one way and %.2f the other for one who walks at 0.3: with "
                "two cones a state of rest can be measured there" % (both[1], both[0]))


# -------------------------------------------------------------------------- A18 what an own speed would do, by powers
def a18():
    c, e, h, G_, m, E, w = sp.symbols("c e h G m E w", positive=True)
    law = {"rest energy m c^2": (m * c**2, 2), "a hole of E, if their gravity went by it": (2 * G_ * E / c**4, -4),
           "Planck length": (sp.sqrt(h * G_ / c**3), -1.5), "Planck time": (sp.sqrt(h * G_ / c**5), -2.5),
           "Planck mass": (sp.sqrt(h * c / G_), 0.5), "Planck energy": (sp.sqrt(h * c**5 / G_), 2.5),
           "light's strength": (e**2 / (h * c), -1), "atom's beat": (h**3 / (m * e**4), 0),
           "heaviest dead star": ((h * c / G_) ** sp.Rational(3, 2) / m**2, 1.5),
           "wavelength": ((c if not mu("A18") else c**2) / w, 1), "a quantum's push": (h * w / c, -1)}
    got = {k: float(sp.simplify(c * sp.diff(sp.log(v[0]), c))) for k, v in law.items()}
    home = ((1 - 0.5) / (1 + 0.5)) ** 2
    ok = all(near(got[k], law[k][1]) for k in law) and near(home, 1 / 9)
    dead = (1 / 0.5) ** 1.5 * 1.4                                      # d(n): the record has 4 Suns
    deep = 2**0.5                                                      # E as read 0.35 l down
    say = "; 0.35 l down: hole of E %.2f as wide, holds %.2f as many bits; at light 0.31 colours %.1f times as blue" % (
        deep**0.5, deep**1.5, 0.31**-2)
    return ok and near(dead, 4.0, 0.02), "at half: " + ", ".join("%s %.3g" % (k, 0.5**v) for k, v in got.items()) + (
        "; a sharp step sends %.0f in 100 home" % (100 * home) + say)


# ------------------------------------------------------------------------ A20 what the 2017 signal says of a neighbour
def a20():
    late, early = 2 * 3e-15, 2 * 7e-16                                 # gravity's speed squared, under and over light's
    share = {0.5: late / (1 - 0.25), 2.0: early / (4 - 1)}             # the long wave runs at the mean of the squares
    slab = [2 * least(i)[1] / ELL[i] for i in (0, 1)]                  # what of our wave lies in a gap of 2 radii
    room = [late / s for s in slab]
    if mu("A20"):
        room = [late for _ in slab]
    ok = near(share[0.5], 8e-15, 1e-6) and near(share[2.0], 4.67e-16, 0.01) and 1e-7 < room[0] < 1e-6 < room[1] < 1e-3
    return ok, ("a neighbour with light at half ours may hold %.0e of the wave we share, at twice %.0e. A plane holds "
                "none by itself (654), so for a cone of its plane alone the signal says nothing; a gap's width of bulk "
                "(%.0e, %.0e of the wave) may differ by %.0e, %.0e in c^2" % (share[0.5], share[2.0], *slab, *room))


# --------------------------------------------------------------------------------------------- A19 the ten places' table
HEAD = ["place", "seems: their metres by our seconds (small, large l)", "seems: by atoms, widths per beat over ours",
        "real, by the labels: how far from ours", "real, 10 radii from the hole: theirs less ours",
        "real, the slowed swing in the same lines: theirs over ours", "a cone of their own as built, light over gravity",
        "light's speed by 803 and 587", "Planck length", "Planck time", "pure numbers that change",
        "would they notice", "would we notice", "label"]


def table():
    for f in (a4, a5, a6, a7, a9, a15):
        f()
    change = ["none", "light's strength 0.31", "weak force off, neutrons twice",
              "electron's charge half of the nucleus's",
              "light's strength 0.20", "none (a sign)", "gravity's strength 0.5", "light's strength 0.31",
              "none (the leaks' swing)", "none"]
    rows = []
    for i, n in enumerate(NAMES):
        q = places()[i]
        seems = "1, to %.0e, %.0e" % tuple(_M["gaps"][n])
        real = "0 bare; %.0e, %.0e beside water" % tuple(x * q["gap"] / 2 for x in _M["matter"]["water"])
        hole = "%.0e" % _M["hole"][i] if _M["hole"][i] else "0"
        spot, atoms, cn, lp, tp = "%.2f" % _M["spot"][i], "%.3g" % _M["atoms"][n], "1", "1", "1"
        they, we = "no", "no"
        if n == "a(n)":
            cn, lp, tp = "h half 1; c half 0.5 (its line stays half); step two 1", "0.707; 2.83; 1", "0.707; 5.66; 1"
            atoms, they = "4 by step two; 2 by either half", "548 or 274 widths a beat, not 137"
        elif n == "d(n)":
            seems = "alone: no meaning; 0.35 l down: 0.707; beside us: 1"
            real = "0.35 l down: slower by %.0e, %.0e at most" % tuple(_M["weight"])
            hole = "can't lie beside us"
            cn, lp = "1; 0.794 if h and Planck length were ours", "0.707 alone or deep; 1; 1 beside us"
            tp = "0.707; 1.26; 1"
            they, we = "our light 1.41 as blue, no more", "their light 0.71 as blue, no more"
        elif n in ("y(n)", "e(n)", "b(n)"):
            they, we = "%.0f widths a beat, not 137" % (137.036 * _M["atoms"][n]), "only in the lines at the spot"
        elif n == "z(n)":
            they = we = "only in the lines at the spot"
        elif n == "other side":
            seems, real, they, we = "1", "0", "nobody there", "it is our own plane"
        elif n == "far place":
            seems, real, hole = "1; far off as the sky grows", "0, our own light", "0 (two holes, alike)"
        rows.append([n, seems, atoms, real, hole, spot, "1", cn, lp, tp, change[i], they, we, "exact; sizes estimate"])
    return [HEAD] + rows


def text():
    return "\n".join("\t".join(r) for r in table()) + "\n"


def a19():
    t = text()
    if mu("A19"):
        t = t.replace("0.707", "0.500")
    p = os.path.join(HERE, "ALLOW-804.tsv")
    have = ""
    if os.path.exists(p):
        with open(p, encoding="utf-8") as f:
            have = f.read()
    rows = [r.split("\t") for r in t.splitlines()]
    return have == t and len(rows) == 11 and all(len(r) == len(HEAD) for r in rows), (
        "the table on disk is what the sums give: ten places, %d columns" % len(HEAD))


ALL = {"A%d" % i: globals()["a%d" % i] for i in range(1, 21)}


def main():
    global MUT
    arg, t0 = sys.argv[1] if len(sys.argv) > 1 else "", time.time()
    if arg == "--write":
        with open(os.path.join(HERE, "ALLOW-804.tsv"), "w", encoding="utf-8") as f:
            f.write(text())
        print("written")
        return 0
    if arg == "--mutants":
        caught = 0
        for k, f in ALL.items():
            _M.clear()
            MUT = k
            ok = f()[0]
            MUT = None
            caught += not ok
            print("%s %s" % (k, "caught" if not ok else "NOT CAUGHT"))
        print("mutants caught %d of %d, %.0f s" % (caught, len(ALL), time.time() - t0))
        return caught != len(ALL)
    good = 0
    for k, f in ALL.items():
        ok, say = f()
        good += bool(ok)
        print("%s %s  %s" % ("ok  " if ok else "FAIL", k, say))
    print("%d of %d checks, %.0f s" % (good, len(ALL), time.time() - t0))
    return good != len(ALL)


if __name__ == "__main__":
    sys.exit(main())
