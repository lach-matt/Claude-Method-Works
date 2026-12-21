"""Round 5, principle 1: dimensional homogeneity (Fourier; Buckingham). Units of different dimension never
compare, and the SI's coherent derived units with special names can be stated."""
import json, sys
ROOT = sys.argv[1]
sys.path.insert(0, ROOT)
from computational import question_preflight as Q, quantity_preflight as N
cached = Q._read(Q.ROOT); Q._read = lambda root: cached
C = {k: v[0] for k, v in N.PROFILES.items()}
def lit(v, unit):
    return {"kind": "literal", "value": v, "unit": unit, "conventions": dict(C)}
def ask(a, b):
    try:
        r = Q.inspect_question({"contract": "quantity.compare", "facts": {"value": a, "threshold": b}})
        return [r["decision"], r["relation"], r["conflicts"]]
    except ValueError as exc:
        return ["input_refused", str(exc)[:70]]
# SI Brochure, 9th edition, Table 4: the 22 coherent derived units with special names, and the base units.
SPECIAL = {"rad": "plane angle", "sr": "solid angle", "Hz": "frequency", "N": "force", "Pa": "pressure",
           "J": "energy", "W": "power", "C": "electric charge", "V": "electric potential difference",
           "F": "capacitance", "ohm": "electric resistance", "S": "electric conductance", "Wb": "magnetic flux",
           "T": "magnetic flux density", "H": "inductance", "degC": "Celsius temperature",
           "lm": "luminous flux", "lx": "illuminance", "Bq": "activity", "Gy": "absorbed dose",
           "Sv": "dose equivalent", "kat": "catalytic activity"}
BASE = ["m", "s", "kg", "K", "A", "mol", "cd"]
out = {"accepted_units": list(N.UNITS), "aliases": N.UNIT_ALIASES}
out["special_names"] = {u: [SPECIAL[u], ask(lit("1", u), lit("1", u))[0]] for u in SPECIAL}
out["special_names_accepted"] = sum(v[1] != "input_refused" for v in out["special_names"].values())
out["base_units_accepted"] = sum(ask(lit("1", u), lit("1", u))[0] != "input_refused" for u in BASE)
# Different dimensions: refused as a unit conflict, never decided.
pairs = [("J", "Pa"), ("m", "s"), ("kg", "m"), ("K", "J"), ("Hz", "m^-1"), ("m/s", "m/s^2"), ("1", "m"),
         ("A", "mol"), ("Pa", "J/m^3")]
out["cross_dimension"] = {f"{a} vs {b}": ask(lit("1", a), lit("1", b)) for a, b in pairs}
# Base-unit spellings of named units.
for unit in ("kg m/s^2", "kg m s^-2", "J/s", "A s", "W/A", "kg m^2 s^-2", "N/m^2"):
    out.setdefault("base_spellings", {})[unit] = ask(lit("1", unit), lit("1", unit))[0]
print(json.dumps(out, indent=1, default=str))
