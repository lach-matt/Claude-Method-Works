"""Round 5, principle 1, continued: compound units. Can a quantity of a common derived kind be stated at all?"""
import json, sys
ROOT = sys.argv[1]
sys.path.insert(0, ROOT)
from computational import quantity_preflight as N
COMMON = {"area": "m^2", "volume": "m^3", "mass density": "kg/m^3", "momentum": "kg m/s", "action, h": "J s",
          "angular momentum": "kg m^2/s", "electric field": "V/m", "magnetic field strength": "A/m",
          "current density": "A/m^2", "molar mass": "kg/mol", "concentration": "mol/m^3", "entropy": "J/K",
          "specific heat capacity": "J/(kg K)", "thermal conductivity": "W/(m K)", "dynamic viscosity": "Pa s",
          "surface tension": "N/m", "irradiance": "W/m^2", "permittivity": "F/m", "permeability": "H/m",
          "the gravitational constant": "m^3/(kg s^2)", "angular acceleration": "rad/s^2",
          "charge density": "C/m^3", "kinematic viscosity": "m^2/s", "torque": "N m", "energy density": "J/m^3",
          "speed": "m/s", "acceleration": "m/s^2", "wavenumber": "m^-1"}
def stated(unit):
    try:
        return N._unit(unit)
    except ValueError:
        return None
out = {name: [unit, stated(unit)] for name, unit in COMMON.items()}
print(json.dumps({"stated": sum(v[1] is not None for v in out.values()), "of": len(out), "units": out}, indent=1))
