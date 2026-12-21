"""Round 4, principle 4: the Planck-Einstein relation E = h f = hbar omega, and the factor 2 pi."""
import json, sys
ROOT = sys.argv[1]
sys.path.insert(0, ROOT)
from computational import question_preflight as Q, quantity_preflight as N
cached = Q._read(Q.ROOT); Q._read = lambda root: cached
C = {k: v[0] for k, v in N.PROFILES.items()}
def lit(v, unit, err=None, **domain):
    row = {"kind": "literal", "value": v, "unit": unit, "conventions": dict(C, **domain)}
    if err:
        row["absolute_error"] = err
    return row
def ask(v, t):
    try:
        r = Q.inspect_question({"contract": "quantity.compare", "facts": {"value": v, "threshold": t}})
        return [r["decision"], r["relation"], r["conflicts"], r["units"]]
    except ValueError as exc:
        return ["input_refused", str(exc)[:90]]
out = {"units": list(N.UNITS), "aliases": N.UNIT_ALIASES}
# One oscillation: f = 10 Hz, so omega = 2 pi f = 62.83185307... rad/s. Same physical state.
out["omega_in_s^-1_vs_f_in_Hz"] = ask(lit("62.8318530718", "s^-1", "1e-10"), lit("10", "Hz"))
out["omega_in_1/s_vs_f_in_Hz"] = ask(lit("62.8318530718", "1/s", "1e-10"), lit("10", "Hz"))
out["omega_in_rad/s"] = ask(lit("62.8318530718", "rad/s", "1e-10"), lit("10", "Hz"))
# The same oscillation stated twice as a cycle frequency is EQUAL, as it should be.
out["f_in_s^-1_vs_f_in_Hz"] = ask(lit("10", "s^-1"), lit("10", "Hz"))
# A decay rate (becquerel) is also s^-1. SI reserves Hz for periodic phenomena.
out["activity_in_Bq"] = ask(lit("10", "Bq"), lit("10", "Hz"))
# Torque in N m against an energy in J: same dimension, different quantities (SI: never J for torque).
out["torque_N_m_vs_energy_J"] = ask(lit("5", "N m"), lit("5", "J"))
# With the R3-1 domain conventions the caller can separate the kinds, if both sides declare them.
out["declared_kind_angular_vs_cycle"] = ask(lit("62.8318530718", "s^-1", "1e-10", frequency_kind="angular"),
                                            lit("10", "Hz", frequency_kind="cycle"))
out["declared_kind_one_sided"] = ask(lit("62.8318530718", "s^-1", "1e-10", frequency_kind="angular"),
                                     lit("10", "Hz"))
# The relation itself cannot be entered: h has unit J s, which is not accepted.
out["planck_constant_J_s"] = ask(lit("6.62607015e-34", "J s"), lit("6.62607015e-34", "J s"))
print(json.dumps(out, indent=1, default=str))
