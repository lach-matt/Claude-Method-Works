"""Round 9, principle 5: Faraday's laws of electrolysis. The charge passed is Q = z n F: with F = 1 and
integer charge numbers z and amounts n, the rows are (z, n, Q) with Q = z n, a product law."""
import itertools, json, collections
from common9 import B, spec, gate_true
order = {"z": [1, 2, 3], "n": list(range(0, 5)), "Q": list(range(0, 13))}
box = list(itertools.product(*order.values()))
law = lambda c: c[2] == c[0] * c[1]
rows = [c for c in box if law(c)]
out = {"box": len(box), "rows": len(rows)}
cand, passed, failed = gate_true(tuple(order), order, rows)
out["gate"] = {"unanimous": len(cand), "unanimous_violating": sum(not law(c) for c in cand),
               "gate_true": len(passed), "gate_true_violating": sum(not law(c) for c in passed),
               "refusals": dict(collections.Counter(failed.values()))}
dec = collections.Counter(); wrong = []
for c in rows:
    r = B.evaluate(spec(tuple(order), order, box, [x for x in rows if x != c]), list(c))
    dec[(r["decision"], r["binary"])] += 1
out["held_out"] = {str(k): v for k, v in dec.items()}
print(json.dumps(out, indent=1, default=str))
