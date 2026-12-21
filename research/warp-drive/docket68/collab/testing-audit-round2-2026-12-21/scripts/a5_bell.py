"""Round 2, principle 5: the Bell-CHSH bound |S| <= 2 and Tsirelson's 2*sqrt(2), through quantity.compare."""
import json, sys
from decimal import Decimal, getcontext
ROOT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/claude-0/s/274122499401/scratchpad/waud2"
sys.path.insert(0, ROOT)
from computational import question_preflight as Q, quantity_preflight as N
cached = Q._read(Q.ROOT); Q._read = lambda root: cached
bib = cached[3]
getcontext().prec = 50
tsirelson = (Decimal(2) * Decimal(2).sqrt())
C = {k: v[0] for k, v in N.PROFILES.items()}
def lit(v, err=None, conv=True):
    row = {"kind": "literal", "value": v, "unit": "1"}
    if err: row["absolute_error"] = err
    if conv: row["conventions"] = dict(C)
    return row
def meas(v, err, kind="standard", k=1, claim="claim.shift"):
    c = next(x for x in bib["claims"] if x["id"] == claim)
    row = {"kind": "measurement", "value": v, "unit": "1", "absolute_error": err, "error_kind": kind,
           "version": c["version"], "locator": c["locator"], "claim": claim, "conventions": dict(C)}
    if kind == "standard": row["coverage_factor"] = k
    return row
def ask(v, t):
    try:
        r = Q.inspect_question({"contract": "quantity.compare", "facts": {"value": v, "threshold": t}})
        return (r["decision"], r["relation"], r["conflicts"], r.get("coverage", {}).get("value"))
    except ValueError as exc:
        return ("input_refused", str(exc)[:80])
out = {"tsirelson_50_digits": str(tsirelson)}
T10 = f"{tsirelson:.10f}"
out["S=2 vs classical bound 2 (literals, no conventions)"] = ask(lit("2", conv=False), lit("2", conv=False))
out["Tsirelson exact 10-digit literal vs 2.8284271247"] = ask(lit(T10), lit("2.8284271247"))
out["Tsirelson bounded 1e-10 vs 2.8284271247"] = ask(lit(T10, "1e-10"), lit("2.8284271247"))
out["Tsirelson bounded vs 2.83"] = ask(lit(T10, "1e-10"), lit("2.83"))
# Aspect, Grangier and Roger 1982: S = 2.697 +- 0.015 (one standard deviation).
for k in (1, 3, 8, 9, 10):
    out[f"Aspect S, k={k}, vs Tsirelson (bounded)"] = ask(meas("2.697", "0.015", k=k), lit(T10, "1e-10"))
    out[f"Aspect S, k={k}, vs classical 2"] = ask(meas("2.697", "0.015", k=k), lit("2"))
out["Aspect S vs classical 2 without conventions on the bound"] = ask(meas("2.697", "0.015"), lit("2", conv=False))
out["claim used for the Aspect value"] = next(x for x in bib["claims"] if x["id"] == "claim.shift")["proposition"]
out["claims available"] = [c["id"] for c in bib["claims"]]
out["any claim accepts any dimensionless value"] = [ask(meas("2.697", "0.015", claim=c["id"]), lit("2"))[0]
                                                    for c in bib["claims"]]
out["negative S, |S| semantics"] = ask(meas("-2.697", "0.015"), lit("-2"))
out["exponent forms"] = [ask(lit(x, conv=False), lit("2.697", conv=False))[1] for x in ("2.697e0", "2697e-3", "0.2697E1")]
print(json.dumps(out, indent=1, default=str))
