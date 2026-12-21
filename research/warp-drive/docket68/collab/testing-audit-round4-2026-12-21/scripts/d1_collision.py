"""Round 4, principle 1: an elastic collision conserves momentum and kinetic energy together."""
import itertools, json, collections, time, io, contextlib, tempfile
from pathlib import Path
from common4 import B, spec, gate_true
out = {}
# Equal masses: the two laws allow exactly the identity and the exchange of velocities, a union of two planes.
V = list(range(-2, 3))
def law_eq(c):
    u1, u2, v1, v2 = c
    return u1 + u2 == v1 + v2 and u1 * u1 + u2 * u2 == v1 * v1 + v2 * v2
order = {"u1": V, "u2": V, "v1": V, "v2": V}
box = list(itertools.product(*order.values()))
lawful = [c for c in box if law_eq(c)]
cand, passed, failed = gate_true(tuple(order), order, lawful)
out["equal_masses"] = {"box": len(box), "lawful": len(lawful), "unanimous": len(cand),
                       "unanimous_violating": sum(not law_eq(c) for c in cand),
                       "unanimous_momentum_only": sum(c[0] + c[1] == c[2] + c[3] for c in cand),
                       "gate_true": len(passed), "gate_true_violating": sum(not law_eq(c) for c in passed),
                       "refusals": dict(collections.Counter(failed.values()))}
dec = collections.Counter()
for c in lawful:
    r = B.evaluate(spec(tuple(order), order, box, [x for x in lawful if x != c]), list(c))
    dec[(r["decision"], r["binary"])] += 1
out["equal_masses"]["held_out_lawful"] = {str(k): v for k, v in dec.items()}
r = B.evaluate(spec(tuple(order), order, box, lawful), [1, -1, 0, 0])
out["equal_masses"]["perfectly_inelastic_1_-1_0_0"] = [r["decision"], r["binary"], r["invariant_degree"]]
# Masses as coordinates: momentum has degree 2 and kinetic energy degree 3.
def law(c):
    m1, m2, u1, u2, v1, v2 = c
    return m1 * u1 + m2 * u2 == m1 * v1 + m2 * v2 and m1 * u1 ** 2 + m2 * u2 ** 2 == m1 * v1 ** 2 + m2 * v2 ** 2
def momentum(c):
    m1, m2, u1, u2, v1, v2 = c
    return m1 * u1 + m2 * u2 == m1 * v1 + m2 * v2
for name, vel in (("masses_v_-1_to_1", list(range(-1, 2))), ("masses_v_-2_to_2", V)):
    order6 = {"m1": [1, 2, 3], "m2": [1, 2, 3], "u1": vel, "u2": vel, "v1": vel, "v2": vel}
    box6 = list(itertools.product(*order6.values()))
    lawful6 = [c for c in box6 if law(c)]
    row = out[name] = {"box": len(box6), "lawful": len(lawful6)}
    t = time.time()
    try:
        cand, passed, failed = gate_true(tuple(order6), order6, lawful6)
        row.update({"unanimous": len(cand), "unanimous_violating": sum(not law(c) for c in cand),
                    "unanimous_momentum_only": sum(momentum(c) and not law(c) for c in cand),
                    "gate_true": len(passed), "gate_true_violating": sum(not law(c) for c in passed),
                    "refusals": dict(collections.Counter(failed.values()))})
    except ValueError as exc:
        row["library_call"] = "ValueError: " + str(exc)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "binding.json"
            path.write_text(json.dumps(spec(tuple(order6), order6, box6, lawful6)))
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                code = B.main(["--binding", str(path), "--candidate", "1", "1", "1", "-1", "0", "0"])
            row["cli"] = {"exit": code, "output": json.loads(buf.getvalue())}
    row["seconds"] = round(time.time() - t, 1)
print(json.dumps(out, indent=1, default=str))
