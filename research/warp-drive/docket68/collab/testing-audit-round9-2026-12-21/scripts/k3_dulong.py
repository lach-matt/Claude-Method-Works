"""Round 9, principle 3: the Dulong-Petit law, C_m = 3R = 24.943 J/(mol K), against copper's measured molar
heat capacity at 298 K, 24.44 J/(mol K), with the units spelled in the forms a reader meets."""
import json, sys
ROOT = sys.argv[1]
sys.path.insert(0, ROOT)
from computational import question_preflight as Q, quantity_preflight as N
cached = Q._read(Q.ROOT); Q._read = lambda root: cached
C = {k: v[0] for k, v in N.PROFILES.items()}
def lit(v, unit, err=None):
    row = {"kind": "literal", "value": v, "unit": unit, "conventions": dict(C)}
    if err:
        row["absolute_error"] = err
    return row
def ask(a, b):
    try:
        r = Q.inspect_question({"contract": "quantity.compare", "facts": {"value": a, "threshold": b}})
        return [r["decision"], r["relation"], r["conflicts"]]
    except ValueError as exc:
        return ["input_refused", str(exc)[:80]]
three_r = lit("24.943", "J/(mol K)", "0.001")
out = {}
for unit in ("J/(mol K)", "J mol^-1 K^-1", "J K^-1 mol^-1", "W s/(mol K)", "kg m^2/(s^2 mol K)", "J/mol/K"):
    out[f"copper 24.44 {unit}"] = ask(lit("24.44", unit, "0.01"), three_r)
print(json.dumps(out, indent=1, default=str))
