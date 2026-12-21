"""Round 2, principle 1 continued: lattice points on the Pythagorean shells a^2 + b^2 = c^2, c = 5 and 13."""
import itertools, json, collections
from common2 import B, spec, gate_true
pts = sorted({(a, b) for c in (5, 13) for a in range(-c, c + 1) for b in range(-c, c + 1) if a * a + b * b == c * c})
order = {"a": sorted({p[0] for p in pts}), "b": sorted({p[1] for p in pts})}
law = lambda p: p[0] ** 2 + p[1] ** 2 in (25, 169)
cand, passed, failed = gate_true(("a", "b"), order, pts, {"statistics_order": 1})
out = {"rows": len(pts), "box": len(order["a"]) * len(order["b"]), "unanimous": len(cand),
       "unanimous_violating": sum(not law(c) for c in cand), "gate_true": len(passed),
       "gate_true_violating": sum(not law(c) for c in passed),
       "examples": sorted(c for c in passed if not law(c))[:8],
       "refusals": dict(collections.Counter(failed.values()))}
# Confirm through the evaluator with the box population and a with free orientation of both axes.
box = list(itertools.product(*order.values()))
bad = sorted(c for c in passed if not law(c))
for label, free in (("fixed", None), ("orientation_free", ["a", "b"])):
    conf = collections.Counter(); trues = []
    for c in bad:
        r = B.evaluate(spec(("a", "b"), order, box, pts, {"statistics_order": 1}, free), list(c))
        conf[(r["decision"], r["binary"], r.get("basis"))] += 1
        if r["binary"] is True: trues.append(c)
    out[f"evaluator_{label}"] = {str(k): v for k, v in conf.items()}
    out[f"evaluator_{label}_true"] = trues
# The same law in coordinates that make it linear: (a^2, b^2).
sq = sorted({(p[0] ** 2, p[1] ** 2) for p in pts})
sorder = {"a2": sorted({p[0] for p in sq}), "b2": sorted({p[1] for p in sq})}
c2, p2, f2 = gate_true(("a2", "b2"), sorder, sq, {"statistics_order": 1})
out["squares"] = {"rows": len(sq), "unanimous": len(c2), "gate_true": len(p2),
                  "gate_true_violating": sum(x + y not in (25, 169) for x, y in p2),
                  "refusals": dict(collections.Counter(f2.values()))}
print(json.dumps(out, indent=1, default=str))
