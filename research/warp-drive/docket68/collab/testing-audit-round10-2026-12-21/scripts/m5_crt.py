"""Round 10, principle 5: the Chinese remainder theorem. For coprime 3 and 5, the conditions x = y (mod 3) and
x = 2y (mod 5) together define one lattice of index 15 in Z^2. In the box 0..29 x 0..29 that lattice has 60
points, and every x and every y occurs twice. A true off the lattice breaks a congruence the gate should find.
Stated first with x as its own residues (x, x mod 3, x mod 5), where x is a key and no held-out x recurs."""
import itertools, json
from common10 import B, spec, gate_true, census
out = {}
X = list(range(30))
keyed = [(x, x % 3, x % 5) for x in X]
order = {"x": X, "r3": [0, 1, 2], "r5": [0, 1, 2, 3, 4]}
cand, passed, failed = gate_true(tuple(order), order, [c for c in keyed if c not in keyed[1::3]])
out["keyed"] = {"unanimous": len(cand), "gate_true": len(passed)}
lawful = [(x, y) for x in X for y in X if (x - y) % 3 == 0 and (x - 2 * y) % 5 == 0]
order = {"x": X, "y": X}
box = list(itertools.product(X, X))
law = lambda c: (c[0] - c[1]) % 3 == 0 and (c[0] - 2 * c[1]) % 5 == 0
out["lattice"] = {"lawful": len(lawful), "box": len(box)}
for name, held in (("every_fourth", lawful[1::4]), ("every_second", lawful[::2]), ("one_in_eight", lawful[3::8])):
    known = [c for c in lawful if c not in held]
    cand, passed, failed = gate_true(tuple(order), order, known, {"statistics_order": 1})
    out[name] = {"rows": len(known), "unanimous": len(cand), "gate_true": len(passed),
                 "gate_true_violating": sorted(c for c in passed if not law(c)),
                 "held_out_recalled": sum(h in passed for h in held), "held_out": len(held),
                 "refusals": {k: list(failed.values()).count(k) for k in set(failed.values())}}
known = [c for c in lawful if c not in lawful[1::4]]
r = B.evaluate(spec(("x", "y"), order, box, known, {"statistics_order": 1}), list(lawful[1]))
out["held_example"] = [lawful[1], r["decision"], r["binary"], (r.get("invariants") or {}).get("lattice")]
off = next(c for c in box if not law(c) and c[0] == lawful[1][0])
r = B.evaluate(spec(("x", "y"), order, box, known, {"statistics_order": 1}), list(off))
out["off_lattice_example"] = [off, r["decision"], r["binary"], (r.get("invariants") or {}).get("lattice")]
print(json.dumps(out, indent=1, default=str))
