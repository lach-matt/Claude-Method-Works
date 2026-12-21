"""Round 10, principle 1: the Lande g-factor, g = 1 + [J(J+1) + S(S+1) - L(L+1)] / [2J(J+1)].
The law has rational values (4/3, 2/3, ...). Part A states it in integers: a = 2L, b = 2S, c = 2J and
G = 2c(c+2) g = 3c(c+2) + b(b+2) - a(a+2), a quadratic law. Part B asks how g itself can be stated."""
import itertools, json, sys
from fractions import Fraction
from common10 import B, spec, gate_true, census
terms = [(a, b, c) for a in range(0, 7, 2) for b in range(0, 4) for c in range(1, 10)
         if abs(a - b) <= c <= a + b and (a + b + c) % 2 == 0]
law = lambda a, b, c: 3 * c * (c + 2) + b * (b + 2) - a * (a + 2)
rows = [(a, b, c, law(a, b, c)) for a, b, c in terms]
order = {"a": [0, 2, 4, 6], "b": [0, 1, 2, 3], "c": list(range(1, 10)), "G": sorted({r[3] for r in rows})}
out = {"terms": len(rows), "G_values": len(order["G"])}
cand, passed, failed = gate_true(tuple(order), order, rows)
viol = [c for c in passed if c[3] != law(*c[:3]) or c[:3] not in set(terms)]
out["A_integer_encoding"] = {"unanimous": len(cand), "gate_true": len(passed), "gate_true_violating": len(viol),
                             "violating_examples": sorted(viol)[:6],
                             "refusals": {k: list(failed.values()).count(k) for k in set(failed.values())}}
# The whole box (3,456 cells) stops at the closure budget; the population is the terms with every other G.
near = sorted(set(rows) | {(a, b, c, G) for a, b, c in terms for G in order["G"]})
out["A_box_census"] = B.evaluate(spec(tuple(order), order, list(itertools.product(*order.values())), rows[1:]),
                                 list(rows[0]))["decision"]
out["A_population"] = len(near)
out["A_held_out"] = census(tuple(order), order, rows, rows[::3], population=near)
# Part B: g itself. As a float, as a string, as a Fraction through the library.
g = {t: 1 + Fraction(law(*t) - 2 * t[2] * (t[2] + 2), 2 * t[2] * (t[2] + 2)) for t in terms}
def try_spec(values):
    o = {"a": [0, 2, 4, 6], "b": [0, 1, 2, 3], "c": list(range(1, 10)), "g": sorted(set(values.values()), key=str)}
    r = [(a, b, c, values[(a, b, c)]) for a, b, c in terms]
    try:
        p = B.validate_binding(spec(tuple(o), o, r, r))
        return p, o, r
    except (ValueError, TypeError) as exc:
        return str(exc), o, r
p, _, _ = try_spec({t: float(v) for t, v in g.items()})
out["B_g_as_float"] = p if isinstance(p, str) else "accepted"
p, _, _ = try_spec({t: v for t, v in g.items()})
out["B_g_as_Fraction"] = p if isinstance(p, str) else "accepted"
strings = {t: (str(v.numerator) if v.denominator == 1 else f"{v.numerator}/{v.denominator}") for t, v in g.items()}
p, o, r = try_spec(strings)
out["B_g_as_string"] = p if isinstance(p, str) else "accepted"
if not isinstance(p, str):
    enc = B._encoding(p) if hasattr(B, "_encoding") else None
    out["B_g_string_kind"] = enc[1]["g"] if enc else None
    cand, passed, failed = gate_true(tuple(o), o, r)
    val = {s: Fraction(s) for s in set(strings.values())}
    bad = [c for c in passed if c[:3] not in set(terms) or val[c[3]] != g[c[:3]]]
    out["B_string_encoding"] = {"unanimous": len(cand), "gate_true": len(passed), "gate_true_violating": len(bad),
                                "violating_examples": sorted(bad)[:6]}
print(json.dumps(out, indent=1, default=str))
