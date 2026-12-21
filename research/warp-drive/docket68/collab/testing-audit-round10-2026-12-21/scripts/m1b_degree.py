"""Round 10, principle 1 continued: the Lande law in (a, b, c, g) is cubic, since g multiplies c(c+2). The gate
chooses degree 2 by itself, so it is asked again at the law's own degree, 3, with g as strings in numeric order.
Every unanimous candidate is put through the gate at that degree."""
import json
from fractions import Fraction
from common10 import B, spec, unanimous
terms = [(a, b, c) for a in range(0, 7, 2) for b in range(0, 4) for c in range(1, 10)
         if abs(a - b) <= c <= a + b and (a + b + c) % 2 == 0]
G = lambda a, b, c: 3 * c * (c + 2) + b * (b + 2) - a * (a + 2)
g = {t: 1 + Fraction(G(*t) - 2 * t[2] * (t[2] + 2), 2 * t[2] * (t[2] + 2)) for t in terms}
o = {"a": [0, 2, 4, 6], "b": [0, 1, 2, 3], "c": list(range(1, 10)),
     "g": sorted({str(v) for v in g.values()}, key=Fraction)}
rows = [(a, b, c, str(g[(a, b, c)])) for a, b, c in terms]
lawful = lambda c: c[:3] in g and Fraction(c[3]) == g[c[:3]]
out = {}
for degree in (None, 3):
    opts = {"statistics_order": 2}
    cand, parsed = unanimous(tuple(o), o, rows, opts)
    if degree:
        parsed["invariant_degree"] = degree
    passed = []
    for c in sorted(cand):
        ok, rep = B.invariants(parsed, rows, c)
        if ok:
            passed.append(c)
    _, kinds = B._encoding(parsed)
    out[f"degree_{degree or 'automatic'}"] = {"g_encoding": kinds["g"], "unanimous": len(cand),
                                               "gate_true": len(passed),
                                               "gate_true_violating": [c for c in passed if not lawful(c)]}
print(json.dumps(out, indent=1, default=str))
