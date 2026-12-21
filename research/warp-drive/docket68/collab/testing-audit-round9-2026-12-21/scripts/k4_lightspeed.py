"""Round 9, principle 4: the invariance of the speed of light. Since 1983 c = 299792458 m/s exactly. A
measured value, here a fixture claim stated in m/s with the measurement given as m s^-1, must be attributed,
and compared with the exact c."""
import json, sys
from copy import deepcopy
ROOT = sys.argv[1]
sys.path.insert(0, ROOT)
from computational import question_preflight as Q, quantity_preflight as N
bib = deepcopy(Q._read(Q.ROOT)[3])
C = {k: v[0] for k, v in N.PROFILES.items()}
bib["works"].append({"id": "source.fixture.c", "identifier": "doi:10.0000/fixture", "title": "Audit fixture",
                     "authors": ["Audit"], "year": 1972, "publisher": None, "markdown_anchor": "fixture-c"})
bib["versions"].append({"id": "version.fixture.c", "work": "source.fixture.c", "kind": "version_of_record",
                        "revision": None, "identifier": "doi:10.0000/fixture", "submitted_month": None,
                        "issued_on": "1972-11-01"})
bib["claims"].append({"id": "claim.fixture.c", "work": "source.fixture.c", "version": "version.fixture.c",
                      "proposition": "A synthetic laser measurement of c.", "locator": {"page": 1},
                      "support_ref": "audit fixture", "state": "EXTRACTED", "edition_resolved": True,
                      "quantity": {"name": "c", "value": "299792456.2", "unit": "m/s", "absolute_error": "1.1",
                                   "error_kind": "standard", "coverage_factor": 1}})
def measured(unit, **change):
    row = {"kind": "measurement", "value": "299792456.2", "unit": unit, "absolute_error": "1.1",
           "error_kind": "standard", "coverage_factor": 1, "version": "version.fixture.c", "locator": {"page": 1},
           "claim": "claim.fixture.c", "quantity": "c", "conventions": dict(C)}
    row.update(change)
    return row
exact_c = {"kind": "literal", "value": "299792458", "unit": "m/s", "conventions": dict(C)}
def ask(a, b):
    try:
        r = N.compare({"value": a, "threshold": b}, bib)
        return [r["decision"], r["relation"], r["conflicts"], r["evidence_limits"]["measurement_attribution"]]
    except ValueError as exc:
        return ["input_refused", str(exc)[:90]]
out = {u: ask(measured(u), exact_c) for u in ("m/s", "m s^-1", "s^-1 m", "m/s^1")}
out["k = 2"] = ask(measured("m/s", coverage_factor=2), exact_c)
print(json.dumps(out, indent=1, default=str))
