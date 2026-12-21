"""Round 5, principle 4: Fermat's little theorem, a^p = a (mod p) with p = 5, against the congruence gate.
Quadratic residues, a^2 mod 5, are the control: a periodic law that is not a congruence of a linear form."""
import itertools, json, collections
from common5 import B, spec, gate_true
A = list(range(0, 15)); Rv = list(range(0, 5))
order = {"a": A, "r": Rv}
box = list(itertools.product(A, Rv))
out = {"box": len(box)}
for name, f in (("fermat_a^5_mod_5", lambda a: pow(a, 5, 5)), ("residue_a^2_mod_5", lambda a: pow(a, 2, 5))):
    rows = [(a, f(a)) for a in A]
    law = lambda c, f=f: c[1] == f(c[0])
    cand, passed, failed = gate_true(tuple(order), order, rows)
    held = collections.Counter()
    for c in rows:
        r = B.evaluate(spec(tuple(order), order, box, [x for x in rows if x != c]), list(c))
        held[(r["decision"], r["binary"])] += 1
    s = spec(tuple(order), order, box, rows)
    out[name] = {"rows": len(rows), "unanimous": len(cand), "unanimous_violating": sum(not law(c) for c in cand),
                 "gate_true": len(passed), "gate_true_violating": sum(not law(c) for c in passed),
                 "violating_examples": sorted(c for c in passed if not law(c))[:6],
                 "refusals": dict(collections.Counter(failed.values())),
                 "held_out": {str(k): v for k, v in held.items()},
                 "lattice_for_(2,1)": B.invariants(B.validate_binding(s), rows, (2, 1))[1].get("lattice")}
print(json.dumps(out, indent=1, default=str))
