"""Cross-cutting attacks: value orders, redundant coordinates, under-declared populations, budgets."""
import itertools, json, collections, time, random
from common import B, spec, demanded
out = {}
# (a) Charge conservation: every permutation of every axis's declared order.
rows = [(-1, -1, 0), (-1, 0, -1), (0, -1, 1), (0, 0, 0), (0, 1, -1), (1, 0, 1), (1, 1, 0), (2, 1, 1)]
P, F1, F2 = [-2, -1, 0, 1, 2], [-1, 0, 1], [-1, 0, 1]
box = list(itertools.product(P, F1, F2))
lawful = {c for c in box if c[0] == c[1] + c[2]}
counts = collections.Counter(); worst = (0, None); lawful_true = 0
t = time.time()
for p in itertools.permutations(P):
    for a in itertools.permutations(F1):
        for b in itertools.permutations(F2):
            ts, _ = demanded(("p", "a", "b"), {"p": list(p), "a": list(a), "b": list(b)}, rows)
            v = sum(c not in lawful for c in ts)
            lawful_true += sum(c in lawful for c in ts)
            counts[v] += 1
            if v > worst[0]: worst = (v, (p, a, b), sorted(ts))
out["charge_orders"] = {"declarations": sum(counts.values()), "violating_true_histogram": dict(sorted(counts.items())),
                        "declarations_with_any_violating_true": sum(n for k, n in counts.items() if k),
                        "worst": worst[:2], "lawful_unobserved_true_total": lawful_true,
                        "seconds": round(time.time() - t, 1)}
# (b) The law as a redundant fourth coordinate (sum = first + second).
order4 = {"p": P, "a": F1, "b": F2, "sum": [-2, -1, 0, 1, 2]}
rows4 = [(p, a, b, a + b) for p, a, b in rows]
ts4, _ = demanded(("p", "a", "b", "sum"), order4, rows4)
out["redundant_sum_coordinate"] = {"true": len(ts4), "violating_true": sum(c[0] != c[1] + c[2] for c in ts4),
                                   "inconsistent_sum_true": sum(c[3] != c[1] + c[2] for c in ts4),
                                   "examples": sorted(ts4)[:6]}
# (c) Under-declared population: hydrogen shells 1-3 observed; each n = 4 state declared alone with the rows.
N, L, M, S2 = [1, 2, 3, 4], [0, 1, 2, 3], list(range(-3, 4)), [-1, 1]
hbox = list(itertools.product(N, L, M, S2))
allowed = [c for c in hbox if c[1] <= c[0] - 1 and abs(c[2]) <= c[1]]
rows3 = [c for c in allowed if c[0] <= 3]
horder = {"n": N, "l": L, "m": M, "s": S2}
dec = collections.Counter()
for c in [x for x in allowed if x[0] == 4]:
    r = B.evaluate(spec(("n", "l", "m", "s"), horder, rows3 + [c], rows3), list(c))
    dec[(r["decision"], r["binary"], r.get("basis"))] += 1
out["minimal_population_n4_lawful"] = {str(k): v for k, v in dec.items()}
dec = collections.Counter()
for c in [x for x in allowed if x[0] == 4]:
    r = B.evaluate(spec(("n", "l", "m", "s"), horder, allowed, rows3), list(c))
    dec[(r["decision"], r["binary"], r.get("basis"))] += 1
out["law_population_n4_lawful"] = {str(k): v for k, v in dec.items()}
# (d) Budget: the smallest cube population whose saturation the default budgets refuse.
sizes = {}
for k in (6, 8, 10, 12, 14, 16, 18):
    order = {c: list(range(k)) for c in "xyz"}
    cube = list(itertools.product(range(k), repeat=3))
    t = time.time()
    try:
        r = B.evaluate(spec(("x", "y", "z"), order, cube, [(0, 0, 0), (k - 1, k - 1, k - 1)]), [1, 1, 1])
        sizes[k ** 3] = (r["decision"], r["binary"], round(time.time() - t, 1))
    except ValueError as exc:
        sizes[k ** 3] = ("raised", str(exc)[:80], round(time.time() - t, 1))
        break
out["budget_cubes"] = sizes
# (e) Determinism: one binding evaluated twice; equivalent spec with rows reordered.
s1 = spec(("p", "a", "b"), {"p": P, "a": F1, "b": F2}, box, rows)
s2 = spec(("p", "a", "b"), {"p": P, "a": F1, "b": F2}, box, rows[::-1])
r1, r1b, r2 = B.evaluate(s1, [1, 1, 1]), B.evaluate(s1, [1, 1, 1]), B.evaluate(s2, [1, 1, 1])
out["determinism"] = {"same_input_identical": r1 == r1b,
                      "reordered_rows_same_decision": (r1["decision"], r1["binary"]) == (r2["decision"], r2["binary"]),
                      "reordered_rows_same_digest": r1["binding_sha256"] == r2["binding_sha256"]}
print(json.dumps(out, indent=1, default=str))
