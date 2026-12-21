"""Principle 4: every fact assignment for every Raychaudhuri chain, plus type and contradiction probes."""
import itertools, collections, json, sys, time
sys.path.insert(0, __import__("os").environ.get("AUDIT_ROOT", "/tmp/claude-0/s/274122499401/scratchpad/waud"))
from computational import question_preflight as Q
cached = Q._read(Q.ROOT)
Q._read = lambda root: cached
BASEF = {"dimensions": (4, 5), "levi_civita": (True, False), "null_tangent": (True, False),
         "geodesic": (True, False), "affine": (True, False)}
SCAL = {k: (True, False) for k in ("twist_zero", "twist_included_in_q", "shear_zero", "shear_included_in_q")}
out = {}
for chain in Q.CHAINS:
    keys = dict(BASEF, **(SCAL if Q.SCALAR in Q.CHAINS[chain] else {}))
    tally = collections.Counter(); bad = []
    t = time.time()
    for choice in itertools.product(*[(None,) + v for v in keys.values()]):
        facts = {k: v for k, v in zip(keys, choice) if v is not None}
        try:
            r = Q.inspect_question({"contract": chain, "facts": facts})
        except ValueError as exc:
            tally[("input_refused", str(exc)[:60])] += 1
            continue
        expect_conflict = any(facts.get(k) not in (None, Q.FACTS[k]) for k in Q.FACTS)
        if r["binary"] is not None:
            bad.append(("binary", facts))
        if (r["decision"] == "REFUSED") != (expect_conflict or bool(
                Q.SCALAR in Q.CHAINS[chain] and any(
                    facts.get(t + "_zero") is False and facts.get(t + "_included_in_q") is False
                    for t in ("twist", "shear")))):
            bad.append(("decision", facts, r["decision"], r["conflicts"]))
        tally[(r["decision"], r["decision_scope"])] += 1
    out[chain] = {"assignments": sum(tally.values()), "tally": {str(k): v for k, v in tally.items()},
                  "mismatches": len(bad), "examples": bad[:3], "seconds": round(time.time() - t, 1)}

# Type and value probes on the base chain.
probes = {"dimensions 4.0": {"dimensions": 4.0}, "dimensions True": {"dimensions": True},
          "dimensions '4'": {"dimensions": "4"}, "affine 1": {"affine": 1},
          "dimensions 3": {"dimensions": 3}, "dimensions -4": {"dimensions": -4},
          "dimensions 10**100": {"dimensions": 10 ** 100},
          "unknown fact nec": {"nec": True}, "unknown fact theta0": {"theta0_negative": True},
          "twist on base chain": {"twist_zero": True},
          "null_tangent false, affine true": {"null_tangent": False, "affine": True},
          "levi_civita false only": {"levi_civita": False}}
pr = {}
for name, facts in probes.items():
    try:
        r = Q.inspect_question({"contract": Q.BASE, "facts": facts})
        pr[name] = (r["decision"], r["conflicts"], r["binary"])
    except ValueError as exc:
        pr[name] = ("input_refused", str(exc))
out["probes"] = pr
# Contract keys outside the registry, and quantity.compare routed through the same entry.
for key in ("claim.focusing.Raychaudhuri", " claim.focusing.raychaudhuri", "eq.raychaudhuri.null"):
    try:
        r = Q.inspect_question({"contract": key, "facts": {}})
        out[f"contract {key!r}"] = (r.get("decision"), r.get("decision_scope"), r["binary"])
    except ValueError as exc:
        out[f"contract {key!r}"] = ("input_refused", str(exc))
print(json.dumps(out, indent=1, default=str))
