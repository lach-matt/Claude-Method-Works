"""check_968_u.py: item 968, second reader of page U; own code, written before the page's script was read.

k01-k06  L015: own solver (unit steps and splitting) on the list of 744: clashes, ways out, what each denial needs
k07-k10  L016: the register's 44 proved rows, who leans on whom, my own count of what they take, M's words
k11-k13  L030: the table by lumps, the same by the print's own star count, and 665's angle
k14-k19  L026, L028, L046, L047, L055, L057/L097: one short sum each
k20-k22  the one table of all 215 words; the page's form

Usage: python3 -B check_968_u.py [--selftest | --mutants | --words]     each under a minute, one at a time.
"""
import collections
import glob
import itertools
import json
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
D68 = next((p for p in [os.path.dirname(HERE)]
            if os.path.exists(os.path.join(p, "warptheorem.py"))), "")
R968 = os.path.dirname(HERE)
MUT = set()
_M = {}


def mut(k):
    return k in MUT


def text(*p):
    return open(os.path.join(*p), encoding="utf-8").read()


# ------------------------------------------------------------------ L015: own solver
LAW = os.path.join(D68, "cypher-laws-2026-12-25")
TRIP, USUAL = ("C14", "C93", "C39", "C26"), ("C03", "C111", "C120", "C122")
LINK = [("C93 C26", "C29"), ("C107", "C12"), ("C39", "C110 C117"), ("C21", "C110 C119"), ("C114", "C80"),
        ("C13", "C106"), ("C01", "C78"), ("C06", "C81")]
READ = ["C06", "C13", "C17", "C25", "C27", "C35", "C80"]
FIVE = READ[:5]


def book():
    if "book" not in _M:
        laws, conds = (json.load(open(os.path.join(LAW, n), encoding="utf-8")) for n in ("laws.json", "conditions.json"))
        _M["book"] = laws, conds, {c["id"]: i + 1 for i, c in enumerate(conds)}, {c["id"]: c["state"] for c in conds}
    return _M["book"]


def lit(c):
    n = book()[2]
    return -n[c[4:]] if c.startswith("not ") else n[c]


def hard(usual=USUAL, extra=(), readme_cone=False):
    laws, conds, n, state = book()
    out, handed = [], {g.replace("not ", "") for x in laws for g in x["gives"]}
    for x in laws:
        if x["status"] != "named, not shown":
            need = [c for c in x["needs"] if not (readme_cone and c == "C02" and x["id"] in ("L44", "L46"))]
            out += [frozenset([-lit(c) for c in need] + [lit(g)]) for g in x["gives"]]
    out += [frozenset([n[c]]) for c in n if state[c].startswith("holds, shown") and c not in handed]
    out += [frozenset([-n[a] for a in p.split()] + [n[b] for b in q.split()]) for p, q in LINK]
    return out + [frozenset([n[c]]) for c in TRIP + tuple(usual)] + [frozenset(lit(c) for c in e) for e in extra]


def solve(cls, units=()):
    def push(a, todo):
        while todo:
            for l in todo:
                if a.get(abs(l), l > 0) != (l > 0):
                    return None
                a[abs(l)] = l > 0
            todo = []
            for c in cls:
                free = []
                for l in c:
                    v = a.get(abs(l))
                    if v is None:
                        free.append(l)
                    elif v == (l > 0):
                        break
                else:
                    if not free:
                        return None
                    if len(free) == 1:
                        todo.append(free[0])
        return a

    def go(a, todo):
        a = push(dict(a), todo)
        if a is None:
            return None
        for c in cls:
            if not any(a.get(abs(l)) == (l > 0) for l in c):
                l = next(l for l in c if abs(l) not in a)
                return go(a, [l]) or go(a, [-l])
        return a
    return go({}, list(units) or [next(iter(c)) for c in cls if len(c) == 1][:1])


def ok(cls, w):
    n = book()[2]
    return solve(cls, [n[i] for i in w]) is not None


def wishes(minus=()):
    return [c["id"] for c in book()[1] if c["state"].startswith("holds by") and c["id"] not in TRIP + tuple(minus)]


def knots(cls, w):
    """all least clashes and all least ways out, by a tree of hitting sets"""
    found, seen, stack, hits = [], set(), [frozenset()], []
    while stack:
        h = stack.pop()
        if h in seen:
            continue
        seen.add(h)
        k = next((c for c in found if not c & h), None)
        if k is None:
            rest = [x for x in w if x not in h]
            if ok(cls, rest):
                hits.append(h)
                continue
            for i in list(rest):
                less = [j for j in rest if j != i]
                if not ok(cls, less):
                    rest = less
            k = frozenset(rest)
            found.append(k)
        stack += [h | {e} for e in k]
    ways = [h for h in set(hits) if not any(o < h for o in hits)]
    return {tuple(sorted(c)) for c in found}, sorted(tuple(sorted(h)) for h in ways)


def owed(cls, w, drop=()):
    n, state = book()[2:]
    base = [n[i] for i in w if i not in drop]
    return [c for c in n if c not in USUAL and state[c].startswith(("asked", "not known")) and
            solve(cls, base + [-n[c]]) is None]


SIX = {("C27",), ("C02", "C06"), ("C02", "C17"), ("C107", "C13"), ("C12", "C13"), ("C20", "C25")}


def k01():
    """six clashes and eight ways; one reading out: C06 5, 8; C13 4, 4; C17 5, 8; C25 5, 4; C27 5, 8; C35, C80 6, 8"""
    want = dict(zip(READ, [(5, 8), (4, 4), (5, 8), (5, 4), (5, 8), (6, 8), (6, 8)]))
    h = hard(usual=USUAL if not mut("k01") else USUAL[:3])
    c, w = knots(h, wishes())
    return c == SIX and len(w) == 8 and all(tuple(map(len, knots(h, wishes([r])))) == want[r] for r in READ)


def k02():
    """with none of the four common assumptions three clashes are left, and two readings denied: C13 and C25"""
    c, _ = knots(hard(usual=() if not mut("k02") else ("C122",)), wishes())
    return len(c) == 3 and {r for r in READ if any(r in k for k in c)} == {"C13", "C25"}


def needs(r, w):
    out = []
    for m in range(5):
        for u in itertools.combinations(USUAL, m):
            if not any(set(o) <= set(u) for o in out) and not ok(hard(usual=u), w + [r]):
                out.append(u)
    return out


def k03():
    """what each denial takes: C13, C25 nothing; C17 a local law; C27 the hill; C06 three; and C27 none of M's rulings"""
    w = wishes(READ)
    got = {r: needs(r, w if not mut("k03") else [x for x in w if x != "C20"]) for r in READ}
    want = {"C06": [("C03", "C111", "C120")], "C13": [()], "C17": [("C03",)], "C25": [()], "C27": [("C122",)],
            "C35": [], "C80": []}
    return got == want and not ok(hard(), ["C27"])


def k04():
    """328 off the bulk: with Einstein's law taken (B8) four are denied; the README's light on one cone (755) too:
    five"""
    w = wishes(READ + ["C02"])
    deny = lambda h: [r for r in READ if not ok(h, w + [r])]
    a = deny(hard(extra=(["C01"],)))
    b = deny(hard(extra=(["C01"],), readme_cone=not mut("k04")))
    return a == ["C13", "C17", "C25", "C27"] and b == FIVE


def k05():
    """five things are owed in every way out; the cheapest way owes 7; without the five readings 12, with 328 off 7"""
    h = hard()
    ways = knots(h, wishes())[1]
    bills = [set(owed(h, wishes(), w)) for w in ways]
    both = set.intersection(*bills)
    free = owed(h, wishes(FIVE if not mut("k05") else FIVE[:4]), ())  if ok(h,
        wishes(FIVE if not mut("k05") else FIVE[:4])) else []
    return both == {"C29", "C30", "C64", "C70", "C87"} and sorted(map(len, bills)) == [7, 8, 9, 10, 11, 11, 12, 12] and \
        len(free) == 12 and len(owed(h, wishes(FIVE + ["C02"]))) == 7


def k06():
    """with 273 and 162 left to the math (742, 940) no reading is denied without an assumption; three are with all
    four"""
    w = [x for x in wishes(READ) if x not in (("C12", "C107", "C20") if not mut("k06") else ("C12", "C107"))]
    bare, full = hard(usual=()), hard()
    return [r for r in READ if not ok(bare, w + [r])] == [] and \
        [r for r in READ if not ok(full, w + [r])] == ["C06", "C17", "C27"]


# ------------------------------------------------------------------ L016: the register
def register():
    if "reg" not in _M:
        L = text(D68, "WARPTHEOREM.md").split("\n")
        i = L.index("| clause | lemma | status | rests on | current basis |")
        rows = {}
        for l in L[i + 2:]:
            if not l.startswith("|"):
                break
            p = [x.strip() for x in l.strip().strip("|").split(" | ")]
            rows[p[1].split()[0]] = (p[2], p[1], p[3].split(), " | ".join(p[4:]))
        _M["reg"] = rows
    return _M["reg"]


def k07():
    """99 rows, 44 say proved; eight of these rest at some depth on a row that says less"""
    g = register()

    def under(k, s):
        for b in g[k][2]:
            if b in g and b not in s:
                s.add(b)
                under(b, s)
        return s
    p = [k for k in g if g[k][0] == "proved"]
    lean = {k for k in p if any(g[b][0] != "proved" for b in under(k, set()))}
    return len(g) == 99 and len(p) == 44 + mut("k07") and lean == set("G1 G3 H2txs H2tx Z1t Z2r B2t E4r".split())


# what each row takes, by my own reading.  E Einstein's law in the bulk or its offspring on a plane, H the count of a
# hole's room, N energy along light never below nought, S like sides, R a ruling about nature; small letter: "vacuum"
MINE = dict(G1="EHS", G2="EH", G3="EHS", H1="EH", H3="H", H2tu="E", H2txs="EHR", H2tx="EH", O2="E", O3g="ES", Z1q="ES",
            Z1ts="E", Z1t="E", Z2rs="E", Z2r="E", Z3a="N", Z3c="ENS", Z3d="ENS", B1="ESR", B2="E", B2ts="E", B2t="E",
            B4a="ENR", B5a="EN", B5cs="ER", B5c="ER", B5pu="NR", B5px="NR", B5b="N", B6="ES", B9="E", B10="E", I2="H",
            E4rs="E", E4r="E", R3="", R4="R", ENCODE="", M1s="E", FARs="ES", FAR="ES", ARRIVAL="ER", G0s="E",
                SETTLE="ES")
TOLD_S = r"like sides|alike sides|alike on both sides|ell the same on each|Z2-symmetric"


def k08():
    """my count: 35 take Einstein's law, 8 a hole's count, 8 null energy (1 says so), 11 like sides (8 say so), 9 a
    ruling; ten speak of a hole at the middle and hold whether or not it stays there (RULED-702)"""
    g = register()
    p = [k for k in g if g[k][0] == "proved"]
    n = {c: sum(c in MINE[k] for k in p) for c in "EHNSR"}
    words = {k: g[k][1] + " | " + g[k][3] for k in p}
    nul = [k for k in p if "N" in MINE[k] and "before quanta" in words[k]]
    like = [k for k in p if "S" in MINE[k] and re.search(TOLD_S, words[k])]
    home = re.sub(r"\s+", " ", text(D68, "RULED-702.md"))
    line = "Ten of them are about a hole sitting at the middle, and they hold whether or not anything keeps it there."
    return set(MINE) == set(p) and n == {"E": 35 - mut("k08"), "H": 8, "N": 8, "S": 11, "R": 9} and nul == ["B5b"] and \
        len(like) == 8 and home.count(line) == 1


FIVE_ROWS = {"Z3a": ("NEC never violated away from the corridor, through today",
                     "before quanta, NEC never violated away from the corridor, through today"),
             "Z3c": ("the plane's dark energy has w >= -1 at every epoch the theory controls:",
                     "before quanta, the plane's dark energy has w >= -1 at every epoch the theory controls:"),
             "B5a": ("each meets B5'a's condition by itself", "each meets B5'a's condition by itself, before quanta"),
             "B5pu": ("and meets B5'a's condition", "and meets B5'a's condition, before quanta"),
             "B5px": ("position 2's matter meets B5'a's condition", "position 2's matter meets B5'a's condition, "
                 "before quanta")}


def k09():
    """the five rows' old words stand once each in their own row, and none says "before quanta" yet"""
    g = register()
    return all(g[k][1].count(a if not mut("k09") else b) == 1 and "before quanta" not in g[k][1] and "before quanta" in b
               for k, (a, b) in FIVE_ROWS.items())


SAID = {110: "Into position 2", 111: "that and only that which is provided by the closing of the horizon.",
        130: "no added matter", 131: "the size of the throat is dependent on the size of the README",
        133: "There is only one exact energy needed for any given README",
        162: "The throat doesn't change size because the whole chain object only every takes on the size that "
             "contains the "
             "README upon opening.", 183: "Yes: never violated as a pair", 273: "Quantum bounce to pos 2",
        318: "For the math", 320: "no bulk is ever empty.", 742: "the math will tell is which it is",
        755: "the light cone only applies relatively to the README only and not the mouths or corridor.",
        940: "162 and 163 can be superseded if the math demands it.", 117: "An NEC is never violated",
        123: "every plausibility, possibility, eventuality, every position"}


def item(n):
    t = text(D68, "M-RULINGS-2026-10-03.md")
    m = re.search(r"(?m)^%d\. \*\*" % n, t)
    e = re.search(r"(?m)^%d\. \*\*" % (n + 1), t[m.end():])
    return re.sub(r"\s+", " ", t[m.start():m.end() + e.start()] if e else t[m.start():])


def k10():
    """fifteen of M's sayings stand word for word in their own items; at 110 "split" was on offer; 958's is the
    board's"""
    said = dict(SAID)
    if mut("k10"):
        said[110] = "the whole E"
    return all(v in item(k) for k, v in said.items()) and "split; not decided" in item(110) and \
        "The board's reading of the two together, M's to overrule: closed, because nothing lies outside it" in item(958)


# ------------------------------------------------------------------ L030
OM, H, S8, NS, OBH = 0.3153, 0.6736, 0.8111, 0.9649, 0.02237


def lumps():
    """x0: the chance that stuff ends in a lump of 1e12 suns is erfc((x / x0)^(1/3)), x the offset in ours"""
    if "x0" not in _M:
        ob = OBH / H ** 2
        g = OM * H * math.exp(-ob * (1 + math.sqrt(2 * H) / OM))

        def tr(k):
            q = k / g
            return math.log(1 + 2.34 * q) / (2.34 * q) * \
                (1 + 3.89 * q + (16.1 * q) ** 2 + (5.46 * q) ** 3 + (6.71 * q) ** 4) ** -.25

        def sig(r, n=2500):
            a, b = math.log(1e-5), math.log(60 / r)
            s = 0
            for i in range(n):
                k = math.exp(a + (i + .5) * (b - a) / n)
                y = k * r
                w = 3 * (math.sin(y) - y * math.cos(y)) / y ** 3 if y > 1e-2 else 1 - y * y / 10
                s += k ** (3 + NS) * (tr(k) * w) ** 2 * (b - a) / n
            return math.sqrt(s)
        e = lambda a: math.sqrt(OM / a ** 3 + 1 - OM)
        n = 6000
        now = e(1) * sum(1 / n / (((i + .5) / n) * e((i + .5) / n)) ** 3 for i in range(n))
        end = math.sqrt(1 - OM) * sum(1 / n / (1 - t) ** 2 / (t / (1 - t) * e(t / (1 - t))) ** 3
                                      for t in ((i + .5) / n for i in range(n)))
        s = S8 * sig((3e12 * H / (4 * math.pi * 2.775e11 * OM)) ** (1 / 3)) / sig(8.0) * end / now
        _M["x0"] = (math.sqrt(2) * s / 1.629) ** 3
    return _M["x0"]


def marks(f, m, ps=(.05, .5, .95), lo=1e-14, hi=1e6, n=9000):
    """offsets spread as x^m, weighed by f: share as small as ours, and the marks"""
    a, d = math.log(lo), math.log(hi / lo) / n
    c = lo ** (m + 1) / (m + 1)
    run = []
    for i in range(n):
        x = math.exp(a + (i + .5) * d)
        c += x ** (m + 1) * f(x) * d
        run.append((math.exp(a + (i + 1) * d), c))
    t = c
    return next(v for x, v in run if x >= 1) / t, [next(x for x, v in run if v >= p * t) for p in ps]


def angle(top, f, n=6000):
    """a field that is an angle, height top (1 - cos)/2, every angle alike"""
    s = one = 0
    for i in range(n):
        x = top * (1 - math.cos((i + .5) / n * math.pi)) / 2
        v = f(x)
        s, one = s + v, one + v * (x <= 1)
    return one / s


near = lambda a, b, t: abs(a / b - 1) < t
lump = lambda x: math.erfc((x / lumps()) ** (1 / 3))
star = lambda x: math.exp(-(x / 31.6) ** (.34 if not mut("k12") else .6))


def k11():
    """by lumps: even 6.4 in 100, 0.76 to 116, middle 16.5; by the root 34, 0.014 to 51, 2.9; by 3/4 64, 0.28; steps
    33"""
    a, b, c = (marks(lump, m if not mut("k11") else 0) for m in (0, -.5, -.75))
    w = [lump(k * k) for k in range(1, 1500)]
    return (near(a[0], .064, .02) and near(b[0], .336, .02) and near(c[0], .639, .02) and near(w[0] / sum(w), .33, .02)
            and all(near(x, y, .04) for x, y in zip(a[1] + b[1], (.756, 16.5, 115.9, .0143, 2.92, 51.3)))
            and near(c[1][1], .284, .04))


def k12():
    """one smooth chance gives both of print's rows with stars in full (0.52 in 100 and 73, 539, 2306; 39 and 2.8);
    by the
    same chance the root gives 11 in 100, middle 48, and not 34"""
    a = marks(star, 0, (.16, .5, .84))
    c, b = marks(star, -.75), marks(star, -.5)
    return (abs(a[0] - .0052) < .0012 and near(a[1][0], 73, .1) and near(a[1][1], 539, .1) and near(a[1][2], 2306, .25)
            and near(c[0], .39, .08) and near(c[1][1], 2.8, .1) and abs(b[0] - .114) < .01 and near(b[1][1], 48, .1))


def k13():
    """665's angle: 58, 42, 31 in 100 by lumps where the top is 2, 5, 100 times ours; 54, 36, 14 with stars in full"""
    a, b = ([angle(t, f) for t in (2, 5, 100)] for f in (lump, star if not mut("k13") else lump))
    return all(abs(x - y) < .015 for x, y in zip(a + b, (.581, .417, .313, .544, .355, .139)))


# ------------------------------------------------------------------ the short ones
def k14():
    """square grid: 80 places share a room with ours, 8 one step off; 24 is the densest pattern's, 10 the thinnest's"""
    grid = [v for v in itertools.product((-1, 0, 1), repeat=4) if any(v)]
    d4 = [v for v in itertools.product((-1, 0, 1), repeat=4) if sum(x * x for x in v) == 2]
    fifth = [tuple(5 * (i == j) - 1 for j in range(5)) for i in range(5)]
    pts = {tuple(sum(c[i] * fifth[i][j] for i in range(5)) for j in range(5)) for c in itertools.product((-1, 0, 1),
        repeat=5)}
    far = collections.Counter(sum(x * x for x in v) for v in pts if any(v))
    least = far[min(far)]
    return len(grid) == 80 + mut("k14") and sum(sum(map(abs,
        v)) == 1 for v in grid) == 8 and len(d4) == 24 and least == 10


def k15():
    """waves in two colours: a partner twice as strong draws twice; of partners equally strong the likest draws most"""
    pull = lambda p, q: sum(x * y for x, y in zip(p, q))
    us = (3, 4)
    ring = [(5 * math.cos(t / 50), 5 * math.sin(t / 50)) for t in range(79)]
    best = max(ring, key=lambda q: pull(us, q) if not mut("k15") else -pull(us, q))
    return pull(us, (6, 8)) == 2 * pull(us, us) and math.dist(best, us) < .08 and pull(us, (5, 0)) < pull(us, us)


def k16():
    """two like bodies held 1.1, 2, 10 times as fast as they pull: 0.28, 0.014, 3.3e-5 bits shared; none without a tie"""
    def bits(r):
        q = math.sqrt(r * r / (r * r - 1)) if r else 1.0
        v = (math.sqrt(q) + 1 / math.sqrt(q)) / 2
        h = lambda x: x * math.log2(x) if x > 0 else 0
        return h((v + 1) / 2) - h((v - 1) / 2)
    r = [1.1, 2, 10] if not mut("k16") else [2, 2, 2]
    return bits(0) == 0 and all(near(bits(x), y, .03) for x, y in zip(r, (.284, .0143, 3.3e-5)))


def k17():
    """places alike and steps alike: one state for 2 to 7 steps, and either side alone is even; one way only: d states"""
    for d in range(2, 8):
        same = [(a, b) for a in range(d) for b in range(d) if a == b or (mut("k17") and b == (a + 1) % d)]
        orbits = {frozenset(((a + k) % d, (b + k) % d) for k in range(d)) for a, b in same}
        if len(orbits) != 1 or len(same) != d or collections.Counter(a for a,
            _ in next(iter(orbits))) != {a: 1 for a in range(d)}:
            return False
    return True


def k18():
    """on four moments, all 4096 laws of steps: nothing gets back just where a shared time exists that every step
    follows"""
    pairs = [(i, j) for i in range(4) for j in range(4) if i != j]
    order = list(itertools.permutations(range(4)))
    for m in range(4096):
        s = [p for i, p in enumerate(pairs) if m >> i & 1]
        at = dict.fromkeys(range(4), 0)
        for _ in range(4 if not mut("k18") else 1):
            for i, j in s:
                at[j] = max(at[j], at[i] + 1)
        loop = any(at[j] <= at[i] for i, j in s)
        if loop == any(all(o[i] < o[j] for i, j in s) for o in order):
            return False
    return True


def k19():
    """a growing sky whose weight + push dips below nought for one stretch: the ray's sum is above nought, w isn't over
    -1 there: "every epoch" doesn't follow from a sum along the ray"""
    a, s, low = .1, 0.0, 9.0
    while a < 5:
        dip = 1.5 if not mut("k19") else 0
        both = OM / a ** 3 - dip * math.exp(-((a - 1.6) / .15) ** 2)
        low = min(low, both)
        h = math.sqrt(OM / a ** 3 + 1 - OM)
        s += both / a ** 2 * (1e-3 / h)                                        # along light: k = 1/a, dλ = a dt = da / H
        a += 1e-3
    return s > 0 and low < 0


# ------------------------------------------------------------------ the one table
WORDS = ("in print", "derived with one premise", "derived with named premises", "derived", "makes no difference",
    "against",
         "still a choice", "closed here", "not tried")
COUNT = {"still a choice": 83, "derived with one premise": 60, "against": 27, "makes no difference": 13, "in print": 12,
         "derived": 11, "closed here": 4, "derived with named premises": 3, "not tried": 2}


def rows(*p):
    return [l.split("\t") for l in text(*p).rstrip("\n").split("\n")][1:]


def k20():
    """all 215 laws that weren't sound stand in the one table once, with the word, the grade and the page of their own"""
    t = rows(HERE, "words_all_968.tsv")
    n = collections.Counter(r[4] for r in t)
    all_ = {r[0]: r for r in rows(D68, "LAWS-962.tsv")}
    want = {k for k, r in all_.items() if r[5] != "sound"}
    fine = len(t) == 215 + mut("k20") and {r[0] for r in t} == want and n == COUNT and all(
        r[1] == all_[r[0]][1] and r[3] == all_[r[0]][5] for r in t)
    if os.path.exists(os.path.join(R968, "FIND-968-G.tsv")):
        got = {(r[0], next(w for w in WORDS if r[3].startswith(w)), x) for x in "GBFPNKU"
               for r in rows(R968, "FIND-968-%s.tsv" % x)}
        fine = fine and got == {(r[0], r[4], r[6]) for r in t}
    return fine


def k21():
    """six laws rest on, or are shut out by, a law of the 215 that is itself a choice or against, by the one table"""
    w = {r[0]: r[4] for r in rows(HERE, "words_all_968.tsv")}
    on = {"L033": "L076", "L194": "L098", "L109": "L058", "L097": "L057", "L008": "L012", "L112": "L186"}
    return all(w[a].startswith("derived") for a in on) and \
        collections.Counter(w[b] for b in on.values()) == {"still a choice": 4, "against": 2 + mut("k21")}


def page():
    return text(D68, "CHECK-968-U.md")


def k22():
    """the page: at most 90 lines of 121 characters but for tables; its last paragraph at most 120 words; the tables"""
    t = page().rstrip("\n")
    lines = [l for l in t.split("\n") if not l.startswith("|")]
    last = re.sub(r"\s+", " ", t[t.index("**For M, in plain words.**"):])
    return len(lines) <= 90 and max(map(len, lines)) <= 121 and len(last.split()) - 5 <= 120 - 100 * mut("k22") and \
        t.index("**The answer.**") < t.index("## What falls or changes") < t.index("## What stands") < \
        t.index("## Words to change") < t.index("**For M") and all(len(r) == 7 for r in rows(D68, "CHECK-968-U.tsv"))


CHECKS = [v for k, v in sorted(globals().items()) if re.fullmatch(r"k\d\d", k)]


def selftest(quiet=False):
    bad = 0
    for f in CHECKS:
        try:
            good = bool(f())
        except Exception as e:                                                  # a check that breaks has failed
            good = False
            if not quiet:
                print("   ", type(e).__name__, e)
        bad += not good
        if not quiet:
            print("ok " if good else "BAD", f.__name__, " ".join(f.__doc__.split()))
    print(len(CHECKS) - bad, "of", len(CHECKS))
    return bad


def mutants():
    caught = 0
    for f in CHECKS:
        MUT.add(f.__name__)
        try:
            good = bool(f())
        except Exception:
            good = False
        MUT.clear()
        caught += not good
        print("caught" if not good else "MISSED", f.__name__)
    print(caught, "of", len(CHECKS), "broken copies caught")
    return caught != len(CHECKS)


def words():
    """each old text of "Words to change" stands once in its page"""
    bad = n = 0
    for l in page().split("\n"):
        m = re.match(r"\| \*\*In `([^`]+)`:\*\* \| (.*) \|$", l)
        if m:
            where = os.path.join(R968, m[1]) if m[1].startswith("FIND-968-U") else os.path.join(D68, m[1])
            for old, new in re.findall(r"«(.*?)» → «(.*?)»", m[2]):
                n += 1
                k = text(where).count(old)
                bad += k != 1
                if k != 1:
                    print("BAD", k, m[1], old[:90])
    print(n - bad, "of", n, "old texts stand once")
    return bad


if __name__ == "__main__":
    a = sys.argv[1:] or ["--selftest"]
    sys.exit(bool({"--selftest": selftest, "--mutants": mutants, "--words": words}[a[0]]()))
