"""Compare the final re-run with the last outputs: rounds 1-9 against the closing re-run (16ea657), rounds 10-11
against their saved outputs. Timing keys ignored; every differing leaf printed."""
import json, re, sys
from pathlib import Path
A = Path("/home/user/Claude-Method-Works/research/warp-drive/docket68/collab")
O = Path(__file__).resolve().parent.parent / "outputs" / "final"
TIMING = re.compile(r"(second|elapsed|time|_s$)", re.I)
def walk(x, y, p, out):
    if type(x) != type(y):
        out.append((p, x, y)); return
    if isinstance(x, dict):
        for k in sorted(set(x) | set(y), key=str):
            if TIMING.search(str(k)):
                continue
            if k not in x or k not in y:
                out.append((p + "/" + str(k), x.get(k, "<absent>"), y.get(k, "<absent>"))); continue
            walk(x[k], y[k], p + "/" + str(k), out)
    elif isinstance(x, list):
        if len(x) != len(y):
            out.append((p, f"len {len(x)}", f"len {len(y)}")); return
        for i, (u, v) in enumerate(zip(x, y)):
            walk(u, v, f"{p}[{i}]", out)
    elif x != y and not (isinstance(x, float) and isinstance(y, float) and "seconds" in p):
        out.append((p, x, y))
same = diff = 0
for d in sorted(O.iterdir()):
    for g in sorted(d.glob("*.json")):
        early = int(re.search(r"round(\d+)", d.name).group(1)) if "round" in d.name else 1
        ref = (A / "testing-audit-closing-2026-12-21/outputs/rerun" / d.name / g.name if early <= 9
               else A / d.name / "outputs" / g.name)
        try:
            new = json.loads(g.read_text())
        except Exception as e:
            print("BROKEN", d.name, g.stem, e); continue
        out = []
        walk(json.loads(ref.read_text()), new, "", out)
        out = [o for o in out if not (isinstance(o[1], float) and isinstance(o[2], float) and abs(o[1] - o[2]) < 60
                                      and re.search(r"\[\d\]$|budget|cost|gate_on", o[0]))]
        if out:
            diff += 1
            print(f"DIFF {d.name}/{g.stem}: {len(out)} leaves")
            for p, a, b in out[:8]:
                print(f"   {p}: {str(a)[:110]!r} -> {str(b)[:150]!r}")
        else:
            same += 1
print("same", same, "diff", diff)
