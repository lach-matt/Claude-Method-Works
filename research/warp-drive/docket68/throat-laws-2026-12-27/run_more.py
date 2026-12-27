"""Item 764: two more questions that weigh the cypher program's answer honestly.

  WHERE   run_both.py hides each sure law and asks if the program calls for it.  Most of our laws sit in the throat.  So
          is a hidden law found because the program sees something, or because it sits where all the others sit?  The
          same count, split by place.
  NINE    at 744 the program called for nine empty places, and a plain count of what we write about most called for nine
          of its own.  Since then the throat was worked, by people who didn't work from that list.  How many of the nine
          have a law now, how many of the plain count's nine, and how many of all the other empty places?  This is the
          one test of the program's hints on laws that weren't there when it spoke.
Against NINE: the sorter of the new laws had read 744's page with its nine places.  So it is asked of the writer's
sorting and of the sorting by words (sort_words.py), which can't have read anything.
Usage: python3 -B run_more.py ENGINE_CHECKOUT FOLDER_OF_744 [--selftest]    writes MORE.json; under a minute
"""
import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import run_both as B
import run_laws as R


def lists(folder):
    read = lambda n: json.load(open(os.path.join(folder, n), encoding="utf-8"))
    laws, second = read("laws.json"), read("second.json")
    return R.rows_of(laws), R.rows_of([dict(x, cells=second[x["id"]]) for x in laws])


def share(cells, have):
    return [sum(c in have for c in cells), len(cells)]


def nine(old, new):
    """hints of 744, the plain rule's nine and the rest: how many have a law now, in each sorting"""
    ra, rb = lists(old); a, b = B.sure(ra), B.sure(rb); empty = [c for c in R.BOX if c not in ra and c not in rb]
    hints = [tuple(h["cell"]) for h in json.load(open(os.path.join(old, "BOTH.json"), encoding="utf-8"))["hints"]]
    plain = sorted(empty, key=lambda c: -B.popular(a, b, c))[:len(hints)]
    out = {}
    for name, rows in (("the writer's sorting", new[0]), ("the sorting by words", new[1])):
        out[name] = {"the program's nine": share(hints, rows), "the plain count's nine": share(plain, rows),
                     "the other empty places": share([c for c in empty if c not in hints and c not in plain], rows),
                     "which of the program's": [" | ".join(c) for c in hints if c in rows]}
    out["both lists of nine share"] = len(set(hints) & set(plain))
    return out


def where(new):
    a, b = B.sure(new[0]), B.sure(new[1]); both = [c for c in a if c in b]
    empty = [c for c in R.BOX if c not in new[0] and c not in new[1]]
    jobs = [([d for d in x if d != c], R.ABOUT) for c in both for x in (a, b)]
    with ProcessPoolExecutor(max_workers=2) as pool:
        hid = list(pool.map(B.called, jobs, chunksize=4))
    found = [c for i, c in enumerate(both) if c in hid[2 * i] and c in hid[2 * i + 1]]
    hints = [tuple(h["cell"]) for h in json.load(open(os.path.join(HERE, "BOTH.json"), encoding="utf-8"))["hints"]]
    out = {}
    for name, test in (("in the throat", lambda c: c[0] == "the inside or throat"),
                       ("elsewhere", lambda c: c[0] != "the inside or throat")):
        out[name] = {"hidden": sum(map(test, both)), "found": sum(map(test, found)), "empty": sum(map(test, empty)),
                     "called for": sum(map(test, hints))}
    return out


def selftest(old):
    ra, rb = lists(old); fill = (dict(ra), dict(rb))
    r = nine(old, fill)["the writer's sorting"]                                # 744's own laws fill none of its empties
    ok = r["the program's nine"] == [0, 9] and r["the plain count's nine"] == [0, 9]
    hint = tuple(json.load(open(os.path.join(old, "BOTH.json"), encoding="utf-8"))["hints"][0]["cell"])
    fill[0][hint] = ("exact", ["x"])                                             # the mutant: one hint filled by hand
    bad = nine(old, fill)["the writer's sorting"]["the program's nine"] == [1, 9]
    print("selftest", "ok" if ok and bad else "BAD"); return 0 if ok and bad else 1


def main():
    old = os.path.abspath(sys.argv[2])
    if "--selftest" in sys.argv:
        return selftest(old)
    new = lists(HERE); rep = {"where": where(new), "nine": nine(old, new)}
    json.dump(rep, open(os.path.join(HERE, "MORE.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps(rep, ensure_ascii=False, indent=1)); return 0


if __name__ == "__main__":
    sys.exit(main())
