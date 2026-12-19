import sys, os, itertools, random
from fractions import Fraction
sys.path.insert(0, os.path.join(os.getcwd(), 'computational'))
import cypher
random.seed(20261219)
BIG = {"ambient_budget": 10**9, "operator_work_budget": 10**12,
       "operator_structure_budget": 10**9, "closure_pair_budget": 10**12, "algebra_budget": 10**7}
def box_of(X):
    d = len(next(iter(X))); al = [sorted({x[i] for x in X}) for i in range(d)]
    return al, set(itertools.product(*al))
def naive_order(X):
    al, B = box_of(X); d = len(al)
    def phi(i, j, a):
        c = [y[i] for y in X if y[j] <= a]; return max(c) if c else None
    return {x for x in B
            if all(phi(i, j, x[j]) is not None and x[i] <= phi(i, j, x[j])
                   for i in range(d) for j in range(d) if i != j)}
def naive_stats(X, k):
    al, B = box_of(X); d = len(al)
    Ss = list(itertools.combinations(range(d), k))
    seen = {S: {tuple(x[i] for i in S) for x in X} for S in Ss}
    return {x for x in B if all(tuple(x[i] for i in S) in seen[S] for S in Ss)}
def in_hull_exact(p, pts):
    pts = list(pts)
    if p in pts: return True
    def cross(o, a, b): return (a[0]-o[0])*(b[1]-o[1]) - (a[1]-o[1])*(b[0]-o[0])
    for a, b in itertools.combinations(pts, 2):   # on a segment
        if (cross(a, b, p) == 0 and min(a[0], b[0]) <= p[0] <= max(a[0], b[0])
                and min(a[1], b[1]) <= p[1] <= max(a[1], b[1])):
            return True
    for a, b, c in itertools.combinations(pts, 3):  # in a triangle (Caratheodory, d=2)
        d1, d2, d3 = cross(a, b, p), cross(b, c, p), cross(c, a, p)
        if (d1 >= 0 and d2 >= 0 and d3 >= 0) or (d1 <= 0 and d2 <= 0 and d3 <= 0):
            if cross(a, b, c) != 0: return True
    return False
def naive_geometry(X):
    al, B = box_of(X); d = len(al)
    sh = {(i, j): {(x[i], x[j]) for x in X} for i, j in itertools.combinations(range(d), 2)}
    return {x for x in B if all(in_hull_exact((x[i], x[j]), sh[(i, j)]) for (i, j) in sh)}
def naive_closure(X, ops):
    S = set(X)
    while True:
        new = {op(a, b) for a in S for b in S for op in ops} - S
        if not new: return S
        S |= new
mn = lambda a, b: tuple(map(min, a, b)); mx = lambda a, b: tuple(map(max, a, b))
def mk(X):
    d = len(next(iter(X)))
    return cypher.Index("t", [f"c{i}" for i in range(d)], sorted(X),
                        value_order={f"c{i}": list(range(4)) for i in range(d)})
bad = {k: 0 for k in ("order", "stats2", "stats1", "geometry", "algebra", "information",
                      "R_idem", "R_mono", "geo_idem", "stats_idem")}
first = {}
N = 1500
for t in range(N):
    d = random.choice([2, 3, 3, 4]); X = set()
    for _ in range(random.randint(1, 9)): X.add(tuple(random.randint(0, 3) for _ in range(d)))
    ix = mk(X); Xc = set(ix.cells)
    assert Xc == X
    checks = {
        "order": (cypher.op_order(ix, BIG)[0], naive_order(X) if d >= 2 else None),
        "stats2": (cypher.op_statistics(ix, dict(BIG, statistics_order=2))[0], naive_stats(X, 2) if d > 2 else None),
        "stats1": (cypher.op_statistics(ix, dict(BIG, statistics_order=1))[0], naive_stats(X, 1) if d > 1 else None),
        "geometry": (cypher.op_geometry(ix, BIG)[0], naive_geometry(X) if d >= 2 else None),
        "algebra": (cypher.op_algebra(ix, BIG)[0], naive_closure(X, [mn, mx])),
        "information": (cypher.op_information(ix, BIG)[0], naive_closure(X, [mx])),
    }
    for k, (got, want) in checks.items():
        if got != want:
            bad[k] += 1
            first.setdefault(k, (sorted(X),
                                 None if got is None else sorted(got - (want or set())),
                                 None if want is None or got is None else sorted(want - got)))
    R = checks["order"][0]
    if R is not None:
        R2 = cypher.op_order(mk(R), BIG)[0]
        if R2 != R: bad["R_idem"] += 1; first.setdefault("R_idem", (sorted(X), sorted(R2 - R)))
        Y = set(X); Y.add(tuple(random.randint(0, 3) for _ in range(d)))
        RY = cypher.op_order(mk(Y), BIG)[0]
        if not R <= RY: bad["R_mono"] += 1; first.setdefault("R_mono", (sorted(X), sorted(Y - X), sorted(R - RY)))
    G = checks["geometry"][0]
    if G is not None and cypher.op_geometry(mk(G), BIG)[0] != G: bad["geo_idem"] += 1
    St = checks["stats2"][0]
    if St is not None and cypher.op_statistics(mk(St), BIG)[0] != St: bad["stats_idem"] += 1
print(N, "random indexes; mismatches/violations:", bad)
for k, v in first.items(): print(" first", k, v)
