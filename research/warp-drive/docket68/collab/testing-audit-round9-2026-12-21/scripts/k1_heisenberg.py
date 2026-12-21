"""Round 9, principle 1: Heisenberg's uncertainty principle, sigma_x sigma_p >= hbar / 2.

hbar / 2 = 5.272859e-35 J s (hbar = h / 2 pi, h exact since 2019), compared with products sigma_x sigma_p
written as a physicist would: in J s, and in kg m^2/s, which is momentum times length."""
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
        return [r["decision"], r["relation"], r["conflicts"], r["units"]]
    except ValueError as exc:
        return ["input_refused", str(exc)[:80]]
half_hbar = lit("5.272859e-35", "J s", "1e-41")
out = {}
for unit in ("J s", "s J", "kg m^2/s", "kg m^2 s^-1", "N m s", "W s^2"):
    out[f"product 1.0e-34 {unit} vs hbar/2 J s"] = ask(lit("1.0e-34", unit), half_hbar)
out["product below the bound, J s"] = ask(lit("4.0e-35", "J s"), half_hbar)
out["minimum-uncertainty state, J s"] = ask(lit("5.272859e-35", "J s", "1e-41"), half_hbar)
print(json.dumps(out, indent=1, default=str))
