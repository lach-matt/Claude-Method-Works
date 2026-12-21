"""Round 3, principle 3: the ideal gas law PV = nRT, exact states and rounded measurements."""
import itertools, json, collections, random
from common3 import B, spec, gate_true
random.seed(7)
law = lambda c, tol=0: abs(c[0] * c[1] - c[2] * c[3]) <= tol   # units with R = 1
P = [1, 2, 3, 4, 6]; V = [1, 2, 3, 4, 6]; n = [1, 2, 3]; T = [1, 2, 3, 4, 6, 8, 12]
exact = sorted({(p, v, k, p * v // k) for p in P for v in V for k in n if (p * v) % k == 0 and p * v // k in T})
order = {"P": P, "V": V, "n": n, "T": T}
cand, passed, failed = gate_true(("P", "V", "n", "T"), order, exact)
out = {"exact": {"rows": len(exact), "unanimous": len(cand), "unanimous_violating": sum(not law(c) for c in cand),
                 "gate_true": len(passed), "gate_true_violating": sum(not law(c) for c in passed),
                 "refusals": dict(collections.Counter(failed.values()))}}
# Measured states: T read to 0.1 with a random reading error, as a laboratory table would be.
meas = sorted({(p, v, k, round(p * v / k + random.uniform(-0.05, 0.05), 1)) for p, v, k, _ in exact})
morder = {"P": P, "V": V, "n": n, "T": sorted({r[3] for r in meas})}
cand, passed, failed = gate_true(("P", "V", "n", "T"), morder, meas)
out["rounded"] = {"rows": len(meas), "unanimous": len(cand),
                  "unanimous_violating": sum(not law(c, 0.06 * c[2]) for c in cand),
                  "gate_true": len(passed), "gate_true_violating": sum(not law(c, 0.06 * c[2]) for c in passed),
                  "refusals": dict(collections.Counter(failed.values()))}
# The same rows coded uncertain, as a measured table should be.
s = spec(("P", "V", "n", "T"), morder, list(itertools.product(*morder.values()))[:0] + meas + sorted(passed), [])
s["rows"] = [{"cell": list(c), "source": "u"} for c in meas]
s["sources"]["u"] = {**s["sources"]["r"], "coding": "uncertain"}
dec = collections.Counter()
for c in sorted(passed)[:20]:
    r = B.evaluate(s, list(c)); dec[(r["decision"], r["binary"])] += 1
out["rounded_coded_uncertain"] = {str(k): v for k, v in dec.items()}
print(json.dumps(out, indent=1, default=str))
