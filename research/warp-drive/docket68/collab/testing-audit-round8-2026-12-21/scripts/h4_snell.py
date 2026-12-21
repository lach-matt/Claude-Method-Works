"""Round 8, principle 4: Snell's law, n1 sin(t1) = n2 sin(t2), with indices and sines as decimals.
The rows are exact: n in {1, 1.25, 1.5, 2} and sines in steps of 0.1 whose products match."""
import itertools, json, collections
from fractions import Fraction
from common8 import B, spec, gate_true
N = [1.0, 1.25, 1.5, 2.0]; Sv = [round(0.1 * k, 1) for k in range(0, 11)]
order = {"n1": N, "s1": Sv, "n2": N, "s2": Sv}
box = list(itertools.product(*order.values()))
q = lambda x: Fraction(str(x))
law = lambda c: q(c[0]) * q(c[1]) == q(c[2]) * q(c[3])
rows = [c for c in box if law(c)]
out = {"box": len(box), "rows": len(rows)}
cand, passed, failed = gate_true(tuple(order), order, rows)
out["gate"] = {"unanimous": len(cand), "unanimous_violating": sum(not law(c) for c in cand),
               "gate_true": len(passed), "gate_true_violating": sum(not law(c) for c in passed),
               "violating_examples": sorted(c for c in passed if not law(c))[:5],
               "refusals": dict(collections.Counter(failed.values()))}
print(json.dumps(out, indent=1, default=str))
