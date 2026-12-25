"""Item 744, the second way of asking the cypher program: do the things that HOLD call for the things that are MISSING?

Written before the answer was seen.  The same cells, program, 60 orders and controls as run_laws.py.
ROWS.  A cell is a row when some condition of conditions.json that holds sits there: "exact" if one of them is shown,
"uncertain" if they all hold by a ruling.  MISSING conditions are the ones "asked for, nothing known gives it" and "not
known".  They are no rows.
FOR EACH MISSING CONDITION, by the cells it sits in:
  covered       something that holds sits in every one of them already, so the program can't speak of it
  called for    an empty cell of it is telling: demanded under all 60 orders, by chance in fewer than 1 in 5, and still
                when any one holding condition is left out
  not called for   otherwise
A telling cell where nothing missing sits is a place we hadn't thought of.
TWO SORTINGS: conditions.json's own, and second_conditions.json by a reader who saw only the sentences.  An answer COUNTS
only if both give it.
Usage: python3 -B run_conditions.py ENGINE_CHECKOUT      writes CONDITIONS.json; about a minute
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import run_laws


def holds(c):
    return c["state"].startswith("holds")


def ask(conds):
    made = [{"id": c["id"], "status": "exact" if c["state"].startswith("holds, shown") else "ruled", "cells": c["cells"]}
            for c in conds if holds(c)]
    rep = run_laws.study(made); held = {tuple(x) for m in made for x in m["cells"]}
    telling = {tuple(k.split(" | ")) for k in rep["telling"]}; out = {}
    for c in conds:
        if holds(c) or c["state"].startswith("false"):
            continue
        cells = {tuple(x) for x in c["cells"]}
        out[c["id"]] = "covered" if cells <= held else "called for" if cells & telling else "not called for"
    miss = {tuple(x) for c in conds if c["id"] in out for x in c["cells"]}
    return {"missing": out, "telling": rep["telling"], "strong": rep["strong"], "control": rep["control"],
            "rows": rep["cells_with_a_law"], "exact_rows": rep["exact_rows"],
            "not_thought_of": sorted(" | ".join(x) for x in telling - miss), "cells": rep["cells"]}


def main():
    conds = json.load(open(os.path.join(HERE, "conditions.json"), encoding="utf-8"))
    second = json.load(open(os.path.join(HERE, "second_conditions.json"), encoding="utf-8"))
    a = ask(conds); b = ask([dict(c, cells=second[c["id"]]) for c in conds])
    both = {i: a["missing"][i] for i in a["missing"] if a["missing"][i] == b["missing"][i]}
    rep = {"first": a, "second": b, "both": both,
           "both_not_thought_of": sorted(set(a["not_thought_of"]) & set(b["not_thought_of"]))}
    json.dump(rep, open(os.path.join(HERE, "CONDITIONS.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    name = {c["id"]: c["short"] for c in conds}
    for n, r in (("first", a), ("second", b)):
        print(n, "rows", r["rows"], "exact", r["exact_rows"], "control", r["control"], "telling", r["telling"],
              "strong", len(r["strong"]))
        for k in ("called for", "not called for", "covered"):
            print("  ", k, [i + " " + name[i] for i, v in r["missing"].items() if v == k])
    print("both called for", [i + " " + name[i] for i, v in both.items() if v == "called for"],
          rep["both_not_thought_of"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
