"""Structural diff of stored audit outputs against the closing run; timing keys ignored."""
import json, sys, re
from pathlib import Path
A = Path("/home/user/Claude-Method-Works/research/warp-drive/docket68/collab")
O = Path(__file__).resolve().parent.parent / "outputs" / "rerun"
TIMING = re.compile(r"(second|elapsed|time|_s$)", re.I)
def walk(x, y, p, out):
    if type(x) != type(y):
        out.append((p, str(x)[:90], str(y)[:90])); return
    if isinstance(x, dict):
        for k in sorted(set(x) | set(y), key=str):
            if TIMING.search(str(k)):
                continue
            if k not in x or k not in y:
                out.append((p + "/" + str(k), "absent" if k not in x else str(x[k])[:90],
                            "absent" if k not in y else str(y[k])[:90])); continue
            walk(x[k], y[k], p + "/" + str(k), out)
    elif isinstance(x, list):
        if len(x) != len(y):
            out.append((p, f"len {len(x)}", f"len {len(y)}")); return
        for i, (u, v) in enumerate(zip(x, y)):
            walk(u, v, f"{p}[{i}]", out)
    elif x != y:
        out.append((p, str(x)[:90], str(y)[:90]))
only = sys.argv[1:] or None
for d in sorted(A.glob("testing-audit*-2026-12-21")):
    for f in sorted((d / "outputs").glob("*.json")):
        g = O / d.name / f.name
        if not g.exists() or (only and d.name not in only):
            continue
        try:
            new = json.loads(g.read_text())
        except Exception as e:
            print(f"BROKEN {d.name}/{f.stem}: {e}"); continue
        out = []
        walk(json.loads(f.read_text()), new, "", out)
        print(f"{'SAME' if not out else 'DIFF'} {d.name}/{f.stem} ({len(out)} leaves)")
        for p, a, b in out[:12]:
            print(f"    {p}: {a} -> {b}")
