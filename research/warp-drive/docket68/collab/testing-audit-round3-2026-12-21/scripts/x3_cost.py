"""Round 3, cross-cutting: the polynomial gate's cost and degree on the corpus's own indexes."""
import json, time, sys, itertools
from common3 import B, spec, gate_true
from computational import cypher
out = {}
ix = cypher._lambda()
coords = ix.coords
order = {c: [ix.decode[i][r] for r in range(len(ix.decode[i]))] for i, c in enumerate(coords)}
rows = [tuple(ix.decode[i][v] for i, v in enumerate(cell)) for cell in ix.cells]
parsed = B.validate_binding(spec(coords, order, rows, rows))
out["lambda_auto_degree"] = B._degree(parsed, rows)
held = rows[len(rows) // 2]
t = time.time()
ok, rep = B.invariants(parsed, [r for r in rows if r != held], held)
out["lambda_gate_on_held_out"] = (ok, {k: (v if isinstance(v, str) else v.get("holds")) for k, v in rep.items() if k != "encoding"},
                                  round(time.time() - t, 2))
try:
    from computational import verify_electromagnetic_index as em
    ix9 = em.build_cypher_index()
    c9 = ix9.coords
    o9 = {c: [ix9.decode[i][r] for r in range(len(ix9.decode[i]))] for i, c in enumerate(c9)}
    r9 = [tuple(ix9.decode[i][v] for i, v in enumerate(cell)) for cell in ix9.cells]
    p9 = B.validate_binding(spec(c9, o9, r9[:2], r9[:2]))
    out["lambda9"] = {"coords": len(c9), "rows": len(r9), "box": ix9.box, "auto_degree": B._degree(p9, r9)}
    h9 = r9[len(r9) // 2]
    t = time.time()
    ok, rep = B.invariants(p9, [r for r in r9 if r != h9], h9)
    out["lambda9"]["gate_on_held_out"] = (ok, {k: (v if isinstance(v, str) else v.get("holds")) for k, v in rep.items() if k != "encoding"},
                                          round(time.time() - t, 2))
except Exception as exc:  # recorded, not hidden
    out["lambda9_error"] = f"{type(exc).__name__}: {str(exc)[:120]}"
print(json.dumps(out, indent=1, default=str))
