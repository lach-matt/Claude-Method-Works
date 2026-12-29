#!/usr/bin/env python3
"""next36_947.py -- item 947 (with 948): what do gravity's 36 say of what may lie next to our universe?  Own code.
  n01 mirrors: which of the 36 a neighbour at rest can turn on        n02 a leaning or moving sheet's push, part by part
  n03 80 places, 7 kinds, new amounts 5 11 18 26 (rank of so(2,7))    n04 running along with our sky: 4 a sheet; 26
  -> 7 = 4 + 3
  n05 one constant: a new room sees 1 to 3 of our 4 directions, 64/80 n06 a new room leaves our place as it was;
  weaker; one top
  n07 which way an even throw lies                                    n08 gravity's pull close by, with a neighbour
  down the depth
  n09 a crowd: far off only the last bends count                      n10 a pair with a level strip can't be told
  from one plane
  n11 weights by R                                                    n12 the Sun's test, the Moon's, for a plane
  that nothing holds
  n13 lean of a gentle neighbour                                      n14 the closure: E on the table, on us, on us
  with marks, controls
  n15 does the bulk's own law grant what the closure asks?            n16 clock with boost is the step (exact)
  n17 the eight as marks                                              n18 the table's gaps by light's strength
  n19 what a demanded cell has been worth                             n20 near us across the depth: as strong as we
  n21 how much a next sheet must lean; a whole second crossing along a wall, with one constant
python3 next36_947.py [--selftest | --mutants | --words | --numbers | --lean]"""
import importlib.util, itertools, json, math, os, random, sys, time
from fractions import Fraction as Fr
import numpy as np
from scipy.special import hankel1, jv, yv

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
PAGE = os.path.join(HERE, "..", "NEXT36-947.md")
MUT, N, _OP = set(), {}, {}
ELL = (6.67e-10, 1.0607e-5)            # an example; the largest l (68 in 100), record
REACH = ((9e-27, 3e-26), (2e-25, 8e-25))   # a wall's reach at each, BULKMAP-815
KINDS, ALLOWED = 7.45, 0.107           # CHECK-NEAR-938, 2
D8 = ("time", "x", "y", "z", "depth", "wall1", "wall2", "wall3")
HID = (4, 5, 6, 7)


def m(name):
    return name in MUT


def put(k, v):
    N[k] = v
    return v


# ---------------------------------------------------------------- the 36 parts and their mirrors
def may_be_on(broken):
    """parts (i <= j) not forced to nought: a part with two different feet needs BOTH feet's mirrors broken."""
    out = set()
    for i in range(8):
        for j in range(i, 8):
            free = (i in broken or j in broken) if m("one_mirror") else (i in broken and j in broken)
            if i == j or free:
                out.add((i, j))
    return out


def n01():
    base = may_be_on(set())
    one = [may_be_on({k}) - base for k in HID]
    slant = [len(may_be_on(set(HID[:n])) - base) for n in range(5)]
    move = {tuple(sorted((i, j))) for (i, j) in may_be_on({0, 4}) - base}
    put("size_parts", len(base)); put("nought", 36 - len(base)); put("slant", slant)
    passages = [p for p in may_be_on(set(HID)) - base if p[0] < 4]
    return len(base) == 8 and all(not o for o in one) and slant == [0, 0, 1, 3, 6] and move == {(0, 4)} and not passages


def push_of(n):
    """what a sheet with unit normal n (signs - + + + + + + +) pushes: ruler less n n, down with both feet; in its
    own push."""
    eta = [-1] + [1] * 7
    low = [e * v for e, v in zip(eta, n)]
    assert sum(a * b for a, b in zip(low, n)) == 1
    s = 1 if m("no_normal") else -1
    return {(i, j): (eta[i] if i == j else 0) + s * low[i] * low[j] for i in range(8) for j in range(i, 8)}


def n02():
    def crossed(n):
        return {k: v for k, v in push_of(n).items() if k[0] != k[1] and v != 0}
    flat = push_of([0, 0, 0, 0, 1, 0, 0, 0])
    seven = [k[0] for k, v in flat.items() if k[0] == k[1] and v != 0]
    lean = crossed([0, 0, 0, 0, Fr(4, 5), Fr(3, 5), 0, 0])
    three = crossed([0, 0, 0, 0, Fr(2, 3), Fr(2, 3), Fr(1, 3), 0])
    four = crossed([0, 0, 0, 0, Fr(1, 2), Fr(1, 2), Fr(1, 2), Fr(1, 2)])
    moving = crossed([Fr(3, 4), 0, 0, 0, Fr(5, 4), 0, 0, 0])
    oursky = crossed([0, Fr(3, 5), 0, 0, Fr(4, 5), 0, 0, 0])
    put("lean_half", max(abs(math.sin(t) * math.cos(t)) for t in np.linspace(0, math.pi / 2, 181)))
    return (len(seven) == 7 and 4 not in seven and list(lean) == [(4, 5)] and abs(lean[(4, 5)]) == Fr(12, 25)
            and len(three) == 3 and len(four) == 6 and list(moving) == [(0, 4)] and list(oursky) == [(1, 4)]
            and abs(N["lean_half"] - 0.5) < 1e-9)


# ---------------------------------------------------------------- counting amounts by the empty bulk's moves, so(2,7)
G9 = np.diag([-1, -1, 1, 1, 1, 1, 1, 1, 1]).astype(float)   # X^-1, X^0, x1 x2 x3, w1 w2 w3, X^d


def gen(a, b):
    """the move that turns a into b: M = a b^T G - b a^T G, a and b given as 9-vectors."""
    return np.outer(a, b @ G9) - np.outer(b, a @ G9)


E9 = np.eye(9)
SO = [gen(E9[i], E9[j]) for i in range(9) for j in range(i + 1, 9)]


def rank(mat):
    return int(np.linalg.matrix_rank(np.array(mat, dtype=float), tol=1e-7))


def amounts(n, seed=3):
    r = np.random.default_rng(seed)
    arrows = r.integers(-9, 10, size=(n, 9)).astype(float)
    return 9 * n - rank([(g @ arrows.T).T.ravel() for g in SO])


def n03():
    by = {}
    for p in itertools.product((-1, 0, 1), repeat=4):
        if any(p):
            by.setdefault(sum(map(abs, p)), []).append((abs(p[0]), sum(map(abs, p[1:]))))
    places = [len(by[k]) for k in (1, 2, 3, 4)]
    kinds = [len(set(by[k])) for k in (1, 2, 3, 4)]
    tot = [amounts(n) for n in range(4, 9)]
    new = [t - tot[0] for t in tot[1:]]
    if m("new_amounts"):
        new[0] += 1
    put("places", places); put("kinds", kinds); put("new", new); put("tot", tot)
    return places == [8, 24, 32, 16] and kinds == [2, 2, 2, 1] and tot == [10, 15, 21, 28, 36] and new == [5, 11, 18, 26]


def our_ten():
    nul = E9[0] + E9[8]
    return [gen(nul, E9[i]) for i in (1, 2, 3, 4)] + [gen(E9[i], E9[j]) for i in range(1, 5) for j in range(i + 1, 5)]


def n04():
    ten = our_ten()
    T = np.array([t.ravel() for t in ten])
    proj = np.eye(81) - np.linalg.pinv(T) @ T            # takes the ten's span away
    rows = [np.concatenate([proj @ (x @ y - y @ x).ravel() for y in ten]) for x in SO]
    keep = 36 - rank(rows)
    along = keep - (9 if m("nine_ten") else 10)
    # the seven: 3 shifts along the walls, 1 stretch, 3 turns; which move our place (w = 0, height 1: X = e_-1)?
    nul = E9[0] + E9[8]
    seven = [gen(nul, E9[i]) for i in (5, 6, 7)] + [gen(E9[0], E9[8])] + [gen(E9[i], E9[j]) for i, j in ((5, 6), (5,
        7), (6, 7))]
    inside = rank([np.concatenate([proj @ (x @ y - y @ x).ravel() for y in ten]) for x in seven]) == 0
    here = E9[0]
    steps = rank([x @ here for x in seven])
    # amounts of n sheets that all run along: 4 numbers each (3 for its way, 1 for where), less the seven
    r = np.random.default_rng(5)

    def alongside(n):
        k, c = r.normal(size=(n, 4)), r.normal(size=n)       # normal (a, b1 b2 b3) not yet of length one, offset c
        L = np.linalg.norm(k, axis=1)[:, None]; k, c = k / L, c / L[:, 0]
        mv = []
        for s in range(3):
            e = np.zeros(4); e[s + 1] = 1; mv.append(np.concatenate([np.zeros(4 * n), k @ e]))
        mv.append(np.concatenate([np.zeros(4 * n), c]))
        for i, j in ((1, 2), (1, 3), (2, 3)):
            t = np.zeros((4, 4)); t[i, j], t[j, i] = 1, -1; mv.append(np.concatenate([(k @ t).ravel(), np.zeros(n)]))
        return 4 * n - rank(mv)
    run = [alongside(n) for n in range(4, 9)]
    put("along", along); put("steps", steps); put("turns", along - steps); put("cross", 26 - along); put("run", run)
    return keep == 17 and inside and along == 7 and steps == 4 and [b - run[0] for b in run[1:]] == [4, 8, 12,
        16] and run[0] == 9


# ---------------------------------------------------------------- one constant for the whole bulk: rooms are slopes
# on a ball
def box(eps=0.02):
    c = np.array([eps, 1.0, 1.0, 1.0]); return c / np.linalg.norm(c)


def pattern(g, c):
    return tuple(0 if abs(x) <= y else int(math.copysign(1, x)) for x, y in zip(g, c))


def n05():
    r = np.random.default_rng(7); seen = set()
    for c in (np.array([0.5, 0.5, 0.5, 0.5]), np.array([0.3, 0.5, 0.5, math.sqrt(1 - 0.59)]), np.array([0.2, 0.7, 0.4,
        math.sqrt(1 - 0.69)])):
        g = r.normal(size=(60000, 4)); g /= np.linalg.norm(g, axis=1)[:, None]
        if m("off_ball"):
            g *= 1.3
        seen |= {tuple(p) for p in np.where(np.abs(g) > c, np.sign(g), 0).astype(int).tolist()}
    # for the real, very flat box each of the six kinds, exactly, by fractions of squares (sum kept)
    c2 = [Fr(1, 10 ** 6), Fr(1), Fr(1), Fr(1)]; tot = sum(c2); six = set()
    trial = {(1, 0): [tot, 0, 0, 0], (0, 1): [0, tot - Fr(3, 2), Fr(3, 4), Fr(3, 4)], (1, 1): [Fr(1), tot - 1, 0, 0],
             (0, 2): [0, Fr(3, 2), Fr(3, 2), tot - 3], (1, 2): [Fr(1, 2), Fr(5, 4), Fr(5, 4), tot - 3], (0, 3): [0,
                 tot / 3, tot / 3, tot / 3]}
    for (d, w), g2 in trial.items():
        ok = sum(g2) == tot and min(g2) >= 0 and (int(g2[0] > c2[0]), sum(x > y for x, y in zip(g2[1:],
            c2[1:]))) == (d, w)
        six |= {(d, w)} if ok else set()
    full = sum(1 for p in seen if all(p)); put("patterns", len(seen)); put("six", len(six))
    return len(seen) == 64 and full == 0 and (0, 0, 0, 0) not in seen and len(six) == 6


def n06():
    r = np.random.default_rng(11); good = True; far = 0.0
    c = np.array([0.2, 0.6, 0.55, math.sqrt(1 - 0.04 - 0.36 - 0.3025)])
    old = [np.array(s) * c for s in itertools.product((1, -1), repeat=4)]
    for _ in range(400):
        g = r.normal(size=4); g /= np.linalg.norm(g); dl = r.uniform(0.05, 3)
        if m("strong_side"):
            g *= 0.4
        p = pattern(g, c); f = lambda y: max([1 + s @ y for s in old] + [1 - dl + g @ y])
        good &= any(p) and not all(p)
        good &= abs(f(np.zeros(4)) - 1) < 1e-12 and all(abs(f(1e-3 * v) - max(1 + s @ (1e-3 * v) for s in old)) <
            1e-12 for v in np.eye(4))
        for i, s in enumerate(p):
            if s:
                t = dl / (abs(g[i]) - c[i]); y = np.zeros(4); y[i] = s * t
                meet = sum(abs(1 + o @ y - f(y)) < 1e-9 for o in old) + (abs(1 - dl + g @ y - f(y)) < 1e-9)
                good &= meet == 9 and f(y) > 1; far = max(far, 1 / f(y) ** 2)
        # nought (a top) lies in our own box, never in what a new room adds: the box holds a ball round nought
        good &= bool(min(c) > 0)
    put("strongest", far)
    return bool(good) and 0.9 < far < 1


def n07():
    x = 1 / math.sqrt(3)
    one = 1 - 2 / math.pi * (x * math.sqrt(1 - x * x) + math.asin(x))      # one wall's part over its edge, exact
    # two walls at once: over the part of the ball of four; sum over u = g1, v = g2, u^2 + v^2 < 1, density 1/pi
    n = 2000; h = (1 - x) / n; u = x + (np.arange(n) + .5) * h
    U, V = np.meshgrid(u, u); two = float(((U ** 2 + V ** 2) < 1).sum() * h * h * 4 / math.pi)
    if m("three_walls"):
        two *= 2
    p2, p1 = 3 * two, 3 * one - 6 * two; p0 = 1 - p1 - p2
    r = np.random.default_rng(2); g = r.normal(size=(400000, 4)); g /= np.linalg.norm(g, axis=1)[:, None]
    k = (np.abs(g[:, 1:]) > x).sum(1); mc = [float((k == j).mean()) for j in range(4)]
    put("throw", [100 * p0, 100 * p1, 100 * p2]); put("nodepth", [2 * 2 / math.pi * a / l / math.sqrt(3) for l,
        aa in zip(ELL, REACH) for a in aa])
    return all(abs(a - b) < 4e-3 for a, b in zip((p0, p1, p2, 0), mc)) and mc[3] == 0


# ---------------------------------------------------------------- gravity's pull with planes down the depth
def side(mu, slopes, ds):
    Om = [1.0]
    for k, d in zip(slopes, ds):
        Om.append(Om[-1] * math.exp(k * d))
    z = Om[-1] / slopes[-1]; psi, dpsi = hankel1(2, mu * z), mu * hankel1(1, mu * z)
    for j in range(len(ds) - 1, -1, -1):
        k = slopes[j]
        if k == 0:
            L = ds[j] * Om[j]; c, s = math.cos(mu * L), math.sin(mu * L); A, B = psi, dpsi / mu
            psi, dpsi = A * c - B * s, mu * (A * s + B * c); continue
        z2, z1 = Om[j + 1] / k, Om[j] / k
        M = np.array([[jv(2, mu * z2), yv(2, mu * z2)], [mu * jv(1, mu * z2), mu * yv(1, mu * z2)]])
        a, b = np.linalg.solve(M, np.array([psi, dpsi]))
        psi, dpsi = a * jv(2, mu * z1) + b * yv(2, mu * z1), mu * (a * jv(1, mu * z1) + b * yv(1, mu * z1))
    return -dpsi / psi


def room(slopes, ds):
    V, Om = 0.0, 1.0
    for k, d in zip(slopes, ds):
        V += (d if k == 0 else (1 - math.exp(-2 * k * d)) / (2 * k)) / Om ** 2
        Om *= math.exp(k * d)
    return V + 1 / (2 * slopes[-1]) / Om ** 2


def extra(r, L, R, n=1500):
    V = room(*L) + room(*R); xs = np.linspace(1e-6, 30 / r, n)
    ys = np.array([2 * x / math.pi * abs((1 / (side(x, *L) + side(x, *R))).imag) * math.exp(-x * r) for x in xs])
    return (1.0 if m("four_thirds") else 4 / 3) * V * float(np.trapezoid(ys, xs))


LONE = ([1.0], [])


def far_law(last_l, last_r, V):
    """2/3 c V^2 = (last reach left^3 + last reach right^3) / 3V: how deep the planes lie doesn't enter."""
    return (last_l ** 3 + last_r ** 3) / (3 * V)


def n08():
    a, b = extra(7 / 10.6, LONE, LONE), extra(50 / 10.6, LONE, LONE)
    R = 0.12; d = 0.5 * math.log(1 / R); out = {}
    for q in (2.0, 1e3):
        nb = ([1.0, q], [d]); V = 0.5 + room(*nb)
        out[q] = (extra(50 / 10.6, LONE, nb) / b, far_law(1, 1 / q, V) / far_law(1, 1, 1.0), V)
    e40 = extra(60, LONE, ([1.0, 2.0], [d]), 3000) * 3600 / far_law(1, 0.5, out[2.0][2])
    # over all strengths R and all bends q beyond it: the far pull as part of a lone plane's
    span = [(1 + q ** -3) / 2 / (1 - R0 * (1 - 1 / q) / 2) for R0 in np.linspace(0, 1, 101) for q in np.geomspace(1,
        1e6, 200)]
    put("span", (min(span), max(span)))
    put("p7", 100 * a); put("p50", 100 * b); put("ratio50", out[2.0][0]); put("ratio50inf", out[1e3][0])
    put("ratiofar", out[2.0][1]); put("ratiofarinf", out[1e3][1]); put("roomless",
        100 * (1 - out[2.0][2])); put("roomlessinf", 100 * (1 - out[1e3][2]))
    put("p50n", 100 * b * out[2.0][0])
    return abs(100 * a - 45) < 0.6 and abs(100 * b - 2.4) < 0.06 and abs(e40 - 1) < 0.01 and abs(out[2.0][2] - (1 - R
        / 4)) < 1e-9 and abs(min(span) - .5) < 1e-3 and abs(max(span) - 1) < 1e-3


def n09():
    crowd = ([1.0, 1.3, 1.9, 2.6], [0.3, 0.5, 0.2]); other = ([1.0, 1.5], [0.8]); V = room(*crowd) + room(*other)
    last = (1.3, 1.5) if m("near_bend") else (2.6, 1.5)
    law = far_law(1 / last[0], 1 / last[1], V); got = extra(60, crowd, other, 3000) * 3600
    shift = ([1.0, 1.3, 1.9, 2.6], [0.9, 0.1, 0.7])                 # other places, same last bend: V x pull stays
    V2 = room(*shift) + room(*other); got2 = extra(60, shift, other, 3000) * 3600
    put("crowd", got / law)
    return abs(got / law - 1) < 0.01 and abs(got2 * V2 / (got * V) - 1) < 0.01


def n10():
    r = 50 / 10.6; one = extra(r, LONE, LONE); diff = []
    for g in (0.02, 0.01, 0.005):
        pair = ([0.0, 1.0], [g]) if not m("bent_strip") else ([1.0, 3.0], [g])
        diff.append(extra(r, LONE, pair) / one - 1)
    per = [d / g for d, g in zip(diff, (0.02, 0.01, 0.005))]
    # the hold of c(n): 0.28; 0.014 of the hole's radius (HOLDER-938)
    gaps = [2.4e-18 / ELL[0], 2.8e-18 / ELL[1]]; put("pair", [abs(per[-1]) * x for x in gaps]); put("pairslope", per[-1])
    return abs(per[2] / per[1] - 1) < 0.1 and abs(per[2]) < 2


# ---------------------------------------------------------------- weights
def n11():
    top = (ALLOWED / KINDS) ** 0.25; rr = math.sqrt(ALLOWED / KINDS)
    pw = 1 if m("weight_power") else 2
    rows = {}
    for R in (1.0, 0.5, 0.31, 0.2, 0.12, 0.05):
        own = min(9.9, top / math.sqrt(R)); rows[R] = dict(own=own, W=R ** pw, kinds=KINDS * R ** pw,
            deep=0.5 * math.log(1 / R), star=1.4 / R)
    put("top", top); put("rtop", rr); put("rows", rows)
    return abs(top - 0.346) < 5e-4 and abs(rr - 0.12) < 5e-4 and abs(rows[0.12]["kinds"]
        - 0.107) < 5e-4 and abs(rows[0.5]["own"] - 0.49) < 5e-3


def n12():
    # both-sided formula of 1999: w = 3/2 (e^(2d/l) - 1)
    need = 40000.0; d = 0.5 * math.log(need / 1.5 + 1)
    if m("sun"):
        d /= 2
    put("sun", d); put("sunR", math.exp(-2 * d))
    # the Moon: gravity steady to 2.4e-14 a year; G goes as 1/V, V = 1 - R(1 - 1/q)/2
    R, q = 0.12, 2.0; s = R * (1 - 1 / q) / (1 - R * (1 - 1 / q) / 2)
    put("moon", 2.4e-14 / s); put("moon_m", [2.4e-14 / s * l for l in ELL])
    chk = (math.log(1 - 0.03 * math.exp(-2e-6)) - math.log(1 - 0.03)) / 1e-6
    return abs(d - 5.1) < 0.05 and abs(chk - s) < 1e-4 and 3e-13 < N["moon"] < 5e-13


def n13():
    out = []
    for l, aa in zip(ELL, REACH):
        for a in aa:
            c, e, k = 1 / a, 1 / l, 2 / l                          # the bend doubles past the neighbour
            drop = (k * k - e * e) / 3 / (c + c)                      # c - c', from k^2 + 3c'^2 = e^2 + 3c^2
            out.append(drop / (k - e) * (3 if m("lean") else 1))
    put("lean", out)
    ok = all(abs(o * 2 * l / a - 1) < 1e-9 for o, (l, a) in zip(out, [(l, a) for l, aa in zip(ELL, REACH) for a in aa]))
    # exact small case: slopes of like length stay so
    c, e, k = Fr(7), Fr(1), Fr(5); cc = Fr(41, 1)                      # 1 + 3*49 = 148 = 25 + 3*41
    return ok and e * e + 3 * c * c == k * k + 3 * cc


# ---------------------------------------------------------------- the closure, with the repository's own tool
def op():
    if "op" not in _OP:
        sp = importlib.util.spec_from_file_location("cy947", os.path.join(ROOT, "tools", "cypher.py"))
        mod = importlib.util.module_from_spec(sp); sys.modules["cy947"] = mod; sp.loader.exec_module(mod); _OP[
            "op"] = mod
    return _OP["op"]


def E_of(cells, how="order"):
    ix = op().Index("x", ["c%d" % i for i in range(len(next(iter(cells))))], sorted(cells))
    fn = {"order": op().op_order, "algebra": op().op_algebra, "statistics": op().op_statistics}[how]
    got = fn(ix, {"algebra_budget": 20000})[0]
    dec = None if got is None else {tuple(ix.decode[i][v] for i, v in enumerate(c)) for c in got} - set(cells)
    return dec


def written(cells):
    """every way of writing: each ruler up or down."""
    d = len(next(iter(cells)))
    for s in itertools.product((1, -1), repeat=d):
        yield {tuple(a * b for a, b in zip(c, s)) for c in cells}


def n14():
    table = {(p, g) for p in range(1, 8) for g in range(1, 19) if p > 3 or (g in (1,
        18)) or (p > 1 and (g == 2 or g > 12))}
    put("table", len(E_of(table))); put("table_ways", sorted({len(E_of(w)) for w in written(table)}))
    us = {(0, 0, 0, 0)}; put("us", len(E_of(us)))
    # rulers: sign, strength, light, charge, neutrinos.  We stand at 0; a mark differs in one.
    x, c, dn, e, b, a, z = (0,) * 5, (1, 0, 0, 0, 0), (0, 1, 0, 0, 0), (0, 0, 1, 0, 0), (0, 0, 2, 0, 0), (0, 0, 0, 1,
        0), (0, 0, 0, 0, 1)
    if m("second_seat"):
        us |= {(1, 1, 0, 0), (1, 0, 0, 0), (0, 1, 0, 0)}
        put("us", len(E_of(us)) + 1)
    two = [sorted({len(E_of(w)) for w in written({x[:2], q[:2]})}) for q in (c, dn)]
    three = sorted(len(E_of(w)) for w in written({x[:2], c[:2], dn[:2]}))
    star = {x, c, dn, e, b, a, z}
    alls = sorted({len(E_of(w)) for w in written(star)}); stat = len(E_of(star, "statistics"))
    four = {x[:3], c[:3], dn[:3], e[:3]}; put("four", (sorted({len(E_of(w)) for w in written(four)}), len(E_of(four,
        "statistics"))))
    boxn = 2 * 2 * 3 * 2 * 2
    r = random.Random(5); full = list(itertools.product(range(2), range(2), range(3), range(2), range(2))); ctl = []
    while len(ctl) < 300:
        s = {x} | set(r.sample([q for q in full if q != x], 6))
        ctl.append(len(E_of(s)))
    corner = []
    cells2 = list(itertools.product(range(3), repeat=2))
    for s in itertools.combinations([q for q in cells2 if q != (0, 0)], 2):
        corner.append(len(E_of({(0, 0)} | set(s))))
    put("two", two); put("three", three); put("star", alls); put("starstat", stat); put("boxn", boxn)
    put("ctl", (sum(ctl) / len(ctl), min(ctl), max(ctl), 100 * sum(1 for q in ctl if q == 0) / len(ctl)))
    put("corner", (sum(1 for q in corner if q), len(corner), sum(corner) / len(corner)))
    # the grid of 81 and the twelve kinds: full boxes, closed; seated with us alone: nothing
    grid = set(itertools.product((-1, 0, 1), repeat=4)); twelve = set(itertools.product((-1, 0, 1), range(4)))
    return (N["table"] == 36 and N["us"] == 0 and not E_of(grid) and not E_of(twelve) and two == [[0], [0]]
            and three == [0, 0, 1, 1] and stat == 0 and max(alls) == boxn - 7)


def n15():
    """one line down the depth, one along a wall (or two walls), each with a next place; is there one on the slant?
    In the quarter y1, y2 > 0 of the plane where the four old rooms (+,+) tie: old room against the new ones."""
    r = np.random.default_rng(13); c = box(1e-9); out = {}
    for name, (i, j), k, spread in [(nm, ij, k, sp) for nm, ij in (("depth_wall", (0, 1)), ("wall_wall", (1, 2)))
                                    for k in (1, 2, 5, 20, 100) for sp in (100, 1)]:
        if True:
            ask = got = 0
            for _ in range(1200 if k < 20 else 250):
                g = r.normal(size=(k, 4)); g /= np.linalg.norm(g, axis=1)[:, None]; dl = np.exp(r.uniform(0,
                    math.log(spread), k))
                A = np.stack([g[:, i] - c[i], g[:, j] - c[j]], 1)
                if not ((A[:, 0] > 0).any() and (A[:, 1] > 0).any()):
                    continue
                # a corner of {A y <= dl, y > 0} strictly inside the quarter
                ask += 1; hit = False
                for p in range(k):
                    for q in range(p + 1, k):
                        D = A[p, 0] * A[q, 1] - A[p, 1] * A[q, 0]
                        if abs(D) < 1e-12:
                            continue
                        y = np.array([dl[p] * A[q, 1] - dl[q] * A[p, 1], A[p, 0] * dl[q] - A[q, 0] * dl[p]]) / D
                        if y[0] > 0 and y[1] > 0 and (A @ y <= dl * (1 + 1e-9)).all():
                            hit = True; break
                    if hit:
                        break
                got += hit
            out[(name, k, spread)] = 100 * got / ask
    put("grant", out)
    # the exact rule for two that see one line each: p q > a b
    ok = True
    for _ in range(2000):
        p, q, a, b, u, v = [Fr(int(x), 7) for x in r.integers(1, 30, 6)]
        D = p * q - a * b
        y = ((q * u + a * v) / D, (b * u + p * v) / D) if D else (Fr(-1), Fr(-1))
        ok &= (y[0] > 0 and y[1] > 0) == (D < 0 if m("det") else D > 0)
    ones = [v for (_, k, _), v in out.items() if k == 1]; most = [v for (_, k, _), v in out.items() if k == 100]
    return ok and not any(ones) and min(most) > 90


def n20():
    """near us across the depth its gravity is ours; the ten numbers of a corner, and what our eight use of them."""
    r = (8.5e-18, 2.1e-16); out = [1 - math.exp(-2 * 2 * x / l) for x, l in zip(r, ELL)]
    if m("near"):
        out = [math.sqrt(x) for x in out]
    put("near", out); eight = {"x": 1, "c": 1, "d": .5, "y": 1, "e": 1, "b": 1, "a": 1, "z": 1}; tied = dict(eight,
        y=.31, e=.31, b=.20)
    put("eightR", (len(set(eight.values())), len(set(tied.values()))))
    return abs(out[0] - 5.1e-8) < 2e-9 and abs(out[1] - 7.9e-11) < 2e-12 and N["eightR"] == (2, 4)


def n16():
    com = lambda a, b: a @ b - b @ a
    nul = E9[0] + E9[8]; clock = gen(nul, E9[1]); dome = gen(E9[1], E9[8]); stretch = gen(E9[0],
        E9[8]); wall = gen(E9[1], E9[5])
    if m("other_boost"):
        dome = gen(E9[1], E9[7])
    s1 = com(clock, dome); s2 = com(clock, wall); shift = gen(nul, E9[5])
    par = lambda a, b: rank([a.ravel(), b.ravel()]) == 1
    fifteen = [gen(E9[i], E9[j]) for i in (0, 1, 2, 3, 4, 8) for j in (0, 1, 2, 3, 4, 8) if i < j]
    inn = lambda x, S: rank([y.ravel() for y in S] + [x.ravel()]) == rank([y.ravel() for y in S])
    return par(s1, stretch) and par(s2, shift) and inn(dome, fifteen) and not inn(wall, fifteen) and not inn(dome,
        our_ten()) and inn(clock, our_ten()) and len(fifteen) == 15


def n17():
    L = {"e": 0.305, "b": 0.2}; R = {"d": 0.5, "e": 0.31, "b": 0.20}
    if m("marks"):
        R["b"] = 0.31
    put("deep", {k: 0.5 * math.log(1 / v) for k, v in R.items()}); put("own", {k: N["top"] / math.sqrt(v) for k,
        v in R.items()} if "top" in N else {})
    return abs(N["deep"]["d"] - 0.3466) < 1e-3 and abs(N["deep"]["b"] - 0.805) < 1e-3


def n18():
    d0, w0 = 1.5221, 0.55; out = {}
    for k, L in (("e", 0.305), ("b", 0.2)):
        p = 1 if m("light_power") else 2
        out[k] = (d0 * L ** p, w0 / L)
    put("gap", out)
    return abs(out["e"][0] - 0.142) < 1e-3 and abs(out["b"][0] - 0.061) < 1e-3 and abs(out["e"][1]
        - 1.81) < 0.02 and abs(out["b"][1] - 2.76) < 0.02


def n19():
    tot, forb, unpl, opn, und = 4961, 2045, 42, 2776, 98                # READ, ghosts.py, its section 4
    if m("worth"):
        unpl = 420
    put("worth", 100 * unpl / tot)
    txt = open(os.path.join(ROOT, "research", "warp-drive", "ghosts.py"), encoding="utf-8").read()
    return forb + unpl + opn + und == tot and "4,961    2,045        42    2,776   and 98 UNDECIDED" in txt


def n21():
    """one constant: how much must a next sheet lean?  tan > our bend that way over the other three together (exact,
    Lean).
    And a whole second crossing along a wall: eight new rooms in step, 16 meet there, our place and our depth as they
    were."""
    good = True; r = np.random.default_rng(17); eps = 1e-3
    c = np.array([eps, 1.0, 1.0, 1.0]); K = c @ c; near = 9.0
    for i in (0, 1):
        o = [j for j in range(4) if j != i]; low = c[i] / math.sqrt(sum(c[j] ** 2 for j in o)); least = 9e9
        for _ in range(4000):
            g = c + 10 ** r.uniform(-4, 0) * r.normal(size=4) * (0.05 if i else np.array([eps, eps * eps, eps * eps,
                eps * eps])); g *= math.sqrt(K) / np.linalg.norm(g)
            D = g[i] - c[i]
            if D > 1e-9 * c[i]:
                least = min(least, math.sqrt(sum((c[j] - g[j]) ** 2 for j in o)) / D / low)
        good &= least > 1 - 1e-4
    h2 = 1.2; h = math.sqrt((3 - h2 * h2) / 2); d = 0.5 * math.log(1 / 0.17); t = math.exp(d) - 1        # R = 0.17
    if m("straight"):
        h = 1.0
    old = [np.array(s) * c for s in itertools.product((1, -1), repeat=4)]; dl = t * (h2 - 1)
    new = [np.array([a * eps, h2, b * h, e * h]) for a, b, e in itertools.product((1, -1), repeat=3)]
    good &= all(abs(g @ g - K) < 1e-9 for g in new)
    f = lambda y: max([1 + g @ y for g in old] + [1 - dl + g @ y for g in new]); P = np.array([0, t, 0, 0.0])
    meet = sum(abs(1 + g @ P - f(P)) < 1e-9 for g in old) + sum(abs(1 - dl + g @ P - f(P)) < 1e-9 for g in new)
    deep = all(abs(f(np.array([s, 0, 0, 0.0])) - (1 + eps * abs(s))) < 1e-9 for s in (-1e4, -1.0, 1.0, 1e4))
    good &= meet == 16 and deep and f(np.zeros(4)) == 1 and abs(1 / f(P) ** 2 - 0.17) < 1e-9
    tan = lambda u: math.sqrt(2) * (1 - math.sqrt((3 - u * u) / 2)) / (u - 1)
    push = lambda u: math.sqrt(6 - 2 * (u + 2 * math.sqrt(max(0, 3 - u * u) / 2))) / 2
    put("wall_lean", (math.degrees(math.atan(tan(1 + 1e-7))),
        math.degrees(math.atan(tan(math.sqrt(3) - 1e-12))))); put("wall_push", push(math.sqrt(3)))
    put("depth_lean", [a / math.sqrt(3) / l for l, aa in zip(ELL, REACH) for a in aa]); put("best",
        [0.5 * math.log(1 / R) for R in (0.2, 0.15, 0.12)])
    return bool(good) and abs(N["wall_lean"][0] - 35.264) < 0.01 and abs(N["wall_push"] - 0.796) < 1e-3


CHECKS = {k: v for k, v in globals().items() if k[0] == "n" and k[1:].isdigit() and callable(v)}
MUTANTS = [("one_mirror", "n01"), ("no_normal", "n02"), ("new_amounts", "n03"), ("nine_ten", "n04"), ("off_ball", "n05"),
           ("strong_side", "n06"), ("three_walls", "n07"), ("four_thirds", "n08"), ("near_bend", "n09"),
               ("bent_strip", "n10"),
           ("weight_power", "n11"), ("sun", "n12"), ("lean", "n13"), ("second_seat", "n14"), ("det", "n15"),
               ("other_boost", "n16"),
           ("marks", "n17"), ("light_power", "n18"), ("worth", "n19"), ("near", "n20"), ("straight", "n21")]


def run(names=None):
    res = {}
    for k in sorted(names or CHECKS):
        t = time.time()
        try:
            res[k] = bool(CHECKS[k]())
        except Exception as ex:
            res[k] = False; N["err_" + k] = repr(ex)
        N["t_" + k] = round(time.time() - t, 1)
    return res


def words():
    """the page's numbers against this run's; its form; and its quotes, each to stand once in the seated page."""
    run(); page = open(PAGE, encoding="utf-8").read(); flat = " ".join(page.split()); bad = []
    e = lambda x: ("%.0e" % x).replace("e-0", "e-").replace("e+0", "e")
    lo, hi = ("%.1f" % N["wall_lean"][0],
        "%.0f" % N["wall_lean"][1]); dl = N["depth_lean"]; nd = N["nodepth"]; g = N["grant"]
    mean = lambda k: round((g[("depth_wall", k, 100)] + g[("depth_wall", k, 1)]) / 20)
    want = ["%d places" % N["places"][3], "24, 32, 16 places", "%d, %d, %d new numbers" % tuple(N["new"][1:]),
        "five new numbers", "The other %d cross" % N["cross"],
            "four steps and three turns", "**%d of the 80 ways are left.**" % N["patterns"],
                "by %s to %s; %s to %s" % tuple(e(x) for x in dl), "by %s degrees" % lo,
                "%.0f in 100 lie down the depth alone, %.0f with one wall, %.0f with two" % tuple(N["throw"]),
            "%s to %s in 1e17; %s to %s in 1e20" % tuple("%.0f" % (x * 10 ** q) for x, q in zip(nd, (17, 17, 20, 20))),
            "as we, to %s; %s" % ("%.0fe-8" % (N["near"][0] * 1e8), "%.0fe-11" % (N["near"][1] * 1e11)), "½ to 1 of a "
                "lone", "%.1f in 100 of gravity at 50 μm" % N["p50"], "comes to %.1f (R" % N["p50n"],
            "%.1f ℓ down, R under %s" % (N["sun"], e(N["sunR"])), "under %s ℓ a year" % e(N["moon"]),
                "%s; %s of it" % tuple(e(x) for x in N["pair"]), "none** of our %d noughts" % N["nought"],
            "on a slant %d, %d or %d of them" % tuple(N["slant"][2:]), "90 filled seats ask for %d" % N["table"],
                "Both: %d or %d" % (min(N["three"]), max(N["three"])), "%d to %d of %d cells" % (min(N["star"]),
                    max(N["star"]), N["boxn"] - 7),
            "ask for %.0f, from %d to %d" % N["ctl"][:3],
                "two, %d in 10; five, %d in 10; a hundred, nearly always" % (mean(2), mean(5)),
                    "under 1 in 100" if N["worth"] < 1 else "?",
                        "0.107 kinds, %.1f in 100 of ours" % (100 * ALLOWED / KINDS),
            "%.3f of our warmth" % N["top"], "R = %.2f as warm" % N["rtop"],
                "at 0.20 %.2f as warm" % N["rows"][0.2]["own"],
                    "0.35 ℓ down, 0.35 a" if abs(N["deep"]["d"] - .35) < .005 else "?",
            "%.2f; %.2f of a reach" % (N["deep"]["e"], N["deep"]["b"]),
                "%.3f; %.2f; and %.3f; %.2f" % (N["gap"]["e"] + N["gap"]["b"]), "0.8 to %.2f a" % N["best"][1],
                    "%.0f to %.0f Suns" % (1.4 / 0.2, 1.4 / 0.12),
            "0.12 at %.2f ℓ" % N["best"][2], "only two universes" if N["eightR"][0] == 2 else "?",
                "(four if light" if N["eightR"][1] == 4 else "?"]
    want = [w for w in want if w != "16 places"]
    for w in want:
        if w not in flat:
            bad.append("not on the page: " + w)
    L = page.split("\n")[:-1]
    if len(L) > 175 or max(len(x) for x in L if not x.startswith("|")) > 121:
        bad.append("form: %d lines" % len(L))
    if len(page[page.index("**For M, in plain words.**"):].split()) - 5 > 150:
        bad.append("For M is over 150 words")
    import re
    q = 0
    for row in [x for x in L if x.startswith("| **In `")]:
        name = re.search("`(.+?)`", row).group(1); body = open(os.path.join(ROOT, "research/warp-drive/docket68",
            name), encoding="utf-8").read(); body = " ".join(body.split())
        mended = " ".join(open(os.path.join(HERE, "..", "CHECK-NEXT-948.md"), encoding="utf-8").read().split())
        for old in re.findall("«([^»]+)» →", row):
            q += 1
            if body.count(old) != 1 and old not in mended:         # carried in, or mended by the second reader
                bad.append("%s: stands %d times: %s" % (name, body.count(old), old))
    print("%d numbers and phrases, %d quotes, %d lines; %d amiss" % (len(want), q, len(L),
        len(bad))); print("\n".join(bad))
    return not bad


def lean():
    """the Lean file passes; each broken copy in its tail is refused."""
    import subprocess, tempfile
    exe = "/root/sci/bin/lean/lean"; src = open(os.path.join(HERE, "Next36.lean"),
        encoding="utf-8").read(); t0 = time.time()

    def ok(text):
        with tempfile.TemporaryDirectory() as d:
            f = os.path.join(d, "T.lean"); open(f, "w", encoding="utf-8").write(text)
            r = subprocess.run([exe, f], capture_output=True, text=True, timeout=55)
        return r.returncode == 0 and "error" not in r.stdout and "sorry" not in r.stdout, r.stdout[:300]
    good, msg = ok(src); print("Next36.lean", "passes" if good else "FAILS " + msg)
    head = src[:src.index("/- broken copies")]; src = src.replace("\n--+ ", " "); bad = [l[6:] for l in src.splitlines() if l.startswith("--BAD ")]
    refused = [not ok(head + "\n" + b)[0] for b in bad]
    print("%d broken copies, %d refused, %.0f s" % (len(bad), sum(refused), time.time() - t0))
    return good and all(refused)


if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else "--selftest"
    t0 = time.time()
    if arg == "--words":
        sys.exit(not words())
    if arg == "--lean":
        sys.exit(not lean())
    if arg == "--mutants":
        bad = 0
        for name, chk in MUTANTS:
            MUT.clear(); MUT.add(name); caught = not run([chk])[chk]; bad += not caught
            print("%-14s %s %s" % (name, chk, "caught" if caught else "NOT CAUGHT"))
        print("%d broken copies, %d not caught, %.0f s" % (len(MUTANTS), bad, time.time() - t0)); sys.exit(bool(bad))
    res = run()
    if arg == "--numbers":
        for k, v in N.items():
            print(k, v)
    for k, v in res.items():
        print(k, "ok" if v else "FAIL", N.get("err_" + k, ""), N["t_" + k])
    print("%d checks, %d failed, %.0f s" % (len(res), sum(not v for v in res.values()), time.time() - t0))
    sys.exit(any(not v for v in res.values()))
