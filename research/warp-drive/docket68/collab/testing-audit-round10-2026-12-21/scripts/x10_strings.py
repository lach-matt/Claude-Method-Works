"""Round 10, cross-cutting: numbers stated as strings. A string coordinate is encoded by its rank, and the
15-digit refusal tells the user to give a value "as an integer or a string". Each law is stated twice, once
numerically and once with the same values as strings, and the gate's trues are counted against the law."""
import itertools, json
from fractions import Fraction
from common10 import B, gate_true
def count(order, rows, law, as_string):
    conv = (lambda v: str(v)) if as_string else (lambda v: v)
    o = {k: [conv(v) for v in vs] for k, vs in order.items()}
    r = [tuple(conv(v) for v in row) for row in rows]
    cand, passed, failed = gate_true(tuple(o), o, r)
    return {"unanimous": len(cand), "gate_true": len(passed), "gate_true_violating": sum(not law(c) for c in passed)}
num = lambda v: Fraction(v) if isinstance(v, str) else Fraction(str(v)) if isinstance(v, float) else Fraction(v)
out = {}
# Hardy-Weinberg in steps of 0.1 (round 8).
ps = [Fraction(k, 10) for k in range(11)]
tr = sorted({(p * p, 2 * p * (1 - p), (1 - p) ** 2) for p in ps})
order = {n: [float(v) for v in sorted({t[i] for t in tr})] for i, n in enumerate(("AA", "Aa", "aa"))}
rows = [tuple(float(x) for x in t) for t in tr]
hw = lambda c: sum(map(num, c)) == 1 and num(c[1]) ** 2 == 4 * num(c[0]) * num(c[2])
out["hardy_weinberg"] = {"numbers": count(order, rows, hw, False), "strings": count(order, rows, hw, True)}
# Round 2's two shells in decimals, a^2 + b^2 = 0.25 or 1.69 (round 5).
V = [round(k * 0.1, 1) for k in range(-13, 14)]
shell = lambda c: num(c[0]) ** 2 + num(c[1]) ** 2 in (Fraction(1, 4), Fraction(169, 100))
rows = [c for c in itertools.product(V, V) if shell(c)]
out["two_shells"] = {"numbers": count({"a": V, "b": V}, rows, shell, False),
                     "strings": count({"a": V, "b": V}, rows, shell, True)}
# Lande g as the reduced fraction it is: no numeric form is accepted, so strings are the only spelling.
terms = [(a, b, c) for a in range(0, 7, 2) for b in range(0, 4) for c in range(1, 10)
         if abs(a - b) <= c <= a + b and (a + b + c) % 2 == 0]
G = lambda a, b, c: 3 * c * (c + 2) + b * (b + 2) - a * (a + 2)
g = {t: 1 + Fraction(G(*t) - 2 * t[2] * (t[2] + 2), 2 * t[2] * (t[2] + 2)) for t in terms}
rows = [(a, b, c, str(g[(a, b, c)])) for a, b, c in terms]
lande = lambda c: c[:3] in g and Fraction(c[3]) == g[c[:3]]
for name, key in (("lande_strings_text_order", str), ("lande_strings_numeric_order", Fraction)):
    o = {"a": [0, 2, 4, 6], "b": [0, 1, 2, 3], "c": list(range(1, 10)),
         "g": sorted({str(v) for v in g.values()}, key=key)}
    cand, passed, failed = gate_true(tuple(o), o, rows)
    out[name] = {"unanimous": len(cand), "gate_true": len(passed),
                 "gate_true_violating": sorted(c for c in passed if not lande(c))}
print(json.dumps(out, indent=1, default=str))
