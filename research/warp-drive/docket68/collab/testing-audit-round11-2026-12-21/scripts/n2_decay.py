"""Round 11, principle 2: radioactive decay, N = N0 2^(-t/T), here with half-life T = 1. The law N 2^t = N0 is
exponential in t, so it is outside the polynomial class the gate checks. Every true is counted against the law,
and the trace is read for what it says about laws outside the class."""
import itertools, json
from common11 import B, spec, gate_true, census
lawful = [(n0, t, n0 // 2 ** t) for n0 in (64, 128, 256) for t in range(7)]
order = {"N0": [64, 128, 256], "t": list(range(7)), "N": sorted({r[2] for r in lawful})}
law = lambda c: c[2] * 2 ** c[1] == c[0]
held = lawful[2::4]
rows = [r for r in lawful if r not in held]
cand, passed, failed = gate_true(tuple(order), order, rows, {"statistics_order": 2})
out = {"lawful": len(lawful), "rows": len(rows), "box": len(list(itertools.product(*order.values()))),
       "unanimous": len(cand), "gate_true": len(passed), "gate_true_violating": sorted(c for c in passed if not law(c)),
       "held_out_recalled": sum(h in passed for h in held), "held_out": len(held),
       "refusals": {k: list(failed.values()).count(k) for k in set(failed.values())}}
box = list(itertools.product(*order.values()))
out["held_out_census"] = census(tuple(order), order, rows, held, {"statistics_order": 2})
example = sorted(passed)[0] if passed else held[0]
r = B.evaluate(spec(tuple(order), order, box, rows, {"statistics_order": 2}), list(example))
out["example"] = [example, law(example), r["decision"], r["binary"], r.get("binary_meaning")]
# The remedy the meaning points to: state the law in coordinates where it is polynomial. In (log2 N0, t, log2 N)
# decay is affine, log2 N = log2 N0 - t, so the gate can hold a candidate to it.
lg = lambda n: n.bit_length() - 1
lrows = [(lg(a), t, lg(n)) for a, t, n in rows]
lheld = [(lg(a), t, lg(n)) for a, t, n in held]
lorder = {"lN0": [6, 7, 8], "t": list(range(7)), "lN": sorted({lg(r[2]) for r in lawful})}
cand, passed, failed = gate_true(tuple(lorder), lorder, lrows, {"statistics_order": 2})
llaw = lambda c: c[2] == c[0] - c[1]
out["log_coordinates"] = {"unanimous": len(cand), "gate_true": len(passed),
                          "gate_true_violating": sorted(c for c in passed if not llaw(c)),
                          "held_out_recalled": sum(h in passed for h in lheld), "held_out": len(lheld),
                          "refusals": {k: list(failed.values()).count(k) for k in set(failed.values())}}
print(json.dumps(out, indent=1, default=str))
