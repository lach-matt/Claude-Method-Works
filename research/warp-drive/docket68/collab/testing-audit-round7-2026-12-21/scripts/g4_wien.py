"""Round 7, principle 4: Wien's displacement law, lambda_max T = b, a product law, with lambda in
micrometres given as decimals. Since round 5 a decimal is read as written; b = 2898 um K here exactly."""
import itertools, json, collections
from fractions import Fraction
from common7 import B, spec, gate_true
T = [500, 1000, 1250, 2000, 2500, 4000, 5000]
lam = [5.796, 2.898, 2.3184, 1.449, 1.1592, 0.7245, 0.5796]
order = {"lam": sorted(lam), "T": T}
box = list(itertools.product(sorted(lam), T))
law = lambda c: Fraction(str(c[0])) * c[1] == 2898
rows = [c for c in box if law(c)]
out = {"box": len(box), "rows": len(rows)}
cand, passed, failed = gate_true(("lam", "T"), order, rows, {"statistics_order": 1})
out["gate"] = {"unanimous": len(cand), "unanimous_violating": sum(not law(c) for c in cand),
               "gate_true": len(passed), "gate_true_violating": sum(not law(c) for c in passed),
               "refusals": dict(collections.Counter(failed.values()))}
s = spec(("lam", "T"), order, box, rows[1:], {"statistics_order": 1})
r = B.evaluate(s, list(rows[0]))
out["held_out_first_row"] = [r["decision"], r["binary"], (r.get("invariants") or {}).get("encoding")]
# The gate itself, asked of a violator directly: the product law must be found in the decimals.
parsed = B.validate_binding(spec(("lam", "T"), order, box, rows, {"statistics_order": 1}))
holds, report = B.invariants(parsed, rows, (2.898, 2000))
out["gate_on_(2.898, 2000)"] = {"holds": holds, "encoding": report["encoding"],
                                "polynomial": report.get("polynomial"), "affine": report.get("affine")}
print(json.dumps(out, indent=1, default=str))
