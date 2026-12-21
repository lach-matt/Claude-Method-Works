"""Round 3, principle 2: Pick's theorem A = I + B/2 - 1, on lattice polygons."""
import itertools, json, collections
from fractions import Fraction
from common3 import B, spec, gate_true
def shoelace(p):
    return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / 2
def boundary(p):
    from math import gcd
    return sum(gcd(abs(p[(i + 1) % len(p)][0] - p[i][0]), abs(p[(i + 1) % len(p)][1] - p[i][1])) for i in range(len(p)))
polys = [[(0, 0), (a, 0), (0, b)] for a in range(1, 6) for b in range(1, 6)]
polys += [[(0, 0), (a, 0), (a, b), (0, b)] for a in range(1, 5) for b in range(1, 5)]
polys += [[(0, 0), (a, 0), (c, b)] for a in range(1, 5) for b in range(1, 4) for c in range(0, 4)]
rows = set()
for p in polys:
    A = Fraction(shoelace(p)).limit_denominator(2); Bd = boundary(p); I = A - Fraction(Bd, 2) + 1
    rows.add((float(A), int(I), Bd))
rows = sorted(rows)
pick = lambda c: Fraction(c[0]) == c[1] + Fraction(c[2], 2) - 1
assert all(pick(r) for r in rows)
order = {"A": sorted({r[0] for r in rows}), "I": sorted({r[1] for r in rows}), "B": sorted({r[2] for r in rows})}
cand, passed, failed = gate_true(("A", "I", "B"), order, rows)
out = {"polygons": len(polys), "distinct_rows": len(rows),
       "box": len(order["A"]) * len(order["I"]) * len(order["B"]),
       "unanimous": len(cand), "unanimous_violating": sum(not pick(c) for c in cand),
       "gate_true": len(passed), "gate_true_violating": sum(not pick(c) for c in passed),
       "gate_true_lawful": sum(pick(c) for c in passed),
       "refusals": dict(collections.Counter(failed.values()))}
any_rel = next((B.invariants(B.validate_binding(spec(("A", "I", "B"), order, rows, rows)), rows, c)[1]
                for c in cand if not pick(c)), None)
out["relation_printed"] = any_rel and (any_rel["affine"] if isinstance(any_rel["affine"], dict) and not any_rel["affine"]["holds"] else any_rel)
print(json.dumps(out, indent=1, default=str))
