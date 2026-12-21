import itertools, json, time, sys
exec(open("p3_euler.py").read().split("out = {")[0])
from common import B, spec, demanded
order = {"V": sorted({r[0] for r in rows}), "E": sorted({r[1] for r in rows}), "F": sorted({r[2] for r in rows})}
true_set, _ = demanded(("V", "E", "F"), order, rows)
pop = sorted(set(rows) | true_set)
full = spec(("V", "E", "F"), order, pop, rows)
res = {}
t = time.time()
for c in sorted(true_set):
    r = B.evaluate(full, list(c))
    res[str(c)] = (r["decision"], r["binary"], r.get("basis"), c[0] - c[1] + c[2])
print(json.dumps(res, indent=0), round(time.time() - t, 1))
