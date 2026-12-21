"""Principle 3: Euler's polyhedron formula V - E + F = 2, with Steinitz realisability."""
import itertools, collections, json, time
from common import B, spec, demanded

P = {"tetrahedron": (4, 6, 4), "cube": (8, 12, 6), "octahedron": (6, 12, 8), "dodecahedron": (20, 30, 12),
     "icosahedron": (12, 30, 20), "truncated tetrahedron": (12, 18, 8), "cuboctahedron": (12, 24, 14),
     "truncated cube": (24, 36, 14), "truncated octahedron": (24, 36, 14),
     "rhombicuboctahedron": (24, 48, 26), "triakis tetrahedron": (8, 18, 12),
     "rhombic dodecahedron": (14, 24, 12), "triakis octahedron": (14, 36, 24),
     "tetrakis hexahedron": (14, 36, 24), "deltoidal icositetrahedron": (26, 48, 24)}
for n in range(3, 13):
    P[f"{n}-prism"] = (2 * n, 3 * n, n + 2)
    P[f"{n}-antiprism"] = (2 * n, 4 * n, 2 * n + 2)
    P[f"{n}-bipyramid"] = (n + 2, 3 * n, 2 * n)
for n in range(3, 21):
    P[f"{n}-pyramid"] = (n + 1, 2 * n, n + 1)
P = {k: v for k, v in P.items() if v[0] <= 26 and v[1] <= 48 and v[2] <= 26}
rows = sorted(set(P.values()))
def euler(c): return c[0] - c[1] + c[2] == 2
def steinitz(c): return euler(c) and c[0] >= 4 and c[2] >= 4 and c[0] <= 2 * c[2] - 4 and c[2] <= 2 * c[0] - 4
assert all(steinitz(r) for r in rows)
out = {"solids": len(P), "distinct_rows": len(rows)}
coords = ("V", "E", "F")
for label, order in (
        ("rank", {"V": sorted({r[0] for r in rows}), "E": sorted({r[1] for r in rows}),
                  "F": sorted({r[2] for r in rows})}),
        ("dense", {"V": list(range(4, 27)), "E": list(range(6, 49)), "F": list(range(4, 27))})):
    t = time.time()
    box = list(itertools.product(*order.values()))
    try:
        true_set, sets = demanded(coords, order, rows, {"statistics_order": 2})
    except ValueError as exc:
        out[label] = {"box": len(box), "refused": str(exc)}
        continue
    gt_real = {c for c in box if steinitz(c)} - set(rows)
    out[label] = {
        "box": len(box), "euler_cells": sum(euler(c) for c in box),
        "realisable_unobserved": len(gt_real),
        "true": len(true_set), "true_violating_euler": sum(not euler(c) for c in true_set),
        "true_realisable": len(true_set & gt_real),
        "true_euler_not_steinitz": sum(euler(c) and not steinitz(c) for c in true_set),
        "examples_violating": sorted(c for c in true_set if not euler(c))[:6],
        "examples_realisable": sorted(true_set & gt_real)[:6],
        "admits_by_language": {l: len(sets[l] - set(rows)) for l in B.LANGUAGES},
        "seconds": round(time.time() - t, 1)}
print(json.dumps(out, indent=1, default=str))
