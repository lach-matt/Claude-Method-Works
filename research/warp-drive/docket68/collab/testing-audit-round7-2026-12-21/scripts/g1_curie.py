"""Round 7, principle 1: Curie's principle. The symmetries of the causes are found in the effects.

Relabelling the coordinates, or relabelling the values of a coordinate by an order-preserving integer
affine map, changes nothing about the question asked. So every decision must be carried over unchanged:
the same decision, binary and basis for the permuted or relabelled candidate. This is tested on the
angular-momentum and triangle laws already used, over every candidate in the box."""
import itertools, json, collections
from common7 import B, spec
def laws():
    J = list(range(0, 5))
    yield ("angular_momentum", {"j1": J, "j2": J, "J": J},
           lambda a, b, c: abs(a - b) <= c <= a + b and (a + b + c) % 2 == 0)
    L = list(range(0, 5))
    yield "triangle", {"a": L, "b": L, "c": L}, lambda a, b, c: a <= b + c and b <= a + c and c <= a + b
def key(r):
    return (r["decision"], r["binary"], r.get("basis"))
out = {}
for name, order, law in laws():
    coords = list(order)
    box = list(itertools.product(*order.values()))
    lawful = [c for c in box if law(*c)]
    rows = lawful[::2]
    base = {c: key(B.evaluate(spec(tuple(coords), order, box, rows), list(c))) for c in box}
    counts = collections.Counter(base.values())
    report = {"cells": len(box), "rows": len(rows), "decisions": {str(k): v for k, v in counts.items()}}
    for perm in itertools.permutations(range(3)):
        if perm == (0, 1, 2):
            continue
        pc = [coords[i] for i in perm]
        porder = {c: order[c] for c in pc}
        P = lambda c: tuple(c[i] for i in perm)
        s = spec(tuple(pc), porder, [P(c) for c in box], [P(c) for c in rows])
        changed = [c for c in box if key(B.evaluate(s, list(P(c)))) != base[c]]
        report[f"permutation {perm}"] = len(changed)
    # Order-preserving affine relabelling of the first coordinate: v -> 3 v + 7.
    f = lambda v: 3 * v + 7
    rorder = dict(order); rorder[coords[0]] = [f(v) for v in order[coords[0]]]
    R = lambda c: (f(c[0]),) + tuple(c[1:])
    s = spec(tuple(coords), rorder, [R(c) for c in box], [R(c) for c in rows])
    report["relabel 3v+7"] = len([c for c in box if key(B.evaluate(s, list(R(c)))) != base[c]])
    out[name] = report
print(json.dumps(out, indent=1, default=str))
