"""Round 8, R8-1: how the command line names a decimal value. A coordinate declared 0.1 and 0.2."""
import json, sys, tempfile, io, contextlib
from pathlib import Path
ROOT = sys.argv[1]
sys.path.insert(0, ROOT)
from computational import cypher_binding as B
SRC = {"edition": "e", "locator": "l", "generator": "g", "coding": "exact"}
P = [0.0, 0.1, 0.2, 0.3]
spec = {"schema": B.SCHEMA, "name": "c", "predicate": B.PREDICATE, "coordinates": ["p", "q"],
        "value_order": {"p": P, "q": P}, "population": {"cells": [[a, b] for a in P for b in P], "source": "s"},
        "rows": [{"cell": [0.1, 0.2], "source": "s"}], "roster": "33.1", "options": {"statistics_order": 1},
        "sources": {"s": dict(SRC)}}
out = {}
with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / "binding.json"
    path.write_text(json.dumps(spec))
    for tokens in (["0.1", "0.2"], ["0.10", "0.2"], ["1e-1", "0.2"], [".1", "0.2"], ["0.1", "0.20"]):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = B.main(["--binding", str(path), "--candidate", *tokens])
        r = json.loads(buf.getvalue())
        out[" ".join(tokens)] = [code, r["decision"], r.get("basis"), (r.get("reason") or "")[:80]]
print(json.dumps(out, indent=1))
