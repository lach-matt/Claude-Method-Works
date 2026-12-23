"""Run item 647's three bindings on the collaboration's cypher program.

Usage: python3.12 -B run_sigma_ell.py ENGINE_CHECKOUT [--check]

Writes, for each binding, <TAG>.<name>.trace.json (the program's own output, unedited), CENSUS-<TAG>.tsv (every cell
of the population) and one SUMMARY.json.  --check reruns everything and compares it with SUMMARY.json.

Beside the program's decision it records three things the board works out with the program's own functions:
  the languages that admit a cell in every direction of the orientation-free coordinates, and in some direction (the
  trace lists one direction, the declared one);
  the exact law of the rows a candidate breaks (cypher_binding.invariants), which the program checks only for a
  unanimous vote;
  how the vote moves when one uncertain row is counted, or one exact row is dropped.
Stdlib only.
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
TAGS = ("MADE", "READ", "FIX")


def load(tag, part):
    return json.load(open(os.path.join(HERE, "%s.%s.json" % (tag, part)), encoding="utf-8"))


def votes(binding, cells, some=False):
    """For every cell of the population: the languages that admit it in every direction (or some), its own row left
    out."""
    free = binding["orientation_free"]
    turned = [cb._orient(binding, {c for c, f in zip(free, flips) if f})
              for flips in itertools.product((False, True), repeat=len(free))]
    full = [cb.closures(b, cells) for b in turned]
    out = {}
    for x in binding["population"]:
        sets = full if x not in cells else [cb.closures(b, [c for c in cells if c != x]) for b in turned]
        out[x] = [k for k in cb.LANGUAGES if (any if some else all)(x in s[k] for s in sets)]
    return out


def one(job):
    tag, cell = job
    return cell, cb.evaluate(load(tag, "binding"), list(cell))


def study(tag):
    spec, cands = load(tag, "binding"), load(tag, "candidates")
    b = cb.validate_binding(spec)
    coding = lambda s: b["sources"][s]["coding"]
    exact = [c for c, s in b["rows"] if coding(s) == "exact"]
    unsure = {s: c for c, s in b["rows"] if coding(s) == "uncertain"}
    base, every = votes(b, exact), votes(b, exact + list(unsure.values()))
    rep = {"rows": len(exact), "uncertain": sorted(unsure), "population": len(b["population"]), "candidates": {}}
    some = votes(b, exact, True), votes(b, exact + list(unsure.values()), True)
    plus = {s: votes(b, exact + [c]) for s, c in unsure.items()}
    less = {s: votes(b, [c for c in exact if c != r]) for r, s in b["rows"] if coding(s) == "exact"}
    for name, c in cands.items():
        x = tuple(c["cell"])
        holds, gate = cb.invariants(b, exact, x)
        broken = next((gate[k].get("statement") for k in ("affine", "polynomial", "lattice", "hull")
                       if isinstance(gate[k], dict) and gate[k].get("holds") is False), None)
        rep["candidates"][name] = {
            "cell": list(x), "meaning": c["meaning"], "exact_rows": base[x], "all_rows": every[x],
            "some_direction": {"exact_rows": some[0][x], "all_rows": some[1][x]},
            "law_broken": broken, "counting": {s: v[x] for s, v in plus.items()},
            "dropping": {s: v[x] for s, v in less.items() if v[x] != base[x]}}
    rep["law_broken_scope"] = "exact rows; checked whatever the vote"
    other = [x for x in b["population"] if x not in exact]
    tally = lambda v: {str(n): sum(1 for x in other if len(v[x]) == n) for n in range(6)}
    rep["non_row_cells_by_votes"] = {"exact_rows": tally(base), "all_rows": tally(every)}
    return rep, base, every, b


def main():
    head = subprocess.run(["git", "-C", ROOT, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    what_if = {}
    for tag, name in (("FIX", "FIELD"), ("FIX", "GRAV"), ("READ", "FAR_LIGHT"), ("READ", "INSIDE_LIGHT")):
        spec = load(tag, "binding")
        for s in spec["sources"].values():
            s["coding"] = "exact"
        t = cb.evaluate(spec, load(tag, "candidates")[name]["cell"])
        what_if["%s.%s" % (tag, name)] = {"decision": t["decision"], "binary": t["binary"], "reason": t["reason"],
                                          "by_orientation": t.get("by_orientation")}
    summary = {"what_if_every_uncertain_row_were_exact": what_if, "engine_checkout": head,
               "engine_sha256": cb.engine_digest(), "monotone_pin": cb.MONOTONE_ENGINE}
    traces, census = {}, {}
    with ProcessPoolExecutor(max_workers=6) as pool:
        jobs = [(t, tuple(c)) for t in TAGS for c in load(t, "binding")["population"]["cells"]]
        done = dict(zip(jobs, (r[1] for r in pool.map(one, jobs, chunksize=4))))
    for tag in TAGS:
        rep, base, every, b = study(tag)
        for name, c in rep["candidates"].items():
            t = done[(tag, tuple(c["cell"]))]
            traces[(tag, name)] = t
            c.update(decision=t["decision"], binary=t["binary"], basis=t.get("basis"), reason=t["reason"])
        counts = {}
        rows = {c for c, _ in b["rows"]}
        lines = ["cell\tobserved\tdecision\tbinary\tbasis\tvotes_exact\tvotes_all"]
        for x in b["population"]:
            t = done[(tag, x)]
            key = "%s %s" % (t["decision"], t["binary"])
            counts[key] = counts.get(key, 0) + 1
            lines.append("\t".join([" ".join(map(str, x)), "row" if x in rows else "", t["decision"], str(t["binary"]),
                                    str(t.get("basis")), ",".join(base[x]), ",".join(every[x])]))
        rep["census"] = counts
        rep["demanded_beyond_rows"] = [list(x) for x in b["population"]
                                       if done[(tag, x)].get("basis") == "DEMANDED_BY_EXACT_ROWS"]
        census[tag] = "\n".join(lines) + "\n"
        summary[tag] = rep
    text = json.dumps(summary, indent=1, ensure_ascii=False) + "\n"
    if "--check" in sys.argv:
        old = json.load(open(os.path.join(HERE, "SUMMARY.json"), encoding="utf-8"))
        new = json.loads(text)
        old.pop("engine_checkout"), new.pop("engine_checkout")
        same = old == new and all(open(os.path.join(HERE, "CENSUS-%s.tsv" % t), encoding="utf-8").read() == census[t]
                                  for t in TAGS)
        print("replay", "identical" if same else "DIFFERS")
        return 0 if same else 1
    for (tag, name), t in traces.items():
        with open(os.path.join(HERE, "%s.%s.trace.json" % (tag, name)), "w", encoding="utf-8") as f:
            json.dump(t, f, indent=1, ensure_ascii=False)
            f.write("\n")
    for tag in TAGS:
        with open(os.path.join(HERE, "CENSUS-%s.tsv" % tag), "w", encoding="utf-8") as f:
            f.write(census[tag])
    with open(os.path.join(HERE, "SUMMARY.json"), "w", encoding="utf-8") as f:
        f.write(text)
    for tag in TAGS:
        r = summary[tag]
        print("==", tag, r["rows"], "rows; census", r["census"], "; demanded", r["demanded_beyond_rows"])
        print("   non-row cells by votes", r["non_row_cells_by_votes"])
        for name, c in r["candidates"].items():
            print("  %-15s %s %s | exact %s | all %s" % (name, c["decision"], c["binary"], ",".join(c["exact_rows"]) or
                                                        "none", ",".join(c["all_rows"]) or "none"))
            print("      in some direction: exact", len(c["some_direction"]["exact_rows"]), "all",
                  len(c["some_direction"]["all_rows"]))
            print("      law:", c["law_broken"], "| counting", {k: len(v) for k, v in c["counting"].items()},
                  "| dropping", {k: len(v) for k, v in c["dropping"].items()})
    return 0


if __name__ == "__main__":
    sys.exit(main())
