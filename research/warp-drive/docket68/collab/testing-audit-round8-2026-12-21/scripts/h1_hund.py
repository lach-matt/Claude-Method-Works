"""Round 8, principle 1: the LS terms of two equivalent electrons, l^2, the ground of Hund's rules.

Two electrons in one subshell of orbital l allow exactly the terms with L + S even, S in {0, 1} and
L <= 2l: for p^2 the terms 1S, 3P, 1D; for d^2, 1S 3P 1D 3F 1G; for f^2 up to 1I. Hund's first rule then
puts the ground term at the largest S. The rows are the allowed (l, L, S) for l = 1, 2, 3."""
import itertools, json, collections
from common8 import B, spec, gate_true
order = {"l": [1, 2, 3], "L": list(range(0, 7)), "S": [0, 1]}
box = list(itertools.product(*order.values()))
law = lambda c: c[1] <= 2 * c[0] and (c[1] + c[2]) % 2 == 0
rows = [c for c in box if law(c)]
out = {"box": len(box), "rows": len(rows)}
cand, passed, failed = gate_true(tuple(order), order, rows)
out["all_rows"] = {"unanimous": len(cand), "unanimous_violating": sum(not law(c) for c in cand),
                   "gate_true": len(passed), "refusals": dict(collections.Counter(failed.values()))}
dec = collections.Counter(); wrong = []
for c in box:
    r = B.evaluate(spec(tuple(order), order, box, [x for x in rows if x != c]), list(c))
    dec[(law(c), r["decision"], r["binary"])] += 1
    if r["binary"] is True and not law(c):
        wrong.append(c)
out["every_cell_held_out"] = {"decisions": {str(k): v for k, v in sorted(dec.items(), key=str)},
                              "true_on_a_forbidden_term": wrong}
# From p^2 and d^2 only, predict f^2.
small = [c for c in rows if c[0] <= 2]
dec = collections.Counter(); wrong = []
for c in [x for x in box if x[0] == 3]:
    r = B.evaluate(spec(tuple(order), order, box, small), list(c))
    dec[(law(c), r["decision"], r["binary"])] += 1
    if r["binary"] is True and not law(c):
        wrong.append(c)
out["f2_from_p2_d2"] = {"decisions": {str(k): v for k, v in sorted(dec.items(), key=str)}, "wrong": wrong}
print(json.dumps(out, indent=1, default=str))
