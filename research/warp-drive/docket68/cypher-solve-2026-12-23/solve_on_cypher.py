"""Item 648: the equations for ell and sigma, put to the collaboration's cypher program.

Usage: python3.12 -B solve_on_cypher.py ENGINE_CHECKOUT [--check]

Three parts, each run on the program's own code:

  UNITS   the equations in the program's equation format, through its dimension check.
  SOLVE   each equation as a row of powers.  "ell^2 sigma = a known number" is the row (2, 1, 0) in the powers of (ell,
          sigma, content); "ell^4/content = a known number" is (4, 0, -1).  Products and quotients of equations are
          equations too, so the rows are every whole-number combination that fits the box.  A quantity is solved for when
          the row holding it alone, say (4, 0, 0) for ell^4, is demanded by the other rows.
  VALUES  the explicit solutions, exactly, in units of 1/15360: content c4, 16 pi^2 (ell/L)^4 and 9 rho rho_P/sigma^2.
          The program reads the equations off every solution but the one asked for, then says which values fit there.

A candidate's own row, where it has one, is dropped before asking.  Writes one .binding.json per system, the main
traces and SUMMARY.json; --check reruns and compares.  Stdlib only.
"""
import importlib.util
import itertools
import json
import os
import subprocess
import sys
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction as F

ROOT = os.path.abspath(sys.argv[1])
sys.path.insert(0, ROOT)
from computational import audit_equation_dimensions as aed  # noqa: E402
from computational import cypher_binding as cb  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
LEM = os.path.join(os.path.dirname(HERE), "lemmas")
GEN = "board coding, item 648, 2026-12-23"
GRAVITY, VACUUM = (2, 1, 0), (4, 0, -1)
SYSTEMS = {
    "TWO": ([GRAVITY, VACUUM], "what we have: gravity's strength, and the dark energy as the fields' vacuum energy"),
    "FIELDS": ([GRAVITY, VACUUM, (0, 0, 1)], "and the list of the bulk's fields, so c4 is a known number"),
    "BALANCE": ([GRAVITY, VACUUM, (2, 0, 0)], "and a gravity balance that reads beta = (2/3) ell^2"),
    "LENGTH": ([GRAVITY, VACUUM, (1, 0, 0)], "and a reading or a tie of ell itself: LISA's note, or the Higgs tie")}
ASK = {"ell^4": (4, 0, 0), "ell^2": (2, 0, 0), "ell": (1, 0, 0), "sigma^2": (0, 2, 0), "sigma": (0, 1, 0),
       "content": (0, 0, 1), "sigma^2 content": (0, 2, 1)}
SMALL, WIDE = ((-4, 4), (-2, 2), (-1, 1)), ((-6, 6), (-3, 3), (-2, 2))


def binding(name, box, drop=None):
    spans = [list(range(a, b + 1)) for a, b in box]
    eqs = SYSTEMS[name][0]
    rows = set()
    for m in itertools.product(range(-6, 7), repeat=len(eqs)):
        v = tuple(sum(k * e[i] for k, e in zip(m, eqs)) for i in range(3))
        if all(x in s for x, s in zip(v, spans)):
            rows.add(v)
    src = {"edition": "lemmas/ell_solve.py Y1, item 648", "generator": GEN, "coding": "exact"}
    return {"schema": "cypher-binding/0.3", "name": "solve-%s-item648" % name.lower(),
            "predicate": "demanded-by-other-rows", "coordinates": ["ell", "sigma", "content"],
            "value_order": dict(zip(("ell", "sigma", "content"), spans)),
            "population": {"cells": [list(c) for c in itertools.product(*spans)], "source": "box"},
            "rows": [{"cell": list(r), "source": "equations"} for r in sorted(rows) if r != drop],
            "sources": {"box": {**src, "locator": "every set of powers in the declared range"},
                        "equations": {**src, "locator": "whole-number combinations of " + str(eqs)}},
            "roster": "33.1", "options": {"statistics_order": 2}}


def ask(job):
    name, what, wide = job
    t = cb.evaluate(binding(name, WIDE if wide else SMALL, ASK[what]), list(ASK[what]))
    inv = t.get("invariants") or {}
    law = next((v["statement"] for v in inv.values() if isinstance(v, dict) and v.get("holds") is False), None)
    a = t.get("admits") or {}
    return job, t, {"decision": t["decision"], "binary": t["binary"], "basis": t.get("basis"),
                    "languages": len(a.get("exact_rows") or []), "law_broken": law}


def units():
    """The equations with their number factors left out, which carry no units."""
    dims = {"G": {"L": 3, "M": -1, "T": -2}, "c": {"L": 1, "T": -1}, "hbar": {"M": 1, "L": 2, "T": -1},
            "ell": {"L": 1}, "sigma": {"M": 1, "L": -1, "T": -2}, "rho": {"M": 1, "L": -1, "T": -2}, "c4": {},
            "beta": {"L": 2}, "E0": {"M": 1, "L": 2, "T": -2}}
    eqs = {"gravity": (["sigma*ell^2", "rho*ell^2"], ["c^4/G"]), "vacuum": (["rho*ell^4"], ["c4*hbar*c"]),
           "balance": (["beta"], ["ell^2"]), "higgs": (["ell*hbar*G*E0^3"], ["hbar^3*c^6"]),
           "solution_ell": (["ell^4"], ["c4*hbar*c/rho"]), "solution_sigma": (["sigma^2*c4"], ["rho*c^7/hbar/G^2"])}
    checks = [{"equation": "item648." + k, "convention": "SI, base dimensions M, L, T; pure numbers left out",
               "dimensions": dims, "lhs": a, "rhs": b} for k, (a, b) in eqs.items()]
    wrong = {**checks[0], "equation": "control.wrong_power", "lhs": ["sigma*ell^3"]}
    found = aed.audit_dimensions({"dimensional_checks": checks + [wrong]})
    return {f["equation"]: f["severity"] for f in found}


def values():
    """The contents of up to six conformal fields with c4 up to 1000/15360 (ell_solve.py Y6), solved exactly."""
    spec = importlib.util.spec_from_file_location("c648", os.path.join(LEM, "ell_cocycle.py"))
    table = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(table)
    each = [F(table.TABLE_II[k][2]) for k in ("D", "R", "M")]
    found = {15360 * sum(k * v for k, v in zip(n, each)) for n in itertools.product(range(7), repeat=3)
             if 1 <= sum(n) <= 6}
    assert all(x.denominator == 1 for x in found)
    known = sorted(int(x) for x in found if 0 < x <= 1000)
    out = {"contents": known, "unit": "1/15360", "solved": {}}
    src = {"edition": "lemmas/ell_solve.py Y1, Y6", "locator": "exact solutions, up to six fields",
           "generator": GEN, "coding": "exact"}
    names = ("content", "ell4", "inverse_sigma2")
    for asked in [k for k in known if k <= 510]:              # the window's top is 510.5
        cells = [(k, k, k) for k in known if k != asked]
        spec = {"schema": "cypher-binding/0.3", "name": "values-item648", "predicate": "demanded-by-other-rows",
                "coordinates": list(names), "value_order": {k: known for k in names},
                "population": {"cells": [list(c) for c in itertools.product(known, repeat=3)], "source": "all"},
                "rows": [{"cell": list(c), "source": "all"} for c in cells], "sources": {"all": src}, "roster": "33.1",
                "invariant_degree": 2}
        b = cb.validate_binding(spec)
        fits = []
        for u, w in itertools.product(known, repeat=2):
            gate = cb.invariants(b, cells, (asked, u, w))[1]
            broken = [k for k in ("affine", "polynomial", "lattice")
                      if not isinstance(gate[k], dict) or gate[k].get("holds") is False]
            if not broken:                                              # 186 is the smallest, so only its hull fails
                fits.append([u, w])
        out["solved"][str(asked)] = fits
        if asked == 186:
            wrong = ((186, 668, 186), (186, 186, 668))
            out["laws"] = [cb.invariants(b, cells, x)[1]["affine"]["statement"] for x in wrong]
    out["one_answer_each"] = all(v == [[int(k), int(k)]] for k, v in out["solved"].items())
    return out


def main():
    jobs = [(n, w, False) for n in SYSTEMS for w in ASK] + [("TWO", w, True) for w in ASK]
    head = subprocess.run(["git", "-C", ROOT, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    with ProcessPoolExecutor(max_workers=4) as pool:
        val = pool.submit(values)
        done = list(pool.map(ask, sorted(jobs, key=lambda j: j[0] != "LENGTH")))
        val = val.result()
    s = {"engine_sha256": cb.engine_digest(), "monotone_pin": cb.MONOTONE_ENGINE, "units": units(), "values": val}
    for (name, what, wide), t, r in done:
        s.setdefault("solve", {}).setdefault(name + (" (wide box)" if wide else ""), {})[what] = r
    order = [n for n in SYSTEMS] + ["TWO (wide box)"]
    s["solve"] = {n: {w: s["solve"][n][w] for w in ASK} for n in order}
    if "--check" in sys.argv:
        old = json.load(open(os.path.join(HERE, "SUMMARY.json"), encoding="utf-8"))
        old.pop("engine_checkout")
        same = old == json.loads(json.dumps(s))
        print("replay", "identical" if same else "DIFFERS")
        return 0 if same else 1
    for name in SYSTEMS:
        with open(os.path.join(HERE, name + ".binding.json"), "w", encoding="utf-8") as f:
            json.dump(binding(name, SMALL), f, indent=None, ensure_ascii=False)
            f.write("\n")
    for (name, what, wide), t, r in done:
        if what in ("ell^4", "sigma^2", "ell", "sigma") and not wide:
            fn = "%s.%s.trace.json" % (name, what.replace("^", ""))
            t.pop("removal_witnesses", None)
            with open(os.path.join(HERE, fn), "w", encoding="utf-8") as f:
                json.dump(t, f, indent=1, ensure_ascii=False)
                f.write("\n")
    with open(os.path.join(HERE, "SUMMARY.json"), "w", encoding="utf-8") as f:
        json.dump({"engine_checkout": head, **s}, f, indent=1, ensure_ascii=False)
        f.write("\n")
    print("units", s["units"])
    for n, rows in s["solve"].items():
        for w, r in rows.items():
            print("%-15s %-16s %-11s %-5s %s %s" % (n, w, r["decision"], r["binary"], r["languages"],
                                                    r["law_broken"] or ""))
    print("values: one answer each", val["one_answer_each"], len(val["solved"]), "contents asked;", val["laws"],
          val["solved"]["186"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
