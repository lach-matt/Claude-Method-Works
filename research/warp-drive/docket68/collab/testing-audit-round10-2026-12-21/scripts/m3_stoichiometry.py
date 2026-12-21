"""Round 10, principle 3: conservation of atoms (Lavoisier) in balanced equations. Each coordinate is a
stoichiometric coefficient, and every element balances.
  - Methane burning, a CH4 + b O2 -> c CO2 + d H2O: one-dimensional solutions k(1, 2, 1, 2).
  - Hydrogen and oxygen to water and hydrogen peroxide, a H2 + b O2 -> c H2O + d H2O2: two-dimensional
    solutions u(2, 1, 2, 0) + v(1, 1, 0, 1)."""
import itertools, json
from common10 import B, spec, gate_true, census
def run(name, coords, order, balanced, rows):
    box = list(itertools.product(*order.values()))
    lawful = [c for c in box if balanced(c)]
    cand, passed, failed = gate_true(coords, order, rows)
    held = [c for c in lawful if c not in rows and any(c)]
    return {"box": len(box), "lawful": len(lawful), "rows": len(rows), "unanimous": len(cand),
            "gate_true": sorted(passed), "gate_true_violating": sorted(c for c in passed if not balanced(c)),
            "lawful_recalled": sum(c in passed for c in held), "lawful_unobserved": len(held),
            "refusals": {k: list(failed.values()).count(k) for k in set(failed.values())}}
out = {}
R = list(range(0, 9))
methane = lambda t: t[0] == t[2] and 4 * t[0] == 2 * t[3] and 2 * t[1] == 2 * t[2] + t[3]
order = {"CH4": R[:5], "O2": R, "CO2": R[:5], "H2O": R}
out["methane"] = run("methane", tuple(order), order, methane, [(0, 0, 0, 0), (1, 2, 1, 2), (2, 4, 2, 4)])
out["methane_one_row"] = run("methane", tuple(order), order, methane, [(0, 0, 0, 0), (1, 2, 1, 2)])
# The midpoint k = 1 between k = 0 and k = 2: its values 1 occur in no row, only in the population.
mid = B.evaluate(spec(tuple(order), order, list(itertools.product(*order.values())), [(0, 0, 0, 0), (2, 4, 2, 4)]),
                 [1, 2, 1, 2])
out["methane_midpoint"] = [mid["decision"], mid["binary"], str(mid.get("reason"))[:200]]
peroxide = lambda t: 2 * t[0] == 2 * t[2] + 2 * t[3] and 2 * t[1] == t[2] + 2 * t[3]
order = {"H2": R[:7], "O2": R[:5], "H2O": R[:7], "H2O2": R[:5]}
basis = [(0, 0, 0, 0), (2, 1, 2, 0), (1, 1, 0, 1), (3, 2, 2, 1), (4, 2, 4, 0), (2, 2, 0, 2)]
out["peroxide"] = run("peroxide", tuple(order), order, peroxide, basis)
out["peroxide_held_out"] = census(tuple(order), order, basis, [(3, 2, 2, 1), (2, 2, 0, 2)],
                                  population=[c for c in itertools.product(*order.values())
                                              if sum(c) <= 10])
print(json.dumps(out, indent=1, default=str))
