"""Round 4: the six-coordinate collision box against the engine budgets, through the evaluator."""
import itertools, time, json
from common4 import B, spec
V = list(range(-2, 3)); M = [1, 2, 3]
def law(c):
    m1, m2, u1, u2, v1, v2 = c
    return m1*u1+m2*u2 == m1*v1+m2*v2 and m1*u1**2+m2*u2**2 == m1*v1**2+m2*v2**2
order6 = {"m1": M, "m2": M, "u1": V, "u2": V, "v1": V, "v2": V}
box6 = list(itertools.product(*order6.values())); lawful6 = [c for c in box6 if law(c)]
out = {"box": len(box6), "lawful": len(lawful6)}
for budget in (5 * 10**7, 10**8, 4 * 10**8):
    t = time.time()
    try:
        opts = {"statistics_order": 2, "closure_pair_budget": budget}
        r = B.evaluate(spec(tuple(order6), order6, box6, lawful6, opts), [1, 1, 1, -1, 0, 0])
        out[str(budget)] = [r["decision"], r["binary"], r.get("reason"), round(time.time() - t, 1)]
    except ValueError as e:
        out[str(budget)] = ["ValueError", str(e), round(time.time() - t, 1)]
print(json.dumps(out, indent=1))
