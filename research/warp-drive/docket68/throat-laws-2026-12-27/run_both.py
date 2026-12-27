"""Item 764, the program's question asked so that its worth can be measured: hide a law we do have; is it called for?

This is 744's own script (cypher-laws-2026-12-25/run_both.py), unchanged but for this note, two processes and --selftest.

Written after a skeptic showed that the test of run_laws.py is nearly blind: it asks so much of a demand that it would
have found one hidden law in 74.  So its "nothing" says next to nothing.  Here a demand is taken as it is (all five
languages admit the empty cell from the sure rows), in BOTH sortings, and the same rule is tried on cells we know.
  HIDE    every cell that is sure in both sortings is taken out of both, one at a time: do both call for it?
  EMPTY   of the cells that are empty in both, how many do both call for?
  STRICT  the same hiding under the chance test of run_laws.py: called for, and by chance in fewer than 1 case in 5.
  WORTH   the first share over the second: how much oftener both call for a place that has a law than for one without.
  HINTS   the empty cells both call for, each with the share of the 60 orders in which both do.
Part of the worth comes only from which places, times and subjects we write about most; "marginals" gives that part: the
same two shares for a rule that looks at nothing but how often a cell's four values are used (as many cells called for).
Usage: python3 -B run_both.py ENGINE_CHECKOUT [--check] [--selftest]      writes BOTH.json; under a minute
"""
import json
import os
import sys
from collections import Counter
from concurrent.futures import ProcessPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import run_laws as R


def called(job):
    cells, about = job
    from computational import cypher_binding as cb
    b = cb.validate_binding(R.binding({c: ("exact", ["x"]) for c in cells}, about)); s = cb.closures(b, cells)
    held = set(cells)
    return {c for c in R.BOX if c not in held and all(c in s[k] for k in cb.LANGUAGES)}


def sure(rows):
    return [c for c, (k, _) in rows.items() if k == "exact"]


def popular(a, b, c):
    """how often the four values of a cell are used in the two lists (the cell itself left out)"""
    p = 1.0
    for rows in (a, b):
        rest = [r for r in rows if r != c]
        for i in range(4):
            p *= (1 + sum(r[i] == c[i] for r in rest)) / len(rest)
    return p


def study():
    read = lambda n: json.load(open(os.path.join(HERE, n), encoding="utf-8"))
    laws, second = read("laws.json"), read("second.json")
    ra, rb = R.rows_of(laws), R.rows_of([dict(x, cells=second[x["id"]]) for x in laws]); a, b = sure(ra), sure(rb)
    both = [c for c in a if c in b]; empty = [c for c in R.BOX if c not in ra and c not in rb]
    jobs = [([d for d in x if d != c], R.ABOUT) for c in both for x in (a, b)]
    ords = R.orders(); more = [(x, o) for o in ords for x in (a, b)]
    with ProcessPoolExecutor(max_workers=2) as pool:
        hid = list(pool.map(called, jobs, chunksize=4)); full = list(pool.map(called, more, chunksize=4))
        alone = [list(pool.map(called, [([d for d in x if d != c], R.ABOUT) for c in x], chunksize=4)) for x in (a, b)]
        rand = [list(pool.map(R.count_random, [(x, s) for s in range(200)], chunksize=10)) for x in (a, b)]
    strict = []
    for x, got, trial in zip((a, b), alone, rand):
        free, ask = Counter(), Counter()
        for held, dem in trial:
            free.update(set(range(len(R.BOX))) - set(held)); ask.update(dem)
        chance = {c: ask[R.BOX.index(c)] / max(1, free[R.BOX.index(c)]) for c in x}
        strict.append([sum(c in g and chance[c] < .2 for c, g in zip(x, got)), len(x)])
    found = [c for i, c in enumerate(both) if c in hid[2 * i] and c in hid[2 * i + 1]]
    main = called((a, R.ABOUT)) & called((b, R.ABOUT)); hints = [c for c in empty if c in main]
    share = Counter(c for i in range(len(ords)) for c in full[2 * i] & full[2 * i + 1])
    cut = sorted((popular(a, b, c) for c in empty), reverse=True)[len(hints) - 1]
    easy = sum(popular(a, b, c) >= cut for c in both)
    worth = lambda x, n: round((x / len(both)) / (n / len(empty)), 2)
    return {"sure_in_both": len(both), "hidden_and_called_for": len(found), "empty_in_both": len(empty),
            "empty_and_called_for": len(hints), "strict_finds": strict, "worth": worth(len(found), len(hints)),
            "marginals": {"hidden_and_called_for": easy, "worth": worth(easy, len(hints))},
            "hints": [{"cell": list(c), "orders": share[c], "of": len(ords)} for c in hints]}


def selftest():
    """a whole box but one cell calls for that cell and no other; two far cells don't call for it (the mutant)"""
    hole = R.BOX[len(R.BOX) // 2]; ok = called(([c for c in R.BOX if c != hole], R.ABOUT)) == {hole}
    bad = hole in called(([R.BOX[0], R.BOX[-1]], R.ABOUT))
    print("selftest", "ok" if ok and not bad else "BAD"); return 0 if ok and not bad else 1


def main():
    if "--selftest" in sys.argv:
        return selftest()
    rep = study()
    if "--check" in sys.argv:
        same = json.load(open(os.path.join(HERE, "BOTH.json"), encoding="utf-8")) == rep
        print("replay", "identical" if same else "DIFFERS"); return 0 if same else 1
    json.dump(rep, open(os.path.join(HERE, "BOTH.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print({k: v for k, v in rep.items() if k != "hints"})
    for h in rep["hints"]:
        print("  ", " | ".join(h["cell"]), "%d of %d" % (h["orders"], h["of"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
