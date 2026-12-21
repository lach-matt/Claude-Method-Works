"""Round 2, principle 3: electric-dipole selection rules, Laporte parity, and the m mirror."""
import itertools, json, collections
from common2 import B, spec, gate_true
L = [0, 1, 2, 3]
M = list(range(-3, 4))
box = [(l, m, l2, m2) for l, m, l2, m2 in itertools.product(L, M, L, M)]
states = lambda l, m: abs(m) <= l
e1 = [c for c in box if states(c[0], c[1]) and states(c[2], c[3]) and abs(c[0] - c[2]) == 1 and abs(c[1] - c[3]) <= 1]
valid_states = [c for c in box if states(c[0], c[1]) and states(c[2], c[3])]
order = {"l": L, "m": M, "l2": L, "m2": M}
out = {"box": len(box), "e1_transitions": len(e1), "state_pairs": len(valid_states)}
cand, passed, failed = gate_true(("l", "m", "l2", "m2"), order, e1)
viol = lambda c: not (states(c[0], c[1]) and states(c[2], c[3]) and abs(c[0] - c[2]) == 1 and abs(c[1] - c[3]) <= 1)
out["unanimous"] = len(cand); out["unanimous_violating"] = sum(viol(c) for c in cand)
out["gate_true"] = len(passed); out["gate_true_violating"] = sum(viol(c) for c in passed)
out["gate_refusals_by_check"] = dict(collections.Counter(failed.values()))
out["laporte_violations_refused_by"] = dict(collections.Counter(failed[c] for c in failed if (c[0] - c[2]) % 2 == 0))
# Held out: does the binding recover each allowed transition, and is it mirror-symmetric with m free?
held = collections.Counter(); per = {}
for c in e1[::6]:
    others = [x for x in e1 if x != c]
    r = B.evaluate(spec(("l", "m", "l2", "m2"), order, e1, others, None, ["m", "m2"]), list(c))
    per[c] = (r["decision"], r["binary"]); held[per[c]] += 1
out["held_out_sample"] = {str(k): v for k, v in held.items()}
out["held_out_sample_size"] = len(per)
mir = {c: per[c] for c in per}
out["mirror_pairs_in_sample_differ"] = sum(mir[c] != mir[(c[0], -c[1], c[2], -c[3])]
                                          for c in mir if (c[0], -c[1], c[2], -c[3]) in mir)
print(json.dumps(out, indent=1, default=str))
