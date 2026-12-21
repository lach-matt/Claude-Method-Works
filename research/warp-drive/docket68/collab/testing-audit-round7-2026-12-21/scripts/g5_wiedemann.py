"""Round 7, principle 5: the Wiedemann-Franz law, kappa / (sigma T) = L, with the Lorenz number
L = (pi^2 / 3)(k_B / e)^2 = 2.44e-8. L is quoted in W ohm/K^2 and in V^2/K^2, which are one unit by the
SI's own identities (W = V A, ohm = V / A). The kappa, sigma and T of a metal give L's unit as
(W/(m K)) / ((S/m) K)."""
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
out = {}
for unit in ("W ohm/K^2", "W ohm K^-2", "V^2/K^2", "V^2 K^-2", "W/(S K^2)", "J ohm/(s K^2)"):
    out[f"L in {unit} vs L in W ohm/K^2"] = ask(lit("2.44e-8", unit, "1e-10"), lit("2.443e-8", "W ohm/K^2"))
# Copper at 293 K: kappa = 401 W/(m K), sigma = 5.96e7 S/m. kappa/(sigma T) = 2.296e-8 (W/(m K))/(S/m K).
out["copper vs L, same spelling"] = ask(lit("2.296e-8", "W ohm/K^2", "1e-11"), lit("2.443e-8", "W ohm/K^2"))
print(json.dumps(out, indent=1, default=str))
