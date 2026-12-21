"""Round 4, principle 2: the triangle inequality, c <= a + b for every side. A test of false answers."""
import itertools, json, collections, multiprocessing
from common4 import B, spec, gate_true
L = list(range(0, 7))
order = {"a": L, "b": L, "c": L}
box = list(itertools.product(L, L, L))
def law(t):
    a, b, c = t
    return a <= b + c and b <= a + c and c <= a + b
lawful = [t for t in box if law(t)]
strict = [t for t in lawful if t[0] < t[1] + t[2] and t[1] < t[0] + t[2] and t[2] < t[0] + t[1]]
small = [t for t in lawful if sum(t) <= 8]
ROWS = {"all": lawful, "small": small, "strict": strict}
def ask(job):
    rows, cell, held = job
    rows = [x for x in ROWS[rows] if x != cell] if held else ROWS[rows]
    r = B.evaluate(spec(tuple(order), order, box, rows), list(cell))
    return cell, r["decision"], r["binary"]
def census(results):
    dec = collections.Counter((law(c), d, b) for c, d, b in results)
    wrong = sorted(c for c, d, b in results if (b is True and not law(c)) or (b is False and law(c)))
    return {"decisions": {f"lawful={k[0]} {k[1]} {k[2]}": v for k, v in sorted(dec.items(), key=str)},
            "wrong_count": len(wrong), "wrong": wrong[:10]}
if __name__ == "__main__":
    out = {"box": len(box), "lawful": len(lawful), "strict": len(strict), "degenerate": len(lawful) - len(strict)}
    cand, passed, failed = gate_true(tuple(order), order, lawful)
    out["all_lawful_rows"] = {"unanimous": len(cand), "gate_true": len(passed)}
    jobs = {"unlawful_vs_all_rows": [("all", c, False) for c in box if not law(c)],
            "lawful_held_out": [("all", c, True) for c in lawful],
            "from_perimeter_8": [("small", c, False) for c in box if sum(c) > 8],
            "degenerate_from_strict_rows": [("strict", c, False) for c in lawful if c not in strict]}
    with multiprocessing.Pool(3) as pool:
        for name, js in jobs.items():
            out[name] = dict(census(pool.map(ask, js)), asked=len(js))
    out["from_perimeter_8"]["rows"] = len(small)
    print(json.dumps(out, indent=1, default=str))
