import itertools, json, collections
exec(open("p3_euler.py").read().split("out = {")[0])
from common import B, spec, demanded
out = {}
order = {"V": sorted({r[0] for r in rows}), "E": sorted({r[1] for r in rows}), "F": sorted({r[2] for r in rows})}
rec = sum(c in demanded(("V", "E", "F"), order, [x for x in rows if x != c])[0] for c in rows)
out["euler_heldout_true"] = f"{rec}/{len(rows)}"
crow = [(-1, -1, 0), (-1, 0, -1), (0, -1, 1), (0, 0, 0), (0, 1, -1), (1, 0, 1), (1, 1, 0), (2, 1, 1)]
corder = {"p": [-2, -1, 0, 1, 2], "a": [-1, 0, 1], "b": [-1, 0, 1]}
rec = sum(c in demanded(("p", "a", "b"), corder, [x for x in crow if x != c])[0] for c in crow)
out["charge_heldout_true"] = f"{rec}/{len(crow)}"
print(json.dumps(out))
