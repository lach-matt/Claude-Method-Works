"""Round 10, cross-cutting: does a rank encoding in the correct numeric order ever certify a violator that the
same values read as numbers would refuse? Each law is stated with integer values and again with the same
integers as strings in numeric order (ranked by the audited revision), over unevenly spaced value sets."""
import itertools, json
from common10 import B, gate_true
laws = {
    "z = x y": (lambda x, y: x * y),
    "z = x^2 + y": (lambda x, y: x * x + y),
    "z = x + y": (lambda x, y: x + y),
    "z = x^2 - y^2": (lambda x, y: x * x - y * y),
    "z = (x + y)^2": (lambda x, y: (x + y) ** 2),
}
sets = {"even": [0, 1, 2, 3, 4], "uneven": [1, 2, 4, 5, 9], "primes": [2, 3, 5, 7, 11]}
out = {}
for (lname, f), (sname, xs) in itertools.product(laws.items(), sets.items()):
    rows = [(x, y, f(x, y)) for x in xs for y in xs]
    zs = sorted({r[2] for r in rows})
    res = {}
    for enc, conv in (("value", lambda v: v), ("rank", str)):
        order = {"x": [conv(v) for v in xs], "y": [conv(v) for v in xs], "z": [conv(v) for v in zs]}
        held = rows[3::5]
        known = [tuple(conv(v) for v in r) for r in rows if r not in held]
        cand, passed, failed = gate_true(("x", "y", "z"), order, known, {"statistics_order": 2})
        back = lambda c: tuple(int(v) for v in c)
        res[enc] = {"gate_true": len(passed),
                    "violating": sum(f(*back(c)[:2]) != back(c)[2] for c in passed),
                    "held_recalled": sum(tuple(conv(v) for v in h) in passed for h in held)}
    out[f"{lname} over {sname}"] = res
summary = {"laws": len(out),
           "rank_worse": [k for k, v in out.items() if v["rank"]["violating"] > v["value"]["violating"]],
           "value_worse": [k for k, v in out.items() if v["value"]["violating"] > v["rank"]["violating"]],
           "violating_total": {e: sum(v[e]["violating"] for v in out.values()) for e in ("value", "rank")}}
print(json.dumps({"summary": summary, "laws": out}, indent=1))
