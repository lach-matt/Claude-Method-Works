"""Round 3, principle 1: addition of angular momenta, |j1 - j2| <= J <= j1 + j2, j1 + j2 + J integral."""
import itertools, json, collections
from common3 import B, spec, gate_true
# Twice the quantum numbers, so every value is an integer.
J2 = list(range(0, 7))          # 2j from 0 to 3
box = list(itertools.product(J2, J2, J2))
def allowed(c):
    a, b, j = c
    return abs(a - b) <= j <= a + b and (a + b + j) % 2 == 0
lawful = [c for c in box if allowed(c)]
order = {"2j1": J2, "2j2": J2, "2J": J2}
out = {"box": len(box), "lawful": len(lawful)}
cand, passed, failed = gate_true(tuple(order), order, lawful)
out["all_lawful_rows"] = {"unanimous": len(cand), "unanimous_violating": sum(not allowed(c) for c in cand),
                          "gate_true": len(passed), "gate_true_violating": sum(not allowed(c) for c in passed),
                          "refusals": dict(collections.Counter(failed.values()))}
# Prediction: rows with j1, j2 <= 1 only; ask about every cell with j1 or j2 = 3/2.
rows = [c for c in lawful if c[0] <= 2 and c[1] <= 2]
cand, passed, failed = gate_true(tuple(order), order, rows)
out["small_rows"] = {"rows": len(rows), "unanimous": len(cand), "gate_true": sorted(passed),
                     "gate_true_violating": sum(not allowed(c) for c in passed),
                     "refusals": dict(collections.Counter(failed.values()))}
# Held out, through the evaluator, law population, j1 <-> j2 symmetric by construction.
dec = collections.Counter(); per = {}
for c in lawful:
    r = B.evaluate(spec(tuple(order), order, lawful, [x for x in lawful if x != c]), list(c))
    per[c] = (r["decision"], r["binary"]); dec[per[c]] += 1
out["held_out"] = {str(k): v for k, v in dec.items()}
out["exchange_asymmetry"] = sum(per[c] != per[(c[1], c[0], c[2])] for c in lawful)
print(json.dumps(out, indent=1, default=str))
