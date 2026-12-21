import itertools, json, time, sys
sys.argv = ["x"]
exec(open("p3_euler.py").read().split("out = {")[0])
from common import B, spec
order = {"V": sorted({r[0] for r in rows}), "E": sorted({r[1] for r in rows}), "F": sorted({r[2] for r in rows})}
box = list(itertools.product(*order.values()))
full = spec(("V", "E", "F"), order, box, rows)
for c in [(6, 9, 6), (8, 12, 8), (12, 18, 12)]:
    t = time.time(); r = B.evaluate(full, list(c))
    print(c, r["decision"], r["binary"], r.get("basis"), r["admits"], len(r.get("removal_witnesses", [])),
          round(time.time() - t, 1), flush=True)
