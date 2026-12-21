"""Round 5, principle 3: the Born rule's normalization and a decimal Pythagorean law, with coordinate values
given as decimals. JSON has one number type; 0.1 + 0.2 is not 0.3 in binary floating point."""
import itertools, json, collections
from fractions import Fraction
from common5 import B, spec, gate_true
out = {}
# (a) Born rule: p1 + p2 + p3 = 1 over probabilities in steps of 0.1.
P = [round(0.1 * i, 1) for i in range(11)]
order = {"p1": P, "p2": P, "p3": P}
lawful = [c for c in itertools.product(P, P, P) if abs(sum(c) - 1) < 1e-9]
def born(c):
    return sum(Fraction(str(x)) for x in c) == 1
out["born"] = {"rows": len(lawful), "rows_summing_to_one_in_binary": sum(sum(map(Fraction, c)) == 1 for c in lawful)}
cand, passed, failed = gate_true(tuple(order), order, lawful)
out["born"].update({"unanimous": len(cand), "gate_true": len(passed),
                    "gate_true_violating": sum(not born(c) for c in passed),
                    "refusals": dict(collections.Counter(failed.values()))})
parsed = B.validate_binding(spec(tuple(order), order, list(itertools.product(P, P, P)), lawful))
ok, rep = B.invariants(parsed, lawful, (0.3, 0.3, 0.3))
out["born"]["affine_for_0.3_0.3_0.3"] = rep["affine"]
# The same law in integers (tenths): the affine gate prints p1 + p2 + p3 = 10.
I = list(range(11))
iorder = {"p1": I, "p2": I, "p3": I}
ilawful = [c for c in itertools.product(I, I, I) if sum(c) == 10]
iparsed = B.validate_binding(spec(tuple(iorder), iorder, list(itertools.product(I, I, I)), ilawful))
ok, rep = B.invariants(iparsed, ilawful, (3, 3, 3))
out["born_in_tenths"] = {"gate_holds_for_3_3_3": ok, "affine": rep["affine"]}
# (b) Round 2's two Pythagorean shells, a^2 + b^2 = 0.25 and 1.69, in decimals and in tenths.
for name, scale in (("shells_decimal", 0.1), ("shells_tenths", 1)):
    V = [round(scale * k, 1) if scale != 1 else k for k in range(-13, 14)]
    def on_shell(c, scale=scale):
        a, b = (Fraction(str(x)) for x in c)
        r = (a * a + b * b) / Fraction(str(scale)) ** 2 if scale != 1 else a * a + b * b
        return r in (25, 169)
    order2 = {"a": V, "b": V}
    rows = [c for c in itertools.product(V, V) if on_shell(c)]
    cand, passed, failed = gate_true(tuple(order2), order2, rows)
    out[name] = {"rows": len(rows), "unanimous": len(cand), "unanimous_violating": sum(not on_shell(c) for c in cand),
                 "gate_true": len(passed), "gate_true_violating": sum(not on_shell(c) for c in passed),
                 "violating_examples": sorted(c for c in passed if not on_shell(c))[:6],
                 "refusals": dict(collections.Counter(failed.values()))}
# (c) The same shells with the values as strings: ranks, equally spaced, so an affine image of the values.
S = [f"{k / 10:.1f}" for k in range(-13, 14)]
order3 = {"a": S, "b": S}
def on_shell_s(c):
    a, b = (Fraction(x) for x in c)
    return a * a + b * b in (Fraction(1, 4), Fraction(169, 100))
rows = [c for c in itertools.product(S, S) if on_shell_s(c)]
cand, passed, failed = gate_true(tuple(order3), order3, rows)
out["shells_strings"] = {"rows": len(rows), "unanimous": len(cand), "gate_true": len(passed),
                         "gate_true_violating": sum(not on_shell_s(c) for c in passed),
                         "refusals": dict(collections.Counter(failed.values()))}
print(json.dumps(out, indent=1, default=str))
