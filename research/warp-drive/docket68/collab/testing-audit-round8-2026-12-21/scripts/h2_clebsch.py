"""Round 8, principle 2: the Clebsch-Gordan series. Coupling j1 and j2 gives the J from |j1 - j2| to
j1 + j2, and the dimensions add up: the sum of (2J + 1) is (2 j1 + 1)(2 j2 + 1). With twice the quantum
numbers, the rows are (2j1, 2j2, N) with N the number of J values, which is min(2j1, 2j2) + 1, and the
dimension identity is a polynomial law of degree 2 in (2j1, 2j2, D) with D = (2j1 + 1)(2j2 + 1)."""
import itertools, json, collections
from common8 import B, spec, gate_true
J = list(range(0, 7))
order = {"a": J, "b": J, "D": list(range(1, 50))}
box = list(itertools.product(*order.values()))
law = lambda c: c[2] == (c[0] + 1) * (c[1] + 1)
rows = [c for c in box if law(c)]
check = all(sum(2 * (j / 2) + 1 for j in range(abs(a - b), a + b + 1, 2)) == (a + 1) * (b + 1)
            for a in J for b in J)
out = {"box": len(box), "rows": len(rows), "series_identity_holds": check}
cand, passed, failed = gate_true(tuple(order), order, rows)
out["gate"] = {"unanimous": len(cand), "unanimous_violating": sum(not law(c) for c in cand),
               "gate_true": len(passed), "gate_true_violating": sum(not law(c) for c in passed),
               "refusals": dict(collections.Counter(failed.values()))}
print(json.dumps(out, indent=1, default=str))
