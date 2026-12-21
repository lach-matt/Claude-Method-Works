"""Round 8, principle 5: Hardy-Weinberg equilibrium. With allele frequencies p and q = 1 - p, the genotype
frequencies are AA = p^2, Aa = 2pq and aa = q^2: they sum to 1, and Aa^2 = 4 AA aa. The rows are the
equilibrium triples for p in steps of 0.1, as decimals; the box is every triple of those values."""
import itertools, json, collections
from fractions import Fraction
from common8 import B, spec, gate_true
ps = [Fraction(k, 10) for k in range(0, 11)]
triples = sorted({(p * p, 2 * p * (1 - p), (1 - p) ** 2) for p in ps})
vals = lambda i: sorted({t[i] for t in triples})
as_float = lambda x: float(x)
order = {name: [as_float(v) for v in vals(i)] for i, name in enumerate(("AA", "Aa", "aa"))}
box = list(itertools.product(*order.values()))
q = lambda x: Fraction(str(x))
law = lambda c: q(c[0]) + q(c[1]) + q(c[2]) == 1 and q(c[1]) ** 2 == 4 * q(c[0]) * q(c[2])
rows = [tuple(as_float(x) for x in t) for t in triples]
out = {"box": len(box), "rows": len(rows), "rows_lawful_read_as_decimals": all(law(r) for r in rows)}
cand, passed, failed = gate_true(tuple(order), order, rows)
out["gate"] = {"unanimous": len(cand), "unanimous_violating": sum(not law(c) for c in cand),
               "gate_true": len(passed), "gate_true_violating": sum(not law(c) for c in passed),
               "refusals": dict(collections.Counter(failed.values()))}
print(json.dumps(out, indent=1, default=str))
