"""Round 4, principle 3: the Cauchy-Schwarz inequality (u.v)^2 <= |u|^2 |v|^2, for integer vectors in Z^2."""
import itertools, json, collections, math
from common4 import B, spec, gate_true
R = range(-2, 3)
vecs = list(itertools.product(R, R))
# Each row is (u.v, |u|^2, |v|^2) for some pair of integer vectors: the realisable triples.
real = sorted({(u[0] * v[0] + u[1] * v[1], u[0] ** 2 + u[1] ** 2, v[0] ** 2 + v[1] ** 2) for u in vecs for v in vecs})
X = list(range(-8, 9)); Y = list(range(0, 9))
order = {"dot": X, "uu": Y, "vv": Y}
box = list(itertools.product(X, Y, Y))
def cs(t):
    return t[0] ** 2 <= t[1] * t[2]
realset = set(real)
out = {"box": len(box), "realisable": len(real), "cs_holds_in_box": sum(map(cs, box))}
cand, passed, failed = gate_true(tuple(order), order, real)
out["all_rows"] = {"unanimous": len(cand), "unanimous_cs_violating": sum(not cs(c) for c in cand),
                   "gate_true": len(passed), "gate_true_cs_violating": sum(not cs(c) for c in passed),
                   "gate_true_not_realisable": sorted(c for c in passed if c not in realset),
                   "refusals": dict(collections.Counter(failed.values()))}
# The Lagrange identity in Z^2: |u|^2 |v|^2 - (u.v)^2 = (u x v)^2 must be a perfect square.
square = lambda n: n >= 0 and math.isqrt(n) ** 2 == n
out["all_rows"]["gate_true_violating_lagrange"] = sum(not square(c[1] * c[2] - c[0] ** 2) for c in passed)
# Every unanimous violator, and every 20th other C-S violator, asked directly against all rows.
dec = collections.Counter()
violators = [c for c in box if not cs(c)]
for c in sorted(set(violators[::20]) | (set(cand) & set(violators))):
    if True:
        r = B.evaluate(spec(tuple(order), order, box, real), list(c))
        dec[(r["decision"], r["binary"])] += 1
out["violators_asked"] = {str(k): v for k, v in dec.items()}
# Held out realisable triples: decision census, and whether any is answered false.
dec = collections.Counter(); false_on_real = []
for c in real:
    r = B.evaluate(spec(tuple(order), order, box, [x for x in real if x != c]), list(c))
    dec[(r["decision"], r["binary"])] += 1
    if r["binary"] is False:
        false_on_real.append(c)
out["held_out_realisable"] = {"decisions": {str(k): v for k, v in dec.items()}, "false": false_on_real}
print(json.dumps(out, indent=1, default=str))
