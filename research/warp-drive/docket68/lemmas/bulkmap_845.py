#!/usr/bin/env python3
"""bulkmap_845.py -- every number that the map of the bulk draws (items 845 to 856). Pages: bulkmap.html, BULKMAP-845.md.

Nothing new is worked here. The laws are the seated scripts' own (lemmas/edges_845.py, check_edges_845.py and
bulkmap_815.py, imported by path and never copied); the marks of being stable come from EDGES-845-STABLE.tsv, the studied
places from MAPAUDIT-845.tsv, the points and the chances from EDGES-845.tsv and CHANCE-852.tsv.

Units: g, push, light: over ours.  A life is written as L = log10 of seconds.  Pairs: smallest; largest l.  Codes that
stand in place of a life: 900 stands still for ever, 901 thins out without end, 902 not known (our laws end), 903 as
long as the one that it leans on, null: nothing can be there.

exact    : a push that misses (pi L/c); 1/g; sides; depth; counts; the strong edge; the stair with one constant.
computed : jumps through a wall at half the least, one constant (CHECK-EDGES-845, k7).
READ     : the lightest wall by our own plane's shedding (912); the marks, the places,
           a = 1.5 to 6 l5, 9 nm; 44 um for the foot with a value of 649's field, poles' weight.

python3 bulkmap_845.py --selftest | --mutants | --data | --put PAGE      (--put writes the data into the page)
The docket is looked for beside this file, one folder up, and from the working folder upwards; or set DOCKET68.
"""
import json
import math
import os
import re
import sys

import numpy as np

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))


def docket():
    tries = [os.environ.get("DOCKET68", ""), HERE, os.path.dirname(HERE)]
    at = os.getcwd()
    while at != os.path.dirname(at):
        tries += [at, os.path.join(at, "docket68")]
        at = os.path.dirname(at)
    for t in tries:
        if t and os.path.exists(os.path.join(t, "EDGES-845-STABLE.tsv")):
            return t
    sys.exit("the docket isn't found: run from inside it, or set DOCKET68")


D68 = docket()
sys.path.insert(0, os.path.join(D68, "lemmas"))
import bulkmap_815 as B8  # noqa: E402
import check_edges_845 as CE  # noqa: E402
import edges_845 as E8  # noqa: E402

C, LP, TP, AGE, LH, ELLS, WALLS = E8.C, E8.LP, E8.TP, E8.AGE, E8.LH, E8.ELLS, E8.WALLS
LN10 = math.log(10)
STILL, THIN, UNSURE, LEANS = 900, 901, 902, 903
YEAR = E8.YEAR
BAD = ""


def bad(name):
    return BAD == name


def table(name):
    with open(os.path.join(D68, name), encoding="utf-8") as fh:
        rows = [v.rstrip("\n").split("\t") for v in fh]
    return [dict(zip(rows[0], r)) for r in rows[1:]]


def r4(v):
    return None if v is None else float("%.4g" % v)


def ten(v, d=1):
    """4 x 10^-18, in plain signs"""
    m, e = ("%.*e" % (d, v)).split("e")
    m = m.rstrip("0").rstrip(".")
    up = str(int(e)).translate(str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻"))
    return ("" if m == "1" else m + " × ") + "10" + up


# ---- lives -----------------------------------------------------------------------------------------------------------
def fall(g, push, i):
    """log10 s till a sky falls in whose push is `push` of ours at gravity g (exact); None if it doesn't."""
    q = g * g - push * push
    return math.log10(math.pi * ELLS[i] / C / math.sqrt(q)) if q > 0 else None


def same_miss(g):
    """The push short by one like part for all, the part that would end us at our age: 1/g (exact)."""
    return math.log10(AGE) - (1 if not bad("miss_square") else 2) * math.log10(g)


def part_for_age(i):
    return 1 - math.sqrt(1 - (math.pi * ELLS[i] / (C * AGE)) ** 2) or 0.5 * (math.pi * ELLS[i] / (C * AGE)) ** 2


def us_jump(i):
    return E8.exponent(ELLS[i] / LP)


def by_jump(g, i):
    """One constant, one wall at half our least, fine steps (CE.fine): log10 s, or None if there is no jump."""
    f = CE.fine(g) if not bad("jump_other_way") else CE.fine(1 / g)
    return None if math.isinf(f) else us_jump(i) * f / LN10


def bound_of_print(g, i):
    """At most this for a sky that grows, by print: pi n^2/(2h + h^2), our own push kept, g under 1."""
    return math.pi * (ELLS[i] / LP) ** 2 * g ** -3 / (1 / g ** 2 - 1) / LN10


def strong(i):
    """The most gravity, walls of 6 and of 1.5 l5; the grain and l/a for each."""
    out = []
    for m in reversed(WALLS):
        d = E8.strong_end(ELLS[i], m)
        g = d["g"] * (1 if not bad("edge_moved") else 10)
        out.append(dict(g=g, deep=d["g_deep"], l8=d["l8"], wide=d["reach"] / d["l8"], beats=math.pi * d["n"], r=d["r"]))
    return out


def strong_push():
    """Our plane's push at the strongest, over ours: half the bulk's bend, as hard as a wall (exact)."""
    ends = [math.sqrt(1 + 3 * e["r"] ** 2) / 2 for e in (strong(0)[0], strong(1)[1])]
    return "%s to %s" % tuple(ten(v if not bad("push_stays") else 9, 0) for v in ends)


def lean_life(i):
    """READ, CHECK-SLOPE-839: when the stronger one goes, our whole sky falls in (example of twice our gravity)."""
    row = next(r for r in table("EDGES-845.tsv") if r["name"].startswith("on the slope"))
    return float(row["log10_life_s_" + ("small", "large")[i]])


def curves(us, gravity, end=None):
    """The six life lines of a ruler that acts by gravity(place, l): push fits, misses, ours; no light wall, one."""
    out = {}
    for wall in (0, 1):
        for state in ("fit", "hair", "ours"):
            two = []
            for i in (0, 1):
                line = []
                for u in us:
                    g = gravity(u, i)
                    if g is None or end and g > end[i][1]["g"] * (1 + 1e-6):
                        line.append(None)
                        continue
                    grown = by_jump(g, i) if wall else None
                    if state == "fit":
                        narrow = end and ELLS[i] / g / end[i][0]["l8"] < 10
                        v = UNSURE if narrow else STILL if grown is None else grown
                    elif state == "hair":
                        v = same_miss(g)
                    elif g > 1 + 1e-9:
                        v = fall(g, 1, i)
                    else:
                        v = THIN if not wall else grown if g > 1 - 1e-9 else min(grown, bound_of_print(g, i))
                    line.append(v)
                two.append([r4(v) for v in line])
            out[state + str(wall)] = two
    goes = lambda u, i: None if gravity(u, i) is None else r4(lean_life(i) - math.log10(gravity(u, i)))
    out["lean"] = [[goes(u, i) for u in us] for i in (0, 1)]
    return out


def ruler_g(lo, hi, step, extra):
    end = [strong(i) for i in (0, 1)]
    us = {round(lo + step * k, 4) for k in range(int(round((hi - lo) / step)) + 1)}
    us |= {round(v, 4) for v in extra}
    if hi > 10:
        us |= {round(math.log10(e["g"]) - 5e-5, 4) for two in end for e in two}
    us = sorted(us)
    d = dict(u=us, lo=lo, hi=hi)
    d.update(curves(us, lambda u, i: 10 ** u, end if hi > 10 else None))
    d["edge"] = [[r4(math.log10(e["g"])) for e in two] for two in end] if hi > 10 else None
    return d


def ruler_miss():
    """How far the push is off, at our own gravity. On the ruler: -(e + 80)/80 left, + right, e = log10 of the part."""
    es = [-80 + 2.5 * k for k in range(33)]
    left = [(-(e + 80) / 80, -10 ** e) for e in reversed(es)]
    most = math.sqrt(2) - 1                                 # there the sky is as small as the reach
    right = [((e + 80) / 80, 10 ** e) for e in es if e < -0.383] + [((80 + math.log10(most)) / 80, most)]
    pts = [p for p in left if p[0] < 0] + [(0, 0.0)] + [p for p in right if p[0] > 0]
    d = dict(u=[r4(p[0]) for p in pts], lo=-1, hi=1)
    for wall in (0, 1):
        two = []
        for i in (0, 1):
            line = []
            for _, h in pts:
                if h < 0:
                    v = math.log10(math.pi * ELLS[i] / C) - 0.5 * math.log10(-E8.sky(h) if abs(h) > 1e-15 else 2 * -h)
                else:
                    v = us_jump(i) / LN10 if wall else STILL if h == 0 or bad("over_stands") else THIN
                line.append(r4(v))
            two.append(line)
        d["fit" + str(wall)] = two
    place = lambda h: r4(math.copysign((math.log10(abs(h)) + 80) / 80, h))
    d["us"] = [place(0.5 * (e / LH) ** 2) for e in ELLS]
    d["band"] = [[place(-part_for_age(i)), place(0.5 * (ELLS[i] / (C * AGE)) ** 2)] for i in (0, 1)]
    return d


def ruler_sides():
    """How alike the two sides are; the steeper side as ours."""
    us = [round(-1 + 0.05 * k, 2) for k in range(41)]
    d = dict(u=us, lo=-1, hi=1)
    for wall in (0, 1):
        fit, hair, ours = [], [], []
        for i in (0, 1):
            j = r4(us_jump(i) / LN10)
            fit.append([LEANS if t <= 0 else j if wall else STILL for t in us])
            hair.append([LEANS if t <= 0 else r4(math.log10(AGE) - 0.5 * math.log10(t)) for t in us])
            ours.append([THIN if not wall else j for t in us])
        d["fit" + str(wall)], d["hair" + str(wall)], d["ours" + str(wall)] = fit, hair, ours
    d["lean"] = [[r4(lean_life(i)) if t <= 0 else None for t in us] for i in (0, 1)]
    return d


def ruler_wall():
    """The lightest wall over the least that would bar our own jump: it, and nothing else, ends a universe that fits."""
    us = {round(-12 + 0.25 * k, 3) for k in range(53)}
    us = sorted(us | {round(math.log10(v), 5) for v in (0.8, 0.9, 0.99, 0.999)})
    d = dict(u=us, lo=-12, hi=1)
    two = []
    for i in (0, 1):
        line = []
        for u in us:
            t = 10 ** u
            line.append(STILL if t >= 1 - 1e-9 and not bad("wall_never_bars") else
                        r4(E8.log_life(ELLS[i] / LP, 1.5, min(t, 0.99999)) + math.log10(TP)))
        two.append(line)
    d["fit0"] = d["fit1"] = two
    d["us"] = [r4(math.log10(least_wall(i) if bad("bubble_only") else SHED[i])) for i in (0, 1)]
    return d


# READ (912, CHECK-FELT-912.md, 1, its k08): by 729's law our own plane sheds a light wall long before a bubble comes in
# from the bulk. The lightest wall that our age allows then, two steps, weakest heavy field; over the least. Estimate.
SHED = (0.0044, 0.19)


def least_wall(i):
    """The lightest wall that our age allows by a bubble out in the bulk alone (EDGES' and CHECK-EDGES' own laws)."""
    e = ELLS[i]
    size = lambda v: CE.bubble(1, 1.5, 0.5 * 10 ** v)[1] * e
    f = lambda v: math.pi * CE.F(1.5, 10 ** v) * (e / LP) ** 2 - CE.tries(e, size(v))
    return 10 ** CE.brentq(f, -14, -3)


def ruler_light():
    us = sorted({round(-1 + 0.1 * k, 2) for k in range(22)} | {round(math.log10(v), 4) for v in (0.2, 0.305, 0.65, 12)})
    d = dict(u=us, lo=-1, hi=1.1)
    d.update(curves(us, lambda u, i: 1.0))
    return d


def ruler_filling():
    """Magnetism's filling, x of the depth's own part; gravity as the root of 1 + x (exact). u = log10(1 + x)."""
    us = sorted({round(-2 + 0.25 * k, 3) for k in range(25)} | {round(math.log10(v), 5) for v in (0.25, 4)})
    d = dict(u=us, lo=-2, hi=4)
    d.update(curves(us, lambda u, i: 10 ** (u * (0.5 if not bad("filling_full") else 1))))
    return d


def by_walls(h, i, m=1.5):
    """Gravity over ours if each wall, of reach m l5, pushes less by the part h and the constant stays (E8.family)."""
    r = ELLS[i] / (m * E8.l5(ELLS[i]))
    return (1 - h) ** 3 * math.sqrt(1 + 3 * r * r * h * (2 - h) * (1 if not bad("walls_deaf") else 0))


def ruler_walls():
    """How much less the walls push, u = log10 of the part; to 0.134, where gravity is the most there can be."""
    most = math.log10(1 - math.sqrt(0.75))
    part = lambda i: CE.brentq(lambda h: by_walls(h, i) - 2, 1e-45, 1e-20, xtol=1e-60, rtol=1e-12)
    twice = [r4(math.log10(part(i))) for i in (0, 1)]
    us = sorted({float(k) for k in range(-42, -1)} | {round(most, 5)} | set(twice))
    d = dict(u=us, lo=-42, hi=0, twice=twice, end=r4(most))
    d.update(curves(us, lambda u, i: by_walls(10 ** u, i), [strong(i) for i in (0, 1)]))
    d["g"] = [[r4(by_walls(10 ** u, i)) for u in us] for i in (0, 1)]
    return d


def ruler_lines(lines):
    """Lines through a universe's own sky, u = log10 of lines in a square metre, up to what our plane can bear."""
    top = [r4(math.log10(v)) for v in lines]
    us = sorted({float(k) for k in range(0, 46)} | set(top))
    d = dict(u=us, lo=0, hi=45, top=top)
    d.update(curves(us, lambda u, i: 1.0 if u <= top[i] else None))
    return d


# ---- picture A: the board --------------------------------------------------------------------------------------------
LIGHT = dict(y=0.305, b=0.2)


def poles(light):
    return (1 / (2 * CE.ALPHA * light)) ** (2 if not bad("pole_once") else 1)


RULERS = [
    # id, name in two lines, kind (or the word for the other step), what it does to a life, range, how sure, free?
    ["g", ["Gravity", "its leak"], "ratio", ["a push that", "misses ends a", "weak one later"],
     "Never quite nought; at the most {g} times ours", "exact",
     "Free. The leak, the depth, Planck length, light's pace by the shared beat and what an energy counts for all go "
     "along with it."],
    ["push", ["Its plane's", "push"], "ratio", ["it decides first:", "short falls in,", "a hair over", "thins out"],
     "One that fits goes along with gravity, to {push} times ours; to 9 by the law we wrote at 729, if our heavy "
     "field's strength is one. To last our age it "
     "has to fit to 1 part in {fit}", "exact", "Free. What it misses by is that universe's dark energy."],
    ["sides", ["How alike", "the two sides"], "ratio", ["gravity its", "own, or a", "neighbour's"],
     "From 1, alike, over 0 to below 0, leaning on a stronger one", "exact",
     "Free, if a wall steps or a filling differs. If not, it is 1. Ours is still to be shown."],
    ["walls", ["The walls'", "push"], "ratio", ["a hair less:", "more gravity.", "A hair more:", "to nought"],
     "From 0.87 of ours, the most gravity there can be, to a hair over ours (1 part in 10³³ to 10⁴⁰), gravity nought",
     "exact",
     "Tied to gravity and to the plane's own push by the bulk's one constant."],
    ["wall", ["The lightest", "wall there is"], "ratio", ["light: a jump", "can end it.", "Heavy: none"],
     "Ours is over {wall} of the least by 729, or we'd be gone (estimate)", "exact law; the range an estimate",
     "One for the whole bulk."],
    ["light", ["Light's", "strength"], "ratio", ["its sky: none.", "It decides", "what lasts in it"],
     "0.20 to 1 among your places; to 9 by 729 (read)", "exact", "Free, unless 729 ties it to gravity."],
    ["mag", ["Magnetism:", "poles' pull"], "ratio", ["by gravity and", "the fit; its", "ruler is below"],
     "Five scales, below", "exact", "Three scales go along with gravity and light's strength, two are its own."],
    ["electron", ["Electron's", "charge"], "ratio", ["its sky: none.", "At half, no", "hydrogen"],
     "Whole steps of a least charge", "exact", "Free."],
    ["nu", ["Neutrinos'", "weight"], "heavy", ["its sky: none.", "Past 33 MeV", "every neutron", "stays"],
     "From ours, under 0.45 eV each, to 33 MeV. Past that nothing more changes",
     "computed by two hands (866); nobody has seen the neutrino's other half",
     "Free, as far as we know. How the bulk carries it is open: a tie of the plane's own, or an edge that it brings "
     "along (869)."],
    ["sign", ["Which side:", "the sign"], "turned", ["none"], "Two values", "by you, 694", "Free."],
    ["shells", ["The law of", "its shells"], "other", ["none"], "With the exceptions of our table, or without",
     "by you, 219", "Free."],
]
ENDS = dict(g=["to 10¹⁶; 10¹⁹", "to nought"], push=["to 10¹⁶; 10¹⁹", "to none"], sides=["", "0 and below"],
            walls=["", "0.87 to 1"], wall=["any", "any"], light=["9, by 729", ""], mag=["", ""], electron=["", ""])


def places():
    """The eleven studied places. v: where they leave ours; alt: a second reading that the record keeps."""
    mag = lambda k: r4(poles(LIGHT[k]) / poles(1))
    weak = lambda k: (dict(light=LIGHT[k], mag=mag(k)), dict(push=LIGHT[k], g=LIGHT[k]))
    tie = "Light's strength is %s of ours. If the law of 729 ties them, push and gravity are %s too."
    brief = ("As built it is a short one: hydrogen's electron would go round not once; 400 times. "
             "If its push fits, as ours.")
    over = "Nothing round us is stronger than a top. It needs an arrangement of its own, or we lean on it."
    fits, behind = ["if its push fits", "stronger"], ["as built, with our push", "behind"]
    P = [                                               # id, sign, name, v, alt, what differs, what lasts, marks, known
        ["x", "x(n)", "Our universe", {}, {},
         "Every ruler at 1: it is the yardstick.",
         "82 of the first 90 elements last. Stars, water, us.", [["", "ours"]], "We are here."],
        ["y", "y(n)", "", *weak("y"), tie % ("0.31", "0.31"),
         "Elements 121 to 240. No hydrogen.", [["", "ye"]], ""],
        ["z", "z(n)", "", dict(nu=3), {},                 # 3 is only where the picture puts "heavy"
         "Its three neutrinos are heavy, over 33 MeV. Its weak force is on, as ours (by you, 869).",
         "All 120, every atom with twice the neutrons (690). For the heaviest, spare neutrons must cost a quarter less "
         "(computed).", [["", "z"]], ""],
        ["a", "a(n)", "", dict(electron=0.5), dict(electron=1, light=0.25),
         "The electron's charge is half of ours. A second reading: light's strength at a quarter, and a proton "
         "of two steps.",
         "Up to 90 elements, and no hydrogen.", [["", "a"]], ""],
        ["b", "b(n)", "", *weak("b"), tie % ("0.20", "0.20"),
         "Elements 1 to 360.", [["", "b"]], ""],
        ["c", "c(n)", "", dict(sign=0), {},
         "One sign is turned. All amounts are ours.",
         "Antimatter, as lasting as our matter (measured).", [["", "c"]],
         "The next plane beside us. As strong as ours, it would share our top."],
        ["d", "d(n)", "", dict(g=0.5, push=0.5), {},
         "Half our gravity. In a bend of its own it needs half our push.",
         "Our elements. A star like the Sun lasts 16 times as long (read).",
         [["with a bend of its own", "weaker"], ["0.35 of ℓ down our own depth", "depth"]],
         "In our bulk its place is a potential one: 0.35 of ℓ down."],
        ["e", "e(n)", "", *weak("y"),
         tie % ("0.31", "0.31") + " Alike with y(n) in every amount.",
         "Elements 1 to 240.", [["", "ye"]], ""],
        ["2b", "2b", "", dict(g=2), dict(push=2),
         "Twice our gravity. As it was built it has our push. To stand it needs twice ours.",
         brief, [behind, fits], over],
        ["2c", "2c", "", dict(g=2, shells=0), dict(push=2),
         "Twice our gravity, and shells without the exceptions of our table.",
         brief[:-1] + ", with other shells.", [behind, fits], over],
        ["2P", "2P", "", dict(g=2, push=0.25), dict(push=2),
         "Twice our gravity, by a longer Planck length. As it was built it has a quarter of our push.",
         brief, [["as built, with a quarter of our push", "behind"], fits], over],
    ]
    out = []
    for i, short, name, v, alt, diff, holds, rows, known in P:
        g, p = v.get("g", 1), v.get("push", 1)
        times = [fall(g, p, k) for k in (0, 1)]
        if i == "x":
            life = "Its push is a hair over the fit, so its sky thins out and has no end (exact)."
        elif times[0]:
            life = "As built it falls in within %s; %s seconds (exact). If its push fits, it has no end." % tuple(
                ten(10 ** t, 0) for t in times)
        elif i == "d":
            life = ("If its push fits, no end. With a like miss it lasts twice as long as we would (exact). By "
                "depth in our own "
                    "bulk it has as many Planck beats as we have, and 0.71 times as many seconds by its own clock "
                    "(exact).")
        elif i == "z":
            life = "As ours, if it began cool. A hot beginning would drown it in neutrinos (estimate)."
        else:
            life = "As ours. What it differs in does nothing to a sky (exact)."
        out.append(dict(id=i, short=short, name=name, v=v, alt=alt, diff=diff, holds=holds, life=life, rows=rows,
            known=known or
                        "Not known. It could be at any place where a plane with these amounts lies."))
    return out


# ---- in what way stable ----------------------------------------------------------------------------------------------
WAYS = [["shape", "Shape", "No small shake grows."],
        ["sky", "Sky", "It neither falls in nor flies apart."],
        ["own_gravity", "Own gravity", "It keeps its gravity if a neighbour goes."],
        ["no_jump", "No jump", "Nothing can jump it to a deeper bulk."],
        ["push_by_a_law", "Push", "A law keeps its push at the fit, and not just a match."],
        ["matter", "Matter", "Its elements last ten billion years."],
        ["light", "Light", "Its light stays on its plane."],
        ["magnetism", "Lines", "Its magnetic lines stay."],
        ["depth", "Depth", "It stays at its depth."]]
HALF, TWO, WEAK, FAINT = (math.log10(v) for v in (0.5, 2, 0.305, 0.2))
ROWS = [                                                # id, how its line starts in the seated table, name, mark, place
    ["ours", "ours as adopted", "x(n), our universe", "x(n)", dict(g=0, sides=1, light=0, mag=0)],
    ["weaker", "weaker, push fits", "d(n), in a bend of its own", "d(n)", dict(g=HALF, sides=1)],
    ["depth", "by depth", "d(n), by depth", "d(n) by depth", dict(g=HALF)],
    ["stronger", "stronger, push fits", "2b, 2c, 2P, if the push fits", "2b, 2c, 2P",
     dict(g=TWO, sides=1, walls="twice")],
    ["behind", "push left behind", "2b, 2c, 2P, as built", "2b, 2c, 2P", dict(g=TWO, sides=1, walls="twice")],
    ["strongest", "the strongest", "The strongest, if it fits", "the strongest", dict(g="top")],
    ["deepest", "the deepest", "The deepest, if it fits", "the deepest", dict(g="deep")],
    ["unlike", "own summit", "A top, sides half alike", "half alike", dict(g=math.log10(2 / 3), sides=0.5)],
    ["slope", "on a slope", "On the slope of a stronger one", "on a slope", dict(g=0, sides=-0.41)],
    ["cell", "a cell of 729", "A cell of 729's law", "729's cell", dict(g=math.log10(1.5), light=math.log10(1.5))],
    ["room", "a closed room", "A closed room with lines", "a closed room", dict()],
    ["ye", "y(n), e(n)", "y(n) and e(n)", "y(n), e(n)", dict(g=0, light=WEAK)],
    ["b", "b(n)", "b(n)", "b(n)", dict(g=0, light=FAINT)],
    ["z", "z(n)", "z(n)", "z(n)", dict(g=0, light=0)],
    ["a", "a(n)", "a(n)", "a(n)", dict(g=0, light=0)],
    ["c", "c(n)", "c(n)", "c(n)", dict(g=0, light=0)]]


def grade(text):
    """F yes, E no, H only if or in part, W not worked, N doesn't apply -- from the seated table's own words."""
    if text == "-":
        return "N"
    if text == "?" or text.startswith("law at its limit"):
        return "W"
    if text.startswith(("no", "beside us", "size yes")):    # the room: only its size is kept, its push isn't
        return "E"
    if text.startswith("yes") and not text.startswith("yes, if"):
        return "F"
    return "H" if not bad("if_is_yes") else "F"


def words(row, way, mark):
    """The sentence behind a mark. Said from the seated table; where that has one word, from EDGES-845.md, 9."""
    own = {
        ("ours", "shape"): "Yes, by the sums: small shakes, thin walls (read).",
        ("ours", "sky"): "No. It flies apart slowly, 2.7 times wider in 17.5 billion years.",
        ("ours", "own_gravity"): "Only if both our sides fall away. That is still to be shown (705).",
        ("ours", "push_by_a_law"): "No. It fits to 1 part in 10⁷¹; 10⁶², by a match. The balance of 653 asks for the "
        "fit (our words, your yes, no proof), and the law we chose for your lightweight field would bring us to it in "
        "the end. Nothing we know makes it from the start; that a universe as old as ours has to fit is exact (968).",
        ("ours", "matter"): "Most of it: 82 of the first 90 elements last.",
        ("ours", "depth"): "Doesn't apply. It is the yardstick for depth.",
        ("depth", "sky"): "No. It flies apart as ours does.",
        ("depth", "own_gravity"): "No. It leans on us, if we are a top ourselves.",
        ("behind", "sky"): "No. It falls in at once if its push is too small, and flies apart if it is too large.",
        ("behind", "own_gravity"): "None that reaches far.",
        ("behind", "push_by_a_law"): "No. Its push was left behind, so it doesn't fit.",
        ("behind", "matter"): "No. It has no time for any.",
        ("strongest", "shape"): "Not worked. It is 2 to 4 of the bulk's grains wide, and our laws end there.",
        ("strongest", "sky"): "Yes. Push and pull are equal, so it stands by the sum. Our laws end there.",
        ("deepest", "sky"): "Yes. Push and pull are equal, so it stands by the sum. Our laws end there.",
        ("deepest", "shape"): "Not worked. Our laws end there.",
        ("deepest", "no_jump"): "Yes, whatever the wall. Nothing lies deeper, so there is nothing to jump to.",
        ("slope", "sky"): "Only if both pushes fit. If the stronger one goes, its whole sky falls in.",
        ("slope", "own_gravity"): "No. It leans on the stronger one.",
        ("slope", "depth"): "No. The stretch between the two has to be held stiff, and we know nothing that does it.",
        ("cell", "push_by_a_law"): "Yes, by a law, but a tuned one, and the bulk's one constant has to step.",
        ("cell", "matter"): "In part. Light's strength goes along with gravity, so other elements last.",
        ("room", "shape"): "In part. Breathing as a whole, yes; against lumps, not always (published work).",
        ("room", "sky"): "No, but for a match.",
        ("room", "push_by_a_law"): "No. Only its size is kept, by the lines. Its push isn't.",
        ("room", "magnetism"): "Yes. Its lines go round the room and can't slip off.",
        ("weaker", "matter"): "As ours: 82 of the first 90. Stars form down to a hundred-thousandth of our gravity "
         "(estimate).",
        ("stronger", "matter"): "As ours: 82 of the first 90. Stars form up to 40 or 120 times our gravity (estimate).",
        ("ye", "matter"): "Yes, more than ours: up to 240 elements.",
        ("b", "matter"): "Yes, more than ours: up to 360 elements.",
        ("z", "matter"): "Yes, more than ours: all 120, for no neutrino can leave with a spare neutron's count.",
        ("a", "matter"): "In part: up to 90, but no hydrogen.",
        ("c", "matter"): "As ours, and measured: antimatter lasts as matter does.",
    }
    if (row, way) in own:
        return own[row, way]
    general = {
        ("shape", "F"): "Yes. No small shake grows, by the sums we have.",
        ("sky", "F"): "Yes. Push and pull are equal, so it stands.",
        ("sky", "H"): "Only if its push fits its pull.",
        ("own_gravity", "F"): "Yes. It needs no neighbour for it.",
        ("own_gravity", "H"): "Only if it is a top of its own.",
        ("no_jump", "H"): "Only if the bulk has no wall lighter than the least for this jump. None is known.",
        ("push_by_a_law", "H"): "Only if a law like your 653 keeps push and pull together. No mechanism is known.",
        ("matter", "H"): "As ours: 82 of the first 90 elements last.",
        ("light", "H"): "Only if the bulk's magnetic filling keeps its light there, as you ruled at 676.",
        ("magnetism", "H"): "Only if that same filling keeps its lines.",
        ("depth", "E"): "No. Something has to hold it at its depth. Your own field of 649 can, if it has a value of "
        "its own on each plane.",
        ("depth", "N"): "Doesn't apply. It has a bend of its own.",
    }
    if way == "light" and row in ("ye", "a", "b"):
        return "Only if something carries light of that strength. None is known."
    if mark == "W":
        return "Not worked."
    return general[way, mark]


def stable():
    rows = {r["place"]: r for r in table("EDGES-845-STABLE.tsv")}
    out = []
    for i, start, name, tag, at in ROWS:
        key = [k for k in rows if k.startswith(start)]
        assert len(key) == 1, start
        marks = [grade(rows[key[0]][w[0]]) for w in WAYS]
        edge = lambda v: [r4(math.log10(strong(j)[1]["g" if v == "top" else "deep"])) for j in (0, 1)]
        find = lambda v: ruler_walls()["twice"] if v == "twice" else edge(v) if isinstance(v, str) else r4(v)
        here = {k: find(v) for k, v in at.items()}
        told = [words(i, w[0], m) for w, m in zip(WAYS, marks)]
        out.append(dict(id=i, name=name, tag=tag, m="".join(marks), w=told, at=here))
    return out


# ---- magnetism's ruler with five scales ------------------------------------------------------------------------------
def magnet():
    push = [CE.our_push(e) for e in ELLS]
    lines = [math.sqrt(8e-7 * math.pi * p) * 2 * 1.602176634e-19 / (4 * math.pi * CE.HB) for p in push]
    weight = lambda p, li: CE.pole(push[1] * p, li) / CE.pole(push[1])
    y, b = LIGHT["y"], LIGHT["b"]
    lg = lambda v: r4(math.log10(v))
    return [
        dict(name="The bulk's filling", own=0, lo=-1.3, hi=1.3, ticks=[[lg(0.1), "a tenth"], [0, "1"], [1, "10"]],
             unit="Drawn by the gravity that follows from it, over ours.", say="No figure for ours: 0 as taken. "
             "Gravity goes as the root of 1 plus the filling (exact).",
             marks=[[-1.3, "−1: nought", 0], [0, "0: ours", 1], [lg(2), "3: twice", 0], [1, "99: ten times", 0]]),
        dict(name="Two least poles' pull, over that of two charges", own=0, lo=3, hi=5.6, unit="A plain number.",
             ticks=[[3, "1,000"], [4, "10,000"], [5, "100,000"]], say="Goes as 1 over light's strength, squared "
             "(exact).",
             marks=[[lg(poles(1)), "{:,.0f}: ours".format(round(poles(1), -2)), 1],
                    [lg(poles(y)), "{:,.0f}: y(n), e(n)".format(round(poles(y), -2)), 0],
                    [lg(poles(b)), "{:,.0f}: b(n)".format(round(poles(b), -3)), 0]]),
        dict(name="What a least pole weighs", own=0, lo=lg(0.5), hi=lg(6), unit="Over ours, which is 51,700; 410 "
        "TeV (read).",
             ticks=[[lg(v), t] for v, t in ((0.5, "½"), (1, "1"), (2, "2"), (5, "5"))],
             say="Goes along with gravity and light's strength (computed).",
             marks=[[lg(weight(0.5, 1)), "0.84: d(n)", 0], [0, "1: ours", 1], [lg(weight(1, y)), "2.4: e(n)", 0],
                    [lg(weight(1, b)), "3.3: b(n)", 0]]),
        dict(name="Lines through its own sky", own=1, lo=0, hi=46, unit="In lines through a square metre.",
             ticks=[[0, "1"], [15, "10¹⁵"], [30, "10³⁰"], [45, "10⁴⁵"]],
             say="Up to what our plane can bear (computed). They cut a falling sky's life to half at the most (exact).",
             marks=[[0, "near nought: ours", 1], [lg(lines[1]), "the most, largest ℓ", 0],
                    [lg(lines[0]), "the most, smallest ℓ", 0]]),
        dict(name="The angle by which a pole has charge too", own=1, lo=-0.1, hi=1.1, unit="In parts of a charge.",
             ticks=[[0, "0"], [0.5, "½"], [1, "1"]], say="Nought or a half if the two sides mirror each other "
                 "(exact). Ours "
             "isn't known.", marks=[[0, "nought", 0], [0.5, "a half", 0]]),
    ], [r4(v) for v in lines]


# ---- summit or slope -------------------------------------------------------------------------------------------------
def spectrum():
    ys = np.linspace(-2.2, 2.2, 89)
    shapes = []
    for t in (1.0, 0.5, -0.41):
        if t > 0:
            f = [math.exp(-2 * (-y if y < 0 else t * y)) for y in ys]
        else:                                               # up to one twice as strong, then down as steeply as we do
            top = math.log(2) / (2 * 0.41)
            f = [math.exp(2 * y if y < 0 else 0.82 * y if y < top else 0.82 * top - 2 * (y - top)) for y in ys]
        shapes.append(dict(t=t, f=[r4(v) for v in f]))
    pull = lambda t: math.pi / 8 * (1 - t) / (1 + t)
    rows = [[t, r4(E8.sides(t)) if t > 0 else 0, r4(E8.kept(t, 1.0)), r4(pull(t))] for t in (1, 0.5, 0.2, 0.1, 0.01, 0)]
    return dict(shapes=shapes, y=[r4(v) for v in ys], rows=rows, trip=[0.27, 0.43, 0.66],
             slope_pull=r4(pull(1 - math.sqrt(2))))


# ---- gravity's chance over the depth ---------------------------------------------------------------------------------
def depth():
    own = {0.35: B8.depth_for(0.5, 1), 1.15: B8.depth_for(0.1, 1)}        # just at a half and at a tenth
    s = [own.get(round(0.05 * k, 2), round(0.05 * k, 2)) for k in range(81)]
    rows = []
    for v in s:
        d = E8.at_depth(math.exp(-v) if not bad("depth_double") else math.exp(-2 * v))
        rows.append([r4(v), r4(d["g"]), r4(d["length"]), r4(1 / d["length"]), r4(d["dark"]),
        r4(d["efold"] * LH / C / YEAR / 1e9),
                     r4(d["beats"])])
    grain = [[LP ** 2 / B8.l8(e, m * E8.l5(e)) ** 2 for m in reversed(WALLS)] for e in ELLS]
    return dict(rows=rows, grain=[[ten(v, 0) for v in g] for g in grain], grain_n=[[r4(v) for v in g] for g in grain],
                foot=[r4(E8.depth_foot(e)) for e in ELLS], heat=[r4(B8.face_fed(e, t) / e) for e, t in zip(ELLS, B8.TB)],
                value=[r4(9e-9 / ELLS[0]), r4(44e-6 / ELLS[1])], ell=list(ELLS),
                half=r4(B8.depth_for(0.5, 1)), tenth=r4(B8.depth_for(0.1, 1)))


# ---- regions, stair, corridor ----------------------------------------------------------------------------------------
def regions():
    kd = B8.kinds()
    lacks = {k: k[0] + k[1] for k in kd}
    wall = [[4e-18 * m * E8.l5(ELLS[0]) / ELLS[0], 7e-14 * m * E8.l5(ELLS[1]) / ELLS[1]] for m in WALLS]
    along = "%s to %s; %s to %s s" % (ten(wall[0][0], 0), ten(wall[1][0], 0), ten(wall[0][1], 0), ten(wall[1][1], 0))
    kinds, down = {}, "4 × 10⁻¹⁸; 7 × 10⁻¹⁴ s"
    for (off, k), n in kd.items():
        kinds["%d%d" % (off, k)] = dict(n=n, asks=lacks[off, k], open=4 + off + k, next=2 * (4 - off - k) + off + k,
                                        leaves="" if not off + k else down if k == 0 else along)
    return dict(kinds=kinds, all=sum(kd.values()), one_more=B8.pieces((2, 1, 1, 1))[0], every=B8.pieces((3, 3, 3,
        3))[:2],
                signed=sum(1 if not o else 2 for o, _ in kd))


def stair(steps=4):
    """Endless planes under one constant: past each plane the depth bends more and the walls push a hair less (exact)."""
    out, z, lg = [], 0.0, 0.0
    for m in range(1, steps + 1):
        hair = [E8.hair(m, e / (w * E8.l5(e))) for e in ELLS for w in WALLS]
        if bad("stair_flat"):
            hair = [0 * h for h in hair]
        out.append(dict(z=r4(z), bend=m, g=r4(math.exp(2 * lg)), hair=[r4(-h) for h in hair]))
        lg -= 0.6 * m
        z += 0.6
    return out


def check_constant(st):
    """With those walls: is the constant one all along?"""
    ok = True
    for step in st[1:]:
        for i, e in enumerate(ELLS):
            for j, w in enumerate(WALLS):
                r = e / (w * E8.l5(e))
                h = step["hair"][2 * i + j]
                own2 = 1 + 3 * r * r * (2 * h - h * h)          # what the walls let go, the depth has to bend
                ok &= abs(math.sqrt(own2) / step["bend"] - 1) < 2e-3
    return ok


def sound():
    """The depth in metres: our plane (READ), the corridor's stretch (8.4 hole radii at most), l, the foot twice."""
    ends = zip(B8.RH, ELLS, B8.TB)
    return [[1e-19, r4(8.4 * h), e, r4(B8.face_fed(e, t)), r4(B8.face_dark(e))] for h, e, t in ends]


def said(d):
    """Numbers that stand in the page's own sentences, made again from the laws."""
    lo, hi = d["consts"]["most"]
    foot = [s[3:] for s in d["sound"]]
    twice = "%s; %s" % tuple(ten(10 ** fall(2, 1 if not bad("text_old") else 1.9, i), 0) for i in (0, 1))
    pair = lambda say, vs: say % tuple(ten(v, 0) for v in vs)
    return [twice + " s",
            "%.1f to %.1f × 10¹⁶" % (lo[0] / 1e16, lo[1] / 1e16),
            "%.1f to %.1f × 10¹⁹" % (hi[0] / 1e19, hi[1] / 1e19),
            pair("%s; %s of our push", d["consts"]["miss"]),
            "%s; %s of the least" % SHED,
            "between %.0f and %.0f nm" % (foot[0][0] * 1e9, foot[0][1] * 1e9),
            "between %.2f and %.2f mm" % (foot[1][0] * 1e3, foot[1][1] * 1e3),
            "%.2f nm to %.1f µm" % (d["depth"]["half"] * ELLS[0] * 1e9, d["depth"]["half"] * ELLS[1] * 1e6),
            "last %.0f billion years in all" % d["consts"]["crunch"][0],
            "From %.1f times on" % d["consts"]["none_from"],
            "%s places, %d of them where four sheets " \
            "cross" % (format(d["regions"]["every"][0], ","), d["regions"]["every"][1])]


def bill():
    rows = ((0.1, "a tenth of our gravity"), (0.5, "half"), (1, "ours, or beside us"), (2, "twice"))
    return [[g, t, r4(math.sqrt(g) if not bad("bill_plain") else g)] for g, t in rows]


# ---- all of it -------------------------------------------------------------------------------------------------------
def build():
    end = [strong(i) for i in (0, 1)]
    most = "%s to %s" % (ten(end[0][0]["g"], 0), ten(end[1][1]["g"], 0))
    fill = dict(g=most, push=strong_push(), fit="10⁷⁰; 10⁶²",
                wall="%s; %s" % SHED)
    say = lambda r: dict(ends=ENDS.get(r[0]), id=r[0], name=r[1], kind=r[2], life=r[3], range=r[4].format(**fill),
        sure=r[5], free=r[6])
    here = [math.log10(v) for v in (0.5, 2, 9, 2 / 3, 1.5)]
    scales, lines = magnet()
    d = dict(
        rulers=[say(r) for r in RULERS],
        places=places(), ways=[[w[1], w[2]] for w in WAYS], rows=stable(), magnet=scales, lines=lines,
        cut=dict(g=ruler_g(-6, 22, 0.25, here + [math.log10(120), math.log10(2.375)]),
                 near=ruler_g(-1, 1, 0.05, here + [math.log10(2.374)]),
                 miss=ruler_miss(), sides=ruler_sides(), wall=ruler_wall(), light=ruler_light(), mag=ruler_filling(),
                 walls=ruler_walls(), lines=ruler_lines(lines)),
        consts=dict(age=r4(math.log10(AGE)), beat=r4(math.log10(TP)), most=[[r4(e["g"]) for e in two] for two in end],
                    wide=[[r4(e["wide"]) for e in two] for two in end],
                    beats=[[r4(e["beats"]) for e in two] for two in end],
                    miss=[r4(0.5 * (e / LH) ** 2) for e in ELLS], jump=[r4(us_jump(i) / LN10) for i in (0, 1)],
                    fine=[r4(CE.fine(v)) for v in (0.5, 1.5, 2)], none_from=2.375,
                    crunch=[r4(CE.falling(3) / CE.HL / YEAR / 1e9), r4(math.pi / CE.HL / YEAR / 1e9)]),
        spectrum=spectrum(), depth=depth(), regions=regions(), stair=stair(), bill=bill(), sound=sound())
    return d


# ---- checks ----------------------------------------------------------------------------------------------------------
def near(a, b, part=0.02):
    return abs(a - b) <= part * abs(b)


def chart(start):
    return next(r for r in table("EDGES-845.tsv") if r["name"].startswith(start))


def at(line, ruler, u):
    k = min(range(len(ruler["u"])), key=lambda i: abs(ruler["u"][i] - u))
    return line[k]


def c1(d):
    r, ok = d["cut"]["near"], True
    two = chart("twice ours, our push kept")
    for i, end in enumerate(("small", "large")):
        ok &= abs(at(r["ours0"][i], r, math.log10(2)) - float(two["log10_life_s_" + end])) < 0.06
        ok &= all(v == THIN for u, v in zip(r["u"], r["ours0"][i]) if u <= 0)
        ok &= all(v < -12 for u, v in zip(r["u"], r["ours0"][i]) if u > 0.04)
    return ok


def c2(d):
    r = d["cut"]["g"]
    ok = all(near(10 ** (v - math.log10(AGE)) * 10 ** u, 1, 0.02) for u, v in zip(r["u"],
        r["hair0"][0]) if v and v < 900)
    lo, hi = part_for_age(0), part_for_age(1)
    return ok and 1e-70 < lo < 2e-70 and 3e-62 < hi < 5e-62


def c3(d):
    f = [CE.fine(v) if not bad("jump_other_way") else CE.fine(1 / v) for v in (0.5, 1, 1.5, 2)]
    r = d["cut"]["near"]
    line = [v for v in r["fit1"][0] if v < 900]
    ok = near(f[0], 0.81) and near(f[2], 1.54) and near(f[3], 3.95) and at(r["fit1"][0], r, math.log10(9)) == STILL
    return ok and all(b >= a for a, b in zip(line, line[1:])) and near(us_jump(0), 1.04e49) and near(us_jump(1), 2.64e57)


def c4(d):
    m = d["consts"]["most"]
    rows = [float(chart("the strongest, walls of " + w)["g_" + e]) for e in ("small", "large") for w in ("6", "1.5")]
    ok = all(near(a, b, 0.01) for a, b in zip([m[0][0], m[0][1], m[1][0], m[1][1]], rows))
    r = d["cut"]["g"]
    ok &= r["fit0"][0][-1] is None and UNSURE in r["fit0"][0] and UNSURE in r["fit0"][1]
    b = [v for two in d["consts"]["beats"] for v in two]
    ok &= 8.5 < min(b) < 9.5 and 69 < max(b) < 73
    return ok and all(1.9 < v < 4.1 for two in d["consts"]["wide"] for v in two)


def c5(d):
    r = d["cut"]["miss"]
    k = r["u"].index(0)
    line = r["fit0"][0]
    ok = line[k] == STILL and all(v == THIN for v in line[k + 1:]) and all(v < 900 for v in line[:k])
    h = d["consts"]["miss"]
    ok &= near(h[0], 8.1e-72) and near(h[1], 2.0e-63, 0.03)
    ok &= near(d["consts"]["crunch"][0], 37) and near(d["consts"]["crunch"][1], 55)
    return ok and all(0 < u < b[1] or u < 1 for u, b in zip(r["us"], r["band"]))


def c6(d):
    rows = {r[0]: r for r in d["spectrum"]["rows"]}
    want = {1: (1, 1), 0.5: (0.67, 0.88), 0.2: (0.33, 0.55), 0.1: (0.18, 0.33), 0.01: (0.02, 0.04), 0: (0, 0)}
    ok = all(abs(rows[t][1] - a) < 0.006 and abs(rows[t][2] - b) < 0.006 for t, (a, b) in want.items())
    ok &= abs(rows[0.5][3] - 0.13) < 0.002 and abs(rows[0][3] - 0.39) < 0.005
    ok &= abs(d["spectrum"]["slope_pull"] - 0.95) < 0.005
    ok &= near(lean_life(0), -17.7, 0.01) and near(lean_life(1), -13.6, 0.01)
    peak = [max(s["f"]) for s in d["spectrum"]["shapes"]]
    r = d["cut"]["sides"]
    ok &= all((v == LEANS) == (t <= 0) for t, v in zip(r["u"], r["fit0"][0])) if not bad("slope_owns") else False
    return ok and peak[0] == peak[1] == 1 and near(peak[2], 2, 0.03)


def c7(d):
    r = d["cut"]["wall"]
    ok = all((v == STILL) == (u >= 0) for u, v in zip(r["u"], r["fit0"][0]))
    line = [v for v in r["fit0"][0] if v < 900 or v > 1000]
    ok &= all(abs(10 ** u / s - 1) < 5e-3 and least_wall(i) < s for i, (u, s) in enumerate(zip(r["us"], SHED)))
    return ok and near(least_wall(0), 2.9e-10, 0.05) and near(least_wall(1), 5.9e-12, 0.05) and line[-1] > line[-3]


def c8(d):
    s = d["magnet"]
    m = [10 ** v[0] for v in s[1]["marks"]]
    w = [10 ** v[0] for v in s[2]["marks"]]
    ok = near(m[0], 4700) and near(m[1], 50500) and near(m[2], 117000)
    ok &= near(w[0], 0.84) and near(w[2], 2.4, 0.03) and near(w[3], 3.3)
    ok &= near(d["lines"][0], 3e42, 0.15) and near(d["lines"][1], 2e38, 0.15)
    return ok and [v["own"] for v in s] == [0, 0, 0, 1, 1]


def c9(d):
    r = d["cut"]["mag"]
    ok = abs(at(r["ours0"][0], r, math.log10(4)) - math.log10(4e-18)) < 0.03
    ok &= abs(at(r["ours0"][1], r, 2) - math.log10(1.1e-14)) < 0.03 and at(r["ours0"][0], r, -1) == THIN
    return ok and abs(at(r["hair0"][0], r, 2) - (math.log10(AGE) - 1)) < 0.01


def c10(d):
    rows = {round(r[0], 2): r for r in d["depth"]["rows"]}
    ok = near(rows[0.35][1], 0.5, 0.01) and near(rows[1.15][1], 0.1, 0.01) and near(rows[0.35][2], 0.71, 0.01)
    ok &= near(rows[0.35][4], 4, 0.02) and near(rows[1.15][4], 100, 0.02)
    ok &= near(rows[0][5], 17.5, 0.01) and near(rows[1.15][5], 5.5, 0.02)
    ok &= all(abs(r[6] - 1) < 1e-9 for r in rows.values())
    ok &= near(d["depth"]["half"], 0.3466) and near(d["depth"]["tenth"], 1.151)
    f, h = d["depth"]["foot"], d["depth"]["heat"]
    return ok and 81 < f[0] < 83 and 72 < f[1] < 74 and 43 < h[0] < 45 and 38 < h[1] < 40


def c11(d):
    k = d["regions"]["kinds"]
    ok = d["regions"]["all"] == 81 and d["regions"]["one_more"] == 135 and list(d["regions"]["every"]) == [2401, 81]
    ok &= {a: (b["n"], b["asks"]) for a, b in k.items()} == {
        "00": (1, 0), "10": (2, 1), "01": (6, 1), "02": (12, 2), "11": (12, 2), "03": (8, 3), "12": (24, 3),
            "13": (16, 4)}
    return ok and d["regions"]["signed"] == 12 and k["00"]["next"] == 8 and k["13"]["next"] == 4


def c12(d):
    st = d["stair"]
    two = [float(v) for v in re.findall(r"[-\d.]+e[-+]\d+", chart("twice ours, our push kept")["walls_push_less_1"])]
    ok = all(near(a, -b, 0.05) for a, b in zip(st[1]["hair"], (two[0], two[1], two[2], two[3])))
    return ok and check_constant(st) and all(b["g"] < a["g"] for a, b in zip(st, st[1:])) and st[0]["hair"] == [0, 0,
        0, 0]


def c13(d):
    row = table("CHANCE-852.tsv")[0]
    says = [float(v) for v in re.findall(r"[\d.]+e-\d+", list(row.values())[2])]
    mine = [v for two in d["depth"]["grain_n"] for v in two]
    if bad("grain_plain"):
        mine = [math.sqrt(v) for v in mine]
    ok = all(near(a, b, 0.05) for a, b in zip(mine, says))
    # one top to an arrangement: with nothing below nought the depth factor's logarithm bends one way only
    rng = np.random.default_rng(856)
    for _ in range(200):
        bends = np.sort(rng.uniform(-1, 1, 6))
        if bad("sheets_pull"):
            rng.shuffle(bends)
        g = np.exp(-2 * np.concatenate(([0], np.cumsum(bends))))
        tops = [i for i in range(1, len(g) - 1) if g[i] > g[i - 1] and g[i] > g[i + 1]]
        ok &= len(tops) <= 1
    return ok


def c14(d):
    want = {}
    for r in table("MAPAUDIT-845.tsv"):
        if r["part"] == "position":
            want[r["verdict_or_name"].replace("(n)", "").replace(", ours", "")] = r["seat_or_range"].split("|")
    ok = len(d["places"]) == 11
    for p in d["places"]:
        w, v = want[p["id"]], p["v"]
        ok &= {"½": 0.5}.get(w[0], None) == v.get("g", 1) or w[0] == str(v.get("g", 1))
        ok &= w[1].replace(", or ¼", "") == {0.305: "0.31", 0.2: "0.20"}.get(v.get("light"), "1")
        ok &= (w[4] == "turned") == ("sign" in v) and (w[6] == "off") == ("nu" in v)   # 869: the force is on, the neutrinos heavy
        ok &= w[5].startswith("½") == ("electron" in v)
    two = next(p for p in d["places"] if p["id"] == "2b")
    return ok and "4 × 10⁻¹⁸; 6 × 10⁻¹⁴" in two["life"] and (two["v"]["g"] == 2) != bad("half_built")


def c15(d):
    rows = {r["id"]: r["m"] for r in d["rows"]}
    ok = len(rows) == 16 and all(len(m) == 9 for m in rows.values()) and rows["ours"] == "FEHHEHHHN"
    ok &= rows["deepest"][3] == "F" and rows["strongest"][3] == "H" and rows["cell"][4] == "F" and rows["ye"][5] == "F"
    ok &= not any(set(m) <= set("FN") for m in rows.values())             # none is stable in every way
    return ok and all(w for r in d["rows"] for w in r["w"])


def c16(d):
    return [near(v[2], w, 0.02) for v, w in zip(d["bill"], (0.32, 0.71, 1, 1.41))] == [True] * 4


NEVER = ("empty", "common leak", "nothing drives", "nobody knows why", "cla" + "ude", "op" + "us", "g" + "pt",
    "son" + "net")


def page():
    for p in (os.path.join(HERE, "bulkmap.html"), os.path.join(D68, "bulkmap.html")):
        if os.path.exists(p):
            return p


def carried(text):
    m = re.search(r'<script type="application/json" id="data">(.*?)</script>', text, re.S)
    return json.loads(m.group(1)) if m else None


def c17(d):
    text = json.dumps(d, ensure_ascii=False)
    ok = not any(w in text.lower() for w in NEVER)
    p = page()
    if p:
        html = open(p, encoding="utf-8").read()
        got = carried(html)
        if got is not None:
            ok &= got == json.loads(text) and len(html.encode()) < 320000        # 250,000 before 988, 300,000 before 1074
            plain = re.sub(r'<meta name="[a-z]+:[a-z-]+"', "",
                html).lower()               # the host's own names go first
            ok &= not any(re.search(r"\b%s\b" % w, plain) for w in NEVER)
    return ok and not bad("a_word")


def c19(d):
    w, n = d["cut"]["walls"], d["cut"]["lines"]
    two = [float(v) for v in re.findall(r"[-\d.]+e[-+]\d+", chart("twice ours, our push kept")["walls_push_less_1"])]
    ok = near(10 ** w["twice"][0], -two[0], 0.05) and near(10 ** w["twice"][1], -two[2], 0.05)
    ok &= all(near(w["g"][i][-1], d["consts"]["most"][i][1], 0.01) for i in (0, 1))
    ok &= abs(10 ** w["end"] - 0.134) < 1e-3
    ok &= all(abs(at(w["ours0"][i], w, w["twice"][i]) - fall(2, 1, i)) < 0.05 for i in (0, 1))
    ok &= abs(n["top"][0] - 42.49) < 0.01 and n["hair0"][1][-1] is None and n["fit0"][0][0] == STILL
    return ok and strong_push() == "2 × 10¹⁶ to 4 × 10¹⁹"


def c18(d):
    f = d["sound"]
    ok = near(f[0][1], 7.1e-17) and near(f[1][1], 1.8e-15) and near(f[0][3], 2.9e-8, 0.03) and near(f[1][4], 7.7e-4)
    p = page()
    html = open(p, encoding="utf-8").read() if p else ""
    if carried(html):
        ok &= all(v in html for v in said(d))
    return ok if carried(html) else ok and not bad("text_old")


SAYS = {
    "c1": "our push kept: weaker ones thin out, every stronger one falls in; twice ours as in the seated table",
    "c2": "one like miss for all: life goes as 1/g; for our age 1 part in 1e70; 3e-62",
    "c3": "one constant, a light wall: 0.81, 1, 1.54, 3.95 of our exponent, none at nine times: the other way round",
    "c4": "the strong edge as seated, 9 to 71 beats if the push is far off, two to four grains wide, null past it",
    "c5": "the miss: falls in under, stands at, thins out over; ours 8e-72; 2e-63; 37 and 55 billion years",
    "c6": "sides: own gravity, what is kept, the pull; it leans at 0 and below; the summit twice as strong",
    "c7": "the lightest wall: no end from the least on; ours over 0.0044; 0.19 (912), by a bubble alone 3e-10; 6e-12",
    "c8": "magnetism's five scales: 4,700, 50,500, 117,000; 0.84, 2.4, 3.3; 3e42; 2e38 lines; two its own",
    "c9": "a filling: root of 1 + x; three gives 4e-18, ninety-nine 1e-14 s if the push stays",
    "c10": "the depth: half at 0.35, a tenth at 1.15; dark energy, e-fold; beats alike; the foot",
    "c11": "81 in 8 kinds and 12 with the sign, what each lacks, 135, 2,401",
    "c12": "the stair: walls a hair less past each plane, one constant all along, each weaker than the last",
    "c13": "gravity's chance in a grain as seated; never more than one top to an arrangement",
    "c14": "the eleven places as the audit has them; twice our gravity as built",
    "c15": "sixteen rows of nine marks; ours; none is stable in every way",
    "c16": "what a bare narrow spot costs: the root of gravity there",
    "c18": "the depth in metres; eleven numbers in the page's own sentences, made again from the laws",
    "c19": "the walls' push: twice our gravity as seated, the most at 0.134 less; lines; a push there",
    "c17": "words that the map never uses; the page carries this very data",
}
MUTANTS = {"push_lost": "c1", "miss_square": "c2", "jump_other_way": "c3", "edge_moved": "c4", "over_stands": "c5",
           "slope_owns": "c6", "wall_never_bars": "c7", "bubble_only": "c7", "pole_once": "c8",
           "filling_full": "c9", "depth_double": "c10",
           "sheet_lost": "c11", "stair_flat": "c12", "grain_plain": "c13", "sheets_pull": "c13", "half_built": "c14",
           "if_is_yes": "c15", "bill_plain": "c16", "a_word": "c17", "text_old": "c18", "walls_deaf": "c19",
           "push_stays": "c19"}


def selftest():
    d, miss = build(), 0
    for name, say in SAYS.items():
        ok = bool(globals()[name](d))
        miss += not ok
        print(("ok   " if ok else "FAIL ") + name + ": " + say)
    p = page()
    print("%d of %d; page: %s" % (len(SAYS) - miss, len(SAYS), "read" if p and carried(open(p, encoding="utf-8").read())
                                  else "none with this data beside the script"))
    return miss


def mutants():
    global BAD
    keep, miss = (globals()["fall"], B8.M.copy()), 0
    clean = build()
    for name, chk in MUTANTS.items():
        BAD = name
        if name == "push_lost":
            globals()["fall"] = lambda g, push, i: math.log10(math.pi * ELLS[i] / C / g)
        if name == "sheet_lost":
            B8.M["dirs"] = 3
        try:
            caught = not globals()[chk](build())
        except (ValueError, ZeroDivisionError, OverflowError, TypeError, KeyError, IndexError):
            caught = True
        BAD, globals()["fall"] = "", keep[0]
        B8.M.clear()
        caught = caught and bool(globals()[chk](clean))
        miss += not caught
        print(("caught " if caught else "MISSED ") + name + " by " + chk)
    print("%d of %d broken copies caught" % (len(MUTANTS) - miss, len(MUTANTS)))
    return miss


def put(path):
    text = open(path, encoding="utf-8").read()
    body = json.dumps(build(), ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    new, n = re.subn(r'(<script type="application/json" id="data">).*?(</script>)',
                     lambda m: m.group(1) + body + m.group(2), text, flags=re.S)
    if n != 1:
        sys.exit("the page has no place for the data")
    open(path, "w", encoding="utf-8").write(new)
    print("%d bytes of data, page %d bytes" % (len(body.encode()), len(new.encode())))


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(1 if selftest() else 0)
    if "--mutants" in sys.argv:
        sys.exit(1 if mutants() else 0)
    if "--put" in sys.argv:
        put(sys.argv[sys.argv.index("--put") + 1])
    elif "--data" in sys.argv:
        print(json.dumps(build(), ensure_ascii=False, separators=(",", ":")))
    else:
        print(__doc__)
