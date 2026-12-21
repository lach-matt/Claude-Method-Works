"""Round 5, principle 5: the weak equivalence principle, eta = 0, against MICROSCOPE's final result through the
measurement path. The claim record is an audit fixture added to a copy of the bibliography in memory; the
committed bibliography states no quantity.

MICROSCOPE (Touboul et al., Phys. Rev. Lett. 129, 121102, 2022): eta(Ti, Pt) = [-1.5 +- 2.3 (stat)
+- 1.5 (syst)] x 10^-15 at one standard deviation. Combined in quadrature: 2.7 x 10^-15."""
import json, sys
from copy import deepcopy
ROOT = sys.argv[1]
sys.path.insert(0, ROOT)
from computational import question_preflight as Q, quantity_preflight as N
bib = deepcopy(Q._read(Q.ROOT)[3])
C = {k: v[0] for k, v in N.PROFILES.items()}
bib["works"].append({"id": "source.microscope2022", "identifier": "doi:10.1103/PhysRevLett.129.121102",
                     "title": "MICROSCOPE Mission: Final Results of the Test of the Equivalence Principle",
                     "authors": ["Pierre Touboul"], "year": 2022, "publisher": "American Physical Society",
                     "markdown_anchor": "microscope2022"})
bib["versions"].append({"id": "version.source.microscope2022", "work": "source.microscope2022",
                        "kind": "version_of_record", "revision": None,
                        "identifier": "doi:10.1103/PhysRevLett.129.121102", "submitted_month": None,
                        "issued_on": "2022-09-14"})
QTY = {"name": "eotvos_ti_pt", "value": "-1.5e-15", "unit": "1", "absolute_error": "2.7e-15",
       "error_kind": "standard", "coverage_factor": 1}
bib["claims"].append({"id": "claim.eotvos", "work": "source.microscope2022",
                      "version": "version.source.microscope2022",
                      "proposition": "The final Eotvos parameter for titanium and platinum.",
                      "locator": {"page": 1}, "support_ref": "audit fixture", "state": "EXTRACTED",
                      "edition_resolved": True, "quantity": dict(QTY)})
def measured(**change):
    row = {"kind": "measurement", "value": QTY["value"], "unit": "1", "absolute_error": QTY["absolute_error"],
           "error_kind": "standard", "coverage_factor": 1, "version": "version.source.microscope2022",
           "locator": {"page": 1}, "claim": "claim.eotvos", "quantity": "eotvos_ti_pt", "conventions": dict(C)}
    row.update(change)
    return {k: v for k, v in row.items() if v is not None}
def zero(value="0"):
    return {"kind": "literal", "value": value, "unit": "1", "conventions": dict(C)}
def ask(a, b, data=bib):
    try:
        r = N.compare({"value": a, "threshold": b}, data)
        return [r["decision"], r["relation"], r["conflicts"], r["intervals"]["value"],
                r["evidence_limits"]["measurement_attribution"]]
    except ValueError as exc:
        return ["input_refused", str(exc)[:90]]
out = {}
out["eta_vs_zero"] = ask(measured(), zero())
out["eta_vs_zero_reversed"] = ask(zero(), measured())
out["eta_vs_1e-14"] = ask(measured(), zero("1e-14"))
out["eta_vs_-1e-14"] = ask(measured(), zero("-1e-14"))
out["coverage_2_not_stated"] = ask(measured(coverage_factor=2), zero())
out["value_respelled"] = ask(measured(value="-0.0000000000000015"), zero())
out["stat_only_not_stated"] = ask(measured(absolute_error="2.3e-15"), zero())
out["two_error_components"] = ask(measured(absolute_error=["2.3e-15", "1.5e-15"]), zero())
out["wrong_locator"] = ask(measured(locator={"page": 2}), zero())
out["bound_kind_not_stated"] = ask(measured(error_kind="bound", **{"coverage_factor": None}), zero())
bare = deepcopy(bib)
bare["claims"][-1].pop("quantity")
out["claim_without_quantity"] = ask(measured(), zero(), bare)
noticed = deepcopy(bib)
noticed["notices"] = list(noticed.get("notices") or []) + [{"target": "source.microscope2022", "kind": "erratum"}]
try:
    out["source_notice"] = ask(measured(), zero(), noticed)
except Exception as exc:
    out["source_notice"] = "error: " + str(exc)[:90]
print(json.dumps(out, indent=1, default=str))
