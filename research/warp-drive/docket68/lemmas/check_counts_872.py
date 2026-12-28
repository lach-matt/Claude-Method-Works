#!/usr/bin/env python3
"""Second reader on REGIONS-872 and CELLS-872 (item 872).  Own code, standard library only; nothing of theirs imported.
python3 check_counts_872.py            all numbers
python3 check_counts_872.py --selftest k1 to k18
python3 check_counts_872.py --mutants  each broken copy must fail its own check
exact: k1 k2 k3 k4 k5 k6 k7 k8 k9 k11 k12 k15 k17 ; computed: k10 k13 k14 k16 ; choices counted: k3 k5 k14 ; words: k18
"""
import itertools
import math
import os
import re
import sys

MUT = ""
C, HBAR, LP, YEAR = 2.99792458e8, 1.054571817e-34, 1.616255e-35, 3.15576e7
H0, OL = 67.4e3 / 3.0856776e22, 0.685
SKY = C / (H0 * math.sqrt(OL))                                     
    # metres to our sky's edge, once only dark energy is left
ELL, SKIN = (0.67e-9, 10.6e-6), (1.8e-22, 2.2e-20)                 
    # the record's window for l; our plane's own thickness (READ)
WALL = (1.5, 6.0)                                                   # a wall's reach in l5 (READ 638)


def mut(n):
    return MUT == n


def near(a, b, t=1e-9):
    return abs(a - b) <= t * max(abs(a), abs(b), 1e-300)


def integral(f, a, b, n=4000):
    """Gauss-Legendre by five points on n pieces"""
    x = (0.0, 0.5384693101056831, 0.9061798459386640)
    w = (0.5688888888888889, 0.4786286704993665, 0.2369268850561891)
    h, s = (b - a) / n, 0.0
    for i in range(n):
        m = a + (i + .5) * h
        s += w[0] * f(m) + sum(w[j] * (f(m + x[j] * h / 2) + f(m - x[j] * h / 2)) for j in (1, 2))
    return s * h / 2


# ---- 1. places: the depth factor itself, 638's shape ---------------------------------------------------------------
def factor(z, reach, sheets):
    """how many times shorter a metre is: 1 + the sum of |way| / reach; sheets[i]: is there a sheet at nought in way i"""
    return 1 + sum((abs(x) if s else x) / r for x, r, s in zip(z, reach, sheets))


def sides(z, reach, i, h=1e-6):
    """the bends to either side of z along hidden way i, counted over nought where the factor grows on leaving; and s"""
    f = lambda t: factor([x + (t if j == i else 0) for j, x in enumerate(z)], reach, (1,) * 4)
    k = sorted(((f(h) - f(0)) / h, (f(-h) - f(0)) / h), key=abs)
    big = max(k, key=lambda v: v)
    small = min(k)
    return small / big if not mut("no sides") else 1.0


def places_638():
    """each of the 81 places: (which sheets hold it, s along each way, its own inward bend in units of the sum)"""
    reach, out = (5.0, 1.0, 1.3, 1.7), []
    for u in itertools.product((-1, 0, 1), repeat=4):
        z = [0.4 * x * r for x, r in zip(u, reach)]
        s = [round(sides(z, reach, i), 6) for i in range(4)]
        grad = 0.0                                                   
            # what is left along the open ways: the bend squared
        for i in range(4):
            if u[i]:
                e = 1e-6
                a, b = list(z), list(z)
                a[i] += e
                b[i] -= e
                grad += ((factor(a, reach, (1,) * 4) - factor(b, reach, (1,) * 4)) / 2 / e) ** 2
        out.append((u, s, grad, sum(1 / r ** 2 for x, r in zip(u, reach) if x)))
    return out


def k1():
    """s is 1 on a sheet and -1 off it, at all 81; the bend left is the sum over the sheets that don't hold"""
    ok, kinds, sided = True, set(), set()
    for u, s, g, want in places_638():
        ok &= all(near(x, 1 if y == 0 else -1, 1e-5) for x, y in zip(s, u)) and abs(g - want) < 1e-6
        kinds.add((u[0] == 0, sum(x == 0 for x in u[1:])))
        sided.add((u[0], sum(x == 0 for x in u[1:])))
    return ok and len(kinds) == 8 and len(sided) == 12


def spots(ns, strip=False):
    """kinds in an arrangement with ns[i] sheets along way i.  one: a top.  two like ones: strip between without a bend.
    three: a top with a weaker one on either side.  Returns places, kinds, places of four, kinds of four"""
    way = {1: "o1o", 2: "o0-0o", 3: "obo1obo"}                        # o off, 1 own, 0 shared, b borrowed, - the strip
    n, kinds, four, k4 = 0, set(), 0, set()
    for p in itertools.product(*(way[x] for x in ns)):
        held = all(x in "10b" for x in p)
        walls = "".join(sorted(p[1:]))
        flat = p[0] == "-" and all(x in "10b" for x in p[1:])        
            # three walls and an unbent strip: nothing pulls there
        key = ("o" if p[0] == "-" else p[0], walls, "fits" if flat and not mut("strip "
            "bends") else "over" if held else "short")
        n += 1
        kinds.add(key)
        if held:
            four += 1
            k4.add(key)
    return n, len(kinds), four, len(k4)


def k2():
    return (spots((1, 1, 1, 1)) == (81, 8, 1, 1) and spots((2, 1, 1, 1)) == (135, 9, 2, 1)
            and spots((3, 3, 3, 3)) == (2401, 30, 81, 8))


# ---- 2. skies ------------------------------------------------------------------------------------------------------
def brink(n):
    """cold stuff in n ways of space: the amount at which a closed sky with a push over can stand still; its size"""
    a2 = (n - 2) / n if not mut("one brink") else 1 / 3
    return 2 / n * a2 ** ((n - 2) / 2), math.sqrt(a2)


def fates(lam, k, m, n):
    """speed^2 = lam a^2 - k + m a^(2 - n): every stretch of sizes that can be, as a fate.  No stuff: one and
    the same space"""
    if m == 0:
        return [("nothing in it", {-1: "stands", 0: "stands", 1: "grows"}[lam])]
    if lam <= 0:
        return [("falls",)] if lam < 0 or k > 0 else [("grows",)]
    if k <= 0:
        return [("grows",)]
    c = brink(n)[0]
    if near(m, c, 1e-9):                                                 
        # a double root: three histories meet at the hilltop
        return [("sits",), ("comes to the top",), ("leaves the top",)] if not mut("one hill") else [("sits",)]
    return [("grows",)] if m > c else [("falls",), ("turns",)]


def sky_kinds(n):
    out = set()
    c = brink(n)[0]
    for lam, k, m in itertools.product((-1, 0, 1), (-1, 0, 1), (0, c / 2, c, 2 * c)):
        for f in fates(lam, k, m, n):
            out.add((lam, None if m == 0 else k, f))
    return out


def dominant_parts():
    """a closed sky with a short push, cold stuff m (size and push at one): at its largest its stuff is m/a^3
    against a push of
    -1.  686's third condition holds all its life only if that is 2 or more: m = a + a^3, so for m up to 2"""
    def largest(m):
        lo, hi = 0.0, 10.0
        for _ in range(200):
            x = (lo + hi) / 2
            lo, hi = (x, hi) if x + x ** 3 < m else (lo, x)
        return lo
    return [m / largest(m) ** 3 for m in (1.9, 2.0, 2.1)]


def k3():
    """by fate alone 17 kinds of sky, in 4 to 8 directions: 14 and three at the hilltop.  16 = 15 (hilltop once) and one
    more, which only an energy condition parts"""
    ok = all(len(sky_kinds(n)) == 17 for n in range(3, 8))
    once = {("sits",) if f[2] in (("comes to the top",), ("leaves the "
        "top",)) else f[2] for f in sky_kinds(3) if f[0] == 1}
    d = dominant_parts()
    return ok and len(once) == 5 and d[0] > 2 and near(d[1], 2, 1e-9) and d[2] < 2


def crossings(kind, n=3):
    """a sky that falls in: its life over the time light needs for its reach.  no push at all (h = -1), l = 1"""
    if kind == "hardly any":                                               # open, a = sin t
        return math.pi
    if kind == "cold, flat":                                               # a^n = sin^2(n t/2)
        return 2 * math.pi / n if not mut("always pi") else math.pi
    if kind == "hot, flat":                                                # rho ~ a^-(n+1)
        return 2 * math.pi / (n + 1)
    raise ValueError(kind)


def k4():
    """r10 falls: with stuff in it a falling sky is gone before light has crossed its reach pi times; a closed
    one with a push
    that fits lasts pi x (its stuff), as short as one likes.  Checked against the sum of the way itself"""
    for n in (3, 4, 7):                                                   
        # cold, flat: da/dt = root(a^(2-n) - a^2), up and down
        t = 2 * integral(lambda x: 2 * x * (1 - x * x) ** (n / 2 - 1) / math.sqrt(1 - (1 - x * x) ** n)
                         if x > 0 else 2 / math.sqrt(n), 0, 1, 2000)      # a = 1 - x^2
        if not near(t, crossings("cold, flat", n), 1e-6):
            return False
    return (crossings("cold, flat") < 2.1 < math.pi and near(crossings("hot, flat"), math.pi / 2)
            and near(37 / 55, crossings("cold, flat") / math.pi, .02))       # the map's own 37 and 55 say 2/3


def k5():
    """0.385 is for cold stuff in four directions only: hot stuff 1/4; five to eight directions 0.25 to 0.12"""
    f = lambda a, m, n: a * a - 1 + m * a ** (2 - n)
    ok = near(brink(3)[0], 2 / 27 ** .5) and near(brink(4)[0], .25) and near(brink(7)[0], .1232, 1e-4)
    for n in range(3, 8):
        m, a = brink(n)
        ok &= abs(f(a, m, n)) < 1e-12 and f(a * 1.01, m, n) > 0 and f(a * .99, m, n) > 0
        lo = [a * x / 1000 for x in range(1, 3000)]
        v = [f(x, .9 * m, n) >= 0 for x in lo]                                 # little stuff: two stretches, with a gap
        ok &= v[0] and v[-1] and not all(v)
    return ok


# ---- 3. the count, and what each doubtful ruler does to it ---------------------------------------------------------
def count_a(plane=4, wall=4, skies=(5, 4, 7), jump=True, sign=2, apart=False):
    """plane, wall: how many stretches of s; skies: kinds with a push short, fitting, over"""
    tot = 0
    for p in range(plane):
        for w in itertools.product(range(wall), repeat=3):
            if not apart and list(w) != sorted(w):
                continue
            bare = p == 0 and not any(w)
            for i, m in enumerate(skies):
                if bare and i and not mut("bare pushes"):
                    continue
                tot += m * (2 if jump and i < 2 else 1)
    return tot * sign


SPAN = {
    "as they have it": {},
    "walls told apart": {"apart": True},
    "no 'can it jump'": {"jump": False},
    "no turned sign": {"sign": 1},
    "no sky (stuff, curve)": {"skies": (1, 1, 1)},
    "energy conditions part no sky": {"skies": (4, 4, 7)},
    "the hilltop's three histories": {"skies": (5, 4, 9)},
    "no 'shared'": {"plane": 3, "wall": 3},
    "walls upright only (none leans)": {"wall": 2},
    "each way held or open, no more": {"plane": 2, "wall": 2},
    "the least: held or open, no jump, no sign": {"plane": 2, "wall": 2, "jump": False, "sign": 1, "skies": (4, 4, 7)},
}


def most():
    """walls apart, three at the hilltop; and two rulers of the record that they leave out: a light field that
    turns, rests or
    stands on its hilltop (665), and a bulk hole's weight in the sky, none or some.  Growing or shrinking: not counted"""
    return count_a(apart=True, skies=(5, 4, 9)) * 3 * 2


def k6():
    v = {k: count_a(**a) for k, a in SPAN.items()}
    return (v["as they have it"] == 3970 and v["walls told apart"] == 12770 and v["no 'can it jump'"] == 2538
            and v["no turned sign"] == 1985 and v["no sky (stuff, curve)"] == 794 and v["walls upright only (none "
                "leans)"] == 770
            and v["each way held or open, no more"] == 370 and min(v.values()) == 109 and 8e4 < most() < 9e4
            and count_a(skies=(1, 1, 1), jump=False, sign=1) == 238 and count_a(skies=(1, 1, 1), sign=1) == 397
            and count_a(skies=(1, 1, 1), jump=False, sign=1, apart=True) == 766)


def meet_join(cells):
    s, new = set(cells), set(cells)
    while new:
        add = set()
        for x in new:
            for y in s:
                for z in (tuple(map(min, x, y)), tuple(map(max, x, y))):
                    if z not in s:
                        add.add(z)
        s |= add
        new = add
    return len(s) - len(set(cells))


def frame(turn=(1, 1, 1, 1), other=False):
    """held (plane; three walls, sorted), push, jump.  turn: which rulers are read upside down"""
    out = []
    for p in range(4):
        for w in itertools.combinations_with_replacement(range(4), 3):
            for f in range(3):
                for j in range(2):
                    if f == 2 and j == 0 or (p == 0 and not any(w) and f and not other):
                        continue
                    ww = w if turn[1] > 0 else tuple(sorted(3 - x for x in w))
                    out.append((p if turn[0] > 0 else 3 - p,) + ww + (f if turn[2] > 0 else 2 - f, j if turn[3] > 0 or
                        mut("one order") else 1 - j))
    return out


def k7():
    """E = 3, and 0 with other bulks, as they order the rulers; 83 if 'can jump' is read the other way round"""
    e = [meet_join(frame(t)) for t in ((1, 1, 1, 1), (1, 1, 1, -1), (1, -1, 1, 1), (1, 1, -1, -1))]
    return e == [3, 83, 3, 3] and meet_join(frame(other=True)) == 0


# ---- 4. what is in it ----------------------------------------------------------------------------------------------
def inside(orbits=True, light_families=False, lines=True, na="full"):
    """their ten questions, struck as their page says.  orbits: do any stand; light_families: nine families
    only bar protons
    if all are light, so the strike is dropped; na: how questions that don't arise are folded"""
    out = set()
    for light, mass, step, alone, stay, nuc, fam, mir, lin, sh in itertools.product(*map(range, (2, 2, 2, 3, 2, 4, 3,
        2, 2, 2))):
        if lin and not lines:
            continue
        if fam == 2 and not light_families:
            out.add((light, mass, 9, 9, 9, 9, fam, mir, lin, 9) if na == "full" else (light, mass, step, 9, 9, 9, fam,
                mir, lin, sh))
            continue
        if mass and alone != 2 or stay and alone != 1:
            continue
        if na == "full":
            if nuc == 0:
                stay = 9
            if light or mass or not orbits:
                step = sh = 9
            elif nuc == 0:
                sh = 9
                step = 9 if alone == 2 else step
        out.add((light, mass, step, alone, stay, nuc, fam, mir, lin, sh))
    return len(out)


def total(orbits_off=False, light_families=False, na="full"):
    """1,500 kinds of four directions, 1,500 on the plane with a way open, 970 off it (one kind each); a fifth
    has no stuff"""
    f = lambda o: 1200 * inside(o, light_families, True, na) + 300 * inside(o, light_families, False, na)
    return f(True) + f(orbits_off) + 970


def k8():
    ok = inside() == 624 and inside(False) == 320 and total() == 1275370
    if mut("nine bar all"):
        return ok and total(light_families=True) == 1275370
    return ok and total(True) == 1685770 and total(light_families=True) > 1.6e6 and total(True, True, "none") > 3e6


def colour(light_kinds):
    """how colour's pull runs at low energy: only quarks light enough count.  over nought: shut in, protons can be"""
    return 11 - 2 * light_kinds / 3


def k9():
    """nine families, all light: colour loose.  Nine families of which three quarks are light, as here: shut
    in, protons stand;
    above all their weights the pull grows so slowly (1/2 pi an e-fold) that nothing breaks for 60 e-folds"""
    run = (1 / .1) / (abs(colour(18)) / (2 * math.pi))
    return colour(18) < 0 < colour(16) and (colour(3) > 0 if not mut("heavy count") else colour(18) > 0) and run > 60


# ---- 5. gravity in the depth ---------------------------------------------------------------------------------------
def bess(kind, n, x):
    """J or Y of whole order n >= 0 by the integral forms (x > 0)"""
    if kind == "J":
        return integral(lambda t: math.cos(n * t - x * math.sin(t)), 0, math.pi, 60 + int(x)) / math.pi
    a = integral(lambda t: math.sin(x * math.sin(t) - n * t), 0, math.pi, 60 + int(x)) / math.pi
    top = math.asinh(60 / x) + 1
    b = integral(lambda t: (math.exp(n * t) + (-1) ** n * math.exp(-n * t)) * math.exp(-x * math.sinh(t)), 0, top,
        400) / math.pi
    return a - b


def heavy_waves(z, r):
    """two things at one depth z (l = 1; z from 1), r apart on the way along: what gravity's heavier waves add
    over its own
    long wave, 1/r.  five directions"""
    def wave(m):
        a, b = bess("Y", 1, m), bess("J", 1, m)
        return m * z / 2 * (a * bess("J", 2, m * z) - b * bess("Y", 2, m * z)) ** 2 / (a * a + b * b)
    top = 25 / r
    s = integral(lambda m: wave(m) * math.exp(-m * r) if m > 1e-9 else 0, 0, top, 24)
    return s * z ** 3 * (1 if not mut("no long wave") else 1e6)


def k10():
    """off the plane too gravity falls as one over the distance squared once things are farther apart than the
    depth: the rest is
    1/(2 r^2), at the plane and at depth 3 alike.  So 'one over the distance cubed, no orbit stands' holds within a
    reach only"""
    a, b = heavy_waves(1.0, 40.0), heavy_waves(3.0, 40.0)
    return near(a, 1 / 3200, .1) and near(b, 1 / 3200, .25)


# ---- 6. bits -------------------------------------------------------------------------------------------------------
def k11():
    """4.8e122 bits; and why planes add nothing: the edge's area at each depth and gravity's own weight there
    thin out alike"""
    nats = math.pi * (SKY / LP) ** 2
    ok = near(nats / math.log(2), 4.8e122, .02) and near(nats / math.log(10), 1.44e122, .02)
    p = 2 if not mut("other power") else 3
    for bends in ((1.0,), (1.0, 3.0), (1.0, 2.0, 7.0)):                          # a stair, planes half a unit apart
        def h(y):
            q, last, s = 0.0, 0.0, 0.0
            for i, b in enumerate(bends):
                end = .5 * (i + 1) if i + 1 < len(bends) else 1e9
                s += b * (min(y, end) - last) if y > last else 0
                last = end
            return math.exp(-s)
        area = 2 * integral(lambda y: h(y) ** p, 0, 12, 6000)                     # over 4 pi L^2
        invg = 2 * integral(lambda y: h(y) ** 2, 0, 12, 6000)                      # over 1/G5
        ok &= near(area, invg, 1e-9)
    return ok


def widest(kind, m=1.0):
    """bits that the widest look of a whole life can hold, over (beats)^2"""
    if kind == "still":
        return math.pi / 4 / math.log(2)
    if kind in ("cold", "hot"):                                                     # flat, short push
        n = 3 if kind == "cold" else 4                                             # speed^2 = a^(2-n) - a^2
        g = lambda x: 2 * x / math.sqrt((1 - x * x) ** (4 - n) - (1 - x * x) ** 4) if x > 0 else 2 / math.sqrt(n)
        way = 0.0                                                                  
            # one half of the light way, a = 1 - x^2
        f = (lambda u: 2 / math.sqrt(1 - u ** 6)) if n == 3 else (lambda u: 1 / math.sqrt(1 - u ** 4))   # a = u^2; a = u
        h = lambda x: f(1 - x * x) * 2 * x if x > 0 else 0
        way = integral(h, 1e-9, 1, 4000)
        life = 2 * math.pi / n
        return math.pi * way ** 2 / math.log(2) / life ** 2
    # open, a little cold stuff m: speed^2 = m/a + 1 - a^2
    lo, hi = 0.0, 2.0
    for _ in range(100):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if m / x + 1 - x * x > 0 else (lo, x)
    s = lambda a: math.sqrt(max(m * a + a * a - a ** 4, 1e-300))
    way = integral(lambda x: 2 * x * lo / s(lo * (1 - x * x)), 1e-9, 1 - 1e-9, 60000)
    life = 2 * integral(lambda x: 2 * x * lo * lo * (1 - x * x) / s(lo * (1 - x * x)), 1e-9, 1 - 1e-9, 60000)
    return math.pi * (lo * math.sinh(way)) ** 2 / math.log(2) / life ** 2


def k12():
    """1.1 N^2 still, 6.1 cold and flat, 3.2 hot and flat; an open sky with little stuff has no such limit by
    the edge rule"""
    a = [widest("still"), widest("cold"), widest("hot")]
    b = [widest("open", m) for m in (.1, .01, .001)]
    if mut("one law"):
        b = [6.0] * 3
    return near(a[0], 1.133, .001) and near(a[1], 6.09, .01) and near(a[2], 3.16,
        .01) and b[0] > 10 and b[1] > 20 * b[0] / 4 and b[2] > 1e4


# ---- 7. planes -----------------------------------------------------------------------------------------------------
def l5(i):
    return (LP ** 2 * ELL[i]) ** (1 / 3)


def grain(i, m):
    return (LP ** 2 * ELL[i] * (m * l5(i)) ** 3 * 2 / 15) ** (1 / 6)


def foot(i):
    return math.asinh(SKY / ELL[i])


def stack(i, gap, down=None):
    """planes on one side, each with our push, one gap apart: the bend grows by 2/l a plane, till the factor
    has grown e^down"""
    down = foot(i) if down is None else down
    return (math.sqrt(1 + down * ELL[i] / gap) - 1) if not mut("no room") else down * ELL[i] / gap


def louder(i, gap):
    """how many times our gravity goes up if both sides hold such a stack: the bare room over the stack's room"""
    x = gap / ELL[i]
    n = int(6 / math.sqrt(x))
    step = max(1, n // 200000)
    s = sum(math.exp(-2 * x * k * k) for k in range(0, n, step)) * step * x
    return 0.5 / s


def k13():
    """2e7; 2e8 on a side.  But then our own gravity is 1.5e6; 1.8e7 times what the same bulk gives us alone"""
    a = [stack(i, SKIN[i]) for i in (0, 1)]
    b = [stack(i, SKIN[i], math.log(2) / 2) for i in (0, 1)]
    g = [louder(i, SKIN[i]) for i in (0, 1)]
    want = [math.sqrt(2 * ELL[i] / math.pi / SKIN[i]) for i in (0, 1)]
    one = 1 / (.5 + .5 * (1 / 3)) * 1.0                                           # one like ours close by on one side
    half = 1 / (.5 + .5 * (.5 + .5 / 3))
    return (near(a[0], 1.75e7, .02) and near(a[1], 1.88e8, .02) and near(b[0], 1.1e6, .05) and near(b[1], 1.3e7, .05)
            and all(near(x, y, .01) for x, y in zip(g, want)) and g[0] > 1e6 and near(one, 1.5) and near(half, 1.2))


def unrest(i):
    """depth, in l, at which a plane unlike ours leaves our dark energy alone (one mode, coefficient 1), as
    they take it"""
    dark = 3 * (C / SKY) ** 2 * C ** 2 / (8 * math.pi * 6.6743e-11)
    return max(0.0, .25 * math.log(HBAR * C / (16 * math.pi ** 2 * ELL[i] ** 4) / dark))


def k14():
    """'eight fit with us on top' clashes with their own 11; 0.9 l: five of the eight are unlike us and would lie nearer.
    At 11; 0.9 l gravity is 1e-9; 0.2 of ours.  And three ways of telling values apart give 550 to 3,700 noughts, not
    1,900"""
    d = [unrest(i) for i in (0, 1)]
    g = [math.exp(-2 * x) for x in d]
    ways = [ELL[0] / grain(0, 6.0) / 2, 2.2e61, 3.3e122]                            
        # grains to an e-fold of gravity; READ theirs
    n = [30 * math.log10(50 * ways[0]), 30 * math.log10(50 * ways[1]), 30 * math.log10(200 * ways[2])]
    if mut("two ways"):
        n = n[1:]
    return near(d[0], 10.5, .03) and near(d[1], .85, .05) and g[0] < 1e-8 and near(g[1], .18,
        .1) and 540 < n[0] < 570 and near(n[-1], 3745, .01)


def k15():
    """gravity's chance: 1/(sum of squared shares) is 7 (grain / own Planck length)^2, whatever the walls; the
    best grain holds
    (own Planck length / grain)^2"""
    f = lambda p: 16 / math.prod(range(p - 4, p)) if not mut("other wave") else 16 / math.prod(range(p - 3, p + 1))
    six, eight = f(6), f(8)                                                         
        # the sums of factor^-6, ^-8 over the hidden room
    chk = 16 / 6 * integral(lambda t: (t / (1 - t)) ** 3 * (1 - t) ** 6 / (1 - t) ** 2, 0, 1, 400)
    ok = near(six, 2 / 15) and near(chk, 2 / 15, 1e-9) and near(six ** 2 / eight / six, 7.0)
    best = sorted((LP / grain(i, m)) ** 2 for i in (0, 1) for m in WALL)
    return ok and near(best[3], 1.1e-17, .03) and near(best[2], 2.7e-18, .03) and near(best[1], 1.7e-20,
        .03) and near(best[0], 4.3e-21, .03)


def k16():
    """a share hangs on the ruler: stars by gravity 0.08 or 3e-15; the same fact without a share: 7 of 87; 82
    powers of ten"""
    top, low = (4e16, 3e19), (2e-71, 4e-63)
    a = [math.log10(120 / 1e-5) / math.log10(t / b) for t, b in zip(top, low)]
    b = [120 / t for t in top]
    if mut("no choice"):
        b = a
    return near(a[0], .081, .02) and near(a[1], .086, .02) and b[0] < 1e-14 and b[1] < 1e-17


def k17():
    """a closed sky filled with cold stuff and a push that fits: light goes round it just once from start to
    end, with hot stuff
    half round, however short the life"""
    cold = integral(lambda e: 1.0, 0, 2 * math.pi, 10)                                
        # a = m/2 (1 - cos e), e the light way
    m = 1e-6
    life = integral(lambda e: m / 2 * (1 - math.cos(e)), 0, 2 * math.pi, 200)
    return near(cold / (2 * math.pi), 1.0) and near(life, math.pi * m, 1e-9) and (life < 1e-5 if not mut("a least "
        "life") else life > math.pi)


def words():
    """the list of wordings against the seated pages: every new one is there, no old one is left; the map page
    says places
    where it means places, and never "empty" """
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    flat = lambda q: " ".join(open(os.path.join(here, q), encoding="utf-8").read().split())
    bad, n = [], 0
    for r in open(os.path.join(here, "CHECK-WORDS-872.tsv"), encoding="utf-8"):
        if r.startswith(("#", "file\t", "bulkmap")):
            continue
        f, _, old, new = r.rstrip("\n").split("\t")
        t = flat(f)
        n += 1
        for part in new.split(" [new line] "):
            if " ".join(part.split()) not in t:
                bad.append(part[:60])
        if old not in new and old in t:
            bad.append("still there: " + old[:50])
    page = re.sub(r"<script.*?</script>", "", flat("bulkmap.html"), flags=re.S)
    left = len(re.findall(r"81 regions|Tap a region|regions form a closed", page))
    return n, bad, left, len(re.findall(r"(?i)\bempty\b", page))


def k18():
    n, bad, left, no = words()
    return n > 25 and bad == [] and left == 0 and no == (0 if not mut("a word") else 1)


CHECKS = [k1, k2, k3, k4, k5, k6, k7, k8, k9, k10, k11, k12, k13, k14, k15, k16, k17, k18]
MUTANTS = {"no sides": k1, "strip bends": k2, "one hill": k3, "always pi": k4, "one brink": k5, "bare "
    "pushes": k6, "one order": k7, "nine bar all": k8,
           "heavy count": k9, "no long wave": k10, "other power": k11, "one law": k12, "no room": k13, "two ways": k14,
           "other wave": k15, "no choice": k16, "a least life": k17, "a word": k18}


def show():
    print("places, kinds, of four directions, kinds of "
        "those:", {n: spots(n) for n in ((1, 1, 1, 1), (2, 1, 1, 1), (3, 3, 3, 3))})
    print("kinds of sky by "
        "fate:", [len(sky_kinds(n)) for n in range(3, 8)], "brink:", [round(brink(n)[0], 3) for n in range(3, 8)])
    for k, a in SPAN.items():
        print(f"  {count_a(**a):>7,}  {k}")
    print(f"  {most():>7,}  the most: walls apart, three at the hilltop, a light field, a bulk hole's weight")
    print("E by order (plane, walls, push, "
        "jump):", {t: meet_join(frame(t)) for t in itertools.product((1, -1), repeat=4) if t[0] == 1})
    print("inside:", inside(), inside(False), "| total", f"{total():,}", "| orbits everywhere", f"{total(True):,}", "| "
        "nine families allowed",
          f"{total(light_families=True):,}", "| both", f"{total(True, True):,}", "| both, nothing "
          "folded", f"{total(True, True, 'none'):,}")
    print("crossings of its reach: hardly any stuff, cold, hot:", [round(crossings(k), 2) for k in ("hardly "
        "any", "cold, flat", "hot, flat")])
    print("heavier waves over the long one at 40 l: on the plane, at depth "
        "3:", heavy_waves(1.0, 40.0), heavy_waves(3.0, 40.0), 1 / 3200)
    print("bits over beats^2: still, cold, hot:", [round(widest(k), 2) for k in ("still", "cold", "hot")],
          "open with 0.1, 0.01, 0.001 of stuff:", ["%.3g" % widest("open", m) for m in (.1, .01, .001)])
    print("planes a side:", ["%.2e" % stack(i, SKIN[i]) for i in (0, 1)], "our gravity then "
        "x", ["%.2e" % louder(i, SKIN[i]) for i in (0, 1)],
          "| twenty skins apart:", ["%.1e" % stack(i, 20 * SKIN[i]) for i in (0, 1)])
    print("unlike planes must lie at", [round(unrest(i), 2) for i in (0, 1)], "l, gravity "
        "there", ["%.1e" % math.exp(-2 * unrest(i)) for i in (0, 1)])
    print("words:", words())


def main(argv):
    global MUT
    if "--selftest" in argv:
        bad = 0
        for f in CHECKS:
            ok = bool(f())
            bad += not ok
            print(f"{f.__name__:<4} {'ok' if ok else 'FAILS'}")
        print(f"{len(CHECKS) - bad} of {len(CHECKS)}")
        return bad
    if "--mutants" in argv:
        alive = 0
        for m, f in MUTANTS.items():
            MUT = m
            try:
                ok = bool(f())
            except Exception:
                ok = False
            MUT = ""
            alive += ok
            print(f"{m:<14} {'NOT caught' if ok else 'caught by ' + f.__name__}")
        print(f"{len(MUTANTS) - alive} of {len(MUTANTS)} caught")
        return alive
    show()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
