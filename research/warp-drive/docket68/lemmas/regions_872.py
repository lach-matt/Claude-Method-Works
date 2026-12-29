#!/usr/bin/env python3
"""regions_872.py -- item 872: how many kinds of universe (regions) are there, and how many could there be, by amounts?

A region is a stretch in the space of all amounts within which nothing changes its KIND.  A cut is a value at which some
quantity is exactly nought, turns its sign, or a thing stops or starts to be possible.  Three sorts of cut are kept
apart:
(a) of the universe itself, (b) of what is in it, (c) of what only our README asks.  (c) is listed and never counted.

The rulers of (a)
  four sheets   each hidden direction on one scale, s = gentler bend over steeper bend (847):
                0 OPEN (s = -1, no push there), 1 LEAN (-1 < s < 0), 2 SHARED (s = 0), 3 OWN (0 < s <= 1)
  sky           the four pushes squared against the bulk's one constant (short, fit, over), the space's own curve, stuff
                or none: worked out from Einstein's law for an even sky, with the energy conditions met on the way
  jump          can anything deeper be reached (CAN) or not (CANT)
  sign          two (694)
The rulers of (b): see B.  Laws that strike out combinations: LAWS_A, LAWS_B.

exact    : the four stretches of s; the kinds of sky; the counts; closure.   estimate or READ: some cuts of (b), see tsv.
choice   : which cuts to make at all.  The numbers count cuts, not universes.

python3 regions_872.py [--selftest | --mutants | --tsv | --json]      no argument: the counts of REGIONS-872.md
stdlib only; no file is read but the closure tool of the repository in one check (skipped if it isn't there).
"""
import importlib.util
import itertools
import json
import math
import os
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
TOOL = "/home/user/Claude-Method-Works/tools/cypher.py"
MUT = ""


def mut(name):
    return MUT == name


# ---- the scale of one hidden direction -------------------------------------------------------------------------------
OPEN, LEAN, SHARED, OWN = range(4)
HELD = {OPEN: "open", LEAN: "borrowed", SHARED: "shared", OWN: "own"}


def held(k_near, k_far):
    """the stretch of s from the two bends, each counted positive where the depth factor falls away from the place"""
    lo, hi = sorted((k_near, k_far))
    if lo + hi == 0:
        return OPEN                                              # no change of bend, so no push, so no sheet
    if lo + hi < 0:
        return None                                              # a push below nought: breaks the null condition (117)
    return LEAN if lo < 0 else SHARED if lo == 0 else OWN


def structures(alike=True):
    """how the four hidden directions are held: plane first, then the walls (sorted if they are alike)"""
    st = range(4)
    if alike and not mut("walls apart"):
        return [(p,) + w for p in st for w in itertools.combinations_with_replacement(st, 3)]
    return list(itertools.product(st, repeat=4))


# ---- the skies: Einstein's law for an even sky, any number of directions -------------------------------------------
def rung(rho, p, d):
    """the ladder of 686: 0 null broken, 1 energy below nought, 2 stiffer than light, 3 ordinary, 4 pushes; d
    space ways"""
    e = 1e-12 * (abs(rho) + abs(p) + 1e-300)
    if rho + p < -e:
        return 0
    if rho < -e:
        return 1
    if abs(p) > rho + e:
        return 2
    return 4 if (d - 2) * rho + d * p < -e else 3


def histories(sig, k, m, n, d, w):
    """H^2 = sig + m a^-n - k a^-2 : each stretch of sizes a with H^2 >= 0 is one history: (fate, rungs met)"""
    grid = [10 ** (x / 100) for x in range(-400, 401)]

    def h2(a):
        return sig + m * a ** -n - k * a ** -2

    def turn(yes, no):                                            
        # the size at which the sky turns, from the side that is
        for _ in range(60):
            mid = (yes + no) / 2
            yes, no = (mid, no) if h2(mid) >= 0 else (yes, mid)
        return yes
    f = [h2(a) for a in grid]
    out, i = [], 0
    while i < len(grid):
        if f[i] < 0:
            i += 1
            continue
        j = i
        while j + 1 < len(grid) and f[j + 1] >= 0:
            j += 1
        small, large = i == 0, j == len(grid) - 1
        fate = "for ever" if small and large else "falls in" if small else "turns back" if large else "shut in"
        met, ends = set(), []
        if not mut("coarse ends"):
            ends = ([] if small else [turn(grid[i], grid[i - 1])]) + ([] if large else [turn(grid[j], grid[j + 1])])
        for a in grid[i:j + 1] + ends:
            stuff = m * a ** -n
            if m and stuff < 1e-9:
                continue
            met.add(rung(sig + stuff, -sig + w * stuff, d))
        out.append((fate, frozenset(met)))
        i = j + 1
    return out


def brink(n):
    """a closed sky with a push over: the amount of stuff at which it can stand (its size there), H^2 = 0 and
    flat there"""
    a2 = (n - 2) / n                                              # from f = 0 and f' = 0
    return a2 ** 0.5, 2 / n * a2 ** ((n - 2) / 2)


_SKY = {}


def skies(D=4):
    if (D, MUT) not in _SKY:
        _SKY[(D, MUT)] = find_skies(D)
    return _SKY[(D, MUT)]


def find_skies(D):
    """all kinds of even sky in D directions (D - 1 of space).  key: (fit, stuff, curve, fate, rungs)"""
    d, found = D - 1, set()
    for sig in (-1, 0, 1):
        # no stuff: whatever the curve drawn, H^2 + k/a^2 = sig and a''/a = sig: one and the same space (exact)
        found.add((sig, 0, None, {-1: "stands, bent inward", 0: "stands", 1: "for ever"}[sig],
                   frozenset({rung(sig, -sig, d)})))
        if mut("empty curves"):
            found |= {(sig, 0, k, "?", frozenset()) for k in (-1, 1)}
        for n, w in ((D - 1, 0.0), (D, 1 / d)):                    # cold stuff, hot stuff
            a_c, m_c = brink(n)
            for k in (-1, 0, 1):
                for x in range(-30, 31):
                    m = 10 ** (x / 10)
                    if sig == 1 and k == 1 and abs(m / m_c - 1) < 1e-3:
                        continue
                    for fate, met in histories(sig, k, m, n, d, w):
                        if fate == "shut in":
                            continue
                        found.add((sig, 1, k, fate, met))
            found.add((1, 1, 1, "on the brink", frozenset({3})))
    if mut("flat only"):
        found = {s for s in found if s[2] in (None, 0)}
    return sorted(found, key=lambda s: (s[0], s[1], -9 if s[2] is None else s[2], s[3], sorted(s[4])))


# ---- (a): the universe itself --------------------------------------------------------------------------------------
CAN, CANT = 1, 0
LAWS_A = {
    "A1 no sheet, no push against the pull": lambda st, fit, jump: not (max(st) == OPEN and fit > -1),
    "A2 a sky over the fit can always jump": lambda st, fit, jump: not (fit == 1 and jump == CANT),
}


def lawful_a(st, fit, jump):
    if mut("no A1") and max(st) == OPEN:
        return LAWS_A["A2 a sky over the fit can always jump"](st, fit, jump)
    if mut("no A2"):
        return LAWS_A["A1 no sheet, no push against the pull"](st, fit, jump)
    return all(law(st, fit, jump) for law in LAWS_A.values())


def kinds_a(alike=True, sky=None, signs=2, four=False):
    """all lawful (structure, sky, jump, sign).  sky None: only short, fit, over; else the list from skies()"""
    out = []
    for st in structures(alike):
        if four and min(st) == OPEN:
            continue
        for s in (sky if sky is not None else (-1, 0, 1)):
            fit = s[0] if sky is not None else s
            for jump in (CANT, CAN):
                if lawful_a(st, fit, jump):
                    out += [(st, s, jump, g) for g in range(signs)]
    return out


def struck_a(alike=True, sky=None):
    """how many combinations each law of (a) strikes, one hand of the sign"""
    c = Counter()
    for st in structures(alike):
        for s in (sky if sky is not None else (-1, 0, 1)):
            fit = s[0] if sky is not None else s
            for jump in (CANT, CAN):
                for name, law in LAWS_A.items():
                    c[name] += not law(st, fit, jump)
    return c


def with_width_a(st, s, jump, sign):
    """no border: every amount may move a hair and the kind stays"""
    return all(x in (LEAN, OWN) for x in st) and s[0] != 0 and s[1] == 1 and s[2] != 0 and s[3] != "on the brink"


# ---- our bulk: the places it has ------------------------------------------------------------------------------------
def line(n, equal=False):
    """one hidden direction with n sheets: its 2n + 1 stretches, each (state, side).  n = 1: the top.  equal: two like
    sheets with an unbent strip between.  n = 3: a top with a weaker one on either side."""
    if n == 1:
        return [(OPEN, -1), (OWN, 0), (OPEN, 1)]
    if n == 2 and equal:
        return [(OPEN, -1), (SHARED, -1), ("strip", 0), (SHARED, 1), (OPEN, 1)]
    if n == 2:
        return [(OPEN, -1), (OWN, 0), (OPEN, 1), (LEAN, 1), (OPEN, 2)]
    if n == 3:
        return [(OPEN, -2), (LEAN, -1), (OPEN, -1), (OWN, 0), (OPEN, 1), (LEAN, 1), (OPEN, 2)]
    raise ValueError(n)


def places(planes=1, walls=1, equal=False):
    """every place of an arrangement at rest -> its kind by amounts: (structure, short / fit / over, sign of the plane's
    side).  A place on four sheets has our own fit, a hair over; the unbent strip between like planes on three walls
    fits;
    all others are bent inward (exact, 641)."""
    kinds = Counter()
    for p in line(planes, equal):
        for w in itertools.product(line(walls), repeat=3):
            strip = p[0] == "strip"
            st = (OPEN if strip else p[0],) + tuple(sorted(x[0] for x in w))
            onwalls = all(x != OPEN for x in st[1:])
            fit = 1 if min(st) > OPEN else 0 if strip and onwalls else -1
            kinds[(st, fit, (p[1] > 0) - (p[1] < 0))] += 1
    return kinds


# ---- (b): what is in it --------------------------------------------------------------------------------------------
# each ruler: name -> its stretches in order.  None: the question doesn't arise there.
B = {
    "light": ("free", "shut in"),
    "electron's rest energy": ("some", "none"),
    "electron's step against the proton's": ("the same", "another"),
    "who lasts alone": ("the proton", "both", "the neutron"),
    "in nuclei": ("some neutrons or protons go over", "all stay"),
    "nuclei of more than one": ("none", "but none of two", "a proton with a neutron holds", "two alike hold as well"),
    "families": ("one or two", "three to eight", "nine or more, all light"),
    "the mirror (a pole's angle)": ("kept", "broken"),
    "lines through its sky": ("none", "some"),
    "shells": ("with exceptions, as ours", "by the plain rule"),
}
BN = list(B)


def settle(b, four=True):
    """strike out by law: returns the state with the questions that don't arise set to None, or None if it can't be.
    four: the place has just four directions; in more no orbit stands (B8), so no atom"""
    light, mass, step, alone, stay, nuc, fam, mirror, lines, shells = b
    if fam == 2 and not mut("no B4"):                              # B4: colour isn't shut in, so no proton, no neutron
        return (light, mass, None, None, None, None, fam, mirror, lines, None)
    if mass == 1 and alone != 2 and not mut("no B3"):              # B3: no rest energies: light makes the proton heavier
        return None
    if stay == 1 and alone != 1 and not mut("no B5"):              # B5: if none can go over in nuclei, none can alone
        return None
    if nuc == 0:                                                   # B6: only single ones: nothing to go over in
        stay = None
    if light == 1 or mass == 1 or (not four and not mut("no B8")):  # B2, B3, B8: no orbits, so no atoms
        step = shells = None
    elif nuc == 0:                                                 # B6: at most one element: nothing to fill
        shells = None
        if alone == 2:                                             # and that one is gone too
            step = None
    return (light, mass, step, alone, stay, nuc, fam, mirror, lines, shells)


def light_shut(beta=1.0111331):
    """light's strength at which poles fill space, over ours: 1 / (4 pi beta), beta READ hep-lat/0503024 p. 8,
    on a grid"""
    return 137.036 / (4 * math.pi * beta)


def turns(life, period=1.5198e-16):
    """how often hydrogen's electron goes round in a life"""
    return life / period


def orbit_stands(D):
    """a small shake of a round orbit in D directions, pull ~ r^-(D-2): swings back only if 3 - (D - 2) > 0 (exact)"""
    return 3 - (D - 2) > 0


_KB = {}


def kinds_b(four=True):
    if (four, MUT) in _KB:
        return _KB[(four, MUT)]
    out = set()
    for b in itertools.product(*(range(len(B[n])) for n in BN)):
        s = settle(b, four)
        if s is not None:
            out.add(s)
    _KB[(four, MUT)] = sorted(out, key=lambda t: tuple(-1 if x is None else x for x in t))
    return _KB[(four, MUT)]


def count_ab(alike=True, four=False):
    """(a) and (b) together.  B1: no plane there, no light and no matter that light holds (676, 727): one kind each.
    B7: lines weigh, so a sky with lines has stuff."""
    sky, n = skies(), 0
    size = {f: (len(kinds_b(f)), sum(b[8] == 0 for b in kinds_b(f))) for f in (True, False)}
    for st, s, jump, sign in kinds_a(alike, sky, 2, four):
        if st[0] == OPEN and not mut("no B1"):
            n += 1
        else:
            n += size[min(st) > OPEN][0 if s[1] or mut("no B7") else 1]
    return n


# ---- the eleven studied positions ----------------------------------------------------------------------------------
def sky_of(sig, stuff, k, fate):
    got = [s for s in skies() if s[:4] == (sig, stuff, k, fate)]
    return max(got, key=lambda s: len(s[4]))


def studied():
    ours_a = ((OWN,) * 4, sky_of(1, 1, 0, "for ever"), CAN, 0)
    fits = ((OWN,) * 4, sky_of(0, 1, 0, "for ever"), CAN, 0)
    short = ((OWN,) * 4, sky_of(-1, 1, 0, "falls in"), CAN, 0)
    b = dict(zip(BN, (0, 0, 0, 0, 0, 2, 1, 0, 0, 0)))

    def with_(**kw):
        c = dict(b)
        c.update({n: v for n in BN for key, v in kw.items() if n.startswith(key.replace("_", " "))})
        return tuple(c[n] for n in BN)
    plain = with_()
    return {
        "x(n), ours": (ours_a, plain),
        "y(n)": (ours_a, plain), "e(n)": (ours_a, plain), "b(n)": (ours_a, plain),
        "z(n)": (ours_a, with_(who=1, in_nuclei=1)),
        "a(n)": (ours_a, with_(**{"electron's step": 1})),
        "c(n)": (ours_a[:3] + (1,), plain),
        "d(n), a bend of its own": (fits, plain),
        "2b as built": (short, plain), "2c as built": (short, with_(shells=1)), "2P as built": (short, plain),
    }


# which skies touch: the kinds drawn over two amounts, the push left over and the curve, for one unit of stuff; and the
# same with the stuff going to nought.  F(its), S(hort), O(ver); 0 empty, o(pen), f(lat), c(losed); for closed ones
# the fate
LINKS = ("S0-So S0-F0 F0-O0 F0-Fo F0-Ff O0-Oo O0-Of O0-turns So-Sf So-Fo Sf-Sc2 Sc2-Sc3 Sc3-Fc Sf-Ff Ff-Fo Ff-Fc Ff-Of "
         "Ff-brink Fo-Oo Fc-falls falls-brink brink-ever brink-turns ever-Of Of-Oo").split()


def tag(s):
    """a short name for a kind of sky"""
    t = "SFO"[s[0] + 1]
    if not s[1]:
        return t + "0"
    if s[2] == 1 and s[0] == 1:
        return {"falls in": "falls", "for ever": "ever", "on the brink": "brink", "turns back": "turns"}[s[3]]
    return t + "ofc"[s[2] + 1] + (str(min(s[4])) if t == "S" and s[2] == 1 else "")


def distances():
    """cuts between any two skies"""
    near = defaultdict(set)
    for a, b in (x.split("-") for x in LINKS if not (mut("a link less") and x == "Fo-Oo")):
        near[a].add(b)
        near[b].add(a)
    out = {}
    for a in near:
        seen, front, n = {a: 0}, [a], 0
        while front:
            n += 1
            front = [y for y in {z for x in front for z in near[x]} if y not in seen]
            seen.update((y, n) for y in front)
        out.update({(a, b): d for b, d in seen.items()})
    return out


_DIST = {}


def dist():
    if MUT not in _DIST:
        _DIST[MUT] = distances()
    return _DIST[MUT]


def sky_steps(s, t):
    return dist()[tag(s), tag(t)]


def round_the_plane(points=2000):
    """walk once round the origin of (push left over, curve) with one unit of cold stuff; the kinds in the order met"""
    order = []
    for i in range(points):
        x = 2 * math.pi * (i + 0.5) / points
        lam, kap = math.cos(x), -math.sin(x)
        size = math.sqrt(abs(kap / lam))
        m = 1 / abs(lam) / size ** 3
        sig, k = (1 if lam > 0 else -1), (1 if kap > 0 else -1)
        if sig == 1 and k == 1:
            name = "ever" if m > brink(3)[1] else "falls"
        elif sig == -1 and k == 1:
            name = "Sc2" if m > 2 else "Sc3"
        else:
            name = ("O" if sig == 1 else "S") + "o"
        if not order or order[-1] != name:
            order.append(name)
    return order


def steps(u, v):
    (ua, ba), (va, bb) = u, v
    return steps_a(ua, va) + steps_b(ba, bb)


def steps_a(u, v):
    return (sum(abs(x - y) for x, y in zip(u[0], v[0])) + sky_steps(u[1], v[1]) + (u[2] != v[2]) + (u[3] != v[3]))


def steps_b(u, v):
    """cuts between, on the rulers whose question arises on both sides"""
    return sum(abs(x - y) for x, y in zip(u, v) if x is not None and y is not None)


NOB = (None,) * len(BN)


def everything():
    """every lawful kind of (a) and (b), one by one"""
    bk = {f: kinds_b(f) for f in (True, False)}
    for a in kinds_a(True, skies(), 2):
        if a[0][0] == OPEN:
            yield a, NOB
        else:
            for b in bk[min(a[0]) > OPEN]:
                if a[1][1] or not b[8]:
                    yield a, b


def lawful(u):
    a, b = u
    st, s, jump, sign = a
    if s not in skies() or not lawful_a(st, s[0], jump) or tuple(sorted(st[1:])) != st[1:]:
        return False
    if st[0] == OPEN:
        return b == NOB
    return b in kinds_b(min(st) > OPEN) and (s[1] == 1 or not b[8])


def beside_a(a, sky):
    """the kinds of (a) one cut away"""
    st, s, jump, sign = a
    out = {(st, s, jump, 1 - sign), (st, s, 1 - jump, sign)} | {(st, t, jump, sign) for t in sky if sky_steps(s, t) == 1}
    for i in range(4):
        for x in (st[i] - 1, st[i] + 1):
            if 0 <= x <= 3:
                w = st[:i] + (x,) + st[i + 1:]
                out.add((w[:1] + tuple(sorted(w[1:])), s, jump, sign))
    return {k for k in out if lawful_a(k[0], k[1][0], k[2])}


def neighbours(u):
    """the regions one cut away from u (u on a plane, four directions)"""
    a, b = u
    out = [(k, b) for k in beside_a(a, skies()) if k[0][0] != OPEN]
    return out + [(a, c) for c in kinds_b() if steps_b(b, c) == 1 and (a[1][1] or not c[8])]


def untouched():
    """stretches of each ruler in which none of the eleven lies"""
    st = studied().values()
    out = {}
    out["the plane's direction"] = [HELD[i] for i in range(4) if all(a[0][0] != i for a, b in st)]
    out["the walls' directions"] = [HELD[i] for i in range(4) if all(i not in a[0][1:] for a, b in st)]
    seen = {a[1] for a, b in st}
    out["sky"] = [s for s in skies() if s not in seen]
    out["jump"] = ["can't"] if all(a[2] == CAN for a, b in st) else []
    for i, n in enumerate(BN):
        out[n] = [B[n][v] for v in range(len(B[n])) if all(b[i] != v for a, b in st)]
    return out


PICKS = (
    ("the open rooms: eight directions, no sheet", ((OPEN,) * 4, (-1, 0, None, "stands, bent inward"), CAN, 0), NOB),
    ("five directions that fly apart: walls and no plane", ((OPEN, OWN, OWN, OWN), (1, 1, -1, "for ever"), CAN, 1), NOB),
    ("the borrower that turns back: no beginning", ((LEAN,) * 4, (1, 1, 1, "turns back"), CAN, 1),
     (0, 0, 0, 0, 0, 1, 0, 1, 0, 0)),
    ("the neutron world", ((SHARED, OWN, OWN, OWN), (0, 1, 1, "falls "
        "in"), CANT, 0), (0, 0, None, 2, None, 0, 0, 1, 0, None)),
    ("light shut in, colour loose", ((SHARED, LEAN, LEAN, OWN), (0, 1, -1, "for ever"), CANT, 1),
     (1, 1, None, None, None, None, 2, 1, 1, None)),
)


def picks():
    """five hand-picked regions far from all studied ones: lawful?  steps to the nearest studied one, to one another"""
    out = []
    for name, (st, key, jump, sign), b in PICKS:
        out.append((name, ((st, sky_of(*key), jump, sign), b)))
    st = list(studied().values())
    return [(n, u, lawful(u), min(steps(u, v) for v in st), min(steps(u, w) for m, w in out if m != n)) for n, u in out]


def farthest():
    """the most steps that any region is from its nearest studied one"""
    st = list(studied().values())
    bk = {f: {tuple(steps_b(b, v[1]) for v in st) + (b[8],) for b in kinds_b(f)} for f in (True, False)}
    best = 0
    for a in kinds_a(True, skies(), 2):
        da = [steps_a(a, v[0]) for v in st]
        if a[0][0] == OPEN:
            best = max(best, min(da))
        else:
            best = max(best, max(min(x + y for x, y in zip(da, b)) for b in bk[min(a[0]) > OPEN] if a[1][1] or not
                b[-1]))
    return best


def atoms():
    """how many kinds hold: any atom; hydrogen's like; none.  one hand of the count: kinds, not a chance"""
    c = Counter()
    for a, b in everything():
        whole = b[2] is not None
        c["atoms" if whole else "none"] += 1
        c["hydrogen"] += whole and b[2] == 0 and (b[3] != 2)
    return c


# ---- closure, the Method's own test --------------------------------------------------------------------------------
def closing(cells):
    """close under coordinatewise meet and join; E = how many more are asked for"""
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
    return s - set(cells)


def frame(other_bulks=False):
    """(a) as an index: four held states, the fit, the jump.  The sign has no order, nor have two fates of one sky"""
    return sorted(st + (fit + 1, jump) for st in structures() for fit in (-1, 0, 1) for jump in (CANT, CAN)
                  if (lawful_a(st, fit, jump) or (other_bulks and not (fit == 1 and jump == CANT))))


# ---- laws used, numbers --------------------------------------------------------------------------------------------
def net(kappa2, bends):
    """the pull that is left on a place held by sheets of these bends: over nought bent inward, nought flat,
    under: grows"""
    return kappa2 - sum(b * b for b in bends)


def life_over_reach(h):
    """a push short by h (h < 0): a falling sky's life over the time that light needs for its reach"""
    return math.pi / math.sqrt(-2 * h - h * h)


def alone(delta, me, mnu):
    """who lasts alone: neutron less proton, against the electron's rest energy plus or less the neutrino's"""
    return 0 if delta > me + mnu else 2 if delta < me - mnu else 1


def colour_shut(families):
    return 11 - 2 / 3 * (2 * families) > 0


def phases(families):
    """turns of the quark mixing that no choice of name takes away"""
    return (families - 1) * (families - 2) // 2


# ---- the table -----------------------------------------------------------------------------------------------------
HEAD = ("ruler", "whose", "smooth_or_steps", "range_to_both_edges", "cuts_and_what_changes", "sort", "law",
        "how_sure", "where_the_eleven_lie", "source")
OW, BU, TI = "its own", "the bulk's, one for all", "tied"
ROWS = [
    ("how its plane holds gravity, s", OW, "smooth", "-1 (no push, no plane) to 1 (sides alike)",
     "-1 open | -1..0 borrowed | 0 shared with an equal | 0..1 own", "a", "bends either side of a sheet", "exact",
     "own; d(n) by depth borrowed; c(n) beside us and we with it shared", "EDGES-845 8; SLOPE-839; BULKMAP-845 4"),
    ("the same for each of three walls, s1 s2 s3", OW, "smooth, three", "-1 to 1 each", "the same four stretches", "a",
     "the same", "exact; that a leaning wall stands when shaken isn't worked", "own", "NEIGHBOURS-788; MAPAUDIT-845 2"),
    ("its push over the fit, h", OW, "smooth", "-1 (no push) to the bulk's grain",
     "<0 short | 0 fits | >0 over", "a", "four pushes squared against the bulk's constant", "exact",
     "x, y, e, z, a, b, c over by a hair; d fits; 2b 2c 2P short", "EDGES-845 5; CHECK-FLUX-839 1"),
    ("its space's own curve", OW, "smooth", "closed as small as the grain, to open", "closed | flat | open", "a",
     "Einstein's law for an even sky", "exact; ours flat to some 2 in 1,000 (recalled)", "taken flat",
     "NOT ON THE MAP; here"),
    ("how much stuff: matter, light, heat", OW, "smooth", "none to the grain's worth",
     "none | some; in a closed sky with a push over: falls or turns back | brink | for ever", "a",
     "the same; brink at 0.385 (cold) of (its sky)^3", "exact", "some", "BULKMAP-845 1 names it without a line"),
    ("energy conditions met in its life", TI, "steps", "rungs 0 to 4", "follow from push, stuff, curve", "a",
     "the ladder of 686", "exact: no ruler more", "3 then 4; short: 3 then 2", "CONDITIONS-686; here"),
    ("can it jump", "its own field, or the bulk's lightest wall", "smooth", "lightest wall over 0.0044; 0.19 of the "
        "least, by 729's law (912)",
     "under the least: can | from it on: can't; over the fit always", "a", "bubbles with gravity (729)",
     "exact for thin walls; over the fit recalled", "taken: all can", "LAW-729 6; CHECK-EDGES-845 1; AXIS-866 2"),
    ("sign", OW, "two", "two", "each a cell of its own", "a", "M, 694", "M's ruling", "c turned, the rest ours", "694"),
    ("own gravity, g (with it Planck length, light by the beat, what energy counts, depth)", OW, "smooth",
     "nought (open) to 1.1e16..4.5e16; 7e18..2.8e19", "none between the edges", "a: edges only",
     "product of four bends", "exact", "1; d half; 2b 2c 2P twice", "EDGES-845 4, 5"),
    ("reach against the bulk's grain", TI + " to g", "smooth", "2 grains to no end",
     "some 10 grains: a sharp shape | a blur", "a, washed", "gravity's own unrest", "READ, a choice where", "sharp",
     "BULKMAP-845 2, 9"),
    ("reach against its sky", TI + " to h", "smooth", "any", "h = 0.414: gravity settles to four directions | doesn't",
     "a, washed", "reach = c over growth", "exact number, a choice as a cut", "settles", "EDGES-845.tsv; here"),
    ("which sheet pushes hardest", TI + " to g", "smooth", "a wall 2e16 to 5e19 times as hard, to the plane harder",
     "all four alike: gravity opens by five directions first | by eight at once | by seven", "a, washed",
     "order of the reaches", "exact at equality, a choice as a cut", "walls harder", "CHECK-CHANCE-852 3"),
    ("life against its own size", TI + " to h", "smooth", "pi with hardly any stuff, 2.1 with cold stuff, 1.6 with "
        "light; a closed sky any", "none", "none",
     "a falling sky", "exact", "-", "here"),
    ("bulk's constant", BU, "smooth", "over nought here; nought or under it: another bulk", "sign", "another bulk",
     "641, 702", "exact", "one", "PULL-641; CELLS-702"),
    ("bulk's gravity, light speed, Planck's constant, beat, number of directions", BU, "-", "one", "-", "another bulk",
     "702, 803, 814", "exact for a bulk at rest", "one", "HBAR-803; BEAT-814"),
    ("bulk's magnetic filling, x", BU, "smooth", "-1 (gravity nought) up", "none; moves g", "another bulk",
     "g = root of 1 + x", "exact, no figure for ours", "one", "CHECK-EDGES-845 4; FLUX-839"),
    ("kinds of force, and kinds of pole", BU, "steps", "ours three", "-", "another bulk", "843", "READ", "one",
     "AXIS-866 3"),
    ("729's whole number", "steps the bulk's constant", "steps", "1 to 9 times ours over N",
     "none: each step another cell of one kind", "none", "729: ties push, gravity, light", "assumed whole", "-",
     "LAW-729 1, 4"),
    ("light's strength", OW + ", or by 729", "smooth", "nought to 9 times ours (READ)",
     "some 11 times ours at the grain, if poles are light: free | shut in", "b", "poles fill space",
     "READ hep-lat/0503024 p. 8, on a grid; past our bulk's top", "0.2 to 1: free, all one kind", "FLUX-839; here"),
    ("Higgs's value: electron's rest energy", OW, "smooth", "nought up", "nought: no atoms, forces of the weak kind "
        "long",
     "b", "size of an orbit goes as 1 over it", "exact", "some", "AXIS-866 2, 4; CHECK-AXIS-866 0.4"),
    ("electron's step against the proton's", OW, "steps", "any simple part", "the same: hydrogen | another: none", "b",
     "a whole atom has no charge", "exact", "a another", "POSITIONS-691 4; HBAR-803 0.6"),
    ("neutron less proton, against electron and neutrino", OW, "smooth", "1.293 MeV here; either way",
     "over e + nu: proton alone lasts | between: both | under e - nu: neutron lasts, hydrogen goes", "b",
     "a decay must pay for what it sends out", "exact; READ 0712.2968 p. 15, astro-ph/9909295 p. 16",
     "z both; the rest the proton", "NEUTRON-866; here"),
    ("neutrinos' weight", OW + ", by a tie or an edge", "smooth", "under 4.5e-7 MeV to 33 and on",
     "33 MeV: all neutrons and protons stay in nuclei", "b", "the same", "computed; other half not seen", "z over",
     "NEUTRON-866; REGION-869"),
    ("strong force with the light quarks: nuclei", OW, "smooth", "0.9 to 1.06 is where the cuts lie",
     "0.90: none | 0.95: none of two | a proton with a neutron | 1.06: two alike", "b", "a pair is held or not",
     "estimate; READ 0712.2968 pp. 11, 18", "a proton with a neutron", "AXIS-866 7; REGION-869"),
    ("do orbits stand: planets, electrons", TI + " to how many directions", "steps", "4 to 8 directions",
     "four: yes | more: none", "b", "a small shake of a round orbit, pull as 1 over r^(directions - 2)", "exact",
     "yes", "here; an old result"),
    ("families", OW + "? the bulk's?", "steps", "1 up", "1, 2 | 3 to 8 | 9 light ones: colour no longer shut in", "b",
     "11 - 2/3 x kinds of quark; (f-1)(f-2)/2 turns", "exact at one round; the turns exact", "three", "here"),
    ("a pole's angle", OW, "smooth, closed", "one turn", "nought or half: mirror kept | else broken", "b",
     "mirror", "exact", "not known", "CHECK-EDGES-845 4; TURN-788"),
    ("lines through its own sky", OW, "smooth", "none to 3e42; 2e38 a square metre", "none | some: one way singled out",
     "b", "lines weigh and point", "exact", "none", "CHECK-EDGES-845 4"),
    ("law of shells", OW, "two", "two", "exceptions | none", "b", "219", "M's", "2c none", "219 to 229"),
    ("gravity against light and heat: stars", TI + " to g", "smooth", "g 1e-5 to 40 or 120", "too weak | burn | none",
     "b, washed", "heat of a clump", "estimate, READ", "burn, if they last", "EDGES-845 10"),
    ("how many elements last", TI + " to light and the strong force", "steps", "360 at 0.2, 120 at 0.65, 82 of 90 here",
     "none: one more or less is no new kind", "none", "drop law", "computed", "82 to 360", "TABLES-689"),
    ("the Higgs's own pull, the top quark", OW, "smooth", "-", "gives the jump of its own", "a, by the jump",
     "how long empty space lasts", "READ 1707.08124", "ours can", "AXIS-866 2"),
    ("fourteen more of the 26: heavy kinds, angles", OW, "smooth", "-", "none known", "none", "-", "recalled", "ours",
     "AXIS-866 2"),
    ("sides alike to 0.91, 0.67, 0.48", OW, "smooth", "-", "the one hole stays between the planes", "c",
     "830 to 832", "computed", "-", "BULKMAP-845 4"),
    ("a plane like ours to 1 in 1e11; 1e14", OW, "smooth", "-", "our dark energy isn't upset", "c", "769", "exact", "c",
     "BULKMAP-815 0.6"),
    ("hydrogen, 82 elements, warmth, names", OW, "-", "-", "a body can be built as written", "c", "438, 691", "computed",
     "x, d, c turned", "POSITIONS-691 7"),
    ("galaxies: under 100 times our dark energy; stars and chemistry", OW, "smooth", "-", "someone could ask", "c",
     "642, 643", "READ", "-", "BULKMAP-845 5"),
]


def write_tsv(path):
    with open(path, "w") as f:
        f.write("# REGIONS-872.tsv -- item 872: every ruler, its cuts, the law, how sure (sort a: the universe itself; "
            "b: "
                "what is in it; c: only our README; washed: a border without a sharp line)\n")
        f.write("\t".join(HEAD) + "\n")
        for r in ROWS:
            assert len(r) == len(HEAD), r[0]
            f.write("\t".join(r) + "\n")


def tally():
    """how many rulers of each sort"""
    c = Counter(r[5].split(",")[0].split(":")[0] for r in ROWS)
    own = sum(r[1].startswith(OW) and r[5] != "c" for r in ROWS)
    return c, own


# ---- all numbers in one place --------------------------------------------------------------------------------------
def numbers():
    sky = skies()
    n = {}
    n["ways to be held: walls alike, told apart"] = (len(structures()), len(structures(False)))
    n["of four directions"] = (sum(min(s) > OPEN for s in structures()), sum(min(s) > OPEN for s in structures(False)))
    n["skies; histories of conditions"] = (len(sky), len({s[4] for s in sky}))
    n["held x push"] = tuple(sum(max(st) > OPEN or f == -1 for st in structures(a) for f in (-1, 0, 1)) for a in (1, 0))
    n["+ jump"] = tuple(len(kinds_a(a, None, 1)) for a in (True, False))
    n["+ sign"] = tuple(len(kinds_a(a, None, 2)) for a in (True, False))
    n["(a) whole: with the sky"] = tuple(len(kinds_a(a, sky, 2)) for a in (True, False))
    n["(a), four directions"] = tuple(len(kinds_a(a, sky, 2, True)) for a in (True, False))
    n["(a), with width"] = tuple(sum(with_width_a(*k) for k in kinds_a(a, sky, 2)) for a in (True, False))
    n["(b) alone"] = (len(kinds_b()), sum(b[0] == 0 for b in kinds_b()))
    n["(a) and (b)"] = tuple(count_ab(a) for a in (True, False))
    n["(a) and (b), four directions"] = tuple(count_ab(a, True) for a in (True, False))
    return n


def show():
    for k, v in numbers().items():
        print(f"{k:42s} {v[0]:>12,} {v[1]:>12,}")
    print("struck by (a):", dict(struck_a(True, skies())))
    print("\nskies:")
    for s in skies():
        print("  ", {-1: "short", 0: "fits", 1: "over"}[s[0]], "stuff" if s[1] else "empty",
              {None: "-", -1: "open", 0: "flat", 1: "closed"}[s[2]], s[3], sorted(s[4]))
    print("\nour bulk:")
    for name, arg in (("638: one plane, three walls", (1, 1)), ("with position n's plane", (2, 1, True)),
                      ("a neighbour on every side", (3, 3))):
        pl = places(*arg)
        print(f"  {name}: {sum(pl.values())} places, {len({k[:2] for k in pl})} kinds, {len(pl)} with the side, "
              f"{sum(v for k, v in pl.items() if min(k[0]) > OPEN)} places of four directions in "
              f"{len({k[:2] for k in pl if min(k[0]) > OPEN})} kinds")
    print("\nstudied:", len(set(studied().values())), "regions of (a)+(b),",
          len({a for a, b in studied().values()}), "of (a)")
    for k, v in studied().items():
        print("  ", k, v[0][0], v[0][1][:4], v[0][2:], v[1])
    us = studied()["x(n), ours"]
    print("regions one cut away from ours:", len(neighbours(us)))
    for v in neighbours(us):
        print("   ", diff(us, v))
    print("untouched stretches:")
    for k, v in untouched().items():
        print("  ", k, [x if isinstance(x, str) else x[:4] for x in v])
    print("farthest from all studied:", farthest(), "steps")
    for n, u, ok, d, e in picks():
        print("  ", ok, d, e, n, "::", words(u))
    print("kinds with atoms:", dict(atoms()))
    print("E of the frame:", len(frame()), "cells,", sorted(closing(frame())), "; with other bulks:",
          len(frame(True)), len(closing(frame(True))))
    print("rulers by sort:", tally())


def words(u):
    (st, s, j, g), b = u
    t = [f"plane {HELD[st[0]]}, walls " + ", ".join(HELD[x] for x in st[1:]),
         {-1: "short", 0: "fits", 1: "over"}[s[0]] + (" empty" if not s[1] else " "
             "" + {-1: "open", 0: "flat", 1: "closed"}[s[2]])
         + " " + s[3], "can jump" if j else "can't jump", "sign " + "+-"[g]]
    return "; ".join(t + [f"{n}: {B[n][v]}" for n, v in zip(BN, b) if v is not None])


def diff(u, v):
    a, b = words(u).split("; "), words(v).split("; ")
    return " | ".join(x for x in b if x not in a) or "?"


def write_json(path):
    st = studied()
    data = {
        "item": 872, "counts": {k: list(v) for k, v in numbers().items()},
        "held": {"order": [HELD[i] for i in range(4)], "s": ["-1", "-1 to 0", "0", "0 to 1"]},
        "skies": [{"push": {-1: "short", 0: "fits", 1: "over"}[s[0]], "stuff": bool(s[1]),
                   "curve": {None: None, -1: "open", 0: "flat", 1: "closed"}[s[2]], "fate": s[3],
                   "rungs": sorted(s[4])} for s in skies()],
        "frame": [{"plane": HELD[p], "walls": [HELD[x] for x in w], "directions": 4 + (p == OPEN) + sum(x == OPEN for
            x in w),
                   "in_638": sum(v for k, v in places().items() if k[0] == (p,) + tuple(w)),
                   "in_638_with_n": sum(v for k, v in places(2, 1, True).items() if k[0] == (p,) + tuple(w)),
                   "in_3_3_3_3": sum(v for k, v in places(3, 3).items() if k[0] == (p,) + tuple(w))}
                  for p, *w in structures()],
        "inside": {n: list(B[n]) for n in BN},
        "studied": {k: {"held": [HELD[x] for x in a[0]], "sky": list(a[1][:4]), "jump": bool(a[2]), "sign": a[3],
                        "inside": dict(zip(BN, b))} for k, (a, b) in st.items()},
        "untouched": {k: [x if isinstance(x, str) else list(x[:4]) for x in v] for k, v in untouched().items()},
        "farthest_steps": farthest(),
        "five": [{"name": n, "steps_to_the_nearest_studied": d, "words": words(u)} for n, u, ok, d, e in picks()],
        "beside_ours": [diff(st["x(n), ours"], v) for v in neighbours(st["x(n), ours"])],
        "rulers": [dict(zip(HEAD, r)) for r in ROWS],
    }
    with open(path, "w") as f:
        json.dump(data, f, indent=1, ensure_ascii=False)


# ---- checks --------------------------------------------------------------------------------------------------------
def checks():
    out = []

    def ck(name, ok):
        out.append((name, bool(ok)))
    # r1 the scale: four stretches and no more; a push below nought is outside
    got = {held(a, b) for a in range(-3, 4) for b in range(-3, 4)}
    ck("r1 four stretches of s, and one that 117 bars", got == {OPEN, LEAN, SHARED, OWN, None}
       and held(-1, 1) == OPEN and held(1, 1) == OWN and held(0, 2) == SHARED and held(-1, 2) == LEAN)
    # r2 ways to be held: 4 x 20 and 4^4; of four directions 3 x 10 and 3^4
    ck("r2 80 and 256; 30 and 81", (len(structures()), len(structures(False))) == (4 * math.comb(6, 3), 256)
       and sum(min(s) > OPEN for s in structures()) == 3 * math.comb(5, 3)
       and sum(min(s) > OPEN for s in structures(False)) == 3 ** 4)
    # r3 the skies: the same kinds in 4 to 8 directions; 16; conditions met
    key = [[(s[0], s[1], s[2], s[3], tuple(sorted(s[4]))) for s in skies(D)] for D in range(4, 9)]
    ck("r3 16 kinds of sky, alike in 4 to 8 directions", len(key[0]) == 16 and all(k == key[0] for k in key))
    # r4 no stuff: one space for each push, whatever the curve: H^2 + k/a^2 and a''/a are sig everywhere
    ok = True
    for sig, k, a, da, dda in ((-1, -1, math.sin, math.cos, lambda t: -math.sin(t)),
                               (0, -1, lambda t: t, lambda t: 1.0, lambda t: 0.0),
                               (1, 1, math.cosh, math.sinh, math.cosh), (1, -1, math.sinh, math.cosh, math.sinh),
                               (1, 0, math.exp, math.exp, math.exp)):
        for t in (0.01, 0.3, 1.1, 2.0):
            ok &= abs((da(t) ** 2 + k) / a(t) ** 2 - sig) < 1e-9 and abs(dda(t) / a(t) - sig) < 1e-9
    ck("r4 an empty sky has no curve of its own; a short one doesn't fall in, it stands", ok
       and sum(s[1] == 0 for s in skies()) == 3)
    # r5 the brink by its own road: smallest top of the hill; just less falls or turns back, just more goes on
    ok = True
    for n in (3, 4, 5, 7):
        a_c, m_c = brink(n)
        ok &= abs(1 + m_c * a_c ** -n - a_c ** -2) < 1e-12 and abs(-n * m_c * a_c ** -n + 2 * a_c ** -2) < 1e-12
        lo = {h[0] for h in histories(1, 1, m_c * 0.9, n, 3, 0.0)}
        hi = {h[0] for h in histories(1, 1, m_c * 1.1, n, 3, 0.0)}
        ok &= lo == {"falls in", "turns back"} and hi == {"for ever"}
    ck("r5 one amount, two histories, under the brink; 0.385 for cold stuff", ok and abs(brink(3)[1] - 0.3849) < 1e-4)
    # r6 the conditions follow from push, stuff, curve; ours 3 then 4; six histories
    s = {x[:4]: x[4] for x in skies() if not (x[0] == -1 and x[2] == 1)}
    ck("r6 conditions are no ruler more", len(s) == 14 and s[(1, 1, 0, "for ever")] == {3, 4}
       and s[(-1, 1, 0, "falls in")] == {2, 3} and s[(-1, 1, -1, "falls in")] == {1, 2, 3}
       and s[(1, 1, 1, "turns back")] == {4} and all(0 not in x for x in s.values()))
    # r7 (a) counted by enumeration against the formula
    S, nsk = len(structures()), Counter(x[0] for x in skies())
    form = lambda n: 2 * ((n - 1) * (2 * nsk[-1] + 2 * nsk[0] + nsk[1]) + 2 * nsk[-1])
    ck("r7 (a) whole by two roads", len(kinds_a(True, skies(), 2)) == form(S) == 3970
       and len(kinds_a(False, skies(), 2)) == form(256) == 12770 and len(kinds_a(True, None, 2)) == 794)
    ck("r7b a law by itself strikes what it should", struck_a() == {"A1 no sheet, no push against the pull": 4,
       "A2 a sky over the fit can always jump": 80})
    # r8 our bulk: 81 places, 8 kinds, 12 with the side, one of four directions
    p = places()
    ck("r8 81 places are 8 kinds, 12 with the side", sum(p.values()) == 81 and len({k[:2] for k in p}) == 8
       and len(p) == 12 and sum(v for k, v in p.items() if min(k[0]) > OPEN) == 1)
    q = places(2, 1, True)
    ck("r8b with n's plane 135 places", sum(q.values()) == 135 and len({k[:2] for k in q}) == 9
       and sum(v for k, v in q.items() if min(k[0]) > OPEN) == 2)
    r = places(3, 3)
    ck("r8c 2,401 places, 30 kinds, 81 of four directions in "
        "8", sum(r.values()) == 2401 and len({k[:2] for k in r}) == 30
       and sum(v for k, v in r.items() if min(k[0]) > OPEN) == 81
       and len({k[:2] for k in r if min(k[0]) > OPEN}) == 8)
    # r9 the pull that is left: one rule for every place
    k2, b = 4.0, (0.5, 1.0, 1.2, 1.1)
    ck("r9 four pushes on the ball fit; fewer are bent inward", abs(net(sum(x * x for x in b), b)) < 1e-12
       and all(net(sum(x * x for x in b), c) > 0 for r_ in range(4) for c in itertools.combinations(b, r_))
       and net(k2, ()) > 0)
    # r10 with hardly any stuff light crosses the reach of a falling sky pi times (with stuff fewer:
    # CHECK-COUNTS-872.md, k4)
    ck("r10 pi crossings or more with hardly any stuff", abs(life_over_reach(-1) - math.pi) < 1e-12
       and all(life_over_reach(-x / 1000) >= math.pi - 1e-9 for x in range(1, 1001)))
    # r11 a sky as wide as the reach: h = root 2 less 1
    h = math.sqrt(2) - 1
    ck("r11 0.414", abs(2 * h + h * h - 1) < 1e-12)
    # r12 (b): who lasts alone; ours, z(n), a neutron world
    ck("r12 proton alone here, both in z(n), the neutron if quarks turn round", alone(1.293, .511, 4.5e-7) == 0
       and alone(1.293, .511, 33) == 1 and alone(-0.6, .511, 0) == 2 and alone(0.3, .511, 1e-7) == 2)
    ck("r13 colour shut in up to eight families; a turn from three on", [f for f in range(1, 12) if colour_shut(f)]
       == list(range(1, 9)) and [phases(f) for f in (1, 2, 3, 4)] == [0, 0, 1, 3])
    bk = kinds_b()
    ck("r14 (b) laws hold in every kind", all(b[1] == 0 or b[6] == 2 or b[3] == 2 for b in bk)
       and all(b[4] != 1 or b[3] == 1 for b in bk) and all(b[6] != 2 or b[5] is None for b in bk))
    one = 3 + (1 + 2 + 1) * 3                                       
        # who lasts, what stays, nuclei: electron with rest energy
    bare = 1 + 3                                                     # without: the neutron world only
    shut, free = one + bare, (2 * 2 + 1) + (1 + 2 + 1) * 3 * 4 + bare  # no orbits; orbits, with step and shells
    ck("r14b (b) by hand: 624, and 320 where no orbit stands", len(bk) == 8 * (shut + free) + 16 == 624
       and len(kinds_b(False)) == 8 * 2 * shut + 16 == 320 and [orbit_stands(D) for D in range(4, 9)] == [True] +
           [False] * 4)
    # r15 (a)+(b) counted one by one against the sum
    n = sum(1 for _ in everything())
    f4, f5 = 2 * (20 * 624 + 5 * 312), 2 * (20 * 320 + 5 * 160)
    ck("r15 (a) and (b) by three roads", n == count_ab() == 30 * f4 + 30 * f5 + 970 == 1275370
       and count_ab(True, True) == 30 * f4 == 842400 and count_ab(False) == 81 * f4 + 111 * f5 + 3170)
    # r16 the studied ones: eleven names, how many regions; y, e, b are ours by kind
    st = studied()
    ck("r16 eleven names, seven regions", len(st) == 11 and len(set(st.values())) == 7
       and st["e(n)"] == st["x(n), ours"] and len({a for a, b in st.values()}) == 4)
    ck("r17 each studied one is among the lawful, and so are the five", all(lawful(v) for v in st.values())
       and all(p[2] for p in picks()) and min(min(p[3], p[4]) for p in picks()) >= 4)
    # r18 closure: E = 3, all three ask for a push where there is no sheet; other bulks close it
    e = closing(frame())
    ck("r18 E = 3; nought with other bulks", len(e) == 3 and all(x[:4] == (0, 0, 0, 0) and x[4] > 0 for x in e)
       and not closing(frame(True)) and len(frame(True)) == 400)
    if os.path.exists(TOOL):
        spec = importlib.util.spec_from_file_location("cypher_872", TOOL)
        mod = importlib.util.module_from_spec(spec)
        sys.modules["cypher_872"] = mod
        spec.loader.exec_module(mod)
        ix = mod.Index("frame", list("pabcfj"), frame())
        ck("r19 the repository's own operator agrees", len(mod.op_algebra(ix, {})[0]) - len(frame()) == 3)
    # r20 it hangs together: from ours every kind of (a) is reached by single steps
    pool = kinds_a(True, skies(), 2)
    left, front = set(pool), [st["x(n), ours"][0]]
    left.discard(front[0])
    far = 0
    while front:
        nxt = []
        for u in front:
            hit = beside_a(u, skies()) & left
            nxt += hit
            left -= hit
        far += bool(nxt)
        front = nxt
    ck(f"r20 (a) is one piece, {far} cuts from us at the most", not left and far == 17)
    ck("r22 light shut from 10.8 times ours, over 729's top of 9; 2b as built: no turn, or "
        "400", 10.7 < light_shut() < 10.9
       and turns(4e-18) < 0.03 and 380 < turns(6e-14) < 410)
    a = atoms()
    ck("r23 no atom stands in 56 in 100 of all "
        "kinds", a["none"] == 713770 and a["atoms"] == 561600 and a["none"] + a["atoms"]
       == 1275370)
    # r24 which skies touch: once round, between two neighbours in the walk lies the border kind that touches both
    o, DIST = round_the_plane(), dist()
    mid = {("Oo", "So"): "Fo", ("So", "Sc2"): "Sf", ("Sc3", "falls"): "Fc", ("falls", "ever"): "brink", ("ever",
        "Oo"): "Of"}
    ck("r24 skies that touch", o == ["Oo", "So", "Sc2", "Sc3", "falls", "ever"] and all(DIST[a, c] == DIST[c, b] == 1
       and DIST[a, b] == 2 for (a, b), c in mid.items()) and {tag(x) for x in skies()} == {a for a, b in DIST})
    # r25 the border of the conditions in a closed sky whose push is short: two units of stuff
    ck("r25 closed and short: conditions part at 2", {min(h[1]) for h in histories(-1, 1, 1.9, 3, 3, 0.0)} == {3}
       and {min(h[1]) for h in histories(-1, 1, 2.1, 3, 3, 0.0)} == {2})
    ck("r21 the table", len({r[0] for r in ROWS}) == len(ROWS) and all(len(r) == len(HEAD) for r in ROWS))
    return out


MUTANTS = ("walls apart", "coarse ends", "a link less", "empty curves", "flat only", "no A1", "no A2", "no B1", "no "
    "B3", "no B4", "no B5",
           "no B7", "no B8")


def main(argv):
    global MUT
    if "--mutants" in argv:
        bad = 0
        for m in MUTANTS:
            MUT = m
            try:
                fails = [n for n, ok in checks() if not ok]
            except Exception as ex:                                 # a broken copy may break the check itself
                fails = [f"error: {type(ex).__name__}"]
            MUT = ""
            print(f"{'caught' if fails else 'MISSED':7s} {m:14s} {fails[:2]}")
            bad += not fails
        return bad
    if "--selftest" in argv:
        res = checks()
        for n, ok in res:
            print("ok  " if ok else "FAIL", n)
        return sum(not ok for n, ok in res)
    if "--tsv" in argv:
        write_tsv(os.path.join(os.path.dirname(HERE), "REGIONS-872.tsv"))
        return 0
    if "--json" in argv:
        write_json(os.path.join(HERE, "data", "regions_872.json"))
        return 0
    show()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
