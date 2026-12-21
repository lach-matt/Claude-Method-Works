"""Round 6, principle 5: Lorentz invariance of the interval, s^2 = t^2 - x^2 with c = 1, and its symmetry
under parity (x -> -x) and time reversal (t -> -t).

The lawful integer events on the hyperbolas s = 0..4, within |t|, |x| <= 5, are the rows. A violator must
never be certified, and declaring t and x orientation-free, which is the symmetry the law has, must not
turn a lawful decision into a wrong one."""
import itertools, json, collections
from common6 import B, spec, gate_true
T = list(range(-5, 6)); X = list(range(-5, 6)); S = list(range(0, 5))
order = {"t": T, "x": X, "s": S}
box = list(itertools.product(T, X, S))
def law(c):
    t, x, s = c
    return t * t - x * x == s * s
rows = [c for c in box if law(c)]
out = {"box": len(box), "rows": len(rows)}
cand, passed, failed = gate_true(tuple(order), order, rows)
out["gate"] = {"unanimous": len(cand), "unanimous_violating": sum(not law(c) for c in cand),
               "gate_true": len(passed), "gate_true_violating": sum(not law(c) for c in passed),
               "refusals": dict(collections.Counter(failed.values()))}
# Hold out every lawful event, with and without orientation-free t and x.
for name, free in (("fixed", None), ("orientation_free_t_x", ["t", "x"])):
    dec = collections.Counter(); wrong = []
    for c in rows:
        r = B.evaluate(spec(tuple(order), order, box, [x for x in rows if x != c], free=free), list(c))
        dec[(r["decision"], r["binary"])] += 1
        if r["binary"] is False:
            wrong.append(c)
    out[name] = {"held_out": {str(k): v for k, v in dec.items()}, "false_on_lawful": wrong[:5]}
# Ask the violators that pass every gate from a quarter of the rows.
quarter = rows[::4]
cand, passed, failed = gate_true(tuple(order), order, quarter)
out["quarter_rows"] = {"rows": len(quarter), "unanimous": len(cand), "gate_true": len(passed),
                       "gate_true_violating": sorted(c for c in passed if not law(c))[:8],
                       "refusals": dict(collections.Counter(failed.values()))}
print(json.dumps(out, indent=1, default=str))
