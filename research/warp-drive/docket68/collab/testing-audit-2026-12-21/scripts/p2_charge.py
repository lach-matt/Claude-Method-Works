"""Principle 2: conservation of electric charge, Q_parent = Q_1 + Q_2, on established decays."""
import itertools, collections, json
from common import B, spec, demanded

# Established two-body decays (parent -> 1 + 2), charges in units of e.
DECAYS = {
    "pi+ -> mu+ nu": (1, 1, 0), "pi- -> mu- nubar": (-1, -1, 0), "pi0 -> gamma gamma": (0, 0, 0),
    "K+ -> pi+ pi0": (1, 1, 0), "K- -> pi- pi0": (-1, -1, 0), "K0S -> pi+ pi-": (0, 1, -1),
    "Lambda -> p pi-": (0, 1, -1), "Lambda -> n pi0": (0, 0, 0), "Sigma+ -> p pi0": (1, 1, 0),
    "Sigma+ -> n pi+": (1, 0, 1), "Sigma- -> n pi-": (-1, 0, -1), "Xi- -> Lambda pi-": (-1, 0, -1),
    "Delta++ -> p pi+": (2, 1, 1), "Delta- -> n pi-": (-1, 0, -1), "Delta+ -> p pi0": (1, 1, 0),
    "Delta+ -> n pi+": (1, 0, 1), "Delta0 -> p pi-": (0, 1, -1), "Delta0 -> n pi0": (0, 0, 0),
    "W+ -> e+ nu": (1, 1, 0), "W- -> e- nubar": (-1, -1, 0), "Z -> e+ e-": (0, 1, -1),
    "Omega- -> Lambda K-": (-1, 0, -1), "Xi0 -> Lambda pi0": (0, 0, 0), "rho0 -> pi+ pi-": (0, 1, -1),
    "rho+ -> pi+ pi0": (1, 1, 0), "phi -> K+ K-": (0, 1, -1), "D+ -> K- ... (two-body K0bar pi+)": (1, 0, 1),
    "Sigma*++ (Delta++ -> p pi+ analogue)": (2, 1, 1), "D0 -> K- pi+": (0, -1, 1), "B+ -> D0bar pi+": (1, 0, 1),
}
rows = sorted(set(DECAYS.values()))
assert all(a == b + c for a, b, c in rows)
coords = ("parent", "first", "second")
order = {"parent": [-2, -1, 0, 1, 2], "first": [-1, 0, 1], "second": [-1, 0, 1]}
box = list(itertools.product(*order.values()))
lawful = [c for c in box if c[0] == c[1] + c[2]]
out = {"decays": len(DECAYS), "distinct_rows": len(rows), "box": len(box), "lawful": len(lawful),
       "unobserved_lawful": sorted(set(lawful) - set(rows))}
true_set, sets = demanded(coords, order, rows)
viol = {c for c in true_set if c[0] != c[1] + c[2]}
out["true_total"] = len(true_set)
out["true_violating"] = sorted(viol)
out["true_lawful"] = sorted(true_set - viol)
out["admits_violating_by_language"] = {l: len({c for c in sets[l] if c[0] != c[1] + c[2]}) for l in B.LANGUAGES}
# Full evaluator, combinatorial population, for every unobserved cell.
full = spec(coords, order, box, rows)
dec = collections.Counter()
for c in box:
    if c in set(rows):
        continue
    r = B.evaluate(full, list(c))
    lawful_c = c[0] == c[1] + c[2]
    dec[("lawful" if lawful_c else "violating", r["decision"], r["binary"])] += 1
out["evaluate_box"] = {str(k): v for k, v in sorted(dec.items())}
# Law-declared population: hold out each lawful row.
dec = collections.Counter(); falses = []
for c in lawful:
    others = [x for x in rows if x != c]
    r = B.evaluate(spec(coords, order, lawful, others), list(c))
    dec[(r["decision"], r["binary"], r.get("basis"))] += 1
    if r["binary"] is False: falses.append(c)
out["law_population_holdout"] = {str(k): v for k, v in dec.items()}
out["law_population_false"] = falses
# Charge conjugation Q -> -Q is an exact symmetry; reverse all three orders.
rev = {k: v[::-1] for k, v in order.items()}
t2, _ = demanded(coords, rev, rows)
out["true_set_changes_under_reversed_orders"] = len(true_set ^ t2)
conj = {tuple(-x for x in c) for c in true_set}
out["true_set_not_closed_under_C"] = sorted(true_set ^ conj)

# Four-body form a + b -> c + d, all charges in {-1,0,1}; rows = every lawful cell but one.
order4 = {k: [-1, 0, 1] for k in ("a", "b", "c", "d")}
box4 = list(itertools.product(*order4.values()))
law4 = [x for x in box4 if x[0] + x[1] == x[2] + x[3]]
t4, s4 = demanded(tuple(order4), order4, law4)
out["four_body"] = {"box": len(box4), "lawful": len(law4), "true_violating_from_all_lawful": len(t4),
                    "admits_violating_by_language": {l: len(s4[l] - set(law4)) for l in B.LANGUAGES},
                    "examples": sorted(t4)[:6]}
print(json.dumps(out, indent=1, default=str))
