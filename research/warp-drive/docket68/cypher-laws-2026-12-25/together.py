"""Item 744, the logic beside the cypher program: is each law true by itself in our corridor, and can all be together?

The cypher program sees where laws apply and not what they say.  This script takes what they say.  Written before the
list of laws was in hand.  Input: laws.json (needs, gives) and conditions.json (state).  "not C07" is C07 turned round.

A law APPLIES when all it needs is so.  A law that doesn't apply is still true, and tells us nothing here.
  BY ITSELF  for each law, what it needs that is: shown; held by a ruling of M's; asked for and given by nothing; not
             known; false in our model.
  TOGETHER   two laws clash if one needs or gives what the other needs or gives turned round.  Since each law is a plain
             list of conditions, a set of laws can apply together exactly when no two of them clash.  So the largest
             sets are the maximal sets of a graph without edges between their members (Bron and Kerbosch's way lists
             all of them), each with the conditions that part it from the others.
  MISSING    for each largest set: what it needs that nothing in it gives, and that isn't shown.  Laws are chained: one
             whose needs are met hands on what it gives.
WHAT CAME OF IT (added after): the largest sets are far too many to help (6,674), since most laws that clash belong to
different corridors.  consistent.py asks the better question.  This one is kept for the list of clashes between laws.
Usage: python3 -B together.py [--selftest]      writes TOGETHER.json.  Stdlib only; some seconds.
"""
import itertools
import json
import os
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))


def turn(c):
    return c[4:] if c.startswith("not ") else "not " + c


def parts(law, rulings=()):
    return set(law["needs"]) | set(law["gives"])


def clashes(laws):
    p = {x["id"]: parts(x) for x in laws}
    own = [i for i, s in p.items() if any(turn(c) in s for c in s)]
    pairs = {}
    for a, b in itertools.combinations(p, 2):
        both = sorted(c for c in p[a] if turn(c) in p[b])
        if both:
            pairs[(a, b)] = both
    return pairs, own


def largest(ids, pairs, cap=20000):
    """all maximal sets of laws without a clash inside"""
    near = {i: set(ids) - {i} for i in ids}
    for a, b in pairs:
        near[a].discard(b); near[b].discard(a)
    out = []

    def go(r, p, x):
        if len(out) >= cap:
            return
        if not p and not x:
            out.append(sorted(r)); return
        pivot = max(p | x, key=lambda u: len(near[u] & p))
        for v in sorted(p - near[pivot]):
            go(r | {v}, p & near[v], x & near[v]); p = p - {v}; x = x | {v}
    go(set(), set(ids), set())
    return sorted(out, key=lambda s: (-len(s), s))


def chain(laws, start):
    """hand on what is given, law after law"""
    have, used = set(start), []
    while True:
        new = [x for x in laws if x["id"] not in used and set(x["needs"]) <= have]
        if not new:
            return have, used
        for x in new:
            have |= set(x["gives"]); used.append(x["id"])


def state_sets(conds):
    shown, ruled, false, asked, unknown = set(), set(), set(), set(), set()
    for c in conds:
        i, s = c["id"], c["state"]
        if s.startswith("holds, shown"):
            shown.add(i)
        elif s.startswith("holds by ruling"):
            ruled.add(i)
        elif s.startswith("false"):
            false.add(i); shown.add("not " + i)
        elif s.startswith("asked"):
            asked.add(i)
        else:
            unknown.add(i)
    return shown, ruled, false, asked, unknown


def study(laws, conds):
    words = {c["id"]: c["words"] for c in conds}
    shown, ruled, false, asked, unknown = state_sets(conds)
    say = lambda c: ("not: " + words[c[4:]]) if c.startswith("not ") else words[c]
    kind = lambda c: ("shown" if c in shown else "ruled" if c in ruled
                      else "false here" if c in false or turn(c) in shown
                      else "against a ruling" if turn(c) in ruled else "asked for, nothing gives it" if c in asked
                      else "not known")
    alone = {x["id"]: {c: kind(c) for c in x["needs"]} for x in laws}
    pairs, own = clashes(laws)
    sets = largest([x["id"] for x in laws], pairs)
    always = [x["id"] for x in laws if not any(x["id"] in p for p in pairs)]
    by = Counter(c if not c.startswith("not ") else c[4:] for v in pairs.values() for c in v)
    rep = {"alone": alone, "own_contradiction": own,
           "clashes": [{"laws": list(k), "over": v} for k, v in pairs.items()], "clash_free_laws": always,
           "conditions_clashed_over": [{"condition": c, "words": words[c], "pairs": n} for c, n in by.most_common()],
           "largest_sets": []}
    for s in sets[:12]:
        group = [x for x in laws if x["id"] in s]
        need = set().union(*[set(x["needs"]) for x in group]) if group else set()
        have, _ = chain(group, shown)
        haver, _ = chain(group, shown | ruled)
        rep["largest_sets"].append({
            "size": len(s), "left_out": [x["id"] for x in laws if x["id"] not in s],
            "missing": sorted(need - haver), "missing_words": [say(c) for c in sorted(need - haver)],
            "rests_on_rulings": sorted((need & haver) - have)})
    rep["number_of_largest_sets"] = len(sets)
    return rep


def selftest():
    laws = [{"id": "A", "needs": ["C1"], "gives": ["C2"]}, {"id": "B", "needs": ["not C2"], "gives": []},
            {"id": "C", "needs": ["C2"], "gives": ["C3"]}, {"id": "D", "needs": ["C4"], "gives": []}]
    conds = [{"id": "C%d" % i, "words": "w%d" % i, "state": s} for i, s in
             enumerate(("holds, shown", "not known", "not known", "asked for, nothing known gives it"), 1)]
    r = study(laws, conds)
    ok = r["number_of_largest_sets"] == 2 and r["largest_sets"][0]["size"] == 3 and r["largest_sets"][0]["left_out"] == \
        ["B"] and r["largest_sets"][0]["missing"] == ["C4"] and len(r["clashes"]) == 2
    laws[0]["gives"] = []                                                            # the mutant: A no longer gives C2
    bad = next(s["missing"] for s in study(laws, conds)["largest_sets"] if s["left_out"] == ["B"])
    print("selftest", "ok" if ok and bad == ["C2", "C4"] else "BAD"); return 0 if ok and bad == ["C2", "C4"] else 1


def main():
    if "--selftest" in sys.argv:
        return selftest()
    read = lambda n: json.load(open(os.path.join(HERE, n), encoding="utf-8"))
    laws, conds = read("laws.json"), read("conditions.json")
    known = {c["id"] for c in conds}
    for x in laws:
        for c in list(x["needs"]) + list(x["gives"]):
            assert c.replace("not ", "") in known, (x["id"], c)
    rep = study(laws, conds)
    json.dump(rep, open(os.path.join(HERE, "TOGETHER.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("laws", len(laws), "clashes", len(rep["clashes"]), "largest sets", rep["number_of_largest_sets"],
          [s["size"] for s in rep["largest_sets"]])
    for c in rep["conditions_clashed_over"]:
        print("  over", c)
    for s in rep["largest_sets"][:4]:
        print("  set of", s["size"], "left out", s["left_out"]); [print("     missing", w) for w in s["missing_words"]]
    return 0


if __name__ == "__main__":
    sys.exit(main())
