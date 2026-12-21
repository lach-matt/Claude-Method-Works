"""Round 10, principle 2: Compton scattering, lam' = lam + lam_C (1 - cos theta), with the CODATA 2018 Compton
wavelength lam_C = 2.42631023867e-12 m. Wavelengths of order 1e-11 m are given as decimals. The law is affine in
(lam, cos, lam'), so the gate should hold every true to the plane, at a scale of 1e-12."""
import itertools, json, sys
from decimal import Decimal
from fractions import Fraction
from common10 import B, spec, gate_true, census
LC = Decimal("2.42631023867e-12")
# Incident wavelengths from Mo K-alpha (71 pm) in steps of lam_C / 2, so shifted wavelengths recur across rows.
lams = [Decimal("7.1e-11") + k * LC / 2 for k in range(5)]
coss = [Decimal("1"), Decimal("0.5"), Decimal("0"), Decimal("-0.5"), Decimal("-1")]
f = lambda d: float(str(d))
lawful = {(l, c): l + LC * (1 - c) for l in lams for c in coss}
rows = [(f(l), f(c), f(v)) for (l, c), v in lawful.items()]
out = {"rows": len(rows)}
# Every float must give back its decimal exactly.
out["decimal_round_trip"] = all(B._decimal(f(v)) == Fraction(str(v)) for v in lawful.values())
order = {"lam": sorted({r[0] for r in rows}), "cos": sorted({r[1] for r in rows}), "lam2": sorted({r[2] for r in rows})}
law = lambda r: Fraction(str(r[2])) == Fraction(str(r[0])) + Fraction(str(LC)) * (1 - Fraction(str(r[1])))
held = [r for r in rows if r[0] not in (min(order["lam"]), max(order["lam"]))][::3]
known = [r for r in rows if r not in held]
cand, passed, failed = gate_true(tuple(order), order, known, {"statistics_order": 2})
out["gate"] = {"box": len(list(itertools.product(*order.values()))), "unanimous": len(cand), "gate_true": len(passed),
               "gate_true_violating": sum(not law(c) for c in passed),
               "held_out_recalled": sum(tuple(h) in passed for h in held), "held_out": len(held),
               "refusals": {k: list(failed.values()).count(k) for k in set(failed.values())}}
out["held_out_census"] = census(tuple(order), order, known, held, {"statistics_order": 2})
# A shift one part in 1e11 off the law: is it refused?
off = (rows[0][0], rows[0][1], f(Decimal(str(rows[0][2])) + Decimal("1e-22")))
o2 = dict(order, lam2=sorted(order["lam2"] + [off[2]]))
r = B.evaluate(spec(tuple(o2), o2, list(itertools.product(*o2.values())), known), list(off))
out["off_by_1e-22"] = [r["decision"], r["binary"], str(r.get("reason"))[:160]]
r = B.evaluate(spec(tuple(order), order, list(itertools.product(*order.values())), known), list(held[0]))
affine = (r.get("invariants") or {}).get("affine", {})
out["held_example"] = [held[0], r["decision"], r["binary"], affine.get("statement")]
print(json.dumps(out, indent=1, default=str))
