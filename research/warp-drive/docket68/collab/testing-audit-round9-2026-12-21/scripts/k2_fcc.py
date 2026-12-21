"""Round 9, principle 2: the structure factor of the face-centred cubic lattice. A reflection (h, k, l) is
allowed exactly when h, k and l are all even or all odd, and extinct when they are mixed. This is a
congruence law on the Miller indices, for the lattice gate."""
import itertools, json, collections
from common9 import B, spec, gate_true
H = list(range(0, 6))
order = {"h": H, "k": H, "l": H}
box = list(itertools.product(H, H, H))
law = lambda c: len({x % 2 for x in c}) == 1
rows = [c for c in box if law(c)]
out = {"box": len(box), "rows": len(rows)}
cand, passed, failed = gate_true(tuple(order), order, rows)
out["all_rows"] = {"unanimous": len(cand), "unanimous_violating": sum(not law(c) for c in cand),
                   "gate_true": len(passed), "gate_true_violating": sum(not law(c) for c in passed),
                   "refusals": dict(collections.Counter(failed.values()))}
small = [c for c in rows if max(c) <= 3]
cand, passed, failed = gate_true(tuple(order), order, small)
out["from_indices_up_to_3"] = {"rows": len(small), "unanimous": len(cand),
                               "unanimous_violating": sum(not law(c) for c in cand),
                               "gate_true": len(passed), "gate_true_violating": sum(not law(c) for c in passed),
                               "refusals": dict(collections.Counter(failed.values()))}
print(json.dumps(out, indent=1, default=str))
