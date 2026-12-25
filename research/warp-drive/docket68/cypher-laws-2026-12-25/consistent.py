"""Item 744, "true together": can the shown laws hold and M's rulings too, with the trip kept?  If not, what collides?

A law is "if its needs, then what it gives", for every corridor there could be.  So the laws never forbid each other:
what can collide is what we want of ONE corridor.
  HARD    every law that is exact, computed, an estimate, or exact once a ruling is given; the shown conditions that no
          law hands on; the LINKS below; and THE TRIP: the README crosses as light and as nothing else, the light gets
          through, it comes out exact, and the corridor ends.
  WISHES  the conditions that hold by a ruling of M's.  Where it is the board's READING of the ruling, that is marked.
  USUAL   four assumptions that are common and not shown.  A collision that needs one says so.
  CLASH   a smallest group of wishes that can't be met together: leave any one out and the rest can stand.
  GIVE    a smallest set of wishes whose dropping lets all the others stand.   BILL  what must be there then.
Laws that are named and not shown are left out, and put in one at a time at the end.
A CLASH is as sure as the laws in it and as our reading of the rulings.  It doesn't say which wish is wrong.
(A skeptic had this rewritten: the first form took readings for rulings, an estimate for a sum, and "nothing below nought
round our mouth" for shown everywhere.)
Usage: python3 -B consistent.py [--selftest]      writes CONSISTENT.json.  Needs z3-solver; some seconds.
"""
import json
import os
import sys

import z3

HERE = os.path.dirname(os.path.abspath(__file__))
TRIP = ("C14", "C93", "C39", "C26")
USUAL = ("C03", "C111", "C120", "C122")
LINKS = [                                                                                # (needs, any of these, why)
    (["C93", "C26"], ["C29"], "what crosses is light (386), so it is out only if n's mouth lasts till then"),
    (["C107"], ["C12"], "a turn inside is an inside"),
    (["C39"], ["C110", "C117"], "what ends the corridor is our glow or something else"),
    (["C21"], ["C110", "C119"], "what goes along below nought comes with our glow or from something else"),
    (["C114"], ["C80"], "E on both sides is E on ours"),
    (["C13"], ["C106"], "as wide as the mouth is no wider"),
    (["C01"], ["C78"], "under Einstein's law a mouth has room for a quarter of its area (the record's rule for bits)"),
    (["C06"], ["C81"], "in empty space nothing below nought stands round the mouth"),
]
NAMED = "named, not shown"


def lit(v, c):
    return z3.Not(v[c[4:]]) if c.startswith("not ") else v[c]


def build(laws, conds, extra=(), usual=()):
    """every hard sentence with its name"""
    v = {c["id"]: z3.Bool(c["id"]) for c in conds}
    handed = {g.replace("not ", "") for x in laws for g in x["gives"]}
    out = []
    for x in laws:
        if x["status"] != NAMED or x["id"] in extra:
            for g in x["gives"]:
                need = [lit(v, n) for n in x["needs"]] or [z3.BoolVal(True)]
                out.append((x["id"], z3.Implies(z3.And(need), lit(v, g))))
    out += [("shown " + c["id"], v[c["id"]]) for c in conds
            if c["state"].startswith("holds, shown") and c["id"] not in handed]
    for i, (need, gives, _) in enumerate(LINKS, 1):
        if all(n in v for n in need + gives):
            out.append(("link %d" % i, z3.Implies(z3.And([v[n] for n in need]), z3.Or([v[g] for g in gives]))))
    out += [("trip " + c, v[c]) for c in TRIP if c in v] + [("usual " + c, v[c]) for c in usual if c in v]
    return v, out, [c["id"] for c in conds if c["state"].startswith("holds by") and c["id"] not in TRIP]


def groups(v, hard, wish):
    """all CLASHes and all GIVEs (Liffiton and Malik's way: walk the map of subsets)"""
    s = z3.Solver(); s.add([f for _, f in hard]); assert s.check() == z3.sat, "the shown laws clash among themselves"
    ok = lambda w: s.check([v[i] for i in w]) == z3.sat
    m = z3.Solver(); on = {i: z3.Bool("on" + i) for i in wish}; clash, give = [], []
    while m.check() == z3.sat:
        mod = m.model(); seed = [i for i in wish if not z3.is_false(mod.eval(on[i]))]
        if ok(seed):
            for i in wish:
                if i not in seed and ok(seed + [i]):
                    seed.append(i)
            out = [i for i in wish if i not in seed]; give.append(out)
            if not out:
                break
            m.add(z3.Or([on[i] for i in out]))
        else:
            for i in list(seed):
                rest = [j for j in seed if j != i]
                if not ok(rest):
                    seed = rest
            clash.append(seed); m.add(z3.Or([z3.Not(on[i]) for i in seed]))
    key = lambda g: (len(g), g)
    return sorted(clash, key=key), sorted(give, key=key)


def reasons(v, hard, group):
    """a smallest set of the hard sentences that makes the clash; assumptions are dropped first"""
    s = z3.Solver(); names = list(dict.fromkeys(n for n, _ in hard)); t = {n: z3.Bool("law " + n) for n in names}
    for n, f in hard:
        s.add(z3.Implies(t[n], f))
    s.add([v[i] for i in group]); assert s.check([t[n] for n in names]) == z3.unsat
    for n in sorted(names, key=lambda n: (not n.startswith("usual"), n)):
        rest = [k for k in names if k != n]
        if s.check([t[k] for k in rest]) == z3.unsat:
            names = rest
    return names


def bill(v, hard, wish, out, conds):
    """what is forced once the other wishes stand, among what isn't shown and isn't ruled"""
    s = z3.Solver(); s.add([f for _, f in hard]); s.add([v[i] for i in wish if i not in out])
    assert s.check() == z3.sat
    must = []
    for c in conds:
        if not c["state"].startswith("holds") or c["id"] in out:
            must += [sign + c["id"] for sign, turned in (("", "not " + c["id"]), ("not ", c["id"]))
                     if s.check(lit(v, turned)) == z3.unsat]
    return must


def study(laws, conds):
    v, hard, wish = build(laws, conds, usual=USUAL); clash, give = groups(v, hard, wish)
    ways = [{"drop": g, "bill": bill(v, hard, wish, g, conds)} for g in give]
    state = {c["id"]: c["state"] for c in conds}; need = {}
    for x in ways:
        for c in x["bill"]:
            if not c.startswith("not ") and c not in USUAL and state[c].startswith(("asked", "not known")):
                need[c] = need.get(c, 0) + 1

    def kind(n):                                                 # 0 it is so, 1 open, 2 the opposite is so
        s = state[n.replace("not ", "")]
        so = 0 if s.startswith(("holds", "follows")) else 2 if s.startswith("false") else 1
        return 2 - so if n.startswith("not ") else so
    worst = {x["id"]: max([kind(n) for n in x["needs"]] or [0]) for x in laws}
    rep = {"wishes": wish, "clashes": [{"wishes": g, "by": reasons(v, hard, g)} for g in clash], "ways": ways,
           "must_be_there": dict(sorted(need.items(), key=lambda kv: (-kv[1], kv[0]))),
           "by_itself": {k: [i for i, w in worst.items() if w == j] for j, k in enumerate(
               ("all it needs holds", "needs something open", "shut out as it stands"))}, "with_a_named_law": {}}
    for x in laws:
        if x["status"] == NAMED and x["gives"]:
            v2, h2, w2 = build(laws, conds, (x["id"],), USUAL)
            try:
                rep["with_a_named_law"][x["id"]] = [g for g in groups(v2, h2, w2)[0] if g not in clash]
            except AssertionError:
                rep["with_a_named_law"][x["id"]] = "ends the trip by itself"
    return rep


def selftest():
    c = lambda i, s: {"id": i, "state": s, "words": i}
    conds = [c("C1", "holds by ruling (1)"), c("C2", "holds by ruling (2)"), c("C5", "not known"),
             c("C6", "holds, shown"),
             c("C7", "holds by ruling (3)"), c("C4", "asked for"), c("C120", "not known")]
    laws = [{"id": "A", "needs": ["C1", "C6"], "gives": ["C5"], "status": "exact"},
            {"id": "B", "needs": ["C2", "C120"], "gives": ["not C5"], "status": "exact"},
            {"id": "D", "needs": ["C7"], "gives": ["C4"], "status": "exact"}]
    r = study(laws, conds)
    ok = [x["wishes"] for x in r["clashes"]] == [["C1", "C2"]]
    ok = ok and sorted(x["drop"] for x in r["ways"]) == [["C1"], ["C2"]]
    ok = ok and r["must_be_there"] == {"C4": 2, "C5": 1}
    ok = ok and r["clashes"][0]["by"] == ["A", "B", "shown C6", "usual C120"]
    laws[1]["gives"] = ["C5"]                                                        # the mutant: no clash any more
    bad = study(laws, conds)["clashes"] == []
    print("selftest", "ok" if ok and bad else "BAD"); return 0 if ok and bad else 1


def main():
    if "--selftest" in sys.argv:
        return selftest()
    read = lambda n: json.load(open(os.path.join(HERE, n), encoding="utf-8"))
    laws, conds = read("laws.json"), read("conditions.json")
    cb = {c["id"]: c for c in conds}; lb = {x["id"]: x for x in laws}
    rep = study(laws, conds)
    json.dump(rep, open(os.path.join(HERE, "CONSISTENT.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    say = lambda c: ("not: " if c.startswith("not ") else "") + cb[c.replace("not ", "")]["short"] + (
        " [R]" if "reading" in cb[c.replace("not ", "")] else "")
    print("wishes %d, clashes %d, ways %d   ([R]: the board's reading)" % tuple(
        len(rep[k]) for k in ("wishes", "clashes", "ways")))
    print("by itself", {k: len(g) for k, g in rep["by_itself"].items()})
    for x in rep["clashes"]:
        print("CLASH", " + ".join(say(c) for c in x["wishes"]), "\n      by", ", ".join(x["by"]))
    for x in rep["ways"]:
        print("WAY  drops", " + ".join(say(c) for c in x["drop"]),
              "  <-- only readings" if all("reading" in cb[c] for c in x["drop"]) else "")
    print("must be there:", "; ".join("%s (%d)" % (say(c), n) for c, n in rep["must_be_there"].items()))
    for k, g in rep["with_a_named_law"].items():
        print("WITH", k, lb[k]["name"], g if isinstance(g, str) else [[say(c) for c in x] for x in g])
    return 0


if __name__ == "__main__":
    sys.exit(main())
