"""Principle 1, symmetry: m -> -m, s -> -s and coordinate relabelling are exact symmetries."""
import itertools, collections, json
from common import B, spec

N, L, M, S2 = [1, 2, 3, 4], [0, 1, 2, 3], list(range(-3, 4)), [-1, 1]
box = list(itertools.product(N, L, M, S2))
allowed = [c for c in box if c[1] <= c[0] - 1 and abs(c[2]) <= c[1]]

def decide(order, coords, perm, population, holdout_all):
    """Decision per lawful state, each held out from the lawful rows."""
    res = {}
    for c in allowed:
        pc = tuple(c[i] for i in perm)
        rows = [tuple(x[i] for i in perm) for x in allowed if x != c]
        pop = [tuple(x[i] for i in perm) for x in population]
        r = B.evaluate(spec(coords, order, pop, rows), list(pc))
        res[c] = (r["decision"], r["binary"])
    return res

out = {}
base_order = {"n": N, "l": L, "m": M, "s": S2}
base = decide(base_order, ("n", "l", "m", "s"), (0, 1, 2, 3), allowed, True)
# 1. Image under the symmetry (m, s) -> (-m, -s), same declaration.
img = sum(base[c] != base[(c[0], c[1], -c[2], -c[3])] for c in allowed)
out["mirror_pairs_differ"] = img
spin = sum(base[c] != base[(c[0], c[1], c[2], -c[3])] for c in allowed)
out["spin_flip_pairs_differ"] = spin
mref = sum(base[c] != base[(c[0], c[1], -c[2], c[3])] for c in allowed)
out["m_reflection_pairs_differ"] = mref
# 2. Reverse the declared order of m and s (an equally valid declaration).
rev = decide({"n": N, "l": L, "m": M[::-1], "s": S2[::-1]}, ("n", "l", "m", "s"), (0, 1, 2, 3), allowed, True)
out["reversed_order_changes"] = sum(base[c] != rev[c] for c in allowed)
out["reversed_order_examples"] = [(c, base[c], rev[c]) for c in allowed if base[c] != rev[c]][:6]
# 3. Permute the coordinates (a relabelling).
perms = {}
for perm in itertools.permutations(range(4)):
    names = tuple(("n", "l", "m", "s")[i] for i in perm)
    order = {k: base_order[k] for k in names}
    res = decide(order, names, perm, allowed, True)
    perms["".join(names)] = sum(base[c] != res[c] for c in allowed)
out["permutation_changes"] = perms
out["base_census"] = {str(k): v for k, v in collections.Counter(base.values()).items()}
print(json.dumps(out, indent=1, default=str))
