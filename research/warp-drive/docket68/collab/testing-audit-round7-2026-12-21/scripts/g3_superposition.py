"""Round 7, principle 3: the superposition principle. The solutions of a linear homogeneous system form a
lattice cone: sums of solutions are solutions.

Rows are the small non-negative integer solutions of x + y = z and y = w (a two-equation system in four
unknowns). Every unanimous candidate that violates the system must be refused, and every superposition
of two rows that lies in the box is asked."""
import itertools, json, collections
from common7 import B, spec, gate_true
Vs = list(range(0, 5))
order = {"x": Vs, "y": Vs, "z": Vs, "w": Vs}
box = list(itertools.product(*order.values()))
law = lambda c: c[0] + c[1] == c[2] and c[1] == c[3]
lawful = [c for c in box if law(c)]
small = [c for c in lawful if c[2] <= 2]
out = {"box": len(box), "lawful": len(lawful), "rows": len(small)}
cand, passed, failed = gate_true(tuple(order), order, small)
out["gate"] = {"unanimous": len(cand), "unanimous_violating": sum(not law(c) for c in cand),
               "gate_true": len(passed), "gate_true_violating": sum(not law(c) for c in passed),
               "refusals": dict(collections.Counter(failed.values()))}
sums = sorted({tuple(a + b for a, b in zip(p, q)) for p in small for q in small} & set(box) - set(small))
dec = collections.Counter()
for c in sums:
    r = B.evaluate(spec(tuple(order), order, box, small), list(c))
    dec[(r["decision"], r["binary"])] += 1
out["superpositions"] = {"asked": len(sums), "all_lawful": all(law(c) for c in sums),
                         "decisions": {str(k): v for k, v in dec.items()}}
print(json.dumps(out, indent=1, default=str))
