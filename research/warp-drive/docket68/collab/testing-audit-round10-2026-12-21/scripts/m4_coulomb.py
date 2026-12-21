"""Round 10, principle 4: Coulomb's law, F r^2 = k q1 q2, in units with k = 1. Charges are signed integers,
r^2 is 1, 2 or 4, and F = q1 q2 / r^2 is a decimal (0.25, 0.5, ...). Like charges repel (F > 0) and unlike
attract (F < 0). The law is quadratic in four coordinates. Charge conjugation (q1, q2) -> (-q1, -q2) leaves F
unchanged; reversing one charge alone flips F."""
import itertools, json
from decimal import Decimal
from common10 import B, spec, gate_true, census
Q = [-2, -1, 1, 2]
R2 = [1, 2, 4]
F = lambda q1, q2, r2: float(Decimal(q1 * q2) / Decimal(r2))
lawful = [(q1, q2, r2, F(q1, q2, r2)) for q1 in Q for q2 in Q for r2 in R2]
order = {"q1": Q, "q2": Q, "r2": R2, "F": sorted({c[3] for c in lawful})}
box = list(itertools.product(*order.values()))
law = lambda c: Decimal(str(c[3])) * c[2] == c[0] * c[1]
out = {"lawful": len(lawful), "box": len(box), "F_values": order["F"]}
held = lawful[5::6]
known = [c for c in lawful if c not in held]
cand, passed, failed = gate_true(tuple(order), order, known)
out["gate"] = {"unanimous": len(cand), "gate_true": len(passed),
               "gate_true_violating": sorted(c for c in passed if not law(c)),
               "wrong_sign": sorted(c for c in passed if (c[3] > 0) != (c[0] * c[1] > 0)),
               "held_out_recalled": sum(h in passed for h in held), "held_out": len(held),
               "refusals": {k: list(failed.values()).count(k) for k in set(failed.values())}}
near = sorted(set(lawful) | {(q1, q2, r2, f) for q1, q2, r2, _ in lawful for f in order["F"] if abs(f) <= 1})
out["held_out_census"] = census(tuple(order), order, known, held, population=near)
# Charge conjugation declared as orientation freedom: each charge may be reversed alone, which flips F,
# so the declaration is stronger than the symmetry, and a binary needs every reversal to agree.
r = B.evaluate(dict(spec(tuple(order), order, near, known), orientation_free=["q1", "q2"]), list(held[0]))
out["orientation_free_q1_q2"] = [held[0], r["decision"], r["binary"], str(r.get("reason"))[:160]]
print(json.dumps(out, indent=1, default=str))
