"""Round 2, principle 2: Kepler's third law T^2 = a^3 (AU, years), on the eight planets."""
import itertools, json, collections, math
from common2 import B, spec, gate_true
PLANETS = {"Mercury": (0.387, 0.241), "Venus": (0.723, 0.615), "Earth": (1.0, 1.0), "Mars": (1.524, 1.881),
           "Jupiter": (5.203, 11.862), "Saturn": (9.537, 29.457), "Uranus": (19.191, 84.011),
           "Neptune": (30.069, 164.79)}
rows = sorted(PLANETS.values())
law = lambda a, t: abs(t * t / a ** 3 - 1) < 0.02
assert all(law(a, t) for a, t in rows)
order = {"a": sorted({r[0] for r in rows}), "T": sorted({r[1] for r in rows})}
out = {"planets": len(rows), "box": len(order["a"]) * len(order["T"])}
cand, passed, failed = gate_true(("a", "T"), order, rows, {"statistics_order": 1})
out["unanimous"] = sorted(cand)
out["gate_true"] = sorted(passed)
out["gate_true_violating"] = [c for c in sorted(passed) if not law(*c)]
out["gate_refusals"] = {str(k): v for k, v in failed.items()}
# Log coordinates make the law linear: 2 log T = 3 log a. Values are rounded decimals of the logs.
lrows = [(round(math.log10(a), 4), round(math.log10(t), 4)) for a, t in rows]
lorder = {"la": sorted({r[0] for r in lrows}), "lT": sorted({r[1] for r in lrows})}
lc, lp, lf = gate_true(("la", "lT"), lorder, lrows, {"statistics_order": 1})
out["log_unanimous"] = len(lc); out["log_gate_true"] = sorted(lp); out["log_refusals"] = {str(k): v for k, v in lf.items()}
# Exactness of float values in the gate: 0.1 + 0.2 style values.
out["float_encoding"] = str(B._encoding(B.validate_binding(spec(("a", "T"), order, rows, rows,
                                                                 {"statistics_order": 1})))[0][0][0.387])
print(json.dumps(out, indent=1, default=str))
