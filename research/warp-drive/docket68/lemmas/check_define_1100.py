#!/usr/bin/env python3
"""check_define_1100.py: the second reader's own sums and look-ups for DEFINE-1100.md (own code, standard library only).
Each check c01 to c16 returns (holds, what was found); each has a broken copy (broken=True) that must fail.
Run: python3.11 -B check_define_1100.py            all checks, then all broken copies
Units: lengths in l, pushes in our plane's own push (sigma_RS), unless said otherwise. Reads the record, writes nothing."""
import html
import math
import os
import random
import re
import sys
from fractions import Fraction as Fr

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..") + "/"   # seated: the page is the corrected one
HERE = os.path.dirname(os.path.abspath(__file__))
CLOSED = {693, 696, 762, 1076}


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def flat(s):
    return re.sub(r"\s+", " ", s.replace("\u2019", "'").replace("**", "")).strip()


RUL = read(D + "M-RULINGS-2026-10-03.md").split("\n")
W = read(D + "WARPTHEOREM.md").split("\n")
C = read(D + "chainmap.html").split("\n")
B = read(D + "bulkmap.html").split("\n")


def item(n):
    if n in CLOSED:
        raise ValueError("closed item")
    s = next(i for i, l in enumerate(RUL) if re.match(r"%d\. " % n, l))
    e = s + 1
    while e < len(RUL) and not re.match(r"\d+\. ", RUL[e]) and not RUL[e].startswith("## "):
        e += 1
    return flat(" ".join(RUL[s:e]))


def bare(line):
    return flat(html.unescape(re.sub(r"<[^>]+>", "", line)))


# ---- words -----------------------------------------------------------------------------------------------------------
# quotation -> (item, whose): M = stands inside a double-quoted passage of the item; B = the board's words in the item
Q = {
    "the bulk is everything everywhere all at once": (212, "M"), "nothing is outside 8D": (991, "M"),
    "there are multiple constants": (1053, "M"), "it can only exist as a superposition": (685, "M"),
    "point on a wave": (977, "M"), "Both A and B": (124, "M"), "yes entanglement": (686, "M"),
    "it is the fields of the bulk leaking in that are common": (843, "M"), "each cell has its own": (650, "M"),
    "1 - yes": (127, "M"), "the same place": (127, "M"), "so that the two planes coincide": (127, "B"),
    "in whatever strength that universe naturally contains": (785, "M"),
    "each cell is defined by its energy conditions and their amounts": (687, "M"), "and their amounts": (687, "M"),
    "each place is a universe or potential place for a universe": (851, "M"),
    "unique to each universe even if more than one universe has the same value": (809, "M"),
    "unique to each universe": (809, "M"), "two different geometries that mimic each other": (687, "M"),
    "Coincident everywhere": (275, "M"), "It's position 2's bulk": (670, "M"), "position 2's bulk": (670, "M"),
    "all cells and regions are built from this": (872, "M"), "a place is what its amounts are": (872, "M"),
    "yes, a whole other universe containing mass": (785, "M"), "yes, that reading is correct": (1108, "M"),
    "two separate positions connected by/reached through a dimension.": (152, "M"),
    "while the corridor exists": (126, "M"), "the law describing a superposition": (860, "M"),
    "only the bulk needs to know the difference between two cells/places/universes": (865, "M"),
    "If position 2 is on the same plane as position 1 then the energies are the same": (202, "M"),
    "entanglement between two 4D spacetimes through fields in the 8D bulk": (1079, "M"),
    "The definition of the bulk decides this": (1100, "M"), "it should carry its own": (387, "M"),
    "any corridor whose position n lands or is contained within our same universe/spacetime": (802, "M"),
    "its own unique combination of energy conditions": (686, "M"), "Not yet": (686, "M"),
    "n's bulk": (1108, "B"), "the bulk of position n": (1108, "B"),
    "The bulk beyond n's plane isn't n's": (1108, "B"),
    "two universes alike in every amount are two (809, 865, 218; the board's reading)": (872, "B"),
}
# quotation -> (file, first line, last line)
QF = {
    "the place where that hole opens again": ("WARPTHEOREM.md", 15, 60),
    "Position n: the place where that hole opens again": ("WARPTHEOREM.md", 15, 60),
    "can be counted apart": ("WARPTHEOREM.md", 15, 285), "a summit or is held": ("PREMISES-998.tsv", 1, 99),
    "or your wish to take 275 up again": ("chainmap.html", 7384, 7384),
    "Taken back at 684": ("chainmap.html", 7391, 7391), "alike in every condition": ("chainmap.html", 559, 559),
    "two skies in one plane, against 684 and 809": ("NEAR-938.md", 23, 23),
    "So the superposition is the README's, not the planes'": ("STATE-938.md", 18, 18),
    "one level top": ("TOPS-953.md", 30, 50), "if only by a trace": ("WARPTHEOREM.md", 200, 206),
}
# plain words between the same marks: names of things, headings, the first page's own phrases that are talked about
PLAIN = {"place", "tie", "and not ours", "One place, one gravity", "one place, one gravity", "arrangement", "Side",
         "one place", "as deep", "as high", "nothing outside", "if", "held", "What gives way", "What stands",
         "the rest"}


def marks(t):
    t = re.sub(r"\n> ?", " ", t)
    return set(re.findall("«([^»]*)»", re.sub(r"\s+", " ", t)))


def quotes_hold(text, extra=()):
    bad = []
    for q in sorted(marks(text)):
        if q in extra or q in PLAIN:
            continue
        if q in Q:
            n, who = Q[q]
            t = item(n)
            pas = re.findall(r'"([^"]*)"', t) if who == "M" else [t]
            ok = any(flat(q).lower() in p.lower() for p in pas)
        elif q in QF:
            f, a, b = QF[q]
            ok = flat(q) in flat(bare(" ".join(read(D + f).split("\n")[a - 1:b])).replace("*", ""))
        else:
            ok = False
        if not ok:
            bad.append(q)
    return bad


def c01(broken=False):
    """every quotation of the first page, word for word, in its item"""
    t = read(D + "DEFINE-1100.md")
    if broken:
        t = t.replace("each cell has its own", "every cell has its own")
    bad = quotes_hold(t)
    return not bad, "%d between marks; not found: %s" % (len(marks(t)), bad)


# phrases of the first page that the check quotes and the seated page no longer has
FIRST = ['*At the one top* no other place has our gravity',
 'M has never said in one sentence what a *position* is',
 'by the definition alone',
 'by what law']


def c02(broken=False):
    """the same for the corrected page and for the check; the first page's phrases told there are found there"""
    first = flat(read(D + "DEFINE-1100.md")).replace("*", "")
    out = []
    for f in ("DEFINE-1100.md", "CHECK-DEFINE-1100.md"):
        t = read(D + f)
        if broken:
            t += " «n's bulk is the whole other side» "
        own = {q for q in marks(t) if flat(q).replace("*", "") in first or q in FIRST}
        out += quotes_hold(t, own)
    return not out, "not found: %s" % out


def c03(broken=False):
    """the theorem of today (statement and register) doesn't name 275, 670, 671, 684 or the other side of our plane"""
    a = next(i for i, l in enumerate(W) if l.startswith("## The theorem now"))
    e = next(i for i, l in enumerate(W) if i > a and "register as it stood at item 247" in l)
    t = "\n".join(W[a:e + (200 if broken else 0)])
    hit = re.findall(r"(?<![\d.,])(?:275|670|671|684)(?![\d])|other side of our plane|across our plane|[Cc]oincid", t)
    return not hit, "lines %d to %d; found: %s" % (a + 1, e, sorted(set(hit)))


TAB = [("W", 433, "M's 684 took that back."), ("W", 1575, "670 and 275 then give way for position 2."),
       ("W", 9191, "The planes coincide everywhere (275)."), ("W", 4997, "Your 275 removes the premise (deduced)."),
       ("W", 1471, "another cell, alike in every condition and in the size of every amount"),
       ("C", 559, "another cell, alike in every condition and in the size of every amount"),
       ("C", 1905, "another cell, alike in every condition and in the size of every amount"),
       ("C", 560, "It shares our plane and our gravity, and it isn't position 2"), ("C", 5915, "It isn't position n."),
       ("C", 1497, "It isn't what stands across our plane: that is a cell which shares our plane and our gravity"),
       ("C", 2127, "is your 275, which you gave up at 684"), ("C", 7384, "is 275, given up at 684"),
       ("C", 7384, "or your wish to take 275 up again"), ("C", 5414, "it is like ours in the size of every amount"),
       ("C", 5914, "It is like ours in every condition"),
       ("B", 402, "So each kind off our plane counts twice, once for each side."), ("C", 5936, "670, for position 2"),
       ("C", 5937, "275, that the two planes coincide everywhere"), ("C", 6779, "and at 684 you took that back"),
       ("C", 7390, "a word on 684"), ("C", 7391, "a word on 684"), ("C", 7391, "Taken back at 684"),
       ("C", 7635, "At 684 you took position 2 back from the other side of our plane.")]


def c15(broken=False):
    """each old text of the table stands at its line, and the corrected page carries it"""
    page = flat(read(D + "DEFINE-1100.md"))
    bad = []
    for f, l, o in TAB:
        k = l + (1 if broken else 0)
        if flat(o).lower() not in bare({"W": W, "C": C, "B": B}[f][k - 1]).lower() or flat(o) not in page:
            bad.append((f, l))
    return not bad, "%d old texts; not at their line: %s" % (len(TAB), bad)


OLD = [("JOIN-701.md", 32), ("BULKWAY-RECORD-722.md", 59), ("OTHERSIDE-684.md", 41), ("NEAR-938.md", 21),
       ("CHECK-NEAR-938.md", 109), ("CHECK-QUESTIONS-939.md", 42), ("GROW-940.md", 82), ("RULED-702.md", 183),
       ("STUDIED-767.md", 213), ("RULINGS-TO-DERIVE.md", 42), ("CHECK-971-DE.md", 128), ("ROWS-971-D.md", 43),
       ("ROWS-971-F.md", 48), ("BUILD-RULINGS-725.md", 372), ("WORDING-700.md", 98)]


def c12(broken=False):
    """fifteen of the older pages, and the note under 938, still tell 275 or 670 as taken back, given up or given way"""
    pat = re.compile(r"(taken|took|given|gave)\s+(it\s+)?(back|up|way)")
    got = []
    for f, l in OLD + ([("BULKLAW-1047.md", 1)] if broken else []):
        ls = read(D + f).split("\n")
        t = " ".join(ls[l - 1:l + 1])
        if pat.search(t.replace("*", "")) and re.search(r"(?<!\d)(275|670)(?!\d)", t):
            got.append(f)
    note = "given up at 684" in item(938)
    return len(got) == len(OLD) + int(broken) and note, "%d pages, note under 938: %s" % (len(got), note)


def date(n):
    t = item(n)[:400]
    return re.search(r"20\d\d-\d\d-\d\d", t).group(0)


def c14(broken=False):
    """the words that settle the two clashes and the minus quarter came later than what they settle"""
    pairs = [(127, 152), (785, 860), (809, 865), (687, 809), (139, 387), (1100, 1108)]
    if broken:
        pairs.append((152, 127))
    bad = [(a, b) for a, b in pairs if not (b > a and date(b) >= date(a))]
    asked = "item 127" in item(152) and "did you picture them as one place" in item(152)
    return not bad and asked, "out of order: %s; 152 asks about 127 itself: %s" % (bad, asked)


def c16(broken=False):
    """form: length of lines, at most 90 lines for the check, the second reader named, no closed item used as a ground"""
    lim = 100 if broken else 121
    bad = []
    for f in ("DEFINE-1100.md", "CHECK-DEFINE-1100.md"):
        for i, l in enumerate(read(D + f).split("\n")):
            if len(l) > lim and not l.startswith("|"):
                bad.append((f, i + 1))
    n = len(read(D + "CHECK-DEFINE-1100.md").rstrip("\n").split("\n"))
    head = "Second reader: CHECK-DEFINE-1100.md" in " ".join(read(D + "DEFINE-1100.md").split("\n")[:3])
    shut = re.search(r"(?<![\d.,])(693|696|762|1076)(?!\d)", read(D + "DEFINE-1100.md"))
    return not bad and n <= 90 and head and not shut, "too long: %s; the check has %d lines" % (bad[:4], n)


# ---- sums ------------------------------------------------------------------------------------------------------------
def c04(broken=False):
    """two planes at one place, each bringing a gravity term of its own: one strength. Apart: two, closing as they meet"""
    rnd = random.Random(4)
    for _ in range(200):
        h0, room, b1, b2 = (Fr(rnd.randint(1, 99), rnd.randint(1, 99)) for _ in range(4))
        if broken:                                       # each plane weighs with its own term alone: two gravities
            k1, k2 = h0 / (room + b1 * h0), h0 / (room + b2 * h0)
        else:                                            # one wave, one sum: both terms stand in it for both
            n = room + b1 * h0 + b2 * h0
            k1, k2 = h0 / n, h0 / n
        if k1 != k2:
            return False, "two strengths at one place"
    # apart by d, on an even bend, heights exp(-2|y|): the ratio runs to 1 as the gap closes, and is 1/2 at ln2/2
    r = [math.exp(-2 * d) for d in (1.0, 0.1, 0.01, 0.001)]
    half = math.log(2) / 2
    ok = all(a < b for a, b in zip(r, r[1:])) and 1 - r[-1] < 0.0021 and abs(math.exp(-2 * half) - 0.5) < 1e-12
    return ok, "one strength in 200 draws; half of ours %.4f l off" % half


def c05(broken=False):
    """all small worlds: unlike strength needs unlike places, always; an unlike pure number (strength x grain^2) doesn't.
    With M's meaning of a place (its amounts, 687) an unlike grain is another cell, and then it does"""
    s1, s2, s3 = True, True, True
    for h0 in (1, 2):
        for h1 in (1, 2):
            for p in (0, 1):
                for q in (0, 1):
                    for g1 in (1, 2):
                        for g2 in (1, 2):
                            hp, hq = (h0, h1)[p], (h0, h1)[q]
                            if broken:
                                hq = hq * g2             # the strength knows who asks
                            if hp != hq and p == q:
                                s1 = False
                            if hp * g1 ** 2 != hq * g2 ** 2:
                                if p == q:
                                    s2 = False
                                if (p, hp, g1) == (q, hq, g2):
                                    s3 = False
    return s1 and not s2 and s3, "by clocks: %s; by pure number: %s; by M's cell: %s" % (s1, s2, s3)


def c06(broken=False):
    """the top can be level: two half pushes, nothing between (constant nought there), even bend outside. Pushes above
    nought, no constant changes sign for the worse, and a whole stretch has the top's height; each lower height twice"""
    gap = Fr(0) if broken else Fr(1)
    def logw(y):
        return -max(Fr(0), abs(y) - gap / 2)
    push = [(Fr(0) - Fr(-1)) / 2] * 2 if gap else [Fr(1)]  # half the kink at each plane, in whole pushes
    bulk = [-6 * s * s for s in (Fr(1), Fr(0), Fr(1))]   # the constant that goes with each slope: -6, 0, -6
    ys = [Fr(i, 40) for i in range(-120, 121)]
    top = [y for y in ys if logw(y) == 0]
    low = [sum(1 for y in ys if logw(y) == -c) for c in (Fr(1, 2), Fr(1), Fr(2))]
    bends = all(logw(a) + logw(c) <= 2 * logw(b) for a, b, c in zip(ys, ys[1:], ys[2:]))
    return len(top) > 1 and min(push) > 0 and max(bulk) <= 0 and bends and low == [2, 2, 2], \
        "%d marks at the top's height; pushes %s; lower heights met %s times" % (len(top), [str(p) for p in push], low)


def c07(broken=False):
    """638's shape 1/(1 + sum |x|/a), any four reaches: along every way from the top a lower height comes just once and
    at a finite distance, so its places make a closed skin round the top"""
    rnd = random.Random(7)
    for _ in range(400):
        a = [rnd.uniform(0.1, 9) for _ in range(4)]
        if broken:
            a[0] = math.inf
        u = [rnd.gauss(0, 1) for _ in range(4)] if rnd.random() < 0.7 else [1.0, 0, 0, 0]
        s = sum(abs(x) / b for x, b in zip(u, a))
        if s <= 0:
            return False, "an open way: the height never falls along it"
        c = rnd.uniform(0.05, 0.95)
        r = (1 / c - 1) / s
        f = [1 / (1 + t * r * s) for t in (0.5, 1.0, 2.0)]
        if not (f[0] > c > f[2] and abs(f[1] - c) < 1e-12 and math.isfinite(r)):
            return False, "not once"
    return True, "400 ways, 400 shapes"


def c08(broken=False):
    """one plane, like sides: H^2 = (push^2 - 1) c^2/l^2. Two whole pushes at one place give 3, two halves nought"""
    h2 = lambda s: s * s - 1
    two = Fr(1) + (Fr(1, 2) if broken else Fr(1))
    return h2(two) == 3 and h2(Fr(1, 2) + Fr(1, 2)) == 0, "two whole: %s, two halves: %s" % (h2(two), h2(Fr(1)))


def powers(m, kmax):
    """traces of the powers of a square whole-number matrix: they fix its list of odds"""
    n, out, p = len(m), [], [r[:] for r in m]
    for _ in range(kmax):
        out.append(sum(p[i][i] for i in range(n)))
        p = [[sum(p[i][k] * m[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
    return out


def gram(rows):
    return [[sum(x * y for x, y in zip(a, b)) for b in rows] for a in rows]


def c09(broken=False):
    """a sure whole of three parts: ours (A, 3), n's own place (P, 2), what lies beyond it (R, 3). A has the same list as
    P and R together, but another one than P alone; and a whole that isn't sure has no such likeness"""
    rnd = random.Random(9)
    t = [[[rnd.randint(-4, 4) for _ in range(3)] for _ in range(2)] for _ in range(3)]
    ra = gram([[t[a][p][r] for p in range(2) for r in range(3)] for a in range(3)])
    rpr = gram([[t[a][p][r] for a in range(3)] for p in range(2) for r in range(3)])
    rp = gram([[t[a][p][r] for a in range(3) for r in range(3)] for p in range(2)])
    other = ra if broken else rp
    same = powers(ra, 6) == powers(rpr, 6)
    unlike = powers(ra, 6) != powers(other, 6)
    # not sure: mix in a second state, two wholes at even odds
    t2 = [[[rnd.randint(-4, 4) for _ in range(3)] for _ in range(2)] for _ in range(3)]
    ma = gram([[x[a][p][r] for x in (t, t2) for p in range(2) for r in range(3)] for a in range(3)])
    mpr = gram([[x[a][p][r] for x in (t, t2) for a in range(3)] for p in range(2) for r in range(3)])
    mixed = powers(ma, 6) != powers(mpr, 6)
    return same and unlike and mixed, "A = P+R: %s; A = P: %s; a mixed whole unlike: %s" % (same, not unlike, mixed)


def c10(broken=False):
    """the part across our plane counts in every strength by the same share, whoever asks, the shape held as it is: so the
    share can't say whose that part is"""
    rnd = random.Random(10)
    for _ in range(200):
        near, far = Fr(rnd.randint(1, 50)), Fr(rnd.randint(1, 50))
        hs = [Fr(rnd.randint(1, 30), 31) for _ in range(5)]
        gain = [(h / (near + (far * h if broken else 0))) / (h / (near + far)) for h in hs]
        if len(set(gain)) != 1:
            return False, "the share hangs on who asks"
    return True, "one share for all five in 200 draws"


def throat(x, n=12000):
    """the hole's throat as the record has it (m = 1, l = 2/x): two ways of time and run bent -1, a ball bent +1, out of
    our plane with its own push alone, by Einstein's law in an empty bulk. Returns the greatest push that a plane held at a
    depth can have there, in ours. Own equations and own steps."""
    l = 2.0 / x
    def f(s):
        a, p, r, q = s
        return (p, 4 * a / l ** 2 - 1 / a - p * p / a - 2 * p * q / r,
                q, 4 * r / l ** 2 + 1 / r - q * q / r - 2 * p * q / a)
    s, h, best = (2.0, -2.0 / l, 2.0, -2.0 / l), 1.0 / (n / 2), -9.0
    for _ in range(4 * n):
        k1 = f(s)
        k2 = f([u + h / 2 * v for u, v in zip(s, k1)])
        k3 = f([u + h / 2 * v for u, v in zip(s, k2)])
        k4 = f([u + h * v for u, v in zip(s, k3)])
        s = [u + h / 6 * (v + 2 * w + 2 * y + z) for u, v, w, y, z in zip(s, k1, k2, k3, k4)]
        if s[0] < 0.02 or s[2] < 0.02 or abs(s[1]) > 300 or abs(s[3]) > 300 or any(v != v for v in s):
            break
        best = max(best, l * (s[1] / s[0] + 2 * s[3] / s[2]) / 3)
    return best


def c11(broken=False):
    """the floor on l that W4997 withdraws: a plane held at a depth in the throat, with a push q of its own, has energy left
    above nought only if l > (2/x) m. x is 0.23415 for q = -1/4, 0.1632 for q = 0, 0.07389 for q = +1. So taking the minus
    quarter away doesn't lift the floor; it raises it. At both l in use the hole is far too narrow for it to bite"""
    marks_ = [(-0.25, 0.23415), (0.0, 0.16319), (1.0, 0.073892)]
    if broken:
        marks_ = [(1.0, 0.23415), (0.0, 0.16319), (-0.25, 0.073892)]
    ok, out = True, []
    mlp = math.sqrt(math.log(2) / math.pi) / 2           # m of a hole for one bit, in Planck lengths
    for q, x in marks_:
        up, dn = throat(x * 0.997), throat(x * 1.003)
        ok = ok and up > q > dn
        out.append("q %+.2f: l > %.2f m = %.2f l_P" % (q, 2 / x, 2 / x * mlp))
    use = [8.5e-18 / 0.667e-9, 2.1e-16 / 10.607e-6]
    ok = ok and max(use) < 1e-6 < 0.0738
    return ok, "; ".join(out) + "; in use 2m/l = %.0e, %.0e" % tuple(use)


def c13(broken=False):
    """B5a by itself: a flat plane from which the bulk shrinks away on both sides has a push above nought, for any reach on
    either side, so for every l; a ray that crosses it gathers push x (its speed across)^2, plus plain matter's share"""
    rnd = random.Random(13)
    for _ in range(500):
        l1, l2 = Fr(rnd.randint(1, 900), rnd.randint(1, 900)), Fr(rnd.randint(1, 900), rnd.randint(1, 900))
        s1, s2 = -1 / l1, (1 / l2 if broken else -1 / l2)        # slopes going away from the plane
        push = -(s1 + s2) / 2
        k, m = Fr(rnd.randint(1, 9), 7), Fr(rnd.randint(0, 9), 5)
        if not (push > 0 and push * k * k + m > 0):
            return False, "a push under nought"
    return True, "500 pairs of reaches"


ALL = [c01, c02, c03, c04, c05, c06, c07, c08, c09, c10, c11, c12, c13, c14, c15, c16]


def main():
    good = caught = 0
    for f in ALL:
        ok, what = f()
        good += bool(ok)
        print("%s %-5s %s" % (f.__name__, "holds" if ok else "FAILS", what))
    print("checks: %d of %d hold" % (good, len(ALL)))
    for f in ALL:
        try:
            ok, _ = f(True)
        except Exception as e:                            # a broken copy may also stop
            ok = False
        caught += not ok
        if ok:
            print("%s: broken copy NOT caught" % f.__name__)
    print("broken copies caught: %d of %d" % (caught, len(ALL)))
    return good == caught == len(ALL)


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
