"""Round 2, principle 1: the Pythagorean theorem, a^2 + b^2 = c^2, a nonlinear three-coordinate law."""
import itertools, json, collections, math
from common2 import B, spec, gate_true
triples = sorted({(k * a, k * b, k * c) for a, b, c in [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25),
                  (20, 21, 29), (9, 40, 41), (12, 35, 37), (11, 60, 61)] for k in (1, 2, 3)
                  if k * c <= 75})
law = lambda t: t[0] ** 2 + t[1] ** 2 == t[2] ** 2
out = {"rows": len(triples)}
for label, transform, names in (("raw", lambda t: t, ("a", "b", "c")),
                                ("squares", lambda t: tuple(x * x for x in t), ("a2", "b2", "c2"))):
    rows = [transform(t) for t in triples]
    order = {n: sorted({r[i] for r in rows}) for i, n in enumerate(names)}
    cand, passed, failed = gate_true(names, order, rows)
    # Ground truth in the original variables.
    inv = {transform(t): t for t in itertools.product(*[sorted({x[i] for x in triples}) for i in range(3)])}
    lawful = lambda c: law(inv[c]) if c in inv else None
    out[label] = {"box": math.prod(len(v) for v in order.values()), "unanimous": len(cand),
                  "unanimous_violating": sum(lawful(c) is False for c in cand),
                  "gate_true": len(passed), "gate_true_violating": sum(lawful(c) is False for c in passed),
                  "gate_true_lawful": sum(lawful(c) is True for c in passed),
                  "gate_refusals_by_check": dict(collections.Counter(failed.values())),
                  "examples_true_violating": sorted(inv[c] for c in passed if lawful(c) is False)[:6]}
# Confirm one surviving violation through the full evaluator.
rows = triples
order = {n: sorted({r[i] for r in rows}) for i, n in enumerate("abc")}
cand, passed, _ = gate_true("abc", order, rows)
bad = sorted(c for c in passed if not law(c))
if bad:
    pop = sorted(set(rows) | set(bad))
    r = B.evaluate(spec("abc", order, pop, rows), list(bad[0]))
    out["evaluate_first_violation"] = (bad[0], r["decision"], r["binary"], r.get("basis"))
print(json.dumps(out, indent=1, default=str))
