"""Round 2, principle 4: the semiclassical Einstein equation and the primordial-field routes."""
import itertools, json, sys, collections, re
ROOT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/claude-0/s/274122499401/scratchpad/waud2"
sys.path.insert(0, ROOT)
from computational import question_preflight as Q, equation_scope as E
cached = Q._read(Q.ROOT); Q._read = lambda root: cached
out = {}
def sweep(key, expected):
    tally = collections.Counter(); bad = []
    wrong = {k: (not v if isinstance(v, bool) else ("+---" if v == "-+++" else 5)) for k, v in expected.items()}
    for choice in itertools.product(*[(None, expected[k], wrong[k]) for k in expected]):
        facts = {k: v for k, v in zip(expected, choice) if v is not None}
        r = Q.inspect_question({"contract": key, "facts": facts})
        conflict = any(facts.get(k) == wrong[k] for k in expected)
        if r["binary"] is not None or (r["decision"] == "REFUSED") != conflict:
            bad.append((facts, r["decision"]))
        tally[r["decision"]] += 1
    return {"assignments": sum(tally.values()), "tally": dict(tally), "mismatches": len(bad), "examples": bad[:2]}
for key, groups in E.REGISTERED.items():
    expected = {f: True for facts in groups.values() for f in facts}
    out[key] = sweep(key, expected)
for key, (_, _, _, expected) in E.GRAPH_SCOPES.items():
    out[key] = sweep(key, expected)
# Visibility: does the semiclassical trace name the established hypotheses of the framework?
r = Q.inspect_question({"contract": "eq.semiclassical.einstein", "facts": {}})
text = json.dumps(r, ensure_ascii=False)
out["semiclassical_assumptions"] = r["equation"]["assumptions"]
for term in ("Hadamard", "conservation", "conserved", "Bianchi", "Wald", "divergence", "nabla", "renormaliz",
             "counterterm", "self-consisten", "8\\\\pi G", "Lambda", "cosmological"):
    out[f"mentions {term}"] = len(re.findall(term, text, flags=re.I))
# The primordial routes: do traces expose their open obligations and sources?
for key in E.GRAPH_SCOPES:
    r = Q.inspect_question({"contract": key, "facts": {}})
    out[f"{key} related_tasks"] = len(r.get("related_tasks", []))
    out[f"{key} registry"] = r.get("registry")
    out[f"{key} decision"] = (r["decision"], r["binary"], r.get("reason"))
# Type and key probes.
probes = {}
for key, facts in (("eq.semiclassical.einstein", {"state_specified": 1}),
                   ("eq.semiclassical.einstein", {"state_specified": "true"}),
                   ("eq.semiclassical.einstein", {"hadamard_state": True}),
                   (E.WAVE, {"dimensions": 4.0}), (E.LOCAL, {"signature": "- + + +"}),
                   (E.LOCAL, {"positive_dimensionless_gamma": None})):
    try:
        r = Q.inspect_question({"contract": key, "facts": facts})
        probes[f"{key} {facts}"] = (r["decision"], r["binary"])
    except ValueError as exc:
        probes[f"{key} {facts}"] = ("input_refused", str(exc)[:70])
out["probes"] = probes
print(json.dumps(out, indent=1, default=str, ensure_ascii=False))
