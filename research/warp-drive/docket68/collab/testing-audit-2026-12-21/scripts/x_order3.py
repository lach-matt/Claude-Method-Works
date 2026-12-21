import itertools, json
from common import B, demanded
order4 = {k: [-1, 0, 1] for k in ("a", "b", "c", "d")}
box4 = list(itertools.product(*order4.values()))
law4 = [x for x in box4 if x[0] + x[1] == x[2] + x[3]]
out = {}
for k in (1, 2, 3):
    t, s = demanded(tuple(order4), order4, law4, {"statistics_order": k})
    out[f"statistics_order_{k}"] = {"violating_true": len(t), "statistics_admits_violating": len(s["statistics"] - set(law4)),
                                    "geometry_admits_violating": len(s["geometry"] - set(law4))}
print(json.dumps(out, indent=1))
