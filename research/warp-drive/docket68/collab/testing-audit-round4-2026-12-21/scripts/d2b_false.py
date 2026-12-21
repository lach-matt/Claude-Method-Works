"""Round 4, principle 2b: false answers under a narrowed population, the triangle inequality's lawful set.

A false says no language admits the candidate even from every other admissible position. Geometry admits a
cell when each 2-D shadow lies in the hull of the other cells' shadows, so every false needs some shadow
outside that hull. That condition is checked here by an independent exact hull test."""
import itertools, json, collections, multiprocessing
from common4 import B, spec
L = list(range(0, 7))
order = {"a": L, "b": L, "c": L}
box = list(itertools.product(L, L, L))
def law(t):
    a, b, c = t
    return a <= b + c and b <= a + c and c <= a + b
lawful = [t for t in box if law(t)]
small = [t for t in lawful if sum(t) <= 8]
def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
def hull(points):
    pts = sorted(set(points))
    if len(pts) <= 2:
        return pts
    lower, upper = [], []
    for p in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    for p in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]
def inside(p, points):
    h = hull(points)
    if len(h) == 1:
        return p == h[0]
    if len(h) == 2:
        a, b = h
        return cross(a, b, p) == 0 and min(a, b) <= p <= max(a, b)
    return all(cross(h[k], h[(k + 1) % len(h)], p) >= 0 for k in range(len(h)))
def shadow_outside(c, others):
    return any(not inside((c[i], c[j]), [(o[i], o[j]) for o in others]) for i, j in ((0, 1), (0, 2), (1, 2)))
def ask(cell):
    r = B.evaluate(spec(tuple(order), order, lawful, small), list(cell))
    return cell, r["decision"], r["binary"], r.get("basis")
if __name__ == "__main__":
    asked = [c for c in lawful if c not in small]
    with multiprocessing.Pool(3) as pool:
        results = pool.map(ask, asked)
    dec = collections.Counter((d, b, basis) for _, d, b, basis in results)
    false = [c for c, d, b, _ in results if b is False]
    unsupported = [c for c in false if not shadow_outside(c, [x for x in lawful if x != c])]
    print(json.dumps({"population": len(lawful), "rows": len(small), "asked": len(asked),
                      "decisions": {str(k): v for k, v in dec.items()}, "false": sorted(false),
                      "false_without_an_outside_shadow": unsupported,
                      "true_unlawful": [c for c, d, b, _ in results if b is True and not law(c)]},
                     indent=1, default=str))
