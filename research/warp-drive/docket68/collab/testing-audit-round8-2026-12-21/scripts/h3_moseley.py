"""Round 8, principle 3: Moseley's law. The K-alpha frequency grows as (Z - 1)^2: f / f0 = (Z - 1)^2 with
f0 = (3/4) R c. Rows for Z = 2 to 8; asked: violators inside the rows' range, and Z = 9 to 11 beyond it,
with the population every lawful point, so a held-out Z beyond the rows occurs in no other population cell."""
import itertools, json, collections
from common8 import B, spec, gate_true
Z = list(range(2, 12)); F = sorted({(z - 1) ** 2 for z in Z} | {2, 5, 10, 17, 26})
order = {"Z": Z, "f": F}
box = list(itertools.product(Z, F))
law = lambda c: c[1] == (c[0] - 1) ** 2
lawful = [c for c in box if law(c)]
rows = [c for c in lawful if c[0] <= 8]
out = {"box": len(box), "rows": len(rows)}
cand, passed, failed = gate_true(("Z", "f"), order, rows, {"statistics_order": 1})
out["gate"] = {"unanimous": len(cand), "unanimous_violating": sum(not law(c) for c in cand),
               "gate_true": len(passed), "gate_true_violating": sum(not law(c) for c in passed),
               "refusals": dict(collections.Counter(failed.values()))}
asks = collections.Counter(); reasons = {}
for c in [x for x in lawful if x[0] > 8]:
    r = B.evaluate(spec(("Z", "f"), order, lawful, rows, {"statistics_order": 1}), list(c))
    asks[(r["decision"], r["binary"])] += 1
    reasons[str(c)] = r["reason"][:160]
out["beyond_the_rows"] = {"decisions": {str(k): v for k, v in asks.items()}, "reasons": reasons}
print(json.dumps(out, indent=1, default=str))
