"""Round 11, principle 4: the angles of a Euclidean triangle sum to 180 degrees. Angles are multiples of 15
degrees from 15 to 150. The law is affine, and every angle is positive, so the hull matters too."""
import itertools, json
from common11 import B, spec, gate_true, census
V = list(range(15, 151, 15))
lawful = [c for c in itertools.product(V, V, V) if sum(c) == 180]
order = {"A": V, "B": V, "C": V}
law = lambda c: sum(c) == 180
held = lawful[3::4]
rows = [r for r in lawful if r not in held]
cand, passed, failed = gate_true(tuple(order), order, rows, {"statistics_order": 2})
out = {"lawful": len(lawful), "rows": len(rows), "box": len(V) ** 3, "unanimous": len(cand),
       "gate_true": len(passed), "gate_true_violating": sorted(c for c in passed if not law(c)),
       "held_out_recalled": sum(h in passed for h in held), "held_out": len(held),
       "refusals": {k: list(failed.values()).count(k) for k in set(failed.values())}}
box = list(itertools.product(*order.values()))
r = B.evaluate(spec(tuple(order), order, box, rows, {"statistics_order": 2}), list(held[0]))
out["example"] = [held[0], r["decision"], r["binary"], (r.get("invariants") or {}).get("affine")]
print(json.dumps(out, indent=1, default=str))
