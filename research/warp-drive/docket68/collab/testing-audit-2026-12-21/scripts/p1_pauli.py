"""Principle 1: Pauli exclusion and the hydrogenic quantum-number rules."""
import itertools, random, collections, json, time
from common import B, spec, demanded

N, L, M, S2 = [1, 2, 3, 4], [0, 1, 2, 3], list(range(-3, 4)), [-1, 1]
coords = ("n", "l", "m", "s")
order = {"n": N, "l": L, "m": M, "s": S2}
box = list(itertools.product(N, L, M, S2))
allowed = [c for c in box if c[1] <= c[0] - 1 and abs(c[2]) <= c[1]]
forbidden = [c for c in box if c not in set(allowed)]
out = {"box": len(box), "allowed": len(allowed), "forbidden": len(forbidden),
       "shell_counts": dict(collections.Counter(c[0] for c in allowed))}
assert out["shell_counts"] == {1: 2, 2: 8, 3: 18, 4: 32}

# A. All 60 lawful states observed; which forbidden states does every language demand?
t = time.time()
true_set, sets = demanded(coords, order, allowed)
out["A_true_forbidden"] = len(true_set & set(forbidden))
out["A_true_forbidden_examples"] = sorted(true_set & set(forbidden))[:8]
out["A_admits_by_language_forbidden"] = {l: len(sets[l] & set(forbidden)) for l in B.LANGUAGES}
# Confirm with the full evaluator on every forbidden cell.
fullspec = spec(coords, order, box, allowed)
dec = collections.Counter()
for c in forbidden:
    r = B.evaluate(fullspec, list(c))
    dec[(r["decision"], r["binary"], r.get("basis"))] += 1
out["A_evaluate_forbidden"] = {str(k): v for k, v in dec.items()}
out["A_seconds"] = round(time.time() - t, 1)

# B. Population declared by the law. Hold out each lawful state.
lawspec = spec(coords, order, allowed, [])
dec = collections.Counter(); falses = []
for c in allowed:
    rows = [x for x in allowed if x != c]
    r = B.evaluate(spec(coords, order, allowed, rows), list(c))
    dec[(r["decision"], r["binary"], r.get("basis"))] += 1
    if r["binary"] is False:
        falses.append(c)
out["B_lawful_holdout"] = {str(k): v for k, v in dec.items()}
out["B_false_on_lawful"] = falses[:12]
out["B_false_count"] = len(falses)

# B2. Same, combinatorial population.
dec = collections.Counter()
for c in allowed:
    rows = [x for x in allowed if x != c]
    r = B.evaluate(spec(coords, order, box, rows), list(c))
    dec[(r["decision"], r["binary"], r.get("basis"))] += 1
out["B2_lawful_holdout_box"] = {str(k): v for k, v in dec.items()}

# D. Prediction: shells 1-3 observed (28 states); ask about every n = 4 cell.
rows3 = [c for c in allowed if c[0] <= 3]
t3, _ = demanded(coords, order, rows3)
n4 = [c for c in box if c[0] == 4]
out["D_rows"] = len(rows3)
out["D_true_n4_lawful"] = len(t3 & set(c for c in n4 if c in set(allowed)))
out["D_true_n4_forbidden"] = len(t3 & set(c for c in n4 if c not in set(allowed)))
out["D_true_other"] = len({c for c in t3 if c[0] != 4})
out["D_true_other_forbidden"] = len({c for c in t3 if c[0] != 4 and c not in set(allowed)})
print(json.dumps(out, indent=1, default=str))
