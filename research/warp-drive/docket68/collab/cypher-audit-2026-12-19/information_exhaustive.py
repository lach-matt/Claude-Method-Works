import sys, os, itertools
sys.path.insert(0, os.path.join(os.getcwd(), 'computational'))
import cypher
BIG = {"closure_pair_budget": 10**12, "algebra_budget": 10**7}
def jclose(X):
    S = set(X)
    while True:
        new = {tuple(map(max, a, b)) for a in S for b in S} - S
        if not new: return S
        S |= new
def irreducibles(L):
    out = set()
    for x in L:
        below = [y for y in L if y != x and all(a <= b for a, b in zip(y, x))]
        if not below or tuple(map(max, *below)) != x if len(below) > 1 else (not below or below[0] != x):
            out.add(x)
    return out
def seed_of(ix):
    note = cypher.op_information(ix, BIG)[1]
    return int(note.split("join-closure of ")[1].split()[0])
stats = {"cases": 0, "closure_mismatch": 0, "seed_count_mismatch": 0, "bottom_counted": 0}
for dims in ((3, 3), (2, 2, 3), (4, 3)):
    pts = list(itertools.product(*[range(n) for n in dims]))
    for r in range(1, len(pts) + 1):
        for X in itertools.combinations(pts, r):
            if len(X) > 7 and dims == (4, 3): continue
            vo = {f"c{i}": list(range(n)) for i, n in enumerate(dims)}
            ix = cypher.Index("t", list(vo), X, value_order=vo)
            got, note = cypher.op_information(ix, BIG)
            L = jclose(ix.cells); stats["cases"] += 1
            if got != L: stats["closure_mismatch"] += 1
            irr = irreducibles(L)
            if seed_of(ix) != len(irr): stats["seed_count_mismatch"] += 1
            mins = [x for x in L if not any(y != x and all(a <= b for a, b in zip(y, x)) for y in L)]
            if len(mins) == 1: stats["bottom_counted"] += 1
print(stats)
