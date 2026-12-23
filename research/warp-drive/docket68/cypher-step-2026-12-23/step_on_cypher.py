"""Item 662: can the dark-energy step be derived, and is the heavy field's strength fixed?  Put to the collaboration's
cypher program, as M suggested.

Usage: python3.12 -B step_on_cypher.py ENGINE_CHECKOUT [--check]

As at item 648, each equation is a row of powers.  "step x l x M = a known number" is (1, 0, 1, 1) in the powers of
(ell, content, step, heavy).  Products and quotients of equations are equations too, so the rows are every whole-number
combination that fits the box.  A quantity is fixed when the row that holds it alone is demanded by the other rows; a
candidate's own row, where it has one, is dropped before asking.

  STEP      ell the bulk's length, content the pure number c4 = 16 pi^2 rho l^4/hbar c, step the distance of our leak
            from the balance point, heavy the heavy field's mass.  The dark energy rho is measured, a known number.
      energy     content / ell^4     the dark energy, measured
      left       content / step      the dark energy is what the step leaves (654, 657)
      one        ell heavy^2         our plane's push, once the strength is given (659)
      thickness  ell step heavy      the step comes from our plane's thickness, step = a number x t/l (ell_step.py Q3)
      length     ell                 the bulk's length, measured
  STRENGTH  heavy the mass, size f, ell, strength g.
      push       heavy size^2 ell^2       sigma = 2 f^2 M, and sigma l^2 is known (656, 659)
      meaning    heavy^3 / (size^2 g)     what the strength is (659)

Writes one .binding.json per system, the traces and SUMMARY.json; --check reruns and compares.  Stdlib only.
"""
import itertools
import json
import os
import subprocess
import sys
from concurrent.futures import ProcessPoolExecutor

ROOT = os.path.abspath(sys.argv[1])
sys.path.insert(0, ROOT)
from computational import cypher_binding as cb  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
GEN = "board coding, item 662, 2026-12-23"
STEP, STRENGTH = ("ell", "content", "step", "heavy"), ("heavy", "size", "ell", "strength")
HAVE = [(-4, 1, 0, 0), (0, 1, -1, 0)]
ONE, THICK, LENGTH = (1, 0, 0, 2), (1, 0, 1, 1), (1, 0, 0, 0)
FIELD = [(1, 2, 2, 0), (3, -2, 0, -1)]
BOX = {STEP: ((-9, 9), (-1, 1), (-1, 1), (-2, 2)), STRENGTH: ((-3, 3), (-2, 2), (-2, 2), (-1, 1))}
SYSTEMS = {
    "HAVE": (STEP, HAVE, "what we have"),
    "ONE": (STEP, HAVE + [ONE], "and the heavy field's strength given"),
    "THICK": (STEP, HAVE + [ONE, THICK], "and the step put down to our plane's thickness"),
    "LENGTH": (STEP, HAVE + [LENGTH], "what we have, and l measured"),
    "FIELD": (STRENGTH, FIELD, "the heavy field's own equations"),
    "FIELD_ELL": (STRENGTH, FIELD + [(0, 0, 1, 0)], "and l measured"),
    "FIELD_BOTH": (STRENGTH, FIELD + [(0, 0, 1, 0), (1, 0, 0, 0)], "and l and its mass measured")}
ASK = {STEP: {"step": (0, 0, 1, 0), "ell": (1, 0, 0, 0), "ell^4 / step": (4, 0, -1, 0), "ell^9": (9, 0, 0, 0)},
       STRENGTH: {"strength": (0, 0, 0, 1), "heavy": (1, 0, 0, 0)}}


def binding(name, drop=None):
    names, eqs, _ = SYSTEMS[name]
    spans = [list(range(a, b + 1)) for a, b in BOX[names]]
    many = range(-12, 13) if len(eqs) < 4 else range(-9, 10)
    rows = {v for v in (tuple(sum(k * e[i] for k, e in zip(m, eqs)) for i in range(4))
                        for m in itertools.product(many, repeat=len(eqs))) if all(x in s for x, s in zip(v, spans))}
    src = {"edition": "lemmas/ell_step.py, item 662", "generator": GEN, "coding": "exact"}
    return {"schema": "cypher-binding/0.3", "name": "step-%s-item662" % name.lower().replace("_", "-"),
            "predicate": "demanded-by-other-rows", "coordinates": list(names), "value_order": dict(zip(names, spans)),
            "population": {"cells": [list(c) for c in itertools.product(*spans)], "source": "box"},
            "rows": [{"cell": list(r), "source": "equations"} for r in sorted(rows) if r != drop],
            "sources": {"box": {**src, "locator": "every set of powers in the declared range"},
                        "equations": {**src, "locator": "whole-number combinations of " + str(eqs)}},
            "roster": "33.1", "options": {"statistics_order": 2}}


def ask(job):
    name, what = job
    cell = ASK[SYSTEMS[name][0]][what]
    t = cb.evaluate(binding(name, cell), list(cell))
    inv = t.get("invariants") or {}
    law = next((v["statement"] for v in inv.values() if isinstance(v, dict) and v.get("holds") is False), None)
    return job, t, {"decision": t["decision"], "binary": t["binary"], "basis": t.get("basis"),
                    "languages": len((t.get("admits") or {}).get("exact_rows") or []), "law_broken": law}


def main():
    jobs = [(n, w) for n in SYSTEMS for w in ASK[SYSTEMS[n][0]]]
    head = subprocess.run(["git", "-C", ROOT, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    with ProcessPoolExecutor(max_workers=4) as pool:
        done = list(pool.map(ask, jobs))
    s = {"engine_sha256": cb.engine_digest(), "monotone_pin": cb.MONOTONE_ENGINE, "solve": {}}
    for (name, what), _, r in done:
        s["solve"].setdefault(name, {})[what] = r
    if "--check" in sys.argv:
        with open(os.path.join(HERE, "SUMMARY.json"), encoding="utf-8") as f:
            old = json.load(f)
        old.pop("engine_checkout")
        same = old == json.loads(json.dumps(s))
        print("replay", "identical" if same else "DIFFERS")
        return 0 if same else 1
    for name in SYSTEMS:
        with open(os.path.join(HERE, name + ".binding.json"), "w", encoding="utf-8") as f:
            json.dump(binding(name), f, ensure_ascii=False)
            f.write("\n")
    for (name, what), t, _ in done:
        if what in ("step", "strength") or (name, what) == ("THICK", "ell^9"):
            t.pop("removal_witnesses", None)
            with open(os.path.join(HERE, "%s.%s.trace.json" % (name, what.replace("^", ""))), "w",
                      encoding="utf-8") as f:
                json.dump(t, f, indent=1, ensure_ascii=False)
                f.write("\n")
    with open(os.path.join(HERE, "SUMMARY.json"), "w", encoding="utf-8") as f:
        json.dump({"engine_checkout": head, **s}, f, indent=1, ensure_ascii=False)
        f.write("\n")
    for n, rows in s["solve"].items():
        for w, r in rows.items():
            print("%-11s %-14s %-11s %-5s %s %s" % (n, w, r["decision"], r["binary"], r["languages"],
                                                    r["law_broken"] or ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
