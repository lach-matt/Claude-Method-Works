"""Item 764: the laws of the throat, put to the collaboration's cypher program.

This is 744's own script (cypher-laws-2026-12-25/run_laws.py), unchanged but for the labels, two processes in place of
three, and the --selftest at the end.  So the two answers can be set side by side.  What follows is 744's text; the
second sorting here is no reader's but a rule of words (sort_words.py), and "75" laws are 60.

M, 744: "structure the laws into a statement about what they apply to and ask the cypher what else is missing for them
all to be true by themselves and true together".  The method below was written before the list of laws was in hand.

THE INDEX.  A cell says what a law applies to: (place, layer, time, about).
  place  our space, our mouth, the inside or throat, position n's mouth, position n's space: the README's way, in order
  layer  our plane, bulk of five, bulk of eight: in order
  time   at rest, while something goes through, at the opening or the end: in order
  about  light and what it carries; the shape of space; energy and weight; a field that holds or makes a plane; bits
         and sharing.  These five have no order of their own, so the question is asked under all 60 orders of them
         (each also run backward by the program).
ROWS.  A cell is a row when some law of laws.json is stated for it.  It is "exact" if one of those laws is proved,
exact or computed in the record, and "uncertain" if they all rest on a ruling or are named and not shown (441: a ruling
is no proof).
THE QUESTION, for every empty cell: do the other rows demand it?  The program says yes only if its five languages
(order, algebra, geometry, information, statistics) all admit the cell from the exact rows alone and no law of the rows'
pattern is broken.  A demanded empty cell is a place where the pattern of our laws asks for a law that we don't have.
  strong  demanded under every one of the 60 orders;   weak  under some.
THE CONTROLS.  (1) CHANCE: 200 random indexes with as many rows and each value used as often as in ours.  For every cell:
in what share of those where it is empty is it demanded too?  A trial on made-up rows had shown, before any law was put
in, that random rows demand many cells.  So a demand counts for something only if chance seldom makes it.
(2) ONE LAW LESS: does the demand stand when any single law is left out?
  telling  strong, made by chance in fewer than one in five, and standing when any one law is left out.
A demand is a question and not a proof: it says nothing of whether the law exists.
TWO SORTINGS (added when the laws were in hand, before any answer was seen).  A second reader, who saw only each law's
sentence, sorted all the laws again (second.json).  They agree on place for every law, on layer, time and subject for 68
to 70 of 75, but on whole cells much less.  So the question is asked of each sorting by itself, and a cell COUNTS only if
it is telling in both.

Usage: python3 -B run_laws.py ENGINE_CHECKOUT [--second] [--check] [--selftest]
   writes SUMMARY.json and CENSUS.tsv (with --second: SUMMARY-2.json, CENSUS-2.tsv); --check replays
Under a minute on three processes.  Stdlib only.
"""
import itertools
import json
import os
import random
import subprocess
import sys
from collections import Counter
from concurrent.futures import ProcessPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else ""
sys.path.insert(0, ROOT)

PLACE = ["our space", "our mouth", "the inside or throat", "position n's mouth", "position n's space"]
LAYER = ["our plane", "bulk of five", "bulk of eight"]
TIME = ["at rest", "while something goes through", "at the opening or the end"]
ABOUT = ["light and what it carries", "the shape of space", "energy and weight", "a field that holds or makes a plane",
         "bits and sharing"]
BOX = [c for c in itertools.product(PLACE, LAYER, TIME, ABOUT)]
SURE = ("exact", "computed")
GEN = "board coding, item 764, 2026-12-27"


def rows_of(laws):
    """cell -> (coding, the laws there)"""
    at = {}
    for law in laws:
        for c in law["cells"]:
            c = tuple(c)
            assert c in BOX_SET, (law["id"], c)
            at.setdefault(c, []).append((law["id"], law["status"] in SURE))
    return {c: ("exact" if any(s for _, s in v) else "uncertain", sorted({i for i, _ in v})) for c, v in at.items()}


BOX_SET = set(BOX)


def binding(rows, about, name="laws-item764"):
    src = lambda where, coding: {"edition": "docket68, item 764", "locator": where, "generator": GEN, "coding": coding}
    sources = {"box": src("every place, layer, time and subject", "exact")}
    out = []
    for i, (c, (coding, ids)) in enumerate(sorted(rows.items(), key=lambda kv: BOX.index(kv[0]))):
        sources["r%03d" % i] = src("laws.json " + " ".join(ids), coding)
        out.append({"cell": list(c), "source": "r%03d" % i})
    return {"schema": "cypher-binding/0.3", "name": name, "predicate": "demanded-by-other-rows",
            "coordinates": ["place", "layer", "time", "about"],
            "value_order": {"place": PLACE, "layer": LAYER, "time": TIME, "about": list(about)},
            "population": {"cells": [list(c) for c in BOX], "source": "box"}, "rows": out, "sources": sources,
            "roster": "33.1", "options": {"statistics_order": 2}, "orientation_free": ["about"], "invariant_degree": 2}


def orders():
    return [p for p in itertools.permutations(ABOUT) if p[0] < p[-1]]


def one_order(job):
    """under one order: every empty cell, the languages that admit it from the exact rows and from all rows"""
    rows, about = job
    from computational import cypher_binding as cb
    b = cb.validate_binding(binding(rows, about))
    exact = [c for c, (k, _) in rows.items() if k == "exact"]
    sets, every = cb.closures(b, exact), cb.closures(b, list(rows))
    got = {}
    for c in BOX:
        if c in rows and rows[c][0] == "exact":
            continue
        v = [k for k in cb.LANGUAGES if c in sets[k]]
        w = [k for k in cb.LANGUAGES if c in every[k]]
        gate = cb.invariants(b, exact, c)[0] if len(v) == 5 else None
        got[c] = (v, w, gate)
    return got


def count_random(job):
    """a random index with the same marginals: which cells it holds, and which empty ones five languages demand"""
    exact, seed = job
    from computational import cypher_binding as cb
    rng = random.Random(seed); cols = [list(x) for x in zip(*exact)]
    for _ in range(2000):
        for c in cols:
            rng.shuffle(c)
        made = list(zip(*cols))
        if len(set(made)) >= len(exact) - 3:
            break
    made = list(dict.fromkeys(made))
    b = cb.validate_binding(binding({c: ("exact", ["x"]) for c in made}, ABOUT))
    sets = cb.closures(b, made)
    held = set(made)
    dem = [i for i, c in enumerate(BOX) if c not in held and all(c in sets[k] for k in cb.LANGUAGES)]
    return [BOX.index(c) for c in held], dem


def one_less(job):
    """the cells five languages demand under the first order when one law is left out"""
    laws, gone = job
    from computational import cypher_binding as cb
    rows = rows_of([x for x in laws if x["id"] != gone]); b = cb.validate_binding(binding(rows, ABOUT))
    exact = [c for c, (k, _) in rows.items() if k == "exact"]; sets = cb.closures(b, exact)
    return [i for i, c in enumerate(BOX) if all(c in sets[k] for k in cb.LANGUAGES)]


def study(laws):
    from computational import cypher_binding as cb
    rows = rows_of(laws); exact = [c for c, (k, _) in rows.items() if k == "exact"]
    ords = orders()
    with ProcessPoolExecutor(max_workers=2) as pool:
        per = list(pool.map(one_order, [(rows, o) for o in ords]))
        chance = list(pool.map(count_random, [(exact, s) for s in range(200)], chunksize=10))
        less = dict(zip([x["id"] for x in laws], pool.map(one_less, [(laws, x["id"]) for x in laws], chunksize=4)))
    empty, asked = Counter(), Counter()
    for held, dem in chance:
        empty.update(set(range(len(BOX))) - set(held)); asked.update(dem)
    chance = [len(d) for _, d in chance]
    out, first = {}, orders().index(tuple(ABOUT)) if tuple(ABOUT) in ords else 0
    for c in BOX:
        if c in rows and rows[c][0] == "exact":
            continue
        v = [p[c] for p in per]
        full = sum(1 for x in v if len(x[0]) == 5 and x[2]); fullw = sum(1 for x in v if len(x[1]) == 5)
        out[" | ".join(c)] = {
            "row": "uncertain" if c in rows else None, "laws": rows[c][1] if c in rows else [],
            "orders_demanding": full, "orders_demanding_with_uncertain": fullw,
            "languages_least": min(len(x[0]) for x in v), "languages_most": max(len(x[0]) for x in v),
            "always": [k for k in cb.LANGUAGES if all(k in x[0] for x in v)],
            "chance": round(asked[BOX.index(c)] / max(1, empty[BOX.index(c)]), 3),
            "falls_without": [i for i, s in less.items() if BOX.index(c) not in set(s)] if full == len(v) else None}
    n = len(ords)
    strong = [c for c, x in out.items() if x["orders_demanding"] == n]
    telling = [c for c in strong if out[c]["chance"] < .2 and not out[c]["falls_without"]]
    weak = [c for c, x in out.items() if 0 < x["orders_demanding"] < n]
    late = [c for c, x in out.items() if x["orders_demanding"] < n and x["orders_demanding_with_uncertain"] == n
            and not x["row"]]
    own = sum(1 for c, x in per[first].items() if len(x[0]) == 5 and c not in exact)
    return {"laws": len(laws), "cells_with_a_law": len(rows), "exact_rows": len(exact), "box": len(BOX), "orders": n,
            "telling": telling, "strong": strong, "weak": weak, "strong_only_if_the_uncertain_count": late,
            "control": {"ours_one_order": own, "random_mean": sum(chance) / len(chance), "random_least": min(chance),
                        "random_most": max(chance), "random_at_least_ours": sum(1 for x in chance if x >= own)},
            "engine_sha256": cb.engine_digest(), "cells": out}


def selftest():
    """all five languages call for the one cell left out of a box; with two far cells only, they don't (the mutant)"""
    from computational import cypher_binding as cb
    hole = BOX[len(BOX) // 2]

    def asked(cells):
        s = cb.closures(cb.validate_binding(binding({c: ("exact", ["x"]) for c in cells}, ABOUT)), cells)
        return all(hole in s[k] for k in cb.LANGUAGES)
    ok, bad = asked([c for c in BOX if c != hole]), asked([BOX[0], BOX[-1]])
    print("selftest", "ok" if ok and not bad else "BAD"); return 0 if ok and not bad else 1


def main():
    if "--selftest" in sys.argv:
        return selftest()
    laws = json.load(open(os.path.join(HERE, "laws.json"), encoding="utf-8"))
    tag = "-2" if "--second" in sys.argv else ""
    if tag:
        other = json.load(open(os.path.join(HERE, "second.json"), encoding="utf-8"))
        for x in laws:
            x["cells"] = other[x["id"]]
    rep = study(laws)
    head = subprocess.run(["git", "-C", ROOT, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    rep["engine_checkout"] = head
    text = json.dumps(rep, indent=1, ensure_ascii=False) + "\n"
    if "--check" in sys.argv:
        old = json.load(open(os.path.join(HERE, "SUMMARY%s.json" % tag), encoding="utf-8")); new = json.loads(text)
        old.pop("engine_checkout"); new.pop("engine_checkout")
        print("replay", "identical" if old == new else "DIFFERS"); return 0 if old == new else 1
    open(os.path.join(HERE, "SUMMARY%s.json" % tag), "w", encoding="utf-8").write(text)
    with open(os.path.join(HERE, "CENSUS%s.tsv" % tag), "w", encoding="utf-8") as f:
        f.write("place\tlayer\ttime\tabout\trow\tlaws\torders_demanding\tlanguages_least\tlanguages_most\tchance\n")
        rows = rows_of(laws)
        for c in BOX:
            x = rep["cells"].get(" | ".join(c))
            r = rows.get(c)
            f.write("\t".join(list(c) + [r[0] if r else "", " ".join(r[1]) if r else ""] + (
                [str(x[k]) for k in ("orders_demanding", "languages_least", "languages_most", "chance")]
                if x else [""] * 4)) + "\n")
    print({k: rep[k] for k in ("laws", "cells_with_a_law", "exact_rows", "box", "orders", "control")})
    for k in ("telling", "strong", "weak", "strong_only_if_the_uncertain_count"):
        print(k, len(rep[k]))
        for c in rep[k]:
            print("   ", c, rep["cells"][c]["chance"], rep["cells"][c]["falls_without"])
    print(Counter(x["languages_most"] for x in rep["cells"].values()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
