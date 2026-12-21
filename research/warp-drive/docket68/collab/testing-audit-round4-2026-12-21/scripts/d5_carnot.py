"""Round 4, principle 5: Carnot's theorem, eta <= 1 - Tc/Th, with exact and bounded inputs."""
import json, sys
ROOT = sys.argv[1]
sys.path.insert(0, ROOT)
from fractions import Fraction
from computational import question_preflight as Q, quantity_preflight as N
cached = Q._read(Q.ROOT); Q._read = lambda root: cached
C = {k: v[0] for k, v in N.PROFILES.items()}
def lit(v, unit="1", err=None, conv=False, **domain):
    row = {"kind": "literal", "value": v, "unit": unit}
    if err:
        row["absolute_error"] = err
    if conv or domain:
        row["conventions"] = dict(C, **domain)
    return row
def ask(v, t):
    try:
        r = Q.inspect_question({"contract": "quantity.compare", "facts": {"value": v, "threshold": t}})
        return [r["decision"], r["relation"], r["conflicts"], r["intervals"]]
    except ValueError as exc:
        return ["input_refused", str(exc)[:90]]
out = {"carnot_500_300": str(1 - Fraction(300, 500)), "carnot_600_400": str(1 - Fraction(400, 600))}
out["engine_above_bound"] = ask(lit("0.42", err="0.01"), lit("0.4"))
out["engine_below_bound"] = ask(lit("0.35", err="0.01"), lit("0.4"))
out["reversible_equal"] = ask(lit("0.4"), lit("0.40"))
out["touching_interval"] = ask(lit("0.39", err="0.01"), lit("0.4"))
out["overlapping_interval"] = ask(lit("0.395", err="0.01"), lit("0.4"))
# 1/3 has no finite decimal: a bounded literal must enclose it. A too-tight bound is the caller's error.
out["one_third_enclosed"] = ask(lit("0.3333333", err="0.0000001"), lit("0.3333334"))
out["one_third_truncated_exact"] = ask(lit("0.3333333"), lit("0.3333334"))
# Temperatures: kelvin only; Celsius is not converted.
out["kelvin_vs_kelvin"] = ask(lit("300", "K", conv=True), lit("299.15", "K", conv=True))
out["celsius_refused"] = ask(lit("26.85", "degC", conv=True), lit("300", "K", conv=True))
out["scale_declared_one_sided"] = ask(lit("300", "K", temperature_scale="its-90"), lit("300", "K", conv=True))
out["scale_declared_different"] = ask(lit("300", "K", temperature_scale="its-90"),
                                      lit("300", "K", temperature_scale="ipts-68"))
# A dimensionless efficiency with conventions on one side only.
out["efficiency_one_sided_conventions"] = ask(lit("0.42", err="0.01", conv=True), lit("0.4"))
# Large exponents stay exact.
out["exponent_999"] = ask(lit("1e999"), lit("1e998"))
out["exponent_-999"] = ask(lit("1e-999"), lit("0"))
print(json.dumps(out, indent=1, default=str))
