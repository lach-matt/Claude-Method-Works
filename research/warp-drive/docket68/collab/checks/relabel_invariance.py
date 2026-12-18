import itertools, random, sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "../../../../../tools"))
import cypher
OPS = ["order", "algebra", "geometry", "information", "statistics"]
OPTS = {"statistics_order": 2, "algebra_budget": 20000}
def run(cells, vo):
    ix = cypher.Index("t", ["a", "b", "c"], sorted(set(cells)), value_order=vo)
    out = {}
    for n in OPS:
        adm, _ = cypher.ADMISSION[n][0](ix, OPTS)
        out[n] = None if adm is None else frozenset(adm)
    return out
rng = random.Random(7)
m = 3
VO = {k: list(range(m)) for k in "abc"}
kinds = {"order-preserving": lambda: [list(range(m))] * 3,
         "reverse one": lambda: [list(range(m))[::-1], list(range(m)), list(range(m))],
         "reverse all": lambda: [list(range(m))[::-1]] * 3,
         "any permutation": lambda: [rng.sample(range(m), m) for _ in range(3)]}
res = {k: {n: 0 for n in OPS} for k in kinds}
N = 300
for k, mk in kinds.items():
    for _ in range(N):
        cells = rng.sample(list(itertools.product(range(m), repeat=3)), rng.randint(3, 9))
        perm = mk()
        f = lambda x: tuple(perm[i][x[i]] for i in range(3))
        a, b = run(cells, VO), run([f(x) for x in cells], VO)
        for n in OPS:
            if a[n] is not None and b[n] is not None and frozenset(f(x) for x in a[n]) != b[n]:
                res[k][n] += 1
for k in kinds:
    print("%-17s" % k, "  ".join("%s %d/%d" % (n, res[k][n], N) for n in OPS))
