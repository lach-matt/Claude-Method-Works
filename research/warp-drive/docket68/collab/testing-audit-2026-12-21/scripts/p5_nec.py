"""Principle 5a: the NEC through eq.nec and quantity.compare, on the Casimir stress tensor."""
import json, sys
from fractions import Fraction
from decimal import Decimal, getcontext
sys.path.insert(0, __import__("os").environ.get("AUDIT_ROOT", "/tmp/claude-0/s/274122499401/scratchpad/waud"))
from computational import question_preflight as Q
cached = Q._read(Q.ROOT); Q._read = lambda root: cached
out = {}
# eq.nec registered scope.
for name, facts in {"all declared": {"null_tangent": True, "matter_model_fixed": True, "sign_conventions_fixed": True},
                    "timelike k": {"null_tangent": False}, "none": {},
                    "unknown fact": {"null_tangent": True, "T_kk_nonnegative": True}}.items():
    try:
        r = Q.inspect_question({"contract": "eq.nec", "facts": facts})
        out["eq.nec " + name] = {k: r.get(k) for k in ("decision", "binary", "decision_scope", "reason", "claim_evaluation")}
    except ValueError as exc:
        out["eq.nec " + name] = ("input_refused", str(exc))

# Casimir, ideal plates, a = 1 micrometre: T_kk = rho + p_z = -pi^2 hbar c / (180 a^4) (Pa) for k normal.
getcontext().prec = 40
hbar_c = Decimal("3.16152677e-26")      # J m, hbar*c (CODATA 2018 to 9 digits)
pi2 = Decimal("9.869604401089358618834490999876151135314")
a4 = Decimal("1e-24")
tkk = -(pi2 * hbar_c) / (180 * a4)
val = f"{tkk:.10f}"
out["casimir_T_kk_Pa"] = val
def lit(v, unit="Pa", conv=None):
    row = {"kind": "literal", "value": v, "unit": unit}
    if conv is not None: row["conventions"] = conv
    return row
C1 = {"metric_signature": "-+++", "curvature_sign": "+", "stress_sign": "+", "index_order": "covariant", "G_normalization": "explicit"}
C2 = dict(C1, stress_sign="-")
cases = {
    "normal direction vs 0": (lit(val), lit("0")),
    "transverse direction (exactly 0) vs 0": (lit("0"), lit("0")),
    "-0 vs 0": (lit("-0"), lit("0")),
    "conventions on both, equal": (lit(val, conv=C1), lit("0", conv=C1)),
    "conventions differ in stress sign": (lit(val, conv=C1), lit("0", conv=C2)),
    "conventions on one side only": (lit(val, conv=C1), lit("0")),
    "conventions omitted on both": (lit(val), lit("0")),
    "same law, value in J/m^3": (lit(val, unit="J/m^3"), lit("0")),
    "Pa against J (dimension mismatch)": (lit(val), lit("0", unit="J")),
    "scientific notation": (lit("-1.7e-3"), lit("0")),
    "unicode minus": (lit("\u22120.0017"), lit("0")),
    "97 fractional digits": (lit("0." + "1" * 97), lit("0")),
    "1/3 truncated to 96 digits vs 0.333...": (lit("0." + "3" * 96), lit("0." + "3" * 95)),
}
res = {}
for name, (v, t) in cases.items():
    try:
        r = Q.inspect_question({"contract": "quantity.compare", "facts": {"value": v, "threshold": t}})
        res[name] = (r["decision"], r.get("relation"), r.get("conflicts"), r["binary"],
                     r.get("evidence_limits", {}).get("status"))
    except (ValueError, KeyError, TypeError) as exc:
        res[name] = ("input_refused", str(exc)[:90])
out["quantity_compare"] = res
# Measurement operand: needs a bibliography edition. Use the first pinned version that exists.
bib = cached[3]
pinned = [v for v in bib["versions"] if not (v["kind"] == "preprint" and v["revision"] is None)]
out["bibliography_versions"] = len(bib["versions"]); out["pinned_versions"] = len(pinned)
ver = pinned[0]["id"]
loc = next(l for l in bib["locations"] if l["version"] == ver)
def meas(v, err, unit="Pa", version=ver, locator=None, conv=C1):
    return {"kind": "measurement", "value": v, "unit": unit, "absolute_error": err,
            "version": version, "locator": locator or {"equation": "1"}, "conventions": conv}
mcases = {
    "1-sigma error, 1.5 sigma below zero": (meas("-0.0015", "0.001"), lit("0", conv=C1)),
    "error touching zero": (meas("-0.001", "0.001"), lit("0", conv=C1)),
    "two editions": (meas("-0.002", "0.0001"), meas("0", "0.0001", version=pinned[1]["id"])),
    "same edition both": (meas("-0.002", "0.0001"), meas("0", "0.0001")),
    "zero error": (meas("-0.002", "0"), lit("0", conv=C1)),
    "negative error": (meas("-0.002", "-0.1"), lit("0", conv=C1)),
}
res = {}
for name, (v, t) in mcases.items():
    try:
        r = Q.inspect_question({"contract": "quantity.compare", "facts": {"value": v, "threshold": t}})
        res[name] = (r["decision"], r.get("relation"), r.get("conflicts"), r["reason"])
    except (ValueError, KeyError, TypeError) as exc:
        res[name] = ("input_refused", str(exc)[:90])
out["measurement_cases"] = res
out["measurement_version_used"] = ver
print(json.dumps(out, indent=1, default=str, ensure_ascii=False))
