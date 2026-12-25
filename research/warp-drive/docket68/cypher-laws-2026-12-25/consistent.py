"""Item 744, "true together": can every shown law hold and all of M's rulings too?  If not, which few collide?

A law is "if its needs, then what it gives", for every corridor there could be.  HARD: every law that is exact, computed
or exact once a ruling is given; the shown conditions that no law hands on (so nothing else makes them so); and the
LINKS below, which only say what words mean (and the last one, the rule for bits).  WISHES: the conditions that hold by a
ruling of M's.  Laws that are named and not shown are left out, and put in one at a time at the end.
  CLASH  a smallest group of wishes that the hard part can't meet together: leave any one out and the rest can stand.
  GIVE   a smallest set of wishes whose dropping lets all others stand (the other face of the clashes).
  BILL   for each GIVE: what must be so then, and that nothing known gives, or that nobody knows.
A CLASH is as sure as the laws in it, and as our reading of the rulings.  It doesn't say which wish is wrong.
Usage: python3 -B consistent.py [--selftest]      writes CONSISTENT.json.  Needs z3-solver; some seconds.
"""
import itertools
import json
import os
import sys

import z3

HERE = os.path.dirname(os.path.abspath(__file__))
LINKS = [                                                                    # (needs, any of these), words only
    (["C93"], ["C14"], "the README comes out exact only if light gets through"),
    (["C93"], ["C29"], "and only if position n's mouth lasts until it is out"),
    (["C107"], ["C12"], "a turn inside is an inside"),
    (["C39"], ["C110", "C117"], "what ends the corridor is our glow or something else"),
    (["C21"], ["C110", "C119"], "what goes along below nought comes with our glow or from something else"),
    (["C114"], ["C80"], "E on both sides is E on ours"),
    (["C13"], ["C106"], "as wide as the mouth is no wider"),
    (["C01"], ["C78"], "under Einstein's law a mouth has room for a quarter of its area (the record's rule for bits)"),
]
NAMED = ("named, not shown",)


def lit(v, c):
    return z3.Not(v[c[4:]]) if c.startswith("not ") else v[c]


def build(laws, conds, extra=()):
    v = {c["id"]: z3.Bool(c["id"]) for c in conds}
    handed = {g.replace("not ", "") for x in laws for g in x["gives"]}
    hard = []
    for x in laws:
        if x["status"] in NAMED and x["id"] not in extra:
            continue
        for g in x["gives"]:
            hard.append(z3.Implies(z3.And([lit(v, n) for n in x["needs"]] or [z3.BoolVal(True)]), lit(v, g)))
    for c in conds:
        if c["state"].startswith("holds, shown") and c["id"] not in handed:
            hard.append(v[c["id"]])
    for need, gives, _ in LINKS:
        if all(n.replace("not ", "") in v for n in need + gives):
            hard.append(z3.Implies(z3.And([lit(v, n) for n in need]), z3.Or([lit(v, g) for g in gives])))
    return v, hard, [c["id"] for c in conds if c["state"].startswith("holds by")]


def groups(v, hard, wish):
    """all CLASHes and all GIVEs (Liffiton and Malik's way: walk the map of subsets)"""
    s = z3.Solver(); s.add(hard); assert s.check() == z3.sat, "the shown laws clash among themselves"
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


def bill(v, hard, wish, out, conds):
    """what is forced once the other wishes stand, among what isn't shown and isn't ruled"""
    s = z3.Solver(); s.add(hard); s.add([v[i] for i in wish if i not in out]); assert s.check() == z3.sat
    must = []
    for c in conds:
        if c["state"].startswith("holds by") and c["id"] not in out:
            continue
        for sign in ("", "not "):
            if s.check(lit(v, "not " + c["id"] if sign == "" else c["id"])) == z3.unsat:
                must.append(sign + c["id"])
    return must


def reasons(v, hard_laws, group):
    """a smallest set of laws and links that makes the clash"""
    s = z3.Solver(); t = {n: z3.Bool("law " + n) for n, _ in hard_laws}
    for n, f in hard_laws:
        s.add(z3.Implies(t[n], f))
    s.add([v[i] for i in group]); use = [n for n, _ in hard_laws]; names = list(dict.fromkeys(use))
    assert s.check([t[n] for n in names]) == z3.unsat
    for n in list(names):
        rest = [k for k in names if k != n]
        if s.check([t[k] for k in rest]) == z3.unsat:
            names = rest
    return names


def named_parts(laws, conds, v, extra=()):
    out, handed = [], {g.replace("not ", "") for x in laws for g in x["gives"]}
    for x in laws:
        if x["status"] in NAMED and x["id"] not in extra:
            continue
        for g in x["gives"]:
            out.append((x["id"], z3.Implies(z3.And([lit(v, n) for n in x["needs"]] or [z3.BoolVal(True)]), lit(v, g))))
    out += [("shown " + c["id"], v[c["id"]]) for c in conds
            if c["state"].startswith("holds, shown") and c["id"] not in handed]
    for i, (need, gives, _) in enumerate(LINKS):
        if all(n.replace("not ", "") in v for n in need + gives):
            out.append(("link %d" % (i + 1), z3.Implies(z3.And([lit(v, n) for n in need]),
                                                        z3.Or([lit(v, g) for g in gives]))))
    return out


def kept(gives, conds):
    """the ways that keep the trip (light gets through, the README exact, an end), and what each asks for beside"""
    state = {c["id"]: c["state"] for c in conds}; need = {}
    trip = [x for x in gives if not {"C14", "C93", "C39"} & set(x["drop"])]
    for x in trip:
        for c in x["bill"]:
            if not c.startswith("not ") and state[c].startswith(("asked", "not known")):
                need[c] = need.get(c, 0) + 1
    return {"ways": [x["drop"] for x in trip], "needs": dict(sorted(need.items(), key=lambda kv: (-kv[1], kv[0])))}


def study(laws, conds):
    v, hard, wish = build(laws, conds); clash, give = groups(v, hard, wish); parts = named_parts(laws, conds, v)
    rep = {"wishes": wish, "clashes": [{"wishes": g, "by": reasons(v, parts, g)} for g in clash],
           "gives": [{"drop": g, "bill": bill(v, hard, wish, g, conds)} for g in give], "with_a_named_law": {}}
    if "C111" in v:                 # two usual assumptions, not shown: short waves behave; no limit to two waves' energy
        usual = [v["C111"], v["C120"]]; more = parts + [("C111", v["C111"]), ("C120", v["C120"])]
        c3, g3 = groups(v, hard + usual, wish)
        rep["with_the_usual_assumptions"] = [{"wishes": g, "by": reasons(v, more, g)} for g in c3 if g not in clash]
        rep["trip_kept_with_them"] = kept([{"drop": g, "bill": bill(v, hard + usual, wish, g, conds)}
                                           for g in g3], conds)
    state = {c["id"]: c["state"] for c in conds}; rep["trip_kept"] = kept(rep["gives"], conds)
    kind = lambda n: ("against" if state[n[4:]].startswith("holds") else "met" if state[n[4:]].startswith("false")
                      else "open") if n.startswith("not ") else {"h": "met", "f": "against"}.get(state[n][0], "open")
    worst = {x["id"]: max([("met", "open", "against").index(kind(n)) for n in x["needs"]] or [0]) for x in laws}
    rep["by_itself"] = {k: [i for i, w in worst.items() if w == j]
                        for j, k in enumerate(("all it needs holds", "needs something open", "shut out as it stands"))}
    for x in laws:
        if x["status"] in NAMED and x["gives"]:
            v2, h2, w2 = build(laws, conds, (x["id"],)); c2, _ = groups(v2, h2, w2)
            rep["with_a_named_law"][x["id"]] = [g for g in c2 if g not in clash]
    return rep


def selftest():
    c = lambda i, s: {"id": i, "state": s, "words": i}
    conds = [c("C1", "holds by ruling (1)"), c("C2", "holds by ruling (2)"), c("C3", "holds by ruling (3)"),
             c("C4", "asked for"), c("C5", "not known"), c("C6", "holds, shown")]
    laws = [{"id": "A", "needs": ["C1", "C6"], "gives": ["C5"], "status": "exact"},
            {"id": "B", "needs": ["C2"], "gives": ["not C5"], "status": "exact"},
            {"id": "D", "needs": ["C3"], "gives": ["C4"], "status": "exact"}]
    r = study(laws, conds)
    ok = [x["wishes"] for x in r["clashes"]] == [["C1", "C2"]]
    ok = ok and sorted(x["drop"] for x in r["gives"]) == [["C1"], ["C2"]] and all("C4" in x["bill"] for x in r["gives"])
    ok = ok and r["clashes"][0]["by"] == ["A", "B", "shown C6"]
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
    say = lambda c: c + " " + ("not: " if c.startswith("not ") else "") + cb[c.replace("not ", "")]["short"]
    print("wishes %d, clashes %d, ways to give way %d" % (len(rep["wishes"]), len(rep["clashes"]), len(rep["gives"])))
    for x in rep["clashes"]:
        print("CLASH", " + ".join(say(c) for c in x["wishes"]), "\n      by", ", ".join(x["by"]))
    for x in rep["gives"]:
        print("GIVE", " + ".join(say(c) for c in x["drop"]), "\n     bill", "; ".join(
            say(c) for c in x["bill"] if not c.startswith("not ") and cb[c]["state"].startswith(("asked", "not known"))
            or c.startswith("not ") and cb[c[4:]]["state"].startswith(("not known", "holds by"))))
    print("BY ITSELF", {k: len(g) for k, g in rep["by_itself"].items()})
    for k in ("trip_kept", "trip_kept_with_them"):
        for w in rep[k]["ways"]:
            print(k, "drops", " + ".join(say(c) for c in w))
        print("  missing:", [(say(c), n) for c, n in rep[k]["needs"].items()])
    for x in rep.get("with_the_usual_assumptions", []):
        print("USUAL", " + ".join(say(c) for c in x["wishes"]), "\n      by", ", ".join(x["by"]))
    for k, g in rep["with_a_named_law"].items():
        print("WITH", k, lb[k]["name"], [[cb[c]["short"] for c in x] for x in g])
    return 0


if __name__ == "__main__":
    sys.exit(main())
