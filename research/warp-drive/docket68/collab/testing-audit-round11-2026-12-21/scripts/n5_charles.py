"""Round 11, principle 5: Charles's law, V = k T at fixed pressure, with T in kelvin as decimals (273.15 K and its
doublings) and k in L/K. The law is quadratic in (k, T, V). Then two comparisons through the quantity path: a
volume in L against one in m^3, and 300 K against 26.85 degC, which the SI keeps as different kinds."""
import itertools, json
from decimal import Decimal
from fractions import Fraction
from common11 import B, spec, gate_true, census
sys_root = __import__("sys").argv[1]
T = [Decimal("273.15"), Decimal("546.3"), Decimal("1092.6")]
K = [Decimal("1"), Decimal("2"), Decimal("4")]
f = lambda d: float(str(d))
lawful = [(f(k), f(t), f(k * t)) for k in K for t in T]
order = {"k": [f(k) for k in K], "T": [f(t) for t in T], "V": sorted({r[2] for r in lawful})}
law = lambda c: Fraction(str(c[2])) == Fraction(str(c[0])) * Fraction(str(c[1]))
held = [lawful[4]]
rows = [r for r in lawful if r not in held]
cand, passed, failed = gate_true(tuple(order), order, rows, {"statistics_order": 2})
out = {"lawful": len(lawful), "rows": len(rows), "box": len(list(itertools.product(*order.values()))),
       "decimal_round_trip": all(B._decimal(v) == Fraction(str(v)) for r in lawful for v in r),
       "unanimous": len(cand), "gate_true": len(passed), "gate_true_violating": sorted(c for c in passed if not law(c)),
       "held_out_recalled": sum(h in passed for h in held),
       "refusals": {k: list(failed.values()).count(k) for k in set(failed.values())}}
from computational import quantity_preflight as N
C = {k: v[0] for k, v in N.PROFILES.items()}
lit = lambda v, u: {"kind": "literal", "value": v, "unit": u, "conventions": dict(C)}
def ask(a, b):
    try:
        r = N.compare({"value": a, "threshold": b}, {"works": [], "versions": [], "claims": [], "locations": [],
                                                       "notices": []})
        return [r["decision"], r["relation"], r["conflicts"]]
    except ValueError as exc:
        return ["input_refused", str(exc)]
out["volume_L_vs_m3"] = ask(lit("1", "L"), lit("0.001", "m^3"))
out["300 K vs 26.85 degC"] = ask(lit("300", "K"), lit("26.85", "degC"))
out["300 K vs 300 K"] = ask(lit("300", "K"), lit("300", "K"))
print(json.dumps(out, indent=1, default=str))
