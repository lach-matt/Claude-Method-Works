"""Round 5, principle 2: the Stefan-Boltzmann law, P = sigma T^4 with sigma = 1. A quartic law, against the
automatic degree the rows allow and against a declared degree the rows cannot determine."""
import itertools, json, collections
from common5 import B, spec
T = list(range(0, 6))
Pv = list(range(0, 626))
order = {"T": T, "P": Pv}
box = list(itertools.product(T, Pv))
rows = [(t, t ** 4) for t in T]
def law(c):
    return c[1] == c[0] ** 4
def gate(rows, degree=None, population=None):
    s = spec(tuple(order), order, population or box, rows)
    if degree is not None:
        s["invariant_degree"] = degree
    parsed = B.validate_binding(s)
    sets = B.closures(parsed, rows)
    cand = set.intersection(*(sets[l] for l in B.LANGUAGES)) - set(rows)
    passed, failed = set(), collections.Counter()
    for c in cand:
        ok, rep = B.invariants(parsed, rows, c)
        if ok:
            passed.add(c)
        else:
            failed[next(k for k in ("affine", "polynomial", "lattice", "hull")
                        if isinstance(rep.get(k), dict) and not rep[k]["holds"])] += 1
    return s, cand, passed, failed
out = {"box": len(box), "rows": len(rows)}
for name, degree in (("automatic", None), ("declared_2", 2), ("declared_4", 4)):
    try:
        s, cand, passed, failed = gate(rows, degree)
        r = B.evaluate(s, [2, 20])
        out[name] = {"unanimous": len(cand), "gate_true": len(passed),
                     "gate_true_violating": sum(not law(c) for c in passed),
                     "violating_examples": sorted(passed)[:8], "refusals": dict(failed),
                     "ask_2_20": [r["decision"], r["binary"], r.get("invariant_degree"),
                                  (r.get("invariants") or {}).get("polynomial")]}
    except ValueError as exc:
        out[name] = "ValueError: " + str(exc)[:160]
# Extrapolation: rows T = 0..4, ask the lawful (5, 625) and the violator (5, 600).
small = rows[:-1]
s = spec(tuple(order), order, box, small)
out["extrapolate"] = {str(c): B.evaluate(s, list(c))["decision"] for c in ((5, 625), (5, 600))}
# With the budget raised, as the refusal says.
import time
raised = spec(tuple(order), order, box, rows, {"statistics_order": 1, "closure_pair_budget": 10 ** 9,
                                                "operator_work_budget": 10 ** 9})
for c in ((2, 20), (2, 16), (5, 600)):
    t = time.time()
    r = B.evaluate(raised, list(c))
    out.setdefault("raised_budget", {})[str(c)] = [r["decision"], r["binary"], (r.get("reason") or "")[:120],
                                                   round(time.time() - t, 1)]
print(json.dumps(out, indent=1, default=str))
