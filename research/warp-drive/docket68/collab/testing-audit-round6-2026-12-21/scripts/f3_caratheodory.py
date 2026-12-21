"""Round 6, principle 3: Caratheodory's theorem. A point lies in the convex hull of a set in R^d exactly
when it lies in the hull of at most d + 1 of its points.

The binding's hull gate is an exact phase-one simplex. Here it is checked against a brute-force test
written from Caratheodory: every subset of at most four points, solved exactly for barycentric weights.
The geometry operator, which admits a cell when every 2-D shadow lies in the hull of the shadows, is
checked against an independent 2-D hull."""
import itertools, json, random, collections
from fractions import Fraction
from common6 import B, spec
def solve(rows, rhs):
    """Exact Gaussian elimination; returns one solution or None."""
    m, n = len(rows), len(rows[0])
    A = [list(map(Fraction, r)) + [Fraction(b)] for r, b in zip(rows, rhs)]
    piv, r = [], 0
    for c in range(n):
        p = next((i for i in range(r, m) if A[i][c] != 0), None)
        if p is None:
            continue
        A[r], A[p] = A[p], A[r]
        A[r] = [x / A[r][c] for x in A[r]]
        for i in range(m):
            if i != r and A[i][c] != 0:
                f = A[i][c]
                A[i] = [x - f * y for x, y in zip(A[i], A[r])]
        piv.append(c); r += 1
    if any(all(x == 0 for x in row[:-1]) and row[-1] != 0 for row in A):
        return None
    sol = [Fraction(0)] * n
    for i, c in enumerate(piv):
        sol[c] = A[i][-1]
    return sol
def in_hull_brute(points, target):
    d = len(target)
    for k in range(1, min(d + 1, len(points)) + 1):
        for sub in itertools.combinations(points, k):
            rows = [[p[j] for p in sub] for j in range(d)] + [[1] * k]
            w = solve(rows, list(target) + [1])
            if w is not None and all(x >= 0 for x in w):
                check = [sum(wi * p[j] for wi, p in zip(w, sub)) for j in range(d)]
                if check == list(target):
                    return True
    return False
def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
def inside2(p, pts):
    pts = sorted(set(pts))
    if len(pts) == 1:
        return p == pts[0]
    lower, upper = [], []
    for q in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], q) <= 0:
            lower.pop()
        lower.append(q)
    for q in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], q) <= 0:
            upper.pop()
        upper.append(q)
    h = lower[:-1] + upper[:-1]
    if len(h) == 2:
        a, b = h
        return cross(a, b, p) == 0 and min(a, b) <= p <= max(a, b)
    return all(cross(h[k], h[(k + 1) % len(h)], p) >= 0 for k in range(len(h)))
rng = random.Random(1911)
out = {}
# (a) The hull gate against brute-force Caratheodory, in Z^3.
agree = collections.Counter(); bad = []
for trial in range(300):
    pts = [tuple(Fraction(rng.randint(-3, 3)) for _ in range(3)) for _ in range(rng.randint(1, 8))]
    tgt = tuple(Fraction(rng.randint(-3, 3)) for _ in range(3))
    a, b = B._in_hull(pts, tgt), in_hull_brute(pts, tgt)
    agree[(a, b)] += 1
    if a != b:
        bad.append([[list(map(str, p)) for p in pts], list(map(str, tgt)), a, b])
out["hull_gate"] = {"trials": 300, "agreement": {str(k): v for k, v in agree.items()}, "disagreements": bad[:3]}
# (b) The geometry operator against independent 2-D shadows, in a 3-coordinate box.
order = {c: [0, 1, 2, 3] for c in "abc"}
box = list(itertools.product(*order.values()))
parsed = B.validate_binding(spec(tuple(order), order, box, [box[0]]))
diffs = 0; example = None; outside_alphabet = 0
for trial in range(150):
    X = rng.sample(box, rng.randint(1, 16))
    # The engine's ambient is the product of the values observed in X on each coordinate.
    ambient = itertools.product(*(sorted({y[i] for y in X}) for i in range(3)))
    mine = {x for x in ambient if all(inside2((x[i], x[j]), [(y[i], y[j]) for y in X])
                                      for i, j in itertools.combinations(range(3), 2))}
    full = {x for x in box if all(inside2((x[i], x[j]), [(y[i], y[j]) for y in X])
                                  for i, j in itertools.combinations(range(3), 2))}
    outside_alphabet += len(full - mine)
    eng = B.closures(parsed, X)["geometry"]
    if mine != eng:
        diffs += 1
        example = example or [sorted(X), sorted(eng ^ mine)]
out["geometry_operator"] = {"trials": 150, "differences": diffs, "example": example,
                            "hull_cells_outside_the_observed_values": outside_alphabet}
# (c) What the observed-value ambient does to false answers: lawful points of b = k a, rows at every
# other a, the population every lawful point. A held-out a occurs in no other population cell.
novel = collections.Counter()
for k in (1, 2, 3):
    A = list(range(0, 7)); Bv = sorted({k * a for a in A})
    order2 = {"a": A, "b": Bv}
    lawful = [(a, k * a) for a in A]
    rows = lawful[::2]
    for c in lawful[1::2]:
        r = B.evaluate(spec(("a", "b"), order2, lawful, rows, {"statistics_order": 1}), list(c))
        others = [x for x in lawful if x != c]
        unseen = [n for n, i in (("a", 0), ("b", 1)) if c[i] not in {x[i] for x in others}]
        novel[(r["decision"], r["binary"], tuple(unseen))] += 1
out["linear_law_interpolation"] = {str(key): v for key, v in novel.items()}
print(json.dumps(out, indent=1, default=str))
