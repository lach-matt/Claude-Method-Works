"""Write the item 609 question as cypher-binding/0.3 files.

Each row is an established vacuum-energy mechanism, coded on six coordinates.  Version 1 (VACUUM-DE.binding.json)
is the index as first declared.  Version 2 (VACUUM-DE-v2.binding.json) adds the one row a coverage check then
found in exactly the hypothesis's geometry: the bulk vacuum energy for a single de Sitter brane in AdS5, which two
groups computed to vanish, coded exact.  Version 3 (VACUUM-DE-v3.binding.json) codes that row uncertain, because
the same authors' follow-up finds the zero holds on the conformally related cylinder while the actual metric
carries a non-zero measure term.  Version 4 (VACUUM-DE-v4.binding.json, item 614) replaces that row with the measure
term itself, read in full: the fermion row's c4 gives rho/rho_Lambda = (c4/16 pi^2)(L_DE/l)^4, in the match class for
l from 2.02 um to the window's top and high below (lemmas/ell_cocycle.py).  Full citations and the coding of every row
are in VACUUM-DE.md.  Stdlib only.

Usage: python3 make_binding.py [1|2|3|4]
"""
import itertools
import json
import sys

COORDS = ["field_dim", "calculable", "bounded_by", "length", "power", "magnitude"]
# field_dim   the dimension the vacuum field propagates in
# calculable  1: the coefficient is fixed by field content and geometry; 0: a free counterterm absorbs it
# bounded_by  what bounds the field's region: nothing, a horizon, or a boundary or compact direction
# length      the length that sets rho: about l_P, 1e-12 m to 1 m, about L_H
# power       rho ~ hbar c l_P^(p-4) / L^p
# magnitude   rho / rho_Lambda at the mechanism's own length: < 1e-3, 1e-3 to 1e3, > 1e3
ORDER = {
    "field_dim": [4, 5, 6],
    "calculable": [0, 1],
    "bounded_by": ["none", "horizon", "closed"],
    "length": ["planck", "meso", "hubble"],
    "power": [2, 4],
    "magnitude": ["low", "match", "high"],
}
GEN = "board coding, item 609, 2026-12-22"
SOURCES = {
    "box": {"edition": "this binding, item 609", "locator": "every combination of the declared values",
            "generator": "itertools.product over value_order", "coding": "exact"},
    "weinberg1989": {"edition": "Weinberg, Rev. Mod. Phys. 61, 1 (1989)",
                     "locator": "sections II-III: zero-point energy, cutoff, counterterm",
                     "generator": GEN + "; (L_DE/l_P)^4/(16 pi^2) = 5.6e120", "coding": "exact"},
    "casimir_bressi": {"edition": "Casimir 1948; Bressi et al., PRL 88, 041804 (2002)",
                       "locator": "parallel plates, pi^2 hbar c/(720 a^4); measured at 0.5-3.0 um",
                       "generator": GEN + "; (pi^2/720)(L_DE/a)^4 = 1.0e4 to 1.3e7", "coding": "exact"},
    "appelquist_chodos1983": {"edition": "Appelquist, Chodos, PRL 50, 141 (1983)",
                              "locator": "one-loop Casimir energy of 5D gravity on a circle",
                              "generator": GEN + "; Planck radius, magnitude high", "coding": "exact"},
    "rs1999_d2": {"edition": "Randall, Sundrum, PRL 83, 4690 (1999); lemmas/ell_de.py D2",
                  "locator": "D2: hbar c/ell^4 from bulk fields is local, absorbed in the tension",
                  "generator": GEN + "; coefficient one, (L_DE/ell)^4 >= 1.58e3", "coding": "exact"},
    "starobinsky_hhr": {"edition": "Starobinsky, PLB 91, 99 (1980); Hawking, Hertog, Reall, PRD 62, 043501",
                        "locator": "trace-anomaly energy of conformal fields in de Sitter, ~ hbar c H^4",
                        "generator": GEN + "; (L_DE/L_H)^4 = 7.9e-122", "coding": "exact"},
    "ckn1999": {"edition": "Cohen, Kaplan, Nelson, PRL 82, 4971 (1999)",
                "locator": "rho <= 3 c^4/(8 pi G L^2), saturated at L = L_H",
                "generator": GEN + "; equals rho_Lambda at L_H = sqrt(3/Lambda)", "coding": "exact"},
    "naylor_sasaki_enoo": {"edition": "Naylor, Sasaki, PLB 542, 289 (2002); Elizalde et al., PRD 67, 063515",
                           "locator": "abstracts: one dS brane in AdS5, bulk scalar vacuum energy zero",
                           "generator": GEN + " (version 2); coded from the abstracts", "coding": "exact"},
    "naylor_sasaki_enoo_v3": {"edition": "as naylor_sasaki_enoo; Moss, Naylor, Santiago-German, Sasaki, PRD 67, 125010",
                              "locator": "zero on the conformal cylinder; actual metric: cocycle term non-zero",
                              "generator": GEN + " (version 3); coded from the abstracts", "coding": "uncertain"},
    "mnss2003_match": {"edition": "Moss, Naylor, Santiago-German, Sasaki, PRD 67, 125010 (2003)",
                       "locator": "eq. (40), Table II, Majorana c4 = 167/3840; ell from 2.02 to 10.61 um",
                       "generator": GEN + " (version 4; top at Tan et al. 2020, item 624); ell_cocycle C4, ratio "
                                    "1.0e3 to 1.3", "coding": "exact"},
    "mnss2003_high": {"edition": "Moss, Naylor, Santiago-German, Sasaki, PRD 67, 125010 (2003)",
                      "locator": "eq. (40), Table II, Majorana c4 = 167/3840; ell from 0.667 nm to 2.02 um",
                      "generator": GEN + " (version 4; floor at PDG 2026, item 620); ell_cocycle C4, ratio 8.4e16 to "
                                   "1.0e3", "coding": "exact"},
    "mvv2023": {"edition": "Montero, Vafa, Valenzuela, JHEP 02 (2023) 022",
                "locator": "the dark dimension: rho_Lambda ~ lam^4/R^4, R about a micron",
                "generator": GEN + "; a proposal, its coefficient fitted", "coding": "uncertain"},
    "abpq2004": {"edition": "Aghababaie, Burgess, Parameswaran, Quevedo, NPB 680, 389 (2004)",
                 "locator": "6D supergravity, two sub-millimetre dimensions, rho ~ 1/r^4",
                 "generator": GEN + "; a proposal", "coding": "uncertain"},
}
ROWS = [
    ([4, 0, "none", "planck", 4, "high"], "weinberg1989"),            # zero-point energy, Planck cutoff
    ([4, 1, "closed", "meso", 4, "high"], "casimir_bressi"),          # Casimir plates, measured
    ([5, 1, "closed", "planck", 4, "high"], "appelquist_chodos1983"), # Kaluza-Klein circle
    ([5, 0, "none", "meso", 4, "high"], "rs1999_d2"),                 # RS-II brane term, absorbed
    ([4, 1, "horizon", "hubble", 4, "low"], "starobinsky_hhr"),       # de Sitter trace anomaly
    ([4, 1, "horizon", "hubble", 2, "match"], "ckn1999"),             # CKN at the horizon
    ([5, 1, "closed", "meso", 4, "match"], "mvv2023"),                # dark dimension (uncertain)
    ([6, 1, "closed", "meso", 4, "match"], "abpq2004"),               # 6D supergravity (uncertain)
]
ROWS_V2 = [([5, 1, "horizon", "meso", 4, "low"], "naylor_sasaki_enoo")]  # one dS brane in AdS5: zero
ROWS_V3 = [([5, 1, "horizon", "meso", 4, "low"], "naylor_sasaki_enoo_v3")]  # the same row, uncertain
ROWS_V4 = [([5, 1, "horizon", "meso", 4, "match"], "mnss2003_match"),       # the measure term, upper window
           ([5, 1, "horizon", "meso", 4, "high"], "mnss2003_high")]         # the measure term, lower window
CANDIDATES = {
    "H": ([5, 1, "horizon", "meso", 4, "match"],
          "M's hypothesis: a bulk field (606), coefficient fixed (608), in 607's dS bulk ending at a horizon"),
    "H0": ([5, 1, "none", "meso", 4, "match"], "variant: the theorem's bulk as D2 has it, nothing bounding it"),
    "Hc": ([5, 1, "closed", "meso", 4, "match"], "variant: a compact direction, the dark dimension's cell"),
    "H4": ([4, 1, "horizon", "meso", 4, "match"], "variant: a four-dimensional primordial field"),
}


def binding(version=1):
    rows = ROWS + {1: [], 2: ROWS_V2, 3: ROWS_V3, 4: ROWS_V4}[version]
    extra = {1: set(), 2: {"naylor_sasaki_enoo"}, 3: {"naylor_sasaki_enoo_v3"},
             4: {"mnss2003_match", "mnss2003_high"}}[version]
    optional = ("naylor_sasaki_enoo", "mnss2003")
    sources = {k: v for k, v in SOURCES.items() if not k.startswith(optional) or k in extra}
    return {
        "schema": "cypher-binding/0.3",
        "name": "vacuum-energy-mechanisms-item609" + ("" if version == 1 else "-v%d" % version),
        "predicate": "demanded-by-other-rows",
        "coordinates": COORDS,
        "value_order": ORDER,
        "population": {"cells": [list(c) for c in itertools.product(*(ORDER[k] for k in COORDS))], "source": "box"},
        "rows": [{"cell": c, "source": s} for c, s in rows],
        "sources": sources,
        "roster": "33.1",
        "options": {"statistics_order": 2},
        "orientation_free": ["calculable", "bounded_by"],
    }


if __name__ == "__main__":
    v = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    out = "VACUUM-DE.binding.json" if v == 1 else "VACUUM-DE-v%d.binding.json" % v
    with open(out, "w", encoding="utf-8") as f:
        json.dump(binding(v), f, indent=1, ensure_ascii=False)
        f.write("\n")
    with open("CANDIDATES.json", "w", encoding="utf-8") as f:
        json.dump({k: {"cell": c, "meaning": m} for k, (c, m) in CANDIDATES.items()}, f, indent=1)
        f.write("\n")
    print("version", v, "rows", len(binding(v)["rows"]), "population", 324, "candidates", len(CANDIDATES))
