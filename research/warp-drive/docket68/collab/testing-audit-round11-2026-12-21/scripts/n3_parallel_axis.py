"""Round 11, principle 3: the parallel-axis theorem, I = I_cm + m d^2. The law is cubic in (I_cm, m, d, I), since
m multiplies d^2. The gate's automatic degree is the largest the rows can fix, so it is asked at that degree and
at the law's own degree, 3, declared."""
import itertools, json
from common11 import B, spec, unanimous
lawful = [(i, m, d, i + m * d * d) for i in range(3) for m in range(1, 4) for d in range(3)]
order = {"Icm": [0, 1, 2], "m": [1, 2, 3], "d": [0, 1, 2], "I": sorted({r[3] for r in lawful})}
law = lambda c: c[3] == c[0] + c[1] * c[2] ** 2
held = lawful[1::5]
rows = [r for r in lawful if r not in held]
cand, parsed = unanimous(tuple(order), order, rows, {"statistics_order": 2})
out = {"lawful": len(lawful), "rows": len(rows), "box": len(list(itertools.product(*order.values()))),
       "unanimous": len(cand), "unanimous_violating": sum(not law(c) for c in cand)}
box = list(itertools.product(*order.values()))
for degree in (None, 3):
    p = dict(parsed, invariant_degree=degree)
    passed = [c for c in sorted(cand) if B.invariants(p, rows, c)[0]]
    alone = [c for c in box if c not in set(rows) and B.invariants(p, rows, c)[0]]
    poly = B.invariants(p, rows, box[0])[1].get("polynomial")
    out[f"degree_{degree or 'automatic'}"] = {
        "degree_used": poly.get("degree") if isinstance(poly, dict) else poly,
        "gate_true": len(passed), "gate_true_violating": [c for c in passed if not law(c)],
        "held_out_recalled": sum(h in passed for h in held),
        "gate_alone_passing": len(alone), "gate_alone_off_law": sum(not law(c) for c in alone)}
print(json.dumps(out, indent=1, default=str))
