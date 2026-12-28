#!/usr/bin/env python3
"""check_map_872.py -- second reader of the section "How many there are" on bulkmap.html (item 872).

Own code, standard library only; nothing of the page's makers is imported.  It reads the page alone: one folder up from
its own place, or where --page PATH says.

  c1  the 64 numbers of the ticks, counted here from the laws of the sky and two laws on pushes and jumps      exact
  c2  the 16 boxes: the 81 places walked, open directions, which of them our arrangement has                   exact
  c3  one more plane lights the other boxes: a like one moves us to "shares", a weaker one adds "borrows"       exact
  c4  109 and 82,740; the ticks run from 16 to 12,770, so 109 is not the coarsest the page can show             exact
  c5  the strips: where the eleven sit; seven regions by both lists, four by the upper one                      exact
  c6  gravity near by goes by the cube at a place on a plane and off it alike: no matter how many ways are open computed
  c7  a closed sky: once round at the fit, less if short, more if over; much stuff with a push over: no end     computed
  c8  "curve and stuff" alone give 3,176; it takes what the sky does to make 3,970                              exact
  c9  all kinds hang together by moves of one amount: one piece, two with the sign                              exact
  c10 550 to 3,700 zeros, from CELLS-872's rulers, e-folds and steps                                            its sum
  c11 the fifth card is one cut from a studied one; the five aren't the farthest                                exact
  c12 the page has no word it mustn't, and each row of WORDS stands either in its old or in its new wording     exact

python3 check_map_872.py [--page PATH] --selftest | --mutants | --words | --apply OUT      no argument: the numbers
--words prints every row, old -> new, and which of the two stands;
it ends with 1 while an old one of the first list does.
"""
import itertools
import json
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = os.path.join(os.path.dirname(HERE), "bulkmap.html")
MUT = ""
OPEN, BORROW, SHARE, OWN = range(4)


def mut(n):
    return MUT == n


def page():
    with open(PAGE, encoding="utf-8") as f:
        return f.read()


def data(s, name):
    i = s.index('id="%s">' % name) + len(name) + 6
    return json.loads(s[i:s.index("</script>", i)])


# ---- the skies ------------------------------------------------------------------------------------------------------
def rung(lam, s, w):
    """the energy conditions at density s of stuff, push left over lam: which of them still hold"""
    rho, p = lam + s, w * s - lam
    if rho < -1e-12:
        return "below nought"
    if abs(p) > rho + 1e-12:
        return "stiffer than light"
    return "pushes apart" if rho + 3 * p < -1e-12 else "plain"


def skies():
    """push -> all kinds (stuff, curve, what the sky does, energy conditions met).  From speed^2 = lam - k/a^2 + s: a way
    of the sky runs from s without end down to where the speed is nought.  Push over: the hilltop has s = 2/(1 + 3w)"""
    out = {-1: set(), 0: set(), 1: set()}
    for lam, what in ((-1, "stands bent"), (0, "stands"), (1, "for ever")):
        out[lam].add((0, None, what, frozenset({rung(lam, 0, 0)})))
    for w in (0.0, 1 / 3):
        hill = 2 / (1 + 3 * w)
        ways = [(-1, -1, "falls in", [.1, .5, .9]), (-1, 0, "falls in", [1.0]),
                (-1, 1, "falls in", [1.2, 1.9, 2.5, 3.5, 9]),
                (0, -1, "for ever", [0]), (0, 0, "for ever", [0]), (0, 1, "falls in", [.1, 1, 9]),
                (1, -1, "for ever", [0]), (1, 0, "for ever", [0]), (1, 1, "for ever", [0]),
                (1, 1, "falls in", [hill * 1.01, hill * 3])]
        for lam, k, fate, ends in ways:
            for e in ends:
                met = {rung(lam, e + 10 ** (x / 20), w) for x in range(-160, 121)}
                if e == 0:
                    met |= {rung(lam, 1e-6, w)}
                out[lam].add((1, k, fate, frozenset(met)))
        out[1].add((1, 1, "turns back", frozenset(rung(1, hill * x / 100, w) for x in range(1, 100))))
        out[1].add((1, 1, "on the brink", frozenset({rung(1, hill, w)})))
    return out


SK = {}


def sky():
    if MUT not in SK:
        SK[MUT] = skies()
    return SK[MUT]


# ---- the count ------------------------------------------------------------------------------------------------------
def kinds(alike=True, lean=True):
    """(held, push, jump, sign, sky): no sheet at all, no push that fits; over the fit it can always jump"""
    walls = range(4) if lean else (OPEN, OWN)
    for p in range(4):
        for w in itertools.product(walls, repeat=3):
            if alike and list(w) != sorted(w):
                continue
            for lam, sk in sky().items():
                if not (p or any(w)) and lam > -1 and not mut("bare pushes"):
                    continue
                for jump, sign, s in itertools.product((1,) if lam == 1 else (0, 1), (0, 1), sk):
                    yield (p,) + w, lam, jump, sign, s


TICKS = ("push", "jump", "sign", "sky", "lean")


def table():
    out = {}
    full = {(a, n): list(kinds(a, n)) for a in (True, False) for n in (True, False)}
    for r in range(6):
        for t in itertools.combinations(TICKS, r):
            on = [x in t for x in TICKS]
            told = lambda k: (k[0],) + tuple(x if y else None for x, y in zip(k[1:], on))
            out["+".join(t)] = [len({told(k) for k in full[a, on[4]]}) for a in (True, False)]
    return out


def c1():
    mine, his = table(), data(page(), "data872")["count"]
    return len(his) == 32 and mine == his and mine["push+jump+sign+sky+lean"] == [3970, 12770]


# ---- the boxes ------------------------------------------------------------------------------------------------------
def scale(near, far):
    """how alike two sides are, from the bends: -1 no sheet, under 0 borrowed, 0 shared, over 0 its own"""
    lo, hi = sorted((near, far))
    return OPEN if lo + hi == 0 else BORROW if lo < 0 else SHARE if lo == 0 else OWN


def line(planes):
    """states met along one hidden direction.  planes: list of (bend before, bend after), bends counted outward"""
    out = [OPEN]
    for a, b in planes:
        out += [scale(a, b), OPEN]
    return out


ONE = line([(1, 1)])
LIKE = line([(1, 0), (0, 1)])                                   # two like planes, between them a strip that doesn't bend
WEAK = line([(1, 1), (-1, 1.5)])                                # a weaker one farther down our own depth


def boxes(plane):
    c = {}
    for p in itertools.product(plane, ONE, ONE, ONE):
        k = (p[0], sum(x == OWN for x in p[1:]))
        c[k] = c.get(k, 0) + 1
    return c


def c2():
    g = data(page(), "data872")["grid"]
    mine = boxes(ONE)
    ok = len(g) == 16 and all(n == mine.get((p, w), 0) for p, w, n, f in g)
    ok &= sum(mine.values()) == 81 and len(mine) == 8
    ok &= all(f == ([-1] if p + w == 0 else [-1, 0, 1]) for p, w, n, f in g)
    ways = {k: 8 - k[1] - (k[0] > 0) for k in mine}             # the page's sum, against the ways with no sheet
    ok &= all(4 + (k[0] == OPEN) + (3 - k[1]) == v for k, v in ways.items())
    return ok and mine[OWN, 3] == (1 if not mut("two of us") else 2) and mine[OPEN, 0] == 16


def c3():
    a, b = boxes(LIKE), boxes(WEAK if not mut("no weaker") else ONE)
    return (sum(a.values()) == sum(b.values()) == 135 and not any(k[0] == OWN for k in a) and a[SHARE, 3] == 2
            and [a[SHARE, w] for w in (3, 2, 1, 0)] == [2, 12, 24, 16]
            and b[OWN, 3] == b[BORROW, 3] == 1 and len({k[0] for k in b}) == 3)


def c4():
    t = table()
    n = [len(sky()[x]) for x in (-1, 0, 1)]
    short, fit, over = n[0] - 1, n[1], n[2]           # the energy conditions part one closed short sky in two
    least = 7 * (short + fit + over) + short                        # held or open alone; no jump, no sign
    most = (255 * (2 * n[0] + 2 * n[1] + over + 2) + 2 * n[0]) * 2 * 3 * 2
    # most: walls apart; three ways at the hilltop; a light field in three states; a hole's weight or none
    every = [x for v in t.values() for x in v]
    if mut("one hilltop"):
        most = most * 25 // 27
    return least == 109 and most == 82740 and min(every) == 16 and max(every) == 12770


# ---- the strips -----------------------------------------------------------------------------------------------------
ROWS = ("plane", "walls", "push", "stuff", "curve", "sky", "jump", "sign", "light", "electron", "charge", "alone",
        "nuclei", "nuclides", "families", "angle", "lines", "shells")
SIZES = (4, 4, 3, 2, 3, 4, 2, 2, 2, 2, 2, 3, 2, 4, 3, 2, 2, 2)
US = dict(zip(ROWS, (3, 3, 2, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 2, 1, 0, 0, 0)))
MOVED = {"x": {}, "y": {}, "e": {}, "b": {}, "z": {"alone": 1, "nuclei": 1}, "a": {"charge": 1}, "c": {"sign": 1},
         "d": {"push": 1}, "2b": {"push": 0, "sky": 0}, "2P": {"push": 0, "sky": 0},
         "2c": {"push": 0, "sky": 0, "shells": 1}}
FATE = {"falls in": 0, "for ever": 1, "turns back": 2}


def eleven():
    return {i: tuple({**US, **m}[r] for r in ROWS) for i, m in MOVED.items()}


def c5():
    s, mine = page(), eleven()
    his = {i: (w["held"][0], w["held"][1], w["push"] + 1, w["stuff"], w["curve"] + 1, FATE.get(w["fate"], 3), w["jump"],
               w["sign"]) + tuple(w["in"]) for i, w in data(s, "data872")["who"].items()}
    if mut("c not turned"):
        mine["c"] = mine["x"]
    a = s.index("const STR = [")
    rows = re.findall(r"\[(?:'[^']*'|\"[^\"]*\"), (ST|\[[^\]]*\]), w =>", s[a:s.index("$('strips')", a)])
    n = tuple(4 if r == "ST" else len(re.findall(r"'[^']*'|\"[^\"]*\"", r)) for r in rows)
    return his == mine and n == SIZES and len(set(mine.values())) == 7 and len({v[:8] for v in mine.values()}) == 4


# ---- gravity near and far, five directions, one plane (reach 1) -----------------------------------------------------
def bessel(n, x):
    """J and Y of order n: by their integrals, and for large x by the long-way series"""
    if x > 40:
        mu, p, q, t = 4 * n * n, 0.0, 0.0, 1.0
        for k in range(8):
            if k % 2 == 0:
                p += (-1) ** (k // 2) * t
            else:
                q += (-1) ** (k // 2) * t
            t *= (mu - (2 * k + 1) ** 2) / ((k + 1) * 8 * x)
        c, a = x - (n / 2 + .25) * math.pi, math.sqrt(2 / math.pi / x)
        return a * (p * math.cos(c) - q * math.sin(c)), a * (p * math.sin(c) + q * math.cos(c))
    m = 120
    h = math.pi / m
    j = sum(math.cos(n * (i + .5) * h - x * math.sin((i + .5) * h)) for i in range(m)) / m
    y = sum(math.sin(x * math.sin((i + .5) * h) - n * (i + .5) * h) for i in range(m)) / m
    end = math.asinh(50 / x) + 1
    h = end / 300
    for i in range(300):
        t = (i + .5) * h
        y -= (math.exp(n * t) + (-1) ** n * math.exp(-n * t)) * math.exp(-x * math.sinh(t)) * h / math.pi
    return j, y


def waves(z):
    """(mass, weight) of gravity's heavy waves at depth z; the plane lies at 1"""
    out = []
    grid = [10 ** (-4 + i / 40) for i in range(200)] + [10 + .1 * i for i in range(3500)]
    for a, b in zip(grid, grid[1:]):
        m = (a + b) / 2
        j1, y1 = bessel(1, m)
        j2, y2 = bessel(2, m * z)
        out.append((m, (b - a) * m * z / 2 * (y1 * j2 - j1 * y2) ** 2 / (j1 * j1 + y1 * y1)))
    return out


def power(z, w, r):
    """by which power of the distance gravity's pull falls off at distance r"""
    v = lambda q: (z ** -3 + (0 if mut("no heavy waves") else sum(u * math.exp(-m * q) for m, u in w))) / q
    e = .02
    pull = lambda q: v(q * math.exp(-e)) - v(q * math.exp(e))         # q times the slope
    return 1 - math.log(pull(r * math.exp(e)) / pull(r * math.exp(-e))) / (2 * e)


def c6():
    got = {}
    for z in (1.0, 3.0):
        w = waves(z)
        got[z] = power(z, w, .05 * z), power(z, w, 60 * z)
    c6.got = got
    return all(abs(a - 3) < .15 and abs(b - 2) < .02 for a, b in got.values())


# ---- the closed sky -------------------------------------------------------------------------------------------------
def round_once(lam, m, n=20000):
    """how often light goes round a closed sky with cold stuff m in its whole life; None if it never falls in"""
    f = lambda a: m * a + lam * a ** 4 - a * a                       # (a times its speed)^2
    a = next((i / 1000 for i in range(1, 60001) if f(i / 1000) < 0), None)
    if a is None:
        return None
    lo, hi = a - .001, a
    for _ in range(80):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if f(x) >= 0 else (lo, x)
    s = 0.0
    for i in range(n):                                               # a = top sin^2 t
        t = math.pi / 2 * (i + .5) / n
        a = lo * math.sin(t) ** 2
        s += lo * 2 * math.sin(t) * math.cos(t) / math.sqrt(max(f(a), 1e-300))
    return 2 * s * math.pi / 2 / n / (2 * math.pi)


def c7():
    a = round_once(0, 1), round_once(0, 9), round_once(-1, 1), round_once(-1, 9), round_once(1, .38), round_once(1, .5)
    c7.got = a
    if mut("always once"):
        a = (1, 1, 1, 1, 1, 1)
    return abs(a[0] - 1) < 1e-3 and abs(a[1] - 1) < 1e-3 and a[3] < a[2] < 1 and a[4] > 1.2 and a[5] is None


def c8():
    seen = {(h, l, j, g, s[:2]) for h, l, j, g, s in kinds()}
    return len(seen) == (3176 if not mut("fate left in") else 3970) and len(set(kinds())) == 3970


# ---- do they hang together ------------------------------------------------------------------------------------------
def ways(lam, k, m):
    """the stretches of size that a sky with these amounts can have, with their kind"""
    g = [10 ** (x / 20) for x in range(-80, 81)]
    ok = [lam * a * a - k + m / a >= 0 for a in g]
    out, i = [], 0
    while i < len(g):
        if not ok[i]:
            i += 1
            continue
        j = i
        while j + 1 < len(g) and ok[j + 1]:
            j += 1
        p = (lam > 0) - (lam < 0)
        if m == 0:
            kind = (p, 0, None, "nothing in it")
        else:
            fate = "turns back" if i else "for ever" if j == len(g) - 1 else "falls in"
            kind = (p, 1, (k > 0) - (k < 0), fate)
        out.append((i, j, kind))
        i = j + 1
    return out


def touching():
    """which kinds of sky touch: neighbours on a net of amounts whose stretches of size overlap; the hilltop by hand"""
    net = {}
    A, M = (-1, -.5, 0, .5, 1), (0, .05, .3, 1, 3)
    for x in itertools.product(range(5), range(5), range(5)):
        net[x] = ways(A[x[0]], A[x[1]], M[x[2]])
    hill = (1, 1, 1, "on the brink")
    link = {hill: {(1, 1, 1, f) for f in ("falls in", "turns back", "for ever")}}
    for x, h in net.items():
        for d in range(3):
            y = x[:d] + (x[d] + 1,) + x[d + 1:]
            for i, j, k in h:
                link.setdefault(k, set())
                for a, b, q in net.get(y, ()):
                    if i <= b and a <= j and q != k:
                        link[k].add(q)
    for k in list(link):
        for q in link[k]:
            link.setdefault(q, set()).add(k)
    return link


def c9():
    link = touching()
    lawful = lambda h, l, j: (any(h) or l == -1) and (l < 1 or j == 1)
    every = {(h, s, j) for h in itertools.product(range(4), repeat=4) if list(h[1:]) == sorted(h[1:])
             for s in link for j in (0, 1) if lawful(h, s[0], j)}
    start = ((3, 3, 3, 3), (1, 1, 0, "for ever"), 1)
    seen, front = {start}, [start]
    while front:
        new = []
        for h, s, j in front:
            step = [(h, s, 1 - j)] + ([(h, q, j) for q in link[s]] if not mut("skies apart") else [])
            for i in range(4):
                for v in (h[i] - 1, h[i] + 1):
                    if 0 <= v <= 3:
                        t = h[:i] + (v,) + h[i + 1:]
                        step.append((t[:1] + tuple(sorted(t[1:])), s, j))
            new += [u for u in step if u in every and u not in seen and not seen.add(u)]
        front = new
    c9.got = len(link), len(every), len(seen)
    return len(link) == 15 and len(every) == 79 * (4 * 2 + 4 * 2 + 7) + 2 * 4 and seen == every


def c10():
    lo, hi = 30 * math.log10(50 * 5e16), 30 * math.log10(200 * 3e122)
    if mut("fewer rulers"):
        lo /= 2
    return 540 < lo < 560 and 3700 <= hi < 3760 and "a one with some 550 to 3,700 zeros" in " ".join(page().split())


def c11():
    """the fifth: closed, falls in, short like 2b or fitting like d(n), else as ours: how many strips' cuts away"""
    near = []
    for push in (0, 1):
        five = tuple({**US, "push": push, "curve": 2, "sky": 0}[r] for r in ROWS)
        far = lambda v: sum(abs(x - y) for r, x, y in zip(ROWS, five, v) if r != "sky")
        near.append(min(far(v) for v in eleven().values()))
    return near == ([1, 1] if not mut("far off") else [9, 9])


# ---- words ----------------------------------------------------------------------------------------------------------
# (list, old, new).  list 1: must change first.  2: the rest of the page.  3: plainer
WORDS = [
    (1,
     "You said that a place is what its amounts are (872). So a <b>region</b> is a stretch",
     "A place is what its amounts are, and by you all cells and regions are built from this (872). By a "
     "<b>region</b> we mean a stretch"),
    (1,
     "and a <b>cell</b> is one universe.",
     "and by a <b>cell</b> one universe (687). That cut is ours. By your 852 a region ends where "
     "nothing can be. Drawn so, all of these hang in one piece, or two with your turned sign."),
    (2,
     "9 with position n's plane\", 'exact']",
     "9 with position n's plane. The whole bulk, every arrangement at once (820), has more\", 'exact, "
     "for one arrangement']"),
    (1,
     "['Universes there could be', 'by their amounts alone, <b>",
     "['Unlike universes there could be', 'Two may be alike in every amount and still be two (809, 865, "
     "as we read them). Told apart by amounts: <b>"),
    (1,
     "Lit boxes are in our bulk, with the number of places. The others could be, in a bulk with",
     "Lit boxes are in the one arrangement that we built, with the number of places. The others ask for"),
    (1,
     "more planes. Tap one.",
     "more planes, and by your 123 the bulk has them without end. With one more like ours beside us, we "
     "would share. Tap one."),
    (1,
     "no such place. It could be, in a bulk with more planes",
     "no such place. It asks for more planes, and by your 123 the bulk has them without end"),
    (1,
     "['Gravity', D4 === 4 ? 'falls off as one over the distance squared' : `nearby falls off as one "
     "over the distance${UP(sup(D4 - 2))}, and farther out as ours does (815)`],",
     "['Gravity', 'as at every place (815): one over the distance squared beyond ℓ, cubed nearer, to "
     "the sixth power nearer than the walls\\' reach'],"),
    (1,
     "Cut as coarsely as we can it is 109, and as finely as we can 82,740.",
     "With each doubtful cut left out it is 109. With the finer ones that we could count it is 82,740. "
     "With no tick only the 16 ways are left. What is in a universe isn't counted here."),
    (2,
     "Hatched stretches hold none of them.",
     "Hatched stretches hold none of them, as we drew them."),
    (1,
     "and they lie in seven regions.</p>",
     "and by both lists together they lie in seven regions, by the upper one alone in four.</p>\n"
     "  <p><b>Not settled for us:</b> whether our plane holds by itself, shares or borrows (705, 853); "
     "whether our space is open, flat or closed; a magnetic charge's angle; whether no line at all runs "
     "through our sky. So some hatched stretches may be ours. Beside us c(n) would share with us, and d(n) "
     "by depth would borrow from us.</p>"),
    (2,
     "['Can it jump deeper',",
     "['Can it jump, if the bulk has a light wall',"),
    (1,
     "Five that are most unlike them all",
     "Five of other kinds"),
    (1,
     "The kind you described at 840. A closed sky full of stuff. It falls in by the time light has been "
     "round it once.",
     "A closed sky full of stuff, with a push that is too small or just fits. It falls in by the time light "
     "has been round it once. Those you imagined at 840 were short-lived as well, with more gravity, let in by "
     "magnetism."),
    (1,
     "<span>of them can be a top:",
     "<span>of the 81 places can be a top:"),
    (2,
     "The other 80 are potential places (exact)</span>",
     "The other 80 are potential places for one, by your 851</span>"),
    (2,
     "<li><b>Inside a region</b> one number runs,",
     "<li><b>Inside one of the 81 places</b> one number runs,"),
    (2,
     "<li><b>From region to region</b> the bend steps,",
     "<li><b>From place to place</b> the bend steps,"),
    (2,
     "<p><b>How many should there be?</b> By your endless planes",
     "<p><b>How many places should there be?</b> By your endless planes"),
    (2,
     "'nothing in a region fixes them, so any place would do'",
     "'where a place lies doesn\\'t fix them, so any place would do'"),
    (2,
     "['In this region', p[7]",
     "['At this place', p[7]"),
    (2,
     "One cell with y(n).",
     "Alike with y(n) in every amount."),
    (2,
     "The bulk has one cell for y(n) and e(n).",
     "y(n) and e(n) are alike in every amount."),
    (2,
     "its space's own curve, and whether it has stuff in it</label>",
     "its sky: its space's own curve, its stuff, and what becomes of it</label>"),
    (2,
     "['In our bulk', me(g) ?",
     "['As we built it', me(g) ?"),
    (2,
     "['Our plane', PW[g[0]]]",
     "['Its plane', PW[g[0]]]"),
    (2,
     "['Its push can be', g[3]",
     "['All its sheets\\' push can be', g[3]"),
    (2,
     "<span>kinds of region that could be</span>",
     "<span>regions that could be</span>"),
    (2,
     "'<b>some thousands</b>, by what a universe itself is'",
     "'<b>some thousands</b>, by what a universe itself is, and not by what is in it'"),
    (2,
     "the bulk “contains infinite universes”. One is known",
     "the bulk\\'s index “contains infinite universes”. One is known"),
    (3,
     "Were we to count the ways in which",
     "A sky can also close on itself, in ways without end."),
    (3,
     "a sky can close on itself, there would be no last number at all.</p>",
     "If we counted those too, there would be no last number.</p>"),
    (3,
     "“Could be” says that no law we know forbids it. Nobody has shown that each can begin, or last. No "
     "kind is likelier for being counted.",
     "“Could be” means only that no law we know forbids it. Nobody has shown that each can begin, or "
     "last. Being on the list doesn't make a kind likely."),
    (3,
     "A closed sky that comes in from without end, turns at a least size, and goes out again. It never "
     "began small. All its gravity is borrowed, four ways.",
     "A closed sky that shrinks from endless size, turns round at a least size, and grows again without "
     "end. It never began small. All its gravity is borrowed, four ways. Nobody has worked walls that "
     "borrow."),
]


def stand(s):
    return [(s.count(o), s.count(n)) for _, o, n in WORDS]


def c12():
    s = page()
    seen = re.sub(r"<script type=.*?</script>", "", s, flags=re.S)
    ok = not re.search(r"(?i)\bempty\b", seen) and not mut("a word it mustn't")
    c12.got = stand(s)
    ok &= all(o < 2 and n < 2 and (o == 0 or n == 0) for o, n in c12.got)
    return ok and len({o for _, o, n in WORDS}) == len(WORDS)


CHECKS = [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12]
MUTANTS = {"bare pushes": c1, "two of us": c2, "no weaker": c3, "one hilltop": c4, "c not turned": c5,
           "no heavy waves": c6, "always once": c7, "fate left in": c8, "skies apart": c9, "fewer rulers": c10,
           "far off": c11, "a word it mustn't": c12}


def main(argv):
    global PAGE, MUT
    if "--page" in argv:
        i = argv.index("--page")
        PAGE = argv[i + 1]
        argv = argv[:i] + argv[i + 2:]
    if "--words" in argv:
        s, left = page(), 0
        for (k, o, n), (a, b) in zip(WORDS, stand(s)):
            left += k == 1 and a > 0
            print("%d %s\n   OLD %s\n   NEW %s" % (k, "old stands" if a else "new stands" if b else "neither: reworded",
                                                    " ".join(o.split()), " ".join(n.split())))
        return 1 if left else 0
    if "--apply" in argv:
        s = page()
        for _, o, n in WORDS:
            if s.count(o) == 1:
                s = s.replace(o, n)
        with open(argv[argv.index("--apply") + 1], "w", encoding="utf-8") as f:
            f.write(s)
        return 0
    if "--mutants" in argv:
        missed = 0
        for name, c in MUTANTS.items():
            MUT = name
            hit = not c()
            MUT = ""
            missed += not hit
            print("%-20s %-4s %s" % (name, c.__name__, "caught" if hit else "MISSED"))
        print("%d of %d caught" % (len(MUTANTS) - missed, len(MUTANTS)))
        return missed
    bad = 0
    for c in CHECKS:
        ok = c()
        bad += not ok
        print(c.__name__, "ok" if ok else "FAILS", getattr(c, "got", "") if "--selftest" not in argv else "")
    print("%d of %d" % (len(CHECKS) - bad, len(CHECKS)))
    return bad


if __name__ == "__main__":
    sys.exit(1 if main(sys.argv[1:]) else 0)
