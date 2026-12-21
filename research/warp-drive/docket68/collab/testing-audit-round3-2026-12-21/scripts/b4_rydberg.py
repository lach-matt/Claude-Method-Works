"""Round 3, principle 4: the Rydberg formula for H-alpha, and the air/vacuum wavelength convention."""
import json, sys
from fractions import Fraction
ROOT = sys.argv[1]
sys.path.insert(0, ROOT)
from computational import question_preflight as Q, quantity_preflight as N
cached = Q._read(Q.ROOT); Q._read = lambda root: cached
C = {k: v[0] for k, v in N.PROFILES.items()}
R_H = Fraction("10967758.34")                 # m^-1, hydrogen Rydberg constant (reduced mass)
lam = 1 / (R_H * (Fraction(1, 4) - Fraction(1, 9)))
pred = f"{float(lam):.12e}"
def lit(v, unit="m", err=None, conv=True):
    row = {"kind": "literal", "value": v, "unit": unit}
    if err: row["absolute_error"] = err
    if conv: row["conventions"] = dict(C)
    return row
def ask(v, t):
    try:
        r = Q.inspect_question({"contract": "quantity.compare", "facts": {"value": v, "threshold": t}})
        return (r["decision"], r["relation"], r["conflicts"], r["units"])
    except ValueError as exc:
        return ("input_refused", str(exc)[:80])
out = {"rydberg_prediction_m": pred}
# NIST: H-alpha 656.4614 nm in vacuum, 656.279 nm in standard air (n ~ 1.000277).
out["prediction vs vacuum line"] = ask(lit(pred, err="1e-12"), lit("6.564614e-7", err="1e-13"))
out["prediction vs air line, same declared conventions"] = ask(lit(pred, err="1e-12"), lit("6.56279e-7", err="1e-13"))
out["vacuum vs air line, same quantity in two media"] = ask(lit("6.564614e-7", err="1e-13"), lit("6.56279e-7", err="1e-13"))
out["nanometres refused"] = ask(lit("656.4614", unit="nm"), lit("656.279", unit="nm"))
out["wavenumber unit"] = ask(lit("1.5233e6", unit="m^-1"), lit("1.5237e6", unit="m^-1"))
out["profile fields"] = list(N.PROFILES)
out["can a medium be declared"] = ask(dict(lit(pred, err="1e-12"), conventions=dict(C, medium="vacuum")),
                                      dict(lit("6.56279e-7", err="1e-13"), conventions=dict(C, medium="air")))
print(json.dumps(out, indent=1, default=str))
