"""Round 3, principle 5: Natario's theorem, a divergence-free shift gives zero Eulerian expansion."""
import itertools, json, sys, re, collections
ROOT = sys.argv[1]
sys.path.insert(0, ROOT)
from computational import question_preflight as Q
cached = Q._read(Q.ROOT); Q._read = lambda root: cached
out = {}
r = Q.inspect_question({"contract": Q.NATARIO, "facts": {}})
text = json.dumps(r, ensure_ascii=False)
out["decision"] = (r["decision"], r["binary"], r["decision_scope"])
out["natario_requirements"] = [(q["id"], q["check"], q.get("condition", "")[:90]) for q in r["contracts"][1]["requirements"]]
for term in ("divergence", "lapse", "flat", "Eulerian", "shift", "zero expansion", "theta", "null"):
    out[f"mentions {term}"] = len(re.findall(term, text, flags=re.I))
out["proposition_citations"] = [s["support"]["proposition"] for s in r["contracts"][1].get("sources", [])]
out["allowed_facts"] = sorted(Q.FACTS)
for name, facts in {"divergence-free shift": {"divergence_free_shift": True},
                    "unit lapse": {"unit_lapse": True}}.items():
    try:
        Q.inspect_question({"contract": Q.NATARIO, "facts": facts}); out[f"declare {name}"] = "accepted"
    except ValueError as exc:
        out[f"declare {name}"] = "refused: " + str(exc)[:60]
# The claim graph node and its frontier task.
node = r["contracts"][1]["graph_node"]
out["graph_node"] = {k: node.get(k) for k in ("id", "status", "type")}
out["evidence_status"] = r["evidence_limits"]["status"]
out["unchecked_assumptions"] = r["evidence_limits"]["unchecked_assumptions"]
print(json.dumps(out, indent=1, default=str, ensure_ascii=False))
