"""Round 11, principle 1: Euclid's formula. Every primitive or non-primitive triple a = m^2 - n^2, b = 2mn,
c = m^2 + n^2 with m > n >= 1 satisfies a^2 + b^2 = c^2. In five coordinates (m, n, a, b, c) the three laws are
quadratic. With 10 rows the gate's automatic degree is the largest whose monomials the rows fix, so it is asked
again at degree 2, the law's own."""
import itertools, json
from common11 import B, spec, unanimous
# m and n over 1..4 in both orders, so (m, n) and (n, m) share b and c and values recur across rows.
pairs = [(m, n) for m in range(1, 5) for n in range(1, 5)]
lawful = [(m, n, m * m - n * n, 2 * m * n, m * m + n * n) for m, n in pairs]
held = lawful[1::5]
rows = [r for r in lawful if r not in held]
order = {k: sorted({r[i] for r in lawful}) for i, k in enumerate("mnabc")}
law = lambda c: (c[2] == c[0] ** 2 - c[1] ** 2 and c[3] == 2 * c[0] * c[1] and c[4] == c[0] ** 2 + c[1] ** 2)
pythagorean = lambda c: c[2] ** 2 + c[3] ** 2 == c[4] ** 2
out = {"rows": len(rows), "held_out": len(held), "box": len(list(itertools.product(*order.values())))}
cand, parsed = unanimous(tuple(order), order, rows, {"statistics_order": 2})
out["unanimous"] = len(cand)
for degree in (None, 1, 2):
    p = dict(parsed, invariant_degree=degree)
    passed = [c for c in sorted(cand) if B.invariants(p, rows, c)[0]]
    rep = B.invariants(p, rows, sorted(cand)[0])[1] if cand else {}
    poly = rep.get("polynomial")
    out[f"degree_{degree or 'automatic'}"] = {
        "degree_used": poly.get("degree") if isinstance(poly, dict) else poly,
        "gate_true": len(passed), "breaks_euclid": sum(not law(c) for c in passed),
        "breaks_pythagoras": sum(not pythagorean(c) for c in passed),
        "held_out_recalled": sum(h in passed for h in held), "examples": [c for c in passed if not law(c)][:4]}
# No cell is demanded, so the gate is never reached through the binding. It is asked directly of every cell in
# the box, at the automatic degree and at degree 2: which cells off the law would it let through?
box = list(itertools.product(*order.values()))
for degree in (None, 2):
    p = dict(parsed, invariant_degree=degree)
    passing = [c for c in box if tuple(c) not in set(rows) and B.invariants(p, rows, c)[0]]
    rep = B.invariants(p, rows, box[0])[1]
    out[f"gate_alone_degree_{degree or 'automatic'}"] = {
        "degree_used": (rep.get("polynomial") or {}).get("degree") if isinstance(rep.get("polynomial"), dict)
        else rep.get("polynomial"),
        "passing": len(passing), "passing_off_law": sum(not law(c) for c in passing),
        "passing_off_pythagoras": sum(not pythagorean(c) for c in passing),
        "held_out_passing": sum(h in passing for h in held), "examples_off_law": [c for c in passing if not law(c)][:4]}
print(json.dumps(out, indent=1, default=str))
