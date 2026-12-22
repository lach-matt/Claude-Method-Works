"""Run the item 609 binding on the collaboration's cypher program and write the traces and a census.

Usage: python3 -B run_vacuum.py ENGINE_CHECKOUT [BINDING [TAG]]   (a checkout of warp-theory-collaboration at
24520d18; BINDING defaults to VACUUM-DE.binding.json, TAG to none).  Writes <name><TAG>.trace.json per candidate,
CENSUS<TAG>.tsv (every cell of the box) and SUMMARY<TAG>.json.  Stdlib only.
"""
import itertools
import json
import subprocess
import sys

root = sys.argv[1]
sys.path.insert(0, root)
from computational import cypher_binding as cb  # noqa: E402

BIND = sys.argv[2] if len(sys.argv) > 2 else "VACUUM-DE.binding.json"
TAG = sys.argv[3] if len(sys.argv) > 3 else ""
spec = json.load(open(BIND, encoding="utf-8"))
cands = json.load(open("CANDIDATES.json", encoding="utf-8"))
head = subprocess.run(["git", "-C", root, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
coords = spec["coordinates"]
exact = [r["cell"] for r in spec["rows"] if spec["sources"][r["source"]]["coding"] == "exact"]
rows = {tuple(r["cell"]) for r in spec["rows"]}


def missing_pairs(cell):
    """Pairs of the cell's values that no exact row has together (the board's arithmetic, not the program's)."""
    out = []
    for i, j in itertools.combinations(range(len(coords)), 2):
        if not any(r[i] == cell[i] and r[j] == cell[j] for r in exact):
            out.append("%s=%s & %s=%s" % (coords[i], cell[i], coords[j], cell[j]))
    return out


summary = {"binding": BIND, "engine_checkout": head, "engine_sha256": cb.engine_digest(),
           "monotone_pin": cb.MONOTONE_ENGINE, "candidates": {}}
for name, c in cands.items():
    t = cb.evaluate(spec, c["cell"])
    with open(name + TAG + ".trace.json", "w", encoding="utf-8") as f:
        json.dump(t, f, indent=1, ensure_ascii=False)
        f.write("\n")
    summary["candidates"][name] = {"cell": c["cell"], "decision": t["decision"], "binary": t["binary"],
                                   "basis": t.get("basis"), "reason": t["reason"], "admits": t.get("admits"),
                                   "uncertain_sources": t.get("uncertain_sources"),
                                   "missing_pairs_in_exact_rows": missing_pairs(c["cell"])}
    print(name, t["decision"], t["binary"], json.dumps(t.get("admits")), sep="  ")

order = spec["value_order"]
lines = ["cell\tobserved\tdecision\tbinary\tbasis\tadmits_exact\tadmits_all"]
counts = {}
for cell in itertools.product(*(order[k] for k in coords)):
    t = cb.evaluate(spec, list(cell))
    key = (t["decision"], t["binary"])
    counts[key] = counts.get(key, 0) + 1
    a = t.get("admits") or {}
    lines.append("%s\t%s\t%s\t%s\t%s\t%s\t%s" % (" ".join(map(str, cell)), "row" if cell in rows else "",
                 t["decision"], t["binary"], t.get("basis"), ",".join(a.get("exact_rows") or []),
                 ",".join(a.get("all_rows") or [])))
with open("CENSUS" + TAG + ".tsv", "w", encoding="utf-8") as f:
    f.write("\n".join(lines) + "\n")
summary["census"] = {"%s %s" % k: v for k, v in sorted(counts.items(), key=str)}
summary["demanded_cells"] = [l.split("\t")[0] for l in lines[1:] if "DEMANDED_BY_EXACT_ROWS" in l]
with open("SUMMARY" + TAG + ".json", "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=1)
    f.write("\n")
print("census", summary["census"])
print("demanded by the exact rows:", summary["demanded_cells"])
