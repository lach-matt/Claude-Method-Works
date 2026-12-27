"""Item 764: the plain logic beside the cypher program.  Eleven shapes for the throat, one set of laws, M's rulings.

COMPUTED here: which rulings a shape meets, breaks, or meets only if something is found; the knots; for each shape what
it can't keep, what has to be found and what nobody has worked; who asks for least, and what would change that.
READ: the laws (laws.json, from pages a second reader has gone over) and the conditions (conditions.json).
ASSUMED, and named: a way is still while it is open, as every shape was worked; a throat is of one of three kinds (bulk
on both sides, the bulk ends there, our plane runs on as theirs); colours change by no more than a factor 2; the grade
of a find (GRADE) is the board's judgement and nothing more.
A law is "if its needs, then what it gives", as at 744, so the laws forbid nothing by themselves.
  HARD   the laws (not the one that is only named), the LINKS (what the words mean, each with its page), the trip (D20:
         the README gets through, and D85: that takes a write), measured gravity (D63), and what makes each shape.
  WANT   what holds by a ruling of M's.  READING marks those that are the board's reading of a ruling.  SIZE is 162 as
         760 (2) left it: the README's own size, or the least that the math demands.
  FIND   what is asked for or not known.  D61, own strength counts as own, is a reading that is leaned on.
  KNOT   a smallest set of wants that no throat of the kind can meet as long as a named find isn't made.
  BILL   for a shape: wants that fail whatever is found; the finds that keep all the others; wants nobody has worked.
Who asks for least is asked in two ways.  BY COUNT, with one knob h: a small find weighs 1; a broken ruling or a find of
grade 3 weighs h; a broken reading or a find of grade 2 half way; what nobody has worked weighs 1, or else 0 or h.  The
same 20,000 times with h drawn from 1 to 10, the weight of the unworked from 0 to h, and each grade moved at random by
one up, one down or not at all (JIGGLE).  BY AMOUNT: MISS, how many powers of ten the nearest known thing misses by, READ
from the pages.
Usage: python3 -B throat_logic.py [--selftest]    writes LOGIC.json.  Needs z3-solver; under a minute.
"""
import itertools
import json
import os
import random
import re
import sys

import z3

HERE = os.path.dirname(os.path.abspath(__file__))
NAMED = "named, not shown"
WANT = ["SIZE", "D33", "D22", "D50", "D51", "D53", "D54", "D62", "D64", "D66", "D70", "D71", "D73", "D74", "D75", "D76",
        "D78", "D81", "D83", "D84"]
READING = {"D22", "D50", "D51", "D53", "D54", "D71", "D76", "D84", "D61"}
# 3: against a proof, an exact nought without a reason, far off nature's numbers, or a hand in every clock of a write
# 2: a new field or a mechanism of an ordinary kind that nobody can name;  1: no new kind, but a cause or a sum lacks
GRADE = {"D30": 3, "D38": 3, "D39": 3, "D41": 3, "D44": 3, "D47": 3, "D88": 3, "D89": 3, "D90": 3,
         "D36": 2, "D43": 2, "D67": 2, "D72": 2,
         "D42": 1, "D45": 1, "D46": 1, "D48": 1, "D49": 1, "D52": 1, "D79": 1, "D80": 1, "D82": 1, "D86": 1, "D92": 1,
         "D93": 1, "D94": 1, "D95": 1}
SEVEN = ("D88", "D47")                                               # M's hypothesis of 767, in either of its two forms
SHAPES = {                                                           # what makes each shape that shape
    "thin coin, lines": "D01 D06 D07 D11 not D13 not D15 D51 not D42",
    "nearly shut coin": "D01 D06 D07 D11 D13 D34",
    "thick holder": "D01 D06 not D07 D11 not D13 not D15 not D42",
    "skin, open": "D01 D08 D07 D11 not D13 not D15 D51 not D42",
    "skin, nearly shut": "D01 D08 D07 D11 D13 D34",
    "bubble, bare": "D02 not D11 not D13 not D07 not D15 not D42",
    "bubble, lines": "D02 D11 not D07 not D15 not D42",
    "neck, 676's lines": "D03 D11 not D13 not D07 not D15",
    "one-face bridge": "D01 D04 not D11 not D07 not D13 not D15 not D42",
    "bounce moved out": "D01 D09 not D11 not D07 not D13 not D15 not D42",
    "gravity turned at n": "D01 D10 D11 not D13 not D07 not D15 not D42",
}
NOT_ALL = ["D02", "D03", "D04", "D06", "D08", "D09", "D10", "D17"]
MISS = {                             # (powers of ten, what misses, where it is READ); a write is 4e25 clocks and more
    "thin coin, lines": (25, "dented, it runs off in 2 to 4 clocks", "STEADY-760.md 0.1"),
    "nearly shut coin": (19, "our lines are 2e-19 of what it asks", "THEOREM-760.md 0.4"),
    "thick holder": (25, "dented, it runs off in some 4 clocks", "STEADY-760.md 4"),
    "skin, open": (25, "dented, it runs off in 2 to 20 clocks", "CHECK-760-STEADY.md 1.1"),
    "skin, nearly shut": (19, "its pull has to be 6e-20 to 8e-19 of a natural one", "SKIN-760.md 0.3"),
    "bubble, bare": (25, "it runs off in 1.14 clocks", "LEAK-767.md 0.1"),
    "bubble, lines": (10, "at measured gravity it weighs 5e7 or 3e10 E", "LEAK-767.md 0.6"),
    "neck, 676's lines": (5, "15,800 lines where 5e7 to 2e9 are asked", "LACK-769.md 2; HOLD-736.md 2"),
    "one-face bridge": (24, "its white door lasts 64 clocks", "ONEWAY-772.md 3"),
    "bounce moved out": (17, "its place is 7e16 off natural", "QUANTUM-767.md 6"),
    "gravity turned at n": (24, "dented, it runs off in 6 to 10 clocks", "CHECK-760-STEADY.md 2 g")}
NECK_FREE = (40, "the strip's bend, if nothing sees to it, has to be nought to 1 part in 1e40 or 1e48", "CHECK-769 0.1")
A, O, N, I = z3.And, z3.Or, z3.Not, z3.Implies


def lit(v, c):
    return N(v[c[4:]]) if c.startswith("not ") else v[c]


def links(v):
    pair = lambda names: A([N(A(v[x], v[y])) for x, y in itertools.combinations(names, 2)])
    sphere = ["D04", "D06", "D08", "D09", "D10"]
    return [
        ("three kinds (assumed)", A(O(v["D01"], v["D02"], v["D03"]), pair(["D01", "D02", "D03"]))),
        ("one thing holds it", pair(sphere)),
        ("these sit in a sphere of the bulk", I(N(v["D01"]), A([N(v[x]) for x in sphere]))),
        ("a bill is paid by something (HOLD-736 1)", I(v["D21"], O(v["D30"], v["D88"], v["D09"]))),
        ("183 as 318 settled it", v["D22"] == O(N(v["D21"]), v["D88"], v["D09"])),
        ("two far ends, two gravities (LEAK-767 1)", I(v["D01"], A(v["D60"], N(v["D16"]), v["D64"]))),
        ("one strip (LEAK-767 1, LACK-769 1)", I(O(v["D02"], v["D03"]), v["D16"])),
        ("what counts as own gravity (771)", v["D62"] == O(v["D60"], v["D61"])),
        ("162 as 760 (2) left it", v["SIZE"] == O(v["D34"], v["D35"])),
        ("only a thin holder's math asks for more (THEOREM-760 2)", I(v["D35"], A(v["D01"], v["D07"]))),
        ("not one README's size, then not each one's (131)", I(N(v["SIZE"]), N(v["D66"]))),
        ("steady or steered (COIN-758 4)", I(N(v["D04"]), v["D85"] == O(A(v["D31"], v["D32"]), v["D89"]))),
        ("a turn that keeps still is steady (AMOUNT-760 4)", I(A(v["D09"], v["D49"]), A(v["D31"], v["D32"]))),
        ("nearly shut, dents wait on this (SKIN-760 3)", I(A(v["D01"], v["D13"]), v["D32"] == v["D46"])),
        ("a gate of 1 or less: nought or more inside (CHECK-760-WIDTH 3 a)", I(v["D13"], v["D51"])),
        ("wide gates in these (CHECK-760-AMOUNT f, CHECK-760-STEADY g)", I(O(v["D09"], v["D10"]), N(v["D13"]))),
        ("no turned gravity, no pushing apart (284)", v["D53"] == N(v["D10"])),
        ("nothing sent back (772 (b), ONEWAY-772 5)", I(N(v["D15"]), A(v["D71"], v["D54"]))),
        ("a thing at the centre is a place (769, CHECK-769 4)", I(O(v["D06"], v["D08"]), N(v["D76"]))),
        ("nothing at the centre (LACK-769 7, POPLAWSKI-774 2)", I(O(v["D02"], v["D03"], v["D04"]), v["D76"])),
        ("no lines on our plane, no lanes for charge (CHECK-769 0.5)", I(N(v["D42"]), v["D73"])),
        ("the neck's lines are 676's, no other's are (LACK-769 2, 7)", v["D12"] == A(v["D03"], v["D11"])),
        ("a face ends the way by itself (ONEWAY-772 3)", I(v["D04"], v["D81"])),
        ("still (assumed)", v["D05"]),
    ]


def model(laws, conds, shape=""):
    v = {c["id"]: z3.Bool(c["id"]) for c in conds}; v["SIZE"] = z3.Bool("SIZE")
    hard = [(x["id"], I(A([lit(v, n) for n in x["needs"]] or [z3.BoolVal(True)]), A([lit(v, g) for g in x["gives"]])))
            for x in laws if x["status"] != NAMED and x["gives"]]
    hard += links(v) + [("the trip", A(v["D20"], v["D85"])), ("measured gravity", v["D63"])]
    said = re.findall(r"not D\d\d|D\d\d", shape); names = {s.replace("not ", "") for s in said}
    if shape:
        said += ["not " + k for k in NOT_ALL if k not in names]
    return v, hard + [("shape " + s, lit(v, s)) for s in said]


def solver(hard):
    s = z3.Solver(); s.add([f for _, f in hard]); return s


def sat(s, *more):
    return s.check(*more) == z3.sat


def least(v, hard, *more):
    """the smallest sets of finds with which the hard part and 'more' can stand"""
    finds = list(GRADE) + ["D61"]; s = solver(hard); s.add(*more); out = []
    if not sat(s):
        return None
    for k in range(len(finds) + 1):
        s.push(); s.add(z3.PbLe([(v[f], 1) for f in finds], k))
        while sat(s):
            m = s.model(); got = frozenset(f for f in finds if z3.is_true(m.eval(v[f]))); out.append(got)
            s.add(O([N(v[f]) for f in got] or [z3.BoolVal(False)]))
        s.pop()
        if out:
            return sorted(out, key=sorted)
    return out


def stand(v, hard):
    """each want under a shape: holds; fails; needs a find (which); or nobody has worked it"""
    s = solver(hard); base = least(v, hard); out = {}
    for w in WANT:
        if not sat(s, v[w]):
            out[w] = "fails"
        elif not sat(s, N(v[w])):
            out[w] = "holds"
        else:
            got = least(v, hard, v[w])
            same = [g for g in got if g in base]
            if same:                                              # it asks for nothing more, or picks one of the bases
                more = frozenset.intersection(*same) - frozenset.intersection(*base)
                out[w] = "not worked" if len(same) == len(base) else "needs " + "+".join(sorted(more))
            else:
                new = sorted({tuple(sorted(g - min(base, key=lambda b: len(g - b)))) for g in got})
                out[w] = "needs " + " or ".join("+".join(t) for t in new)
    return out, [sorted(b) for b in base]


def bill(v, hard, got, drop=()):
    """what fails whatever is found (and what is dropped); the lightest finds that keep the other wants; the unworked"""
    fails = [w for w in WANT if got[w] == "fails" or w in drop]
    sets = least(v, hard, *([v[w] for w in WANT if w not in fails] + [N(v[w]) for w in drop]))
    assert sets, "the wants that can each be kept can't be kept together"
    finds = sorted(min(sets, key=lambda g: (sum(GRADE.get(f, 0) for f in g), sorted(g))))
    return {"fails": fails, "finds": finds, "not_worked": [w for w in WANT if got[w] == "not worked" and w not in fails]}


def items(b, free=()):
    """kinds: 0 a ruling broken, 1 a reading broken or leaned on, 2 to 4 finds of grade 3 to 1, 5 a want not worked"""
    out = [(1 if w in READING else 0, w) for w in b["fails"]] + [(5, w) for w in b["not_worked"]]
    out += [(1 if f == "D61" else 5 - GRADE[f], f) for f in b["finds"]]
    return [i for i in out if i[1] not in free]


def profile(b, free=()):
    n = [0] * 6
    for k, _ in items(b, free):
        n[k] += 1
    return n


def knob(p, h, u):
    return h * (p[0] + p[2]) + (1 + h) / 2 * (p[1] + p[3]) + p[4] + u * p[5]


def jiggle(shapes, n=20000):
    """the share of weighings in which each shape is first by count"""
    rng = random.Random(764); first = dict.fromkeys(shapes, 0); keep_grade = dict(GRADE)
    for _ in range(n):
        GRADE.update({k: min(3, max(1, g + rng.choice((-1, 0, 1)))) for k, g in keep_grade.items()})
        h = 10 ** rng.random(); u = rng.uniform(0, h)
        c = {k: min(knob(profile(b), h, u) for b in r["bills"]) for k, r in shapes.items()}
        first[min(c, key=c.get)] += 1
    GRADE.update(keep_grade)
    return {k: round(x / n, 2) for k, x in sorted(first.items(), key=lambda kv: -kv[1]) if x}


def clashes(v, hard, wants):
    """all smallest groups of wants that can't stand together (Liffiton and Malik's way, as at 744)"""
    s = solver(hard)
    if not sat(s):
        return [[]]
    m = z3.Solver(); b = {i: z3.Bool("on " + i) for i in wants}; out = []
    while sat(m):
        mod = m.model(); seed = [i for i in wants if not z3.is_false(mod.eval(b[i]))]
        if sat(s, *[v[i] for i in seed]):
            for i in wants:
                if i not in seed and sat(s, *[v[j] for j in seed + [i]]):
                    seed.append(i)
            gone = [i for i in wants if i not in seed]
            if not gone:
                break
            m.add(O([b[i] for i in gone]))
        else:
            for i in list(seed):
                rest = [j for j in seed if j != i]
                if not sat(s, *[v[j] for j in rest]):
                    seed = rest
            out.append(sorted(seed)); m.add(O([N(b[i]) for i in seed]))
    return sorted(out, key=lambda g: (len(g), g))


def knots(laws, conds):
    """for any throat, one with two far ends, two planes in one strip: which wants clash, and what unties them"""
    out = []; groups = [((), "nothing")] + [((f,), f) for f in list(GRADE) + ["D61"]] + [(SEVEN, "D88 or D47")]
    for kind, given in (("any throat", []), ("two far ends", ["D01"]), ("two planes in one strip", ["D16"])):
        v, hard = model(laws, conds); hard = hard + [("kind", lit(v, g)) for g in given]; always, seen = [], {}
        for off, name in groups:                                       # D60: 685 to the letter, two gravities held apart
            got = clashes(v, hard + [("not found", N(v[f])) for f in off], WANT + ([] if given else ["D60"]))
            if not off:
                always = got
            for g in got:
                if not off or g not in always:
                    seen.setdefault(tuple(g), []).append(name)
        out += [{"kind": kind, "wants": list(g), "untied_by": u} for g, u in seen.items()]
    return out


def touch(shapes):
    """for each find: which shapes ask for it, and what they lose without it"""
    out = {}
    for f in list(GRADE) + ["D61"]:
        row = {}
        for k, r in shapes.items():
            if f in r["bills"][0]["finds"]:
                row[k] = "can't stand" if all(f in b for b in r["needed_anyway"]) else "loses " + (
                    ", ".join(w for w, s in r["stand"].items() if f in s) or "a bill of quantum gravity's (767)")
        out[f] = row
    return out


def study(laws, conds):
    rep = {"shapes": {}}
    for name, shape in SHAPES.items():
        v, hard = model(laws, conds, shape); got, base = stand(v, hard); s = solver(hard); bills = [bill(v, hard, got)]
        if "D88" in bills[0]["finds"] and not any("D88" in b for b in base):
            bills.append(bill(v, hard, got, ("D22",)))             # give up the reading of 183: a holder of a known kind
        for b in bills:
            b["profile"] = profile(b)
        rep["shapes"][name] = {"stand": got, "needed_anyway": base, "bills": bills,
                               "laws_that_apply": sum(all(not sat(s, N(lit(v, n))) for n in x["needs"]) for x in laws),
                               "laws_that_dont": sum(any(not sat(s, lit(v, n)) for n in x["needs"]) for x in laws)}
    sh = rep["shapes"]
    rep["knob"] = {"h=%g, unworked=%s" % (h, u): dict(sorted(((k, round(min(knob(b["profile"], h, h if u == "h" else u)
                   for b in r["bills"]), 1)) for k, r in sh.items()), key=lambda kv: kv[1])[:5])
                   for h in (1, 2, 3, 4, 6, 10) for u in (0, 1, "h")}
    rep["miss"] = {k: list(MISS[k]) for k in sorted(MISS, key=lambda k: MISS[k][0])}
    rep["neck_left_free"] = list(NECK_FREE); rep["jiggle"] = jiggle(sh)
    rep["touch"] = touch(sh)
    rep["knots"] = knots(laws, conds)
    return rep


# what the pages' own tables say (HOLDER-760 1, CHECK-769 4, LACK-769 6, ONEWAY-772 7).  "+D89": is that find needed?
EXPECT = {
    "neck, 676's lines": {"D33": "holds", "D22": "holds", "D50": "holds", "D62": "needs D61", "D70": "needs D72",
                          "D73": "needs D92", "D81": "needs D82", "D76": "holds", "D75": "holds", "D84": "fails",
                          "+D89": False, "+D52": False, "+D43": True, "+D42": True, "D66": "needs D67"},
    "bubble, lines": {"D50": "fails", "D22": "holds", "D70": "needs D72", "D62": "needs D61", "+D36": True},
    "bubble, bare": {"+D89": True, "SIZE": "fails", "D50": "fails", "+D43": True},
    "thin coin, lines": {"+D89": True, "+D36": True, "+D52": True, "D62": "holds", "D70": "needs D72", "D50": "fails"},
    "nearly shut coin": {"+D42": True, "+D52": True, "D70": "fails", "D71": "fails", "D50": "fails", "D54": "fails"},
    "thick holder": {"SIZE": "holds", "D51": "holds", "+D89": True},
    "skin, open": {"+D89": True, "+D88": True},
    "one-face bridge": {"D70": "holds", "+D90": True, "+D72": False, "D76": "holds", "SIZE": "holds", "D33": "fails"},
    "bounce moved out": {"D22": "holds", "SIZE": "holds", "D33": "holds", "D70": "needs D72"},
    "gravity turned at n": {"D53": "fails", "D51": "fails", "+D89": True, "D33": "holds"}}


def wrong(laws, conds):
    bad = []
    for name, want in EXPECT.items():
        v, hard = model(laws, conds, SHAPES[name]); s = solver(hard)
        if not sat(s):
            bad.append((name, "nothing stands")); continue
        got = stand(v, hard)[0]
        bad += [(name, w, got[w]) for w, t in want.items() if w[0] != "+" and got[w] != t]
        bad += [(name, w) for w, t in want.items() if w[0] == "+" and (not sat(s, N(v[w[1:]]))) != t]
    return bad


def selftest():
    read = lambda n: json.load(open(os.path.join(HERE, n), encoding="utf-8"))
    laws, conds = read("laws.json"), read("conditions.json"); name = {x["name"]: x["id"] for x in laws}
    first = wrong(laws, conds); print("the pages' own tables come out:", first or "yes"); caught = 0
    muts = ["Still, open and faceless: two-way", "A line's count can't change", "Dented, an open coin runs off",
            "A narrow gate bears little", "Lines lead charged matter through", "The bubble outweighs E",
            "What waits at the white door ends it", "Its dents grow", "Without lines no throat stands"]
    for m in muts:                                                                 # leave one law out: the tables break
        b = wrong([x for x in laws if x["id"] != name[m]], conds); caught += bool(b)
        print("  without", m, "->", len(b), "wrong")
    turned = json.loads(json.dumps(laws))
    next(x for x in turned if x["name"] == "Where the bulk ends, nothing is owed")["gives"] = ["D21", "D51"]
    b = wrong(turned, conds); caught += bool(b); print("  the bubble's law turned round ->", len(b), "wrong")
    p = [0, 2, 1, 2, 8, 0]; q = [1, 0, 3, 0, 4, 1]                                # the knob, by hand: 3h + 10 and 4h + 5
    hand = knob(p, 2, 1) == 16 and knob(q, 2, 1) == 13 and knob(p, 6, 1) < knob(q, 6, 1)
    print("  the knob by hand", hand)
    good = not first and caught == len(muts) + 1 and hand
    print("selftest", "ok" if good else "BAD"); return 0 if good else 1


def main():
    if "--selftest" in sys.argv:
        return selftest()
    read = lambda n: json.load(open(os.path.join(HERE, n), encoding="utf-8"))
    laws, conds = read("laws.json"), read("conditions.json"); short = {c["id"]: c["short"] for c in conds}
    short["SIZE"] = "own size, or the least demanded"
    say = lambda t: re.sub(r"D\d\d|SIZE", lambda m: short[m.group()], t)
    rep = study(laws, conds)
    json.dump(rep, open(os.path.join(HERE, "LOGIC.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for k, r in rep["shapes"].items():
        print("==", k, "| laws that apply", r["laws_that_apply"], "that don't", r["laws_that_dont"])
        for w, s in r["stand"].items():
            print("     %-36s %s" % (short[w][:36], say(s)))
        for b in r["bills"]:
            print("   BILL", b["profile"], "sum", sum(b["profile"]), "| fails", say(", ".join(b["fails"])))
            print("        finds", say(", ".join("%s (%s)" % (f, GRADE.get(f, "R")) for f in b["finds"])))
            print("        unworked", say(", ".join(b["not_worked"])))
    for k, d in rep["knob"].items():
        print("KNOB", k, d)
    print("JIGGLE", rep["jiggle"])
    print("BY AMOUNT", ", ".join("%s %d" % (k, x[0]) for k, x in rep["miss"].items()), "| neck left free", NECK_FREE[0])
    for k in rep["knots"]:
        print("KNOT", k["kind"], "|", say(" + ".join(k["wants"])) or "NOTHING STANDS", "| untied by",
              say("; ".join(k["untied_by"])))
    for f, row in sorted(rep["touch"].items(), key=lambda kv: -len(kv[1])):
        print("FIND", short[f], "(%s)" % GRADE.get(f, "R"), "| asked by", len(row), "|",
              say("; ".join("%s: %s" % x for x in row.items())))
    for w in WANT + ["D60"]:
        n = [k for k, r in rep["shapes"].items() if r["stand"].get(w) == "fails"]
        print("WANT", short[w], "[R]" if w in READING else "", "| fails in", len(n), "| in knots, any throat:", sum(
            w in k["wants"] for k in rep["knots"] if k["kind"] == "any throat"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
