"""Round 6, principle 2: Birkhoff's representation theorem, and sublattice closure.

Algebra must be the sublattice closure: close under coordinatewise meet and join. Information must be the
join-closure of the join-irreducible elements, with the minimal elements kept as the engine documents. By
Birkhoff, information regenerates any sublattice exactly. Each is checked against an independent
implementation written here from the definitions."""
import itertools, json, random, collections
from common6 import B, spec
def meet_join_closure(X):
    S = set(X)
    while True:
        new = {tuple(map(f, a, b)) for a in S for b in S for f in (min, max)} - S
        if not new:
            return S
        S |= new
def join_closure(X):
    S = set(X)
    while True:
        new = {tuple(map(max, a, b)) for a in S for b in S} - S
        if not new:
            return S
        S |= new
def seed(X):
    """Join-irreducible elements of X: not the join of the elements of X strictly below; minimal kept."""
    out = []
    for x in X:
        below = [y for y in X if y != x and all(a <= b for a, b in zip(y, x))]
        if not below:
            out.append(x)
            continue
        sup = tuple(map(max, *below)) if len(below) > 1 else below[0]
        if sup != x:
            out.append(x)
    return out
rng = random.Random(1937)
out = {}
for name, order, trials in (("3_coords_4_values", {c: [0, 1, 2, 3] for c in "abc"}, 150),
                            ("4_coords_3_values", {c: [0, 1, 2] for c in "abcd"}, 100)):
    box = list(itertools.product(*order.values()))
    parsed = B.validate_binding(spec(tuple(order), order, box, [box[0]]))
    diff = collections.Counter(); regen = collections.Counter(); examples = {}
    for trial in range(trials):
        X = rng.sample(box, rng.randint(1, len(box) // 4))
        c = B.closures(parsed, X)
        alg, inf = meet_join_closure(X), join_closure(seed(X))
        diff["algebra differs"] += c["algebra"] != alg
        diff["information differs"] += c["information"] != inf
        if c["algebra"] != alg:
            examples.setdefault("algebra", sorted(X))
        if c["information"] != inf:
            examples.setdefault("information", sorted(X))
        L = sorted(alg)
        regen["information regenerates the sublattice"] += B.closures(parsed, L)["information"] == set(L)
    out[name] = {"trials": trials, "differences": dict(diff), "birkhoff": dict(regen), "examples": examples}
print(json.dumps(out, indent=1, default=str))
