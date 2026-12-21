"""Round 2, cross-cutting: the gate's cost on the corpus's Lambda, categorical ranks, large numbers."""
import itertools, json, time, sys
from common2 import B, spec, gate_true
from computational import cypher
out = {}
ix = cypher._lambda()
coords = ix.coords
order = {c: [ix.decode[i][r] for r in range(len(ix.decode[i]))] for i, c in enumerate(coords)}
rows = [tuple(ix.decode[i][v] for i, v in enumerate(cell)) for cell in ix.cells]
out["lambda"] = {"coords": coords, "rows": len(rows), "box": ix.box}
t = time.time()
cand, passed, failed = gate_true(coords, order, rows)
out["lambda"].update({"unanimous": len(cand), "gate_true": len(passed), "seconds": round(time.time() - t, 1)})
held = rows[len(rows) // 2]
t = time.time()
r = B.evaluate(spec(coords, order, list(itertools.product(*order.values()))[:0] + rows,
                    [x for x in rows if x != held]), list(held))
out["lambda"]["held_out"] = (r["decision"], r["binary"], r.get("invariants") and
                             {k: (v if isinstance(v, str) else v.get("holds"))
                              for k, v in r["invariants"].items() if k != "encoding"},
                             round(time.time() - t, 1))
# Categorical coordinates are ranked; a rank relation is not a law of the values.
order = {"block": ["s", "p", "d", "f"], "n": [1, 2, 3, 4]}
rows = [("s", 1), ("s", 2), ("p", 2), ("s", 3), ("p", 3), ("d", 3), ("s", 4), ("p", 4), ("d", 4)]
cand, passed, failed = gate_true(("block", "n"), order, rows, {"statistics_order": 1})
out["categorical"] = {"unanimous": sorted(cand), "gate_true": sorted(passed),
                      "refused": {str(k): v for k, v in failed.items()}}
# Large integers and long decimals in the gate.
order = {"x": [0, 10 ** 30, 2 * 10 ** 30], "y": [0, 1, 2]}
rows = [(0, 0), (2 * 10 ** 30, 0), (0, 2), (2 * 10 ** 30, 2), (10 ** 30, 0), (0, 1)]
cand, passed, failed = gate_true(("x", "y"), order, rows, {"statistics_order": 1})
out["large_integers"] = {"unanimous": [str(c) for c in sorted(cand)], "gate_true": [str(c) for c in sorted(passed)]}
order = {"x": [0.1, 0.2, 0.30000000000000004, 0.3], "y": [0, 1]}
rows = [(0.1, 0), (0.30000000000000004, 0), (0.1, 1), (0.30000000000000004, 1), (0.2, 1)]
try:
    cand, passed, failed = gate_true(("x", "y"), order, rows, {"statistics_order": 1})
    out["binary_fractions"] = {"unanimous": sorted(cand), "gate_true": sorted(passed),
                               "refused": {str(k): v for k, v in failed.items()}}
except ValueError as e:
    out["binary_fractions"] = {"input_refused": str(e)}
print(json.dumps(out, indent=1, default=str))
