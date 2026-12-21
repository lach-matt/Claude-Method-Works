"""Closing regression, C-1: which input faults share the quantity preflight's message
"unexpected operand fields or unit". Each case breaks one thing in an operand that is otherwise accepted."""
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
MEAS = {"kind": "measurement", "value": "299792456.2", "unit": "m/s", "absolute_error": "1.1",
        "error_kind": "standard", "coverage_factor": 1, "version": "version.fixture.c", "locator": {"page": 1},
        "claim": "claim.fixture.c", "quantity": "c", "conventions": dict(C)}
LIT = {"kind": "literal", "value": "299792458", "unit": "m/s", "conventions": dict(C)}
def variant(base, drop=(), **change):
    row = deepcopy(base)
    for k in drop:
        row.pop(k)
    row.update(change)
    return row
def ask(a, b):
    try:
        r = N.compare({"value": a, "threshold": b}, bib)
        return ["answered", r["decision"], r["relation"]]
    except ValueError as exc:
        return ["input_refused", str(exc)]
cases = {
    "control: valid measurement": (MEAS, LIT),
    "measurement without quantity": (variant(MEAS, ("quantity",)), LIT),
    "measurement without error_kind": (variant(MEAS, ("error_kind",)), LIT),
    "measurement without claim": (variant(MEAS, ("claim",)), LIT),
    "measurement without conventions": (variant(MEAS, ("conventions",)), LIT),
    "standard error without coverage_factor": (variant(MEAS, ("coverage_factor",)), LIT),
    "bound error with a coverage_factor": (variant(MEAS, error_kind="bound"), LIT),
    "measurement with an extra field": (variant(MEAS, note="x"), LIT),
    "literal with an extra field": (MEAS, variant(LIT, note="x")),
    "literal with error_kind": (MEAS, variant(LIT, error_kind="standard")),
    "unit not a string": (MEAS, variant(LIT, unit=1)),
    "unknown unit": (MEAS, variant(LIT, unit="furlong/fortnight")),
    "malformed unit": (MEAS, variant(LIT, unit="m//s")),
    "unit with a bad exponent": (MEAS, variant(LIT, unit="m s^-1.5")),
}
out = {name: ask(a, b) for name, (a, b) in cases.items()}
# The claim match: each case changes one field the claim record states, the rest left as stated.
claim_cases = {
    "claim: another quantity name": variant(MEAS, quantity="speed"),
    "claim: another unit": variant(MEAS, unit="m"),
    "claim: another value": variant(MEAS, value="299792456.3"),
    "claim: another error": variant(MEAS, absolute_error="1.2"),
    "claim: another error kind": variant(MEAS, ("coverage_factor",), error_kind="bound"),
    "claim: another coverage factor": variant(MEAS, coverage_factor=2),
}
out["claim_match"] = {name: ask(a, LIT) for name, a in claim_cases.items()}
claim_messages = {v[-1] for v in out["claim_match"].values()}
generic = "unexpected operand fields or unit"
out["summary"] = {"faults": len(cases) - 1,
                  "generic_message": sum(1 for k, v in out.items() if k in cases and v[-1] == generic),
                  "specific_message": sum(1 for k, v in out.items()
                                          if k in cases and v[0] == "input_refused" and v[-1] != generic),
                  "claim_mismatches": len(claim_cases), "distinct_claim_messages": len(claim_messages)}
print(json.dumps(out, indent=1, default=str))
