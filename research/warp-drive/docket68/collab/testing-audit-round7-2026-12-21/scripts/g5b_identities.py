"""Round 7, principle 5, continued: the SI's own definitions of the named units (SI Brochure, 9th edition,
Table 4, the column "expressed in terms of other SI units"). Each pair is one unit by definition. The SI
separates none of these by kind, as it separates Hz from s^-1 or J from N m."""
import json, sys
ROOT = sys.argv[1]
sys.path.insert(0, ROOT)
from computational import quantity_preflight as N
PAIRS = [("W", "J/s"), ("W", "V A"), ("C", "A s"), ("V", "W/A"), ("ohm", "V/A"), ("S", "A/V"), ("F", "C/V"),
         ("Wb", "V s"), ("T", "Wb/m^2"), ("H", "Wb/A"), ("Pa", "N/m^2"), ("lx", "lm/m^2"), ("kat", "mol/s"),
         ("W ohm", "V^2"), ("W ohm/K^2", "V^2/K^2"), ("J", "W s"), ("J", "C V")]
# Pairs the SI keeps apart by kind, which must stay apart.
APART = [("J", "N m"), ("Hz", "s^-1"), ("Bq", "s^-1"), ("rad/s", "Hz"), ("Gy", "Sv"), ("J", "kg m^2/s^2"),
         ("degC", "K"), ("rad", "1")]
C = {k: v[0] for k, v in N.PROFILES.items()}
def same(a, b):
    """Through the comparison a caller makes: one unit when no unit conflict is reported."""
    try:
        r = N.compare({"value": {"kind": "literal", "value": "1", "unit": a, "conventions": dict(C)},
                       "threshold": {"kind": "literal", "value": "1", "unit": b, "conventions": dict(C)}}, {})
    except ValueError:
        return None
    return "unit" not in r["conflicts"]
out = {"identities_held": {f"{a} = {b}": same(a, b) for a, b in PAIRS},
       "kinds_kept_apart": {f"{a} | {b}": same(a, b) is False for a, b in APART}}
out["held"] = sum(v is True for v in out["identities_held"].values())
out["of"] = len(PAIRS)
print(json.dumps(out, indent=1))
