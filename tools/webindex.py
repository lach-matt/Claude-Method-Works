#!/usr/bin/env python3
"""tools/webindex.py -- export the index for the interactive website.

Writes the static data the site under public/ reads:

    public/data/index.js            the drawn layout, the axes and their
                                    statuses, the closure figures, provenance,
                                    the equation with its coefficients, the
                                    instruments' own source, the fixtures the
                                    browser-side solvers must reproduce, and a
                                    manifest of every element file
    public/data/elements/<Z>.js     one element on every axis of every index,
                                    exactly as tools/populate.py returns it

THE DATA PROTOCOL. Each file is a JSON payload inside a one-line script
wrapper, because the page must open from a plain file:// URL on a phone,
where fetch() of a local file is blocked but a <script src> is not:

    window.__mi = window.__mi || {}; window.__mi.index = {...};
    window.__mi = window.__mi || {}; (window.__mi.el = window.__mi.el || {})[<Z>] = {...};

The payload inside the wrapper is the same object json.dumps would have
written to a .json file -- compact for an element, indented for the index --
so the manifest carries both the .js file's md5 and the payload's.

    python3 tools/webindex.py               # write public/data/
    python3 tools/webindex.py --selftest    # fixtures, nothing written
    python3 tools/webindex.py --verify      # public/data/ against the sources
    python3 tools/webindex.py --pages       # the papers' plain pages, the sitemap and the
                                            # robots file again from data/papers.js, no build
    python3 tools/webindex.py --paper vaidya  # one paper read in chapters rebuilt from its
                                            # source, every other block of data/ kept

NOTHING HERE IS COMPUTED TWICE. Every number the site shows is populate.py's,
which imports LW1-ground.py and tower-2.py by path and R from cypher.py, per
CLAUDE.md section 5. This file only serialises, and it carries populate.py's
own status vocabulary through untouched: READ, PINNED, DERIVED, RECOVERED and
RECONSTRUCTED. The site never prints a value without its status, because the
status travels with the axis in index.js.

ELEMENTS ABOVE Z = 108. LW1-ground.py stops at 108 because NIST's neutral
ground levels do (and from Lr to Hs they are the ground level alone, with a
calculated ionisation energy from Rf on: populate.GROUND_ONLY).
COORDINATES-2.13 carries rows to Z = 120, and those rows are exported READ from
the CSV with no configuration, no equation and no derived value behind them --
the file says so in its own "populated" field, and the site draws them apart.

A finding is recorded, never repaired. Where populate.py reports that the
CSV's B column disagrees with the observed configurations, or that a row's B
is the range of a series' defects or a bare 0 rather than a bound, that reaches
the site as it is.

Stdlib only, Python 3.9+.
"""

from __future__ import annotations

import argparse
import ast
import bisect
import collections
import contextlib
import csv
import datetime as _dt
import hashlib
import importlib.util
import inspect
import io
import json
import math
import os
import re
import subprocess
import sys
import tempfile
from html import unescape as _unescape

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOLS = os.path.join(REPO, "tools")
OUT = os.path.join(REPO, "public", "data")
MEMBER_INDEX = os.path.join(REPO, "method", "MEMBER-INDEX.tsv")
DRIVE_MANIFEST = os.path.join(REPO, "drive", "MANIFEST.tsv")

sys.path.insert(0, TOOLS)
import populate  # noqa: E402  -- the instrument; this file only serialises
import cypher    # noqa: E402  -- R, imported by populate; read here for its source
import warpmap   # noqa: E402  -- makes the Warp page; read here for its address, and to check the page

# The script wrappers of the data protocol. The page reads window.__mi.index
# and window.__mi.el[Z]; nothing else is global.
INDEX_PREFIX = "window.__mi = window.__mi || {}; window.__mi.index = "
ELEMENT_PREFIX = ("window.__mi = window.__mi || {}; "
                  "(window.__mi.el = window.__mi.el || {})[%d] = ")
WRAP_SUFFIX = ";\n"

SITE_TITLE = "The Master Index"
SITE_SUBTITLE = ("Every element on every axis of every index, each value carrying "
                 "the status the data gives it")

# IUPAC names, for search and labels only. They are not a corpus figure and the
# site labels them as such; the corpus carries symbols (register 1306).
NAMES = {
    1: "Hydrogen", 2: "Helium", 3: "Lithium", 4: "Beryllium", 5: "Boron",
    6: "Carbon", 7: "Nitrogen", 8: "Oxygen", 9: "Fluorine", 10: "Neon",
    11: "Sodium", 12: "Magnesium", 13: "Aluminium", 14: "Silicon",
    15: "Phosphorus", 16: "Sulfur", 17: "Chlorine", 18: "Argon",
    19: "Potassium", 20: "Calcium", 21: "Scandium", 22: "Titanium",
    23: "Vanadium", 24: "Chromium", 25: "Manganese", 26: "Iron", 27: "Cobalt",
    28: "Nickel", 29: "Copper", 30: "Zinc", 31: "Gallium", 32: "Germanium",
    33: "Arsenic", 34: "Selenium", 35: "Bromine", 36: "Krypton",
    37: "Rubidium", 38: "Strontium", 39: "Yttrium", 40: "Zirconium",
    41: "Niobium", 42: "Molybdenum", 43: "Technetium", 44: "Ruthenium",
    45: "Rhodium", 46: "Palladium", 47: "Silver", 48: "Cadmium", 49: "Indium",
    50: "Tin", 51: "Antimony", 52: "Tellurium", 53: "Iodine", 54: "Xenon",
    55: "Caesium", 56: "Barium", 57: "Lanthanum", 58: "Cerium",
    59: "Praseodymium", 60: "Neodymium", 61: "Promethium", 62: "Samarium",
    63: "Europium", 64: "Gadolinium", 65: "Terbium", 66: "Dysprosium",
    67: "Holmium", 68: "Erbium", 69: "Thulium", 70: "Ytterbium",
    71: "Lutetium", 72: "Hafnium", 73: "Tantalum", 74: "Tungsten",
    75: "Rhenium", 76: "Osmium", 77: "Iridium", 78: "Platinum", 79: "Gold",
    80: "Mercury", 81: "Thallium", 82: "Lead", 83: "Bismuth", 84: "Polonium",
    85: "Astatine", 86: "Radon", 87: "Francium", 88: "Radium", 89: "Actinium",
    90: "Thorium", 91: "Protactinium", 92: "Uranium", 93: "Neptunium",
    94: "Plutonium", 95: "Americium", 96: "Curium", 97: "Berkelium",
    98: "Californium", 99: "Einsteinium", 100: "Fermium", 101: "Mendelevium",
    102: "Nobelium", 103: "Lawrencium", 104: "Rutherfordium", 105: "Dubnium",
    106: "Seaborgium", 107: "Bohrium", 108: "Hassium", 109: "Meitnerium",
    110: "Darmstadtium", 111: "Roentgenium", 112: "Copernicium",
    113: "Nihonium", 114: "Flerovium", 115: "Moscovium", 116: "Livermorium",
    117: "Tennessine", 118: "Oganesson", 119: "Ununennium", 120: "Unbinilium",
}

# Symbols for the twelve elements LW1-ground.py does not carry. IUPAC for
# 109-118, systematic for 119 and 120. Labels only; see NAMES.
SYMBOLS_ABOVE_108 = {
    109: "Mt", 110: "Ds", 111: "Rg", 112: "Cn", 113: "Nh", 114: "Fl",
    115: "Mc", 116: "Lv", 117: "Ts", 118: "Og", 119: "Uue", 120: "Ubn",
}

# ---------------------------------------------------------------------------
# the public build -- the site cites nothing from the unpublished books
# ---------------------------------------------------------------------------
# The books this index is drawn from are unpublished and not peer reviewed, and
# the author's ruling is that the public site references none of them: no
# register numbers, section numbers, member file names, line references or
# passages. The data, the statuses and the instruments stay; provenance outward
# is the public sources (NIST ASD, arXiv, DOI) and the papers the author has
# released to the site. PUBLIC_PAPERS names those; PRIVATE_PATTERNS is what may
# not appear in any string the site ships, and the selftest walks every string
# of index.js and every element file against it. Blocks drawn from papers not
# yet released (the muon material) build only behind --with-particles.
PUBLIC_PAPERS = {
    "THE-LOWDIN-SOLUTION-2.md": "the Löwdin paper",
    "The_Three_Body_Problem_for_Unknown_Masses_Lach-2.md": "the three-body paper",
}
PRIVATE_PATTERNS = [
    r"\b[Rr]egisters?\s+\d", r"\b[Ss]ections?\s+\d", r"§\s?\d", r"\bchapters?\s+\d",
    r"[A-Za-z0-9_\-]+\.md\b", r"\bL\d{2,5}\b(?![.\d])", r"The Method 1\.6", r"\bcorpus\b",
    r"\bCompendium\b", r"PROSE-ONLY", r"\bdockets?\b", r"\brulings?\b", r"\bseated members?\b",
    r"\bbundles?\b", r"method/members", r"\brecovered/", r"(?<![\w-])drive/", r"LW1-", r"r2-scf",
    r"tower-2\.py", r"\.tsv\b", r"rclose\.py", r"\bsessions?\s+\d", r"\bchats?\s+\d",
    r"\bhandoffs?\b", r"\bfaults?\s+\d",
    # the research tree's own name is not published either, by the author's decision (2026-09-20):
    # the site carries its indexes under the label The Method Research and names no field
    r"(?i)\bwarp\b", r"warp-drive",
]
# the research tree as the site names it: its directory is not published, and every path
# the site prints from it is rewritten by public_path()
PUBLIC_TREE = "research"


def public_path(path):
    return re.sub(r"^research/warp-drive(/|$)", PUBLIC_TREE + r"\1", path)
_PRIVATE_RX = [re.compile(x) for x in PRIVATE_PATTERNS]
# names the site may print that a pattern would otherwise catch: the walk table
# is this repository's own reconstruction, not one of the books, and the two
# captures are public tables (PDG, spglib) written with their provenance
PUBLIC_NAMES = {"LOWDIN-WALK.tsv": "the walk table", "SCORE.tsv": "the scorer table",
                "PDG-2026.tsv": "the PDG capture", "SPACEGROUPS-spglib.tsv": "the space-group capture",
                "THE-HIERARCHY-LAW.md": "the hierarchy law paper",
                "NUCBANDS-levels.tsv": "the band-level capture", "NUCBANDS-bands.tsv": "the band capture",
                "NUCBANDS-unplaced.tsv": "the unplaced-level capture", "DEFORMED-entries.tsv": "the deformed-band entry capture",
                "DEFORMED-levels.tsv": "the deformed-band level capture",
                "AME2020-TableI.tsv": "the AME2020 Table I capture", "SPECTRA-DATA.tsv": "the spectra data table",
                "PHONON-SITES.tsv": "the phonon site capture", "KPOINTS-HIGHSYM.tsv": "the high-symmetry k-point capture",
                "KPOINTS-CHECK.tsv": "the k-point cross-check capture", "KPOINTS-GRID.tsv": "the k-point grid capture",
                "KPOINTS-ADDITIVITY.tsv": "the k-point additivity capture", "PHONON-KPOINTS.tsv": "the second k-point implementation's capture",
                "COREPS-HIGHSYM.tsv": "the corepresentation capture",
                "THE-INDEX-OF-FIRST-ORDER-INDEXES.md": "the index of first-order indexes paper",
                "RUNS.tsv": "the recovered walk's run table", "CHECK.tsv": "the recovered chain's check against the sealed steps",
                "papers/method/01-closure-law/PAPER.md": "the closure-law paper",
                "papers/method/02-lambda/PAPER.md": "the lattice paper",
                "papers/method/03-bracket/PAPER.md": "the bracket paper",
                "papers/method/04-seaton/PAPER.md": "the polarisation-ratio paper",
                "papers/method/05-tower/PAPER.md": "the tower paper",
                "papers/method/06-order-recovery/PAPER.md": "the order-recovery paper",
                "papers/method/07-wall-janet/PAPER.md": "the parent-term wall paper",
                "papers/method/08-chemical-index/PAPER.md": "the chemical-index paper",
                "papers/method/09-occupation-hull/PAPER.md": "the occupation-law paper",
                "papers/method/10-beyond-the-atom/PAPER.md": "the closure-beyond-the-atom paper",
                "EVERYTHING-IS-RELATIVE.md": "the everything-is-relative paper",
                "constants26/PAPER.md": "the twenty-six constants paper",
                "pirm/PAPER.md": "the positive-geometry index paper",
                "reader/PAPER.md": "the five-dimensional Vaidya paper (reader's edition)",
                }


def _guard_text(text):
    """A string as the guard reads it: the names it may print replaced by the titles they stand for."""
    t = text
    for fn, title in list(PUBLIC_PAPERS.items()) + list(PUBLIC_NAMES.items()):
        t = t.replace(fn, title)
    return t


def private_hits(text):
    """The private patterns a string matches, with the paper titles allowed."""
    if not isinstance(text, str):
        return []
    t = _guard_text(text)
    return [rx.pattern for rx in _PRIVATE_RX if rx.search(t)]


def unexcused_hits(text, own):
    """The private patterns a paper's text hits that its own terms do not excuse. `own` maps a pattern of
    PRIVATE_PATTERNS to a narrower one, and the pattern is excused only where every one of its matches lies
    inside a match of the narrower: a paper's own section numbers, say, and not every string the blunt
    pattern would also take. (A paper whose own_terms is a set excuses each pattern wherever it matches.)"""
    if not isinstance(text, str):
        return []
    t = _guard_text(text)
    out = []
    for rx in _PRIVATE_RX:
        hits = [m.span() for m in rx.finditer(t)]
        if not hits:
            continue
        narrow = own.get(rx.pattern) if isinstance(own, dict) else (rx.pattern if rx.pattern in (own or ()) else None)
        if narrow is None:
            out.append(rx.pattern)
            continue
        spans = [m.span() for m in re.finditer(narrow, t)]
        starts = [a for a, _b in spans]
        for s, e in hits:
            k = bisect.bisect_right(starts, s) - 1
            if k < 0 or spans[k][1] < e:
                out.append(rx.pattern)
                break
    return out


def private_strings(obj, path="index", out=None, limit=40):
    """Every string in a JSON object that cites the private books, with its path."""
    out = [] if out is None else out
    if isinstance(obj, dict):
        for k, v in obj.items():
            k = str(k)
            if private_hits(k):
                out.append((path + "." + k, "(key) " + k))
            private_strings(v, path + "." + k, out, limit)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            private_strings(v, path + "[%d]" % i, out, limit)
    elif isinstance(obj, str) and private_hits(obj):
        out.append((path, obj[:120]))
    return out


def public_text(s):
    """The narrow rewrites a data string needs to be public: the coordinates
    table's own source column names a register, and a walk note names a
    member. Everything else is written public at its source."""
    if not isinstance(s, str):
        return s
    s = re.sub(r"read from (\S+) levels, R 1627", r"read from the species' own level files", s)
    s = s.replace("NIST ASD fetched 2026-08-14 (session 1.8 queue)", "NIST ASD fetched 2026-08-14")
    s = s.replace("LW1-ground.py", "the observed configurations table")
    s = re.sub(r"\bregister 1706's eleven\b", "the Löwdin paper's eleven", s)
    s = re.sub(r"\bregister 1706\b", "the Löwdin paper", s)
    return s


def public_obj(obj):
    """public_text over every string of a JSON object, keys included."""
    if isinstance(obj, dict):
        return {public_text(k): public_obj(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [public_obj(v) for v in obj]
    return public_text(obj)


def redact_source(py):
    """An instrument's source for the public site: its code entire, its
    docstrings and comments kept only where they cite nothing private."""
    def fix_doc(m):
        body = m.group(2)
        if private_hits(body):
            return m.group(1) + "(docstring withheld on the public site: it cites the author's unpublished notes)" + m.group(1)
        return m.group(0)
    py = re.sub(r'(""")(.*?)(""")', lambda m: fix_doc(m), py, flags=re.S)
    out = []
    for ln in py.split("\n"):
        if "#" in ln:
            code, _, comment = ln.partition("#")
            if private_hits(comment):
                ln = code.rstrip() + ("  # (comment withheld)" if code.strip() else "# (comment withheld)")
        out.append(ln)
    return "\n".join(out)


STATUS_LEGEND = {
    "READ": "a measurement, taken as recorded from the source data",
    "PINNED": "a standing definition, stated at the precision a program needs",
    "DERIVED": "arithmetic on a READ or PINNED quantity, nothing added",
    "RECOVERED": "not stated anywhere in a program's form, but recovered by "
                 "measurement from the index's own computed column and consistent "
                 "with what is said of it qualitatively",
    "RECONSTRUCTED": "the object and its behaviour are stated but not the form a "
                     "program needs; reconstructed here, measured, and kept as "
                     "such so a later decision can move it",
}

# The site's own caveats. They are shown on every page, not buried in a footnote, and each
# carries its state: "repaired" where the caveat named something wrong and it has been put right,
# "measured" where it is a measured property of the data that stays true, "standing" where it is a
# permanent qualification of what a value is, and "open" where the decision is the author's. Every
# caveat was reviewed against the evidence on 2026-10-17 (docs/CAVEATS.md records each review, what
# it measured and how to re-run it); "was" keeps what a repaired caveat said before, so a reader of
# an older page can see what changed.
CAVEATS = [
    {"id": "above-108", "state": "repaired", "reviewed": "2026-12-27",
     "text": "Elements above Z = 108 are not populated. The ground-configuration table the site "
             "reads stops at hassium because NIST's compilation of neutral ground levels does: its "
             "neutral rows end at Hs I, and meitnerium and darmstadtium appear only as ions "
             "(checked 2026-10-17). It does not stop where measurement stops; that is earlier, as "
             "the next caveat says. COORDINATES-2.13 carries rows to Z = 120, and those are shown "
             "READ, with no configuration or derived value of this site's own behind them. The rows of "
             "Z = 119 and 120 were a bare 0 in the file as built. They were filled on 2026-12-27, on the "
             "author's decision, by the index's own channel equation and bound, and are extrapolated: "
             "no nuclide of either element has been made.",
     "was": "The observed configurations stop at 108 because measurement does."},
    {"id": "ground-103-108", "state": "measured", "reviewed": "2026-10-17",
     "text": "From lawrencium to hassium the ground levels shown are not observed spectra. For each "
             "neutral spectrum from Lr I to Hs I, NIST holds the ground level and no excited level, "
             "and the ionisation energy it prints is measured only for Lr: for Rf and Db it is ab "
             "initio (NIST's parentheses), for Sg, Bh and Hs semi-empirical (NIST's brackets), and "
             "those three ground levels carry no term. The configuration is still READ; the plate "
             "of each of these six elements shows what it rests on (read from NIST, 2026-10-17)."},
    {"id": "b-aufbau", "state": "measured", "reviewed": "2026-10-17",
     "text": "The spectra index's B column was built on plain Madelung aufbau, the configuration "
             "table the record later withdrew. On that table, with n\u2080 the first entirely "
             "unoccupied n, it reproduces all 101,303 integer B values with Z \u2264 118. The CSV "
             "was never rebuilt on the observed configurations, and on them the bound differs in "
             "1,104 of the 99,687 rows whose core the observed table holds (the cores of La, Pd, "
             "Ce, Ac, Th, Gd, Lr and others). The B this site gives is computed on the observed "
             "configurations; the CSV's value is shown beside it, READ, and every disagreement is "
             "marked. The CSV itself is not edited.",
     "was": "The spectra index's B column was built on a withdrawn configuration table (aufbau, "
            "patched by hand)."},
    {"id": "b-overloaded", "state": "repaired", "reviewed": "2026-12-27",
     "text": "The B column was built with something other than the Pauli bound in 3,529 rows, and the site "
             "names each for what it is. In 25 measured rows from one NIST fetch (2026-08-14) it is "
             "the range, max \u2212 min, of the series' quantum defects. Recomputed from NIST's "
             "levels, with the printed limit in cm\u207b\u00b9 and the reduced-mass Rydberg, the "
             "row's delta is the median defect and B the range in all 25 rows (RECOVERED), and it is "
             "not compared with a bound. In all 3,504 rows of Z = 119 and 120 the file holds 0, the "
             "bound on neither configuration table. Since 2026-12-27 those rows are filled by the "
             "index's own equation and bound, which give back every computed row up to Z = 118; the "
             "file itself is not edited.",
     "was": "25 measured rows carry a float in the B column: a dispersion of the median defect, "
            "not a bound."},
    {"id": "lambda8-mapping", "state": "repaired", "reviewed": "2026-10-18",
     "text": "An element maps onto \u039b's cells the way the record builds them: every transition "
             "among the element's own occupied subshells \u2014 a source subshell holding its real "
             "occupancy k, another subshell of the same atom as the target, q = 1 \u2026 k electrons "
             "moved and g = 1 \u2026 min(q, 4f + 2) placed. Over the record's 118 ground "
             "configurations that is 4,325 cells, every one satisfying \u039b's constraints, and the "
             "site reproduces every figure the record prints of them: 4,325 cells, 982 composable "
             "within one element and 3,686 across the table, and E = 972,862 with Z as a coordinate "
             "against 28,503 without it \u2014 \u039b closes because it carries no Z. Each element's "
             "plate shows its cells (RECOVERED); an element whose ground configuration lists one "
             "subshell, such as hydrogen, has none. The ionisation ladder shown in their place before "
             "is kept beside them as what it is, a reconstruction of the steps between the ions.",
     "was": "A \u039b\u2088 cell is a transition, so an element is not a cell, and nothing in the "
            "record fixes which transitions stand for an element (searched 2026-10-17, in the "
            "governance files only). The mapping shown was the element's ionisation ladder, "
            "RECONSTRUCTED, and choosing it was left as the author's decision."},
    {"id": "equation-domain", "state": "repaired", "reviewed": "2026-10-17",
     "text": "The channel equation is validated in its stated domain and extrapolated outside it, "
             "and every channel now says which. The domain is the record's own: a channel is "
             "outside it where the element has no long-lived isotope (Z > 103), the ion is above "
             "charge 10, the core is open-shell at 3, 16 or 119 parents, or the series is "
             "unresolved above ng, each read from the CSV's own notes (DERIVED). The rule "
             "reproduces the record's figures: 24,312 and 61,748 cells for the first two, and of "
             "the measured rows exactly the 51 the record left out of its refit (24, 15 and 12). "
             "The 282 measured rows inside give an rms residual of 0.147, the figure the record "
             "states. A residual outside the domain is not a finding against the equation.",
     "was": "The channel equation is validated in its stated domain and extrapolated outside "
            "it. A residual on a channel outside that domain is not a finding against the "
            "equation."},
    {"id": "relativistic-recovered", "state": "repaired", "reviewed": "2026-10-17",
     "text": "The scalar-relativistic construction (Koelling\u2013Harmon Hartree\u2013Fock at "
             "c = 137) behind the L\u00f6wdin paper was never banked as an archive; its code has "
             "since been RECOVERED from the project's own conversations (every file written, "
             "edited and printed by tool calls, rebuilt and held against every printed window) "
             "and run here. The displaced set this site states is what that recovered instrument "
             "returns (RECOVERED); the eleven the paper first printed are carried as the reading "
             "it printed, superseded.",
     "was": "Filed as “relativistic-not-held”: the identifier still said the construction "
            "was not held after its code had been recovered and run, so the list, the console and "
            "the Ask prompt contradicted the plate."},
    {"id": "record-eleven", "state": "repaired", "reviewed": "2026-10-17",
     "text": "The paper's eleven were computed by its own final session as the elements where the "
             "chain's entrant differs from a second table the project had sealed as its "
             "c \u2192 \u221e walk. The project's own fault record F59.3, written before the "
             "paper, established that the second table ran at c = 137 in restart mode (each step "
             "from the observed configuration), so the eleven measure the chain's memory against "
             "a memoryless restart at one c, not the constant. Re-derived here, both tables "
             "reproduce and the eleven reproduce from them; at eight of the eleven the restart "
             "entrant is the observed one. Repaired by the author's decision (2026-09-24): the "
             "displaced set this site states is the recovered instrument's \u2014 the chain at "
             "c \u2192 \u221e differs from the chain at c = 137 at thorium and rutherfordium "
             "among the measured elements and at Z = 120 beyond them, and nowhere else \u2014 "
             "RECOVERED. The paper was corrected in the store the same day, and the text this site "
             "shows is the corrected one: it names the eleven as the disagreements it first "
             "printed and withdraws them.",
     "was": "... the paper's own text is shown as it stands until the author reissues it."},
    {"id": "walk-reconstructed", "state": "standing", "reviewed": "2026-10-17",
     "text": "The reconstructed walk (tools/lowdin_walk.py) is this site's own rebuild of the "
             "paper's construction from its statement, run in two fields, and is kept beside the "
             "record's recovered instrument as a second measurement, not in its place. Where it "
             "agrees with the record that is a measurement; where it disagrees that is a "
             "measurement too. It is never the paper's number."},
    {"id": "limit-kind", "state": "repaired", "reviewed": "2026-10-17",
     "text": "A limit kind is a classification of the CSV's own bound note by the stated rule: the "
             "note is READ, the kind is DERIVED, and the rule is shown beside it. 'no analysis "
             "located' is, as the note itself says, not a bound on existence. A series limit is "
             "shown with its unit, cm\u207b\u00b9, which the CSV does not print: each of the nine "
             "it prints equals NIST's ionisation energy for that neutral spectrum in "
             "cm\u207b\u00b9 to every printed digit, and is the denominator the row's defects "
             "recompute from (RECOVERED). The nine are carried on the series-limit axis too, READ.",
     "was": "... a series limit is printed as the csv prints it, with no unit added."},
    {"id": "n0-reading", "state": "repaired", "reviewed": "2026-10-17",
     "text": "n\u2080's reading is RECOVERED. The definition B = min(p, n\u2080 \u2212 \u2113 "
             "\u2212 1) names its terms but not whether a partially filled subshell counts. "
             "Measured on the configuration table the CSV's B column was built on, 'first entirely "
             "unoccupied n' reproduces all 101,303 integer B values with Z \u2264 118, and 'first "
             "n with room' 88.9 %. (The 97.7 % this caveat once gave was measured on the observed "
             "table, which is not the column's.) He I shows the difference in one row: the core is "
             "1s\u00b9, the column gives B = 1, and only the first reading returns 1.",
     "was": "n\u2080's reading is RECONSTRUCTED ... 'first entirely unoccupied n' matches the "
            "column at 97.7 % and He I settles it."},
]


# The eight kinds a bound note in COORDINATES-2.13 falls into. The note is READ;
# the kind is DERIVED by these rules, in this order, and the rules travel with
# the data so the page applies the same ones. Every one of the csv's distinct
# notes must match exactly one rule, and the selftest asserts it.
LIMIT_KINDS = [
    ("ionisation-limit", r"^limit [0-9.]+;",
     "a series limit the csv prints for the channel (one electron outside a "
     "closed shell): the neutral ionisation energy in cm\u207b\u00b9, the unit "
     "RECOVERED (each of the nine equals NIST's value in cm\u207b\u00b9 to every "
     "printed digit, and the row's defects recompute from it)"),
    ("unresolved", r"^series unresolved",
     "the series is unresolved above the stated n in any published analysis"),
    ("nuclear", r"^no (long-lived|primordial) isotope|^no nuclide synthesised",
     "a nuclear limit: no long-lived or primordial isotope, or no nuclide "
     "synthesised"),
    ("term", r"^not keyable",
     "no single 2S+1 keys the channel (hole plus electron, or multi-valence)"),
    ("coupling", r"^open-shell core",
     "an open-shell core with the stated number of parents"),
    ("no-analysis", r"^no analysis located|^none \u2014 separable",
     "no analysis located at this charge, or a separable series simply not "
     "yet measured; NOT a bound on existence, as the note says"),
    ("symmetry", r"^derived by symmetry",
     "delta = 0 by symmetry; no measurement required"),
    ("none", r"^-$",
     "the csv carries no note"),
]


def limit_kind(note):
    """The kind a bound note falls into, or None if no rule matches."""
    for kind, rx, _meaning in LIMIT_KINDS:
        if re.search(rx, note):
            return kind
    return None


def limits(spectra):
    """The bounds facet: every distinct bound note in COORDINATES-2.13 with its
    count and kind, and the kinds with their totals."""
    import collections
    notes = collections.Counter(r["bound"] for r in spectra.rows)
    kinds = collections.Counter()
    rows = []
    unclassified = []
    for note, n in notes.most_common():
        k = limit_kind(note)
        if k is None:
            unclassified.append(note)
        kinds[k] += n
        rows.append({"note": note, "kind": k, "count": n})
    return {
        "status": {"note": populate.READ, "kind": populate.DERIVED},
        "source": "COORDINATES-2.13, bound column",
        "rules": [{"kind": k, "regex": rx, "meaning": m} for k, rx, m in LIMIT_KINDS],
        "kinds": [{"kind": k, "count": kinds[k]} for k, _rx, _m in LIMIT_KINDS],
        "notes": rows,
        "distinct_notes": len(notes),
        "unclassified": unclassified,
    }


def b_and_domain(spectra):
    """The B column's three readings, and the channel equation's domain, each with the measurement
    that settles it (populate.b_column_census, populate.domain_census, tools/seriesdefect.py)."""
    bc = populate.b_column_census(spectra)
    sd = _tool_module("seriesdefect", os.path.join(TOOLS, "seriesdefect.py"))
    sres = sd.recompute()
    ssum = sd.summary(sres)
    b_column = dict(bc, **{
        "status": {"bound": populate.READ, "range": populate.RECOVERED, "zero": populate.READ,
                   "filled": populate.RECOVERED},
        "meaning": {
            "bound": "the Pauli bound on the aufbau table (n\u2080 the first entirely unoccupied n)",
            "range": "the range, max \u2212 min, of the series' quantum defects; delta is their median",
            "zero": "0 in every row of Z = 119 and 120, the bound on neither configuration table",
            "filled": FILLED_ROW},
        "range_recomputed": {
            "rows": ssum["rows"], "delta_is_median": ssum["delta_is_median"],
            "B_is_range": ssum["B_is_range"], "delta_with_R_inf": ssum["delta_with_R_inf"],
            "limits_equal_nist": ssum["limits_equal_nist_ie"], "spectra": ssum["spectra"],
            "unit": "cm\u207b\u00b9", "instrument": "tools/seriesdefect.py",
            "levels": "NIST ASD energy levels, read 2026-10-17",
            "rows_detail": [{"symbol": r["symbol"], "term": r["term"], "n": [r["n_min"], r["n_max"]],
                             "members": r["members"], "delta": r["delta"], "B": r["B"],
                             "median": round(r["median"], 7), "range": round(r["range"], 7),
                             "limit_cm1": r["limit"], "mass_u": r["mass_u"]} for r in sres]},
    })
    dc = populate.domain_census(spectra)
    equation_domain = {
        "status": populate.DERIVED,
        "rule": [
            {"exclusion": "Z > 103", "meaning": "the element has no long-lived isotope"},
            {"exclusion": "charge > 10", "meaning": "no analysed Rydberg data above charge 10"},
            {"exclusion": "open-shell core", "meaning": "an open-shell core at 3, 16 or 119 parents, "
                                                        "read from the CSV's note on any row of the stage"},
            {"exclusion": "series unresolved", "meaning": "the series unresolved above ng, read from "
                                                          "the channel's own notes where nothing is measured"}],
        "cells": {"rows": dc["rows"], "verified": dc["verified"], "by_first_exclusion": dc["by_note"],
                  "record": dc["register_1192"]},
        "measured": dc["measured"],
        "measured_out_reasons": dc["out_reasons"],
        "record_refit": dc["register_1193"],
        "record_in_region_error": dc["register_1205_in_region_error"],
    }
    return b_column, equation_domain


def _limit_counts(rec):
    out = {}
    for ch in rec["channels"]:
        for m in ch["measured"]:
            k = limit_kind(m["bound_note"]) or "unclassified"
            out[k] = out.get(k, 0) + 1
    return out


def _member_text(name):
    with open(os.path.join(populate.MEMBERS, name), encoding="utf-8") as fh:
        return fh.read()


def relativistic():
    """The relativistic limit, READ from the seated paper and the Register,
    with the instrument's held-status read from the delivery README and the
    SCF audit. Nothing here is computed: the construction is not held."""
    paper = "THE-LOWDIN-SOLUTION-2.md"
    lines = _member_text(paper).split("\n")
    def find(pattern):
        for i, l in enumerate(lines, 1):
            m = re.search(pattern, l)
            if m:
                s0 = l.rfind(". ", 0, m.start()) + 2 if ". " in l[:m.start()] else 0
                e0 = l.find(". ", m.end())
                return {"line": i, "text": l[s0:(e0 + 1 if e0 >= 0 else len(l))].strip()}
        return None
    # the paper as first printed names the eleven as its result; the paper as corrected (the store's
    # R3 class CINF, 2026-09-24) names them as the disagreements it first printed and withdraws them
    eleven_s = find(r"They disagree at eleven elements: ")
    corrected = False
    if eleven_s:
        m = re.search(r"eleven elements: ([A-Z][a-z]?(?:, [A-Z][a-z]?)*), and ([A-Z][a-z]?)\.", eleven_s["text"])
        symbols = m.group(1).split(", ") + [m.group(2)]
    else:
        eleven_s = find(r"the eleven disagreements this paper first printed \(")
        m = re.search(r"first printed \(([A-Z][a-z]?(?:, [A-Z][a-z]?)*)\)", eleven_s["text"])
        symbols = m.group(1).split(", ")
        corrected = True
    c137 = find(r"scalar-relativistic reduction of the Dirac equation as c = 137")
    thorium = find(r"inverts the (underlying )?channel competition at thorium")
    irreducible = find(r"irreducibly relativistic: with the speed of light taken to infinity") or \
        find(r"where the observed table is relativistic: with the speed of light taken to infinity")
    # register 1706, first paragraph, verbatim
    reg = _member_text("The_Method_1_6___The_Register-2.md").split("\n")
    i = reg.index("### 1706")
    body = next(l for l in reg[i + 1:] if l.strip())
    # r2-scf.out: the eleven's configurations and entrants, and the budget
    scf = _member_text("r2-scf.out").split("\n")
    ent_line = next(l for l in scf if "the eleven in the observed table" in l)
    entrants = []
    for part in ent_line.split(": ", 1)[1].split(" | "):
        mm = re.match(r"([A-Z][a-z]?) (\d+) (.+?) ent (\S+)$", part.strip())
        entrants.append({"symbol": mm.group(1), "Z": int(mm.group(2)),
                         "configuration": mm.group(3), "entrant": mm.group(4)})
    count_line = next(l for l in scf if "eleven elements listed" in l)
    budget = next(l for l in scf if l.strip().startswith("UNREPRODUCIBLE with that budget"))
    readme = _member_text("LW1-README.md").split("\n")
    held_rows = [l for l in readme if "PENDING BANK" in l or "NOT HELD" in l]
    return {
        "status": populate.READ,
        "c": 137,
        "paper_corrected": corrected,
        "statement": irreducible["text"] if irreducible else None,
        "construction": c137["text"] if c137 else None,
        "eleven": [{"symbol": sym, "Z": populate.SYMBOL_TO_Z[sym],
                    **({e["symbol"]: e for e in entrants}.get(sym, {}) and
                       {"configuration": {e["symbol"]: e for e in entrants}[sym]["configuration"],
                        "entrant": {e["symbol"]: e for e in entrants}[sym]["entrant"]} or {})}
                   for sym in symbols],
        "thorium": thorium["text"] if thorium else None,
        "sources": {
            "paper": {"title": PUBLIC_PAPERS[paper], "eleven_line": eleven_s["line"],
                      "eleven_text": eleven_s["text"],
                      "construction_line": c137["line"] if c137 else None,
                      "thorium_line": thorium["line"] if thorium else None},
            "scf_audit": {"entrants": entrants},
        },
        "instrument": {
            "held": False,
            "note": "the scalar-relativistic construction and its c -> inf "
                    "repetition are not held; the figures are the paper's own",
        },
    }


FIGURE = "FIG6relativisticvsnonrelativistic.png"


def figure_source():
    """Figure 5 of the paper, as the extracted tree holds it, with the md5
    extracted/LEDGER.tsv records for it."""
    with open(os.path.join(REPO, "extracted", "LEDGER.tsv"), encoding="utf-8") as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            if r["member"].endswith(FIGURE) and r["disposition"] == "EXTRACTED":
                return {"path": os.path.join(REPO, r["target_path"]),
                        "md5_recorded": r["md5"], "bytes": int(r["size_bytes"]),
                        "archive": r["source"]}
    return None


WALK_TSV = os.path.join(REPO, "LOWDIN-WALK.tsv")
WALK_PY = os.path.join(TOOLS, "lowdin_walk.py")
_WALK_MOD = None


def walk_module():
    """tools/lowdin_walk.py, imported by path; the instrument, never copied."""
    global _WALK_MOD
    if _WALK_MOD is None:
        import importlib.util
        spec = importlib.util.spec_from_file_location("lowdin_walk", WALK_PY)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        _WALK_MOD = mod
    return _WALK_MOD


# The instrument's functions the page shows beside its own reading of the
# walk. Each carries RECONSTRUCTED: the record's field is Hartree-Fock and the
# instrument's is local-exchange, so nothing it returns is the record's number.
WALK_INSTRUMENTS = [
    ("walk_integrate", "integrate",
     "one shot of the Koelling-Harmon radial pair in x = ln r, RK4 outward "
     "from the r^gamma series and inward from the WKB tail, matched at the "
     "outer turning point; the Hartree matching correction"),
    ("walk_solve", "solve",
     "the bound state (n, l): node count brackets, the correction refines"),
    ("walk_potentials", "potentials",
     "Hartree + Kohn-Sham local exchange from the density; Latter's tail "
     "for the occupied orbitals, none for the added electron"),
    ("walk_scf", "scf",
     "the self-consistent field of the ion (Z, cfg), mixed to 1e-7"),
    ("walk_frontier", "frontier",
     "the unfilled (n, l) channels up to 8s and 8g"),
    ("walk_scan", "scan",
     "the candidate spectrum: one electron in each frontier channel of the "
     "frozen field, deepest first; the entrant is the first"),
    ("walk_hf_operator", "hf_operator",
     "the Hartree-Fock operator of one channel: the local part (direct and "
     "same-shell average-of-configuration exchange) and the non-local "
     "exchange source from every other occupied orbital"),
    ("walk_solve_inh", "solve_inh",
     "the orbital of the inhomogeneous equation, its energy fixed by the "
     "norm condition below the local pole, its multipliers by one Newton "
     "step to orthogonality"),
    ("walk_scf_hf", "scf_hf",
     "the Hartree-Fock field of the ion: per-equation multipliers and the "
     "pair rotation at which the energy is stationary"),
    ("walk_scan_hf", "scan_hf",
     "the candidate spectrum in the frozen Hartree-Fock field, each "
     "candidate's own exchange and multipliers iterated"),
]


def walk_instruments():
    lw = walk_module()
    out = {}
    for name, fn_name, source in WALK_INSTRUMENTS:
        fn = getattr(lw, fn_name)
        lines, start = inspect.getsourcelines(fn)
        out[name] = {"python": redact_source("".join(lines)), "file": "tools/lowdin_walk.py",
                     "line": start, "status": populate.RECON, "source": source}
    return out


def walk_rows_by_z(rows):
    """per Z, per field, the two settings' rows, values typed, the spectrum unpacked:
    {Z: {"Z", "symbol", "fields": {"lx": {"c137": row, "cinf": row, "displaced": bool},
    "hf": {...}}}}."""
    per_z = {}
    for r in rows:
        Z = int(r["Z"])
        d = per_z.setdefault(Z, {"Z": Z, "symbol": r["symbol"], "fields": {}})
        fld = d["fields"].setdefault(r.get("field", "lx"), {})
        key = "cinf" if r["c"] == "inf" else "c137"
        spec = []
        for tok in r["spectrum"].split(";"):
            ch, e = tok.split(":")
            spec.append({"channel": ch, "D": float(e)})
        fld[key] = {
            "c": r["c"], "cfg_prev": r["cfg_prev"], "entrant": r["entrant"],
            "D_ent": float(r["D_ent"]), "runner_up": r["runner_up"],
            "D_runner": (None if r["D_runner"] == "nan" else float(r["D_runner"])),
            "margin": (None if r["margin"] == "nan" else float(r["margin"])),
            "observed_gain": r["observed_gain"], "agree": r["agree"],
            "spectrum": spec, "scf_iterations": int(r["scf_iterations"]),
            "converged": r["converged"] == "yes", "status": r["status"],
        }
    for d in per_z.values():
        for fld in d["fields"].values():
            fld["displaced"] = ("c137" in fld and "cinf" in fld
                                and fld["c137"]["entrant"] != fld["cinf"]["entrant"])
    return per_z


def _public_walk_summary(summary):
    """The walk's summary as the site carries it: the paper's eleven under the
    key 'eleven', not under the number of the note that lists them."""
    def fix(o):
        if isinstance(o, dict):
            return {("eleven" if k == "eleven_1706" else k): fix(v) for k, v in o.items()}
        if isinstance(o, list):
            return [fix(v) for v in o]
        return o
    return fix(summary)


def walk_block():
    """The reconstruction of the walk -- tools/lowdin_walk.py over
    LOWDIN-WALK.tsv -- as the site carries it: the table's md5, the summary the
    instrument's own --report prints (openings, clauses, scores under each
    reading, the g-channel pins, the smallest margins, the displaced elements
    against register 1706's eleven, the thorium control), and one entrant per Z
    per setting. Every value is RECONSTRUCTED. The record's Lambda_chain and
    Lambda_cinf stay READ and unheld; this is placed beside them, not in their
    place. None if the table is absent."""
    if not os.path.exists(WALK_TSV):
        return None, {}
    lw = walk_module()
    rows = lw.read_rows(WALK_TSV)
    for r in rows:
        r.setdefault("field", "lx")
    per_z = walk_rows_by_z(rows)
    with open(WALK_TSV, "rb") as fh:
        blob = fh.read()
    grid = lw.Grid()
    summary = _public_walk_summary(lw.summarise(rows))
    field_names = {
        "lx": "Koelling-Harmon scalar-relativistic radial equation in a "
              "local-exchange (Kohn-Sham, V_x = -(3 rho/pi)^(1/3)) "
              "self-consistent field with Latter's tail: the Hartree-Fock-"
              "Slater construction, not the record's Hartree-Fock",
        "hf": "Koelling-Harmon scalar-relativistic radial equation in the "
              "average-of-configuration Hartree-Fock field with non-local "
              "exchange: the record's own field, rebuilt here",
    }
    not_reproduced = {
        "lx": "the record's non-local exchange; its collapse criterion; its "
              "correlation clause; its Z = 91 two-branch diagnostic",
        "hf": "the record's collapse criterion; its correlation clause; its "
              "Z = 91 two-branch diagnostic; and the record's own code, which "
              "never arrived -- this is a rebuild from its statement",
    }
    fields = {}
    for fld in ("lx", "hf"):
        if not any(fld in d["fields"] for d in per_z.values()):
            continue
        fields[fld] = {
            "field": fld,
            "name": field_names[fld],
            "not_reproduced": not_reproduced[fld],
            "entrants": [{"Z": Z, "symbol": d["symbol"],
                          "c137": d["fields"][fld].get("c137", {}).get("entrant"),
                          "cinf": d["fields"][fld].get("cinf", {}).get("entrant"),
                          "margin_c137": d["fields"][fld].get("c137", {}).get("margin"),
                          "margin_cinf": d["fields"][fld].get("cinf", {}).get("margin"),
                          "displaced": d["fields"][fld]["displaced"]}
                         for Z, d in sorted(per_z.items()) if fld in d["fields"]],
        }
    primary = summary.get("primary_field") or ("hf" if "hf" in fields else "lx")
    block = {
        "status": lw.STATUS,
        "instrument": "tools/lowdin_walk.py",
        "table": {"file": "LOWDIN-WALK.tsv", "bytes": len(blob),
                  "md5": hashlib.md5(blob).hexdigest(), "rows": len(rows)},
        "primary": primary,
        "field": field_names[primary],
        "not_reproduced": not_reproduced[primary],
        "fields": fields,
        "c": {"c137": lw.C_LIGHT, "cinf": None},
        "grid": {"r_min": grid.r[0], "r_max": grid.r[-1], "h": grid.h,
                 "points": grid.n},
        "summary": summary,
        # the primary field's entrants, for readers of the earlier shape
        "entrants": fields[primary]["entrants"],
    }
    return block, per_z


# ---------------------------------------------------------------------------
# the record's own walk, recovered: lowdin/ (tools/lowdin_recover.py)
# ---------------------------------------------------------------------------

LOWDIN_DIR = os.path.join(REPO, "lowdin")
LOWDIN_CHAIN = os.path.join(LOWDIN_DIR, "chain")
RECORD_TABLES = {
    # file -> (key, label, what it is, the record's own run or an extension)
    "LAMBDA-CHAIN.jsonl": ("chain", "the chain at c = 137.035999",
                           "nlchain.py 2 120: the walk on its own configuration at every step, the record's Lambda_chain re-derived", "record"),
    "LAMBDA-CINF-SEALED.jsonl": ("restart137", "the table the paper compared against, as sealed",
                                 "cinf.py walk 2 108 through runsealed.py: restart rows from the observed configuration, at c = 137.035999 -- "
                                 "the record's own fault F59.3 established that this driver's c never reached the field; the row label clight = 1e6 is the driver's, and false", "record"),
    "LAMBDA-CINF2.jsonl": ("restart_cinf", "restart rows at c -> inf",
                           "cinf2.py walk 2 108: the record's F59.3 remedy, c rebound where the field reads it; the record ran it on 13 rows, the other 94 are run here", "extension"),
    "LAMBDA-CINF-CHAIN.jsonl": ("chain_cinf", "the chain at c -> inf",
                                "nlchain.py 2 120 after cinf2's patch: the identical walk with the constant removed, which the paper describes and the record never ran chained", "extension"),
}


def _read_jsonl(path):
    rows = {}
    with open(path) as fh:
        for ln in fh:
            ln = ln.strip()
            if ln:
                r = json.loads(ln)
                rows[r["Z"]] = r
    return rows


def _tsv_rows(path):
    with open(path, encoding="utf-8") as fh:
        head = fh.readline().rstrip("\n").split("\t")
        return [dict(zip(head, ln.rstrip("\n").split("\t"))) for ln in fh if ln.strip()]


def record_walk_block():
    """The Löwdin project's own instrument, recovered from the chat export into lowdin/ by
    tools/lowdin_recover.py, and what it returns when run here: Lambda_chain to Z = 120
    checked step by step against every sealed step the sessions printed, the c -> inf table the
    paper compared against (re-derived as sealed, at the c the record's own fault F59.3 found it
    ran at), restart rows at a genuine c -> inf by the record's remedy, and the chain at c -> inf.
    Every value RECOVERED -- computed here by the record's instrument, whose text is recovered --
    and never flattened to READ. None when lowdin/chain is absent."""
    if not os.path.isdir(LOWDIN_CHAIN):
        return None, {}
    tables = {}
    for fn, (key, label, what, kind) in RECORD_TABLES.items():
        p = os.path.join(LOWDIN_CHAIN, fn)
        if os.path.exists(p):
            with open(p, "rb") as fh:
                blob = fh.read()
            tables[key] = {"file": fn, "label": label, "what": what, "kind": kind, "rows": _read_jsonl(p),
                           "bytes": len(blob), "md5": hashlib.md5(blob).hexdigest()}
    if "chain" not in tables:
        return None, {}
    runs = _tsv_rows(os.path.join(LOWDIN_CHAIN, "RUNS.tsv")) if os.path.exists(os.path.join(LOWDIN_CHAIN, "RUNS.tsv")) else []
    check = _tsv_rows(os.path.join(LOWDIN_CHAIN, "CHECK.tsv")) if os.path.exists(os.path.join(LOWDIN_CHAIN, "CHECK.tsv")) else []
    scores = _tsv_rows(os.path.join(LOWDIN_CHAIN, "SCORE.tsv")) if os.path.exists(os.path.join(LOWDIN_CHAIN, "SCORE.tsv")) else []
    ledger = _tsv_rows(os.path.join(LOWDIN_DIR, "LEDGER.tsv")) if os.path.exists(os.path.join(LOWDIN_DIR, "LEDGER.tsv")) else []
    sym = {z: s for s, z in populate.SYMBOL_TO_Z.items()}
    sym.update(SYMBOLS_ABOVE_108)
    chain = tables["chain"]["rows"]
    per_z = {}
    for Z in sorted(chain):
        d = {"Z": Z, "symbol": sym.get(Z, "Z%d" % Z), "settings": {}}
        for key, t in tables.items():
            r = t["rows"].get(Z)
            if r is None:
                continue
            d["settings"][key] = {"entrant": r["ent"], "D_ent": r["D_ent"], "margin": r["margin"],
                                  "order": [[c, v] for c, v in r["order"][:8]], "channels": len(r["order"]),
                                  "failed": sorted(r.get("fail", {})), "iterations": r.get("it_ref"),
                                  "rungs": r.get("rungs"), "observed": r.get("rec_ent"), "agrees": r.get("ok"),
                                  "reference": r.get("ref_cfg")}
        st = d["settings"]
        d["displaced"] = {
            "paper": (st["chain"]["entrant"] != st["restart137"]["entrant"]) if "restart137" in st else None,
            "restart_cinf": (st["restart137"]["entrant"] != st["restart_cinf"]["entrant"]) if "restart137" in st and "restart_cinf" in st else None,
            "chain_cinf": (st["chain"]["entrant"] != st["chain_cinf"]["entrant"]) if "chain_cinf" in st else None,
        }
        per_z[Z] = d
    ck = {int(r["Z"]): r for r in check}
    for Z in per_z:
        if Z in ck:
            per_z[Z]["sealed_check"] = {"verdict": ck[Z]["verdict"], "detail": ck[Z]["detail"]}
    verdicts = {}
    for r in check:
        verdicts[r["verdict"]] = verdicts.get(r["verdict"], 0) + 1
    displaced = {k: [{"Z": Z, "symbol": d["symbol"],
                      "at_c137": d["settings"]["chain" if k != "restart_cinf" else "restart137"]["entrant"],
                      "at_other": d["settings"]["restart137" if k == "paper" else ("restart_cinf" if k == "restart_cinf" else "chain_cinf")]["entrant"],
                      "observed": d["settings"]["chain"]["observed"]}
                     for Z, d in sorted(per_z.items()) if d["displaced"].get(k)]
                 for k in ("paper", "restart_cinf", "chain_cinf")}
    scored = [d for Z, d in per_z.items() if Z <= 108 and d["settings"]["chain"]["observed"]]
    agree = sum(1 for d in scored if d["settings"]["chain"]["agrees"])
    th = per_z.get(90, {}).get("settings", {})
    summary = {
        "rows": {k: len(t["rows"]) for k, t in tables.items()},
        "sealed_check": verdicts,
        "steps_agreeing_with_observed": {"agree": agree, "scored": len(scored),
                                         "note": "the chain's entrant against the observed configurations' gain at Z <= 108, step by step; "
                                                 "the record's ordering-clause score is nlcfg.py's, in RUNS.tsv"},
        "displaced": {k: [x["symbol"] for x in v] for k, v in displaced.items()},
        "displaced_detail": displaced,
        "thorium": {k: v["entrant"] for k, v in th.items()},
        "scorer": {r["key"]: {"config": r["config_score"], "step": r["step_score"],
                              "config_failures": [int(x) for x in r["config_failures"].split()],
                              "step_failures": [int(x) for x in r["step_failures"].split()],
                              "status": r["status"], "what": r["what"]} for r in scores},
    }
    ledger_summary = {"files": len(ledger), "statuses": {}, "sealed_matches": [r["file"] for r in ledger if "MATCH" in r.get("sealed_sha256", "")]}
    for r in ledger:
        ledger_summary["statuses"][r["status"]] = ledger_summary["statuses"].get(r["status"], 0) + 1
    block = {
        "status": populate.RECOVERED,
        "instrument": "lowdin/rt, recovered by tools/lowdin_recover.py from the project's own conversations",
        "note": "the code the walk ran on, read out of the export: every file written, edited and printed by the sessions' tool calls, rebuilt by "
                "replaying the edits and held against every printed window; where the sessions printed a sealed digest it is matched",
        "tables": {k: {kk: v[kk] for kk in ("file", "label", "what", "kind", "bytes", "md5")} | {"rows": len(v["rows"])} for k, v in tables.items()},
        "runs": [{k: r[k] for k in r} for r in runs],
        "ledger": ledger_summary,
        "summary": summary,
        "entrants": [{"Z": Z, "symbol": d["symbol"], **{k: v["entrant"] for k, v in d["settings"].items()},
                      "displaced_paper": d["displaced"]["paper"], "displaced_chain_cinf": d["displaced"]["chain_cinf"],
                      "displaced_restart_cinf": d["displaced"]["restart_cinf"], "sealed": (d.get("sealed_check") or {}).get("verdict")}
                     for Z, d in sorted(per_z.items())],
    }
    return block, per_z


def repair_block(relb, record, walk):
    """The finding on the paper's eleven, repaired by the author's decision of 2026-09-24: the
    displaced set the site states is the recovered instrument's own -- the chain at c -> inf
    against the chain at c = 137.035999, both run here by the record's code -- and the paper's
    eleven are carried as the reading the paper printed, superseded. Nothing here is READ from
    the paper: every figure is the recovered instrument's, RECOVERED. None when the record is
    absent, in which case the site falls back to the paper's eleven, READ."""
    if not record:
        return None
    sm = record["summary"]
    det = sm["displaced_detail"]["chain_cinf"]
    witnessed = [d for d in det if d["Z"] <= 108 and d["observed"]]
    unwitnessed = [d for d in det if not (d["Z"] <= 108 and d["observed"])]
    def side(d):
        if not d["observed"]:
            return "no ground configuration is measured beyond Z = 108; the row is unwitnessed at either setting"
        if d["at_other"] == d["observed"] and d["at_c137"] != d["observed"]:
            return "the c \u2192 \u221e entrant is the observed channel; the chain at c = 137.035999 departs from it"
        if d["at_c137"] == d["observed"] and d["at_other"] != d["observed"]:
            return "the c \u2192 \u221e entrant departs from the observed channel; the chain at c = 137.035999 holds it"
        if d["at_c137"] == d["observed"] == d["at_other"]:
            return "both settings hold the observed channel"
        return "neither setting holds the observed channel"
    hf = ((walk or {}).get("summary", {}).get("fields", {}).get("hf") or {}).get("displaced") or []
    hf_syms = [x["symbol"] for x in hf]
    paper_eleven = [e["symbol"] for e in relb["eleven"]]
    paper_det = sm["displaced_detail"]["paper"]
    return {
        "status": populate.RECOVERED,
        "decision": "the author's, 2026-09-24: the finding on the paper's eleven is repaired, not only recorded",
        "statement": "Repeated with the constant removed, the construction's entrant moves at thorium (6d to 5f, away from the "
                     "observed 6d), at rutherfordium (5f to 6d, the observed channel) and at Z = 120 (8s to 7d, beyond the last "
                     "measured element), and at no other element; silver and mercury do not move. The paper's eleven were the chain "
                     "measured against a second table that had run at c = 137.035999 in restart mode.",
        "displaced": [d["symbol"] for d in det],
        "witnessed": [d["symbol"] for d in witnessed],
        "unwitnessed": [d["symbol"] for d in unwitnessed],
        "detail": [dict(d, against_nature=side(d)) for d in det],
        "comparison": "the chain at c = 137.035999 against the chain at c \u2192 \u221e, the record's own instrument at both settings",
        "restart_displaced": sm["displaced"]["restart_cinf"],
        "paper_eleven": paper_eleven,
        "paper_eleven_status": ("withdrawn in the paper's corrected text: the elements where the chain differs from a restart walk at the same c, not from the constant"
                                if relb.get("paper_corrected") else
                                "superseded: the elements where the chain differs from a restart walk at the same c, not from the constant"),
        "paper_eleven_restart_holds_observed": sum(1 for d in paper_det if d["at_other"] == d["observed"]),
        "paper_eleven_displaced_here": [s for s in paper_eleven if s in {d["symbol"] for d in det}],
        "scorer": sm.get("scorer", {}),
        "reconstruction": {"hf_displaced": hf_syms, "record_set_within": all(d["symbol"] in hf_syms for d in det),
                           "note": "the site's reconstruction, run before the instrument was recovered, displaced these in the record's field; "
                                   "the recovered instrument's set is measured against it"},
        "paper_text": ("the paper's corrected text is the one this site renders; the eleven are carried as the reading it first printed and withdrew"
                       if relb.get("paper_corrected") else
                       "the paper's own sentence stands as printed on this site until the author reissues the paper; the plate marks it superseded"),
    }


# ---------------------------------------------------------------------------
# provenance
# ---------------------------------------------------------------------------

def _md5(path):
    h = hashlib.md5()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _member_row(name):
    with open(MEMBER_INDEX, encoding="utf-8") as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            if r["member"] == name:
                return r
    return None


def _manifest_row(suffix):
    with open(DRIVE_MANIFEST, encoding="utf-8") as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            if r["repo_path"].endswith(suffix):
                return r
    return None


def _witness_row(basename):
    """The released copy of a paper's PDF, as the mirror holds it.

    A title released twice is held twice: one copy under the plain name and one under
    `<stem>__<driveId><ext>`. Which of the two is the newer depends on the route that seated it
    (a full sync gives the newest copy the plain name; drive_sync.py --adopt refuses a path another
    Drive id holds, so it seats a newer copy under its id). The witness is therefore the copy Drive
    modified last, whichever name it has, and an older release never answers for a newer text."""
    stem, ext = os.path.splitext(basename)
    held = []
    with open(DRIVE_MANIFEST, encoding="utf-8") as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            name = r["repo_path"].rsplit("/", 1)[-1]
            if name == basename or name == "%s__%s%s" % (stem, r["drive_id"], ext):
                held.append(r)
    return max(held, key=lambda r: r["drive_modified"]) if held else None


SITE_URL = "https://lach-matt.github.io/Claude-Method-Works/"
SITE_AUTHOR = "Lach, M."
PAPERS_JS = "papers.js"
PAPERS_PREFIX = "window.__mi = window.__mi || {}; window.__mi.papers = "
# where each released paper's figures live, as extracted/LEDGER.tsv names the
# archive: the paper cites `figures/<name>` and more than one archive holds a
# file of that name, so the paper's own delivery is named here
PAPER_FIGURE_ARCHIVES = {
    "THE-LOWDIN-SOLUTION-2.md": "The_Method_1_6_figures.zip",
    "The_Three_Body_Problem_for_Unknown_Masses_Lach-2.md": "THREEBODY-DELIVERY-1/THREEBODY-DELIVERY-1.zip",
}
PAPER_SLUGS = {
    "THE-LOWDIN-SOLUTION-2.md": "lowdin",
    "The_Three_Body_Problem_for_Unknown_Masses_Lach-2.md": "three-body",
}
# papers the author has named as released to the site but whose file is not
# in the repository: a slot on the site, held: false, never a fabricated body
PAPER_SLOTS = []
# papers released to the site from the research tree rather than the store: the
# author's own text, in the repository under research/, with no ledger row to
# check against -- so the md5 is measured at build and the file's last commit
# recorded beside it, and a PDF beside the text is carried as a download
_OWN_SECTION_MARKS = {r"\b[Ss]ections?\s+\d", r"§\s?\d"}
RESEARCH_PAPERS = {
    "research/warp-drive/paper/THE-HIERARCHY-LAW.md": {
        "slug": "languages", "short": "the hierarchy law paper",
        "pdf": "research/warp-drive/paper/pdf/THE-HIERARCHY-LAW.pdf",
    },
    # the index of first-order indexes: the paper on the indexes this site carries. Its text
    # cites the unpublished record at four sites -- three citations of one register entry and
    # the research tree's own directory in the reproduction appendix -- and the site cites
    # nothing from the books, so those four are masked at build, each with a visible mark,
    # and the count is recorded on the paper's plate; its PDF is the paper as written and is
    # withheld until the author reissues it without them
    "research/warp-drive/paper/THE-INDEX-OF-FIRST-ORDER-INDEXES.md": {
        "slug": "indexes", "short": "the index of first-order indexes paper",
        "pdf": "research/warp-drive/paper/pdf/THE-INDEX-OF-FIRST-ORDER-INDEXES.pdf", "pdf_withheld": True,
        "mask": [("Register 1306's banked observed ground configurations", "the banked observed ground configurations [source withheld on this site]", "a citation of an unpublished record"),
                 (", register 1306", " [source withheld on this site]", "a citation of an unpublished record"),
                 ("in recovered/", "in the level-capture directory [path withheld on this site]", "a path into the unpublished store"),
                 ("is LW1-ground.py'", "is the observed configurations table's [name withheld on this site]", "a member's file name"),
                 ("is LW1-...", "is the observed configurations table's [name withheld on this site] ...", "a member's file name"),
                 ("`research/warp-drive/`", "`research/`", "the research tree's directory")],
        # the paper's own vocabulary, which the guard's blunt patterns also catch and which cites nothing:
        # the overlap ruling is the tree's own, a seated member is a member of a seated index, "this
        # corpus" is the tree's own numbers, and the handoff documents are named as what was withdrawn
        "own_terms": {r"\brulings?\b", r"\bseated members?\b", r"\bcorpus\b", r"\bhandoffs?\b"},
    },
    # the ten papers built from the books for this site (papers/method/, 2026-09): each carries its
    # own figures in its directory, its PDF in papers/method/pdf/, and was written under the
    # contract in papers/method/PAPER-SPEC.md, whose lint mirrors this guard; the figures are copied
    # from the paper's directory and their md5 measured at build, there being no ledger row
    "papers/method/01-closure-law/PAPER.md": {
        "slug": "closure-law", "short": "the closure-law paper",
        "pdf": "papers/method/pdf/01-closure-law.pdf", "own_figures": True, "origin": "the repository's papers directory",
    },
    "papers/method/02-lambda/PAPER.md": {
        "slug": "lattice", "short": "the lattice paper",
        "pdf": "papers/method/pdf/02-lambda.pdf", "own_figures": True, "origin": "the repository's papers directory",
    },
    "papers/method/03-bracket/PAPER.md": {
        "slug": "bracket", "short": "the bracket paper",
        "pdf": "papers/method/pdf/03-bracket.pdf", "own_figures": True, "origin": "the repository's papers directory",
    },
    "papers/method/04-seaton/PAPER.md": {
        "slug": "polarisation-ratio", "short": "the polarisation-ratio paper",
        "pdf": "papers/method/pdf/04-seaton.pdf", "own_figures": True, "origin": "the repository's papers directory",
    },
    "papers/method/05-tower/PAPER.md": {
        "slug": "tower", "short": "the tower paper",
        "pdf": "papers/method/pdf/05-tower.pdf", "own_figures": True, "origin": "the repository's papers directory",
    },
    "papers/method/06-order-recovery/PAPER.md": {
        "slug": "order-recovery", "short": "the order-recovery paper",
        "pdf": "papers/method/pdf/06-order-recovery.pdf", "own_figures": True, "origin": "the repository's papers directory",
    },
    "papers/method/07-wall-janet/PAPER.md": {
        "slug": "parent-term-wall", "short": "the parent-term wall paper",
        "pdf": "papers/method/pdf/07-wall-janet.pdf", "own_figures": True, "origin": "the repository's papers directory",
    },
    "papers/method/08-chemical-index/PAPER.md": {
        "slug": "chemical-index", "short": "the chemical-index paper",
        "pdf": "papers/method/pdf/08-chemical-index.pdf", "own_figures": True, "origin": "the repository's papers directory",
    },
    "papers/method/09-occupation-hull/PAPER.md": {
        "slug": "occupation-law", "short": "the occupation-law paper",
        "pdf": "papers/method/pdf/09-occupation-hull.pdf", "own_figures": True, "origin": "the repository's papers directory",
    },
    "papers/method/10-beyond-the-atom/PAPER.md": {
        "slug": "closure-beyond", "short": "the closure-beyond-the-atom paper",
        "pdf": "papers/method/pdf/10-beyond-the-atom.pdf", "own_figures": True, "origin": "the repository's papers directory",
    },
    # Everything Is Relative (2026-10-16): released to the Prints & Proofs folder and merged to the
    # research tree on main after the commit --warp-root pins for the particle indexes, so it is read
    # from the repository's own tree (from_repo) with its own last commit. Its title block is a YAML
    # front-matter header, read by _front_matter. The guard's one hit outside its own section marks is
    # a journal page, "ApJL 848 (2017) L13" in its references, which the line-reference pattern also
    # catches and which cites nothing from the books
    "research/warp-drive/paper/EVERYTHING-IS-RELATIVE.md": {
        "slug": "everything-is-relative", "short": "the everything-is-relative paper",
        "pdf": "research/warp-drive/paper/pdf/EVERYTHING-IS-RELATIVE.pdf", "from_repo": True,
        "own_terms": {r"\bL\d{2,5}\b(?![.\d])"},
    },
    # the twenty-six constants paper (2026-12-04): the author's manuscript on Baez's twenty-six
    # dimensionless constants, verified adversarially, repaired and set under the contract in
    # papers/method/PAPER-SPEC.md, in the research tree beside its check, figures, source map and
    # audit. Read from the repository's own tree (from_repo), its figures from its own directory
    # (own_figures). Its PDF is the render of that text. The author's five decisions were applied the
    # same day (the title kept, a 1 meV benchmark, the readout hypothesis completed and set against
    # published bounds) and the PDF of that edition released to the Prints & Proofs folder and seated
    # in the mirror by drive_sync.py --adopt, so its plate carries the witness like the others. His two
    # further decisions of that day (the completion kept with its limit read from the published curve;
    # the chain, the bridges, the survey, the law clause by clause and the edition restored, the
    # manifest appendix given as a ledger) made a second edition, released and adopted the same way
    # beside the first: the mirror holds both and _witness_row answers with the newer
    "research/warp-drive/paper/constants26/PAPER.md": {
        "slug": "constants", "short": "the twenty-six constants paper",
        "pdf": "research/warp-drive/paper/pdf/HIERARCHY-OF-THE-26-CONSTANTS.pdf", "from_repo": True, "own_figures": True,
        "lead": "the paper as seated",
    },
    # the positive-geometry index paper (2026-12-04): the author's PIRM manuscript, an index of eight
    # windows of positive geometry beside the constants index and the hierarchy law, verified
    # adversarially, repaired and set under the same contract, in the research tree beside its check,
    # figures, source map and audit. Read from the repository's own tree (from_repo), its figures from
    # its own directory (own_figures). Its PDF is the render of that text, released to the Prints &
    # Proofs folder on the author's approval the same day and adopted in the mirror (ok-adopted), so
    # its plate carries that row as its witness and the PDF is not re-rendered without a new release.
    # Retitled by the author on 2026-12-05 and released again under a file name of the new title; the
    # first release (THE-POSITIVITY-INVARIANT-RELATIONAL-MANIFOLD.pdf) stays in the mirror, superseded
    "research/warp-drive/paper/pirm/PAPER.md": {
        "slug": "pirm", "short": "the positive-geometry index paper",
        "pdf": "research/warp-drive/paper/pdf/INDEX-AND-LEDGER-OF-POSITIVE-GEOMETRIES.pdf", "from_repo": True, "own_figures": True,
        "lead": "the paper as seated",
    },
    # the reader's edition of Five-Dimensional Vaidya Black Holes as High-Frequency Limits of Vacuum Spacetimes
    # (2026-12-13), put on the site from the repository: no copy went to the Prints & Proofs folder, so its
    # PDF is the repository's render, at the commit that last changed it, and no witness is looked for or
    # claimed (release: repository). 10.6 MB of text in 58 chapters, two appendices and the
    # references: it is read in chapters (edition_record), each rendered by the edition's own renderer. Its
    # own terms are three, each excused only where the narrower pattern beside it matches: its numbered
    # sections ("Section 14.3", its own and those of the works it cites; capital S, one space -- the 3,408
    # hits), the mathematical "bundle(s)" (vector, cotangent, cosphere bundles; 181), and one section sign,
    # "§3.7", inside its quotation of Hintz's Remark 4.9, which cites his paper and not the books
    "research/warp-drive/paper/reader/PAPER.md": {
        "slug": "vaidya", "short": "the five-dimensional Vaidya paper (reader's edition)",
        "pdf": "research/warp-drive/paper/pdf/FIVE-DIMENSIONAL-VAIDYA-READERS-EDITION.pdf", "from_repo": True,
        "release": "repository", "lead": "the reader's edition as assembled",
        "edition": {"renderer": "research/warp-drive/paper/reader/render/build_html.py"},
        "own_terms": {r"\b[Ss]ections?\s+\d": r"\bSections?\s\d+(?:\.\d+)*",
                      r"\bbundles?\b": r"\bbundles?\b",
                      r"§\s?\d": r"the discussion in §3\.7 applies with only straightforward notational modifications"},
    },
}
# the edition history the site shows: the commits that changed public/ or the
# generator, each with a note written for the site (the commit subjects are
# git's record, not the site's, and are not shipped)
EDITION_NOTES = {
    "745414d": "first page",
    "a4cd621": "interactive index, first pass",
    "ef7b325": "touch-first site; data as script files; solver suite; coefficient calculator",
    "86276a0": "the relativistic limit as a seventh mode; the bounds facet",
    "d415284": "mode 7 asserts both directions, thorium the null-difference control",
    "0360a25": "the Löwdin delivery's reply cited from the store",
    "e9b77f6": "the Löwdin walk reconstructed beside the paper, at both settings",
    "5755759": "a Hartree-Fock field with non-local exchange, in progress",
    "ab7a374": "the walk in the paper's own Hartree-Fock field, 476 rows",
    "5e55930": "the thirty-six cells carry their definitions; helium's placement offered",
    "fc8bcdb": "the lattice in three dimensions: every element its slab, rotatable and zoomable",
    "81bd08e": "particles and binders; references linked by construction; the muon balance as a mode",
    "3f71e96": "set like a reference work: type, palette, frame",
    "337b922": "the index's cells drawn as a table, not a grid",
    "3c1abef": "the lattice drawn as a figure: fitted, grounded, labelled",
    "07f9ff7": "the lattice's cells as nodes",
    "2d0d5e3": "the public build: the site cites nothing from the unpublished books",
}


# Every short commit hash the build records is this long. Git's own default is not a length: it
# grows with the object count (nine here at about 74,000 objects, where the records once carried
# eight) and shrinks in a shallow clone, so a record and a later build disagreed with nothing changed.
# --abbrev overrides any configured core.abbrev; git still lengthens a hash that would be ambiguous.
SHORT_HASH = 9


def _git_history():
    """The commits that changed the site, oldest first: date, short hash and
    the number of files each touched under public/ or the generator."""
    try:
        out = subprocess.run(["git", "log", "--abbrev=%d" % SHORT_HASH, "--date=short", "--format=%H%x09%h%x09%ad", "--",
                              "public/", "tools/webindex.py"],
                             cwd=REPO, capture_output=True, text=True, check=True)
    except Exception:  # noqa: BLE001 -- provenance is best effort
        return []
    rows = []
    for ln in out.stdout.strip().split("\n"):
        if not ln.strip():
            continue
        full, short, date = ln.split("\t")
        try:
            files = subprocess.run(["git", "show", "--format=", "--name-only", full, "--",
                                    "public/", "tools/webindex.py"],
                                   cwd=REPO, capture_output=True, text=True, check=True).stdout.split()
        except Exception:  # noqa: BLE001
            files = []
        rows.append({"date": date, "commit": short, "files": len(files),
                     "url": "https://github.com/lach-matt/Claude-Method-Works/commit/" + full,
                     "note": next((n for k, n in EDITION_NOTES.items() if short.startswith(k)), None)})
    rows.reverse()
    return rows


def cite_block(head):
    year = _dt.datetime.now(_dt.timezone.utc).year
    return {"author": SITE_AUTHOR, "title": SITE_TITLE, "year": year, "url": SITE_URL,
            "commit": head,
            "text": "%s (%d). %s, edition %s. %s" % (SITE_AUTHOR, year, SITE_TITLE, head or "?", SITE_URL),
            "bibtex": "@misc{lach%d_method_index,\n  author = {Lach, M.},\n  title = {%s},\n"
                      "  year = {%d},\n  howpublished = {\\url{%s}},\n  note = {edition %s}\n}"
                      % (year, SITE_TITLE, year, SITE_URL, head or "?")}


# --- a small Markdown renderer for the released papers -----------------------
_MD_INLINE = [
    (re.compile(r"!\[([^\]]*)\]\(([^)]+)\)"), lambda m, ctx: ctx["img"](m.group(1), m.group(2))),
    # a link only where the target is an address: the papers write operators applied to sets as
    # cl[L](X), which a bare [text](target) rule turned into a link to a page named X
    (re.compile(r"\[([^\]]+)\]\(((?:https?://|mailto:|#|\.{0,2}/)[^)\s]+)\)"), lambda m, ctx: '<a href="%s" target="_blank" rel="noopener noreferrer">%s</a>' % (m.group(2), m.group(1))),
    (re.compile(r"`([^`]+)`"), lambda m, ctx: "<code>%s</code>" % m.group(1)),
    (re.compile(r"\*\*\*(.+?)\*\*\*"), lambda m, ctx: "<b><i>%s</i></b>" % m.group(1)),
    # ***Label.** text*: a bold label opening an italic run, as the Löwdin paper sets its captions, nested as
    # GitHub nests it. The two rules below read it as <b><i>Label.</b> text</i>, which no parser nests as written
    (re.compile(r"\*\*\*(.+?)\*\*(?!\*)(.+?)(?<![\s*])\*(?![\w*])"), lambda m, ctx: "<i><b>%s</b>%s</i>" % (m.group(1), m.group(2))),
    (re.compile(r"\*\*(.+?)\*\*"), lambda m, ctx: "<b>%s</b>" % m.group(1)),
    (re.compile(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])"), lambda m, ctx: "<i>%s</i>" % m.group(1)),
]


_MD_ESCAPE = re.compile(r"\\([!-/:-@\[-`{-~])")
_INLINE_HTML = ("b", "i", "sup", "sub")
# a paragraph the paper wraps in <div class='abstract'>: the wrapper is its markup, not its words
_ABSTRACT_DIV = re.compile(r"""\A<div class=(['"])abstract\1>(.*)</div>\Z""", re.S)


def _md_inline(text, ctx):
    # a backslash escape outside a code span is its character, as GitHub reads it (π\[F\] is
    # π[F], R\_{tr} is R_{tr}): held out of the inline rules as a private-use mark, restored at the end
    held = []

    def _hold(m):
        held.append(m.group(1))
        return "\ue000%d\ue001" % (len(held) - 1)
    text = "".join(p if k % 2 else _MD_ESCAPE.sub(_hold, p) for k, p in enumerate(re.split(r"(`[^`]+`)", text)))
    text = html_escape(text)
    # the few inline tags a paper writes as HTML are its markup, and its own PDF sets them so: <b>, <i>,
    # <sup> and <sub>, written bare and balanced in the text they sit in, outside a code span. They were
    # shown as text (z<sup>q</sup> printed with its tags). Anything else in angle brackets stays text
    for tag in _INLINE_HTML:
        o, c = "&lt;%s&gt;" % tag, "&lt;/%s&gt;" % tag
        parts = re.split(r"(`[^`]+`)", text)
        if sum(x.count(o) for x in parts[::2]) and sum(x.count(o) for x in parts[::2]) == sum(x.count(c) for x in parts[::2]):
            text = "".join(x if k % 2 else x.replace(o, "<%s>" % tag).replace(c, "</%s>" % tag) for k, x in enumerate(parts))
    # identifiers first, so a link's own URL is not re-linked inside a tag
    text = ARXIV_NEW.sub(lambda m: '<a href="https://arxiv.org/abs/%s" target="_blank" rel="noopener noreferrer">%s</a>' % (m.group(1), m.group(0)), text)
    text = _ARXIV_OLD_INLINE.sub(lambda m: '<a href="https://arxiv.org/abs/%s" target="_blank" rel="noopener noreferrer">%s</a>' % (m.group(1), m.group(0)), text)
    text = re.sub(r"(?<![/\w])(10\.\d{4,9}/(?:[^\s\"'<>,;()\]]|\([^\s()<>\"',;\]]*\))+)", lambda m: '<a href="https://doi.org/%s" target="_blank" rel="noopener noreferrer">%s</a>' % (m.group(1).rstrip("."), m.group(1)), text)
    for rx, fn in _MD_INLINE:
        text = rx.sub(lambda m, fn=fn: fn(m, ctx), text)
    return re.sub("\ue000(\\d+)\ue001", lambda m: html_escape(held[int(m.group(1))]), text) if held else text


def html_escape(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def _slugify(t):
    t = re.sub(r"<[^>]+>", "", t)
    t = re.sub(r"[^A-Za-z0-9]+", "-", t).strip("-").lower()
    return t[:60] or "s"


def _table_cells(row):
    """A pipe-table row's cells: split on the unescaped pipes, each escaped pipe (\\|) a literal
    one in its cell, as GitHub's tables read it -- inside a code span too."""
    row = row.strip()
    if row.startswith("|"):
        row = row[1:]
    if row.endswith("|") and not row.endswith("\\|"):
        row = row[:-1]
    return [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", row)]


# the longest cell a column may hold, as text, and still be set on one line (md_to_html)
PROSE_CELL = 40

# A paper's figure, as the papers write one: an image in a paragraph of its own with its caption the paragraph
# under it, the one that opens "Figure N" or "Fig. N" (plain, bold, italic or both), or the caption after the
# image in the image's own paragraph. Set as <figure> with the caption its <figcaption>, which is what it is,
# and an image the paper gives no alt text, or only a label ("Figure 1a"), takes the first sentence of its
# caption as alt, whole and without its label, which the caption under it prints, and of a figure in panels the
# first sentence of each panel the caption names besides ("(a)", "Left:", "Upper:", "Below,", "The inset"), so
# that no panel goes undescribed: the image and the text that says what it shows, as Bing's guidelines ask
# ("alt text", "captions", "semantic HTML elements"). A caption's label is followed by a full
# stop or a colon ("Figure 4." or "Fig. 4:"), as all 57 captions of the papers' are, so a paragraph of the text
# that opens "Figure 4 shows" under an image stays the text's (Graphify's review of PR #145, the same day;
# until then the alt was the caption cut at 160 characters, and 46 of 57 stopped mid-sentence; and its second
# review, of that repair, found the first sentence of a caption in panels describing the first panel alone, which
# 16 of the 18 figures naming two or more panels did). An image alone in its paragraph whose alt is a panel's label
# ("Figure 1b") takes the paragraph under it as its caption when that opens with the panel's mark ("(b)"), as
# the Löwdin paper prints its Figure 1b. A caption the paper writes as alt text takes its alt by the same rule,
# without the label the caption now prints. Until 2026-12-22 none of the 61 images on the papers' pages sat in a <figure> and 51 had an empty
# alt. A list of figures, an item each (a label, the image, its caption), fills each image's alt from its item.
# A paper that writes its caption as the image's alt text, as pandoc reads one (![**Figure 1.** caption](f.png)
# alone in its paragraph: the closure-beyond paper's four), has that text set as the caption too: its PDF prints
# it, and the site had shown it to no reader. An alt that is a bare label ("Figure 1b") is not a caption
_FIG_LABEL = r"(?:<[bi]>)*\s*Fig(?:ure|\.)\s*\d"
# a caption's label: the number, then a full stop or a colon, inside or outside its bold or italic
_FIG_CAPTION = r"(?:<[bi]>)*\s*Fig(?:ure|\.)\s*\d+[a-z]?(?:\s*</[bi]>)*\s*[.:]"
_FIG_IMGS = re.compile(r"\A<p>((?:<img [^>]*>\s*)+)</p>\Z")
_FIG_CAP = re.compile(r"\A<p>(%s.*)</p>\Z" % _FIG_CAPTION, re.S)
_FIG_ONE = re.compile(r"\A<p>((?:<img [^>]*>\s*)+)(%s.*)</p>\Z" % _FIG_CAPTION, re.S)
_FIG_ALT = re.compile(r'\A<p>(<img [^>]*\balt="(Fig(?:ure|\.)\s*\d+[a-z]?\.?)( [^"]*[^"\s][^"]*)"[^>]*>)</p>\Z')
# an image alone whose alt is a panel's label, and the paragraph under it, which opens with that panel's mark
_FIG_SUB = re.compile(r'\A<p>(<img [^>]*\balt="Fig(?:ure|\.)\s*\d+([a-h])"[^>]*>)</p>\Z')
_FIG_SUBCAP = r"\A<p>((?:<[bi]>)*\s*\(%s\)\s.*)</p>\Z"
# the figures so set over every page, the selftest's count: measured at the build of 2026-12-22
PAGE_FIGURES = 58


# an alt's text: the caption's label taken off ("Figure 1.", "Fig. 3 —"), then its first sentence, whole: the
# text up to the first full stop, question or exclamation mark followed by a space and a capital, a bracket or
# a quotation mark, so a decimal, "Fig. 3" or a lower-case word after an abbreviation does not end it. A caption
# that names panels, each at the start of a sentence, gives the first sentence of its lead, if it has one, and
# the first sentence of each panel, its mark kept; a lone panel's mark is a label and is taken off with the other
_ALT_LABEL = re.compile(r"\A\s*Fig(?:ure|\.)\s*\d+[a-z]?\s*(?:[.:]|[\u2014\u2013-])?\s*")
_SENTENCE_END = re.compile(r"[.!?](?=\s+[A-Z(\"'\u2018\u201c])")
_PANEL = re.compile(r"\([a-h]\)\s|(?:(?:Centre|Center|Middle) (?:left|right)|Left|Right|Top|Bottom|Upper|Lower|Centre|Center"
                    r"|Middle|Inset)(?: panel)?:\s|(?:Below|Above),\s|The inset\b")
_BARE_ALT = re.compile(r'\balt="(?:Fig(?:ure|\.)\s*\d+[a-z]?\.?)?"')


def _first_sentence(t):
    end = _SENTENCE_END.search(t)
    return t[:end.end()] if end else t


def _alt_text(caption):
    body = _ALT_LABEL.sub("", caption, count=1).strip() or caption.strip()
    starts = [0] + [m.end() + len(body[m.end():]) - len(body[m.end():].lstrip()) for m in _SENTENCE_END.finditer(body)]
    panels = [k for k in starts if _PANEL.match(body, k)]
    if not panels:
        return _first_sentence(body)
    cuts = ([0] if panels[0] else []) + panels
    parts = [_first_sentence(body[a:b].strip()) for a, b in zip(cuts, cuts[1:] + [len(body)])]
    if len(parts) == 1:
        parts = [re.sub(r"\A\([a-h]\)\s+", "", parts[0])]
    return " ".join(parts)


def _alt_from(fragment, caption):
    """The fragment with an alt that is empty, or a bare label, filled from the caption; any other alt is the paper's."""
    alt = _attr(_alt_text(_text_of(caption)))
    return _BARE_ALT.sub(lambda m: 'alt="%s"' % alt, fragment)


def _figures(blocks):
    """md_to_html's blocks with each figure set as one, as the note above says."""
    out, i = [], 0
    while i < len(blocks):
        b = blocks[i]
        one, imgs = _FIG_ONE.match(b), _FIG_IMGS.match(b)
        cap = _FIG_CAP.match(blocks[i + 1]) if imgs and i + 1 < len(blocks) else None
        if one or cap:
            im, c = (one.group(1), one.group(2)) if one else (imgs.group(1), cap.group(1))
            out.append("<figure>%s<figcaption>%s</figcaption></figure>" % (_alt_from(im.strip(), c), c.strip()))
            i += 1 if one else 2
            continue
        alone = _FIG_ALT.match(b)
        if alone:
            im, label, rest = alone.groups()
            alt = _attr(_alt_text(_text_of(label + rest)))
            out.append("<figure>%s<figcaption><b>%s</b>%s</figcaption></figure>"
                       % (re.sub(r'\balt="[^"]*"', lambda m: 'alt="%s"' % alt, im, count=1), label, rest))
            i += 1
            continue
        sub = _FIG_SUB.match(b)
        cap = re.match(_FIG_SUBCAP % sub.group(2), blocks[i + 1], re.S) if sub and i + 1 < len(blocks) else None
        if cap:
            out.append("<figure>%s<figcaption>%s</figcaption></figure>" % (_alt_from(sub.group(1), cap.group(1)), cap.group(1).strip()))
            i += 2
            continue
        if b.startswith(("<ul>", "<ol>")):
            b = re.sub(r"<li>(.*?)</li>", lambda m: "<li>%s</li>" % (
                _alt_from(m.group(1), re.sub(r"<img [^>]*>", "", m.group(1)))
                if re.match(_FIG_LABEL, m.group(1)) and m.group(1).count("<img ") == 1 else m.group(1)), b, flags=re.S)
        out.append(b)
        i += 1
    return out


# A title's subtitle, as two papers write one: the heading straight under the title and two or more levels
# below it ("# Title", then "### Subtitle"). As a heading it skips a level of the page's outline, an <h1> and
# then an <h3>, which Bing's guidelines ask a page not to do ("logical <H1> – <H6> heading hierarchy"), and it
# heads no section. So the two are set as the title's <hgroup>, the subtitle a paragraph in it keeping its
# id: the paper's headings still name it, and its contents still link to it
_SUBTITLE = re.compile(r"\A(\s*<h1\b[^>]*>.*?</h1>)\s*<h([3-6])( id=\"[^\"]*\")?>(.*?)</h\2>", re.S)


def _subtitle(html):
    return _SUBTITLE.sub(lambda m: '<hgroup>%s\n<p class="subtitle"%s>%s</p></hgroup>' % (m.group(1).strip(), m.group(3) or "", m.group(4)),
                         html, count=1)


def md_to_html(text, ctx):
    """Headings, paragraphs, lists, blockquotes, fenced code, pipe tables,
    rules and images, with the inline forms above. Not a Markdown engine; the
    two released papers use no more than this, and the selftest asserts the
    render carries every heading of the source."""
    out, headings = [], []
    lines = text.split("\n")
    i, n = 0, len(lines)
    para = []

    def flush():
        if para:
            body = " ".join(x.strip() for x in para)
            am = _ABSTRACT_DIV.match(body)
            out.append(('<p class="abstract">%s</p>' if am else "<p>%s</p>") % _md_inline(am.group(2) if am else body, ctx))
            para.clear()
    while i < n:
        ln = lines[i]
        st = ln.strip()
        if st.startswith("```"):
            flush()
            j = i + 1
            code = []
            while j < n and not lines[j].strip().startswith("```"):
                code.append(lines[j]); j += 1
            out.append("<pre><code>%s</code></pre>" % html_escape("\n".join(code)))
            i = j + 1
            continue
        m = re.match(r"^(#{1,6})\s+(.*)$", st)
        if m:
            flush()
            lvl, txt = len(m.group(1)), _md_inline(m.group(2).strip(), ctx)
            hid = "h-%d-%s" % (len(headings) + 1, _slugify(m.group(2)))
            headings.append({"level": lvl, "text": re.sub(r"<[^>]+>", "", txt), "id": hid})
            out.append('<h%d id="%s">%s</h%d>' % (lvl, hid, txt, lvl))
            i += 1
            continue
        if re.match(r"^(-{3,}|\*{3,}|_{3,})$", st):
            flush(); out.append("<hr>"); i += 1; continue
        if st.startswith("|") and i + 1 < n and re.match(r"^\|?\s*:?-{2,}", lines[i + 1].strip()):
            flush()
            hdr = _table_cells(st)
            j = i + 2
            body = []
            while j < n and lines[j].strip().startswith("|"):
                body.append(_table_cells(lines[j])); j += 1
            # a column of prose wraps; a column of figures or labels stays on one line. The stylesheet sets
            # every cell of a table on one line, which is right for the site's tables of numbers and wrong
            # for a paper's table of sentences: a ledger of eight rows became eight lines several screens
            # wide. A column is prose when any cell of its body, read as text, is longer than
            # PROSE_CELL characters, and its cells and its heading then carry the site's own class for
            # a cell that wraps
            hcells = [_md_inline(c, ctx) for c in hdr]
            bcells = [[_md_inline(c, ctx) for c in r] for r in body]
            prose = [any(k < len(r) and len(re.sub(r"<[^>]+>", "", r[k])) > PROSE_CELL for r in bcells)
                     for k in range(max([len(hcells)] + [len(r) for r in bcells]))]
            cls = lambda k: ' class="wrap"' if prose[k] else ""  # noqa: E731
            out.append('<div class="tbl-wrap"><table class="t"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (
                "".join("<th%s>%s</th>" % (cls(k), c) for k, c in enumerate(hcells)),
                "".join("<tr>%s</tr>" % "".join("<td%s>%s</td>" % (cls(k), c) for k, c in enumerate(r)) for r in bcells)))
            i = j
            continue
        if st.startswith(">"):
            flush()
            q = []
            while i < n and lines[i].strip().startswith(">"):
                q.append(lines[i].strip()[1:].strip()); i += 1
            out.append("<blockquote>%s</blockquote>" % "".join("<p>%s</p>" % _md_inline(x, ctx) for x in " ".join(q).split("  ") if x.strip()))
            continue
        lm = re.match(r"^(\s*)([-*]|\d+[.)])\s+(.*)$", ln)
        if lm:
            flush()
            ordered = lm.group(2)[0].isdigit()
            items = []
            while i < n:
                lm2 = re.match(r"^(\s*)([-*]|\d+[.)])\s+(.*)$", lines[i])
                if lm2:
                    items.append(lm2.group(3)); i += 1
                # a continuation line, indented or lazy as GitHub reads it: any non-blank line that
                # does not open a block of its own (a heading, fence, quote, table or rule)
                elif lines[i].strip() and items and (lines[i].startswith("  ") or not re.match(r"^(#{1,6}\s|```|>|\||(-{3,}|\*{3,}|_{3,})$)", lines[i].strip())):
                    items[-1] += " " + lines[i].strip(); i += 1
                # a loose list, as GitHub reads it: blank lines between items do not end the list when
                # the next line that is not blank is an item of the same kind. Without this every item
                # of a numbered list written with a blank line between its items is a list of its own,
                # and a browser numbers each of them 1
                elif not lines[i].strip() and items:
                    j = i
                    while j < n and not lines[j].strip():
                        j += 1
                    nx = re.match(r"^(\s*)([-*]|\d+[.)])\s+(.*)$", lines[j]) if j < n else None
                    if nx and nx.group(2)[0].isdigit() == ordered and not re.match(r"^(-{3,}|\*{3,}|_{3,})$", lines[j].strip()):
                        i = j
                    else:
                        break
                else:
                    break
            tag = "ol" if ordered else "ul"
            out.append("<%s>%s</%s>" % (tag, "".join("<li>%s</li>" % _md_inline(x, ctx) for x in items), tag))
            continue
        if not st:
            flush(); i += 1; continue
        para.append(ln)
        i += 1
    flush()
    return _subtitle("\n".join(_figures(out))), headings


def _ledger_figure(name, archive_hint):
    """The extracted figure a paper cites by `figures/<name>`, from the ledger
    row of the paper's own archive; None when the ledger holds no such row."""
    with open(os.path.join(REPO, "extracted", "LEDGER.tsv"), encoding="utf-8") as fh:
        rows = [r for r in csv.DictReader(fh, delimiter="\t")
                if os.path.basename(r["member"]) == name and r["disposition"] in ("EXTRACTED", "DUP-OF-EXTRACTED")]
    rows = [r for r in rows if archive_hint in r["source"]] or rows
    for r in rows:
        path = os.path.join(REPO, r["target_path"])
        if os.path.exists(path):
            return {"path": path, "md5_recorded": r["md5"], "bytes": int(r["size_bytes"])}
    return None


def research_path(rel, warp_root=None):
    """Where a research-tree file is read from: the tree at --warp-root when one is
    given (the site is built from the other session's branch before it merges),
    else the repository's own copy."""
    root = warp_root or WARP_ROOT
    if rel.startswith("research/warp-drive/"):
        return os.path.join(root, rel[len("research/warp-drive/"):])
    return os.path.join(REPO, rel)


def research_commit(rel, warp_root=None):
    """The last commit that touched a research-tree file: the repository's own record
    where the file is read from this checkout, else the commit the caller named for the tree.
    Only a path under research/warp-drive/ is read from --warp-root (research_path), so only
    such a path takes the named commit; papers/method/ is always this checkout's."""
    if os.path.isfile(os.path.join(REPO, rel)) and (not rel.startswith("research/warp-drive/") or warp_root is None
                                                    or os.path.abspath(warp_root) == os.path.abspath(WARP_ROOT)):
        return _git_last_commit(rel)
    return WARP_COMMIT or _git_last_commit(rel)


def papers_block(out_dir=OUT, write=True, log=print, warp_root=None):
    """The released papers as the site reads them: each rendered to HTML at
    build from its seated text (the text is the author's own and is shipped as
    written), its headings as a table of contents, its figures copied from the
    extracted tree with their ledger md5, and every arXiv or DOI identifier it
    prints. Written to data/papers.js, loaded on demand."""
    papers = []
    for fn, short in PUBLIC_PAPERS.items():
        path = os.path.join(MEMBERS, fn)
        with open(path, "rb") as fh:
            raw = fh.read()
        text = raw.decode("utf-8")
        slug = PAPER_SLUGS[fn]
        figs = []
        figdir = os.path.join(out_dir, "papers", slug, "figures")

        def img(alt, src, _slug=slug, _figs=figs, _figdir=figdir, _fn=fn):
            name = os.path.basename(src)
            f = _ledger_figure(name, PAPER_FIGURE_ARCHIVES[_fn])
            rel = "papers/%s/figures/%s" % (_slug, name)
            if f is None:
                _figs.append({"ref": src, "file": None, "held": False})
                return '<span class="fig-missing">[figure %s: not held in the extracted tree]</span>' % html_escape(name)
            with open(f["path"], "rb") as fh:
                blob = fh.read()
            md5 = hashlib.md5(blob).hexdigest()
            if write:
                os.makedirs(_figdir, exist_ok=True)
                with open(os.path.join(_figdir, name), "wb") as fh:
                    fh.write(blob)
            _figs.append({"ref": src, "file": rel, "held": True, "bytes": len(blob), "md5": md5,
                          "md5_recorded": f["md5_recorded"], "ok": md5 == f["md5_recorded"]})
            alt = re.sub(r"[*_]", "", alt).strip()
            return '<img src="data/%s" alt="%s" loading="lazy">' % (rel, html_escape(alt))
        body, headings = md_to_html(text, {"img": img})
        h1 = next((h for h in headings if h["level"] == 1), None)
        h2 = next((h for h in headings if h["level"] == 2), None)
        arx = sorted({m.group(1) for m in ARXIV_NEW.finditer(text)} | {m.group(1) for m in ARXIV_OLD.finditer(text)})
        dois = sorted({m.group(1).rstrip(".") for m in DOI_RX.finditer(text)})
        row = _member_row(fn)
        papers.append({
            "slug": slug, "short": short,
            "title": (h1 or {}).get("text") or short,
            "subtitle": (h2 or {}).get("text") if h2 and headings.index(h2) == 1 else None,
            "author": SITE_AUTHOR,
            "held": True,
            "page": "%s/%s/%s" % (PAGES_DIR, slug, PAGE_NAME),
            "bytes": len(raw), "md5": hashlib.md5(raw).hexdigest(),
            "md5_recorded": row["md5"] if row else None,
            "words": len(text.split()),
            "headings": headings,
            "figures": figs,
            "arxiv": arx, "doi": dois,
            "html": body,
            "note": "the paper as the author wrote it, rendered at build; nothing in it is edited "
                    "for the site, and its own citations are its own",
        })
    for rel, spec in RESEARCH_PAPERS.items():
        # a paper the tree at --warp-root predates is read from the repository's own copy
        wr = None if spec.get("from_repo") else warp_root
        path = research_path(rel, wr)
        if not os.path.isfile(path):
            papers.append({"slug": spec["slug"], "short": spec["short"], "title": spec["short"], "held": False, "author": SITE_AUTHOR,
                           "note": "named by the author as released; its file is not in this tree, so the site lists it and shows nothing in its place"})
            continue
        with open(path, "rb") as fh:
            raw = fh.read()
        if spec.get("edition"):
            papers.append(edition_record(rel, spec, path, raw, out_dir, write, log, wr))
            continue
        text = raw.decode("utf-8")
        masked_by = {}
        for frm, to, kind in spec.get("mask", []):
            n = text.count(frm)
            if n:
                masked_by[kind] = masked_by.get(kind, 0) + n
                text = text.replace(frm, to)
        masked = [{"kind": k, "count": n} for k, n in masked_by.items()]
        slug = spec["slug"]
        figs = []

        figdir = os.path.join(out_dir, "papers", slug, "figures")

        def img_r(alt, src, _figs=figs, _slug=slug, _figdir=figdir, _dir=os.path.dirname(path), _own=spec.get("own_figures")):
            name = os.path.basename(src)
            f = os.path.join(_dir, src) if _own else None
            if not (f and os.path.isfile(f)):
                _figs.append({"ref": src, "file": None, "held": False})
                return '<span class="fig-missing">[figure %s: not carried]</span>' % html_escape(name)
            # the paper's own figure, beside its text: no ledger row records it, so its md5 is
            # measured at build and the copy is the file as the paper's directory holds it
            with open(f, "rb") as fh:
                blob = fh.read()
            rel = "papers/%s/figures/%s" % (_slug, name)
            if write:
                os.makedirs(_figdir, exist_ok=True)
                with open(os.path.join(_figdir, name), "wb") as fh:
                    fh.write(blob)
            _figs.append({"ref": src, "file": rel, "held": True, "bytes": len(blob), "md5": hashlib.md5(blob).hexdigest(),
                          "md5_recorded": None, "ok": True, "note": "the paper's own figure; md5 measured at build, no ledger row"})
            alt = re.sub(r"[*_]", "", alt).strip()
            return '<img src="data/%s" alt="%s" loading="lazy">' % (rel, html_escape(alt))
        fm, fm_body = _front_matter(text)
        body, headings = md_to_html(fm_body, {"img": img_r})
        if fm:
            body = _front_matter_html(fm) + "\n" + body
        h1 = next((h for h in headings if h["level"] == 1), None)
        arx = sorted({m.group(1) for m in ARXIV_NEW.finditer(text)} | {m.group(1) for m in ARXIV_OLD.finditer(text)})
        dois = sorted({m.group(1).rstrip(".") for m in DOI_RX.finditer(text)})
        pdf = None
        pdf_note = None
        if spec.get("pdf_withheld") and os.path.isfile(research_path(spec["pdf"], wr)):
            pdf_note = "the PDF is the paper as written and carries the citations masked above, so it is not carried until the author reissues it"
        elif spec.get("pdf") and os.path.isfile(research_path(spec["pdf"], wr)):
            with open(research_path(spec["pdf"], wr), "rb") as fh:
                pblob = fh.read()
            prel = "papers/%s/%s" % (slug, os.path.basename(spec["pdf"]))
            if write:
                pdir = os.path.join(out_dir, "papers", slug)
                os.makedirs(pdir, exist_ok=True)
                # a paper carries one PDF. A file left under an earlier name of it (a retitled paper) is
                # generated output this build no longer writes: it is cleared, and never served beside the new one
                for f in sorted(os.listdir(pdir)):
                    if f.lower().endswith(".pdf") and f != os.path.basename(spec["pdf"]):
                        os.remove(os.path.join(pdir, f))
                        log("  papers/%s: removed %s, a PDF this paper no longer carries" % (slug, f))
                with open(os.path.join(out_dir, prel), "wb") as fh:
                    fh.write(pblob)
            pdf = {"file": prel, "bytes": len(pblob), "md5": hashlib.md5(pblob).hexdigest(), "commit": research_commit(spec["pdf"], wr)}
            # the copy the author released to the Drive folder that is the original-input witness, where
            # the mirror holds one under the same name (drive_sync.py --adopt): its manifest md5 against this
            # file's. Where a title was released more than once the newest release is the witness
            wrow = _witness_row(os.path.basename(spec["pdf"]))
            if wrow:
                pdf["witness"] = {"status": wrow["status"], "md5": wrow["md5"], "match": wrow["md5"] == pdf["md5"]}
        papers.append({
            "slug": slug, "short": spec["short"],
            "title": fm.get("title") or (h1 or {}).get("text") or spec["short"],
            "subtitle": (" · ".join(x for x in (fm.get("author"), fm.get("date")) if x) or None) if fm else _paper_byline(text),
            "author": SITE_AUTHOR,
            "held": True,
            "page": "%s/%s/%s" % (PAGES_DIR, slug, PAGE_NAME),
            "bytes": len(raw), "md5": hashlib.md5(raw).hexdigest(),
            "md5_recorded": None,
            "tree": {"path": public_path(rel), "commit": research_commit(rel, wr)},
            "words": len(text.split()),
            "headings": headings,
            "figures": figs,
            "arxiv": arx, "doi": dois,
            "pdf": pdf, "pdf_note": pdf_note,
            "masked": masked,
            "html": body,
            # the guard as a measurement over the paper's text: the section-number patterns are
            # excluded because the paper numbers its own sections with § and "Section n", which
            # are its own marks and not citations of the books; every other pattern counts
            "book_citations": [h for h in private_hits(text) if h not in _OWN_SECTION_MARKS and h not in spec.get("own_terms", set())],
            "own_section_marks": [h for h in private_hits(text) if h in _OWN_SECTION_MARKS],
            "own_terms": [h for h in private_hits(text) if h in spec.get("own_terms", set())],
            # `lead` is what the text is: the author's own writing, except where a spec says otherwise --
            # an edition prepared from the author's manuscript is not "as the author wrote it", and the
            # card must not say it is
            "note": (spec.get("lead", "the paper as the author wrote it") + ", from " + spec.get("origin", "the repository's research tree") + " rather than the store: "
                     "no ledger row records its md5, so the md5 is measured at build and the file's last commit "
                     "is recorded beside it; nothing in it is edited for the site" if not masked else
                     spec.get("lead", "the paper as the author wrote it") + ", from " + spec.get("origin", "the repository's research tree") + ", its md5 measured at build on the text "
                     "as written and its last commit recorded; %d citation%s of unpublished material %s masked at build, each with a "
                     "visible mark, because the site cites nothing from the books, and nothing else in it is edited" % (sum(m["count"] for m in masked), "s" if sum(m["count"] for m in masked) != 1 else "", "are" if sum(m["count"] for m in masked) != 1 else "is")),
        })
    for slot in PAPER_SLOTS:
        papers.append(dict(slot, author=SITE_AUTHOR))
    for p in papers:
        if p.get("held"):
            p["lastmod"] = paper_lastmod(p)
    return papers_summary(papers, out_dir, write, log)


def papers_summary(papers, out_dir=OUT, write=True, log=print):
    """The records as data/papers.js carries them (a key that opens with an underscore rides with the record in
    memory and is never shipped) and the plain pages made from them, written where `write`; returns the block
    data/index.js records of them."""
    blob = (PAPERS_PREFIX + json.dumps([{k: v for k, v in p.items() if not k.startswith("_")} for p in papers],
                                       ensure_ascii=False, allow_nan=False) + WRAP_SUFFIX).encode("utf-8")
    pages = search_pages(papers, out_dir)
    if write:
        with open(os.path.join(out_dir, PAPERS_JS), "wb") as fh:
            fh.write(blob)
        write_search_pages(papers, out_dir, log, pages)
    summary = [{k: p.get(k) for k in ("slug", "title", "subtitle", "author", "held", "page", "bytes", "md5",
                                        "md5_recorded", "words", "note", "tree", "pdf", "pdf_note", "masked")}
               | {"headings": len(p.get("headings", [])), "figures": len(p.get("figures", [])),
                  "figures_ok": all(f.get("ok") for f in p.get("figures", []) if f.get("held")),
                  "arxiv": len(p.get("arxiv", [])), "doi": len(p.get("doi", []))}
               | ({"contents": len(p["contents"]), "edition": p.get("edition")} if p.get("contents") else {})
               for p in papers]
    return {"file": "data/" + PAPERS_JS, "bytes": len(blob), "md5": hashlib.md5(blob).hexdigest(),
            "protocol": "data/papers.js sets window.__mi.papers, loaded on demand",
            # the plain pages: each held paper at an address of its own, the list that links them and the sitemap
            "pages": {"list": PAGES_LIST, "sitemap": SITEMAP, "count": sum(1 for p in papers if p.get("held")),
                      "chapter_pages": sum(1 for p in papers if p.get("contents") for e in p["contents"] if e["kind"] != "part"),
                      "files": [{"file": rel, "bytes": len(b), "md5": hashlib.md5(b).hexdigest()} for rel, b in pages.items()]},
            "papers": summary}


def paper_downloads(papers):
    """What data/index.js lists as downloads of the papers block `papers` (papers_summary's): data/papers.js,
    each PDF with its md5, and for a paper read in chapters the pattern of its chapter files, whose md5s its
    contents record."""
    return [{"file": papers["file"], "bytes": papers["bytes"], "md5": papers["md5"], "what": "the released papers, rendered"},
            *[{"file": "data/" + p["pdf"]["file"], "bytes": p["pdf"]["bytes"], "md5": p["pdf"]["md5"],
               "what": "%s, as a PDF; md5 measured at build, commit %s%s" % (p["title"], p["pdf"].get("commit") or "?",
                                                                            "; byte-identical to the copy the author released to the witness folder" if (p["pdf"].get("witness") or {}).get("match") else
                                                                            "; the repository's render at the commit that last changed it, no released copy held against it" if p["pdf"].get("release") else "")}
              for p in papers["papers"] if p.get("pdf")],
            *[{"file": "data/%s/%s/<id>.js" % (PAGES_DIR, p["slug"]),
               "what": "%s, one file per chapter, appendix and the references (%d), each loaded when a reader opens it; md5 per file in "
                       "its record's contents" % (p["title"], sum(p["edition"][k] for k in ("chapters", "appendices", "references")))}
              for p in papers["papers"] if p.get("contents")]]


def _git_last_commit(rel):
    """The short hash (SHORT_HASH characters) of the last commit that touched `rel`, or None."""
    try:
        return subprocess.run(["git", "log", "-1", "--abbrev=%d" % SHORT_HASH, "--format=%h", "--", rel], cwd=REPO,
                              capture_output=True, text=True, check=True).stdout.strip() or None
    except Exception:  # noqa: BLE001 -- not a git checkout
        return None


def _front_matter(text):
    """A YAML front-matter title block (a first line of ---, flat `key: value` lines, a closing ---)
    as a dict, and the text after it. Not a YAML parser: a value is a double-quoted string read as
    JSON, a single-quoted one, or bare text, and a header of any other shape is not taken -- the
    text is returned whole and renders as written."""
    m = re.match(r"\A---\r?\n(.*?)\r?\n---\r?\n", text, re.S)
    if not m:
        return {}, text
    meta = {}
    for ln in m.group(1).splitlines():
        km = re.match(r"^([A-Za-z_][\w-]*):[ \t]*(.*?)[ \t]*$", ln)
        if not km:
            return {}, text
        v = km.group(2)
        if v.startswith('"'):
            try:
                v = json.loads(v)
            except ValueError:
                return {}, text
            if not isinstance(v, str):
                return {}, text
        elif len(v) >= 2 and v[0] == v[-1] == "'":
            v = v[1:-1].replace("''", "'")
        meta[km.group(1)] = v
    return meta, text[m.end():]


def _front_matter_html(meta):
    """The title block a front-matter header stands for, in the shape the other papers write it
    as text: the title, the subtitle as a bold standfirst, the author and date as a byline, a rule."""
    out = []
    if meta.get("title"):
        out.append('<h1 class="paper-title">%s</h1>' % html_escape(meta["title"]))
    if meta.get("subtitle"):
        out.append("<p><strong>%s</strong></p>" % html_escape(meta["subtitle"]))
    by = " · ".join(x for x in (meta.get("author"), meta.get("date")) if x)
    if by:
        out.append("<p>%s</p>" % html_escape(by))
    if out:
        out.append("<hr>")
    return "\n".join(out)


def _paper_byline(text):
    """The bold byline of a research paper (author · affiliation · date), or None."""
    for ln in text.split("\n")[1:12]:
        s = ln.strip()
        # the name in bold and then the middle dot: a standfirst is bold from end to end, and one that
        # itself prints a middle dot (ν = n − a·√r) was taken for the byline
        if re.match(r"\*\*[^*]+\*\*\s*·", s):
            return re.sub(r"[*_]", "", s).strip()
    return None


# --- a paper read in chapters: the reader's edition -----------------------------------------------
# The reader's edition of the five-dimensional Vaidya paper is 10.6 MB of text, 2,461 pages in print, where
# data/papers.js carried 1.57 MB for the seventeen papers before it. Its record there therefore holds the
# title block, the abstract and the contents alone, and its text is one script file per chapter under
# data/papers/<slug>/, loaded when a reader opens that chapter by the protocol the rest of data/ uses (a
# <script src>, so the page still opens from file://):
#
#     window.__mi = window.__mi || {}; (window.__mi.chapter = window.__mi.chapter || {})["vaidya/chapter-12"] = {...};
#
# Each chapter, appendix and the references is also a plain page of its own, data/papers/<slug>/<id>/,
# beside the paper's page, which alone carries the bibliographic tags (a scholarly index is to see one
# article, not seventy).
#
# The text is rendered by the edition's own renderer, so that the site shows what the PDF shows. That
# renderer does its work when it is loaded, so it is run as a program, once per piece of the source: the
# front matter, then each chapter with the heading of the Part it opens. A piece is a run of whole lines cut
# before a heading at the margin, where no code span or display block is open, and every step of the
# renderer but pandoc's numbering of repeated heading identifiers is local to a block, so the pieces render
# as the whole does. (Rendered whole, pandoc needs more memory than a build may take: it was refused at
# 2.5 GB.) Addresses come from the printed labels -- chapter-12, appendix-a, references, part-v -- and never
# from pandoc's identifiers or a title, so a title a repair edits moves no address a sitemap already holds.
EDITION_PREFIX = "window.__mi = window.__mi || {}; (window.__mi.chapter = window.__mi.chapter || {})[%s] = "
_ED_HEADS = (("part", re.compile(r"^# Part ([IVXLC]+)\. (\S.*?)\s*$")),
             ("chapter", re.compile(r"^## ([1-9]\d*)\. (\S.*?)\s*$")),
             ("appendix", re.compile(r"^## Appendix ([A-Z])\. (\S.*?)\s*$")),
             ("references", re.compile(r"^## (References)\s*$")))
_ED_ID = re.compile(r"\A(?:part-[ivxlc]+|chapter-[1-9]\d*|appendix-[a-z]|references)\Z")


def edition_id(kind, label):
    """The address of a contents entry, read from its printed label alone: "Part V" is part-v, "12" is
    chapter-12, "Appendix A" is appendix-a and "References" is references."""
    if kind == "chapter":
        return "chapter-" + label
    if kind == "references":
        return "references"
    return kind + "-" + label.split()[-1].lower()


def edition_name(e):
    """How the site names a contents entry: "Chapter 12. The spectral family …", "Appendix A. Results …",
    "Part V. The stability theory, I …", "References"."""
    if e["kind"] == "references":
        return e["label"]
    return "%s. %s" % ("Chapter " + e["label"] if e["kind"] == "chapter" else e["label"], e["title"])


def edition_ids_stable(contents):
    """What is wrong with a paper's contents as addresses, [] when nothing is: every id of the printed-label
    form, equal to the one its label gives, and none repeated."""
    bad = []
    seen = set()
    for e in contents:
        want = edition_id(e["kind"], e["label"])
        if not _ED_ID.match(e["id"] or "") or e["id"] != want:
            bad.append("%s: id %r, its label %r gives %r" % (e["kind"], e["id"], e["label"], want))
        if e["id"] in seen:
            bad.append("%s: id %r repeated" % (e["kind"], e["id"]))
        seen.add(e["id"])
    return bad


def edition_split(text):
    """The edition's source cut where the site cuts it: the front matter (the title block and the abstract,
    everything before the first Part) and one piece per chapter, appendix and the references, a Part's
    heading at the head of the piece of the chapter it opens. Each piece names its kind, its printed label
    and title, and the Part it opens; the pieces joined are the source, byte for byte."""
    lines = text.split("\n")
    heads = []
    for i, ln in enumerate(lines):
        for kind, rx in _ED_HEADS:
            m = rx.match(ln)
            if m:
                heads.append((i, kind, m))
                break
    pieces, part = [], None
    for i, kind, m in heads:
        if kind == "part":
            if part is not None:
                raise ValueError("line %d: a Part that opens no chapter" % (part[0] + 1))
            part = (i, "Part " + m.group(1), m.group(2))
            continue
        label = {"chapter": m.group(1), "appendix": "Appendix " + m.group(1), "references": "References"}[kind]
        pieces.append({"kind": kind, "label": label, "title": m.group(2) if kind != "references" else "References",
                       "start": part[0] if part else i, "opens": {"label": part[1], "title": part[2]} if part else None})
        part = None
    if part is not None:
        raise ValueError("line %d: a Part that opens no chapter" % (part[0] + 1))
    if not pieces:
        raise ValueError("no chapter heading: the source is not cut into chapters")
    for k, c in enumerate(pieces):
        c["md"] = "\n".join(lines[c["start"]:pieces[k + 1]["start"] if k + 1 < len(pieces) else len(lines)])
    front = "\n".join(lines[:pieces[0]["start"]])
    if "\n".join([front] + [c["md"] for c in pieces]) != text:
        raise ValueError("the pieces do not join to the source")
    return front, pieces


def pandoc_version():
    """The version of the pandoc on the path, as it prints it ("3.1.3"); None where there is none."""
    try:
        out = subprocess.run(["pandoc", "--version"], capture_output=True, text=True, check=True).stdout
    except (OSError, subprocess.CalledProcessError):
        return None
    m = re.match(r"pandoc(?:\.exe)? (\S+)", out)
    return m.group(1) if m else None


def edition_render(pieces, renderer):
    """Each piece of the source through the edition's renderer, run as a program on a temporary copy: the
    <body> of each page it writes, in order. The renderer reads its source and writes its page, nothing else."""
    out = []
    with tempfile.TemporaryDirectory(prefix="edition-") as td:
        for k, md in enumerate(pieces):
            src, dst = os.path.join(td, "%03d.md" % k), os.path.join(td, "%03d.html" % k)
            with open(src, "w", encoding="utf-8", newline="") as fh:
                fh.write(md)
            r = subprocess.run([sys.executable, renderer, src, dst], cwd=td, capture_output=True, text=True)
            if r.returncode:
                raise RuntimeError("the edition's renderer failed on piece %d: %s" % (k, (r.stderr.strip().split("\n") or ["?"])[-1]))
            with open(dst, encoding="utf-8") as fh:
                doc = fh.read()
            m = re.search(r"<body>(.*)</body></html>\s*\Z", doc, re.S)
            if not m:
                raise RuntimeError("the edition's renderer wrote no <body> for piece %d" % k)
            out.append(m.group(1))
    return out


def edition_blob(slug, cid, payload):
    """A chapter's script file: its payload in the wrapper the page reads, keyed by "<slug>/<id>"."""
    return ((EDITION_PREFIX % json.dumps("%s/%s" % (slug, cid))) + json.dumps(payload, ensure_ascii=False, allow_nan=False)
            + WRAP_SUFFIX).encode("utf-8")


def edition_unwrap(blob, slug, cid):
    """A chapter's payload back out of its script file, or None where the file is not one."""
    text = blob.decode("utf-8") if isinstance(blob, bytes) else blob
    pre = EDITION_PREFIX % json.dumps("%s/%s" % (slug, cid))
    if not (text.startswith(pre) and text.endswith(WRAP_SUFFIX)):
        return None
    return json.loads(text[len(pre):-len(WRAP_SUFFIX)])


def _headings_of(html):
    return [{"level": int(m.group(1)), "text": _text_of(m.group(3)), "id": m.group(2)}
            for m in re.finditer(r'<h([1-6]) id="([^"]*)">(.*?)</h\1>', html, re.S)]


def _ed_heading_title(html, kind, label, fallback):
    """A contents entry's title as its rendered heading prints it (the Part's <h1>, else the piece's first <h2>),
    the printed label before it taken off; the title the source heading gives where the render prints another."""
    m = re.search(r"<h1\b[^>]*>(.*?)</h1>" if kind == "part" else r"<h2\b[^>]*>(.*?)</h2>", html, re.S)
    if not m:
        return fallback
    t = re.sub(r"\s+", " ", _unescape(re.sub(r"<[^>]+>", "", m.group(1)))).strip()
    lead = {"part": label + ". ", "chapter": label + ". ", "appendix": label + ". ", "references": ""}[kind]
    if kind == "references":
        return t or fallback
    return t[len(lead):] if t.startswith(lead) and len(t) > len(lead) else fallback


def edition_record(rel, spec, path, raw, out_dir=OUT, write=True, log=print, wr=None):
    """A paper read in chapters, as its record in data/papers.js and its chapter files: the front matter and
    abstract as the record's html, the contents (one entry per Part, chapter, appendix and the references:
    printed label, title, address, file and md5), the PDF, the source md5, and the renderer and pandoc that
    made the text. The chapter texts ride in "_chapters" for the plain pages and are never shipped in the record."""
    text = raw.decode("utf-8")
    slug, ed = spec["slug"], spec["edition"]
    renderer = os.path.join(REPO, ed["renderer"])
    pv = pandoc_version()
    if pv is None:
        raise RuntimeError("pandoc is not on the path, and the edition's renderer needs it to build %s" % spec["short"])
    front_md, pieces = edition_split(text)
    bodies = edition_render([front_md] + [c["md"] for c in pieces], renderer)
    # the title block as the renderer sets it, its subtitle in the title's <hgroup> (_subtitle); its headings
    # are read from the render itself, so that they name the subtitle as the other papers' headings do
    front = _subtitle(bodies[0])
    pdir = "%s/%s" % (PAGES_DIR, slug)
    contents, texts, files = [], {}, {}
    part = None
    for c, html in zip(pieces, bodies[1:]):
        cid = edition_id(c["kind"], c["label"])
        title = _ed_heading_title(html, c["kind"], c["label"], c["title"])
        blob = edition_blob(slug, cid, {"paper": slug, "id": cid, "kind": c["kind"], "label": c["label"], "title": title, "html": html})
        files[cid + ".js"] = blob
        where = {"file": "%s/%s.js" % (pdir, cid), "bytes": len(blob), "md5": hashlib.md5(blob).hexdigest(),
                 "page": "%s/%s/%s" % (pdir, cid, PAGE_NAME)}
        if c["opens"]:
            part = edition_id("part", c["opens"]["label"])
            e = {"kind": "part", "label": c["opens"]["label"],
                 "title": _ed_heading_title(html, "part", c["opens"]["label"], c["opens"]["title"]), "id": part, "opens": cid}
            contents.append(dict(e, name=edition_name(e), **where))
        e = {"kind": c["kind"], "label": c["label"], "title": title, "id": cid, "part": part if c["kind"] == "chapter" else None}
        contents.append(dict(e, name=edition_name(e), **where))
        texts[cid] = html
    bad = edition_ids_stable(contents)
    if bad:
        raise ValueError("%s: its contents are not stable addresses: %s" % (spec["short"], "; ".join(bad)))
    if write:
        d = os.path.join(out_dir, PAGES_DIR, slug)
        os.makedirs(d, exist_ok=True)
        for f in sorted(os.listdir(d)):
            if f.endswith(".js") and f not in files:
                os.remove(os.path.join(d, f))
                log("  %s: removed %s, a chapter file the paper no longer has" % (pdir, f))
        for f, blob in files.items():
            with open(os.path.join(d, f), "wb") as fh:
                fh.write(blob)
    pdf = None
    if spec.get("pdf") and os.path.isfile(research_path(spec["pdf"], wr)):
        with open(research_path(spec["pdf"], wr), "rb") as fh:
            pblob = fh.read()
        prel = "%s/%s" % (pdir, os.path.basename(spec["pdf"]))
        if write:
            pd = os.path.join(out_dir, PAGES_DIR, slug)
            for f in sorted(os.listdir(pd)):
                if f.lower().endswith(".pdf") and f != os.path.basename(spec["pdf"]):
                    os.remove(os.path.join(pd, f))
                    log("  %s: removed %s, a PDF this paper no longer carries" % (pdir, f))
            with open(os.path.join(out_dir, prel), "wb") as fh:
                fh.write(pblob)
        # put on the site from the repository: the PDF is the repository's render at the commit that last
        # changed it, and no copy released elsewhere is looked for or claimed
        pdf = {"file": prel, "bytes": len(pblob), "md5": hashlib.md5(pblob).hexdigest(), "commit": research_commit(spec["pdf"], wr),
               "release": "the repository's render, at the commit that last changed it; no released copy is held, "
                          "so none is held against it"}
    with open(renderer, "rb") as fh:
        rblob = fh.read()
    own = spec.get("own_terms") or {}
    hits = private_hits(text)
    # the guard over the source and over every string the render ships, each with this paper's own terms
    left = sorted(set(unexcused_hits(text, own)).union(*(unexcused_hits(h, own) for h in [front] + list(texts.values()))),
                  key=PRIVATE_PATTERNS.index)
    h1 = next((h for h in _headings_of(bodies[0]) if h["level"] == 1), None)
    n = collections.Counter(e["kind"] for e in contents)
    return {
        "slug": slug, "short": spec["short"],
        "title": (h1 or {}).get("text") or spec["short"],
        "subtitle": _paper_byline(text),
        "author": SITE_AUTHOR,
        "held": True,
        "page": "%s/%s" % (pdir, PAGE_NAME),
        "bytes": len(raw), "md5": hashlib.md5(raw).hexdigest(),
        "md5_recorded": None,
        "tree": {"path": public_path(rel), "commit": research_commit(rel, wr)},
        "words": len(text.split()),
        "headings": _headings_of(bodies[0]),
        "figures": [],
        "arxiv": sorted({m.group(1) for m in ARXIV_NEW.finditer(text)} | {m.group(1) for m in ARXIV_OLD.finditer(text)}),
        "doi": sorted({m.group(1).rstrip(".") for m in DOI_RX.finditer(text)}),
        "pdf": pdf, "pdf_note": None,
        "masked": [],
        "html": front,
        "contents": contents,
        "edition": {"renderer": public_path(ed["renderer"]), "renderer_md5": hashlib.md5(rblob).hexdigest(),
                    "renderer_commit": research_commit(ed["renderer"], wr), "pandoc": pv,
                    "parts": n["part"], "chapters": n["chapter"], "appendices": n["appendix"], "references": n["references"],
                    "protocol": "data/%s/<id>.js sets window.__mi.chapter[\"%s/<id>\"], loaded when a reader opens that chapter" % (pdir, slug),
                    "note": "rendered by the edition's own renderer, one piece of the source at a time: the front matter, then each "
                            "chapter, appendix and the references, a Part's heading with the chapter it opens; the PDF is rendered "
                            "from the same source by the same renderer"},
        "book_citations": left,
        "own_section_marks": [],
        "own_terms": [h for h in hits if h not in left],
        "note": spec.get("lead", "the paper as the author wrote it") + ", from the repository's research tree: no ledger row records its md5, "
                "so the md5 is measured at build and the file's last commit is recorded beside it; its text is rendered by the edition's own "
                "renderer and nothing in it is edited for the site",
        "_chapters": texts,
    }


# --- when a page last changed: the sitemap's lastmod ----------------------------------------------------
# A URL of the sitemap carries <lastmod> only where the build can state the day exactly: the date (UTC, as a
# W3C date, YYYY-MM-DD) of the last commit that touched the files the URL is made from. A paper's page is
# made from its text and its PDF (it states the PDF's bytes and md5), and a paper read in chapters from its
# renderer too; a chapter's page from the text and the renderer; a PDF from itself. The generator's own
# furniture is not counted: a page's lastmod dates its content, not the template around it. The day is
# omitted where git cannot say: no checkout; a source whose bytes are not the ones the record was built from
# (changed since the build, or read from another tree in another form); a source changed since its last
# commit or never committed (the commit that will carry it is not yet made); and a last commit that is a
# shallow clone's boundary (listed in its shallow file: that commit appears to add every file it holds, so
# its date is the clone's horizon and not the file's). The explorer's root and the list of papers carry
# none: each is made from every paper's record, the hand-written page and the generator, and no single
# commit a build can read dates what a reader is served at either. The dates are recorded in each paper's
# record ("lastmod"), so the sitemap stays a function of the records, as every plain page is.
_W3C_DATE = re.compile(r"\A\d{4}-(?:0[1-9]|1[0-2])-(?:0[1-9]|[12]\d|3[01])\Z")
_SHALLOW = {}


def shallow_commits():
    """The boundary commits of a shallow clone, from its shallow file; empty for a full clone."""
    if "set" not in _SHALLOW:
        try:
            f = subprocess.run(["git", "rev-parse", "--git-path", "shallow"], cwd=REPO, capture_output=True, text=True, check=True).stdout.strip()
            f = f if os.path.isabs(f) else os.path.join(REPO, f)
            with open(f, encoding="ascii") as fh:
                _SHALLOW["set"] = {ln.strip() for ln in fh if ln.strip()}
        except (OSError, subprocess.CalledProcessError):
            _SHALLOW["set"] = set()
    return _SHALLOW["set"]


def source_lastmod(rels, md5s=None):
    """The W3C date of the last commit that touched any of `rels` (paths from the repository's root), or None
    where git cannot say it exactly (see above). `md5s`, where given, are the md5s of the bytes the record was
    built from, one per path (None: not checked)."""
    if not rels or not all(os.path.isfile(os.path.join(REPO, r)) for r in rels):
        return None
    for r, m in zip(rels, md5s or [None] * len(rels)):
        if m and _md5(os.path.join(REPO, r)) != m:
            return None
    try:
        if subprocess.run(["git", "status", "--porcelain", "--"] + list(rels), cwd=REPO, capture_output=True, text=True, check=True).stdout.strip():
            return None
        out = subprocess.run(["git", "log", "-1", "--format=%H %ct", "--"] + list(rels), cwd=REPO, capture_output=True, text=True, check=True).stdout.split()
    except (OSError, subprocess.CalledProcessError):
        return None
    if len(out) != 2 or out[0] in shallow_commits():
        return None
    return _dt.datetime.fromtimestamp(int(out[1]), _dt.timezone.utc).strftime("%Y-%m-%d")


def _paper_sources(slug):
    """Where a paper's text, PDF and renderer sit in the repository (paths from its root; None where it has none)."""
    for fn, sl in PAPER_SLUGS.items():
        if sl == slug:
            return {"text": os.path.relpath(os.path.join(MEMBERS, fn), REPO), "pdf": None, "renderer": None}
    for rel, spec in RESEARCH_PAPERS.items():
        if spec["slug"] == slug:
            return {"text": rel, "pdf": spec.get("pdf"), "renderer": (spec.get("edition") or {}).get("renderer")}
    return None


def paper_lastmod(p):
    """A held paper's dates for the sitemap, each a W3C date or None: "page", its own page (its text, its PDF
    and its renderer); "text", the pages of its chapters (its text and its renderer); "pdf", its PDF. Each
    source is held against the md5 the record carries for it."""
    src = _paper_sources(p["slug"])
    if src is None or not p.get("held"):
        return {"page": None, "text": None, "pdf": None}
    text, tm = [src["text"]], [p.get("md5")]
    if src["renderer"]:
        text.append(src["renderer"])
        tm.append((p.get("edition") or {}).get("renderer_md5"))
    out = {"text": source_lastmod(text, tm), "pdf": None}
    if p.get("pdf") and src["pdf"]:
        out["pdf"] = source_lastmod([src["pdf"]], [p["pdf"]["md5"]])
        out["page"] = source_lastmod(text + [src["pdf"]], tm + [p["pdf"]["md5"]])
    else:
        out["page"] = out["text"]
    return {k: out[k] for k in ("page", "text", "pdf")}


# --- the papers as plain pages a search engine can read ------------------------
# The explorer is one page: a paper opens in a dialog at an address that differs only after the
# '#', which a search engine does not read as a page of its own, and its text sits in
# data/papers.js, loaded only when a reader opens the dialog. Each held paper is therefore also
# written as a plain HTML page that needs no script, in the directory that already holds its PDF
# and figures (Google Scholar takes a paper's PDF address only from a page in the same directory),
# with the bibliographic tags a scholarly index reads; a list page links them all, and a sitemap
# names every page and PDF. A page is a second serialisation of the record data/papers.js carries:
# nothing is rendered again, nothing is added to a paper's text, and a paper's date is the one its
# own byline prints -- or, for the three that print none, the day the paper first went onto the
# site, by the author's decision and named as that (FIRST_ON_SITE).
SITE_AUTHOR_NAME = "Matthew Lach"    # the name every paper's title block prints; asserted per paper in the selftest
PAGES_DIR = "papers"                 # under data/
PAGE_NAME = "index.html"
PAGES_LIST = "data/%s/%s" % (PAGES_DIR, PAGE_NAME)
SITEMAP, ROBOTS = "sitemap.xml", "robots.txt"   # at the site's root, beside data/
SITE_FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
              '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
              '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600&family=IBM+Plex+Serif:wght@500;600&family=IBM+Plex+Mono:wght@400;500&display=swap">\n')
_MONTHS = ("January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December")
_DATE_RX = re.compile(r"\b(\d{1,2}) (%s) (\d{4})\b" % "|".join(_MONTHS))
# a byline that prints a month and a year and no day ("December 2026"): the date is that month, and no day is supplied
_MONTH_RX = re.compile(r"\b(%s) (\d{4})\b" % "|".join(_MONTHS))
# A page's description, cut at a word with the cut marked, mark included. Bing Webmaster Tools counts one
# longer than 160 characters as an error ("between 25 and 160 characters"), and a search result shows about
# that much; it was 300 until 2026-12-22, when Bing's report on the site named it.
DESCRIPTION_CHARS = 160
DESCRIPTION_MIN = 25
_PARA_RX = re.compile(r"<p(?: [^>]*)?>(.*?)</p>", re.S)
# Three papers print no date in their byline, and a scholarly index asks for one. The author's decision of
# 2026-12-05: the page of each carries the day the paper first went onto the site -- the date of the first
# commit that put it in data/papers.js, which first_on_site() reads back out of the repository's history and
# the selftest holds this table against. It is stated in the page's tags and footer and in the list, as what
# it is, and never in the paper's text. A date the paper's own byline prints always comes first.
FIRST_ON_SITE = {"lowdin": (2026, 9, 19), "three-body": (2026, 9, 19), "indexes": (2026, 9, 20)}


def first_on_site(slug):
    """The date of the first commit that put a paper in data/papers.js, as (y, m, d); None where git cannot
    say, and the string 'shallow' where the clone's history does not reach back far enough to be asked."""
    try:
        if subprocess.run(["git", "rev-parse", "--is-shallow-repository"], cwd=REPO, capture_output=True, text=True, check=True).stdout.strip() == "true":
            return "shallow"
        out = subprocess.run(["git", "log", "--reverse", "--date=short", "--format=%ad", "-S", '"slug": "%s"' % slug, "--", "public/data/" + PAPERS_JS],
                             cwd=REPO, capture_output=True, text=True, check=True).stdout.split()
    except Exception:  # noqa: BLE001 -- the history is asked, not required
        return None
    return tuple(int(x) for x in out[0].split("-")) if out else None


def _day(d):
    """A date as the pages print it: "5 December 2026", or "December 2026" where the paper prints no day."""
    return "%d %s %d" % (d[2], _MONTHS[d[1] - 1], d[0]) if d[2] else "%s %d" % (_MONTHS[d[1] - 1], d[0])


def _citation_date(d):
    """A date as citation_publication_date gives it: "2026/12/5", or the year alone where the paper prints no
    day -- Google Scholar takes a year by itself, and a day the paper does not print is never supplied."""
    return "%d/%d/%d" % d if d[2] else "%d" % d[0]


def _ld_date(d):
    """A date as JSON-LD's datePublished gives it (ISO 8601): "2026-12-05", or the month alone, "2026-12"."""
    return "%04d-%02d-%02d" % d if d[2] else "%04d-%02d" % d[:2]


def _text_of(fragment):
    """An HTML fragment of the renderer's as plain text: tags dropped, its three entities read back, white space single."""
    t = re.sub(r"<[^>]+>", "", fragment)
    t = t.replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&")
    return re.sub(r"\s+", " ", t).strip()


def _attr(t):
    return html_escape(t).replace('"', "&quot;")


def _clip(t, n=DESCRIPTION_CHARS):
    """A description no longer than n characters, the mark included: cut at a word, and marked as cut."""
    if len(t) <= n:
        return t
    return t[:n - 1].rsplit(" ", 1)[0].rstrip(" ,;:—–-(") + "…"


def paper_page_meta(p):
    """What a paper's page says of it in its head, each read from the paper's own render. The date is the
    one its byline prints -- the paragraph of its title block that names the author -- as (year, month, day),
    with the day None where the byline prints a month and a year alone, and None where it prints none: a
    date, or a day, is never supplied for a paper's text. `site_date` is the day the paper first went onto
    the site, given only for a paper that prints no date and only where the author has decided the page
    carries it (FIRST_ON_SITE). The description is its standfirst (the paragraph of
    the title block set bold from end to end), else the first paragraph under its Abstract heading, else
    the paragraph that opens "Abstract."; cut to DESCRIPTION_CHARS at a word, with the cut marked."""
    html = p.get("html") or ""
    block = html.split("<hr>", 1)[0]
    paras = _PARA_RX.findall(block)
    date, names_author = None, False
    for q in paras:
        t = _text_of(q)
        if SITE_AUTHOR_NAME in t:
            names_author = True
            m = _DATE_RX.search(t)
            mm = None if m else _MONTH_RX.search(t)
            if m:
                date = (int(m.group(3)), _MONTHS.index(m.group(2)) + 1, int(m.group(1)))
            elif mm:
                date = (int(mm.group(2)), _MONTHS.index(mm.group(1)) + 1, None)
            break
    desc = None
    for q in paras:
        t = _text_of(q)
        if re.match(r"\A<(b|strong)>((?:(?!</\1>).)*)</\1>\Z", q.strip(), flags=re.S) and SITE_AUTHOR_NAME not in t:
            desc = t
            break
    if desc is None:
        m = re.search(r"<h[1-6][^>]*>\s*abstract\s*</h[1-6]>\s*<p(?: [^>]*)?>(.*?)</p>", html, flags=re.S | re.I)
        if m:
            desc = _text_of(m.group(1))
    if desc is None:
        for q in _PARA_RX.findall(html)[:12]:
            t = _text_of(q)
            if re.match(r"Abstract\.?\s", t):
                desc = re.sub(r"\AAbstract\.?\s+", "", t)
                break
    return {"date": date, "names_author": names_author, "description": _clip(desc) if desc else None,
            "site_date": None if date else FIRST_ON_SITE.get(p.get("slug"))}


def _page_url(rel):
    return SITE_URL + rel


def _page_open(title, description, canonical, head_extra, up):
    """The head every plain page shares; `up` is the path from the page to the site's root."""
    return ('<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            "<title>%s</title>\n" % html_escape(title)
            + ('<meta name="description" content="%s">\n' % _attr(description) if description else "")
            + '<link rel="canonical" href="%s">\n' % _attr(canonical)
            + head_extra + SITE_FONTS
            + '<link rel="stylesheet" href="%sstyle.css">\n</head>\n<body class="plain">\n' % up)


def _ld(obj):
    """A JSON-LD block: data for an indexer, not a script the page runs."""
    return '<script type="application/ld+json">%s</script>\n' % json.dumps(obj, ensure_ascii=False, sort_keys=True).replace("</", "<\\/")


def paper_page(p):
    """One held paper as a plain page, beside its PDF and figures."""
    slug = p["slug"]
    meta = paper_page_meta(p)
    rel = p["page"]
    url = _page_url("data/" + rel)
    pdf = p.get("pdf")
    pdf_name = os.path.basename(pdf["file"]) if pdf else None
    tags = ['<meta name="citation_title" content="%s">' % _attr(p["title"]),
            '<meta name="citation_author" content="%s">' % _attr(SITE_AUTHOR_NAME)]
    ld = {"@context": "https://schema.org", "@type": "ScholarlyArticle", "name": p["title"], "headline": p["title"],
          "author": {"@type": "Person", "name": SITE_AUTHOR_NAME}, "inLanguage": "en", "url": url,
          "isPartOf": {"@type": "WebSite", "name": SITE_TITLE, "url": SITE_URL}}
    dated = meta["date"] or meta["site_date"]
    if dated:
        tags.append('<meta name="citation_publication_date" content="%s">' % _citation_date(dated))
        ld["datePublished"] = _ld_date(dated)
    if meta["site_date"]:      # the same day under the name a scholarly index gives the date a paper went online
        tags.append('<meta name="citation_online_date" content="%d/%d/%d">' % meta["site_date"])
    if pdf:
        tags.append('<meta name="citation_pdf_url" content="%s">' % _attr(_page_url("data/" + pdf["file"])))
        ld["encoding"] = {"@type": "MediaObject", "encodingFormat": "application/pdf", "contentUrl": _page_url("data/" + pdf["file"])}
    tags.append('<meta name="citation_language" content="en">')
    tags += ['<meta property="og:type" content="article">', '<meta property="og:site_name" content="%s">' % _attr(SITE_TITLE),
             '<meta property="og:title" content="%s">' % _attr(p["title"]), '<meta property="og:url" content="%s">' % _attr(url)]
    if meta["description"]:
        tags.append('<meta property="og:description" content="%s">' % _attr(meta["description"]))
        ld["description"] = meta["description"]
    up = "../../../"
    nav = ['<a href="../%s">All papers</a>' % PAGE_NAME]
    if pdf:
        nav.append('<a href="%s">PDF</a>' % _attr(pdf_name))
    nav.append('<a href="%sindex.html#paper=%s">Open in the explorer</a>' % (up, slug))
    foot = []
    if meta["site_date"]:
        foot.append("The paper prints no date. The date this page gives for it, %s, is the day it first went onto this site; "
                    "it is stated here, in the page's own data, and not in the paper's text." % _day(meta["site_date"]))
    if pdf:
        foot.append('PDF: <a href="%s">%s</a>, %s bytes, md5 <span class="mono">%s</span>%s.'
                    % (_attr(pdf_name), html_escape(pdf_name), "{:,}".format(pdf["bytes"]), pdf["md5"],
                       ", the same file as the copy the author released" if (pdf.get("witness") or {}).get("match") else
                       ', the repository\'s render at the commit that last changed it, <span class="mono">%s</span>; no released copy '
                       'is held, so none is held against it' % html_escape(pdf["commit"] or "?")
                       if pdf.get("release") else ""))
    if p.get("edition"):
        foot.append("The text is rendered by the edition's own renderer with pandoc %s, the renderer that renders the PDF, and is "
                    "read here a chapter at a time: each chapter, appendix and the references has a page of its own, linked above."
                    % html_escape(p["edition"]["pandoc"]))
    if p.get("pdf_note"):
        foot.append("PDF withheld: %s." % html_escape(p["pdf_note"]))
    if p.get("masked"):
        foot.append("Masked at build: %s. Each site carries a visible mark, because this site cites nothing from the "
                    "unpublished books; nothing else in the text is edited."
                    % ", ".join("%d × %s" % (m["count"], html_escape(m["kind"])) for m in p["masked"]))
    foot.append('This page is %s as the site holds it, written as a plain page so that it can be read and found '
                'without the explorer: the md5 of its source text is <span class="mono">%s</span>%s.'
                % ("the paper's title block, abstract and contents" if p.get("contents") else "the paper", p["md5"], ', from the research tree at commit <span class="mono">%s</span>' % html_escape(p["tree"]["commit"])
                   if (p.get("tree") or {}).get("commit") else ""))
    # a figure's address in the record is from the site's root; the page stands beside its figures
    body = p["html"].replace('src="data/%s/%s/' % (PAGES_DIR, slug), 'src="')
    if p.get("contents"):
        body += "\n" + edition_contents_html(p, lambda e: "%s/%s" % (e["id"] if e["kind"] != "part" else e["opens"], PAGE_NAME))
    return (_page_open("%s · %s" % (p["title"], SITE_TITLE), meta["description"], url, "\n".join(tags) + "\n" + _ld(ld), up)
            + '<header class="plain-head"><a class="plain-brand" href="%sindex.html">%s</a>'
              '<nav aria-label="This paper">%s</nav></header>\n' % (up, html_escape(SITE_TITLE), "".join(nav))
            + '<main class="plain-main">\n<article class="paper%s">\n%s\n</article>\n' % (" paper-edition" if p.get("contents") else "", body)
            + '<footer class="plain-foot">%s</footer>\n</main>\n</body>\n</html>\n' % "".join("<p>%s</p>" % f for f in foot)).encode("utf-8")


def papers_list_page(papers):
    """The list a crawler follows: every held paper by title, with its byline, its description and plain links."""
    held = [p for p in papers if p.get("held")]
    url = _page_url(PAGES_LIST)
    items = []
    for p in held:
        m = paper_page_meta(p)
        by = SITE_AUTHOR_NAME + (" · " + _day(m["date"]) if m["date"] else " · on this site from " + _day(m["site_date"]) if m["site_date"] else "")
        here = p["page"][len(PAGES_DIR) + 1:]
        links = ['<a href="%s">Read</a>' % _attr(here)]
        if p.get("contents"):    # a paper read in chapters: its page carries the abstract and the contents, linked
            links[0] += " (the abstract and the contents; each of its %d chapters, appendices and references on a page of its own)" % sum(
                1 for e in p["contents"] if e["kind"] != "part")
        if p.get("pdf"):
            links.append('<a href="%s">PDF</a>' % _attr(p["pdf"]["file"][len(PAGES_DIR) + 1:]))
        items.append('<li><h2><a href="%s">%s</a></h2><p class="plain-by">%s</p>%s<p class="plain-links">%s</p></li>'
                     % (_attr(here), html_escape(p["title"]), html_escape(by),
                        "<p>%s</p>" % html_escape(m["description"]) if m["description"] else "", " · ".join(links)))
    desc = "The papers released to %s: %d, each as a plain page with its text, its figures and its PDF." % (SITE_TITLE, len(held))
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Papers", "url": url,
          "isPartOf": {"@type": "WebSite", "name": SITE_TITLE, "url": SITE_URL}}
    up = "../../"
    return (_page_open("Papers · %s" % SITE_TITLE, desc, url, _ld(ld), up)
            + '<header class="plain-head"><a class="plain-brand" href="%sindex.html">%s</a>'
              '<nav aria-label="Site"><a href="%sindex.html">Open the explorer</a></nav></header>\n' % (up, html_escape(SITE_TITLE), up)
            + '<main class="plain-main">\n<h1>Papers</h1>\n<p class="note">%s Each is the text the explorer shows, at an address of its own.</p>\n'
              % html_escape("The papers released to %s, by %s." % (SITE_TITLE, SITE_AUTHOR_NAME))
            + '<ol class="plain-list">\n%s\n</ol>\n</main>\n</body>\n</html>\n' % "\n".join(items)).encode("utf-8")


def edition_contents_html(p, href):
    """The contents of a paper read in chapters as a list of links: each Part with the chapters it holds, then
    the appendices and the references. `href(entry)` gives an entry's address from where the list stands; a
    Part links to the chapter it opens."""
    out, in_part = [], False
    for e in p["contents"]:
        if e["kind"] == "part":
            if in_part:
                out.append("</ol></li>")
            out.append('<li class="ed-part"><a href="%s">%s</a><ol>' % (_attr(href(e)), html_escape(e["name"])))
            in_part = True
            continue
        if in_part and e["kind"] != "chapter":
            out.append("</ol></li>")
            in_part = False
        out.append('<li><a href="%s">%s</a></li>' % (_attr(href(e)), html_escape(e["name"])))
    if in_part:
        out.append("</ol></li>")
    return '<nav class="ed-contents" aria-label="Contents">\n<h2>Contents</h2>\n<ol>\n%s\n</ol>\n</nav>' % "\n".join(out)


def edition_texts(p, out_dir=OUT):
    """The rendered text of each chapter, appendix and the references of a paper read in chapters, by id: the
    build's own where it holds them, else read back out of the chapter files, each held against the md5 its
    contents entry records. ValueError names a file that is missing or not the one recorded."""
    if p.get("_chapters"):
        return p["_chapters"]
    out = {}
    for e in p["contents"]:
        if e["kind"] == "part":
            continue
        f = os.path.join(out_dir, e["file"])
        if not os.path.isfile(f):
            raise ValueError("data/%s is missing" % e["file"])
        with open(f, "rb") as fh:
            blob = fh.read()
        if hashlib.md5(blob).hexdigest() != e["md5"]:
            raise ValueError("data/%s is not the file its record names (md5 %s, recorded %s)" % (e["file"], hashlib.md5(blob).hexdigest(), e["md5"]))
        c = edition_unwrap(blob, p["slug"], e["id"])
        if c is None or c.get("id") != e["id"]:
            raise ValueError("data/%s is not the chapter file of %s/%s" % (e["file"], p["slug"], e["id"]))
        out[e["id"]] = c["html"]
    return out


def edition_steps(p):
    """The pages of a paper read in chapters in reading order, each with the one before and the one after it:
    (entry, previous, next). Before the first chapter is the paper's own page, which holds the abstract and the
    contents (previous None); after the references, nothing."""
    chs = [e for e in p["contents"] if e["kind"] != "part"]
    return [(e, chs[k - 1] if k else None, chs[k + 1] if k + 1 < len(chs) else None) for k, e in enumerate(chs)]


def edition_chapter_page(p, e, prv, nxt, html):
    """One chapter, appendix or the references of a paper read in chapters, as a plain page of its own beside
    the paper's page: its text, a link up to the paper's page, the pages before and after it, and the address it
    names as canonical. It carries no bibliographic tag and no JSON-LD: the paper is one article, and its page is
    the one a scholarly index reads."""
    meta = paper_page_meta(p)
    url = _page_url("data/" + e["page"])
    up = "../../../../"
    pdf = p.get("pdf")
    first = next((_text_of(q) for q in _PARA_RX.findall(html) if len(_text_of(q)) >= 60), None)
    desc = _clip(first) if first else "%s of %s, by %s." % (e["name"], p["title"], SITE_AUTHOR_NAME)
    head = ['<meta property="og:type" content="website">', '<meta property="og:site_name" content="%s">' % _attr(SITE_TITLE),
            '<meta property="og:title" content="%s">' % _attr("%s · %s" % (e["name"], p["title"])),
            '<meta property="og:url" content="%s">' % _attr(url), '<meta property="og:description" content="%s">' % _attr(desc)]
    back = ('<a rel="prev" href="../%s/%s">← %s</a>' % (_attr(prv["id"]), PAGE_NAME, html_escape(prv["name"])) if prv else
            '<a rel="prev" href="../%s">← The title, abstract and contents</a>' % PAGE_NAME)
    fwd = '<a rel="next" href="../%s/%s">%s →</a>' % (_attr(nxt["id"]), PAGE_NAME, html_escape(nxt["name"])) if nxt else ""
    steps = '<nav class="ed-steps" aria-label="Pages of this paper">%s<a rel="up" href="../%s">Contents</a>%s</nav>' % (back, PAGE_NAME, fwd)
    nav = ['<a rel="up" href="../%s">The paper</a>' % PAGE_NAME, '<a href="../../%s">All papers</a>' % PAGE_NAME]
    if pdf:
        nav.append('<a href="../%s">PDF</a>' % _attr(os.path.basename(pdf["file"])))
    nav.append('<a href="%sindex.html#paper=%s/%s">Open in the explorer</a>' % (up, p["slug"], e["id"]))
    n = sum(1 for x in p["contents"] if x["kind"] != "part")
    # Exactly one <h1> to a page: Bing Webmaster Tools counts a page with none, and one with two, as an error.
    # The text is the paper's as it stands, its Part's heading an <h1> and a chapter's an <h2>, so a chapter
    # that opens a Part carries its <h1> and one that does not carries none. Where the text holds none, the
    # masthead naming the paper is the page's <h1>; where it holds one, the masthead is set the same way as a
    # paragraph. Nothing in the text is changed.
    mast = "p" if re.search(r"<h1\b", html) else "h1"
    mast = '<%s class="ed-mast">%s</%s>\n' % (mast, html_escape(p["title"]), mast)
    what = {"chapter": "Chapter " + e["label"], "appendix": e["label"], "references": "The references"}[e["kind"]]
    foot = ['%s of <a rel="up" href="../%s">%s</a>, by %s%s: one of the %d pages that carry the paper\'s text, each a chapter, an appendix '
            'or the references. The paper\'s own page carries its title, its abstract, its contents and its PDF.'
            % (html_escape(what), PAGE_NAME, html_escape(p["title"]), html_escape(SITE_AUTHOR_NAME),
               ", " + _day(meta["date"]) if meta["date"] else "", n),
            'The text is rendered by the edition\'s own renderer with pandoc %s, the renderer that renders the PDF; nothing in it is '
            'edited for the site. The md5 of the paper\'s source text is <span class="mono">%s</span>%s, and of this page\'s text file '
            '<span class="mono">%s</span>.'
            % (html_escape(p["edition"]["pandoc"]), p["md5"], ', from the research tree at commit <span class="mono">%s</span>' % html_escape(p["tree"]["commit"])
               if (p.get("tree") or {}).get("commit") else "", e["md5"])]
    return (_page_open("%s · %s · %s" % (e["name"], p["title"], SITE_TITLE), desc, url, "\n".join(head) + "\n", up)
            + '<header class="plain-head"><a class="plain-brand" href="%sindex.html">%s</a>'
              '<nav aria-label="This page">%s</nav></header>\n' % (up, html_escape(SITE_TITLE), "".join(nav))
            + '<main class="plain-main">\n%s%s\n<article class="paper paper-edition">\n%s\n</article>\n%s\n' % (mast, steps, html, steps)
            + '<footer class="plain-foot">%s</footer>\n</main>\n</body>\n</html>\n' % "".join("<p>%s</p>" % f for f in foot)).encode("utf-8")


def _xml_escape(t):
    return html_escape(t).replace('"', "&quot;").replace("'", "&apos;")


def sitemap_urls(papers):
    """Every address a search engine should know, each with the day it last changed where the build knows it
    exactly (else None): the explorer, the Warp page and the list, which are never dated (see the lastmod note
    above; the Warp page changes with the research tree's map, by tools/warpmap.py and between builds, so no date
    written here would stay true); then, for each held paper, its page, its PDF, and the page of each chapter,
    appendix and its references."""
    out = [(SITE_URL, None), (_page_url(warpmap.PAGE), None), (_page_url(PAGES_LIST), None)]
    for p in papers:
        if not p.get("held"):
            continue
        lm = p.get("lastmod") or {}
        out.append((_page_url("data/" + p["page"]), lm.get("page")))
        if p.get("pdf"):
            out.append((_page_url("data/" + p["pdf"]["file"]), lm.get("pdf")))
        out += [(_page_url("data/" + e["page"]), lm.get("text")) for e, _a, _b in (edition_steps(p) if p.get("contents") else [])]
    return out


# The sitemap's own head. Bing Webmaster Tools' site scan of 2026-12-22 read sitemap.xml as a page and counted
# four errors on it: no title, no description, no language, no <h1>. The author's decision the same day,
# reversing the ruling that left the sitemap as it was: answer them in the sitemap itself. The protocol has room
# for it -- its schema (sitemap.xsd, 2008-03-26) opens <urlset> with <xsd:any namespace="##other"
# processContents="strict">, any number of elements of another namespace before the first <url>, which a
# sitemap reader passes over -- so the head is an XHTML 1.0 <html> standing there: lang and xml:lang, a <title>,
# a description and the content-language Bing's own help names, and a <body> holding one <h1>. Read as XML it
# validates against sitemap.xsd with XHTML 1.0 Strict's schema; read as a page, an HTML parser that meets an
# <html> tag inside <body> copies its attributes to the document's own <html>, so the page has lang="en", and
# the title, the description and the <h1> are where a checker looks for them. An XSL stylesheet, the usual way
# to make a sitemap read as a page, would not serve: Chrome 158 (17 November 2026) and Edge 159 (10 December
# 2026), the browser Bing renders with, no longer apply one.
XHTML_NS = "http://www.w3.org/1999/xhtml"
SITEMAP_TITLE = "Sitemap · " + SITE_TITLE
SITEMAP_H1 = "Sitemap of " + SITE_TITLE
SITEMAP_DESCRIPTION = ("Every address of The Master Index for a search engine: the explorer, the warp map, the papers, "
                       "each paper's page and PDF, and each chapter's page.")


def sitemap_head():
    """The sitemap's head: an XHTML <html> in the protocol's extension slot, before the first <url>."""
    return ('<html xmlns="%s" lang="en" xml:lang="en"><head><title>%s</title><meta name="description" content="%s"/>'
            '<meta http-equiv="content-language" content="en"/></head><body><h1>%s</h1></body></html>\n'
            % (XHTML_NS, _xml_escape(SITEMAP_TITLE), _xml_escape(SITEMAP_DESCRIPTION), _xml_escape(SITEMAP_H1)))


def sitemap_xml(papers):
    """The sitemap (the sitemaps.org 0.9 protocol): its head (above), then every address of sitemap_urls(), with
    <lastmod> where it is known."""
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + sitemap_head()
            + "".join("<url><loc>%s</loc>%s</url>\n" % (_xml_escape(u), "<lastmod>%s</lastmod>" % d if d else "")
                      for u, d in sitemap_urls(papers)) + "</urlset>\n").encode("utf-8")


SITEMAP_NS = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
SITEMAP_MAX_URLS, SITEMAP_MAX_BYTES = 50000, 50 * 1024 * 1024


def sitemap_faults(blob):
    """What is wrong with a sitemap by the sitemaps.org 0.9 protocol, [] when nothing is: UTF-8 and well-formed,
    a <urlset> in the protocol's namespace holding <url> elements and, before the first of them only, elements of
    another namespace (the schema's xsd:any ##other); at least one <url>, each with one <loc> that is an absolute
    address under the site's own, written entity-escaped, shorter than 2,048 characters and listed once, and a
    <lastmod> only as a W3C date (YYYY-MM-DD); at most 50,000 addresses and 50 MB."""
    import xml.etree.ElementTree as ET
    faults = []
    if len(blob) > SITEMAP_MAX_BYTES:
        faults.append("%d bytes, over the protocol's 50 MB" % len(blob))
    try:
        text = blob.decode("utf-8")
        root = ET.fromstring(blob)
    except (UnicodeDecodeError, ET.ParseError) as ex:
        return faults + ["not well-formed UTF-8 XML: %s" % ex]
    if not text.startswith('<?xml version="1.0" encoding="UTF-8"?>'):
        faults.append("no XML declaration naming UTF-8")
    if root.tag != SITEMAP_NS + "urlset":
        faults.append("the root is %s, not a urlset in the 0.9 namespace" % root.tag)
    n_urls = sum(1 for u in root if u.tag == SITEMAP_NS + "url")
    if not n_urls:
        faults.append("no <url>, where the protocol asks for one at least")
    if n_urls > SITEMAP_MAX_URLS:
        faults.append("%d addresses, over the protocol's 50,000" % n_urls)
    seen, after = set(), False
    for u in root:
        if u.tag != SITEMAP_NS + "url":
            # ##other: an element of a namespace that is neither the protocol's nor none, and only before the first <url>
            if after or not u.tag.startswith("{") or u.tag.startswith(SITEMAP_NS):
                faults.append("an element %s where only <url> may stand%s" % (u.tag, " (after the first <url>)" if after else ""))
            continue
        after = True
        locs = [c.text or "" for c in u if c.tag == SITEMAP_NS + "loc"]
        if len(locs) != 1:
            faults.append("a <url> with %d <loc> elements" % len(locs))
            continue
        loc = locs[0]
        if not loc.startswith(SITE_URL) or loc != loc.strip() or re.search(r"\s", loc):
            faults.append("%r is not an absolute address under %s" % (loc, SITE_URL))
        if len(loc) >= 2048:
            faults.append("%s is 2,048 characters or longer" % loc[:60])
        if loc in seen:
            faults.append("%s is listed twice" % loc)
        seen.add(loc)
        for c in u:
            if c.tag == SITEMAP_NS + "lastmod":
                if not _W3C_DATE.match(c.text or ""):
                    faults.append("the lastmod %r of %s is not a W3C date (YYYY-MM-DD)" % (c.text, loc))
            elif c.tag not in (SITEMAP_NS + "loc", SITEMAP_NS + "changefreq", SITEMAP_NS + "priority"):
                faults.append("%s carries an element %s the protocol does not define" % (loc, c.tag))
    for raw in re.findall(r"<loc>(.*?)</loc>", text, re.S):
        if re.search(r"&(?!(?:amp|apos|quot|lt|gt);)|['\"<>]", raw):
            faults.append("%s is not entity-escaped" % raw)
    return faults


def sitemap_coverage(blob, papers):
    """The sitemap held against the records: (missing, extra, misdated) -- the addresses sitemap_urls() names
    that it lacks, those it names that sitemap_urls() does not, and those whose lastmod is not the record's."""
    import xml.etree.ElementTree as ET
    got = {}
    for u in ET.fromstring(blob).findall(SITEMAP_NS + "url"):
        loc = next((c.text for c in u if c.tag == SITEMAP_NS + "loc"), None)
        got[loc] = next((c.text for c in u if c.tag == SITEMAP_NS + "lastmod"), None)
    want = dict(sitemap_urls(papers))
    return (sorted(set(want) - set(got)), sorted(set(got) - set(want)),
            sorted(u for u in set(want) & set(got) if want[u] != got[u]))


def sitemap_as_page(blob):
    """What a checker that reads the sitemap's bytes as a web page finds, as Bing's site scan did on 2026-12-22:
    (the lang of the first <html> tag, the text of the first <title>, the first description, the number of <h1>)."""
    from html.parser import HTMLParser

    class Reader(HTMLParser):
        def __init__(self):
            super().__init__(convert_charrefs=True)
            self.lang = self.title = self.description = None
            self.h1, self._title = 0, None

        def handle_starttag(self, tag, attrs):
            a = dict(attrs)
            if tag == "html" and self.lang is None:
                self.lang = a.get("lang")
            elif tag == "title" and self.title is None:
                self._title = []
            elif tag == "meta" and (a.get("name") or "").lower() == "description" and self.description is None:
                self.description = a.get("content")
            elif tag == "h1":
                self.h1 += 1

        def handle_endtag(self, tag):
            if tag == "title" and self._title is not None:
                self.title, self._title = "".join(self._title).strip(), None

        def handle_data(self, data):
            if self._title is not None:
                self._title.append(data)

    r = Reader()
    r.feed(blob.decode("utf-8"))
    r.close()
    return r.lang, r.title, r.description, r.h1


def sitemap_head_faults(blob):
    """What is wrong with the sitemap's head, [] when nothing is. As XML: one XHTML <html> among <urlset>'s
    children, before the first <url>, with lang and xml:lang "en", a <head> holding a <title> and a description
    and a <body> holding one <h1>, the one XHTML <h1> in the sitemap. As a page (sitemap_as_page): lang "en",
    a title, a description of DESCRIPTION_MIN to DESCRIPTION_CHARS characters and exactly one <h1>."""
    import xml.etree.ElementTree as ET
    faults, X = [], "{%s}" % XHTML_NS
    try:
        root = ET.fromstring(blob)
    except ET.ParseError as ex:
        return ["not well-formed XML: %s" % ex]
    kids = [c.tag for c in root]
    heads = [i for i, t in enumerate(kids) if t == X + "html"]
    first_url = kids.index(SITEMAP_NS + "url") if SITEMAP_NS + "url" in kids else len(kids)
    if len(heads) != 1:
        faults.append("%d XHTML <html> elements in the urlset, not one" % len(heads))
    elif heads[0] > first_url:
        faults.append("the head stands after the first <url>")
    else:
        h = root[heads[0]]
        if h.get("lang") != "en" or h.get("{http://www.w3.org/XML/1998/namespace}lang") != "en":
            faults.append('the head\'s <html> does not carry lang and xml:lang "en"')
        if not (h.findtext(X + "head/" + X + "title") or "").strip():
            faults.append("the head has no <title>")
        if not any(m.get("name") == "description" for m in h.iterfind(X + "head/" + X + "meta")):
            faults.append("the head has no description")
        if len(h.findall(X + "body/" + X + "h1")) != 1:
            faults.append("the head's <body> holds %d <h1>, not one" % len(h.findall(X + "body/" + X + "h1")))
    if len(list(root.iter(X + "h1"))) != 1:
        faults.append("%d XHTML <h1> in the sitemap, not one" % len(list(root.iter(X + "h1"))))
    lang, title, desc, h1 = sitemap_as_page(blob)
    if lang != "en":
        faults.append("read as a page: its <html> carries lang %r, not \"en\"" % lang)
    if not title:
        faults.append("read as a page: no <title>")
    if not DESCRIPTION_MIN <= len(desc or "") <= DESCRIPTION_CHARS:
        faults.append("read as a page: a description of %d characters, outside %d to %d" % (len(desc or ""), DESCRIPTION_MIN, DESCRIPTION_CHARS))
    if h1 != 1:
        faults.append("read as a page: %d <h1>, not one" % h1)
    return faults


def edition_page_faults(p, pages):
    """What is wrong with the plain pages of a paper read in chapters, [] when nothing is: its own page carries
    the bibliographic tags, its PDF in its own directory and a link to every page of its contents; every chapter,
    appendix and the references has a page of its own that names itself as canonical, links up to the paper's
    page and to the pages before and after it, and carries no bibliographic tag and no script at all."""
    faults = []
    rel = "data/" + p["page"]
    own = pages.get(rel)
    own = own.decode("utf-8") if isinstance(own, bytes) else own
    if not own:
        return ["%s: the paper's page is missing" % rel]
    for name in ("citation_title", "citation_author", "citation_publication_date"):
        if '<meta name="%s"' % name not in own:
            faults.append("%s: no %s" % (rel, name))
    if p.get("pdf") and '<meta name="citation_pdf_url" content="%s">' % _attr(_page_url("data/" + p["pdf"]["file"])) not in own:
        faults.append("%s: no citation_pdf_url naming the PDF beside it" % rel)
    if own.count('<script type="application/ld+json">') != 1 or own.count("<script") != 1:
        faults.append("%s: not exactly one script element, its JSON-LD" % rel)
    for e, prv, nxt in edition_steps(p):
        crel = "data/" + e["page"]
        if 'href="%s/%s"' % (e["id"], PAGE_NAME) not in own:
            faults.append("%s: no link to %s" % (rel, e["id"]))
        t = pages.get(crel)
        t = t.decode("utf-8") if isinstance(t, bytes) else t
        if not t:
            faults.append("%s: missing" % crel)
            continue
        if re.search(r'<meta name="citation_', t):
            faults.append("%s: carries a bibliographic tag" % crel)
        if "<script" in t:
            faults.append("%s: carries a script element" % crel)
        if len(re.findall(r"<h1\b", t)) != 1:
            faults.append("%s: carries %d <h1>, not one" % (crel, len(re.findall(r"<h1\b", t))))
        if t.count('<link rel="canonical"') != 1 or '<link rel="canonical" href="%s">' % _attr(_page_url(crel)) not in t:
            faults.append("%s: does not name itself as canonical" % crel)
        if '<a rel="up" href="../%s">' % PAGE_NAME not in t:
            faults.append("%s: no link up to the paper's page" % crel)
        want_prev = '<a rel="prev" href="../%s/%s">' % (prv["id"], PAGE_NAME) if prv else '<a rel="prev" href="../%s">' % PAGE_NAME
        if want_prev not in t:
            faults.append("%s: no link to the page before it" % crel)
        if (nxt and '<a rel="next" href="../%s/%s">' % (nxt["id"], PAGE_NAME) not in t) or (not nxt and 'rel="next"' in t):
            faults.append("%s: its link to the page after it is wrong" % crel)
    return faults


def robots_txt():
    return ("# A crawler reads this file only at the root of a host. Under %s it is not at one, and with\n"
            "# none there every page may be crawled; it takes effect when the site is served from a domain of its own.\n"
            "User-agent: *\nAllow: /\n\nSitemap: %s\n" % (SITE_URL, _page_url(SITEMAP))).encode("utf-8")


def search_pages(papers, out_dir=OUT):
    """Every plain file, by its path from the site's root, as bytes: a page per held paper and, for a paper read
    in chapters, a page per chapter, appendix and its references; the list, the sitemap and the robots file. A
    function of the paper records alone, and of the chapter files the records name (read from out_dir, each held
    against its recorded md5, where the records are read back rather than built)."""
    out = {PAGES_LIST: papers_list_page(papers)}
    for p in papers:
        if p.get("held"):
            out["data/" + p["page"]] = paper_page(p)
            if p.get("contents"):
                texts = edition_texts(p, out_dir)
                for e, prv, nxt in edition_steps(p):
                    out["data/" + e["page"]] = edition_chapter_page(p, e, prv, nxt, texts[e["id"]])
    out[SITEMAP] = sitemap_xml(papers)
    out[ROBOTS] = robots_txt()
    return out


def _page_dest(rel, out_dir):
    """Where a plain file is written: under out_dir for a path under data/, beside out_dir for the two
    at the site's root -- and nowhere for those two when out_dir is not a directory named data."""
    if rel.startswith("data/"):
        return os.path.join(out_dir, rel[len("data/"):])
    if os.path.basename(os.path.normpath(out_dir)) == "data":
        return os.path.join(os.path.dirname(os.path.normpath(out_dir)), rel)
    return None


def stray_pages(pages, out_dir=OUT):
    """Plain pages on disk that the records do not make: a paper's page for a paper the site no longer holds,
    and a chapter's page (a directory named as a contents address) a paper no longer has. Paths from data/."""
    out = []
    pdir = os.path.join(out_dir, PAGES_DIR)
    for slug in sorted(os.listdir(pdir)) if os.path.isdir(pdir) else []:
        sd = os.path.join(pdir, slug)
        if os.path.isfile(os.path.join(sd, PAGE_NAME)) and "data/%s/%s/%s" % (PAGES_DIR, slug, PAGE_NAME) not in pages:
            out.append("%s/%s/%s" % (PAGES_DIR, slug, PAGE_NAME))
        for sub in sorted(os.listdir(sd)) if os.path.isdir(sd) else []:
            if _ED_ID.match(sub) and os.path.isfile(os.path.join(sd, sub, PAGE_NAME)) and "data/%s/%s/%s/%s" % (PAGES_DIR, slug, sub, PAGE_NAME) not in pages:
                out.append("%s/%s/%s/%s" % (PAGES_DIR, slug, sub, PAGE_NAME))
    return out


def write_search_pages(papers, out_dir=OUT, log=print, pages=None):
    pages = search_pages(papers, out_dir) if pages is None else pages
    for rel, blob in pages.items():
        dest = _page_dest(rel, out_dir)
        if dest is None:
            log("  %s not written: it belongs beside a directory named data, and %s is not one" % (rel, out_dir))
            continue
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        with open(dest, "wb") as fh:
            fh.write(blob)
    # a page left for a paper the site no longer holds, or for a chapter a paper no longer has, is generated
    # output this build does not write
    for rel in stray_pages(pages, out_dir):
        os.remove(os.path.join(out_dir, rel))
        if rel.count("/") == 3:     # a chapter's page stands alone in its directory, which goes with it
            with contextlib.suppress(OSError):
                os.rmdir(os.path.dirname(os.path.join(out_dir, rel)))
        log("  %s: removed, a plain page the records no longer make" % rel)
    return pages


def read_papers(out_dir=OUT):
    """The paper records back out of data/papers.js, or None."""
    path = os.path.join(out_dir, PAPERS_JS)
    if not os.path.isfile(path):
        return None
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    if not (text.startswith(PAPERS_PREFIX) and text.endswith(WRAP_SUFFIX)):
        return None
    return json.loads(text[len(PAPERS_PREFIX):-len(WRAP_SUFFIX)])


def equation_points(spectra):
    """Every measured channel with its measured delta and the equation's, for
    the figure the page draws: [Z, charge, l, delta_measured, delta_equation].
    The same rows equation_figures scores, so the two cannot disagree."""
    pts = []
    for r in spectra.rows:
        if r["grade"] != "measured":
            continue
        Z, c, l = int(r["Z"]), int(r["charge"]), int(r["l"])
        if (Z - c) >= 1 and (Z - c) not in populate.LW1.GROUND:
            continue
        eq = populate.channel_delta(Z, c, l, "observed")
        if eq is None:
            continue
        pts.append([Z, c, l, float(r["delta"]), round(eq, 6)])
    return {"status": populate.PINNED, "rows": pts,
            "columns": ["Z", "charge", "l", "delta_measured", "delta_equation"],
            "source": "COORDINATES-2.13's measured rows (delta READ) against the channel "
                      "equation as populate.channel_delta computes it (PINNED)"}


# ---------------------------------------------------------------------------
# the particle indexes -- DOCKET 27 and 28 of research/warp-drive/
# ---------------------------------------------------------------------------
# The other session's tree seats three indexes of the particles that are not
# periodic atoms -- the 30 fundamental particles, the 250 mesons and the 292
# baryons of the PDG 2026 table, captured once with its provenance -- and a
# docket-28 finding on quasiparticles. The site imports those instruments by
# path and ships what they report: every member with its coordinates, each
# value carrying a status; the cells, the channel, the collisions; every
# refused coordinate with the measurement that refuses it. Nothing here is
# retyped: a figure the instruments do not return is not on the site.
WARP_ROOT = os.path.join(REPO, "research", "warp-drive")
PARTICLES_JS = "particles.js"
PARTICLES_PREFIX = "window.__mi = window.__mi || {}; window.__mi.particle_index = "
_WARP = {}


def warp_modules(root):
    """The particle instruments imported from the warp tree at `root`, once.
    They import each other by bare name and reach the repository's tools/ two
    levels up, so the tree's own directory goes on sys.path and nothing is
    copied."""
    root = os.path.abspath(root)
    if root in _WARP:
        return _WARP[root]
    if not os.path.isfile(os.path.join(root, "fundamental.py")):
        _WARP[root] = None
        return None
    import importlib
    # the root stays on sys.path: registry imports the other instruments lazily by name
    if root not in sys.path:
        sys.path.insert(0, root)
    mods = {n: importlib.import_module(n)
            for n in ("pdgcapture", "fundamental", "mesons", "baryons", "docket27", "registry")}
    try:
        mods["fqh"] = importlib.import_module("fqh")
    except Exception as e:  # noqa: BLE001 -- DOCKET 30 may not be in an older tree
        mods["fqh"] = None
        mods["fqh_error"] = repr(e)
    for extra in ("bosonqp", "readrezayi"):
        try:
            mods[extra] = importlib.import_module(extra)
        except Exception as e:  # noqa: BLE001 -- DOCKET 31/32 may not be in an older tree
            mods[extra] = None
            mods[extra + "_error"] = repr(e)
    try:
        mods["particlesweep"] = importlib.import_module("particlesweep")
    except Exception as e:  # noqa: BLE001 -- DOCKET 29 may not be in an older tree
        mods["particlesweep"] = None
        mods["particlesweep_error"] = repr(e)
    try:
        mods["quasiparticle"] = importlib.import_module("quasiparticle")
    except Exception as e:  # noqa: BLE001 -- the docket is in progress on the other session
        mods["quasiparticle"] = None
        mods["quasiparticle_error"] = repr(e)
    for extra in ("spin4", "subpop", "nucbands", "nbcapture", "deformed", "bonds", "predict", "ghosts", "demand",
                  "deformedbands", "gravity", "overlaprule", "mi", "hlaw", "phonondex", "kpointdex", "nspin", "corepdex"):
        try:
            mods[extra] = importlib.import_module(extra)
        except Exception as e:  # noqa: BLE001 -- DOCKET 33-39, 36b and 49 may not be in an older tree
            mods[extra] = None
            mods[extra + "_error"] = repr(e)
    # Until 2026-12-27 the tree's index of channel shapes was seated on the spectra index as built, its rows of
    # Z = 119 and 120 a bare 0: 209 shapes, twenty of them only those blanks. The author ruled the 191 of the filled
    # rows seated. A tree older than that ruling borrows this process's populate, whose reader fills the rows, so it
    # is handed the file as built and keeps the figures its own register states.
    try:
        ch = importlib.import_module("channels")
        if not hasattr(ch, "as_built_index"):
            ch._SP = populate.Spectra(populate.DEFAULT_SPECTRA, filled=None)
    except Exception as e:  # noqa: BLE001 -- an older tree may not have the module
        mods["channels_error"] = repr(e)
    mods["root"] = root
    _WARP[root] = mods
    return mods


def _warp_commit(root):
    try:
        with open(os.path.join(root, "STATE.json"), encoding="utf-8") as fh:
            return json.load(fh).get("commit")
    except Exception:  # noqa: BLE001
        return None


PARTICLE_COORDS = {
    "fundamental": [
        {"name": "2J", "meaning": "spin, doubled so it is an integer", "status": "READ"},
        {"name": "Q3", "meaning": "electric charge in thirds, so a quark's is an integer", "status": "READ"},
        {"name": "COL", "meaning": "the dimension of the colour representation: 3 for a quark, 8 for the gluon, 1 otherwise; not in the capture, assigned from the Standard Model's definition and the assignment printed", "status": "PINNED"},
        {"name": "GEN", "meaning": "generation, 1 to 3 for a fermion and 0 for a boson, derived from the PDG id", "status": "DERIVED"},
    ],
    "mesons": [
        {"name": "2J", "meaning": "spin, doubled", "status": "READ"},
        {"name": "P", "meaning": "parity", "status": "READ"},
        {"name": "2I", "meaning": "isospin, doubled", "status": "READ"},
        {"name": "Q3", "meaning": "electric charge in thirds", "status": "READ"},
    ],
    "spin4": [
        {"name": "P", "meaning": "parity", "status": "READ"},
        {"name": "2I", "meaning": "isospin, doubled", "status": "READ"},
        {"name": "Q3", "meaning": "electric charge in thirds", "status": "READ"},
    ],
    "baryons": [
        {"name": "2J", "meaning": "spin, doubled", "status": "READ"},
        {"name": "P", "meaning": "parity", "status": "READ"},
        {"name": "2I", "meaning": "isospin, doubled", "status": "READ"},
        {"name": "Q3", "meaning": "electric charge in thirds", "status": "READ"},
        {"name": "S", "meaning": "strangeness, from the quark content by the pinned case convention", "status": "DERIVED"},
        {"name": "C", "meaning": "charm, likewise", "status": "DERIVED"},
        {"name": "B", "meaning": "beauty, likewise", "status": "DERIVED"},
    ],
}
PARTICLE_TITLES = {
    "fundamental": "The fundamental particles of the Standard Model",
    "mesons": "The mesons",
    "baryons": "The baryons",
    "spin4": "The spin-4 mesons",
}


def _antimatter(D27, F):
    """Antimatter counted rather than implied, and the three particles the
    author asked for by name, resolved by name with their cells."""
    rows, tot = D27.antimatter()
    _m, charted, _u = D27.charted()
    names = {t[0]: t for t in F.rows()}
    named = []
    for what, where, cell in D27.named_by_hand():
        sym = {"photon": "gamma", "muon": "mu-", "antimuon": "mu+"}[what]
        named.append({"what": what, "name": sym, "index": where.split(".")[0], "cell": list(cell),
                      "coordinates": dict(zip(F.NAMES, cell))})
    return {
        "antimatter": {"by_index": [{"index": a, "antiparticles": b, "members": c} for a, b, c in rows],
                       "total": tot, "of_charted": charted, "share": round(tot / float(charted), 2),
                       "note": "an antiparticle is a member in its own right, never a footnote on the particle: the positron's charge is not the electron's, and a chart that merged them would be charting an equivalence class it had not declared",
                       "status": "DERIVED"},
        "named": {"rows": named, "status": "READ",
                  "note": "a total can be right while a named member is missing, so the three the author asked for are resolved by name; the photon shares its cell with the Z, because no quantum number separates them"},
    }


def _sweep(PS):
    """DOCKET 29 as the site carries it: every chart the three member sets
    admit, swept; the seating, the two refusals, and the measurements."""
    OR = PS.OR
    census = PS.census()
    honest = PS.honest_occupancy()
    current = PS.current_occupancy()
    ruling = OR.seated_channels()
    hits_r = PS.hits()
    hits_h = PS.hits(honest)
    parent, cols, chan = PS.SEATED
    X = OR.baryon_isomultiplet()
    K, h, w = PS.mi.cell(X)
    grounds = OR.grounds(parent, cols)
    ok, nhit, ntot, late, osc, maj, reach = OR.ground_reach_stable(parent, cols)
    missing, outside = PS.corners_outside_hull()
    refused_why = {
        ("baryons", ("P", "2I", "Q3")): "K1 is already held by a seated row of the overlap rule; that rule's own census leaves its rows out because novelty there means novel against the index the rule was handed, and that exclusion does not transfer to a new parent",
        ("fundamental", ("Q3", "GEN")): "arity 2: the statistics language closes every arity-2 chart in the tree for free (105 of 105), so what the chart shows is join-closure, which is K1, and K1 is occupied; it is the third arity-2 chart to reach K4 and the third refused",
    }
    return {
        "status_note": "every sub-chart of every particle member set, each subset of its declared columns of size two or more, enumerated and adjudicated against the index as it stands; a census, not a search. The sweep is the other session's; the site reads its record",
        "census": {p: len(v) for p, v in census.items()},
        "charts": sum(len(v) for v in census.values()),
        "by_channel": {p: sorted(((list(c), n, k) for c, n, k in v), key=lambda t: (t[2], -t[1])) for p, v in census.items()},
        "occupancy": {"before_this_sweep": sorted(honest), "now": sorted(current), "by_the_overlap_rules_own_census": sorted(ruling),
                      "gap": PS.occupancy_gap(),
                      "note": "the honest occupancy counts the overlap rule's seated rows and leaves out the row this sweep itself seated; the rule's own census leaves its rows out, which is right for its question and not for this one"},
        "hits": {"against_the_overlap_rules_census": [{"parent": a, "cols": list(b), "cells": c, "channel": d} for a, b, c, d in hits_r],
                 "against_the_honest_occupancy": [{"parent": a, "cols": list(b), "cells": c, "channel": d} for a, b, c, d in hits_h]},
        "seated": {"parent": parent, "cols": list(cols), "channel": chan, "cells": len(X),
                   "cell": {"channel": K, "height": h, "width": w},
                   "registered_as": "baryon_isomultiplet: the same 278 baryons, isospin against charge with flavour dropped",
                   "grounds": grounds, "grounds_note": "the overlap rule's four grounds, each measured",
                   "reach": {"passes": ok, "hits": nhit, "cuts": ntot, "late": late, "oscillates": osc, "majority": maj,
                             "sweep": [{"cut": a, "cells": b, "channel": c} for a, b, c in reach]},
                   "rows": [{"I2": i, "Q3": q} for i, q in PS.isomultiplet_rows()],
                   "corners_not_held": [list(m) for m in missing], "corners_outside_hull": outside,
                   "reading": "a multiplet's charge span widens with its isospin, steeply enough to cut the corners off; the chart is that widening and nothing else. Geometry is hull-completeness on coordinate pairs, and the four box points the chart does not hold fall outside the convex hull of the sixteen it does",
                   "why_arity_2_does_not_reach_it": "at K5 the statistics bit is forced by law from geometry, so the free pass changes nothing and the seating stands on geometry, which 31 of the 105 arity-2 charts fail",
                   "status": "DERIVED", "verdict_status": "READ"},
        "refused": [{"parent": a, "cols": list(b), "channel": c, "why": refused_why.get((a, b), d),
                     "cells": next((n for cc, n, k in census[a] if cc == b), None), "verdict": "REFUSED", "status": "READ"}
                    for a, b, c, d in PS.REFUSED],
        "arity2_freeness": _freeness(PS.arity2_freeness),
        "claimed": "over the three particle member sets, every chart their declared columns admit has been enumerated and adjudicated: one seated, two refused with reasons, and the rest reach an occupied channel",
        "not_claimed": ["a chart on a coordinate none of the three modules declares (C-parity, G-parity, lepton number, mass) is not in this census; each was refused in its own module for a stated reason, and reaching for one after seeing which channels are short would be a fitted move",
                        "the registry does not claim completeness: this is a census over three member sets, not over member sets nobody has thought of"],
        "channels_note": "seven of the eight closure channels are now occupied; only K4 is empty, and every chart that ever reached it was arity 2",
    }


def _fqh(FQ):
    """DOCKET 30 as the site carries it: the quasiparticles of the Laughlin
    states, computed from the closed form, indexed by a measured filling."""
    rows = FQ.rows()
    K, h, w = FQ.cell()
    verdict, why = FQ.verdict()
    anyons, fermions, bosons = FQ.anyon_fraction()
    return {
        "id": "fqh", "title": "The quasiparticles of the fractional quantum Hall states",
        "member": "a quasiparticle of the Laughlin state at filling 1/m, m odd; the state has exactly m of them, j = 0 to m − 1, and j = 0 is the vacuum",
        "source": FQ.SOURCE[0], "source_status": "PINNED",
        "source_note": "computed from a closed form, not read from a table; every coordinate is an exact rational",
        "reach": FQ.REACH, "states": len(FQ.states()), "members": len(rows), "charted": len(rows),
        "observed": [{"m": m, "filling": f, "fundamental_charge": q} for m, f, q in FQ.observed_states()],
        "observed_note": "three of the twelve states have a reported plateau; the rest are the sequence's own continuation, declared as such because a rule's continuation is not a measurement",
        "coordinates": [
            {"name": "STAT", "meaning": "0 boson, 1 fermion, 2 anyon, from the exchange phase θ/π = j²/m mod 1", "status": "DERIVED"},
            {"name": "ORD", "meaning": "the order of the exchange phase: the denominator of θ/π", "status": "DERIVED"},
            {"name": "CHORD", "meaning": "the order of the charge: the denominator of Q = j/m", "status": "DERIVED"},
            {"name": "M", "meaning": "the inverse filling fraction; 1/m is the quantised Hall conductance in units of e²/h, the number the experiment reads off the plateau", "status": "READ"},
        ],
        "refused": [{"coordinate": "j, Q, θ", "verdict": "REFUSED", "status": "READ",
                     "why": "j is the quasiparticle's address within its state, and charting it would be a relabelling; Q and θ are near-injective rationals, which the overlap rule calls row labels; their orders are charted instead"}],
        "cells": len(FQ.index()), "cell": {"channel": K, "height": h, "width": w}, "closers": FQ.closers(FQ.index()),
        "rows": [{"m": m, "j": j, "Q": _frac(Q), "theta": _frac(t), "coords": [st, o, c, m], "observed": m in FQ.OBSERVED}
                 for m, j, Q, t, st, o, c in rows],
        "sweep": [{"box": a, "cells": b, "channel": c, "closers": d, "degenerate": g} for a, b, c, d, _e, _f, g in FQ.sweep()],
        "verdict": verdict, "why": why, "verdict_status": "READ",
        "verdict_note": "the box is a reach over one kind of system, more of the same thing further out, and the channel moves with it, K2 then K0; the earlier anyon chart varied which theories were included rather than how much data there was",
        "statistics": {"anyons": anyons, "fermions": fermions, "bosons": bosons, "status": "DERIVED",
                       "note": "not one of the members is a fermion, and it is forced: θ/π = j²/m is a half-integer only if m divides 2j², and m is odd, so the phase is a whole integer instead"},
        "fractional_charges": [{"m": m, "denominators": d} for m, d in FQ.fractional_charges()],
        "e_over_3": {"text": "the e/3 quasiparticle is not a prediction: its fractional charge was measured directly by shot noise in 1997, in a system built only from electrons", "status": "READ"},
        "not_here": "the non-abelian states (Moore–Read, Read–Rezayi) are a further member set and are not here",
        "in_progress": True,
    }


def _bosonqp(BQ):
    """DOCKET 31 as the site carries it: the composite bosonic excitations,
    every number computed by three stated rules from what the object is made
    of, as a sublattice beside the tree's own bosons."""
    K, h, w = BQ.cell()
    nb, nq, bsub, qsub, subset, outside, nunion, usub = BQ.relation()
    tot, full, n5, f5 = BQ.box_freeness()
    return {
        "id": "bosonqp", "title": "The composite bosonic excitations, as a sublattice of the bosons",
        "member": "a bosonic collective excitation of a solid: a composite of electrons and holes in one spin state, a collective mode named by the symmetry it breaks, or a hybrid of two modes",
        "source": BQ.SOURCE[0], "source_status": "DERIVED",
        "source_note": "nothing is written down as a value: charge adds and spin combines by angular-momentum addition for a composite, a broken generator's rank and commutation fix a collective mode's numbers, and a hybrid inherits what its constituents share; the electron and the photon are read from the fundamental index",
        "coordinates": [{"name": "2J", "meaning": "spin, doubled, computed", "status": "DERIVED"},
                        {"name": "Q3", "meaning": "electric charge in thirds, computed", "status": "DERIVED"}],
        "rules": [{"rule": "composition", "text": "charge adds; spin combines by angular-momentum addition, so a composite is one member per spin state; a hole is the electron with its charge negated"},
                  {"rule": "broken symmetry", "text": "2J is twice the broken generator's rank under rotation and Q3 is zero where the generator commutes with the charge operator; the phonon comes out a vector mode, which the three acoustic branches require"},
                  {"rule": "hybridisation", "text": "a hybrid mixes only modes that agree on every quantum number and inherits the shared value; a disagreement is an error, not a choice"}],
        "members": [{"kind": k, "name": n, "coords": [j, q]} for k, n, j, q in BQ.members()],
        "composites": [{"name": n, "parts": list(pts), "coords": [j, q]} for n, pts, j, q in BQ.rows()],
        "broken": [{"name": n, "breaks": b, "generator": g, "coords": [j, q]} for n, b, g, j, q in BQ.broken_rows()],
        "hybrids": [{"name": n, "parts": list(pts), "coords": [j, q]} for n, pts, j, q in BQ.hybrid_rows()],
        "excluded": [{"name": n, "parts": list(pts), "spins": list(sp), "why": why} for n, pts, sp, why in BQ.excluded()],
        "cells": len(BQ.index()), "cell": {"channel": K, "height": h, "width": w}, "closers": BQ.closers(),
        "relation": {"boson_cells": nb, "qp_cells": nq, "bosons_sublattice": bsub, "qp_sublattice": qsub, "qp_subset_of_bosons": subset,
                     "outside": [list(c) for c in outside], "union_cells": nunion, "union_sublattice": usub,
                     "outside_members": [{"cell": list(c), "members": m} for c, m in BQ.outside()],
                     "note": "the tree's own bosons on (2J, Q3) are already a sublattice; the excitations are a sublattice; they are not a subset; the cells outside are the extension, and the union is still a sublattice", "status": "DERIVED"},
        "channel_note": {"is_chain": BQ.is_chain(), "box": {"subsets": tot, "closing_all": full, "of_this_size": n5, "of_this_size_closing": f5},
                         "text": "the channel is measured over the chart's own box rather than asserted: how many subsets of the box close under every language, and how many of the chart's own size do"},
        "in_progress": True,
    }


def _readrezayi(RR):
    """DOCKET 32 as the site carries it: the non-abelian Hall quasiparticles,
    the Z_k parafermion primaries of the Read-Rezayi series, computed from the
    closed form and validated against the two values the literature fixes."""
    rows = RR.rows()
    K, h, w = RR.cell()
    verdict, why = RR.verdict()
    nA, nN, shared, a_in_n, n_in_a, a_sub, n_sub = RR.nesting()
    return {
        "id": "readrezayi", "title": "The non-abelian Hall quasiparticles: the Read–Rezayi series",
        "member": "a primary field of the Z_k parafermion theory of the Read–Rezayi state at filling ν = 2 + k/(k+2); Moore–Read is k = 2",
        "source": RR.SOURCE[0], "source_status": "PINNED",
        "source_note": "computed from the closed form h = l(l+2)/(4(k+2)) − m²/(4k) with (l, m) identified with (k − l, m − k); exact rationals",
        "reach": RR.REACH, "levels": len(RR.levels()), "members": len(rows), "cells": len(RR.index()),
        "cell": {"channel": K, "height": h, "width": w}, "closers": RR.closers(RR.index()),
        "observed": [{"k": k, "filling": f, "name": n, "nu": _frac(RR.filling(k)), "fundamental_charge": _frac(RR.fundamental_charge(k))} for k, (f, n) in sorted(RR.OBSERVED.items())],
        "coordinates": [{"name": "STAT", "meaning": "0 boson, 1 fermion, 2 anyon, from h mod 1", "status": "DERIVED"},
                        {"name": "ORD", "meaning": "the order of the topological twist: the denominator of h", "status": "DERIVED"},
                        {"name": "CHORD", "meaning": "the order of the quasihole charge", "status": "DERIVED"},
                        {"name": "K", "meaning": "the level, which names the filling fraction ν = 2 + k/(k+2)", "status": "READ"}],
        "rows": [{"k": k, "l": l, "m": m, "h": _frac(hh), "Q": _frac(Q), "coords": [st, o, c, k], "observed": k in RR.OBSERVED} for k, l, m, hh, Q, st, o, c in rows],
        "validation": [{"what": a, "computed": str(b), "expected": str(c), "agrees": d} for a, b, c, d in RR.validation()],
        "sweep": [{"box": a, "cells": b, "channel": c, "closers": d, "degenerate": g} for a, b, c, d, _e, _f, g in RR.sweep()],
        "verdict": verdict, "why": why, "verdict_status": "READ",
        "fermions": [{"k": k, "l": l, "m": m, "h": _frac(hh)} for k, l, m, hh in RR.fermions()],
        "fermions_note": "the abelian index proved that no Laughlin quasiparticle is a fermion; this series has them, the first the Ising ψ at h = 1/2, so that theorem was about the abelian ones",
        "nesting": {"abelian_cells": nA, "nonabelian_cells": nN, "shared": shared, "abelian_in_nonabelian": a_in_n, "nonabelian_in_abelian": n_in_a, "abelian_sublattice": a_sub, "nonabelian_sublattice": n_sub,
                    "note": "on the three coordinates the two Hall indexes share, neither nests in the other and neither is a sublattice: the negative counterpart of the bosonic result", "status": "DERIVED"},
        "in_progress": True,
    }


def _freeness(fn):
    """The arity-2 freeness sweep, or the finding that it cannot run: the sweep
    walks every registered module and raises, by its own design, when one
    declares no coordinate names to it, so a newly seated index that has not
    yet declared them stops the sweep rather than going missing quietly."""
    try:
        return {"absent": False, "by_language": {L: {"closes": a, "charts": b} for L, (a, b) in fn().items()}}
    except KeyError as e:  # noqa: BLE001 -- the sweep's own guard
        return {"absent": True, "finding": public_text(str(e).strip("'\"")), "status": "READ",
                "note": "the sub-chart sweep refused to run on this tree: a newly seated index declares neither a coordinate entry nor coordinate names to it, and the sweep raises rather than skipping, by its own design; recorded, not repaired, and the figures it would give are not carried"}


def _spin4(S4, extra):
    """DOCKET 34 as the site carries it: the ten spin-4 mesons as a seated
    index of their own -- a sub-population of the mesons (2J = 8) charted on
    the three coordinates that vary over it, seated on the table's own status
    as its reach, the tree's only K4. Both readings the instrument prints
    are carried: K5 on the established states alone, K4 once the status-2
    states are admitted."""
    K, h, w = S4.cell()
    moves, ks = S4.channel_moves()
    ec, ek = S4.established_reading()
    f = _freeness(S4.arity_freeness)
    spins, const = S4.spin_is_constant()
    rows = [{"name": n, "pdgid": pid, "coords": [P, i, q], "extra": dict(extra(pid), pdg_status=s)}
            for n, pid, P, i, q, s in sorted(S4.rows())]
    return {
        "id": "spin4", "title": PARTICLE_TITLES["spin4"],
        "member": "a meson of spin 4 (2J = 8) of the PDG table, a sub-population of the meson index; antiparticles separate",
        "coordinates": PARTICLE_COORDS["spin4"],
        "members": len(rows), "charted": len(rows), "unplaced": [], "unplaced_why": "",
        "cells": len(S4.index()), "cell": {"channel": K, "height": h, "width": w}, "closers": S4.closers(),
        "rows": rows,
        "parent": "mesons", "held_constant": {"coordinate": "2J", "value": spins[0] if spins else None, "constant": const,
                                              "note": "2J is the same for every member, so it carries no information and is not a coordinate here; that is what makes the effective arity 3"},
        "massless": S4.massless(),
        "massless_note": "PDG prints no mass for these; they are charted anyway, because mass is not a coordinate of this index and the meson index already refuses it as one",
        "reach": {"on": "PDG status, the table's own flag for how established a state is, which every row carries",
                  "cuts": [{"status_max": c, "members": n, "cells": x, "channel": k} for c, n, x, k in S4.reach()],
                  "moves": moves, "channels_seen": ks,
                  "established": {"cells": ec, "channel": ek, "note": "on the established states alone (status 0 and 1) the index is K%d; it is K%d only once the status-2 states are admitted -- both readings are true, and the K%d is quoted with its condition" % (ek, K, K)},
                  "why_not_mass": "mass is not total over this member set, so a sweep by mass never reaches the full set and cannot test it; refusing an index because a variable it never claimed fails to order it is not a test of the index",
                  "status": "DERIVED"},
        "arity": {"effective": len(PARTICLE_COORDS["spin4"]), "statistics_at_arity_2": ({"closes": f["by_language"]["statistics"]["closes"], "charts": f["by_language"]["statistics"]["charts"]} if not f["absent"] else dict(f)),
                  "note": "at arity 2 statistics closes every chart in the tree, so a K4 there is join-closure and nothing more; at arity 3 it closes 59 of 125, so here the bit is earned -- the first chart of arity 3 or more to reach K4", "status": "DERIVED"},
        "tests": {"box_invariance": "the channel moves with the reach, so the box-invariance test seats it: K4 is a property of the data and not of the construction",
                  "reach_gate": "the overlap rule's reach gate would call a channel arriving at the last cut a late arrival; that gate governs coarsenings of an already-charted member set, and this is a new member set, as the three PDG indexes were",
                  "note": "the two tests disagree here and the disagreement is on the record rather than resolved by picking the convenient one", "status": "READ"},
        "channels": {"all_occupied": True, "note": "with this seating every one of the eight closure channels is carried by some index; that is a statement about eight cells, not about how many indexes there are, and the tree's completeness flag stays False"},
        "verdict": "SEAT", "verdict_status": "READ",
        "refused": [],
    }


def _subpop(SP):
    """DOCKET 33 as the site carries it: the member sub-population sweep --
    one coordinate held to one value over every index with declared
    coordinates -- with its census, its two hits at the last empty channel,
    the recursion determination that corrected itself, and the candidates run
    and not seated, in the instrument's own figures."""
    tested, closed, unocc = SP.census()
    tot, pairs, longest = SP.family_nesting()
    m, c, sub, box = SP.chiral_goldstone()
    n_ew, held = SP.electroweak()
    lat = SP.lattices()
    routes = {
        "IAEA ENSDF API": "closed: the network route this build runs behind refuses it",
        "pypi radioactivedecay": "closed: installs, but carries decay data only -- half-lives, modes, progeny -- and no level energies, no J^P per level, no bandhead K",
        "pypi nucleardata": "closed: no such distribution",
        "the corpus": "closed: nothing in this repository's own inventories names a nuclear level scheme",
        "the paper database": "open: two published data tables carrying level energy E and I^pi per band member, reached through a paper database rather than by direct fetch",
    }
    return {
        "title": "Every member sub-population, swept",
        "status_note": "every earlier sweep varied the columns of a chart; this one varies the members -- one coordinate held to one value, over every index that declares its coordinates -- and asks whether the sub-population is closed and what channel it reaches; nothing is seated by it, and its figures are the instrument's",
        "census": {"tested": tested, "closed_sets": closed, "reaching_an_unoccupied_channel": unocc, "status": "DERIVED",
                   "occupancy_note": "occupancy is measured as it stood before this sweep's own finding was acted on: the spin-4 index it found was then seated at K4, and measured against live occupancy the finding would erase itself"},
        "hits": [{"parent": nm.split(".")[0], "coordinate": col, "value": v, "cells": n, "channel": k, "effective_arity": eff,
                  "verdict": "statistics free at arity 2, refused" if eff <= 2 else "statistics earned at arity 3", "status": "DERIVED"}
                 for nm, col, v, n, k, eff in SP.unoccupied_hits()],
        "spin4_under_mass": {"cuts": [{"mass_max_MeV": a, "cells": b, "channel": k} for a, b, k in SP.spin4_reach()],
                             "massless": SP.spin4_massless(),
                             "note": "under the parent's own reach, mass, the population is K5 at every cut and never K4: the K4 rests on two rows the table gives no mass; it was then seated on a different reach, the table's status, which is total where mass is not -- both statements stand, and which reach a channel survives is part of the finding",
                             "status": "DERIVED"},
        "lattices": {"rows": [{"index": nm, "cells": n, "lattice": isl} for nm, n, isl in lat],
                     "count": sum(1 for _n, _c, l in lat if l), "not": sum(1 for _n, _c, l in lat if l is False), "undetermined": sum(1 for _n, _c, l in lat if l is None),
                     "note": "only these are closed under meet and join, so \"a sublattice of the index\" is well-posed only for them; for the rest the sweep tests closure in the ambient box, which is the right test and had the wrong word attached to it in an earlier reading", "status": "DERIVED"},
        "family": {"closed_sets": tot, "containments": pairs, "longest_chain": longest,
                   "note": "within the sweep's own family; a fact about the family and not about the lattices, as the exhaustive pass below shows", "status": "DERIVED"},
        "recursion": [{"lattice": nm, "cells": n, "chain": ch, "bad_intermediates": bad, "stalls_at": ends, "maximal": maxi,
                       "verdict": "exact -- peels to empty, the longest chain a lattice of this size admits" if maxi else "a verified lower bound; the greedy peel stalls at %d cells" % ends}
                      for nm, n, ch, bad, ends, maxi in SP.recursion()],
        "recursion_note": "each lattice peeled one element at a time with closure tested directly at every step and every intermediate re-checked; a first attempt used a removability shortcut that assumed the containing set was closed, produced a chain with ten intermediates that were not closed, and was discarded",
        "exhaustive": [{"index": nm, "cells": n, "closed_sets": ns, "longest_chain": ch} for nm, n, ns, ch in SP.exhaustive()],
        "exhaustive_note": "every subset of every index small enough to enumerate (at most %d cells): one sixteen-cell chart alone holds more closed sets than the whole family sweep found across the tree" % SP.EXHAUSTIVE_LIMIT,
        "too_large": [{"index": nm, "cells": n} for nm, n in SP.too_large()],
        "too_large_note": "where the true depth is not determined, named rather than implied",
        "candidates": {
            "chiral_goldstone": {"members": m, "cells": c, "sublattice": sub, "full_box": box,
                                 "text": "the pseudoscalar mesons are the pseudo-Goldstone bosons of chiral symmetry breaking, so a rule derives their J^P = 0- rather than reading it; they are a sublattice of the mesons, but a full product box is always closed, so the property is free -- recorded, not seated", "status": "DERIVED"},
            "electroweak": {"cells": n_ew, "held_by_fundamental": held,
                            "text": "the three Goldstones eaten by the W+, W- and Z land on cells the fundamental index already holds: a relabelling of three charted members, refused", "status": "DERIVED"},
            "nuclear_bands": {"routes": [{"route": "this repository's inventories" if r == "the corpus" else r, "state": routes.get(r, w)} for r, w in SP.NUCLEAR_ROUTES],
                              "sources": [{"arxiv": a, "what": w, "bands_or_states": nb, "nuclei": nn, "candidate": cand} for a, w, nb, nn, cand in SP.BAND_SOURCES],
                              "text": "a rotational band is the Goldstone tower of broken rotational symmetry in a deformed nucleus, and its members are nuclear excited states, which need a level scheme; four routes to one were closed, and the fifth opened by changing the operation -- a join over a paper database rather than a meet of two constraints -- and returned two different physical objects, only one of them the candidate; nothing is seated from either, because a total capture must be shown total",
                              "status": "READ"},
        },
        "in_progress": True,
    }


def _nuclear(N, C, D):
    """DOCKET 35 as the site carries it: the nuclear excited states of the
    magnetic and antimagnetic rotational bands as an index on (2I, parity),
    with the capture's own totality argument, its three refusals counted
    apart, the free K2 said rather than banked, and the second paper's
    status (DOCKET 36) beside it."""
    K, h, w = N.cell()
    heads = {(b["table"], b["A"], b["el"], b["band"]): b for b in N.bandrows()}
    rows, seen = [], {}
    for r in N.members():
        A, el, tb, band, E = int(r["A"]), r["el"], r["table"], int(r["band"]), r["E_keV"]
        key = "%d%s-%s-%d-%s" % (A, el, tb, band, E)
        if key in seen:
            seen[key] += 1
            key += "~%d" % seen[key]
        else:
            seen[key] = 0
        hd = heads.get((tb, r["A"], el, r["band"]), {})
        rows.append({"name": "%d%s %s band %d · %s keV" % (A, el, tb, band, E), "key": key,
                     "coords": [int(r["2I"]), int(r["par"])],
                     "extra": {"table": tb, "A": A, "Z": int(r["Z"]), "N": A - int(r["Z"]), "el": el, "band": band, "E_keV": E,
                               "band_levels": int(hd["levels"]) if hd.get("levels") else None, "head_E": hd.get("head_E") or None}})
    nb_nospin, nb_nopar, nb_unplaced = N.refusals()
    reasons = collections.Counter(C.nospin_reason().values())
    steps = C.steps()
    mr = steps.get("MR", {}); amr = steps.get("AMR", {})
    bt = N.by_table()
    arity3 = [{"coordinates": list(c), "channel": k, "cells": n, "cell": {"channel": cl[0], "height": cl[1], "width": cl[2]}} for c, k, n, cl in N.ARITY3]
    cen = C.census()
    index = {
        "id": "nucbands", "title": "The nuclear excited states in rotational bands",
        "member": "a nuclear excited state in a magnetic or antimagnetic rotational band, carrying spin I and parity as a particle carries J and P; the bands themselves are measured as a sub-population and not seated",
        "coordinates": [{"name": "2I", "meaning": "spin, doubled so a half-integer spin stays an integer", "status": "READ"},
                        {"name": "P", "meaning": "parity, +1 or −1", "status": "READ"}],
        "members": len(rows), "charted": len(rows), "levels_captured": len(N.levels()), "unplaced": [], "unplaced_why": "",
        "rows": rows,
        "cells": len(N.index()), "cell": {"channel": K, "height": h, "width": w}, "closers": N.closers(N.index()) if hasattr(N, "closers") else ["statistics"],
        "free_channel": {"arity": N.statistics_is_free()[0], "free": N.statistics_is_free()[1], "status": "DERIVED",
                         "note": "at arity 2 the statistics closer is vacuous, so the K2 is the free one and the index really closes in nothing, which is where the mesons and baryons sit too; said rather than banked"},
        "supersets": {"rows": arity3, "status": "DERIVED", "note": "every superset of (2I, P) over the five coordinates the capture carries loses the channel: the extra coordinate buys cells and costs the free pass; all seven measured, the last on a ninety-minute run after a forty-minute one timed out and was named unmeasured rather than filled in"},
        "refusals": {"bands_no_spin": nb_nospin, "bands_no_spin_reasons": {"energy_unknown": reasons.get("ENERGY-UNKNOWN", 0), "spin_relative": reasons.get("SPIN-RELATIVE", 0)},
                     "levels_no_parity": nb_nopar, "levels_no_spin_in_a_band": nb_unplaced,
                     "unplaced": [{"table": u["table"], "A": int(u["A"]), "el": u["el"], "band": int(u["band"]), "E_keV": u["E_keV"], "Egamma": u["Egamma"], "closes": u["closes"] == "True"} for u in N.unplaced_rows()],
                     "status": "READ",
                     "note": "three refusals on the criterion, counted apart because they are different facts about the source: bands printed with no spin-parity column at all (energies relative to an unknown bandhead, or a relative spin ladder), levels with a spin and no parity, and level rows with no spin-parity inside a band that has them, each of the last closing its own gamma arithmetic against a level below it"},
        "bands": {"cells": len(N.band_chart()), "status": "DERIVED", "note": "the bandhead states as a chart: the same channel, a sub-population of this index, measured and not seated, because seating the tower and its rungs would be two indexes for one subject"},
        "by_table": {k: {"levels": v[0], "cells": v[1], "channel": v[2]} for k, v in bt.items()},
        "by_table_note": "MR is magnetic rotation, the shears mechanism at ΔI = 1; AMR is antimagnetic rotation at ΔI = 2; the two mechanisms charted apart land in the same channel",
        "resolution": [{"axis": a, "distinct": d, "cells": n, "ratio": round(r, 4)} for a, d, n, r in N.resolution()],
        "refused": [],
        "in_progress": True,
    }
    capture = {
        "paper": C.PAPER, "arxiv": "2303.13849", "source_md5": C.SRC_MD5, "source_md5_now": C.md5(C.SRC),
        "census": {"stated": {k: {"bands": v[0], "nuclei": v[1]} for k, v in C.STATED.items()}, "measured": {k: {"bands": v[0], "nuclei": v[1]} for k, v in cen.items()},
                   "exact": all(cen[k] == C.STATED[k] for k in C.STATED), "status": "DERIVED",
                   "note": "the paper's own census, from its abstract and summary, reproduced exactly and independently for its two tables; the parse is measured against it, never fitted to it"},
        "selection_rule": {"MR": {"delta_2I_2": mr.get(2, 0), "steps": sum(mr.values())}, "AMR": {"delta_2I_4": amr.get(4, 0), "steps": sum(amr.values())}, "status": "DERIVED",
                           "note": "a count cannot catch a parser that reads the right number of wrong things, so the second check is the physics each table is defined by: AMR steps at ΔI = 2, MR steps at ΔI = 1"},
        "source_faults": [{"A": a, "el": e, "band": b, "text": w} for a, e, b, w in C.SOURCE_FAULTS],
        "parser_faults": [{"A": a, "el": e, "band": b, "text": w} for a, e, b, w in C.PARSER_FAULTS],
        "not_a_fault": [{"A": a, "el": e, "band": b, "text": w} for a, e, b, w in C.NOT_A_FAULT],
        "faults_note": "faults in the source are captured as printed and not repaired; a fault in the parser, found by audit, is recorded beside them because a capture that only records the source's faults is flattering itself",
        "status": "READ",
    }
    deformed = None
    if D is not None:
        req, blanks, page, hdr, avail = D.separators()
        absent, recovered, why = D.verdict()
        ent, bands, heads_n = D.census2()
        total = (ent, bands, heads_n) == (D.STATED["entries"], D.STATED["bands"], D.STATED["bandheads"])
        closure = None
        if hasattr(D, "docket36_chart"):
            cells36, k36, cell36, n36, nopar36 = D.docket36_chart()
            cand = D.candidate_pool() if hasattr(D, "candidate_pool") else None
            closure = {"dotted_lines": [{"line": k, "text": s.strip()} for k, s in D.dotted_number_lines()] if hasattr(D, "dotted_number_lines") else [],
                       "candidate_pool": {"candidates": cand[0], "chosen": cand[1], "rejected": cand[2]} if cand else None,
                       "prose_figures": D.prose_figures() if hasattr(D, "prose_figures") else None,
                       "chart": {"cells": cells36, "channel": k36, "cell": {"channel": cell36[0], "height": cell36[1], "width": cell36[2]}, "members": n36, "levels_no_parity": nopar36},
                       "note": "the missing entry was a band-number line printed with a trailing full stop, which the sequence rule refused; it is admitted narrowly, a bare integer with a full stop and nothing else on the line, of which exactly one exists in the table, because admitting any dotted number would take the comment column's own numbering too; the capture is then total against three of the paper's own figures, and the third, the bandhead count, was exact before the entry was found, which is what made the search well-posed; the remaining falling spin sequence is one entry the paper prints as one, acquitted by the same four tests; on the same coordinates as the band index these levels give a chart no seated index holds, measured here as a capture, because a capture is not an index; the seating that followed is the index beside this one"}
        deformed = {
            "paper": D.PAPER, "arxiv": "2508.05447",
            "stated": dict(D.STATED), "spec": D.SPEC, "spec_is_stated": D.spec_is_stated(),
            "attempts": [{"method": m, "entries": n, "why": w} for m, n, w in D.ATTEMPTS],
            "separators": {"required": req, "blank_lines": blanks, "at_page_breaks": page, "inside_headers": hdr, "available": avail},
            "delimiter_absent": absent, "recovered": recovered, "sections": len(D.sections()),
            "census": {"entries": ent, "bands": bands, "bandheads": heads_n}, "total": total,
            "discontinuities": [{"entry": i, "band_number": no, "drop": [list(d) for d in dr]} for i, no, _sp, dr in D.discontinuities()],
            "verdict": "CAPTURED IN FULL, NOT SEATED" if total else "CAPTURED, NOT SEATED", "why": why, "verdict_status": "READ",
            "closure": closure,
            "note": "the deformed rotor's tower, the candidate the sub-population sweep actually named; the document's own delimiter, a blank row between entries, was collapsed by the text extraction, and an earlier refusal concluded from that that no parse could recover the entries; that conclusion is retracted, a sequence-with-reset rule on the band number recovering 233 of 234 in 24 blocks matching the 24 nuclide sections; two entries carry a falling spin sequence and splitting both would give 235, so the capture stays at 233 and nothing is seated",
        }
    return {"index": index, "capture": capture, "deformed": deformed,
            "status_note": "a candidate the sub-population sweep first declared unreachable, reached by navigating by join rather than by meet: the shears-rotation paper captured in full with its own census reproduced, and its levels seated as an index; the deformed-rotor paper captured and not seated"}


SITE_INDEX_IDS = {"fundamental.index": "fundamental", "mesons.index": "mesons", "baryons.index": "baryons", "spin4.index": "spin4",
                  "nucbands.index": "nucbands", "fqh.index": "fqh", "readrezayi.index": "readrezayi", "bosonqp.index": "bosonqp",
                  "deformedbands.index": "deformedbands", "gravity.index": "gravity",
                  "phonondex.index": "phonons", "kpointdex.index": "kpoints", "corepdex.index": "coreps"}


def _predictions(PR, GH, DM, mods):
    """DOCKETS 38 and 39 as the site carries them: E per seated index, the
    cells each index's own join-closure demands and no member occupies, with
    every demanded cell of the site's own indexes adjudicated into FORBIDDEN,
    UNPLACED or OPEN by the instrument's bounds and source gaps, so the
    explorer can draw them as ghosts beside the members; E carried as the
    upper bound the instrument says it is."""
    import registry as R
    zero_ok, pos_ok, n_zero, n_pos = PR.partition()
    ep = GH.element_precedent()
    laws = [
        {"law": "L1 projection", "text": "the join-closure never invents a coordinate value, so no single-coordinate bound can forbid a demanded cell; measured, none of the demanded baryon cells carries an even 2J"},
        {"law": "L2 max-stability", "text": "a bound whose admissible set is closed under componentwise max forbids nothing"},
        {"law": "L3 monotone vacuity", "text": "a bound of the form x_i ≤ f(x_j) with f non-decreasing is max-closed, so it forbids nothing; every atomic and nuclear bound in the tree has that shape, holds on every member, and forbids nothing, not because nothing was found but because nothing can be"},
        {"law": "L4 what can forbid", "text": "only a bound that is antitone in some coordinate, carries a congruence, or is a non-monotone function of several coordinates; the non-monotone bounds derived here are %s, and only those forbid anything, exactly as the law requires" % ", ".join(sorted(nm.split(".")[0] for nm, v in GH.BOUNDS.items() if not v[2]))},
        {"law": "L5 coordinate expressibility", "text": "a bound on a variable the index does not carry forbids a cell only if no value of that variable satisfies it; the quark model forbids no cell of the meson index, because every (J, P) is realised by some (L, S), and the exotic combinations need C, a coordinate the meson index refused for totality"},
        {"law": "L6 relativity to the operator", "text": "E is a deficit against an operator: the element layout's 36 ghosts are an order deficit while these are join deficits, and on the same 90 cells the join deficit is zero"},
        {"law": "L7 forbidding power is the chart's", "text": "the same bound forbids 25 cells on (period, group) and none on (n, l, k); a chart that can forbid is not thereby a better chart"},
    ]
    bounds = []
    for nm, (label, law, mono, _fn) in GH.BOUNDS.items():
        e, f, u, o, und = GH.TABLE.get(nm, (None, None, None, None, None))
        bounds.append({"index": nm.split(".")[0], "bound": label, "from": law, "monotone": mono, "E": e, "forbidden": f})
    table = [{"index": nm.split(".")[0], "E": v[0], "forbidden": v[1], "unplaced": v[2], "open": v[3], "undecided": v[4],
              "bound": ("none, and the absence is a theorem" if nm in GH.NO_BOUND_BY_THEOREM else ("none derived" if nm in GH.NO_BOUND_DERIVED else GH.BOUNDS[nm][0]) if nm in GH.BOUNDS or nm in GH.NO_BOUND_BY_THEOREM or nm in GH.NO_BOUND_DERIVED else "undecided" if nm in GH.UNDECIDED else "—")}
             for nm, v in sorted(GH.TABLE.items(), key=lambda kv: -kv[1][0])]
    tot = GH.totals()
    gb = GH.gmn_from_quarks("baryon"); gm = GH.gmn_from_quarks("meson")
    before, after = GH.bs2_consequence()
    qq_ok, qq_missing = GH.qqbar_theorem()
    # every demanded cell of the site's own indexes, adjudicated cell by cell with the instrument's
    # own rule, so the explorer can draw them; a source row that pins an UNPLACED cell is named
    by_index = {}
    for nm, sid in SITE_INDEX_IDS.items():
        try:
            X = frozenset(R.index_of(nm))
        except Exception:  # noqa: BLE001 -- an index the registry does not seat in this tree
            continue
        d = sorted(DM.demand(X))
        fn = GH.BOUNDS[nm][3] if nm in GH.BOUNDS else None
        gap = GH.GAPS[nm]() if nm in GH.GAPS else []
        names = _gap_names(nm, mods)
        cells = []
        for c in d:
            if fn and not fn(c):
                b, pins = "FORBIDDEN", []
            else:
                pins = [names.get(tuple(g), None) for g in gap if GH._pins(g, c)]
                b = "UNPLACED" if pins else "OPEN"
            if nm in GH.UNDECIDED and b != "FORBIDDEN":
                b = "UNDECIDED"
            cells.append({"cell": list(c), "bin": b, "pinned_by": sorted({p for p in pins if p})})
        cnt = collections.Counter(x["bin"] for x in cells)
        by_index[sid] = {"E": len(d), "forbidden": cnt.get("FORBIDDEN", 0), "unplaced": cnt.get("UNPLACED", 0), "open": cnt.get("OPEN", 0), "undecided": cnt.get("UNDECIDED", 0),
                         "bound": GH.BOUNDS[nm][0] if nm in GH.BOUNDS else None, "bound_from": GH.BOUNDS[nm][1] if nm in GH.BOUNDS else None,
                         "bound_status": ("theorem: none forbids" if nm in GH.NO_BOUND_BY_THEOREM else "none derived" if nm in GH.NO_BOUND_DERIVED else "derived" if nm in GH.BOUNDS else "none"),
                         "recorded": list(GH.TABLE[nm]) if nm in GH.TABLE else None, "cells": cells, "status": "DERIVED"}
    return {
        "title": "What the indexes predict",
        "status_note": "E is the number of cells an index's own join-closure demands and no member occupies; it is reported as an upper bound on predictions, because a demanded cell is not a prediction until it is adjudicated, and the adjudication is done here with the instrument's own bounds and source gaps",
        "E_by_index": [{"index": nm.split(".")[0], "E": e} for nm, e in sorted(PR.E_BY_INDEX.items(), key=lambda kv: (-kv[1], kv[0]))],
        "too_large": [nm.split(".")[0] for nm in PR.TOO_LARGE],
        "partition": {"zero_close_information": zero_ok, "positive_do_not": pos_ok, "complete": n_zero, "predicting": n_pos, "status": "DERIVED",
                      "note": "every index with E = 0 closes under information and every index with E > 0 does not; near definitional, since E is the join deficit and the information closer is the join closer; the result is the numbers"},
        "total_E": PR.total(),
        "bins": [{"bin": b, "meaning": m} for b, m in PR.BINS],
        "worked_case": {"index": PR.UNPLACED_CASE[0].split(".")[0], "cell": list(PR.UNPLACED_CASE[1]), "text": PR.UNPLACED_CASE[2], "status": "READ"},
        "element_precedent": {"cells": ep[0], "E_join": ep[1], "E_order": ep[2], "order_ghosts_forbidden_by_l_le_n_minus_1": ep[3], "join_ghosts_forbidden": ep[4], "status": "DERIVED",
                              "note": "the element layout's thirty-six ghosts are an order deficit, adjudicated 25 forbidden and 11 deferred; the particle and nuclear E are join deficits, and on the same ninety cells the join deficit is zero, so the precedent transfers the bins and not the numbers"},
        "laws": laws,
        "bounds": bounds,
        "adjudication": {"rows": table, "totals": {"E": tot[0], "forbidden": tot[1], "unplaced": tot[2], "open": tot[3], "undecided": tot[4]}, "status": "DERIVED",
                         "rule": "a demanded cell is UNPLACED when the index's own source holds a row the instrument declined to chart which supplies all but one coordinate and agrees with the cell on every one it supplies; a row missing two coordinates pins nothing",
                         "undecided": {"index": "terms", "why": GH.UNDECIDED["terms.index"]},
                         "refuses": ["to call the OPEN total a count of undiscovered objects: for the indexes with a derived bound it is final against every monotone bound, by theorem; for those with none derived it is open against nothing at all", "to repair the capture fault below", "to read forbidding power as evidence of a better chart"]},
        "gmn": {"identity": "Q = I3 + Y/2 with Y = B + S + C + B' + T, re-derived from the capture's own quark strings",
                "baryons": {"rows": gb[0], "parsed": gb[1], "charge_ok": gb[2], "isospin_ok": gb[3], "identity_ok": gb[4], "faults": [{"name": n, "quarks": q, "I2": i, "T2": tt} for n, q, i, tt in gb[5]]},
                "mesons": {"rows": gm[0], "parsed": gm[1], "charge_ok": gm[2], "isospin_ok": gm[3], "identity_ok": gm[4], "faults": [{"name": n, "quarks": q, "I2": i, "T2": tt} for n, q, i, tt in gm[5]]},
                "fault_note": "the meson isospin leg fails on one state and its antiparticle, whose quark content carries no u or d and so no weight for I = 1/2 while the same content on two other rows carries I = 0 in the same file: a fault in the capture, recorded and not repaired",
                "fault_consequence": {"as_captured": {"cells": before[0], "E": before[1], "cell": list(before[2])}, "with_I_zero": {"cells": after[0], "E": after[1], "cell": list(after[2])}, "note": "measured rather than asserted: the meson index is the same before and after, because both cells are occupied by other members"},
                "quark_model_theorem": {"holds": qq_ok, "missing": [list(m) for m in qq_missing], "text": "every (J, P) with J a non-negative integer is realised by some quark–antiquark (L, S), so the quark model forbids no cell of the meson index; the exotic combinations are exotic in J^PC, and C is not a coordinate here"},
                "status": "DERIVED"},
        "by_index": by_index,
        "in_progress": True,
    }


def _gap_names(nm, mods):
    """{partial source tuple: a name} for the rows an index declined to chart, where the
    instrument's own rows carry one, so an UNPLACED cell can say what pins it."""
    out = {}
    try:
        if nm == "mesons.index":
            for r in mods["mesons"].all_rows():
                if r[3] is None:
                    out[(r[2], None, r[4], r[5])] = r[0]
        elif nm == "baryons.index":
            for r in mods["baryons"].all_rows():
                if r[3] is None:
                    out[(r[2], None) + tuple(r[4:])] = r[0]
        elif nm == "nucbands.index":
            for r in mods["nucbands"].levels():
                if r["2I"] and not r["par"]:
                    out.setdefault((int(r["2I"]), None), "%s%s %s band %s · %s keV" % (r["A"], r["el"], r["table"], r["band"], r["E_keV"]))
        elif nm == "deformedbands.index":
            sym = {z: s for s, z in populate.SYMBOL_TO_Z.items()}
            for i2, A, Z, N, ei in mods["deformedbands"].no_parity():
                out.setdefault((i2, None), "%s%s entry %d" % (A, sym.get(Z, "?"), ei + 1))
    except Exception:  # noqa: BLE001 -- a name is a courtesy, never a requirement
        pass
    return out


def _bonds(B):
    """DOCKET 37 as the site carries it: can a bond be indexed? Three
    readings, three refusals on three different grounds, the decidable
    parts re-derived by the instrument."""
    occ, empty = B.channels_exhausted()
    return {
        "title": "Can a bond be indexed?",
        "question": "an index or indexes of chemical, atomic and particle bonds",
        "status_note": "the question was worth measuring rather than waving off: the indexes chart atomic orbitals, nuclear orbitals, atomic terms, nuclei, particles and quasiparticles and nothing between the atom and the nucleus; the answer is no three times, and the three noes are not the same no",
        "refusals": [{"reading": n, "ground": g, "why": w, "status": "DERIVED"} for n, g, w in B.REFUSALS],
        "molecular": {
            "measured": dict(B.MEASURED), "measured_note": "measured with an electronic-structure package over fifteen diatomics in a scoping pass and recorded, not re-derived, since the instrument is stdlib-only; the figures the refusal turns on are re-derived below",
            "bond_vs_mo": [{"molecule": m, "bond_order": b, "occupied_mos": o, "equal": eq} for m, b, o, eq in B.bond_vs_mo()],
            "no_inversion": list(B.NO_INVERSION),
            "basis": {"molecule": "N2", "counts": [{"basis": b, "mos": c} for b, c in B.N2_MO_BY_BASIS], "distinct": B.basis_spread()[0], "min": B.basis_spread()[1], "max": B.basis_spread()[2]},
            "sigma_v_eigenvalues": B.sigma_v_on_sigma(), "pi2_microstates": sum(B.pi_squared().values()), "sigma_terms_from_pi2": {"triplet": B.sigma_terms_from_pi2()[0], "singlet": B.sigma_terms_from_pi2()[1]},
            "status": "DERIVED",
        },
        "particle": {"partial_waves_J3": B.partial_waves(3), "growth": [{"J_max": j, "channels": len(B.partial_waves(j))} for j in (1, 2, 3, 4)], "status": "DERIVED",
                     "note": "the nucleon-nucleon partial waves are derived from the triangle rule and the Pauli condition alone and are the channels the phase-shift literature prints; they fail twice, labelling the pair's state rather than the binding, and every finite count of them is a potential model's operator basis"},
        "channels": {"occupied": occ, "empty": empty, "status": "DERIVED",
                     "finding": "every one of the eight closure channels is now carried by some index, so the overlap rule's first ground, a channel no index reaches, can never be satisfied again; every future candidate must bring a genuinely new member set, as the nuclear band index did"},
        "in_progress": True,
    }


def _closers_of(X, HL):
    """The languages that close X, by the law instrument's own closures."""
    X = frozenset(X)
    cl, _b = HL.closures(X)
    return sorted(L for L in HL.LANGS if len(cl[L]) == len(X))


def _deformed_index(DB, D, HL):
    """DOCKET 36b as the site carries it: the deformed two-quasiparticle band
    levels seated as an index on (2I, parity), every level read from the
    closed capture at build, the levels with a spin and no parity refused
    apart, the three refused coordinates each against its number, and the
    seating's ground -- a cell no other index holds, and no member shared
    with any seated index -- measured rather than asserted."""
    K, h, w = DB.cell()
    sym = {z: s for s, z in populate.SYMBOL_TO_Z.items()}
    rows, gaps = [], []
    for ei, e in enumerate(D.entries()):
        for li, (en, sp) in enumerate(e["levels"]):
            i2, p = D.two_i(sp), D._parity(sp)
            if i2 is None:
                continue
            el = sym.get(e["Z"], "Z%s" % e["Z"])
            rec = {"name": "%s%s band %d · %s keV" % (e["A"], el, e["no"], en),
                   "key": "%s%s-%d-%d" % (e["A"], el, e["no"], li),
                   "coords": [i2, p if p is not None else None],
                   "extra": {"A": e["A"], "Z": e["Z"], "N": e["N"], "el": el, "band": e["no"], "E_keV": en,
                             "spin_parity": sp, "entry": ei + 1}}
            (gaps if p is None else rows).append(rec)
    assert len(rows) == len(DB.levels()) and len(gaps) == len(DB.no_parity()), "the site's walk of the capture disagrees with the instrument's"
    d, n, ratio = DB.band_number_is_a_label()
    zn_cells, zn_k, zn_cell = DB.with_ZN()
    (a0, a1), (b0, b1), shared_A = DB.a_ranges()
    above, amax = DB.above_title_range()
    mine, theirs, common = DB.disjoint_from_nucbands()
    c_cell, held = DB.cell_is_unoccupied()
    arity, free, k_honest, free_text = DB.free_channel()
    X = DB.index()
    return {
        "id": "deformedbands", "title": "The deformed two-quasiparticle band levels",
        "member": "a nuclear excited state in a two-quasiparticle rotational band of a deformed odd-odd nucleus, Z 67 to 71, carrying spin I and parity as a particle carries J and P; the level's own numbers, not its band's and not its nuclide's",
        "coordinates": [{"name": "2I", "meaning": "spin, doubled so a half-integer spin stays an integer", "status": "READ"},
                        {"name": "P", "meaning": "parity, +1 or −1", "status": "READ"}],
        "members": len(rows), "charted": len(rows), "levels_captured": len(rows) + len(gaps), "unplaced": [], "unplaced_why": "",
        "rows": rows,
        "cells": len(X), "cell": {"channel": K, "height": h, "width": w}, "closers": _closers_of(X, HL),
        "free_channel": {"arity": arity, "free": free, "status": "DERIVED",
                         "note": "at arity 2 the statistics closer is vacuous, so the K2 is the free one and this index really closes in nothing; said rather than banked"},
        "refusals": {"levels_no_parity": len(gaps), "status": "READ",
                     "note": "levels printed with a spin and no parity are refused apart, not dropped: counted where anyone can see them, and each is named on the index's ghost plates where it pins a demanded cell"},
        "refused": [
            {"coordinate": "band number", "verdict": "REFUSED", "why": "a row label: every entry carries its own number, so the coordinate separates everything and groups nothing",
             "measurement": {"distinct": d, "entries": n, "ratio": ratio}, "status": "DERIVED"},
            {"coordinate": "energy", "verdict": "REFUSED", "why": "a magnitude, and the bandhead energies are printed relative to an offset the table does not state",
             "measurement": {"bandheads_relative_to_unknown_offset": D.STATED["bandheads"]}, "status": "READ"},
            {"coordinate": "Z and N", "verdict": "REFUSED", "why": "the host nuclide's numbers, not the level's: two levels of one nucleus cannot differ in them, so a chart carrying them measures the container; charted anyway so the refusal is made against a number, and still refused",
             "measurement": {"cells": zn_cells, "channel": zn_k, "cell": {"channel": zn_cell[0], "height": zn_cell[1], "width": zn_cell[2]}}, "status": "DERIVED"},
        ],
        "seating": {"cell_held_by": held, "status": "DERIVED",
                    "ground": "the cell is held by no other index; the other grounds of the overlap rule test a coarsening, the same members on fewer coordinates, and this member set shares no member with any seated index, so they have no subject here: sharing the coordinate names with the band index is not sharing information",
                    "nuclides": {"here": mine, "in_the_band_index": theirs, "shared": common},
                    "A_ranges": {"here": [a0, a1], "band_index": [b0, b1], "shared_A_values": shared_A,
                                 "note": "the ranges overlap, the band index containing this one entirely; the zero nuclide overlap is a fact about which nuclides each paper tabulates, not about where they sit, and an earlier ground that said the ranges were disjoint was false and is replaced by this weaker, true one"},
                    "above_title": {"levels": above, "max_A": amax, "note": "the source's title claims A up to 168 and its table runs higher; the capture describes what the table holds and the discrepancy is recorded, not smoothed"},
                    "nuclide_audit": "an audit found entries booked to the wrong nuclide by a running scan of the extracted text; the capture now takes each entry's nuclide from the correspondence of its block to its section, which its fixtures pin, and because Z and N were never coordinates the defect could not have reached the chart"},
        "in_progress": True,
    }


_ROMAN_OF = {1: "I", 2: "II", 3: "III", 4: "IV", 5: "V", 6: "VI", 7: "VII", 8: "VIII", 9: "IX", 10: "X", 11: "XI", 12: "XII",
             13: "XIII", 14: "XIV", 15: "XV", 16: "XVI", 17: "XVII", 18: "XVIII"}

GRAVITY_CONSTANTS = [
    {"symbol": "u", "key": "U_KG", "unit": "kg", "meaning": "the atomic mass unit", "status": "EMPIRICAL", "source": "CODATA 2018"},
    {"symbol": "c", "key": "C_SI", "unit": "m/s", "meaning": "the speed of light", "status": "EXACT", "source": "SI, by definition"},
    {"symbol": "G", "key": "G_SI", "unit": "m³ kg⁻¹ s⁻²", "meaning": "the gravitational constant", "status": "EMPIRICAL", "source": "CODATA 2018"},
    {"symbol": "ħ", "key": "HBAR", "unit": "J s", "meaning": "the reduced Planck constant", "status": "EXACT", "source": "SI, by definition"},
    {"symbol": "e", "key": "E_CHG", "unit": "C", "meaning": "the elementary charge", "status": "EXACT", "source": "SI, by definition"},
    {"symbol": "mₑ", "key": "M_E", "unit": "kg", "meaning": "the electron mass", "status": "EMPIRICAL", "source": "CODATA 2018"},
    {"symbol": "ε₀", "key": "EPS0", "unit": "F/m", "meaning": "the vacuum permittivity", "status": "EMPIRICAL", "source": "CODATA 2018"},
    {"symbol": "h", "key": "H_PLANCK", "unit": "J s", "meaning": "the Planck constant", "status": "EXACT", "source": "SI, by definition"},
    {"symbol": "keV", "key": "KEV_J", "unit": "J", "meaning": "one kilo-electronvolt", "status": "EXACT", "source": "SI, by definition"},
]


def _gravity_selftest_record(G):
    """The instrument's own selftest, run at build and recorded as it comes:
    which fixtures pass and which pin a figure this tree measures differently."""
    import contextlib
    import io
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        try:
            ok = G.selftest()
        except SystemExit as e:  # noqa: BLE001 -- some selftests exit
            ok = e.code in (0, None)
    failing = []
    for ln in buf.getvalue().split("\n"):
        m = re.match(r"\s*\[XX\]\s+(.*?)\s{2,}(.*?)\s+!=\s+(.*)$", ln)
        if m:
            failing.append({"fixture": m.group(1).strip(), "measured": m.group(2).strip(), "pinned": m.group(3).strip()})
    return {"passed": bool(ok), "failing": failing, "status": "READ",
            "note": ("every fixture of the instrument passes on this tree" if ok else
                     "the instrument's selftest pins figures from before its reader was widened to the level tables written with capitalised column names; this tree measures the widened figures, and the disagreement is recorded here rather than repaired on either side")}


def _gravity(G, OR, GH, MI, HL, NS=None):
    """The gravity index as the site carries it: a nuclide in a charge state
    read in a spacetime dimension, every number from the mass table and the
    level captures the instrument names, the two angular-momentum facts, the
    horizon-bound table of exact solutions, the chart and its two findings,
    the coarsening the overlap rule seated at K1 and how its channel depends
    on the dimensions admitted, the image bound that empties most of its
    demand, and what the instrument refuses."""
    import overlap
    ms = G.members()
    X = G.index()
    K, h, w = G.cell()
    cl, _b = HL.closures(X)
    admits = {L: len(cl[L]) for L in HL.LANGS}
    sp_dec, ch_dec = G._ranks()
    rows4, bbyD = {}, {}
    for m, c in G.rows():
        key = m[:7]
        bbyD.setdefault(key, {})[c[0]] = c[1]
        if c[0] == 4:
            rows4[key] = c
    sym = {z: s for s, z in populate.SYMBOL_TO_Z.items()}
    members = []
    forced = vanish = 0
    alphabet = collections.Counter()
    for Z, N, A, q, Ne, tj, L, lv, qual, M, chi, qt in ms:
        key = (Z, N, A, q, Ne, tj, L)
        c = rows4[key]
        el = sym.get(Z, "Z%d" % Z)
        f = G.forced(A, Ne)
        v = G.vanishes(Z, N, tj)
        forced += f
        vanish += 1 if v else 0
        alphabet[(L, tj)] += 1
        members.append({"name": "%d%s %s" % (A, el, _ROMAN_OF[q + 1]), "key": "%d%s-%d" % (A, el, q), "coords": list(c),
                        "extra": {"Z": Z, "N": N, "A": A, "q": q, "Ne": Ne, "2Je": tj, "L": L, "level_cm1": lv, "quality": qual,
                                  "M_u": round(M / G.U_KG, 6), "chi": float("%.4g" % chi), "Qtilde": float("%.4g" % qt),
                                  "F": f, "F_zero": bool(v), "B_by_D": [bbyD[key][D] for D in G.DIMS], "el": el}})
    species = []
    s2z = G.symbol_to_Z()
    for (s, num), (lv, tj, cfg, term, f) in sorted(G.captures().items()):
        with open(f if os.path.isabs(f) else os.path.join(G.ASD, f), "rb") as fh:
            blob = fh.read()
        species.append({"symbol": s, "stage": num, "q": G.ROMAN[num] - 1, "Z": s2z[s], "level_cm1": lv, "2J": tj, "config": cfg, "term": term,
                        "L": 0 if lv == 0.0 else 1, "capture": {"label": "%s %s level table" % (s, num), "bytes": len(blob), "md5": hashlib.md5(blob).hexdigest()}})
    exc_worst, exc_who = G.excitation_bound()
    bind_worst, bind_who = G.binding_bound()
    c12_u, c12_dm = G.carbon12()
    per_D = G.per_dimension_cells()
    by_D = G.by_dimension()
    enc_a, enc_b, enc_same = G.encoding_sensitivity()
    relieved = G.relieved()
    schw = G.schwarzschild_members()
    gb = OR.gravity_bound()
    by_admitted = []
    for dmax in G.DIMS:
        XD = frozenset(c[1:4] for _m, c in G.rows() if c[0] <= dmax)
        by_admitted.append({"D_max": dmax, "cells": len(XD), "channel": MI.K(XD)})
    per_single = []
    for D in G.DIMS:
        XD = frozenset(c[1:4] for _m, c in G.rows() if c[0] == D)
        per_single.append({"D": D, "cells": len(XD), "channel": MI.K(XD)})
    label, law, mono, _fn = GH.BOUNDS["gravity.index"]
    sat = GH.gravity_image_saturates()
    old_forbade, reaches = GH.gravity_superseded()
    wit = GH.gravity_superseded_witness()
    gap_named, gap_charted = GH.gravity_source_gap()
    ratio_lo, ratio_hi = GH.gravity_ratio_range()
    e_g, f_g, u_g, o_g, und_g = GH.TABLE["gravity.index"]
    nuc = G.nuclides()
    return {
        "id": "gravity", "title": "The gravity index: the elements' exterior field, read across dimensions",
        "member": "a nuclide in a charge state, read at the lowest level its level table banks with a readable J, in a spacetime dimension: (Z, N, A, q, Ne, 2Je, L, D), every slot a quantum number, a count of them, or the status of the level the rest were read at",
        "coordinates": [{"name": "D", "meaning": "the spacetime dimension the field is read in, 4 to 11; the index's independent variable, not a measurement", "status": "PINNED"},
                        {"name": "B", "meaning": "horizon-bound class in this D: 0 no bound, 1 a bound, 2 undetermined, from an exact solution only", "status": "DERIVED"},
                        {"name": "F", "meaning": "forced angular momentum: 1 where (A + Ne) is odd, so the total angular momentum cannot vanish; exact arithmetic on two banked integers", "status": "DERIVED"},
                        {"name": "X", "meaning": "spin-decade rank: 0 where the electronic angular momentum is zero, else the rank of floor(log10 χ) in the observed alphabet", "status": "DERIVED"},
                        {"name": "Y", "meaning": "charge-decade rank: 0 for a neutral atom, else the rank of floor(log10 Q̃) in the observed alphabet", "status": "DERIVED"},
                        {"name": "L", "meaning": "level status: 0 the table's ground level, 1 an excited level, the lowest the capture banks", "status": "READ"},
                        {"name": "E", "meaning": "mass evidence: 0 measured, 1 estimated, from the mass table's own quality column", "status": "READ"}],
        "drawn_at_D": 4,
        "drawn_note": "the explorer draws every member once, at D = 4, on its spin decade, charge decade and forced-momentum coordinates; the bound class at every dimension is on the member's plate, and the chart's own finding is that the dimension is invisible to (K, height, width) and visible only in the cell count",
        "members": len(members), "charted": len(members), "rows_charted": len(members) * len(G.DIMS), "dimensions": list(G.DIMS),
        "rows": members,
        "cells": len(X), "box": overlap.box_of(X), "cell": {"channel": K, "height": h, "width": w}, "closers": _closers_of(X, HL),
        "admits": {L: {"cells": n, "E": n - len(X)} for L, n in admits.items()},
        "species": {"count": len(species), "ground": sum(1 for s in species if s["L"] == 0), "excited": sum(1 for s in species if s["L"] == 1), "rows": species,
                    "status": "READ", "note": "every species a level capture names, read at the lowest level it banks with a readable J; a species read at an excited level is a member with L = 1, not an exclusion, because an excited level is a real state of a real ion with a real exterior field, and its excitation energy goes into the mass exactly"},
        "data": {"nuclides": len(nuc), "carbon_12": {"mass_u": c12_u, "mass_excess_keV": c12_dm, "exact": c12_u == 12.0,
                                                     "note": "carbon 12 has mass excess zero by the definition of the scale, so the reconstruction of every mass must return exactly 12 u for it; a fixture, not a remark"},
                 "mass_formula": "M = A·u + (mass excess)/c² − q·mₑ + (level)·h·100/c",
                 "excitation_bound": {"worst_ratio": exc_worst, "member": {"Z": exc_who[0], "A": exc_who[1]}, "status": "DERIVED", "note": "the excitation energy is banked and included exactly; this measures how much it could ever matter"},
                 "binding_bound": {"worst_ratio": bind_worst, "member": {"Z": bind_who[0], "A": bind_who[1]}, "status": "DERIVED",
                                   "note": "electron binding is not banked and is neglected; the crude hydrogenic ceiling Z³ × 13.6 eV against M c² sits three orders below the decade resolution of X and Y, so the neglect cannot move a cell"},
                 "status": "READ"},
        "angular_momentum": {"forced": forced, "vanishes": vanish, "undetermined": len(members) - forced - vanish, "status": "DERIVED",
                             "forced_note": "the electronic J is half-odd exactly when Ne is odd and the nuclear I half-odd exactly when A is odd, so F = J + I is half-odd, and cannot vanish, exactly when A + Ne is odd; no nuclear datum is used",
                             "vanishes_note": "every even-Z, even-N nucleus has ground-state spin zero: an exceptionless empirical rule, not a theorem, and every member whose F = 0 rests on it",
                             "pairing_rule_status": G.PAIRING_RULE_STATUS,
                             "schwarzschild": {"count": len(schw), "first": ["%d%s" % (A, sym.get(Z, "?")) for Z, N, A in schw[:12]], "note": "neutral nuclides with F = 0 established: an exterior field that is exactly Schwarzschild"},
                             "alphabet_by_L": [{"L": L, "2Je": tj, "members": n} for (L, tj), n in sorted(alphabet.items())],
                             "only_excited": sorted({tj for (L, tj) in alphabet if L == 1} - {tj for (L, tj) in alphabet if L == 0}),
                             "only_ground": sorted({tj for (L, tj) in alphabet if L == 0} - {tj for (L, tj) in alphabet if L == 1})},
        "dimension": {"branches": [{"case": t, "B": b} for t, b in G.BRANCHES], "status": "PINNED",
                      "myers_perry": "a singly-rotating black hole in D dimensions has a horizon where r^(D−3) + a² r^(D−5) = μ: at D = 4 the left side has a minimum 2a, so a root needs μ ≥ 2a (the Kerr bound); at D = 5 it is r² + a², so a root needs μ ≥ a²; from D = 6 it vanishes at r = 0 and rises without limit, so a root exists for every μ > 0 and every a: no bound",
                      "charge": "the static charged solution's roots are those of x² − μx + Q² with x = r^(D−3), which exist exactly when μ² ≥ 4Q²: a bound in every dimension; rotation is relieved by dimension and charge is not",
                      "coupling_free": "the value of the D-dimensional gravitational constant is fixed by nothing measured here, and the statements above never use it: a root exists, not where",
                      "per_D": [{"D": D, "cells": v[0], "cell": {"channel": v[1][0], "height": v[1][1], "width": v[1][2]}, "classes_present": by_D[D][1]} for D, v in sorted(per_D.items())],
                      "relieved": {"count": len(relieved), "note": "members bound at D ≤ 5 and unbound at D ≥ 6: the ultraspinning statement, counted over the index's own members; every one is neutral with a forced angular momentum"},
                      "finding_A": "the dimension is invisible to the admissible chart and visible in the cell count: the same (K, height, width) at every dimension, and more cells from five upward, which are the undetermined rows, because in four dimensions Kerr–Newman covers every (M, Q, J) and above it the charged rotating solution is unknown in closed form; what the dimension adds is an ignorance class, not a geometry class",
                      "finding_B": "the relief at six is in the members and not in the cell: hundreds of members lose their bound at D = 6 and the cell does not move; a chart reporting (K, height, width) would report the ultraspinning transition as nothing at all, a limit of the chart stated so nobody reads the invariance as a finding about gravity"},
        "chart": {"decades": {"spin": sp_dec, "charge": ch_dec, "note": "χ = J ħ c / (G M²) and Q̃ = q e / (M √(4π ε₀ G)); a horizon exists exactly when χ² + Q̃² ≤ 1, and every charged or spinning member exceeds that by fifteen to thirty-six orders of magnitude, which is the ordinary statement that an atom is not a black hole; the decade is what varies across the elements and is what is charted"},
                  "encoding": {"rank_cell": list(enc_a), "raw_decade_cell": list(enc_b), "agree": enc_same, "status": "DERIVED",
                               "note": "the rank encoding is a choice, so the raw-decade encoding is charted beside it; both give the same cell, so the choice costs nothing, measured rather than assumed away"},
                  "constant_coords": G.constant_coords(), "dependent_coords": [d[0] for d in G.dependent_coords()], "label_coords": [l[0] for l in G.labels()],
                  "status": "DERIVED"},
        "coarsening": {"coordinates": ["B", "F", "X"], "cells": len(gb), "channel": MI.K(gb), "status": "DERIVED",
                       "note": "the bound structure with D dropped, seated by the overlap rule as the tree's only K1; not dimension-blind, since B is a function of D, q, F and whether J vanishes, and its profile differs at D = 4, at D = 5 and from D = 6",
                       "by_dimensions_admitted": by_admitted, "per_single_dimension": per_single,
                       "dependence_note": "the channel depends on the spacetime dimensions admitted: restricted to five and below the coarsening is K7 and K1 empties; the bound class is not speculative physics but whether the horizon equation has a root, exact in every D"},
        "demand": {"E": e_g, "forbidden": f_g, "unplaced": u_g, "open": o_g, "undecided": und_g,
                   "bound": label, "bound_from": law, "monotone": mono, "status": "DERIVED",
                   "image": {"saturation": [{"cutoff_2Je": k, "image_cells": n} for k, n in sat],
                             "note": "B, F, X and Y are all functions of a nuclide, an ionisation stage and an electronic angular momentum, so the coordinate map has an image, and a demanded cell outside it cannot be occupied by construction, not because physics forbids it but because no parameter point maps there; the one free parameter, the cutoff on 2Je, is removed by saturation, the image being identical at 16, 32 and 64",
                             "superseded": {"old_pair_forbade": old_forbade, "of_those_the_image_reaches": reaches,
                                            "witness": {"symbol": wit[0], "A": wit[1], "q": wit[2], "2Je": wit[3]},
                                            "note": "the first pass derived a horizon bound and a decade bound whose range for J was taken from the observed members; the second was too strong, forbidding cells the parameter space reaches, and both are replaced by the image, which has no hypotheses to attack"},
                             "gapless": {"species_named": gap_named, "species_charted": gap_charted, "note": "every species any level table names is charted, so the index is gapless and its unplaced count is zero; an earlier count of thirty-one declined species counted duplicate captures and is withdrawn"},
                             "ratio_range": [ratio_lo, ratio_hi]}},
        "refuses": [
            "to call 2Je the member's spin: it is the electronic part, and the nuclear part is not banked, so χ is the electronic contribution and nothing more",
            "to put a number on a horizon above four dimensions: the D-dimensional constant is fixed by nothing measured here, and only existence statements are made, only where an exact solution supplies one",
            "to read the pairing rule as a theorem",
            "to call an excited level a ground state: L carries the distinction on every member and no summary collapses the two",
            "to chart more than one level per species: the level tables hold thousands, and charting them would multiply the same nuclides by their own spectra",
            "to extend the species by inference: a ground J for every element from Hund's rules would be a computation, not a capture",
            "to claim the index is complete",
        ],
        "selftest": _gravity_selftest_record(G),
        "nuclear_spin": _nuclear_spin(NS) if NS is not None else None,
        "constants": [dict(c, value=getattr(G, c["key"])) for c in GRAVITY_CONSTANTS],
        "in_progress": True,
    }


def _phonons(P, MI, HL, root):
    """The phonon index as the site carries it: the Γ-point phonon symmetry
    content of every distinct crystallographic site in all 230 space groups,
    every number computed by the instrument and none read from a table; the
    generating table from which any material's content follows by addition,
    checked against six known crystals; the guards, the bugs the arithmetic
    caught, and the coordinates refused as the host's."""
    per_sg = collections.Counter()
    rows = []
    for sg, system, pgo, so, mult, modes, nirr, dec in P.read():
        per_sg[sg] += 1
        rows.append({"name": "SG %d · site order %d · %s" % (sg, so, dec), "key": "%d-%d" % (sg, per_sg[sg]),
                     "coords": [so, nirr, P.max_dim(dec)],
                     "extra": {"sg": sg, "system": system, "pg_order": pgo, "site_order": so, "multiplicity": mult, "modes": modes, "n_irreps": nirr, "decomposition": dec}})
    X = P.index()
    K, h, w = MI.cell(X)
    n_mem, n_cells = P.cell_population()
    p1_members, p1_orders = P.wyckoff_coarsening()
    counts = sorted(per_sg.values())
    caps = []
    for rel in P.SOURCE[1]:
        fp = os.path.join(root, rel[len("research/warp-drive/"):]) if rel.startswith("research/warp-drive/") else os.path.join(REPO, rel)
        if os.path.isfile(fp):
            with open(fp, "rb") as fh:
                caps.append({"path": public_path(rel), "bytes": os.path.getsize(fp), "md5": hashlib.md5(fh.read()).hexdigest()})
    return {
        "id": "phonons", "title": "The phonon index: the symmetry content of every crystallographic site",
        "member": "a site-symmetry type of a space group, up to conjugacy: the Γ-point phonon symmetry content every atom on such a site contributes, from which any material's content follows by addition over its occupied sites; not a material, and not a Wyckoff letter, since sites contributing identically are one member",
        "coordinates": [{"name": "SITE", "meaning": "the order of the site-symmetry group the modes transform under: the local symmetry, not the crystal's", "status": "DERIVED"},
                        {"name": "NIRR", "meaning": "how many distinct symmetry species the site contributes", "status": "DERIVED"},
                        {"name": "DMAX", "meaning": "the largest irreducible-representation dimension present: the maximum degeneracy of a mode at that site", "status": "DERIVED"}],
        "members": len(rows), "charted": len(rows), "unplaced": [], "unplaced_why": "",
        "rows": rows,
        "cells": len(X), "cell": {"channel": K, "height": h, "width": w}, "closers": _closers_of(X, HL),
        "seated_cell": list(P.SEATED_CELL),
        "space_groups": len(per_sg), "per_space_group": {"min": counts[0], "median": counts[len(counts) // 2], "max": counts[-1]},
        "by_system": {k: len(v) for k, v in P.by_system().items()},
        "ranges": {k: {"min": a, "max": b, "distinct": c} for k, (a, b, c) in P.coordinate_ranges().items()},
        "distinct_decompositions": P.distinct_decompositions(),
        "guards": {"modes_are_three_times_multiplicity": P.integrality_holds(), "orbit_stabiliser": P.orbit_stabiliser_holds(),
                   "coarsening": {"space_group": "P-1", "members": p1_members, "site_orders": p1_orders,
                                  "note": "the tables list eight inversion centres of the triclinic centrosymmetric group as eight letters; all eight contribute identically, so they are one member here, and the coarsening is a finding: the phonon representation cannot see the difference"},
                   "status": "DERIVED", "note": "every multiplicity an exact integer and modes exactly three times the multiplicity, on every row; a wrong character table gives a fractional multiplicity, which cannot be rationalised away, and that is why every defect below was caught"},
        "archetypes": [{"structure": s, "space_group": sgs, "decomposition": d, "modes": m} for s, sgs, d, m in P.ARCHETYPES],
        "archetypes_note": "six known crystals, each built as the sum over its occupied site orbits and compared with the published decomposition, six for six; what makes the generating-table claim a measurement rather than an assertion",
        "defects": list(P.BUGS),
        "defects_note": "recorded because each passed casual inspection and was caught by an arithmetic check, not by reading",
        "refused": [
            {"coordinate": "multiplicity and point-group order", "verdict": "REFUSED", "why": "their product is fixed by orbit-stabiliser and they describe the host's cell rather than the modes; carried on every member as what the table prints, charted on no axis", "measurement": {"orbit_stabiliser_holds": P.orbit_stabiliser_holds()}, "status": "DERIVED"},
            {"coordinate": "k ≠ Γ", "verdict": "REFUSED, THEN DISCHARGED", "why": "away from the zone centre the little group's representations are projective for non-symmorphic groups, a different computation; refused here and done by the k-point index beside this one", "measurement": None, "status": "READ"},
        ],
        "source": {"text": P.SOURCE[0], "status": "DERIVED", "captures": caps, "note": "computed end to end; the derivation is banked beside the capture and re-runnable, needing numpy and spglib, neither vendored"},
        "seating_touched": [{"file": f, "what": w} for f, w in P.seating_touched() if not private_hits(f + " " + w)],
        "in_progress": True,
    }


def _kpoints(K, MI, HL, root):
    """The k-point index as the site carries it: the isolated high-symmetry
    k-stars of every space group that has any, with the small representations
    available at each computed through their projective factor system; the
    grid against the exact enumeration, the published table used only to
    check, the second implementation's agreement, and the refusals."""
    rows = []
    for sg, system, bravais, pgo, k, star, little, m, nontriv, nsr, dims, dmax, stick in K.read():
        rows.append({"name": "SG %d · k = (%s)" % (sg, k), "key": "%d@%s" % (sg, k),
                     "coords": [little, nsr, dmax],
                     "extra": {"sg": sg, "system": system, "bravais": bravais, "pg_order": pgo, "k": k, "star": star, "multiplier_order": m, "nontrivial_multiplier": bool(nontriv), "dims": dims, "sticking": bool(stick)}})
    X = K.index()
    Kc, h, w = MI.cell(X)
    none = K.spacegroups_with_none()
    polar = K.polar_classes(none)
    free, stuck = K.sticking_split()
    cc = K.cross_check()
    splits = K.additivity_splits()
    caps = []
    for rel in K.SOURCE[1]:
        fp = os.path.join(root, rel[len("research/warp-drive/"):]) if rel.startswith("research/warp-drive/") else os.path.join(REPO, rel)
        if os.path.isfile(fp):
            with open(fp, "rb") as fh:
                caps.append({"path": public_path(rel), "bytes": os.path.getsize(fp), "md5": hashlib.md5(fh.read()).hexdigest()})
    return {
        "id": "kpoints", "title": "The k-point index: the small representations at every isolated high-symmetry point",
        "member": "an isolated high-symmetry k-star of a space group, the reciprocal-space analogue of a site type: a crystal momentum whose stabiliser fixes no direction, carrying the small representations available there, computed through the little group's projective factor system",
        "coordinates": [{"name": "LITTLE", "meaning": "the order of the little group the modes at k transform under", "status": "DERIVED"},
                        {"name": "NSR", "meaning": "how many small representations, the symmetry species, exist at that k", "status": "DERIVED"},
                        {"name": "DMAX", "meaning": "the largest small-representation dimension at that k; the instrument withdrew the gloss that this is the maximum degeneracy, because time reversal doubles a level at 118 of its groups and no small-representation dimension can see it: the degeneracy is the time-reversal extension's", "status": "DERIVED"}],
        "members": len(rows), "charted": len(rows), "unplaced": [], "unplaced_why": "",
        "rows": rows,
        "cells": len(X), "cell": {"channel": Kc, "height": h, "width": w}, "closers": _closers_of(X, HL),
        "space_groups": {"with_a_member": 230 - len(none), "with_none": len(none), "none_are_the_polar_classes": sorted(none) == sorted(polar), "polar_classes": list(K.POLAR),
                         "note": "a space group in a polar crystal class has no isolated high-symmetry point, measured rather than asserted"},
        "by_bravais": {k: len(v) for k, v in K.by_bravais().items()},
        "projective": {"members": len(K.projective()), "share": round(len(K.projective()) / float(len(rows)), 4), "stuck": stuck, "free": free, "status": "DERIVED",
                       "note": "members whose factor system is non-trivial, so the small representations are ordinary irreps of a central extension selected by their central character rather than of the little co-group; the projective route is load-bearing, and the decisive row is diamond at X with every mode doubly degenerate, the non-symmorphic sticking"},
        "grid": {"rows": [{"bravais": b, "sg": sg, "symbol": sym, "pg_order": pgo, "types_12": t12, "isolated_12": i12, "types_24": t24, "isolated_24": i24, "exact": ex, "grid_12_exact": bool(a), "grid_24_exact": bool(c)} for b, sg, sym, pgo, t12, i12, t24, i24, ex, a, c in K.grid()],
                 "denominators": K.denominators(), "max_denominator": K.MAX_DENOMINATOR, "status": "DERIVED",
                 "note": "the high-symmetry points are enumerated grid-free as the zero-dimensional strata of the stabiliser stratification, exactly by Hermite normal form; a 1/12 and a 1/24 grid agree with the exact enumeration on every Bravais lattice, and the reason is measured: every coordinate's denominator is 1, 2, 3 or 4"},
        "crosscheck": {"rows": [{"sg": sg, "name": nm, "cartesian": cart, "k_primitive": kp, "star": st, "little_order": lo, "fixed_space_dimension": dfs, "verdict": v} for sg, nm, cart, kp, st, lo, dfs, v in K.crosscheck()],
                       "status": "READ", "citation": "Setyawan and Curtarolo, Computational Materials Science 49, 299 (2010)", "doi": "10.1016/j.commatsci.2010.05.010",
                       "note": "used only to check, never to build: their coordinates enter as Cartesian vectors and are pushed into this tree's own primitive basis; the two points not found are one star and are not isolated, lying on a symmetry line where it leaves the Brillouin zone, a property of the Wigner–Seitz cell and not of the space group"},
        "second_implementation": {"here": cc[0], "there": cc[1], "buckets": cc[2], "agreeing": cc[3], "multiplier_differs_in": cc[4], "unresolved": K.second_implementation_unresolved(), "status": "DERIVED",
                                  "note": "a parallel implementation compared bucket by bucket on the dimension multisets, never merged; the multiplier's order is the one quantity the two report differently, in four space groups, a gauge choice that corroborates; the eighteen members it once left unresolved are closed, the multiplier there not being a two-cocycle"} if cc else None,
        "additivity": {"keys": len(splits), "split_off_gamma": sum(1 for v in splits.values() if v > 1), "status": "DERIVED",
                       "note": "at the zone centre every site type of a space group contributes one decomposition, which is what makes the phonon index a generating table; away from it the contribution splits by orbit, which is why a member here is the k-star and not a site"},
        "refused": [
            {"coordinate": "the star and the point-group order", "verdict": "REFUSED", "why": "their product is fixed by orbit-stabiliser, as multiplicity and point-group order are at the zone centre; the star is carried on the member as a label and is why the merge below is refused", "measurement": None, "status": "DERIVED"},
            {"coordinate": "merging members by symmetry content", "verdict": "REFUSED", "why": "the same content at different stars is different members", "measurement": {"members_a_merge_would_lose": K.MERGED_BY_SYMMETRY_CONTENT}, "status": "DERIVED"},
        ] + [{"coordinate": what, "verdict": "REFUSED", "why": re.sub(r"\bsections?\s+(\d+)", r"the instrument's part \1", why), "measurement": {"members": n}, "status": "DERIVED"} for what, n, why in K.OVER],
        "source": {"text": K.SOURCE[0], "status": "DERIVED", "captures": caps, "note": "computed end to end; whether each multiplier is a coboundary is decided by a solver, and the derivation is banked beside the captures"},
        "in_progress": True,
    }


def _nuclear_spin(NS):
    """What a seated nuclear-spin table would do to the gravity index, as the
    instrument measures it and refuses to seat it."""
    tot, odd, even, ee = NS.zero_je_population()
    now, with_i, lost, gained = NS.image_delta()
    dem, fc, fn, moved = NS.demand_delta()
    outside, f1x0 = NS.stale_chart_cells()
    return {"status": "MEASURED, NOT SEATED",
            "zero_Je": {"total": tot, "odd_A": odd, "even_A": even, "even_even": ee},
            "members_moved": NS.members_moved(),
            "image": {"now": now, "with_I": with_i, "lost": lost, "gained": gained, "subset": NS.image_is_subset()},
            "demand": {"demanded": dem, "forbidden_now": fc, "forbidden_with_I": fn, "moved_open_to_forbidden": moved},
            "stale": {"outside_the_I_image": outside, "exactly_F1_X0": f1x0, "all_X0": NS.stale_are_all_X0()},
            "note": "the index refuses to call 2Je the member's spin because the nuclear part is not banked; a ground-state nuclear-spin table is exactly the missing datum. With it seated the spin-decade rank would be read from the total angular momentum, and the instrument sweeps the coordinate map under that substitution: the image shrinks and nothing is gained, so seating the table can only forbid, and no adjudication already made could be reversed by it; one parity fact does most of it, since a forced angular momentum cannot vanish and the cell with F forced and no spin decade leaves the image entirely",
            "refuses": ["to seat the substitution: the table is not banked, and every figure is what the sweep reports under a model of the nuclear spin, parity fixed by A, not a measurement of any nuclide's spin",
                        "to read the seated cells outside the new image as a refutation: every one of them reads no spin decade, the exact reading a seated table replaces, so it is the signature of a re-chart and not a contradiction; a bound may not be swapped under a chart built without the datum the bound uses"]}



def _coreps(C, MI, HL, root):
    """The time-reversal extension as the site carries it: the corepresentations
    at every isolated high-symmetry k-star, the levels where the k-point index
    seats the stars, each carrying the degeneracy a spectrum measures, how much
    of it the unitary group accounts for, and how many species fuse; Herring's
    criterion in a stated convention, the four cases, the over-representation an
    adversarial review caught and the repair, the validations, and the refusals."""
    per = collections.Counter()
    rows = []
    for sg, system, k, k2, little, star, forder, sdim, nsm, case, cdim, doubling in C.read():
        per[(sg, k)] += 1
        rows.append({"name": "SG %d · k = (%s) · level %d" % (sg, k, per[(sg, k)]), "key": "%d@%s#%d" % (sg, k, per[(sg, k)]),
                     "coords": [cdim, sdim, nsm],
                     "extra": {"sg": sg, "system": system, "k": k, "k2": None if k2 == "-" else k2, "little_order": little, "star": star, "factor_order": forder,
                               "small_dim": sdim, "n_small": nsm, "case": case, "corep_dim": cdim, "doubling": doubling}})
    X = C.index()
    K, h, w = MI.cell(X)
    bc = C.by_case()
    au, pj, both, neither = C.mechanism_split()
    ak = C.against_kpointdex()
    lc, lh, lt = C.label_disagreement()
    caps = []
    for rel in C.SOURCE[1]:
        fp = os.path.join(root, rel[len("research/warp-drive/"):]) if rel.startswith("research/warp-drive/") else os.path.join(REPO, rel)
        if os.path.isfile(fp):
            with open(fp, "rb") as fh:
                caps.append({"path": public_path(rel), "bytes": os.path.getsize(fp), "md5": hashlib.md5(fh.read()).hexdigest()})
    return {
        "id": "coreps", "title": "The time-reversal extension: the corepresentations at every isolated high-symmetry point",
        "member": "a corepresentation at an isolated high-symmetry k-star of a space group: a single degenerate level, the physically irreducible object a spectrum shows as one multiplet, where the k-point index's member is the star; a level doubled across conjugate stars is one member, seated at the smaller star with its partner named",
        "coordinates": [{"name": "CDIM", "meaning": "the corepresentation's dimension: the degeneracy a spectrum measures", "status": "DERIVED"},
                        {"name": "SDIM", "meaning": "the small-representation dimension: how much of the degeneracy the unitary little group accounts for, so that their ratio is the antiunitary obstruction", "status": "DERIVED"},
                        {"name": "NSM", "meaning": "how many distinct species fuse, 1 or 2, separating two copies of one character from a conjugate pair", "status": "DERIVED"}],
        "members": len(rows), "charted": len(rows), "unplaced": [], "unplaced_why": "",
        "rows": rows,
        "cells": len(X), "cell": {"channel": K, "height": h, "width": w}, "closers": _closers_of(X, HL),
        "seated_cell": list(C.SEATED_CELL),
        "cases": {"a": {"members": bc.get("a", 0), "meaning": "real: the corepresentation is the small representation, no doubling", "shape": "(d, d, 1)"},
                  "b": {"members": bc.get("b", 0), "meaning": "pseudoreal: two copies of one irreducible representation fuse, doubled at k", "shape": "(2d, d, 1)"},
                  "c": {"members": bc.get("c", 0), "meaning": "complex: two conjugate irreducible representations fuse, doubled at k", "shape": "(2d, d, 2)"},
                  "x": {"members": bc.get("x", 0), "meaning": "conjugate stars: −k lies outside the star of k and the level spans both, doubled in the zone and not at k", "shape": "(d, d, 2)"},
                  "note": "the three coordinates determine the case with no exception, so the case letter is not a coordinate; the criterion is Herring's, reported in the normalised convention of the Bilbao server's representations, and a number without its convention is not a measurement"},
        "accounting": {"small_reps": C.small_rep_total(), "corepresentations": len(rows), "doubled_at_k": len(C.doubled()), "type_x": len(C.type_x()), "space_groups_with_a_doubled_level": len(C.spacegroups_touched()), "status": "DERIVED",
                       "note": "the small representations behind the levels less the pairs that fuse at one k less the pairs that fuse across conjugate stars is the member count, and that is the whole accounting; case (b) is rare and not redundant, twelve levels in the whole catalogue doubling by pairing an irreducible representation with itself"},
        "mechanisms": {"antiunitary_only": au, "projective_only": pj, "both": both, "neither": neither, "status": "DERIVED",
                       "note": "over the seated stars, which space groups the antiunitary obstruction touches alone, which the projective one, which both and which neither; a different population from the time-reversal-invariant momenta of all 230 groups, and not to be quoted as that figure"},
        "against_kpoints": {"stars_here": ak[0], "stars_there": ak[1], "space_groups_agreeing": ak[2], "space_groups_compared": ak[3], "levels": ak[4], "small_reps": ak[5],
                            "labels_in_common": lc, "status": "DERIVED",
                            "note": "the stars are the k-point index's own, proved identical as sets on all 230 space groups by the derivation and compared here label-free on the multiset of little-group order and star size per space group; the two captures label a star by different arms of it, so a join on the label undercounts and nothing downstream may do it"},
        "over_representation": {"withdrawn_members": 3611, "withdrawn_cells": 37, "withdrawn_arity": 4, "status": "READ",
                                "note": "an adversarial review caught a first version seating a conjugate-star level twice, once at each arm, and carrying the little-group order as a coordinate although it is constant on every star and already the k-point index's; both withdrawn, the member emitted once at the smaller star with its partner named"},
        "refused": [
            {"coordinate": "the little-group order, the star, the factor-system order and the point-group order", "verdict": "REFUSED", "why": "properties of the star, which are the k-point index's; the little-group order is constant on every one of the 870 stars, measured", "measurement": None, "status": "DERIVED"},
            {"coordinate": "the case letter", "verdict": "REFUSED", "why": "the three coordinates determine it with no exception", "measurement": {"shapes": {"a": "(d, d, 1)", "b": "(2d, d, 1)", "c": "(2d, d, 2)", "x": "(d, d, 2)"}}, "status": "DERIVED"},
        ],
        "source": {"text": C.SOURCE[0], "status": "DERIVED", "captures": caps, "note": "computed end to end; the derivation is banked beside the capture and re-runnable, needing numpy and spglib"},
        "in_progress": True,
    }



def _isotopes(MI, HL):
    """The isotope index as the site carries it: the site's own instrument
    (tools/isotopes.py) over the one nuclear table the repository holds, its
    height, width and join deficit measured exactly there, its channel
    measured here by the hierarchy law's five closure operators, and the two
    asserted to agree. It is not a row of the research tree's register and
    the block says so."""
    IS = _tool_module("isotopes", os.path.join(TOOLS, "isotopes.py"))
    b = IS.block(charts=True)
    X = frozenset(tuple(r["coords"]) for r in b["rows"])
    own_h, own_w = b["own_cell"]["height"], b["own_cell"]["width"]
    K, h, w, closers, sizes = None, own_h, own_w, [], {}
    if MI is not None and HL is not None:
        old = sys.getrecursionlimit()
        sys.setrecursionlimit(max(old, 20000))      # the law instrument's width is a recursive augmenting path; 3,558 cells overflow the default
        try:
            K, h, w = MI.cell(X)
        finally:
            sys.setrecursionlimit(old)
        assert (h, w) == (own_h, own_w), "the law instrument's cell (%d, %d) disagrees with the isotope instrument's (%d, %d)" % (h, w, own_h, own_w)
        cl, _box = HL.closures(X)
        sizes = {L: len(cl[L]) for L in HL.LANGS}
        closers = sorted(L for L in HL.LANGS if sizes[L] == len(X))
        assert sizes["information"] - len(X) == b["demand"]["E"], "the information closure's deficit disagrees with the instrument's E"
    b["cell"] = {"channel": K, "height": h, "width": w}
    b["closers"] = closers
    b["channel"] = {"status": "DERIVED" if K is not None else "NOT MEASURED",
                    "closure_sizes": sizes, "cells": len(X), "own_cell_agrees": (h, w) == (own_h, own_w),
                    "note": ("the channel is measured at build by the five closure operators of the hierarchy law over the chart in its own box, the same instruments that measure every index of the register; the height and width they return agree with the instrument's own exact measurement, and the information closure's deficit is the instrument's E"
                             if K is not None else "the law's closure operators were not available at this build, so the channel is not measured; the height, width and E are the instrument's own")}
    b["demand"]["meet_note"] += "; the two cells it asks for are the empty nucleus (0, 0) and the diproton (2, 0), and the order and algebra closures return the same two" if b["demand"]["meet_cells"] == [[0, 0], [2, 0]] else ""
    b["in_progress"] = False
    return b


def _ledger_md5(rel):
    """The md5 extracted/LEDGER.tsv records for a file it resolved to, or None."""
    path = os.path.join(REPO, "extracted", "LEDGER.tsv")
    if not os.path.isfile(path):
        return None
    with open(path, encoding="utf-8") as fh:
        for ln in fh:
            p = ln.rstrip("\n").split("\t")
            if len(p) >= 6 and p[5] == rel:
                return p[3]
    return None


NUCLIDES_JS = "nuclides.js"
NUCLIDES_PREFIX = "window.__mi = window.__mi || {}; window.__mi.nuclides = "
AME_REL = "extracted/archives/restore-point-2-13/captures/AME2020-TableI.tsv"
CIAAW_DIR = "tables/ciaaw"


def ciaaw_block():
    """The CIAAW standard atomic weights and isotopic compositions, as tools/atomicweights.py
    captured them into tables/ciaaw/: what the builder and gravity modes give when no isotope
    is typed. Every value travels as the table prints it; the browser picks the most abundant
    isotope from the representative compositions and sums the weights, nothing else."""
    def rows(name):
        path = os.path.join(REPO, CIAAW_DIR, name)
        with open(path, "rb") as fh:
            blob = fh.read()
        lines = blob.decode("utf-8").splitlines()
        head = lines[0].split("\t")
        return [dict(zip(head, l.split("\t"))) for l in lines[1:] if l.strip()], hashlib.md5(blob).hexdigest()
    w, w_md5 = rows("STANDARD-ATOMIC-WEIGHTS.tsv")
    c, c_md5 = rows("ISOTOPIC-COMPOSITIONS.tsv")
    cap, _ = rows("CAPTURE.tsv")
    cap = {r["key"]: r["value"] for r in cap}
    top = {}
    for r in c:
        z, rep = int(r["Z"]), float(r["representative"])
        if z not in top or rep > top[z][1]:
            top[z] = (int(r["A"]), rep)
    water = 2 * float(next(r for r in w if r["Z"] == "1")["value"]) + float(next(r for r in w if r["Z"] == "8")["value"])
    return {
        "atomic_weights": {"source": {"citation": cap["weights_citation"], "doi": cap["weights_doi"], "path": CIAAW_DIR + "/STANDARD-ATOMIC-WEIGHTS.tsv",
                                      "md5": w_md5, "route": "%s, sha256 %s; %s" % (cap["source"], cap["wheel_sha256"][:16], cap["revised_2024"]),
                                      "status": "READ"},
                           "columns": ["Z", "symbol", "kind", "value", "uncertainty", "low", "high", "notes", "edition"],
                           "rows": [[int(r["Z"]), r["symbol"], r["kind"], r["value"], r["uncertainty"], r["low"], r["high"], r["notes"], r["edition"]] for r in w]},
        "compositions": {"source": {"citation": cap["compositions_citation"], "doi": cap["compositions_doi"], "path": CIAAW_DIR + "/ISOTOPIC-COMPOSITIONS.tsv",
                                    "md5": c_md5, "not_followed": cap["not_followed"], "status": cap["status"]},
                         "columns": ["Z", "A", "value", "uncertainty", "low", "high", "representative", "status", "edition"],
                         "rows": [[int(r["Z"]), int(r["A"]), r["value"], r["uncertainty"], r["low"], r["high"], float(r["representative"]), r["status"], r["edition"]] for r in c]},
        "fixtures": {"weights": len(w), "revised_2024": sum(1 for r in w if r["edition"] == "2024"), "isotopes": len(c),
                     "water_molar": round(water, 3), "most_abundant": {str(z): top[z][0] for z in (1, 6, 7, 8, 26, 40, 82, 92)}},
    }


def nuclides_block(G, grav, out_dir=OUT, write=True):
    """The mass table and the banked levels the gravity mode computes over,
    written to data/nuclides.js: every nuclide of AME2020 Table I with its
    mass excess and quality flag, the constants with their statuses, the
    species with the level each was read at, the bound table, the decade
    alphabets, and the fixtures the browser selftest recomputes."""
    nuc = G.nuclides()
    with open(G.AME, "rb") as fh:
        blob = fh.read()
    md5 = hashlib.md5(blob).hexdigest()
    am = grav["angular_momentum"]
    body = {
        "title": "The nuclides and the banked levels the gravity mode reads",
        "source": {"citation": "Meng Wang, W. J. Huang, F. G. Kondev, G. Audi and S. Naimi, The AME 2020 atomic mass evaluation (II), Chinese Physics C 45, 030003 (2021), Table I",
                   "doi": "10.1088/1674-1137/abddaf", "path": AME_REL, "bytes": len(blob), "md5": md5, "md5_recorded": _ledger_md5(AME_REL),
                   "columns": ["Z", "N", "A", "symbol", "mass_excess_keV", "quality"], "quality_note": "M measured, otherwise estimated, from the table's own flag",
                   "status": "READ"},
        "rows": [[Z, N, A, s, dm, q] for Z, N, A, s, dm, q in nuc],
        "constants": grav["constants"],
        "dimensions": list(G.DIMS),
        "branches": grav["dimension"]["branches"],
        "pairing_rule_status": G.PAIRING_RULE_STATUS,
        "decades": grav["chart"]["decades"],
        "species": grav["species"]["rows"],
        "species_note": grav["species"]["note"],
        "mass_formula": grav["data"]["mass_formula"],
        **{k: v for k, v in ciaaw_block().items() if k != "fixtures"},
        "fixtures": {"nuclides": len(nuc), "carbon_12_u": grav["data"]["carbon_12"]["mass_u"], "members": grav["members"], "rows": grav["rows_charted"],
                     "ciaaw": ciaaw_block()["fixtures"],
                     "cells": grav["cells"], "cells_at_D": {str(d["D"]): d["cells"] for d in grav["dimension"]["per_D"]},
                     "forced": am["forced"], "vanishes": am["vanishes"], "undetermined": am["undetermined"], "schwarzschild": am["schwarzschild"]["count"],
                     "relieved": grav["dimension"]["relieved"]["count"],
                     "excitation_bound": grav["data"]["excitation_bound"]["worst_ratio"], "binding_bound": grav["data"]["binding_bound"]["worst_ratio"],
                     "water_u": _water_u(G), "iron_56_u": _nuclide_u(G, 26, 56),
                     "sample": [{"key": m["key"], "M_u": m["extra"]["M_u"], "chi": m["extra"]["chi"], "Qtilde": m["extra"]["Qtilde"], "coords": m["coords"], "B_by_D": m["extra"]["B_by_D"]}
                                for m in grav["rows"][:: max(1, len(grav["rows"]) // 24)][:24]],
                     "status": "DERIVED", "note": "recomputed in the browser from the rows above by the gravity mode's selftest; every figure is the instrument's own reading at build"},
        "protocol": "data/nuclides.js sets window.__mi.nuclides, loaded on demand by the gravity and builder modes",
    }
    text = (NUCLIDES_PREFIX + json.dumps(public_obj(body), ensure_ascii=False, allow_nan=False) + WRAP_SUFFIX).encode("utf-8")
    if write:
        with open(os.path.join(out_dir, NUCLIDES_JS), "wb") as fh:
            fh.write(text)
    return {"file": "data/" + NUCLIDES_JS, "bytes": len(text), "md5": hashlib.md5(text).hexdigest(), "nuclides": len(nuc), "species": len(body["species"]),
            "source": body["source"], "protocol": body["protocol"],
            "ciaaw": {"weights": len(body["atomic_weights"]["rows"]), "isotopes": len(body["compositions"]["rows"]),
                      "weights_md5": body["atomic_weights"]["source"]["md5"], "compositions_md5": body["compositions"]["source"]["md5"],
                      "doi": body["atomic_weights"]["source"]["doi"]}}


def _nuclide_u(G, Z, A, q=0):
    """A neutral or charged nuclide's mass in u from the table, by the instrument's own formula."""
    for zz, N, aa, s, dm, qual in G.nuclides():
        if zz == Z and aa == A:
            return (A * G.U_KG + dm * G.KEV_J / G.C_SI ** 2 - q * G.M_E) / G.U_KG
    return None


def _water_u(G):
    """¹H₂ ¹⁶O in u, from the table: the builder's fixture for a molecule's exact mass."""
    h, o = _nuclide_u(G, 1, 1), _nuclide_u(G, 8, 16)
    return None if h is None or o is None else 2 * h + o


def _register(root, mods=None):
    """The register of every seated index, asked of the registry itself at
    build: name, what a member is, the quantum numbers charted, the cells and
    the admissible cell measured over the live members, the channel and the
    languages that close it by the law, whether the overlap rule seated it,
    and the sources it reads with their hashes; beside it the tree's own
    state file for the channels' occupancy, the retractions the tree records
    against itself and what is not claimed, with that file's commit."""
    try:
        with open(os.path.join(root, "STATE.json"), encoding="utf-8") as fh:
            st = json.load(fh)
    except Exception:  # noqa: BLE001
        return None
    R = mods["registry"] if mods else None
    MI = mods.get("mi") if mods else None
    rows = []
    if R is not None and MI is not None:
        src = R.sources()
        labels = R.short()
        chan_langs = {int(k[1:]): v for k, v in st["channels"].items()}
        for nm, mo, _acc, me, w, q in R.rows():
            X = frozenset(R.index_of(nm))
            K, h, wd = MI.cell(X)
            s = src.get(nm) or {}
            rows.append({"name": nm, "label": labels[nm], "members": _register_text(w), "quantum": q, "method": me,
                         "cells": len(X), "cell": {"channel": K, "height": h, "width": wd},
                         "channel": K, "languages": chan_langs.get(K, []), "by_overlap_rule": mo == "overlaprule",
                         "site_id": SITE_INDEX_IDS.get(nm),
                         "source": {"why": _register_text(s.get("why", "")),
                                    "paths": [{"path": _register_path(p["path"]), "kind": p.get("kind"), "bytes": p.get("bytes"), "files": p.get("files"), "md5": p.get("md5"), "exists": p.get("exists")} for p in s.get("paths", [])]}})
    else:
        for ix in st["registry"]["indexes"]:
            rows.append({"name": ix["name"], "label": ix["label"], "members": _register_text(ix["members"]), "quantum": ix["quantum"], "method": ix["method"],
                         "cells": ix["cells"], "cell": {"channel": ix["cell"][0], "height": ix["cell"][1], "width": ix["cell"][2]},
                         "channel": ix["channel"], "languages": ix["languages"], "by_overlap_rule": ix.get("seated_by_overlap_ruling", False),
                         "site_id": SITE_INDEX_IDS.get(ix["name"]),
                         "source": {"why": _register_text(ix["source"]["why"]),
                                    "paths": [{"path": _register_path(p["path"]), "kind": p.get("kind"), "bytes": p.get("bytes"), "files": p.get("files"), "md5": p.get("md5"), "exists": p.get("exists")} for p in ix["source"].get("paths", [])]}})
    occupied = sorted({r["channel"] for r in rows})
    return {"title": "The register: every seated index", "count": len(rows), "rows": rows,
            "channels": {("K%d" % k if not str(k).startswith("K") else str(k)): v for k, v in st["channels"].items()},
            "occupied": occupied, "all_occupied": occupied == list(range(8)),
            "charts_per_channel": st["census"].get("charts_per_channel"),
            "complete": bool(R.COMPLETE) if R is not None else st["complete"], "not_claimed": [_register_text(t) for t in st["not_claimed"]],
            "live": R is not None and MI is not None, "state_rows": st["registry"]["rows"],
            "retractions": [{"where": _register_text(r["where"]), "claimed": _register_text(r["claimed"]), "measured": _register_text(r["measured"])} for r in st.get("retractions", [])],
            "state_commit": st.get("commit"), "status": "READ",
            "note": "asked of the registry at build, every cell measured over the live members; the channels' law, the retractions and what is not claimed are read from the research tree's own state file, which its instruments regenerate and which may lag the registry by a row or two; a channel's occupant is a chart of real data, and all eight occupied is the bound's tightness from nature rather than by construction; the register's completeness flag is false and stays false: this is the set of first-order indexes found and survived their tests"}


def _register_path(p):
    """A source path the register prints: the research tree's own paths as the site
    prints them, and a path into the store withheld, its kind named instead."""
    if p.startswith("method/members/"):
        return "a store instrument [path withheld on this site]"
    if p.startswith("recovered"):
        return "the level-capture directory [path withheld on this site]"
    if p.startswith("drive/"):
        return "the spectra table [path withheld on this site]"
    return public_path(p)


def _register_text(s):
    """The state file's prose made public: its own section marks are the
    instruments', not the books', and are written out; the store's names
    are written as the site names them."""
    s = public_text(s)
    s = re.sub(r"§\s?(\d+[a-z]?)", r"part \1", s)
    s = re.sub(r"\b[Rr]egister 1306's\b", "the observed configurations record's", s)
    s = re.sub(r"\b[Rr]egister 1306\b", "the observed configurations record", s)
    s = re.sub(r"\bin recovered/", "in the level-capture directory", s)
    s = re.sub(r"\brecovered/", "the level-capture directory", s)
    s = s.replace("A seated member of The Method, imported by path and never copied.", "An instrument of the store, imported by path and never copied.")
    s = re.sub(r"\bthe corpus's\b", "this repository's", s)
    s = re.sub(r"\bcorpus\b", "repository", s)
    s = s.replace("a seated member loaded by path", "a table loaded by path")
    s = re.sub(r"\bDOCKET\s+(\d+[a-z]?)\b", r"item \1", s)
    s = re.sub(r"\bdockets?\b", "items", s)
    s = re.sub(r"\bRULING\s+(\d+)\b", r"decision \1", s)
    s = re.sub(r"\brulings?\b", "decisions", s)
    return s



def _frac(x):
    return "%d/%d" % (x.numerator, x.denominator) if x.denominator != 1 else str(x.numerator)


WARP_COMMIT = None   # the commit the warp tree at --warp-root is at, when the caller knows it
_PBLOCK = {}         # the block once per (root, commit) in a process: the sweep costs a minute


def particle_index_block(root=WARP_ROOT, write=True, out_dir=OUT, commit=None):
    """The three particle indexes and the quasiparticle finding as the site
    carries them: a summary for index.js and the member tables for
    data/particles.js. None when the warp tree is not in the repository."""
    mods = warp_modules(root)
    if mods is None:
        return None, None
    key = (os.path.abspath(root), commit or WARP_COMMIT)
    if key in _PBLOCK:
        summary, full = _PBLOCK[key]
        if write:
            blob = (PARTICLES_PREFIX + json.dumps(public_obj(full), ensure_ascii=False, allow_nan=False) + WRAP_SUFFIX).encode("utf-8")
            with open(os.path.join(out_dir, PARTICLES_JS), "wb") as fh:
                fh.write(blob)
        return summary, full
    F, M, Bn, D27, R, PC = (mods[k] for k in ("fundamental", "mesons", "baryons", "docket27", "registry", "pdgcapture"))
    PS = mods.get("particlesweep")
    Q = mods.get("quasiparticle")
    FQ = mods.get("fqh")
    if commit is None and WARP_COMMIT is None and os.path.abspath(root) == os.path.abspath(WARP_ROOT):
        commit = _git_head()   # the tree is the repository's own, so its commit is the repository's
    cap = {int(r["pdgid"]): r for r in PC.read()}
    src = R.sources()
    header = PC.header()

    def extra(pid):
        r = cap[pid]
        return {"family": r["family"], "quarks": r["quarks"] or None,
                "anti": int(r["anti"]),
                "C": None if r["C"] == "?" else int(r["C"]),
                "G": None if r["G"] == "?" else int(r["G"]),
                "mass_MeV": None if r["mass_MeV"] == "?" else float(r["mass_MeV"]),
                "width_MeV": None if r["width_MeV"] == "?" else float(r["width_MeV"]),
                "status": r["status"], "rank": r["rank"]}

    def refusal(coord, why, measurement, status="DERIVED"):
        return {"coordinate": coord, "verdict": "REFUSED", "why": why,
                "measurement": measurement, "status": status}

    indexes = []
    # --- fundamental --------------------------------------------------------
    rows = [{"name": n, "pdgid": pid, "coords": [j, q, c, g], "extra": extra(pid)}
            for n, pid, j, q, c, g in F.rows()]
    d, n, ratio, verdict = F.mass_is_not_a_label()
    have, lack, lacking = F.mass_is_not_total()
    now, with_L, left = F.what_L_would_do()
    K, h, w = F.cell()
    indexes.append({
        "id": "fundamental", "title": PARTICLE_TITLES["fundamental"],
        "member": "a fundamental particle of the Standard Model; antiparticles are separate members because they carry different quantum numbers",
        "coordinates": PARTICLE_COORDS["fundamental"],
        "members": len(rows), "charted": len(rows), "unplaced": [],
        "cells": len(F.index()), "cell": {"channel": K, "height": h, "width": w},
        "closers": F.closers(),
        "rows": rows,
        "colour_rule": [{"what": a, "dimension": b} for a, b in F.colour_rule()],
        "by_generation": {str(k): v for k, v in F.by_generation().items()},
        "charge_multiplet": {str(k): v for k, v in F.charge_multiplet().items()},
        "collisions": [{"cell": list(k), "members": v} for k, v in F.collisions()],
        "collisions_note": "four cells hold two members: three neutrino/antineutrino pairs, which only lepton number separates, and the photon against the Z, which no additive quantum number separates",
        "refused": [
            refusal("mass", "not total: six of the thirty carry no mass in the table (the neutrinos, for which PDG publishes limits and not values), and a coordinate undefined on a fifth of the membership cannot chart it. The usual refusal, that a near-injective coordinate is a row label, is withdrawn here and the withdrawal measured: CPT doubles every mass",
                    {"distinct": d, "members": n, "ratio": round(ratio, 4), "label_verdict": verdict,
                     "with_mass": have, "without": lack, "without_names": lacking}),
            refusal("lepton number, baryon number", "derivable from the PDG id and not declared before the chart was run; adopting them because the chart collided would be fitted. The price is measured",
                    {"cells_now": now, "cells_with_L": with_L, "still_colliding": left}),
            refusal("weak isospin, hypercharge", "properties of a chiral field, and the table lists particles, not chiral components; charting one T3 against a particle would choose a chirality the data does not name", None, "READ"),
        ],
        "masses": [{"name": a, "mass_MeV": b} for a, b in F.masses()],
    })
    # --- mesons -------------------------------------------------------------
    allm = {p: (C, G, k) for n, p, j, P, i, q, C, G, k in M.all_rows()}
    rows = [{"name": n, "pdgid": pid, "coords": [j, P, i, q], "extra": extra(pid)}
            for n, pid, j, P, i, q in M.rows()]
    unplaced_rows = [{"name": n, "pdgid": pid, "coords": [j, None, i, q], "extra": extra(pid)}
                     for n, pid, j, P, i, q, _c, _g, _k in M.all_rows() if P is None]
    c_ok, c_bad = M.c_is_defined_iff()
    g_ok, g_bad = M.g_is_defined_iff()
    pairs, same, split, qs_same, qs_split = M.conjugation()
    ce_cells, ce_cell, ce_closers = M.ceigen_chart()
    K, h, w = M.cell()
    indexes.append({
        "id": "mesons", "title": PARTICLE_TITLES["mesons"],
        "member": "a meson of the PDG table; antiparticles separate",
        "coordinates": PARTICLE_COORDS["mesons"],
        "members": len(M.all_rows()), "charted": len(rows), "unplaced": M.unplaced(),
        "unplaced_why": "PDG prints no parity for them, so a chart carrying P cannot place them; a gap in the table, not in physics",
        "cells": len(M.index()), "cell": {"channel": K, "height": h, "width": w},
        "closers": M.closers(),
        "rows": rows + unplaced_rows,
        "conjugation": {"pairs": pairs, "collided": same, "split": split,
                        "charges_collided": qs_same, "charges_split": qs_split,
                        "note": "conjugation leaves 2J, P and 2I alone and flips only Q3, so the chart separates a pair if and only if the meson is charged"},
        "refused": [
            refusal("C-parity", "not total, and by a theorem: C is printed for exactly the mesons that are their own antiparticle, with two exceptions, K(L)0 and K(S)0, which are strangeness mixtures and so CP eigenstates rather than C eigenstates",
                    {"printed_iff_self_conjugate": c_ok, "exceptions": [{"name": a, "self_conjugate": b, "has_C": c} for a, b, c in c_bad],
                     "kaon_exceptions": [{"name": a, "quarks": b, "self_conjugate": c, "has_C": d} for a, b, c, d in M.kaon_exceptions()],
                     "without_C": sum(1 for v in allm.values() if v[0] is None), "members": len(allm)}),
            refusal("G-parity", "printed for exactly the flavour-neutral mesons, and most are not flavour-neutral",
                    {"printed_iff_flavour_neutral": g_ok, "exceptions": [{"name": a, "flavour": list(b), "has_G": c} for a, b, c in g_bad],
                     "without_G": sum(1 for v in allm.values() if v[1] is None)}),
            refusal("strangeness (and charm, beauty)", "a quark content that is a mixture carries no readable strangeness, and two members are not strangeness eigenstates at all",
                    {"unparsed": len(M.unparsed()), "unparsed_examples": [{"name": a, "quarks": b} for a, b in M.unparsed()[:12]]}),
            refusal("the I^G(J^PC) chart over the 82 with a C", "computed, not seated: it charts a subset the table itself selects",
                    {"cells": ce_cells, "cell": {"channel": ce_cell[0], "height": ce_cell[1], "width": ce_cell[2]}, "closers": ce_closers}),
        ],
        "case_convention": [{"name": a, "quarks": b, "flavour": list(c) if c else None, "expected": list(dd)} for a, b, c, dd in M.case_convention()],
        "case_note": "in this capture lowercase is the quark and uppercase the antiquark: the proton is uud; pinned against six named states",
    })
    # --- baryons ------------------------------------------------------------
    rows = [{"name": t[0], "pdgid": t[1], "coords": list(t[2:]), "extra": extra(t[1])} for t in Bn.rows()]
    unplaced_rows = [{"name": t[0], "pdgid": t[1], "coords": [t[2], None] + list(t[4:]), "extra": extra(t[1])}
                     for t in Bn.all_rows() if t[3] is None]
    nb, nc, ng = Bn.cg_absent()
    a_ok, a_bad = Bn.baryon_number_is_the_sign()
    pairs, same, split, mech = Bn.conjugation()
    K, h, w = Bn.cell()
    indexes.append({
        "id": "baryons", "title": PARTICLE_TITLES["baryons"],
        "member": "a baryon of the PDG table; antibaryons separate",
        "coordinates": PARTICLE_COORDS["baryons"],
        "members": len(Bn.all_rows()), "charted": len(rows), "unplaced": Bn.unplaced(),
        "unplaced_why": "PDG prints no parity for them; a gap in the table, not in physics",
        "cells": len(Bn.index()), "cell": {"channel": K, "height": h, "width": w},
        "closers": Bn.closers(),
        "rows": rows + unplaced_rows,
        "axis_contributions": [{"dropped": a, "cells": b} for a, b in Bn.axis_contributions()],
        "conjugation": {"pairs": pairs, "collided": same, "split": split,
                        "mechanism": [{"coordinate": a, "under_conjugation": b} for a, b in mech]},
        "refused": [
            refusal("C-parity, G-parity", "the table prints neither for any baryon: eigenvalues of operations under which no baryon is invariant",
                    {"baryons": nb, "with_C": nc, "with_G": ng}),
            refusal("baryon number", "it is the sign of the PDG id, so charting it would relabel; measured from the quark content independently of the id",
                    {"agrees": a_ok, "disagreements": [{"pdgid": a, "quarks": b, "A": c} for a, b, c in a_bad]}),
        ],
    })
    # --- the accounting (docket 27) -----------------------------------------
    total, nuclei, st4, kept = D27.census()
    members, charted, unplaced = D27.charted()
    accounting = {
        "table_total": total, "composite_nuclei": nuclei, "status_4": st4, "kept": kept,
        "members": members, "charted": charted, "unplaced": unplaced,
        "identity": "%d = %d + %d + %d" % (total, nuclei, st4, kept),
        "note": "every one of the kept entries is a member of one of the three indexes; the composite nuclei are the periodic elements and are the subject of the rest of this site; the status-4 entries are the fourth generation and the diquarks, excluded on PDG's own flag",
        "unplaced_list": [{"index": a, "name": b} for a, b in D27.unplaced()],
        **(_antimatter(D27, F) if hasattr(D27, "antimatter") else {}),
        "not_indexed": [
            {"what": "hypothetical particles", "why": "supersymmetric partners, axions, dark-matter candidates: none is in the table as an observed state, and a member must carry measured quantum numbers"},
            {"what": "quasiparticles", "why": "phonons, magnons, excitons, Cooper pairs carry quantum numbers and are not in this table; see the quasiparticle finding"},
            {"what": "the periodic atoms", "why": "the subject of the rest of this site"},
        ],
        "status": "DERIVED",
    }
    # --- quasiparticles (docket 28) -----------------------------------------
    if mods.get("spin4") is not None:
        indexes.append(_spin4(mods["spin4"], extra))
    nuclear = None
    if mods.get("nucbands") is not None and mods.get("nbcapture") is not None:
        nuclear = _nuclear(mods["nucbands"], mods["nbcapture"], mods.get("deformed"))
    elif mods.get("nucbands_error"):
        nuclear = {"absent": True, "note": "the nuclear band instrument did not import: " + mods["nucbands_error"][:200]}
    if nuclear and not nuclear.get("absent") and mods.get("deformedbands") is not None and mods.get("deformed") is not None and mods.get("hlaw") is not None:
        nuclear["deformed_index"] = _deformed_index(mods["deformedbands"], mods["deformed"], mods["hlaw"])
        if nuclear.get("deformed"):
            nuclear["deformed"]["verdict"] = nuclear["deformed"]["verdict"].replace("NOT SEATED", "SEATED")
            nuclear["deformed"]["seated_note"] = "the seating followed the closed capture and is the index beside this one, the levels charted on the band index's own coordinates"
    gravity = None
    if all(mods.get(k) is not None for k in ("gravity", "overlaprule", "ghosts", "mi", "hlaw")):
        gravity = _gravity(mods["gravity"], mods["overlaprule"], mods["ghosts"], mods["mi"], mods["hlaw"], mods.get("nspin"))
    elif mods.get("gravity_error"):
        gravity = {"absent": True, "note": "the gravity instrument did not import: " + mods["gravity_error"][:200]}
    phonons = _phonons(mods["phonondex"], mods["mi"], mods["hlaw"], root) if all(mods.get(k) is not None for k in ("phonondex", "mi", "hlaw")) else None
    kpoints = _kpoints(mods["kpointdex"], mods["mi"], mods["hlaw"], root) if all(mods.get(k) is not None for k in ("kpointdex", "mi", "hlaw")) else None
    coreps = _coreps(mods["corepdex"], mods["mi"], mods["hlaw"], root) if all(mods.get(k) is not None for k in ("corepdex", "mi", "hlaw")) else None
    isotopes = _isotopes(mods.get("mi"), mods.get("hlaw"))
    register = _register(root, mods)
    bonds = _bonds(mods["bonds"]) if mods.get("bonds") is not None else None
    predictions = None
    if mods.get("predict") is not None and mods.get("ghosts") is not None and mods.get("demand") is not None:
        predictions = _predictions(mods["predict"], mods["ghosts"], mods["demand"], mods)
    elif mods.get("ghosts_error") or mods.get("predict_error"):
        predictions = {"absent": True, "note": "the prediction instruments did not import: " + (mods.get("ghosts_error") or mods.get("predict_error"))[:200]}
    subpop = None
    if mods.get("subpop") is not None:
        subpop = _subpop(mods["subpop"])
    elif mods.get("subpop_error"):
        subpop = {"absent": True, "note": "the sub-population sweep did not import: " + mods["subpop_error"][:200]}
    quasi = None
    if Q is not None:
        verdict, why = Q.verdict()
        sg, pg, ac = Q.host_carries_it()
        kinds, distinct = Q.universal_is_almost_nothing()
        anyons = []
        for k in range(1, 5):
            for J in Q.anyons(k):
                hh = Q.spin(J, k)
                anyons.append({"k": k, "J": J, "h": _frac(hh), "h_float": float(hh),
                               "d": round(Q.dim(J, k), 9), "fusion_JxJ": Q.fuse(J, J, k),
                               "coords": list(Q.coords(J, k))})
        quasi = {
            "status_note": "the one gap the particle indexes left open, closed by the other session with two refusals, both measured; carried here as its instrument reports it and marked in progress",
            "in_progress": True,
            "no_table": {"claim": "there is no particle table for quasiparticles, and the reason is structural: what distinguishes one phonon mode from another is the host crystal's symmetry, so the member set would be (material, mode), a materials database",
                         "space_groups": sg, "point_groups": pg, "arithmetic_classes": ac, "status": "READ",
                         "universal": {"kinds": kinds, "distinct_cells": distinct,
                                       "list": [{"kind": a, "spin": b} for a, b in Q.UNIVERSAL]}},
            "anyons": {"claim": "one family is exactly specified with no fetch: the anyons of SU(2)_k, whose topological spin, quantum dimension and fusion follow from k and J in closed form",
                       "coordinates": [{"name": "STAT", "meaning": "0 boson, 1 fermion, 2 anyon, from h mod 1", "status": "DERIVED"},
                                       {"name": "ORD", "meaning": "the order of the topological twist, the denominator of h", "status": "DERIVED"},
                                       {"name": "NSELF", "meaning": "how many distinct outcomes J x J has", "status": "DERIVED"},
                                       {"name": "AB", "meaning": "abelian (d = 1) or not", "status": "DERIVED"}],
                       "rows": anyons, "rows_status": "PINNED",
                       "spot_checks": [{"what": a, "computed": _frac(b) if hasattr(b, "numerator") else b, "expected": _frac(c) if hasattr(c, "numerator") else c} for a, b, c in Q.spot_checks()],
                       "not_ising": Q.NOT_ISING,
                       "sweep": [{"box": a, "cells": b, "channel": c, "closers": d} for a, b, c, d, _e, _f, _g in Q.sweep()],
                       "verdict": verdict, "why": why, "verdict_status": "READ"},
            "reopens": "a materials database of phonon modes over a fixed set of crystals, each mode with its symmetry label and frequency, is a legitimate member set; it needs a real fetch and is named so the door is visibly open",
        }
        if mods.get("bosonqp") is not None:
            quasi["bosons"] = _bosonqp(mods["bosonqp"])
        if mods.get("readrezayi") is not None:
            quasi["nonabelian"] = _readrezayi(mods["readrezayi"])
        if FQ is not None:
            quasi["seated"] = _fqh(FQ)
            quasi["status_note"] = ("the gap the particle indexes left open, closed twice by the other session: first with two measured refusals, "
                                    "then, on re-examination, with a seating of a different object, the quasiparticles of the Laughlin states; "
                                    "both verdicts stay on the record, and the work is still in progress there")
        elif mods.get("fqh_error"):
            quasi["seated"] = {"absent": True, "note": "the Hall quasiparticle instrument did not import: " + mods["fqh_error"][:200]}
    elif mods.get("quasiparticle_error"):
        quasi = {"in_progress": True, "status_note": "the quasiparticle instrument is present but did not import: " + mods["quasiparticle_error"][:200]}
    # --- provenance ---------------------------------------------------------
    srow = src.get("fundamental.index") or {}
    census_line = next((l for l in header if "census" in l), None)
    prov = {
        "citation": "Review of Particle Physics, Particle Data Group, Takahashi et al., Int. J. Mod. Phys. A 41, 2630011 (2026)",
        "doi": "10.1142/S0217751X26300111",
        "via": "the scikit-hep particle package, version 1.0.1; the capture records the md5 of what it read",
        "capture": [{"path": public_path(d["path"]), "bytes": d["bytes"], "md5": d["md5"], "exists": d["exists"]} for d in srow.get("paths", [])],
        "header": [l.lstrip("# ").strip() for l in header],
        "quantum_numbers_note": "the masses are the 2026 edition's; the quantum numbers the indexes chart reach the package from a 2008 file and a maintainers' extension, and nine spot-checks against canonical values are the instrument's fixtures",
        "tree": {"root": "the research tree", "commit": commit or WARP_COMMIT,
                 "state_commit": _warp_commit(root),
                 "instruments": ["pdgcapture.py", "fundamental.py", "mesons.py", "baryons.py", "docket27.py"] + (["quasiparticle.py"] if Q else [])},
    }
    for extra_mod in ("spin4", "subpop", "nucbands", "nbcapture", "deformed", "deformedbands", "bonds", "predict", "ghosts", "gravity", "overlaprule", "phonondex", "kpointdex", "nspin", "corepdex"):
        if mods.get(extra_mod) is not None:
            prov["tree"]["instruments"].append(extra_mod + ".py")
    if nuclear and not nuclear.get("absent"):
        for path in ("captures/NUCBANDS-levels.tsv", "captures/NUCBANDS-bands.tsv", "captures/NUCBANDS-unplaced.tsv", "captures/arxiv-2303.13849.txt",
                     "captures/DEFORMED-entries.tsv", "captures/DEFORMED-levels.tsv", "captures/arxiv-2508.05447.txt"):
            fp = os.path.join(root, path)
            if os.path.isfile(fp):
                with open(fp, "rb") as fh:
                    prov["capture"].append({"path": public_path("research/warp-drive/" + path), "bytes": os.path.getsize(fp), "md5": hashlib.md5(fh.read()).hexdigest(), "exists": True})
    sweep = None
    if PS is not None:
        sweep = _sweep(PS)
        prov["tree"]["instruments"].append("particlesweep.py")
    elif mods.get("particlesweep_error"):
        sweep = {"absent": True, "note": "the particle sweep instrument did not import: " + mods["particlesweep_error"][:200]}
    full = {
        "status_note": "%s indexes of the particles that are not periodic atoms, read from the other session's instruments at build; every member carries its coordinates with their statuses, and every refused coordinate carries the measurement that refuses it" % ("four" if len(indexes) == 4 else "three"),
        "source": prov, "accounting": accounting, "indexes": indexes, "sweep": sweep, "quasiparticles": quasi, "subpop": subpop,
        "nuclear": nuclear, "bonds": bonds, "predictions": predictions, "gravity": gravity, "register": register,
        "phonons": phonons, "kpoints": kpoints, "coreps": coreps, "isotopes": isotopes,
    }
    blob = (PARTICLES_PREFIX + json.dumps(public_obj(full), ensure_ascii=False, allow_nan=False) + WRAP_SUFFIX).encode("utf-8")
    if write:
        with open(os.path.join(out_dir, PARTICLES_JS), "wb") as fh:
            fh.write(blob)
    summary = {
        "file": "data/" + PARTICLES_JS, "bytes": len(blob), "md5": hashlib.md5(blob).hexdigest(),
        "protocol": "data/particles.js sets window.__mi.particle_index, loaded on demand",
        "status_note": full["status_note"],
        "source": {"citation": prov["citation"], "doi": prov["doi"], "capture": prov["capture"], "tree": prov["tree"]},
        "accounting": {k: accounting[k] for k in ("table_total", "composite_nuclei", "status_4", "kept", "members", "charted", "unplaced", "identity")},
        "indexes": [{k: ix[k] for k in ("id", "title", "members", "charted", "cells", "cell", "closers")}
                    | {"coordinates": [c["name"] for c in ix["coordinates"]], "unplaced": len(ix["unplaced"])}
                    for ix in indexes],
        "quasiparticles": ({"in_progress": True, "verdict": (quasi.get("anyons") or {}).get("verdict"),
                            "seated": ("fqh: %d quasiparticles of %d Laughlin states, %d cells, K%d" % (quasi["seated"]["members"], quasi["seated"]["states"], quasi["seated"]["cells"], quasi["seated"]["cell"]["channel"])
                                       if quasi.get("seated") and not quasi["seated"].get("absent") else None),
                            "bosons": ("bosonqp: %d bosonic excitations, %d cells, K%d" % (len(quasi["bosons"]["members"]), quasi["bosons"]["cells"], quasi["bosons"]["cell"]["channel"]) if quasi.get("bosons") else None),
                            "nonabelian": ("readrezayi: %d primaries of %d levels, %d cells, K%d" % (quasi["nonabelian"]["members"], quasi["nonabelian"]["levels"], quasi["nonabelian"]["cells"], quasi["nonabelian"]["cell"]["channel"]) if quasi.get("nonabelian") else None)} if quasi else None),
        "antimatter": ({"total": accounting["antimatter"]["total"], "of_charted": accounting["antimatter"]["of_charted"]} if "antimatter" in accounting else None),
        "spin4": (next(("spin4: %d spin-4 mesons, %d cells, K%d (K%d on the established states)" % (ix["members"], ix["cells"], ix["cell"]["channel"], ix["reach"]["established"]["channel"])
                        for ix in indexes if ix["id"] == "spin4"), None)),
        "nuclear": ({"members": nuclear["index"]["members"], "cells": nuclear["index"]["cells"], "channel": nuclear["index"]["cell"]["channel"],
                     "refusals": [nuclear["index"]["refusals"][k] for k in ("bands_no_spin", "levels_no_parity", "levels_no_spin_in_a_band")],
                     "census_exact": nuclear["capture"]["census"]["exact"],
                     "deformed": ("%d of %d entries, %s, %s" % (nuclear["deformed"]["census"]["entries"], nuclear["deformed"]["stated"]["entries"], "total" if nuclear["deformed"].get("total") else "short",
                                                             ("seated: %d levels, %d cells, K%d" % (nuclear["deformed_index"]["members"], nuclear["deformed_index"]["cells"], nuclear["deformed_index"]["cell"]["channel"]) if nuclear.get("deformed_index") else "not seated")) if nuclear.get("deformed") else None),
                     "deformed_index": ({"members": nuclear["deformed_index"]["members"], "refused": nuclear["deformed_index"]["refusals"]["levels_no_parity"], "cells": nuclear["deformed_index"]["cells"], "cell": nuclear["deformed_index"]["cell"]} if nuclear.get("deformed_index") else None)}
                    if nuclear and not nuclear.get("absent") else None),
        "gravity": ({"members": gravity["members"], "species": gravity["species"]["count"], "rows": gravity["rows_charted"], "cells": gravity["cells"], "cell": gravity["cell"],
                     "forced": gravity["angular_momentum"]["forced"], "vanishes": gravity["angular_momentum"]["vanishes"], "schwarzschild": gravity["angular_momentum"]["schwarzschild"]["count"],
                     "relieved": gravity["dimension"]["relieved"]["count"], "coarsening": {"cells": gravity["coarsening"]["cells"], "channel": gravity["coarsening"]["channel"]},
                     "demand": {k: gravity["demand"][k] for k in ("E", "forbidden", "unplaced", "open", "undecided")}, "selftest_passed": gravity["selftest"]["passed"]}
                    if gravity and not gravity.get("absent") else None),
        "register": ({"count": register["count"], "occupied": register["occupied"], "all_occupied": register["all_occupied"], "state_commit": register["state_commit"]} if register else None),
        "phonons": ({"members": phonons["members"], "space_groups": phonons["space_groups"], "cells": phonons["cells"], "cell": phonons["cell"], "decompositions": phonons["distinct_decompositions"]} if phonons else None),
        "kpoints": ({"members": kpoints["members"], "space_groups": kpoints["space_groups"]["with_a_member"], "cells": kpoints["cells"], "cell": kpoints["cell"], "projective": kpoints["projective"]["members"]} if kpoints else None),
        "coreps": ({"members": coreps["members"], "cells": coreps["cells"], "cell": coreps["cell"], "doubled_at_k": coreps["accounting"]["doubled_at_k"], "cases": {k: v["members"] for k, v in coreps["cases"].items() if k in ("a", "b", "c", "x")}} if coreps else None),
        "bonds": ({"refusals": len(bonds["refusals"]), "empty_channels": bonds["channels"]["empty"]} if bonds else None),
        "isotopes": ({"members": isotopes["members"], "cells": isotopes["cells"], "cell": isotopes["cell"], "closers": isotopes["closers"], "E": isotopes["demand"]["E"],
                      "measured": isotopes["census"]["measured"], "estimated": isotopes["census"]["estimated"], "refused": len(isotopes["refused"]), "site_own": True, "source_ok": isotopes["source"]["ok"]} if isotopes else None),
        "predictions": ({"total_E": predictions["total_E"], "predicting": predictions["partition"]["predicting"], "complete": predictions["partition"]["complete"],
                         "totals": predictions["adjudication"]["totals"], "site_ghosts": sum(v["E"] for v in predictions["by_index"].values())}
                        if predictions and not predictions.get("absent") else None),
        "subpop": ({"tested": subpop["census"]["tested"], "closed_sets": subpop["census"]["closed_sets"], "hits": subpop["census"]["reaching_an_unoccupied_channel"],
                    "exhaustive_chains": [e["longest_chain"] for e in subpop["exhaustive"]], "lattices": subpop["lattices"]["count"]} if subpop and not subpop.get("absent") else None),
        "sweep": ({"charts": sweep["charts"], "seated": "%s (%s) at K%d, %d cells" % (sweep["seated"]["parent"], ", ".join(sweep["seated"]["cols"]), sweep["seated"]["channel"], sweep["seated"]["cells"]),
                   "refused": len(sweep["refused"]), "occupied_now": sweep["occupancy"]["now"]} if sweep and not sweep.get("absent") else None),
    }
    _PBLOCK[key] = (summary, full)
    return summary, full


def _git_head():
    try:
        out = subprocess.run(["git", "rev-parse", "--short=12", "HEAD"],
                             cwd=REPO, capture_output=True, text=True,
                             check=True)
        return out.stdout.strip()
    except Exception:  # noqa: BLE001 -- provenance is best effort
        return None


def _filled_rows_md5():
    """The md5 of the 3,504 rows as the equation gives them now, for the file on disk to match."""
    F = _tool_module("fill119", os.path.join(TOOLS, "fill119.py"))
    return hashlib.md5(F.text(F.filled(F.mirror()[1])).encode("utf-8")).hexdigest()


def sources():
    """Every file a number on the site comes from, with the md5 the store
    records for it and the md5 measured now. A mismatch is reported, not
    repaired."""
    out = []
    for member in ("LW1-ground.py", "tower-2.py"):
        row = _member_row(member)
        path = os.path.join(populate.MEMBERS, member)
        out.append({
            "file": {"LW1-ground.py": "the observed configurations table",
                     "tower-2.py": "the tower"}[member],
            "role": {"LW1-ground.py": "observed ground configurations, "
                                      "Z = 1 to 108 (NIST ASD 5.12)",
                     "tower-2.py": "the tower above Λ₈"}[member],
            "md5_recorded": row["md5"] if row else None,
            "md5_measured": _md5(path) if os.path.exists(path) else None,
        })
    row = _manifest_row("COORDINATES-2_13.csv")
    out.append({
        "file": "COORDINATES-2.13 (csv)",
        "role": "the spectra index: (Z, charge, ℓ, mult) → a channel",
        "md5_recorded": row["md5"] if row else None,
        "md5_measured": (_md5(populate.DEFAULT_SPECTRA)
                         if os.path.exists(populate.DEFAULT_SPECTRA) else None),
        "drive_modified": row["drive_modified"] if row else None,
    })
    out.append({
        "file": "the rows of elements 119 and 120, filled",
        "role": "the 3,504 rows the spectra index was built with a bare 0 in, filled by its own equation and "
                "bound on 2026-12-27; the recorded md5 is of what the equation gives at build",
        "md5_recorded": _filled_rows_md5(),
        "md5_measured": _md5(populate.FILLED_119_120) if os.path.exists(populate.FILLED_119_120) else None,
    })
    # the record's own configuration table, which an element's Lambda cells are built on
    rel = os.path.relpath(populate.RECORD_CONFIGS, REPO)
    rec_md5 = None
    with open(os.path.join(REPO, "extracted", "LEDGER.tsv"), encoding="utf-8") as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            if r["target_path"] == rel and r["disposition"] == "EXTRACTED":
                rec_md5 = r["md5"]
    out.append({
        "file": "the record's ground configurations (118 elements)",
        "role": "the configurations an element's \u039b cells are built on, as the record builds them",
        "md5_recorded": rec_md5,
        "md5_measured": _md5(populate.RECORD_CONFIGS) if os.path.exists(populate.RECORD_CONFIGS) else None,
    })
    for s in out:
        s["ok"] = (s["md5_recorded"] is not None
                   and s["md5_recorded"] == s["md5_measured"])
    return out


# ---------------------------------------------------------------------------
# the instruments, verbatim, and their status
# ---------------------------------------------------------------------------

# Each entry: (name, function, file, status, where it comes from). The status
# is the one docs/POPULATE.md and docs/CYPHER.md give the quantity the function
# returns; the source sentence names the register or section. The browser-side
# solvers show this source beside their result and re-derive nothing from it.
INSTRUMENTS = [
    ("channel_delta", populate.channel_delta, "tools/populate.py", populate.PINNED,
     "the channel equation, final form; its p = 0 branch "
     "carries the RECOVERED collapse ramp C(Z)"),
    ("collapse_C", populate.collapse_C, "tools/populate.py", populate.RECOVERED,
     "C(Z, l), the collapse coordinate, inverted out of COORDINATES-2.13's "
     "computed column; no source states its form"),
    ("pauli_bound", populate.pauli_bound, "tools/populate.py", populate.PINNED,
     "B = min(p, n0 - l - 1), the Pauli bound"),
    ("core_p", populate.core_p, "tools/populate.py", populate.PINNED,
     "p, the core's orbital count at this l, from the observed ground "
     "configuration of the core"),
    ("n0_of", populate.n0_of, "tools/populate.py", populate.RECOVERED,
     "n0, the first entirely unoccupied n at this l; the source names the "
     "term but not the reading, and the reading reproduces every integer B "
     "of the spectra index on the table it was built on"),
    ("lambda_constraints", populate.lambda_constraints, "tools/populate.py",
     populate.PINNED, "the seven constraints on Lambda_8, of four origins"),
    ("caps_needed", populate.caps_needed, "tools/populate.py", populate.PINNED,
     "the caps a Lambda_8 cell needs, read against the standing "
     "(n, e, l, k, f) = (3, 3, 1, 3, 1); the cell it is applied to is the "
     "RECONSTRUCTED ionisation-ladder mapping and carries its own status"),
    ("within_caps", populate.within_caps, "tools/populate.py", populate.PINNED,
     "the standing caps; a cell outside them is reported OUTSIDE, "
     "never truncated"),
    ("op_order", cypher.op_order, "tools/cypher.py", cypher.PINNED,
     "R, the order operator: a cell is admitted when every cell below it on "
     "every axis is held"),
]


PUBLIC_AXIS_SOURCES = {
    "symbol": "NIST ASD 5.12, through the observed configurations table",
    "capacity": "2(2l+1), Pauli exclusion",
    "n+l": "the Madelung/Janet coordinate",
    "period": "the drawn eighteen-column layout",
    "p": "the core's orbital count at this l, from the Pauli bound's definition",
    "B": "min(p, n0-l-1), the Pauli bound",
    "delta equation": "the channel equation, final form",
    "C(Z)": "the collapse coordinate, inverted out of COORDINATES-2.13's computed column; see collapse_C",
    "caps": "the standing caps (n,e,l,k,f) = (3,3,1,3,1)",
    "series limit": "the measured ionisation limit, read as printed or fitted from the series, never computed; none where not held",
}


def instruments():
    """Verbatim source of every instrument the browser-side solvers mirror,
    via inspect.getsource, so the page can show the Python beside its own
    result and a reader can diff the two."""
    out = {}
    for name, fn, rel, status, source in INSTRUMENTS:
        lines, start = inspect.getsourcelines(fn)
        out[name] = {"python": redact_source("".join(lines)), "file": rel, "line": start,
                     "status": status, "source": source}
    return out


def _equation_form():
    """The two branches as text, exactly as populate.channel_delta's docstring
    states them -- read out of the docstring, not typed here."""
    doc = inspect.getdoc(populate.channel_delta) or ""
    return [ln.strip() for ln in doc.splitlines() if ln.strip().startswith("delta =")]


# ---------------------------------------------------------------------------
# fixtures -- what the browser-side solvers must reproduce
# ---------------------------------------------------------------------------

def equation_figures(spectra, grades=("measured",), table="observed"):
    """What populate.equation_report computes, returned rather than printed:
    the same rows, the same skips, the same rms, R2 and median |error| and the
    same per-l breakdown. The selftest holds this against the instrument's own
    printed line, so the two cannot drift apart silently."""
    rows = [r for r in spectra.rows if r["grade"] in grades]
    res, skipped = [], 0
    for r in rows:
        Z, c, l = int(r["Z"]), int(r["charge"]), int(r["l"])
        if (Z - c) >= 1 and (Z - c) not in populate.LW1.GROUND:
            skipped += 1
            continue
        eq = populate.channel_delta(Z, c, l, table)
        if eq is None:
            skipped += 1
            continue
        res.append((float(r["delta"]) - eq, float(r["delta"]), l))
    if not res:
        return None
    n = len(res)
    rms = math.sqrt(sum(d * d for d, _v, _l in res) / n)
    mean = sum(v for _d, v, _l in res) / n
    ss_tot = sum((v - mean) ** 2 for _d, v, _l in res)
    ss_res = sum(d * d for d, _v, _l in res)
    r2 = 1 - ss_res / ss_tot if ss_tot else None
    med = sorted(abs(d) for d, _v, _l in res)[n // 2]
    by_l = []
    for l in sorted({x[2] for x in res}):
        sub = [d for d, _v, ll in res if ll == l]
        by_l.append({"l": l, "n": len(sub),
                     "rms": math.sqrt(sum(d * d for d in sub) / len(sub))})
    return {"grades": list(grades), "table": table, "channels": n,
            "skipped": skipped, "rms": rms, "R2": r2,
            "median_abs_error": med, "by_l": by_l,
            "status": populate.PINNED,
            "note": "populate.equation_report over COORDINATES-2.13's measured "
                    "rows; the equation's published fit (rms 0.1610, R2 0.9741) was "
                    "made on a different sample of 284 channels, so the figures are "
                    "not expected to match it exactly"}


def _decoded_closure(name, coords, cells):
    """R over a set of cells, decoded back from cypher.Index's ordinal codes
    the way populate.layout_closure decodes the periodic layout."""
    ix = cypher.Index(name, coords, cells)
    admitted, _note = cypher.op_order(ix, {})

    def decode(c):
        return tuple(ix.decode[i][v] for i, v in enumerate(c))

    return {decode(c) for c in ix.cells}, {decode(c) for c in admitted}, ix.box


def janet_closure():
    """R over the distinct Janet cells of the elements that have one, built
    the way populate.layout_closure builds the periodic one."""
    cells = sorted({tuple(populate.janet_cell(Z)) for Z in populate.LW1.GROUND
                    if populate.janet_cell(Z) is not None})
    return _decoded_closure("Janet (n+l x l), the elements' cells",
                            ["n+l", "l"], cells)


def janet_closure_cypher_fixture():
    """cypher.py's own Janet fixture -- n = 1 to 7, l < min(n, 4) -- which its
    selftest records as cells=22 box=40 E(order)=0. It is not the elements'
    set of cells (that is 19 cells over a box of 32), and the two are kept
    apart rather than one quoted as the other."""
    ix = cypher._janet()
    return _decoded_closure(ix.name, ix.coords,
                            [tuple(ix.decode[i][v] for i, v in enumerate(c))
                             for c in ix.cells])


def l_by_group(g):
    """Transitions.md L368 (READ): l is fully determined by group -- s at 1-2,
    d at 3-12, p at 13-18 -- and non-monotone in g, which is why no envelope
    over (period, group) can refuse the thirty-six."""
    return 0 if g <= 2 else (2 if g <= 12 else 1)


def denied_cell_definitions(denied):
    """Section 6.1.1 names every one of the thirty-six (The_Method_1_6-2.md
    L1555-1570, ruled by Register 448): each is a subshell of the row it sits
    in, read off the group's l, and the hydrogenic bound l <= n-1 (section 7.1)
    splits them -- 1d (10), 1p (5) and 2d (10) forbidden, 25; 3d (10) real but
    deferred by the Madelung order, and period 1 group 2, the slot helium
    vacates, deferred rather than forbidden because l = 0 satisfies the bound
    there, 11. The class is DERIVED from the PINNED bound; the totals are READ
    and the selftest asserts the derivation reproduces them."""
    out = []
    for p, g in denied:
        n, l = p, l_by_group(g)
        letter = "spdf"[l]
        if l > n - 1:
            cls = "forbidden"
            sub = "%d%s" % (n, letter)
            reason = ("forbidden by l <= n-1, the hydrogenic radial solution: "
                      "a %d%s orbital cannot exist" % (n, letter))
        elif (p, g) == (1, 2):
            cls = "deferred"
            sub = "1s, the slot helium vacates"
            reason = ("deferred, not forbidden: l = 0 satisfies l <= n-1 here; "
                      "helium is drawn at group 18, and 1p contributes five "
                      "cells rather than six because of it")
        else:
            cls = "deferred"
            sub = "%d%s" % (n, letter)
            reason = ("real but deferred by the Madelung order: %d%s fills "
                      "after %ds and is drawn in period %d" % (n, letter, n + 1, n + 1))
        out.append({"p": p, "g": g, "n": n, "l": l, "subshell": sub,
                    "class": cls, "reason": reason})
    return out


def helium_placement():
    """Register 448 (READ): E is placement-sensitive -- 36 with helium at
    group 18, 20 with helium at group 2, because phi(group | period <= 1)
    drops from 18 to 2 and the whole first row of gaps disappears; E prices
    the choice at sixteen cells. Both closures are computed here with
    cypher's own R over the ninety cells, helium moved and nothing else."""
    held, admitted = populate.layout_closure()
    if (1, 18) not in held:
        raise RuntimeError("helium is not at (1, 18) in the drawn layout")
    alt = sorted((held - {(1, 18)}) | {(1, 2)})
    h2, a2, _box = _decoded_closure("periodic table, helium at group 2",
                                    ["period", "group"], alt)
    return {
        "status": populate.READ,
        "source": "the author's standing rule on helium's placement",
        "helium_at_18": {"held": len(held), "admitted": len(admitted),
                         "E": len(admitted) - len(held),
                         "denied": [list(c) for c in sorted(admitted - held)]},
        "helium_at_2": {"held": len(h2), "admitted": len(a2),
                        "E": len(a2) - len(h2),
                        "denied": [list(c) for c in sorted(a2 - h2)]},
        "priced": (len(admitted) - len(held)) - (len(a2) - len(h2)),
        "note": "IUPAC draws helium at 18, the left-step and quantum-chemical "
                "case at 2; E prices the choice at sixteen cells, a number that "
                "argument does not have",
    }


def lattice_block(spectra):
    """Lambda_spectra as the record draws it -- Index of Indices Figure 6: element
    across, l into the page, ionisation stage up -- carried compactly for the site's
    whole-index 3-D view. The slab of every element is charge 1..Z by l 0..7 (the
    selftest asserts 58,080 sites = 8 * sum Z), so only the known cells travel:
    every measured or exact row as [Z, charge, l, mult, grade], grade 1 measured
    and 2 exact. The axes are READ from the record's own caption; the drawing is
    DERIVED from the same rows the plane draws, and nothing is computed."""
    known = sorted(([int(r["Z"]), int(r["charge"]), int(r["l"]), int(r["mult"]),
                     1 if r["grade"] == "measured" else 2]
                    for r in spectra.rows if r["grade"] in ("measured", "exact")))
    sites = {(int(r["Z"]), int(r["charge"]), int(r["l"])) for r in spectra.rows}
    zs = sorted({int(r["Z"]) for r in spectra.rows})
    return {
        "index": "Lambda_spectra as a lattice: element across, l into the page, "
                 "ionisation stage up",
        "axes": {"x": "Z, the element", "y": "charge, the ionisation stage (1 is neutral)",
                 "z": "l, the channel (0 to 7: s p d f g h i k)"},
        "status": populate.READ,
        "source": "the author's own three-dimensional drawing of the index (element "
                  "across, l into the page, ionisation stage up; the Löwdin paper's "
                  "Figure 1(b) draws the same solid), whose renderer used cubes of "
                  "edge 0.86 for a known cell and 0.30 for an unmeasured one",
        "drawing": populate.DERIVED,
        "slab": "every element's slab is charge 1..Z by l 0..7; a site holds one cell "
                "per multiplicity, side by side",
        "sites": len(sites),
        "Z_max": zs[-1],
        "known": known,
        "counts": {"measured": sum(1 for k in known if k[4] == 1),
                   "exact": sum(1 for k in known if k[4] == 2),
                   "known_sites": len({(k[0], k[1], k[2]) for k in known})},
        "cube": {"known": 0.86, "faint": 0.30,
                 "note": "the archived renderer's own edge lengths; a known cell is a "
                         "full cube, an unmeasured one a faint small cube"},
    }


# ---------------------------------------------------------------------------
# particles -- what the corpus itself says of the binders and particles beyond the
# electron, every value parsed out of the passage that states it, never typed here
# ---------------------------------------------------------------------------

MEMBERS = os.path.join(REPO, "method", "members")
PAPERS = os.path.join(REPO, "papers")
MUCF_PY = os.path.join(TOOLS, "mucf.py")
COLLECTOR_PY = os.path.join(TOOLS, "collector.py")
PROSE_ONLY = os.path.join(REPO, "PROSE-ONLY.tsv")


def _lines(rel):
    with open(os.path.join(REPO, rel), encoding="utf-8") as fh:
        return fh.read().splitlines()


def _find(rel, pattern, flags=0):
    """The first passage of `rel` matching `pattern`: (line number, match, text).
    The file is searched flowed -- line breaks read as spaces, so a sentence the
    member wraps still matches -- and the line reported is the one the match
    starts on; the text is that line and the next where the match runs on. A
    passage the corpus no longer states is a build failure, not a silent
    default."""
    lines = _lines(rel)
    text = "\n".join(lines)
    m = re.compile(pattern, flags | re.MULTILINE).search(text)
    if m:
        line = text.count("\n", 0, m.start()) + 1
        end_line = text.count("\n", 0, m.end()) + 1
        return line, m, " ".join(ln.strip() for ln in lines[line - 1:end_line])
    # flowed: each line stripped of its indent and joined by one space, with the
    # offset at which each line starts so the match maps back to a line number
    starts, parts, pos = [], [], 0
    for ln in lines:
        t = ln.strip()
        starts.append(pos)
        parts.append(t)
        pos += len(t) + 1
    flowed = " ".join(parts)
    m = re.compile(pattern, flags).search(flowed)
    if not m:
        raise RuntimeError("%s: no passage matches %r" % (rel, pattern))
    line = bisect.bisect_right(starts, m.start())
    end_line = bisect.bisect_right(starts, max(m.start(), m.end() - 1))
    return line, m, " ".join(parts[line - 1:end_line])


def _plain(text):
    """A passage as prose: the members' markdown emphasis, blockquote marks and
    list numbers dropped, the words untouched."""
    t = re.sub(r"\*\*(.+?)\*\*", r"\1", text)
    t = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"\1", t)
    t = re.sub(r"^(?:>\s*)+", "", t)
    t = re.sub(r"^\d+\.\s+", "", t)
    return t.replace("**", "").strip()


def _site(rel, line, quote=None):
    d = {"file": rel, "line": line}
    if quote is not None:
        q = _plain(quote)
        d["quote"] = q if len(q) <= 600 else q[:597] + "..."
    return d


def _tool_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _mucf_status_table():
    """mucf.py's own header table 'INPUTS AND THEIR STATUS -- never flattened',
    read out of the file: name, value, status, note."""
    out = []
    rx = re.compile(r"^\s{4}(\w+)?\s*=?\s*(.+?)\s{2,}(MEASURED|PINNED|PROJECTED|EXTRAPOLATED|PROSE-ONLY)\s+(.*)$")
    name = None
    for ln in _lines("tools/mucf.py"):
        m = rx.match(ln)
        if not m:
            continue
        if m.group(1):
            name = m.group(1)
        out.append({"name": name, "value": m.group(2).strip(), "status": m.group(3),
                    "note": m.group(4).strip()})
    if len(out) < 10:
        raise RuntimeError("mucf.py: the status table was not found (%d rows)" % len(out))
    return out


def _prose_only(ids):
    out = []
    with open(PROSE_ONLY, encoding="utf-8", newline="") as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            if r["id"] in ids:
                q = _plain(r["quote"].strip())
                out.append({"id": r["id"], "category": r["category"], "label": r["label"],
                            "quote": q if len(q) <= 700 else q[:697] + "...",
                            "confidence": r["confidence"], "status": "PROSE-ONLY"})
    found = {r["id"] for r in out}
    missing = [i for i in ids if i not in found]
    if missing:
        raise RuntimeError("PROSE-ONLY.tsv: rows missing: %s" % ", ".join(missing))
    order = {i: k for k, i in enumerate(ids)}
    return sorted(out, key=lambda r: order[r["id"]])


def _absent_terms(terms):
    """Which particle names occur nowhere in method/members or papers/ -- the
    corpus, not the repository's own documentation of this site, which names
    the absences -- counted at build (DERIVED), so 'absent' is measured and
    never assumed."""
    files = []
    for d in (MEMBERS, PAPERS):
        files += [os.path.join(d, f) for f in sorted(os.listdir(d)) if f.endswith(".md")]
    out = {}
    for t in terms:
        rx = re.compile(r"\b" + re.escape(t) + r"s?\b", re.IGNORECASE)
        n, first = 0, None
        for f in files:
            with open(f, encoding="utf-8") as fh:
                for i, ln in enumerate(fh, 1):
                    if rx.search(ln):
                        n += 1
                        if first is None:
                            first = _site(os.path.relpath(f, REPO), i, ln.strip()[:200])
        out[t] = {"occurrences": n, "first": first}
    return out


def particles_block():
    paper = "papers/Muon_Catalysed_Fusion_v1.1.md"
    main = "method/members/The_Method_1_6-2.md"
    reg = "method/members/The_Method_1_6___The_Register-2.md"
    mc = "method/members/The_Method_1_6___Mathematical_Compendium-2.md"
    pc = "method/members/The_Method_1_6___The_Physics_Compendium-2.md"
    partk = "recovered/structural-results.md"
    ch14f = "recovered/READ-ch14f.md"

    # -- the muon paper: the window, its occupants, the exclusions, the frame
    ln_w, m_w, q_w = _find(paper, r"The structural window is \[(\d+), (\d+)\] mₑ")
    window = [int(m_w.group(1)), int(m_w.group(2))]
    ln_o, m_o, q_o = _find(paper, r"the muon \((\d+) mₑ\) and the pion \((\d+) mₑ\)")
    ln_i, m_i, q_i = _find(paper, r"interior to the window by ([\d.]+)× and ([\d.]+)×")
    ln_mb, _, q_mb = _find(paper, r"occupies \*\*the same cell\*\* as its electronic twin")
    ln_fr, _, q_fr = _find(paper, r"The lattice supplies the frame; it does not supply")
    ln_b, _, q_b = _find(paper, r"\*\*A binder\*\* — negatively charged, leptonic")
    ln_st, _, q_st = _find(paper, r"It is not a member of either live bundle")
    ln_re, _, q_re = _find(paper, r"\*\*Reclassified in v1\.1:\*\* E_μ = 5 GeV per muon")
    ln_ex, _, _ = _find(paper, r"^## 6\. What the definition excludes")
    excl = []
    for i, ln in enumerate(_lines(paper)[ln_ex:], ln_ex + 1):
        m = re.match(r"^\| (.+?) \| (.+?) \|$", ln)
        if m and not m.group(1).startswith("excluded") and not m.group(1).startswith("---"):
            excl.append({"excluded": m.group(1).replace("**", ""), "grounds": m.group(2).replace("**", ""), "line": i})
        elif excl and not ln.startswith("|"):
            break
    if len(excl) < 8:
        raise RuntimeError("%s: the exclusion table was not parsed (%d rows)" % (paper, len(excl)))

    # -- the main volume: the bracket with one occupant, the antiprotonic-helium cell
    ln_n, m_n, q_n = _find(main, r"Recomputed here: N_states of ([\d.]+), ([\d.]+) and ([\d.]+) for electron, muon and tau")
    ln_br, _, q_br = _find(main, r"\*\*A bracket with one occupant is a derivation\.\*\*")
    ln_ah, m_ah, q_ah = _find(main, r"Antiprotonic helium, cell \((\d+),(\d+)\):")
    ln_r1, m_r1, _ = _find(main, r"\| measured directly \| ([\d,]+\.\d) ± ([\d.]+) MHz \|")
    ln_r2, m_r2, _ = _find(main, r"\| two-photon minus a different single-photon \| ([\d,]+\.\d) ± ([\d.]+) MHz \|")
    ln_ag, m_ag, q_ag = _find(main, r"\*\*Agreement at ([\d.]+)σ, with no shared measurement\.\*\*")

    # -- the register: the dimensional obstruction
    ln_do, _, q_do = _find(reg, r"THE DIMENSIONAL OBSTRUCTION: THE LATTICE PRODUCES PURE NUMBERS")
    q_do = q_do.split("Deuteron")[0].strip()

    # -- the photon: the one cell R restores, and the claim that is false
    ln_ph, _, ln_text = _find(mc, r"the photon's unit of angular momentum")
    q_ph = re.search(r"The defect is E = 1.*?the photon's odd parity\.", ln_text).group(0)
    ln_ph2, _, ln_text2 = _find(mc, r"the claim is false")
    q_ph2 = re.search(r"[^.]*the claim is false[^.]*\.", ln_text2).group(0).strip()

    # -- the constants register, Lambda_phys: every heading of the form '### name -- `value`'
    consts = []
    for i, ln in enumerate(_lines(pc), 1):
        m = re.match(r"^### (.+?) — `(.+?)`(.*)$", ln)
        if m:
            consts.append({"name": m.group(1).strip(), "value": m.group(2).strip(),
                           "note": m.group(3).strip(" ,"), "line": i,
                           "withdrawn": "WITHDRAWN" in m.group(3)})
    if len(consts) != 27:
        raise RuntimeError("%s: expected 27 constants, parsed %d" % (pc, len(consts)))

    # -- PART K, antimatter and exotic atoms (recovered, unbundled)
    ln_cpt, _, q_cpt = _find(partk, r"\*\*Λ is CPT-invariant\.\*\*")
    ln_alpha, m_alpha, _ = _find(partk, r"ALPHA measures antihydrogen 1S–2S agreeing with\s*$|agreeing with")
    q_alpha_ln = _find(partk, r"hydrogen at (2 × 10⁻¹²)")
    ln_rm, _, q_rm = _find(partk, r"\*\*The real second axis is reduced mass\*\*")
    exotic = []
    for i, ln in enumerate(_lines(partk), 1):
        m = re.match(r"^\| (positronium|hydrogen, antihydrogen|muonic hydrogen|antiprotonic helium) \| ([\d.,]+) \| ([\d.]+) \|$", ln)
        if m:
            exotic.append({"system": m.group(1), "mu_over_me": float(m.group(2).replace(",", "")),
                           "radius_A": float(m.group(3)), "line": i})
    if len(exotic) != 4:
        raise RuntimeError("%s: expected the four exotic systems, parsed %d" % (partk, len(exotic)))
    ln_ab, _, q_ab = _find(partk, r"\*\*Antiprotonic helium is the only antimatter system with")
    ln_nb, _, q_nb = _find(partk, r"\*\*The bracket cannot help antihydrogen\.\*\*")

    # -- the muon mass, pinned nowhere but in a numbered fault
    ln_pdg, m_pdg, q_pdg = _find(ch14f, r"muon (206\.7683) \(PDG\)")
    ln_f, _, q_f = _find(ch14f, r"internal-closure failure, not a wrong value")

    # -- the instruments
    mucf = _tool_module("mucf", MUCF_PY)
    coll = _tool_module("collector", COLLECTOR_PY)
    status_table = _mucf_status_table()
    sticking = {k: {"omega_s": v[0], "status": v[1]} for k, v in mucf.STICKING.items()}
    mucf_consts = {
        "lambda_0": mucf.LAMBDA_0, "lambda_c": mucf.LAMBDA_C, "transfer": list(mucf.TRANSFER),
        "Q_fus_MeV": mucf.Q_FUS_MEV, "E_mu_achieved_GeV": mucf.E_MU_ACHIEVED,
        "E_mu_floor_GeV": mucf.E_MU_FLOOR, "E_mu_delivered_TeV": mucf.E_MU_DELIVERED_TEV,
        "collection_factor": mucf.COLLECTION_FACTOR, "f_work": mucf.F_WORK,
        "f_alpha": mucf.F_ALPHA, "carnot_800": mucf.CARNOT_800,
        "phi_measured_max": mucf.PHI_MEASURED_MAX, "omega_measured_min": mucf.OMEGA_MEASURED_MIN,
        "sticking": sticking, "reservation_j1": mucf.RESERVATION_J1,
    }
    fixtures = {"table_5_1": [{"omega_s": w, "Q": list(row)} for w, row in mucf.TABLE_5_1.items()],
                "phis": [1.2, 2.0, 3.0], "E_mu": 5.0,
                "breakeven_5_1": [{"phi": p, "omega_s": w} for p, w in mucf.BREAKEVEN_5_1.items()],
                "note": "the paper's own Table 5.1 and section 5.1 thresholds, read from tools/mucf.py "
                        "whose selftest asserts them; the 0.234 % row is a recorded divergence (the "
                        "row is computed at the transfer rate 2.7e8 rather than the pinned saturation "
                        "2.6e8) and is NOTED, not repaired"}
    collector = {
        "status": "SOURCED",
        "source": "tools/collector.py; papers/Muon_Collection_Budget_v1.0.md",
        "MuSIC_mu_minus_per_W": [coll.MUSIC_MU_MINUS_PER_W, coll.MUSIC_MU_MINUS_ERR],
        "MuSIC_all_mu_per_W": coll.MUSIC_ALL_MU_PER_W,
        "MuSIC_proton_GeV": coll.MUSIC_PROTON_GEV,
        "Mu2e_stopped_per_p": coll.MU2E_STOPPED_PER_P,
        "COMET_captured_per_p": [coll.COMET_CAPTURED_LO, coll.COMET_CAPTURED_HI],
        "pion_threshold_GeV": coll.PION_THRESHOLD_GEV,
        "paper_assumed_GeV": coll.PAPER_ASSUMED_GEV,
        "work_breakeven_GeV": coll.WORK_BREAKEVEN_GEV,
        "heat_breakeven_GeV": coll.HEAT_BREAKEVEN_GEV,
        "arxiv": {"MuSIC": "1610.07850", "Mu2e": "1211.7019", "COMET": "1812.09018"},
    }
    for key, aid in collector["arxiv"].items():
        _find("papers/Muon_Collection_Budget_v1.0.md", r"arXiv:" + re.escape(aid))

    prose = _prose_only(["PO-0896", "PO-0893", "PO-0415", "PO-0341", "PO-0897", "PO-0898",
                         "PO-0411", "PO-0412", "PO-0279", "PO-0682"])
    absent = _absent_terms(["neutrino", "gluon", "Higgs", "muonium", "protonium", "kaon", "positronium"])

    return {
        "status_note": "every figure below is READ from the passage that states it, parsed at build; "
                       "an instrument's figures carry the instrument's own status vocabulary "
                       "(MEASURED / PINNED / PROJECTED / EXTRAPOLATED / PROSE-ONLY, and REFUSED below "
                       "the kinematic floor); a PROSE-ONLY row is held in the chat export and in no "
                       "file; ABSENT is counted, not assumed. Nothing here is a lattice figure: the "
                       "lattice carries configuration, not scale.",
        "scope": [
            {"name": "the lattice carries no scale", "status": populate.READ,
             "site": _site(paper, ln_mb, q_mb)},
            {"name": "the lattice supplies the frame, not the rates", "status": populate.READ,
             "site": _site(paper, ln_fr, q_fr)},
            {"name": "the dimensional obstruction", "status": populate.READ,
             "site": _site(reg, ln_do, q_do)},
            {"name": "the paper is not a member of either bundle (docket C-8 open)", "status": populate.READ,
             "site": _site(paper, ln_st, q_st)},
        ],
        "window": {"m_e": window, "status": populate.READ, "site": _site(paper, ln_w, q_w),
                   "occupants": {"muon": int(m_o.group(1)), "pion": int(m_o.group(2)), "site": _site(paper, ln_o, q_o)},
                   "interior": {"below": float(m_i.group(1)), "above": float(m_i.group(2)), "site": _site(paper, ln_i, q_i)},
                   "N_states": {"electron": float(m_n.group(1)), "muon": float(m_n.group(2)), "tau": float(m_n.group(3)),
                                "status": populate.READ, "site": _site(main, ln_n, q_n)},
                   "bracket": _site(main, ln_br, q_br)},
        "binder": _site(paper, ln_b, q_b),
        "exclusions": {"status": populate.READ, "file": paper, "rows": excl},
        "muon": {
            "mass_m_e": {"printed": int(m_o.group(1)), "PDG": float(m_pdg.group(1)), "status": populate.READ,
                         "site": _site(ch14f, ln_pdg, q_pdg), "fault": "14f-04",
                         "fault_note": _site(ch14f, ln_f, q_f)},
            "instrument": {"file": "tools/mucf.py", "status_table": status_table,
                           "constants": mucf_consts, "fixtures": fixtures,
                           "reclassified": _site(paper, ln_re, q_re)},
            "collection": collector,
        },
        "antimatter": {
            "status": populate.RECOVERED,
            "note": "PART K of recovered/structural-results.md -- recovered from the chat export, "
                    "not a member of either bundle, with no instrument",
            "cpt": _site(partk, ln_cpt, q_cpt),
            "alpha": {"value": q_alpha_ln[1].group(1), "site": _site(partk, q_alpha_ln[0], q_alpha_ln[2])},
            "reduced_mass": {"site": _site(partk, ln_rm, q_rm), "systems": exotic},
            "antihydrogen": _site(partk, ln_nb, q_nb),
            "antiprotonic_only": _site(partk, ln_ab, q_ab),
        },
        "antiprotonic_helium": {
            "status": populate.READ,
            "cell": [int(m_ah.group(1)), int(m_ah.group(2))], "site": _site(main, ln_ah, q_ah),
            "routes": [{"route": "measured directly", "MHz": m_r1.group(1), "pm": float(m_r1.group(2)), "line": ln_r1},
                       {"route": "two-photon minus a different single-photon", "MHz": m_r2.group(1), "pm": float(m_r2.group(2)), "line": ln_r2}],
            "agreement_sigma": float(m_ag.group(1)), "agreement_site": _site(main, ln_ag, q_ag),
            "scope": "PO-0279: enters as a scope statement, not as cells",
        },
        "photon": {"status": populate.READ, "E": 1,
                   "site": _site(mc, ln_ph, q_ph), "claim": _site(mc, ln_ph2, q_ph2)},
        "constants": {"status": populate.PINNED, "file": pc, "count": len(consts), "rows": consts,
                      "note": "Lambda_phys, the 27 declared parameters of the Physics Compendium, each "
                              "with kind, value, domain and provenance in the record; one is WITHDRAWN "
                              "and stays listed as such"},
        "prose_only": prose,
        "absent": {"status": populate.DERIVED, "terms": absent,
                   "note": "occurrences counted over method/members and papers/ at build; a "
                           "term with none is absent from the corpus, not a cell of it"},
    }


MUCF_INSTRUMENTS = [
    ("mucf_cycles", "cycles", "N, catalytic cycles per muon (paper section 5.1)"),
    ("mucf_gain", "gain", "Q, raw energy out over muon production cost in"),
    ("mucf_e_mu_for", "e_mu_for", "the muon production cost at which Q reaches a target, GeV"),
    ("mucf_e_mu_for_work", "e_mu_for_work", "E_mu at which WORK out reaches the target; only f_work of the fusion heat is convertible"),
    ("mucf_status_of", "status_of", "the weakest status among the inputs, with the reason; REFUSED below the kinematic floor"),
    ("mucf_band", "band", "Q across the transfer-rate uncertainty"),
    ("mucf_muons_for", "muons_for", "the muon rate a fusion power needs"),
]


def mucf_instruments():
    mod = _tool_module("mucf", MUCF_PY)
    out = {}
    for name, fn_name, source in MUCF_INSTRUMENTS:
        lines, start = inspect.getsourcelines(getattr(mod, fn_name))
        out[name] = {"python": redact_source("".join(lines)), "file": "tools/mucf.py", "line": start,
                     "status": populate.PINNED,
                     "source": source + " -- the paper's own model, computed for it (PINNED); "
                                        "each result carries the weakest status of its inputs in "
                                        "mucf.py's vocabulary: MEASURED, PINNED, PROJECTED, "
                                        "EXTRAPOLATED, PROSE-ONLY, and REFUSED below the floor"}
    return out


# ---------------------------------------------------------------------------
# references -- every outward identifier the corpus prints, with the line that cites it
# ---------------------------------------------------------------------------

ARXIV_NEW = re.compile(r"arXiv[: ]?(\d{4}\.\d{4,5})(?:v\d+)?", re.IGNORECASE)
ARXIV_OLD = re.compile(r"\b((?:hep-th|hep-ph|hep-ex|hep-lat|math-ph|alg-geom|physics|quant-ph|cond-mat|astro-ph|nucl-th|nucl-ex|gr-qc|math|cs)(?:\.[A-Za-z]{2})?/\d{7})(?:v\d+)?\b")
# the inline linker's form: not after "/", so an id inside a URL or a Markdown link's target is left to that link
_ARXIV_OLD_INLINE = re.compile(r"(?<![/\w])" + ARXIV_OLD.pattern)
# a DOI may carry a balanced parenthesised group (Springer's JHEP DOIs, 10.1007/JHEP02(2016)020): a ")"
# outside such a group closes the sentence and is not matched, so a matched ")" is the DOI's own
DOI_RX = re.compile(r"\b(10\.\d{4,9}/(?:[^\s\"'<>,;()\]]|\([^\s()<>\"',;\]]*\))+)")
URL_RX = re.compile(r"https?://[^\s)\]>\"']+")


def references_block():
    files = []
    for d, tag in ((MEMBERS, "method/members"), (PAPERS, "papers")):
        files += [(os.path.join(d, f), tag + "/" + f) for f in sorted(os.listdir(d)) if f.endswith(".md")]
    arxiv, doi, urls = {}, {}, {}

    def add(store, key, rel, i, ln):
        # the identifier is public; the line that cites it is quoted only
        # from a paper the author has released to the site
        e = store.setdefault(key, {"id": key, "cites": []})
        e["n"] = e.get("n", 0) + 1
        paper = PUBLIC_PAPERS.get(os.path.basename(rel))
        if paper is None:
            return
        text = _plain(ln.strip())
        if len(text) > 320:
            text = text[:317] + "..."
        if len(e["cites"]) < 6:
            e["cites"].append({"paper": paper, "text": text})

    for path, rel in files:
        with open(path, encoding="utf-8") as fh:
            for i, ln in enumerate(fh, 1):
                for m in ARXIV_NEW.finditer(ln):
                    add(arxiv, m.group(1), rel, i, ln)
                for m in ARXIV_OLD.finditer(ln):
                    add(arxiv, m.group(1), rel, i, ln)
                for m in DOI_RX.finditer(ln):
                    add(doi, m.group(1).rstrip("."), rel, i, ln)
                for m in URL_RX.finditer(ln):
                    u = m.group(0).rstrip(".),;")
                    if "doi.org/" in u or "arxiv.org/" in u:
                        continue
                    add(urls, u, rel, i, ln)
    for e in arxiv.values():
        e["url"] = "https://arxiv.org/abs/" + e["id"]
    for e in doi.values():
        e["url"] = "https://doi.org/" + e["id"]
    for e in urls.values():
        e["url"] = e["id"]
    # the one data source the index links itself, and the spectra compilations by species
    _find("method/members/The_Method_1_6-2.md", r"https://physics\.nist\.gov/asd")
    _find("method/members/LW1-ground.py", r"NIST ASD ver\. 5\.12")
    return {
        "note": "identifiers the index's sources cite, found at build by pattern and linked by "
                "construction; a compilation named without an identifier is cited as a string "
                "and not linked, because the target would be invented. A citing line is quoted "
                "only from a paper released to the site.",
        "quoted_from": sorted(PUBLIC_PAPERS.values()),
        "arxiv": sorted(arxiv.values(), key=lambda e: e["id"]),
        "doi": sorted(doi.values(), key=lambda e: e["id"]),
        "urls": sorted(urls.values(), key=lambda e: e["id"]),
        "nist_asd": {"name": "NIST Atomic Spectra Database (ver. 5.12), Kramida, Ralchenko, Reader and NIST ASD Team (2024)",
                     "url": "https://physics.nist.gov/asd", "doi": "10.18434/T4W30F",
                     "doi_url": "https://doi.org/10.18434/T4W30F",
                     "cited_for": ["the observed ground configurations, Z = 1 to 108",
                                   "the measured levels of the spectra index"],
                     "query_not_held": "no query string or URL behind the level tables is stored "
                                       "anywhere; the query itself is NOT HELD -- the database is "
                                       "linkable, the query is not"},
        "spectra_sources": spectra_sources(),
    }


def spectra_sources():
    """Section B.1 of the Spectra Compendium: which compilation each measured
    species' levels were drawn from, parsed from the table as printed."""
    rel = "method/members/The_Method_1_6___Spectra_Compendium-2.md"
    lines = _lines(rel)
    start, _, _ = _find(rel, r"^## B\.1 Sources")
    rows = []
    for i in range(start, len(lines)):
        ln = lines[i]
        if i > start and (ln.startswith("##") or ln.strip().startswith("**Additional")):
            break
        if not ln.startswith("  ") or ln.strip() == "" or ln.strip().startswith("compilation"):
            continue
        name, species = ln[2:30].strip(), ln[30:].strip()
        if name and species:
            rows.append({"compilation": name, "species": species})
        elif name and rows:
            rows[-1]["compilation"] += " " + name
        elif species and rows:
            rows[-1]["species"] += " " + species
    by_species = {}
    for r in rows:
        for sp in [s.strip() for s in r["species"].split(",") if s.strip()]:
            by_species[sp] = {"compilation": r["compilation"],
                              "url": "https://physics.nist.gov/asd" if r["compilation"].startswith("NIST ASD") else None}
    if len(by_species) < 20:
        raise RuntimeError("%s: B.1 parsed %d species, expected about 26" % (rel, len(by_species)))
    return {"source": "the spectra index's own table of compilations by species",
            "rows": rows, "by_species": by_species}


def fixtures(spectra):
    """Numbers the browser-side solver selftests must reproduce, every one
    computed here with populate.py's own functions and none typed in."""
    held, admitted = populate.layout_closure()
    jh, ja, jbox = janet_closure()
    ch, ca, cbox = janet_closure_cypher_fixture()
    collapse = []
    for l, z0 in sorted(populate.COLLAPSE_Z.items()):
        collapse.append({"l": l, "Z0": z0,
                         "rows": [{"Z": Z, "C": populate.collapse_C(Z, l)}
                                  for Z in range(z0 - 4, z0 + 5)]})
    measured = sorted((r for r in spectra.rows if r["grade"] == "measured"),
                      key=lambda r: (int(r["Z"]), int(r["charge"]),
                                     int(r["l"]), int(r["mult"])))
    sample = []
    for r in measured[:12]:
        Z, c, l = int(r["Z"]), int(r["charge"]), int(r["l"])
        Ne = Z - c + 1
        core = Ne - 1
        sample.append({
            "Z": Z, "charge": c, "l": l, "mult": int(r["mult"]),
            "delta": float(r["delta"]),
            "p": populate.core_p(core, l) if core >= 1 else 0,
            "Ne": Ne, "C": populate.collapse_C(Z, l),
            "delta_equation": populate.channel_delta(Z, c, l),
        })
    return {
        "note": "computed at build with tools/populate.py's own functions, "
                "never typed in; a browser-side solver that cannot reproduce "
                "these must say so rather than print a result",
        "equation_report": equation_figures(spectra),
        "closure": {
            "operator": "cypher.op_order, R, the order operator",
            "status": populate.PINNED,
            "periodic": {"held": len(held), "admitted": len(admitted),
                         "E": len(admitted) - len(held),
                         "index": "periodic table (period x group), the ninety "
                                  "main-table cells"},
            "helium_at_2": dict(helium_placement()["helium_at_2"],
                                index="the ninety cells with helium moved to "
                                      "(1, 2); the author's rule records E = 20"),
            "janet": {"held": len(jh), "admitted": len(ja),
                      "E": len(ja) - len(jh), "box": jbox,
                      "cells": [list(c) for c in sorted(jh)],
                      "index": "Janet (n+l x l): the distinct cells of the 108 "
                               "elements LW1-ground.py carries"},
            "janet_cypher_fixture": {
                "held": len(ch), "admitted": len(ca), "E": len(ca) - len(ch),
                "box": cbox,
                "index": "cypher.py's own Janet fixture, n = 1 to 7 and "
                         "l < min(n, 4); its selftest records cells=22 box=40 "
                         "E(order)=0. Not the elements' cells."},
        },
        "collapse_table": {"status": populate.RECOVERED,
                           "form": "C(Z, l) = clamp(0.5 + (Z - Z0(l)) / 8, 0, 1)",
                           "by_l": collapse},
        "hydrogenic_zero": {"Z": 1, "charge": 1, "l": 0,
                            "delta_equation": populate.channel_delta(1, 1, 0),
                            "status": populate.PINNED,
                            "source": "the one-electron identity: at Ne = 1 the (Ne-1)/Ne "
                                      "factor vanishes identically"},
        "pauli": {"status": populate.PINNED,
                  "source": "the Pauli bound's definition; populate.selftest's own pair",
                  "rows": [{"label": "He I ns", "Z": 2, "charge": 1, "l": 0,
                            "B": populate.pauli_bound(2, 1, 0)},
                           {"label": "Be I ns", "Z": 4, "charge": 1, "l": 0,
                            "B": populate.pauli_bound(4, 1, 0)}]},
        "coefficient_roundtrip_sample": {
            "statuses": {"delta": populate.READ, "p": populate.PINNED,
                         "Ne": populate.DERIVED, "C": populate.RECOVERED,
                         "delta_equation": populate.PINNED},
            "note": "the first 12 measured rows of COORDINATES-2.13 in "
                    "(Z, charge, l, mult) order",
            "rows": sample},
    }


# ---------------------------------------------------------------------------
# the export
# ---------------------------------------------------------------------------

def _compact(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":"),
                      allow_nan=False)


def wrap_element(Z, body):
    """The element file: the protocol wrapper around the compact payload."""
    return (ELEMENT_PREFIX % Z).encode("utf-8") + body + WRAP_SUFFIX.encode("utf-8")


def wrap_index(text):
    return INDEX_PREFIX + text + WRAP_SUFFIX


def unwrap(text, Z=None):
    """The JSON payload out of a protocol file, or None if the wrapper is not
    the one this file writes."""
    prefix = INDEX_PREFIX if Z is None else ELEMENT_PREFIX % Z
    if not (text.startswith(prefix) and text.endswith(WRAP_SUFFIX)):
        return None
    return text[len(prefix):-len(WRAP_SUFFIX)]


# What the filled rows of Z = 119 and 120 say of themselves on their plates.
FILLED_ROW = ("a bare 0 in the file as built; filled on 2026-12-27, on the author's decision, by the index's own "
              "channel equation and bound on the aufbau table, which give back every computed row up to Z = 118. "
              "Extrapolated: no nuclide of this element has been made")


def _csv_only_element(Z, spectra):
    """Z = 109 to 120: rows READ from COORDINATES-2.13 and nothing else."""
    chans = {}
    stage_rows = {}
    for r in spectra.channels(Z):
        stage_rows.setdefault(int(r["charge"]), []).append(r)
    for r in spectra.channels(Z):
        c, l, m = int(r["charge"]), int(r["l"]), int(r["mult"])
        ch = chans.setdefault((c, l), {
            "charge": c, "Ne": Z - c + 1, "l": l,
            "subshell_letter": populate.LSYM[l] if l < len(populate.LSYM) else str(l),
            "core_Ne": Z - c, "core_symbol": None, "p": None, "n0": None,
            "B_computed": None, "C_of_Z": None, "delta_equation": None,
            "domain": populate.channel_domain(Z, c, l, stage_rows[c]),
            "measured": [],
        })
        cb = populate.csv_bound(r)
        ch["measured"].append({
            "mult": m, "delta": float(r["delta"]), "grade": r["grade"],
            "witness": r["witness"], "source": r["source"],
            "bound_note": r["bound"], "B_csv": cb,
            "B_csv_reading": populate.csv_B_reading(r), "B_csv_raw": r["B"],
            "B_csv_range": populate.csv_B_range(r), "B_agrees": None,
            "B_csv_is_not_a_bound": cb is None and r.get("B", "") != "",
            "floor_le_B": None, "residual": None,
        })
    return {
        "Z": Z, "symbol": SYMBOLS_ABOVE_108[Z], "shells_as_printed": None,
        "level": None, "electron_count": None, "electron_count_ok": None,
        "configuration": None,
        "period": populate.period_of(Z),
        "group": (populate.group_of(Z) if Z <= 118 else Z - 118),
        "block": None, "block_letter": None, "set_aside": False,
        "janet_cell": None, "outer": None, "closure": None,
        "config_table": None,
        "channels": [chans[k] for k in sorted(chans)],
        "lambda8_cells": populate.element_cells(Z),
        "lambda8": [],
        "populated": False,
        "ground_basis": None,
        "note": "COORDINATES-2.13 rows only; the ground-configuration table stops at Z = 108, "
                "where NIST's neutral ground levels stop",
    }


_NUCLIDES_BY_Z = None


def nuclides_by_element():
    """Each element's nuclides, for the nested view: the rows of the one nuclear table held with
    that proton number, read by the site's isotope instrument (tools/isotopes.py). What the table
    prints is READ; what the instrument derives from the table alone (the mass in u, the binding per
    nucleon, the separation energies) is DERIVED, and the status of every field travels with it.
    Returns {Z: block}; an element the table holds no nuclide of gets an empty block that says so."""
    global _NUCLIDES_BY_Z
    if _NUCLIDES_BY_Z is None:
        IS = _tool_module("isotopes", os.path.join(TOOLS, "isotopes.py"))
        head = {"source": "the 2020 atomic mass evaluation (AME2020), Table I",
                "instrument": "tools/isotopes.py",
                "status": {"A": "READ", "N": "READ", "dm_keV": "READ", "unc_keV": "READ", "quality": "READ",
                           "M_u": "DERIVED", "B_per_A_keV": "DERIVED", "S_n": "DERIVED", "S_p": "DERIVED"},
                "note": "the element's nuclides as the mass table lists them, the neutron number read and the "
                        "quality flag carried (M measured, E estimated from systematics); nothing is inferred "
                        "about stability, spin, parity or half-life, which the table does not print"}
        by = {}
        for m in IS.members():
            x = m["extra"]
            if x["Z"] < 1:
                continue
            by.setdefault(x["Z"], []).append({
                "name": m["name"], "key": m["key"], "A": x["A"], "N": x["N"],
                "dm_keV": x["dm_keV"], "unc_keV": x["unc_keV"], "quality": x["quality"], "M_u": x["M_u"],
                "B_per_A_keV": x["B_per_A_keV"], "S_n": x["S_n"], "S_p": x["S_p"]})
        out = {}
        for Z in range(1, 121):
            rows = sorted(by.get(Z, []), key=lambda r: r["A"])
            out[Z] = dict(head, rows=rows, measured=sum(1 for r in rows if r["quality"] == "M"),
                          **({} if rows else {"empty": "the table holds no nuclide with this proton number"}))
        _NUCLIDES_BY_Z = out
    return _NUCLIDES_BY_Z


def element_record(Z, spectra):
    if Z in populate.LW1.GROUND:
        rec = populate.populate(Z, spectra)
        rec["populated"] = True
        return rec
    return _csv_only_element(Z, spectra)


def _counts(rec):
    meas = [m for ch in rec["channels"] for m in ch["measured"]]
    return {
        "ions": len({ch["charge"] for ch in rec["channels"]}),
        "channels": len(rec["channels"]),
        "rows": len(meas),
        "measured": sum(1 for m in meas if m["grade"] == "measured"),
        "exact": sum(1 for m in meas if m["grade"] == "exact"),
        "computed": sum(1 for m in meas if m["grade"] == "computed"),
        "witnessed": sum(1 for m in meas if m["witness"] == "witnessed"),
        "lambda8_steps": len(rec["lambda8"]),
        "lambda8_cells": (rec.get("lambda8_cells") or {}).get("count", 0),
    }


def build(spectra, out_dir=OUT, write=True, log=print, with_particles=False, warp_root=WARP_ROOT):
    held, admitted = populate.layout_closure()
    relb = relativistic()
    rel_z = {e["Z"] for e in relb["eleven"]}
    walk, walk_rows = walk_block()
    relb["walk"] = walk
    record, record_rows = record_walk_block()
    relb["record"] = record
    relb["repair"] = repair_block(relb, record, walk)
    if record:
        relb["instrument"] = {"held": True,
                              "note": "the record's own instrument, recovered from the project's conversations into lowdin/rt and run here; "
                                      "its tables are shipped and its text is not"}
    record_z = {Z for Z, d in record_rows.items() if d["displaced"].get("chain_cinf")}
    record_paper_z = {Z for Z, d in record_rows.items() if d["displaced"].get("paper")}
    walk_z = {e["Z"] for e in (walk or {}).get("entrants", []) if e["displaced"]}
    walk_lx_z = {e["Z"] for e in ((walk or {}).get("fields", {}).get("lx", {}).get("entrants", [])) if e["displaced"]}
    lim_block = limits(spectra)
    b_column, equation_domain = b_and_domain(spectra)
    lambda8_elements = dict(populate.element_cells_census(), **{
        "status": populate.RECOVERED,
        "rule": "every transition among an element's own occupied subshells: source (n, l) holding "
                "its real k, target (e, f) another subshell of the same atom, q = 1..k moved, "
                "g = 1..min(q, 4f + 2) placed",
        "E": {"with_Z": populate.RECORD_ELEMENT_CELLS["E_with_Z"],
              "without_Z": populate.RECORD_ELEMENT_CELLS["E_without_Z"],
              "note": "the record's figures, reproduced 2026-10-18 by tools/populate.py "
                      "--element-cells-E (minutes, so not recomputed at build)"},
        "configurations": "the record's 118 ground configurations (valence beyond the noble core; "
                          "Z >= 104 predicted); for Z = 1 to 108 every listed subshell carries the "
                          "observed table's occupancy"})
    fig = figure_source()
    figures = []
    if fig and os.path.exists(fig["path"]):
        with open(fig["path"], "rb") as fh:
            blob = fh.read()
        figures.append({"file": "figures/" + FIGURE, "bytes": len(blob),
                        "md5": hashlib.md5(blob).hexdigest(),
                        "md5_recorded": fig["md5_recorded"],
                        "ok": hashlib.md5(blob).hexdigest() == fig["md5_recorded"],
                        "caption": "Figure 5 of the Löwdin paper: the derived "
                                   "table at c = 137 against c -> inf",
                        "status": populate.READ})
        if write:
            os.makedirs(os.path.join(out_dir, "figures"), exist_ok=True)
            with open(os.path.join(out_dir, "figures", FIGURE), "wb") as fh:
                fh.write(blob)
    denied = sorted(admitted - held)
    denied_cells = denied_cell_definitions(denied)
    papers = papers_block(out_dir, write, log, warp_root)
    pindex, _pfull = particle_index_block(warp_root, write, out_dir)
    nuclides = None
    if _pfull and _pfull.get("gravity") and not _pfull["gravity"].get("absent"):
        nuclides = nuclides_block(warp_modules(warp_root)["gravity"], _pfull["gravity"], out_dir, write)
    record_copies = []
    if record:
        if write:
            os.makedirs(os.path.join(out_dir, "lowdin"), exist_ok=True)
        for fn in sorted(os.listdir(LOWDIN_CHAIN)):
            if not (fn.endswith(".jsonl") or fn in ("RUNS.tsv", "CHECK.tsv", "SCORE.tsv")):
                continue
            with open(os.path.join(LOWDIN_CHAIN, fn), "rb") as fh:
                rb = fh.read()
            if write:
                with open(os.path.join(out_dir, "lowdin", fn), "wb") as fh:
                    fh.write(rb)
            record_copies.append({"file": "data/lowdin/" + fn, "bytes": len(rb), "md5": hashlib.md5(rb).hexdigest(),
                                  "what": "the recovered instrument's run: " + ({t["file"]: t["label"] for t in record["tables"].values()}.get(fn) or ("the run table" if fn == "RUNS.tsv" else "the record's scorer over the chain at both settings" if fn == "SCORE.tsv" else "the chain's check against the sealed steps")) + "; RECOVERED"})
    walk_copy = None
    if walk and os.path.exists(WALK_TSV):
        with open(WALK_TSV, "rb") as fh:
            wblob = fh.read()
        if write:
            with open(os.path.join(out_dir, "LOWDIN-WALK.tsv"), "wb") as fh:
                fh.write(wblob)
        walk_copy = {"file": "data/LOWDIN-WALK.tsv", "bytes": len(wblob), "md5": hashlib.md5(wblob).hexdigest(),
                     "what": "the reconstructed walk, 476 rows, RECONSTRUCTED; the table the site reads"}
    layout = []
    manifest = []
    totals = {"rows": 0, "measured": 0, "exact": 0, "computed": 0,
              "witnessed": 0, "populated": 0, "csv_only": 0}
    zs = sorted(set(populate.LW1.GROUND) | set(spectra.by_z))
    if write:
        os.makedirs(os.path.join(out_dir, "elements"), exist_ok=True)
        _remove_json_outputs(out_dir, log)
    for Z in zs:
        rec = element_record(Z, spectra)
        rec["walk"] = walk_rows.get(Z)
        rec["record_walk"] = record_rows.get(Z)
        rec["isotopes"] = nuclides_by_element().get(Z)
        rec = public_obj(rec)
        counts = _counts(rec)
        lim = _limit_counts(rec)
        for k in ("rows", "measured", "exact", "computed", "witnessed"):
            totals[k] += counts[k]
        totals["populated" if rec["populated"] else "csv_only"] += 1
        body = _compact(rec).encode("utf-8")
        blob = wrap_element(Z, body)
        rel = "elements/%d.js" % Z
        if write:
            with open(os.path.join(out_dir, rel), "wb") as fh:
                fh.write(blob)
        manifest.append({"Z": Z, "file": rel, "bytes": len(blob),
                         "md5": hashlib.md5(blob).hexdigest(),
                         "payload_bytes": len(body),
                         "payload_md5": hashlib.md5(body).hexdigest()})
        layout.append({
            "Z": Z, "symbol": rec["symbol"], "name": NAMES.get(Z),
            "period": rec["period"], "group": rec["group"],
            "block": rec["block_letter"], "set_aside": rec["set_aside"],
            "janet": rec["janet_cell"],
            "shells": rec["shells_as_printed"], "level": rec["level"],
            "held": (rec["closure"]["cell_held"] if rec["closure"] else None),
            "populated": rec["populated"],
            "counts": counts,
            "relativistic": Z in (record_z if record else rel_z),
            "paper_eleven": Z in rel_z,
            "walk_displaced": Z in walk_z,
            "walk_lx_displaced": Z in walk_lx_z,
            "record_displaced": Z in record_z,
            "record_paper_displaced": Z in record_paper_z,
            "limits": lim,
        })
        log("  Z=%3d %-3s %7d B  rows %5d  measured %3d" % (
            Z, rec["symbol"], len(blob), counts["rows"], counts["measured"]))

    axes = [{"axis": a, "status": s, "source": PUBLIC_AXIS_SOURCES.get(a, d)} for a, s, d in populate.AXES]
    index = {
        "meta": {
            "title": SITE_TITLE,
            "subtitle": SITE_SUBTITLE,
            "built": _dt.datetime.now(_dt.timezone.utc).isoformat(timespec="seconds"),
            "commit": _git_head(),
            "generator": "tools/webindex.py over tools/populate.py",
            "names_note": "Element names are IUPAC labels for search only; "
                          "they are not a figure of the index, which carries "
                          "symbols.",
            "url": SITE_URL,
            "cite": cite_block(_git_head()),
            "history": _git_history(),
        },
        "papers": papers,
        "downloads": [d for d in [
            {"file": "data/index.js", "what": "the index: layout, closure, lattice, references, instruments, fixtures, manifest"},
            {"file": "data/elements/<Z>.js", "what": "one element's record, every ion and channel, with statuses; md5 per file in the manifest"},
            *paper_downloads(papers),
            {"file": pindex["file"], "bytes": pindex["bytes"], "md5": pindex["md5"], "what": "the particle indexes: 572 members of the PDG 2026 table with their coordinates and statuses, the nuclear band levels, the gravity index and the register"} if pindex else None,
            {"file": nuclides["file"], "bytes": nuclides["bytes"], "md5": nuclides["md5"], "what": "the nuclides of AME2020 Table I with the banked levels, and the CIAAW standard atomic weights and isotopic compositions: what the gravity and builder modes compute over"} if nuclides else None,
            walk_copy,
            *record_copies,
            {"file": "figures/" + FIGURE, "what": "Figure 5 of the Löwdin paper, with its ledger md5"} if figures else None,
        ] if d],
        "sources": sources(),
        "status_legend": STATUS_LEGEND,
        "axes": axes,
        "caps": populate.CAPS,
        "lambda_coords": populate.LAMBDA_COORDS,
        "lambda_meaning": populate.LAMBDA_MEANING,
        "lattice": lattice_block(spectra),
        "particles": particles_block() if with_particles else None,
        "particle_index": pindex,
        "nuclides": nuclides,
        "references": references_block(),
        "closure": {
            "index": "the eighteen-column periodic layout (period × group)",
            "operator": "ℛ, the PINNED order operator (tools/cypher.py)",
            "held": len(held), "admitted": len(admitted),
            "E": len(admitted) - len(held),
            "denied": [list(c) for c in denied],
            "denied_cells": denied_cells,
            "decomposition": {
                "status": populate.READ,
                "source": "the author's standing account of the thirty-six",
                "forbidden": sum(1 for d in denied_cells if d["class"] == "forbidden"),
                "deferred": sum(1 for d in denied_cells if d["class"] == "deferred"),
                "by_subshell": {k: sum(1 for d in denied_cells if d["subshell"] == k)
                                for k in sorted({d["subshell"] for d in denied_cells})},
                "rule": "l by group: s at 1-2, d at 3-12, p at 13-18 (READ); class by "
                        "l <= n-1 (PINNED); the split 25 + 11 is the author's own (READ) "
                        "and the derivation is asserted against it",
            },
            "placement": helium_placement(),
            "set_aside": 28,
        },
        "collapse": {"Z0": populate.COLLAPSE_Z, "width": populate.COLLAPSE_WIDTH,
                     "status": populate.RECOVERED,
                     "form": "C(Z, ℓ) = clamp(0.5 + (Z − Z₀(ℓ)) / 8, 0, 1)"},
        "equation": {"A": populate.A_COEFF, "K": populate.K_COEFF,
                     "H": populate.H_COEFF,
                     "E0": populate.E0, "E1": populate.E1,
                     "form": _equation_form(),
                     "exponent": "e(Ne) = E0 - E1 ln Ne",
                     "status": populate.PINNED,
                     "source": "the channel equation's final form"},
        "instruments": dict(instruments(), **(walk_instruments() if walk else {}),
                            **(mucf_instruments() if with_particles else {}), lowdin_construction={
            "python": None,
            "file": PUBLIC_PAPERS["THE-LOWDIN-SOLUTION-2.md"],
            "status": populate.READ,
            "held": bool(record),
            "source": ("the record's own instrument, recovered into lowdin/rt and run here; its tables are shipped "
                       "under data/lowdin/ and its text is not" if record else
                       "the scalar-relativistic construction is not held; the paper's own statement is shown in its place"),
            "text": "\n\n".join(t for t in [
                relb["statement"], relb["construction"], relb["thorium"]] if t)}),
        "relativistic": relb,
        "limits": lim_block,
        "b_column": b_column,
        "lambda8_elements": lambda8_elements,
        "equation_domain": equation_domain,
        "figures": figures,
        "fixtures": fixtures(spectra),
        "figure_data": {"equation": equation_points(spectra)},
        "caveats": CAVEATS,
        "totals": totals,
        "layout": layout,
        "manifest": manifest,
        "protocol": {
            "index": "data/index.js sets window.__mi.index",
            "element": "data/elements/<Z>.js sets window.__mi.el[Z]",
            "why": "the page opens from a file:// URL on a phone, where fetch() "
                   "of a local file is blocked and a <script src> is not",
            "encoding": "utf-8",
        },
    }
    index = public_obj(index)
    if write:
        text = json.dumps(index, ensure_ascii=False, indent=1, allow_nan=False)
        with open(os.path.join(out_dir, "index.js"), "w", encoding="utf-8") as fh:
            fh.write(wrap_index(text))
    return index


def _remove_json_outputs(out_dir, log=print):
    """The earlier format wrote index.json and elements/<Z>.json. They are
    generated files and the page no longer reads them, so a build clears
    them rather than leaving two copies of the index side by side."""
    gone = 0
    old = [os.path.join(out_dir, "index.json")]
    eldir = os.path.join(out_dir, "elements")
    if os.path.isdir(eldir):
        old += [os.path.join(eldir, f) for f in os.listdir(eldir)
                if f.endswith(".json")]
    for p in old:
        if os.path.exists(p):
            os.remove(p)
            gone += 1
    if gone:
        log("  removed %d .json file(s) of the earlier format" % gone)


# ---------------------------------------------------------------------------
# selftest and verify
# ---------------------------------------------------------------------------

def selftest(warp_root=WARP_ROOT):
    spectra = populate.Spectra(populate.DEFAULT_SPECTRA)
    fails = []
    ran = []

    def check(name, got, want):
        ok = got == want
        ran.append(name)
        print("  %-58s %-14s expected %-14s %s" % (name, got, want, "ok" if ok else "FAIL"))
        if not ok:
            fails.append(name)

    print("webindex selftest")
    index = build(spectra, write=False, log=lambda *_a, **_k: None, warp_root=warp_root)
    # the public guard: no string of the public build cites the unpublished books
    hits = private_strings(index)
    for Z in sorted(set(populate.LW1.GROUND) | set(spectra.by_z)):
        rec = public_obj(element_record(Z, spectra))
        private_strings(rec, "elements/%d" % Z, hits)
    if index["particle_index"] is not None:
        private_strings(particle_index_block(warp_root, write=False)[1], "particles", hits)
    for path, text in hits[:12]:
        print("    private: %s: %s" % (path, text))
    check("public build: no string cites the unpublished books", len(hits), 0)
    check("public build: the particles block is off without --with-particles", index["particles"], None)
    check("public build: the muon balance's instruments are off without --with-particles",
          [n for n in index["instruments"] if n in {m[0] for m in MUCF_INSTRUMENTS}], [])
    full = build(spectra, write=False, log=lambda *_a, **_k: None, with_particles=True, warp_root=warp_root)
    check("with particles: the muon balance's seven instruments follow the walk's",
          [n for n in full["instruments"] if n in {m[0] for m in MUCF_INSTRUMENTS}],
          [n for n, *_ in MUCF_INSTRUMENTS])
    px = index["particle_index"]
    if px is None:
        print("  (the particle indexes are not built: %s holds no research/warp-drive tree; pass --warp-root)" % warp_root)
        check("particle indexes: absent from this build, and the index says so", px, None)
    else:
        _ps, pfull = particle_index_block(warp_root, write=False)
        private_strings(pfull, "particles", hits)
        four = len(px["indexes"]) == 4
        check("particle indexes: " + ("four, in order, the spin-4 mesons last" if four else "three, in order"), [x["id"] for x in px["indexes"]], ["fundamental", "mesons", "baryons"] + (["spin4"] if four else []))
        check("particle indexes: members 30, 250, 292" + (", 10" if four else ""), [x["members"] for x in px["indexes"]], [30, 250, 292] + ([10] if four else []))
        check("particle indexes: charted 30, 242, 278" + (", 10" if four else ""), [x["charted"] for x in px["indexes"]], [30, 242, 278] + ([10] if four else []))
        check("particle indexes: cells 26, 66, 184" + (", 9" if four else ""), [x["cells"] for x in px["indexes"]], [26, 66, 184] + ([9] if four else []))
        check("particle indexes: channels K2, K0, K0" + (", K4" if four else ""), [x["cell"]["channel"] for x in px["indexes"]], [2, 0, 0] + ([4] if four else []))
        check("particle indexes: the accounting identity 6506 = 5880 + 54 + 572", px["accounting"]["identity"], "6506 = 5880 + 54 + 572")
        check("particle indexes: 572 members, 550 charted, 22 unplaced", [px["accounting"][k] for k in ("members", "charted", "unplaced")], [572, 550, 22])
        check("particle indexes: every member row carries a status on every coordinate",
              all(all(c["status"] in STATUS_LEGEND for c in ix["coordinates"]) for ix in pfull["indexes"]), True)
        check("particle indexes: every row of every index is in the file",
              [len(ix["rows"]) for ix in pfull["indexes"]], [30, 250, 292] + ([10] if four else []))
        s4 = next((ix for ix in pfull["indexes"] if ix["id"] == "spin4"), None)
        if s4:
            check("spin-4 mesons: 10 members on 9 cells, cell (4, 5, 3), closed by information and statistics", (s4["members"], s4["cells"], s4["cell"], s4["closers"]), (10, 9, {"channel": 4, "height": 5, "width": 3}, ["information", "statistics"]))
            check("spin-4 mesons: 2J is constant at 8, so the effective arity is 3", (s4["held_constant"]["value"], s4["held_constant"]["constant"], s4["arity"]["effective"]), (8, True, 3))
            check("spin-4 mesons: the channel moves with the status reach, K5 then K4; K5 on the established states", (s4["reach"]["moves"], s4["reach"]["channels_seen"], s4["reach"]["established"]), (True, [4, 5], {"cells": 7, "channel": 5, "note": s4["reach"]["established"]["note"]}))
            check("spin-4 mesons: the two massless rows are charted, and every member is a meson row", (s4["massless"], all(r["extra"]["family"] == "meson" for r in s4["rows"])), (["K(4)(2500)+", "K(4)(2500)-"], True))
            if s4["arity"]["statistics_at_arity_2"].get("absent"):
                check("spin-4 mesons: the freeness sweep cannot run on this tree and the finding is recorded", bool(s4["arity"]["statistics_at_arity_2"]["finding"]), True)
            else:
                check("spin-4 mesons: statistics is free at arity 2, every chart of at least 105", (s4["arity"]["statistics_at_arity_2"]["closes"] == s4["arity"]["statistics_at_arity_2"]["charts"], s4["arity"]["statistics_at_arity_2"]["charts"] >= 105), (True, True))
        nu = pfull.get("nuclear")
        if nu and not nu.get("absent"):
            ni = nu["index"]
            check("nuclear bands: 2,152 members of 2,245 levels on 121 cells, cell (2, 63, 2)", (ni["members"], ni["levels_captured"], ni["cells"], ni["cell"]), (2152, 2245, 121, {"channel": 2, "height": 63, "width": 2}))
            check("nuclear bands: the K2 is the free one, said", (ni["free_channel"]["arity"], ni["free_channel"]["free"]), (2, True))
            check("nuclear bands: three refusals counted apart, 27 + 93 + 6", [ni["refusals"][k] for k in ("bands_no_spin", "levels_no_parity", "levels_no_spin_in_a_band")], [27, 93, 6])
            check("nuclear bands: every superset of (2I, P) is K0", sorted({r["channel"] for r in ni["supersets"]["rows"][1:]}), [0])
            check("nuclear bands: the bands as a sub-population hold 67 cells", ni["bands"]["cells"], 67)
            check("nuclear bands: the capture reproduces the paper's census exactly, 252/123 and 38/27", (nu["capture"]["census"]["exact"], nu["capture"]["census"]["measured"]), (True, {"MR": {"bands": 252, "nuclei": 123}, "AMR": {"bands": 38, "nuclei": 27}}))
            check("nuclear bands: 213 of 213 AMR steps at ΔI = 2", (nu["capture"]["selection_rule"]["AMR"]["delta_2I_4"], nu["capture"]["selection_rule"]["AMR"]["steps"]), (213, 213))
            check("nuclear bands: the source md5 is the one the capture records", nu["capture"]["source_md5"], nu["capture"]["source_md5_now"])
            check("nuclear bands: every member row carries both coordinates and a nucleus", all(len(r["coords"]) == 2 and r["extra"]["A"] > r["extra"]["Z"] > 0 for r in ni["rows"]), True)
            if nu.get("deformed"):
                d36 = nu["deformed"]
                if d36.get("closure"):
                    seated = bool(nu.get("deformed_index"))
                    check("deformed bands: all 234 entries recovered, 173 bands and 61 bandheads exact, total, " + ("seated" if seated else "not seated"), (d36["census"], d36["recovered"], d36["total"], d36["verdict"]), ({"entries": 234, "bands": 173, "bandheads": 61}, 234, True, "CAPTURED IN FULL, SEATED" if seated else "CAPTURED IN FULL, NOT SEATED"))
                    check("deformed bands: exactly one dotted band-number line, and one discontinuity left, acquitted", (len(d36["closure"]["dotted_lines"]), len(d36["discontinuities"])), (1, 1))
                    check("deformed bands: the chart these levels would give, 96 cells at K2, cell (2, 49, 2), measured not seated", (d36["closure"]["chart"]["cells"], d36["closure"]["chart"]["channel"], d36["closure"]["chart"]["cell"]), (96, 2, {"channel": 2, "height": 49, "width": 2}))
                else:
                    check("deformed bands: 233 of 234 entries recovered, 61 bandheads exact, not seated", (d36["census"], d36["recovered"], d36["verdict"]), ({"entries": 233, "bands": 172, "bandheads": 61}, 233, "CAPTURED, NOT SEATED"))
                check("deformed bands: the document's delimiter is absent, 0 of 210, and the earlier refusal is retracted", (d36["separators"]["available"], d36["separators"]["required"], "RETRACTED" in d36["why"]), (0, 210, True))
            di = nu.get("deformed_index")
            if di:
                check("deformed index: 1,907 levels seated of 1,963 captured, 56 refused apart, on 96 cells at K2, cell (2, 49, 2)", (di["members"], di["levels_captured"], di["refusals"]["levels_no_parity"], di["cells"], di["cell"]), (1907, 1963, 56, 96, {"channel": 2, "height": 49, "width": 2}))
                check("deformed index: the K2 is the free one, said; closed by statistics", (di["free_channel"]["arity"], di["free_channel"]["free"], di["closers"]), (2, True, ["statistics"]))
                check("deformed index: the band number is a row label, 234 distinct over 234", di["refused"][0]["measurement"], {"distinct": 234, "entries": 234, "ratio": 1.0})
                check("deformed index: Z and N charted anyway give 853 cells at K0, cell (0, 52, 40), and are still refused", (di["refused"][2]["measurement"], di["refused"][2]["verdict"]), ({"cells": 853, "channel": 0, "cell": {"channel": 0, "height": 52, "width": 40}}, "REFUSED"))
                check("deformed index: the cell is held by nobody else, and no nuclide is shared with the band index (23 here, 123 there)", (di["seating"]["cell_held_by"], di["seating"]["nuclides"]), ([], {"here": 23, "in_the_band_index": 123, "shared": 0}))
                check("deformed index: the band index's mass range contains this one's, 156-174 inside 58-205", (di["seating"]["A_ranges"]["here"], di["seating"]["A_ranges"]["band_index"]), ([156, 174], [58, 205]))
                check("deformed index: the source's title overclaims, levels above A = 168 up to 174", (di["seating"]["above_title"]["levels"] > 100, di["seating"]["above_title"]["max_A"]), (True, 174))
                check("deformed index: every member row carries both coordinates, a nucleus and the spin-parity as printed", all(len(r["coords"]) == 2 and r["coords"][1] in (1, -1) and r["extra"]["A"] > r["extra"]["Z"] > 0 and r["extra"]["spin_parity"] for r in di["rows"]), True)
                check("deformed index: the member count is the row count", len(di["rows"]), di["members"])
        pr = pfull.get("predictions")
        if pr and not pr.get("absent"):
            check("predictions: 4,961 demanded cells over 27 indexes, 21 predicting and 6 complete, none too large", (pr["total_E"], len(pr["E_by_index"]), pr["partition"]["predicting"], pr["partition"]["complete"], pr["too_large"]), (4961, 27, 21, 6, []))
            check("predictions: the partition is exact, E = 0 iff the index closes under information", (pr["partition"]["zero_close_information"], pr["partition"]["positive_do_not"]), (True, True))
            check("predictions: adjudicated 2,045 forbidden by the non-monotone bounds, 42 unplaced, 2,776 open, 98 undecided", pr["adjudication"]["totals"], {"E": 4961, "forbidden": 2045, "unplaced": 42, "open": 2776, "undecided": 98})
            check("predictions: five bounds are non-monotone and only those forbid", (sorted(b["index"] for b in pr["bounds"] if not b["monotone"]), all(b["forbidden"] == 0 for b in pr["bounds"] if b["monotone"])), (["baryons", "corepdex", "gravity", "kpointdex", "phonondex"], True))
            check("predictions: the phonon chain adjudicated, 29 of 111, 38 of 45 and 4 of 4 forbidden, the last closing at zero open", [[pr["by_index"][k][j] for j in ("E", "forbidden", "unplaced", "open")] for k in ("phonons", "kpoints", "coreps")], [[111, 29, 0, 82], [45, 38, 0, 7], [4, 4, 0, 0]])
            check("predictions: the gravity index's 1,550 are 1,080 forbidden by the image bound, 0 unplaced, 470 open, cell by cell", [pr["by_index"]["gravity"][k] for k in ("E", "forbidden", "unplaced", "open")], [1550, 1080, 0, 470])
            check("predictions: the deformed index's three are all open", [pr["by_index"]["deformedbands"][k] for k in ("E", "forbidden", "unplaced", "open")], [3, 0, 0, 3])
            check("predictions: the mesons' fifteen are 0 forbidden, 3 unplaced, 12 open, cell by cell", [pr["by_index"]["mesons"][k] for k in ("E", "forbidden", "unplaced", "open")], [15, 0, 3, 12])
            check("predictions: the baryons' 1,012 are 894 forbidden by the three-quark flavour bound, 8 unplaced, 110 open, cell by cell", [pr["by_index"]["baryons"][k] for k in ("E", "forbidden", "unplaced", "open")], [1012, 894, 8, 110])
            check("predictions: every site index's cell-by-cell counts agree with the instrument's recorded table", all(v["recorded"] is None or [v["E"], v["forbidden"], v["unplaced"], v["open"], v["undecided"]] == v["recorded"] for v in pr["by_index"].values()), True)
            check("predictions: the worked case is the D_s slot, and it is pinned by a named row", (pr["worked_case"]["cell"], any(x["cell"] == pr["worked_case"]["cell"] and x["bin"] == "UNPLACED" and x["pinned_by"] for x in pr["by_index"]["mesons"]["cells"])), ([2, -1, 0, 3], True))
            check("predictions: Gell-Mann–Nishijima re-derived, 292 of 292 baryons clean and two meson faults recorded", (pr["gmn"]["baryons"]["identity_ok"], pr["gmn"]["baryons"]["rows"], len(pr["gmn"]["mesons"]["faults"])), (292, 292, 2))
            check("predictions: the fault's consequence is nil, measured", pr["gmn"]["fault_consequence"]["as_captured"] == pr["gmn"]["fault_consequence"]["with_I_zero"], True)
            check("predictions: the quark-model theorem holds and the element precedent is an order deficit with a zero join deficit", (pr["gmn"]["quark_model_theorem"]["holds"], pr["element_precedent"]["E_order"], pr["element_precedent"]["E_join"], pr["element_precedent"]["order_ghosts_forbidden_by_l_le_n_minus_1"]), (True, 36, 0, 25))
            # every demanded cell's coordinate values are values some member of that index carries (the projection law), so the explorer can place it
            ok_place = True
            for sid, v in pr["by_index"].items():
                src = next((ix for ix in pfull["indexes"] if ix["id"] == sid), None) or (pfull["nuclear"]["index"] if sid == "nucbands" and pfull.get("nuclear") else None) \
                      or (pfull["nuclear"].get("deformed_index") if sid == "deformedbands" and pfull.get("nuclear") else None) \
                      or (pfull.get("gravity") if sid == "gravity" and pfull.get("gravity") and not pfull["gravity"].get("absent") else None) \
                      or (pfull.get(sid) if sid in ("phonons", "kpoints", "coreps") and pfull.get(sid) and not pfull[sid].get("absent") else None) \
                      or ((pfull.get("quasiparticles") or {}).get({"fqh": "seated", "readrezayi": "nonabelian", "bosons": "bosons"}.get(sid, sid)) if sid in ("fqh", "readrezayi") else None)
                if not src:
                    continue
                rows = src["rows"]
                vals = [set(r["coords"][i] for r in rows if r["coords"][i] is not None) for i in range(len(rows[0]["coords"]))]
                skip = {0} if sid == "gravity" else set()   # the gravity members are drawn at one dimension; the demand spans all eight
                if sid == "gravity":                        # and their bound class at every dimension travels beside the drawn one
                    vals[1] |= {b for r in rows for b in r["extra"]["B_by_D"]}
                ok_place &= all(all(x["cell"][i] in vals[i] for i in range(len(vals)) if i not in skip) for x in v["cells"])
            check("predictions: every demanded cell of the site's indexes sits on coordinate values its members carry", ok_place, True)
        gv = pfull.get("gravity")
        if gv and not gv.get("absent"):
            check("gravity: 3,663 members of 126 species over 8 dimensions, 29,304 rows on 914 cells, K0, cell (0, 19, 112)", (gv["members"], gv["species"]["count"], len(gv["dimensions"]), gv["rows_charted"], gv["cells"], gv["cell"], gv["closers"]), (3663, 126, 8, 29304, 914, {"channel": 0, "height": 19, "width": 112}, []))
            check("gravity: 93 species read at the ground level and 33 at an excited level", (gv["species"]["ground"], gv["species"]["excited"]), (93, 33))
            check("gravity: carbon 12 reconstructs to exactly 12 u from the table's own zero", (gv["data"]["carbon_12"]["mass_u"], gv["data"]["carbon_12"]["exact"]), (12.0, True))
            check("gravity: F forced on 1,831, established zero on 423, undetermined 1,409; 294 nuclides exactly Schwarzschild", (gv["angular_momentum"]["forced"], gv["angular_momentum"]["vanishes"], gv["angular_momentum"]["undetermined"], gv["angular_momentum"]["schwarzschild"]["count"]), (1831, 423, 1409, 294))
            check("gravity: the pairing rule is carried as an empirical rule, never a theorem", gv["angular_momentum"]["pairing_rule_status"], "EMPIRICAL-RULE")
            check("gravity: D = 4 gives 109 cells and every D from 5 gives 115, all at cell (0, 11, 22)", ([d["cells"] for d in gv["dimension"]["per_D"]], {(d["cell"]["channel"], d["cell"]["height"], d["cell"]["width"]) for d in gv["dimension"]["per_D"]}), ([109] + [115] * 7, {(0, 11, 22)}))
            check("gravity: 684 members bound at D ≤ 5 and unbound at D ≥ 6", gv["dimension"]["relieved"]["count"], 684)
            check("gravity: the rank and raw-decade encodings agree", gv["chart"]["encoding"]["agree"], True)
            check("gravity: no constant, dependent or label coordinate", (gv["chart"]["constant_coords"], gv["chart"]["dependent_coords"], gv["chart"]["label_coords"]), ([], [], []))
            check("gravity: the coarsening (B, F, X) is 26 cells at K1, K7 at D ≤ 5 and K1 from D ≤ 6", (gv["coarsening"]["cells"], gv["coarsening"]["channel"], [r["channel"] for r in gv["coarsening"]["by_dimensions_admitted"]]), (26, 1, [7, 7, 1, 1, 1, 1, 1, 1]))
            check("gravity: the image bound saturates at 1,416 cells from a cutoff of 16", [s["image_cells"] for s in gv["demand"]["image"]["saturation"]][1:], [1416, 1416, 1416])
            check("gravity: the withdrawn pair forbade 1,228 of which the image reaches 148, and the index is gapless", (gv["demand"]["image"]["superseded"]["old_pair_forbade"], gv["demand"]["image"]["superseded"]["of_those_the_image_reaches"], gv["demand"]["image"]["gapless"]["species_named"], gv["demand"]["image"]["gapless"]["species_charted"]), (1228, 148, 126, 126))
            check("gravity: every member row is drawn at D = 4 and carries its bound class at every dimension", all(r["coords"][0] == 4 and len(r["coords"]) == 7 and len(r["extra"]["B_by_D"]) == 8 for r in gv["rows"]), True)
            check("gravity: the instrument's own selftest, repaired to the widened figures, passes and is recorded as it ran", (gv["selftest"]["passed"], gv["selftest"]["failing"]), (True, []))
            ns = gv.get("nuclear_spin")
            if ns:
                check("gravity: a nuclear-spin table would move 755 members off the zero decade, 1,178 reading no electronic spin", (ns["members_moved"], ns["zero_Je"]), (755, {"total": 1178, "odd_A": 593, "even_A": 585, "even_even": 423}))
                check("gravity: the image with nuclear spin is a strict subset, 1,088 of 1,416, nothing gained", (ns["image"]["now"], ns["image"]["with_I"], ns["image"]["lost"], ns["image"]["gained"], ns["image"]["subset"]), (1416, 1088, 328, 0, True))
                check("gravity: seating it would forbid 1,208 of the 1,550 against 1,080 now, 128 moved", (ns["demand"]["forbidden_now"], ns["demand"]["forbidden_with_I"], ns["demand"]["moved_open_to_forbidden"]), (1080, 1208, 128))
                check("gravity: the 168 seated cells outside the new image all read the zero decade, 112 at forced momentum", (ns["stale"]["outside_the_I_image"], ns["stale"]["exactly_F1_X0"], ns["stale"]["all_X0"], ns["status"]), (168, 112, True, "MEASURED, NOT SEATED"))
            check("gravity: no refusal names the field", any("warp" in r.lower() for r in gv["refuses"]), False)
        rg = pfull.get("register")
        if rg:
            check("register: 27 seated indexes asked of the registry, on all eight channels, not claimed complete", (rg["count"], rg["occupied"], rg["all_occupied"], rg["complete"], rg["live"]), (27, [0, 1, 2, 3, 4, 5, 6, 7], True, False, True))
            check("register: the gravity coarsening is the only K1 and the phonon chain sits at K0", ([r["label"] for r in rg["rows"] if r["channel"] == 1], [r["cell"] for r in rg["rows"] if r["label"] in ("phonondex", "kpointdex", "corepdex")]), (["gravity_bound"], [{"channel": 0, "height": 12, "width": 16}, {"channel": 0, "height": 7, "width": 5}, {"channel": 0, "height": 6, "width": 3}]))
            check("register: every index the site carries is a row, and the rows carry their cells", (sorted(r["site_id"] for r in rg["rows"] if r["site_id"]), all(r["cells"] > 0 and r["cell"]["channel"] == r["channel"] for r in rg["rows"])), (sorted(SITE_INDEX_IDS.values()), True))
            check("register: the site's own index counts agree with the register's", all(next((ix["cells"] for ix in pfull["indexes"] if ix["id"] == r["site_id"]), r["cells"]) == r["cells"] for r in rg["rows"] if r["site_id"]), True)
        ph = pfull.get("phonons")
        if ph and not ph.get("absent"):
            check("phonons: 1,120 site types over 230 space groups on 90 cells, K0, cell (0, 12, 16)", (ph["members"], ph["space_groups"], ph["cells"], ph["cell"], ph["closers"], ph["seated_cell"]), (1120, 230, 90, {"channel": 0, "height": 12, "width": 16}, [], [0, 12, 16]))
            check("phonons: 115 distinct decompositions, the guards hold, the triclinic centrosymmetric group seats two members", (ph["distinct_decompositions"], ph["guards"]["modes_are_three_times_multiplicity"], ph["guards"]["orbit_stabiliser"], ph["guards"]["coarsening"]["members"], ph["guards"]["coarsening"]["site_orders"]), (115, True, True, 2, [2, 1]))
            check("phonons: six crystals composed, six for six", ([a["structure"].split(" ")[0] for a in ph["archetypes"]], [a["modes"] for a in ph["archetypes"]]), (["diamond", "rocksalt", "zincblende", "fluorite", "perovskite", "CsCl"], [6, 6, 6, 9, 15, 6]))
            check("phonons: every row carries three coordinates and modes = 3 × multiplicity", all(len(r["coords"]) == 3 and r["extra"]["modes"] == 3 * r["extra"]["multiplicity"] for r in ph["rows"]), True)
            check("phonons: the capture's md5 is recorded", bool(ph["source"]["captures"] and ph["source"]["captures"][0]["md5"]), True)
        kp = pfull.get("kpoints")
        if kp and not kp.get("absent"):
            check("k-points: 870 isolated stars over 162 space groups on 21 cells, K0, cell (0, 7, 5), the cell pinned at seating; 68 groups carry none and they are the polar classes", (kp["members"], kp["space_groups"]["with_a_member"], kp["space_groups"]["with_none"], kp["space_groups"]["none_are_the_polar_classes"], kp["cells"], kp["cell"]), (870, 162, 68, True, 21, {"channel": 0, "height": 7, "width": 5}))
            check("k-points: 305 projective members, all of them stuck; denominators 1, 2, 3, 4", (kp["projective"]["members"], kp["projective"]["stuck"], kp["projective"]["free"], kp["grid"]["denominators"], kp["grid"]["max_denominator"]), (305, 305, 565, [1, 2, 3, 4], 4))
            check("k-points: both grids exact on every Bravais lattice", (len(kp["grid"]["rows"]), all(r["grid_12_exact"] and r["grid_24_exact"] for r in kp["grid"]["rows"])), (14, True))
            check("k-points: the published check finds 12 of 14, the two misses one star on a symmetry line", (sum(1 for r in kp["crosscheck"]["rows"] if r["verdict"] == "FOUND"), len(kp["crosscheck"]["rows"]), sorted({r["name"] for r in kp["crosscheck"]["rows"] if r["verdict"] != "FOUND"})), (12, 14, ["K", "U"]))
            check("k-points: the second implementation agrees on every bucket and leaves nothing unresolved", (kp["second_implementation"]["agreeing"], kp["second_implementation"]["buckets"], kp["second_implementation"]["unresolved"], kp["second_implementation"]["multiplier_differs_in"]), (314, 314, [], [178, 179, 180, 181]))
            check("k-points: every row carries three coordinates and its star times the little order is the point-group order", all(len(r["coords"]) == 3 and r["extra"]["star"] * r["coords"][0] == r["extra"]["pg_order"] for r in kp["rows"]), True)
        cr = pfull.get("coreps")
        if cr and not cr.get("absent"):
            check("coreps: 3,529 levels on 13 cells, K0, cell (0, 6, 3), on the k-point index's own 870 stars", (cr["members"], cr["cells"], cr["cell"], cr["closers"], cr["seated_cell"], cr["against_kpoints"]["stars_here"], cr["against_kpoints"]["stars_there"], cr["against_kpoints"]["space_groups_agreeing"]), (3529, 13, {"channel": 0, "height": 6, "width": 3}, [], [0, 6, 3], 870, 870, 162))
            check("coreps: the accounting 3,908 − 297 − 82 = 3,529, by case 3,138 / 12 / 297 / 82, 309 doubled at k over 86 groups", (cr["accounting"]["small_reps"], [cr["cases"][k]["members"] for k in "abcx"], cr["accounting"]["doubled_at_k"], cr["accounting"]["space_groups_with_a_doubled_level"], cr["accounting"]["small_reps"] - cr["cases"]["c"]["members"] - cr["cases"]["x"]["members"]), (3908, [3138, 12, 297, 82], 309, 86, 3529))
            check("coreps: the three coordinates determine the case with no exception", all({"a": (r["extra"]["corep_dim"] == r["extra"]["small_dim"] and r["extra"]["n_small"] == 1), "b": (r["extra"]["corep_dim"] == 2 * r["extra"]["small_dim"] and r["extra"]["n_small"] == 1), "c": (r["extra"]["corep_dim"] == 2 * r["extra"]["small_dim"] and r["extra"]["n_small"] == 2), "x": (r["extra"]["corep_dim"] == r["extra"]["small_dim"] and r["extra"]["n_small"] == 2)}[r["extra"]["case"]] for r in cr["rows"]), True)
            check("coreps: every conjugate-star member names its partner and no other does", all((r["extra"]["k2"] is not None) == (r["extra"]["case"] == "x") for r in cr["rows"]), True)
        iso = pfull.get("isotopes")
        if iso:
            check("isotopes: 3,558 nuclides on 3,558 cells, injective, the site's own index and not a register row", (iso["members"], iso["cells"], iso["injective"], iso["site_own"], iso["instrument"]), (3558, 3558, True, True, "tools/isotopes.py"))
            check("isotopes: cell (4, 295, 18), closed by information and statistics, the law's cell the instrument's own", (iso["cell"], iso["closers"], iso["channel"]["own_cell_agrees"], iso["own_cell"]["height"], iso["own_cell"]["width"]), ({"channel": 4, "height": 295, "width": 18}, ["information", "statistics"], True, 295, 18))
            check("isotopes: the five closures over 3,558 cells: order 3,560, algebra 3,560, geometry 3,962, information 3,558, statistics 3,558", iso["channel"]["closure_sizes"], {"order": 3560, "algebra": 3560, "geometry": 3962, "information": 3558, "statistics": 3558})
            check("isotopes: E = 0, the chart join-closed; the meet-closure asks for the empty nucleus and the diproton", (iso["demand"]["E"], iso["demand"]["cells"], iso["demand"]["meet_deficit"], iso["demand"]["meet_cells"]), (0, [], 2, [[0, 0], [2, 0]]))
            check("isotopes: the witnesses attain the cell and are a chain and an antichain", (len(iso["witness"]["chain"]), len(iso["witness"]["antichain"]), iso["witness"]["chain"][0], iso["witness"]["chain"][-1], iso["witness"]["antichain"][0], iso["witness"]["antichain"][-1]), (295, 18, [1, 0], [118, 177], [63, 107], [80, 90]))
            check("isotopes: 2,550 measured and 1,008 estimated masses; Z 0–118, N 0–177, A 1–295; 119 elements, 178 isotone lines, 295 isobar lines", [iso["census"][k] for k in ("measured", "estimated", "Z", "N", "A", "elements", "isotone_lines", "isobar_lines")], [2550, 1008, [0, 118], [0, 177], [1, 295], 119, 178, 295])
            check("isotopes: mercury has the most isotopes (47), N = 85 the most isotones (31), A = 128 the most isobars (18); 62Ni the most bound", (iso["census"]["most_isotopes"], iso["census"]["most_isotones"], iso["census"]["most_isobars"], iso["census"]["most_bound"]["name"]), ({"Z": 80, "count": 47}, {"N": 85, "count": 31}, {"A": 128, "count": 18}, "62Ni"))
            check("isotopes: seven candidate coordinates refused, each against a measurement; spin, parity and half-life not held", ([r["verdict"] for r in iso["refused"]], [r["coordinate"].split(",")[0] for r in iso["refused"]][:2]), (["REFUSED"] * 6 + ["NOT HELD"], ["A", "T_z"]))
            check("isotopes: the refused charts measured: (Z, N, A) the same cell, (Z, N, T_z) at (178, 31), (Z, N, flag) at (295, 22)", (iso["refused"][0]["measurement"]["chart_ZNA"], iso["refused"][1]["measurement"]["chart_ZN_Tz"], iso["refused"][3]["measurement"]["chart_ZN_flag"]), ({"cells": 3558, "height": 295, "width": 18}, {"cells": 3558, "height": 178, "width": 31}, {"cells": 3558, "height": 295, "width": 22}))
            check("isotopes: separation energies undefined on 119 (S_n) and 179 (S_p), negative on 27 and 211", [iso["census"][k] for k in ("S_n_undefined", "S_p_undefined", "S_n_negative", "S_p_negative")], [119, 179, 27, 211])
            check("isotopes: the table is the ledger's own, carbon 12 exactly 12 u, every row two READ coordinates", (iso["source"]["ok"], next(r["extra"]["M_u"] for r in iso["rows"] if r["key"] == "C-12"), all(len(r["coords"]) == 2 and r["coords"] == [r["extra"]["Z"], r["extra"]["N"]] for r in iso["rows"]), [c["status"] for c in iso["coordinates"]]), (True, 12.0, True, ["READ", "READ"]))
            check("isotopes: 56Fe by key with its binding energy from the table's own three entries", (next(r["extra"]["B_per_A_keV"] for r in iso["rows"] if r["key"] == "Fe-56") > 8790, next(r["extra"]["S_n"] for r in iso["rows"] if r["key"] == "H-2") == next(r["extra"]["B_keV"] for r in iso["rows"] if r["key"] == "H-2")), (True, True))
        bo = pfull.get("bonds")
        if bo:
            check("bonds: three refusals on three grounds, and no channel empty", (len(bo["refusals"]), bo["channels"]["empty"]), (3, []))
            check("bonds: fourteen NN partial waves at J ≤ 3, growing 6, 10, 14, 18", (len(bo["particle"]["partial_waves_J3"]), [g["channels"] for g in bo["particle"]["growth"]]), (14, [6, 10, 14, 18]))
            check("bonds: an MO is not a bond, and g/u is the host's on 34 of 103", ([b["equal"] for b in bo["molecular"]["bond_vs_mo"]], bo["molecular"]["measured"]["without_gu"]), ([True, False, False, False], 34))
        sp = pfull.get("subpop")
        if sp and not sp.get("absent"):
            grown = bool(nu and not nu.get("absent"))
            check("sub-population sweep: %s closed sets, 2 reaching an unoccupied channel" % ("more than 143 once the band index is seated" if grown else "143"), (sp["census"]["closed_sets"] > 143 if grown else sp["census"]["closed_sets"], sp["census"]["reaching_an_unoccupied_channel"]), (True if grown else 143, 2))
            check("sub-population sweep: both hits at K4, one at effective arity 2 and one at 3", sorted((h["channel"], h["effective_arity"]) for h in sp["hits"]), [(4, 2), (4, 3)])
            check("sub-population sweep: under the mass reach the spin-4 population never reaches K4", 4 in {c["channel"] for c in sp["spin4_under_mass"]["cuts"]}, False)
            check("sub-population sweep: three lattices, and the family's chain is 2 over 10 containments", (sp["lattices"]["count"], sp["family"]["containments"], sp["family"]["longest_chain"]), (3, 10, 2))
            check("sub-population sweep: the not-lattices and the one too large to test are counted apart", (sp["lattices"]["not"] >= 18, sp["lattices"]["undetermined"] <= 1), (True, True))
            check("sub-population sweep: the exhaustive chains are 5, 7, 6, 8, 14 once the corepresentation index is small enough to enumerate", [e["longest_chain"] for e in sp["exhaustive"]], [5, 7, 6, 8, 14])
            check("sub-population sweep: two lattices peel to empty, exact", sorted(r["lattice"] for r in sp["recursion"] if r["maximal"]), ["bosonqp.index", "overlaprule.madelung_slot"])
            check("sub-population sweep: the chiral Goldstones are a full box, the electroweak ones a relabelling", (sp["candidates"]["chiral_goldstone"]["full_box"], sp["candidates"]["electroweak"]["held_by_fundamental"]), (True, True))
            check("sub-population sweep: five routes to nuclear bands, one open, one candidate source", (len(sp["candidates"]["nuclear_bands"]["routes"]), [s["arxiv"] for s in sp["candidates"]["nuclear_bands"]["sources"] if s["candidate"]]), (5, ["2508.05447"]))
        check("particle indexes: the fundamental collisions are four", len(pfull["indexes"][0]["collisions"]), 4)
        check("particle indexes: the capture's md5 is recorded", bool(px["source"]["capture"] and px["source"]["capture"][0]["md5"]), True)
        if "antimatter" in pfull["accounting"]:
            am = pfull["accounting"]["antimatter"]
            check("antimatter: 231 of the 550 charted members, 13 + 79 + 139", ([r["antiparticles"] for r in am["by_index"]], am["total"]), ([13, 79, 139], 231))
            check("named by hand: the photon, the muon and the antimuon resolve with their cells",
                  [(r["what"], r["cell"]) for r in pfull["accounting"]["named"]["rows"]],
                  [("photon", [2, 0, 1, 0]), ("muon", [1, -3, 1, 2]), ("antimuon", [1, 3, 1, 2])])
        sw = pfull.get("sweep")
        if sw and not sw.get("absent"):
            check("sweep: 142 charts, 11 + 11 + 120", (sw["charts"], sw["census"]), (142, {"fundamental": 11, "mesons": 11, "baryons": 120}))
            check("sweep: " + ("two hits against the overlap rule's census and one against the live occupancy once K4 is taken" if four else "three hits against the ruling's census, two against the honest occupancy"),
                  (len(sw["hits"]["against_the_overlap_rules_census"]), len(sw["hits"]["against_the_honest_occupancy"])), (2, 1) if four else (3, 2))
            check("sweep: the seating is baryons (2I, Q3) at K5, 16 cells, cell (5, 7, 4)",
                  (sw["seated"]["parent"], sw["seated"]["cols"], sw["seated"]["channel"], sw["seated"]["cells"], sw["seated"]["cell"]),
                  ("baryons", ["2I", "Q3"], 5, 16, {"channel": 5, "height": 7, "width": 4}))
            check("sweep: all four grounds hold for the seating", all(sw["seated"]["grounds"].values()), True)
            check("sweep: the four corners not held lie outside the hull", (sw["seated"]["corners_not_held"], sw["seated"]["corners_outside_hull"]),
                  ([[0, -6], [0, 6], [1, -6], [1, 6]], True))
            if sw["arity2_freeness"].get("absent"):
                check("sweep: the freeness sweep cannot run on this tree and the finding is recorded", bool(sw["arity2_freeness"]["finding"]), True)
            else:
                fr = sw["arity2_freeness"]["by_language"]
                check("sweep: statistics is free at arity 2, every chart of at least 105; geometry is earned, closing fewer than it charts", (fr["statistics"]["closes"] == fr["statistics"]["charts"], fr["statistics"]["charts"] >= 105, fr["geometry"]["closes"] < fr["geometry"]["charts"]), (True, True, True))
            check("sweep: " + ("all eight channels occupied once the spin-4 index is seated" if four else "seven channels occupied, only K4 empty"), sw["occupancy"]["now"], [0, 1, 2, 3, 4, 5, 6, 7] if four else [0, 1, 2, 3, 5, 6, 7])
        fq = (pfull.get("quasiparticles") or {}).get("seated")
        if fq and not fq.get("absent"):
            check("quasiparticles seated: 168 members of 12 states, 30 cells, cell (0, 15, 4)", (fq["members"], fq["states"], fq["cells"], fq["cell"]), (168, 12, 30, {"channel": 0, "height": 15, "width": 4}))
            check("quasiparticles seated: the box-invariance verdict is SEAT", fq["verdict"], "SEAT")
            check("quasiparticles seated: 150 anyons, 0 fermions, 18 bosons", [fq["statistics"][k] for k in ("anyons", "fermions", "bosons")], [150, 0, 18])
            check("quasiparticles seated: the observed states are 1/3, 1/5, 1/7", [o["m"] for o in fq["observed"]], [3, 5, 7])
            check("quasiparticles seated: every row carries four coordinates and its charge as a fraction", all(len(r["coords"]) == 4 and "/" in r["Q"] or r["j"] == 0 for r in fq["rows"]), True)
        bq = (pfull.get("quasiparticles") or {}).get("bosons")
        if bq:
            check("bosonic excitations: members, cells and channel as the record states", (len(bq["members"]), bq["cells"], bq["cell"]["channel"]), (15, 5, 7))
            check("bosonic excitations: the trion excludes itself as a fermion", [x["name"] for x in bq["excluded"]], ["trion"])
            check("bosonic excitations: not a subset of the bosons, and the union still a sublattice", (bq["relation"]["qp_subset_of_bosons"], bq["relation"]["union_sublattice"]), (False, True))
        rr = (pfull.get("quasiparticles") or {}).get("nonabelian")
        if rr:
            check("non-abelian: 363 primaries of 11 levels, 78 cells, K0", (rr["members"], rr["levels"], rr["cells"], rr["cell"]["channel"]), (363, 11, 78, 0))
            check("non-abelian: the verdict is SEAT", rr["verdict"], "SEAT")
            check("non-abelian: every literature fixed point agrees", all(v["agrees"] for v in rr["validation"]), True)
            check("non-abelian: neither Hall index nests in the other", (rr["nesting"]["abelian_in_nonabelian"], rr["nesting"]["nonabelian_in_abelian"]), (False, False))
        if pfull["quasiparticles"] and pfull["quasiparticles"].get("anyons"):
            qa = pfull["quasiparticles"]["anyons"]
            check("quasiparticles: the anyon chart is refused as a theorem", qa["verdict"], "REFUSE-AS-THEOREM")
            check("quasiparticles: the semion's h is 1/4", next(r["h"] for r in qa["rows"] if r["k"] == 1 and r["J"] == 1), "1/4")
            check("quasiparticles: 230 space groups, 32 point groups, 73 arithmetic classes",
                  [pfull["quasiparticles"]["no_table"][k] for k in ("space_groups", "point_groups", "arithmetic_classes")], [230, 32, 73])
    pp = index["papers"]["papers"]
    SITE_PAPERS = ["lowdin", "three-body", "languages", "indexes"] + ["closure-law", "lattice", "bracket", "polarisation-ratio", "tower", "order-recovery", "parent-term-wall", "chemical-index", "occupation-law", "closure-beyond"] + ["everything-is-relative"] + ["constants"] + ["pirm"] + ["vaidya"]
    check("papers: the eighteen papers the site reads, in order", [p["slug"] for p in pp], SITE_PAPERS)
    check("papers: all eighteen are held", [p["held"] for p in pp], [True] * 18)
    for q in pp[4:14]:
        check("papers: %s carries every figure it cites from its own directory, and its PDF with an md5" % q["slug"],
              (q["figures"] > 0, q["figures_ok"], bool(q["pdf"] and q["pdf"]["md5"]), q["masked"]), (True, True, True, []))
    check("papers: the ten PDFs are byte-identical to the copies the author released to the witness folder, mirrored ok-adopted",
          [((q["pdf"] or {}).get("witness") or {}).get("match") and ((q["pdf"] or {}).get("witness") or {}).get("status") for q in pp[4:14]], ["ok-adopted"] * 10)
    eir = pp[14]
    eir_src = "research/warp-drive/paper/EVERYTHING-IS-RELATIVE.md"
    check("papers: Everything Is Relative is read from the repository's own research tree, not --warp-root, with that file's last commit",
          (eir["tree"]["path"], eir["tree"]["commit"], eir["md5"]),
          ("research/paper/EVERYTHING-IS-RELATIVE.md", _git_last_commit(eir_src), hashlib.md5(open(os.path.join(REPO, eir_src), "rb").read()).hexdigest()))
    check("papers: its title and byline are its front matter's, and it carries no figure and nothing masked",
          (eir["title"], eir["subtitle"], eir["figures"], eir["masked"]),
          ("Everything Is Relative", "Matthew Lach · Independent Researcher · 16 October 2026", 0, []))
    check("papers: its PDF is carried and is byte-identical to the copy released to the witness folder, mirrored ok-adopted",
          (eir["pdf"]["md5"], eir["pdf"]["bytes"], eir["pdf"]["witness"]), ("b559a0c99193bef851c5f29d465f715f", 182149, {"status": "ok-adopted", "md5": "b559a0c99193bef851c5f29d465f715f", "match": True}))
    check("papers: it links 12 arXiv and 12 DOI identifiers", (eir["arxiv"], eir["doi"]), (12, 12))
    # the routing measured directly: with a --warp-root that holds no paper at all, the research-tree papers
    # read from it are not held, and this one is still held from this checkout with its own commit
    probe = {q["slug"]: q for q in papers_block(write=False, log=lambda *_a, **_k: None, warp_root=os.path.join(REPO, "no-such-warp-root"))["papers"]}
    check("papers: Everything Is Relative is read from this checkout whatever --warp-root holds (from_repo); the tree's own papers are not",
          (probe["everything-is-relative"]["held"], probe["everything-is-relative"]["tree"]["commit"], probe["everything-is-relative"]["md5"], probe["languages"]["held"], probe["indexes"]["held"]),
          (True, _git_last_commit(eir_src), eir["md5"], False, False))
    # the sixteenth: the twenty-six constants paper, from the research tree beside its check, figures, source map and audit
    c26 = pp[15]
    c26_src = "research/warp-drive/paper/constants26/PAPER.md"
    c26_pdf = os.path.join(REPO, "research/warp-drive/paper/pdf/HIERARCHY-OF-THE-26-CONSTANTS.pdf")
    check("papers: the twenty-six constants paper is read from the repository's own research tree, with that file's last commit and its md5 measured",
          (c26["tree"]["path"], c26["tree"]["commit"], c26["md5"], probe["constants"]["held"], probe["constants"]["md5"]),
          ("research/paper/constants26/PAPER.md", _git_last_commit(c26_src), hashlib.md5(open(os.path.join(REPO, c26_src), "rb").read()).hexdigest(), True, c26["md5"]))
    check("papers: its title is the author's and its byline its own; it carries three figures from its own directory and nothing masked",
          (c26["title"], c26["subtitle"], c26["figures"], c26["figures_ok"], c26["masked"]),
          ("Dynamical and Law-Deduced Hierarchy of the 26 Dimensionless Fundamental Constants: Dual-Basis Closure, RG Evolution, and UV Consistency Bounds",
           "Matthew Lach · Independent Researcher · 4 December 2026", 3, True, []))
    c26_md5 = hashlib.md5(open(c26_pdf, "rb").read()).hexdigest()
    check("papers: its PDF is carried as the file beside it and is byte-identical to the newer of the two copies released to the witness folder, mirrored ok-adopted",
          (c26["pdf"]["md5"], c26["pdf"]["bytes"], c26["pdf"].get("witness")),
          (c26_md5, os.path.getsize(c26_pdf), {"status": "ok-adopted", "md5": c26_md5, "match": True}))
    with open(DRIVE_MANIFEST, encoding="utf-8") as fh:
        held26 = [r for r in csv.DictReader(fh, delimiter="\t") if r["drive_title"] == "HIERARCHY-OF-THE-26-CONSTANTS.pdf"]
    w26 = _witness_row("HIERARCHY-OF-THE-26-CONSTANTS.pdf")
    check("papers: the mirror holds two releases of that PDF, and the witness is the one Drive modified last and not the first row of that name",
          (len(held26), w26["drive_modified"] == max(r["drive_modified"] for r in held26), w26["md5"] == c26_md5,
           _witness_row("EVERYTHING-IS-RELATIVE.pdf") == _manifest_row("/EVERYTHING-IS-RELATIVE.pdf"), _witness_row("no-such-paper.pdf")),
          (2, True, True, True, None))
    check("papers: it links 36 arXiv and 5 DOI identifiers", (c26["arxiv"], c26["doi"]), (36, 5))
    # the seventeenth: the positive-geometry index paper, from the research tree beside its check, figures, source map and audit
    pirm = pp[16]
    pirm_src = "research/warp-drive/paper/pirm/PAPER.md"
    pirm_pdf = os.path.join(REPO, "research/warp-drive/paper/pdf/INDEX-AND-LEDGER-OF-POSITIVE-GEOMETRIES.pdf")
    check("papers: the positive-geometry index paper is read from the repository's own research tree, with that file's last commit and its md5 measured",
          (pirm["tree"]["path"], pirm["tree"]["commit"], pirm["md5"], probe["pirm"]["held"], probe["pirm"]["md5"]),
          ("research/paper/pirm/PAPER.md", _git_last_commit(pirm_src), hashlib.md5(open(os.path.join(REPO, pirm_src), "rb").read()).hexdigest(), True, pirm["md5"]))
    check("papers: its title is the author's and its byline its own; it carries three figures from its own directory and nothing masked",
          (pirm["title"], pirm["subtitle"], pirm["figures"], pirm["figures_ok"], pirm["masked"]),
          ("A Structural Index and Consistency Ledger of Positive Geometries: Eight Families, Four Checks, Sixteen Graded Pairings",
           "Matthew Lach · Independent Researcher · 4 December 2026", 3, True, []))
    pirm_md5 = hashlib.md5(open(pirm_pdf, "rb").read()).hexdigest()
    wpirm = _witness_row("INDEX-AND-LEDGER-OF-POSITIVE-GEOMETRIES.pdf")
    check("papers: its PDF is carried as the file beside it and is byte-identical to the copy released under its present title, mirrored ok-adopted; the first release, under the manuscript's title, is another row and not its witness",
          (pirm["pdf"]["md5"], pirm["pdf"]["bytes"], pirm["pdf"].get("witness"),
           wpirm == _manifest_row("/INDEX-AND-LEDGER-OF-POSITIVE-GEOMETRIES.pdf"), wpirm and (wpirm["md5"], wpirm["status"]),
           (_manifest_row("/THE-POSITIVITY-INVARIANT-RELATIONAL-MANIFOLD.pdf") or {}).get("md5") not in (None, pirm_md5)),
          (pirm_md5, os.path.getsize(pirm_pdf), {"status": "ok-adopted", "md5": pirm_md5, "match": True}, True, (pirm_md5, "ok-adopted"), True))
    check("papers: it links 19 arXiv identifiers and prints no DOI", (pirm["arxiv"], pirm["doi"]), (19, 0))
    check("papers: the index of first-order indexes paper comes from the research tree with its commit, four citations of unpublished material masked and its PDF withheld",
          (pp[3]["tree"]["path"], bool(pp[3]["tree"]["commit"]), pp[3]["pdf"], bool(pp[3]["pdf_note"]), sum(m["count"] for m in pp[3]["masked"]), sorted({m["kind"] for m in pp[3]["masked"]})),
          ("research/paper/THE-INDEX-OF-FIRST-ORDER-INDEXES.md", True, None, True, 8, ["a citation of an unpublished record", "a member's file name", "a path into the unpublished store", "the research tree's directory"]))
    check("papers: it opens with its own title and is over ten thousand words", (pp[3]["title"], pp[3]["words"] > 10000), ("The Index of First-Order Indexes", True))
    check("papers: every paper from the store carries the store's md5", all(p["md5"] == p["md5_recorded"] for p in pp if p["held"] and p["md5_recorded"]), True)
    check("papers: the hierarchy law paper comes from the research tree with its commit, and its PDF with an md5",
          (pp[2]["tree"]["path"], bool(pp[2]["tree"]["commit"]), bool(pp[2]["pdf"] and pp[2]["pdf"]["md5"])),
          ("research/paper/THE-HIERARCHY-LAW.md", True, True))

    check("papers: the hierarchy law paper is over ten thousand words and opens with the law", (pp[2]["words"] > 10000, pp[2]["title"]), (True, "The Hierarchy Law of Mathematical Languages"))
    full_papers = json.loads(open(os.path.join(OUT, PAPERS_JS), encoding="utf-8").read()[len(PAPERS_PREFIX):-len(WRAP_SUFFIX)]) if os.path.isfile(os.path.join(OUT, PAPERS_JS)) else []
    idx_paper = next((p for p in full_papers if p["slug"] == "indexes"), None)
    if idx_paper:
        check("papers: after masking, the index paper cites nothing from the books, measured by the guard with its own section marks and its own terms excluded", (idx_paper["book_citations"], sorted(idx_paper["own_terms"])), ([], sorted(RESEARCH_PAPERS["research/warp-drive/paper/THE-INDEX-OF-FIRST-ORDER-INDEXES.md"]["own_terms"])))
        check("papers: the mask leaves a visible mark at every site but the directory rewrite", idx_paper["html"].count("withheld on this site"), 7)
        check("papers: its render carries every heading of the source", len(idx_paper["headings"]), sum(1 for ln in open(research_path("research/warp-drive/paper/THE-INDEX-OF-FIRST-ORDER-INDEXES.md", warp_root), encoding="utf-8") if ln.startswith("#")))
    eir_full = next((p for p in full_papers if p["slug"] == "everything-is-relative"), None)
    if eir_full:
        eir_lines = open(os.path.join(REPO, "research/warp-drive/paper/EVERYTHING-IS-RELATIVE.md"), encoding="utf-8").read().split("\n")
        check("papers: Everything Is Relative cites nothing from the books, measured by the guard with its own section marks and one journal page (ApJL 848 L13) excluded",
              (eir_full["book_citations"], eir_full["own_section_marks"], eir_full["own_terms"]), ([], [r"§\s?\d"], [r"\bL\d{2,5}\b(?![.\d])"]))
        check("papers: its render carries every heading of the source and its front matter as the title block, not as rules",
              ([h["text"] for h in eir_full["headings"]], eir_full["html"].startswith('<h1 class="paper-title">Everything Is Relative</h1>'), "title:" in eir_full["html"], eir_full["html"].count("<hr>")),
              ([re.sub(r"[*_`]", "", ln.lstrip("#").strip()) for ln in eir_lines if ln.startswith("#")], True, False,
               1 + sum(1 for ln in eir_lines[6:] if re.match(r"^(-{3,}|\*{3,}|_{3,})$", ln.strip()))))
        check("papers: its escaped pipes are literal pipes in their table cells, not cell breaks",
              ("\\|" in eir_full["html"], "excess 16|α|m/(r⁴q²)</td>" in eir_full["html"]), (False, True))
        check("papers: the front matter's subtitle is the title block's standfirst, as written",
              "<p><strong>How quantum physics stands to relativity: on the postulate that whatever can exist keeps the one light cone, "
              "the leading quantum correction to gravity's second-order law, on its string effective-action reading, is held to zero</strong></p>" in eir_full["html"], True)
        check("papers: a DOI with a balanced parenthesised group is linked whole, and an old-style arXiv id with a version suffix is found",
              ({"10.1007/JHEP02(2016)020", "10.1007/JHEP08(2022)157"} <= set(eir_full["doi"]), 'href="https://doi.org/10.1007/JHEP02(2016)020"' in eir_full["html"],
               "gr-qc/0411023" in eir_full["arxiv"], 'href="https://arxiv.org/abs/gr-qc/0411023"' in eir_full["html"]), (True, True, True, True))
        check("papers: a list item's lazy continuation line stays in its item: the premises P1 to P4 are one list, P1 whole",
              ("anti-de Sitter radius ℓ) and no other scale.</li><li><b>P2.</b>" in eir_full["html"], "<p>anti-de Sitter radius" in eir_full["html"]), (True, False))
    c26_full = next((p for p in full_papers if p["slug"] == "constants"), None)
    if c26_full:
        c26_dir = os.path.join(REPO, "research/warp-drive/paper/constants26")
        c26_lines = open(os.path.join(c26_dir, "PAPER.md"), encoding="utf-8").read().split("\n")
        with open(os.path.join(c26_dir, "FIGURES.tsv"), encoding="utf-8") as fh:
            c26_figs = [(os.path.basename(r["file"]), r["md5"]) for r in csv.DictReader(fh, delimiter="\t")]
        check("papers: the twenty-six constants paper cites nothing from the books, measured by the guard with its own section marks excluded",
              (c26_full["book_citations"], c26_full["own_section_marks"], c26_full["own_terms"]), ([], [r"§\s?\d"], []))
        check("papers: its render carries every heading of the source, its fourteen tables and its three figures",
              ([h["text"] for h in c26_full["headings"]], c26_full["html"].count("<table"), c26_full["html"].count("<img ")),
              ([re.sub(r"[*_`]", "", ln.lstrip("#").strip()) for ln in c26_lines if ln.startswith("#")], 14, 3))
        check("papers: its figures are the three its own figure record names, md5 for md5",
              sorted((os.path.basename(f["file"]), f["md5"]) for f in c26_full["figures"]), sorted(c26_figs))
        check("papers: its fourteen established results are one list numbered through, the completed hypothesis's five consequences another, and its five open questions a third",
              [x.count("<li>") for x in re.findall(r"<ol>.*?</ol>", c26_full["html"], flags=re.S)], [14, 5, 5])
        check("papers: its card says what the text is -- the paper as seated -- and not that the author wrote it so; every other research-tree paper keeps the author's lead",
              (c26_full["note"].startswith("the paper as seated, from the repository's research tree rather than the store"),
               "as the author wrote it" in c26_full["note"],
               all(p["note"].startswith("the paper as the author wrote it") for p in full_papers if p["slug"] not in ("constants", "pirm", "vaidya") and p.get("tree"))),
              (True, False, True))
    pirm_full = next((p for p in full_papers if p["slug"] == "pirm"), None)
    if pirm_full:
        pirm_dir = os.path.join(REPO, "research/warp-drive/paper/pirm")
        pirm_lines = open(os.path.join(pirm_dir, "PAPER.md"), encoding="utf-8").read().split("\n")
        with open(os.path.join(pirm_dir, "FIGURES.tsv"), encoding="utf-8") as fh:
            pirm_figs = [(os.path.basename(r["file"]), r["md5"]) for r in csv.DictReader(fh, delimiter="\t")]
        check("papers: the positive-geometry index paper cites nothing from the books, measured by the guard with its own section marks excluded",
              (pirm_full["book_citations"], pirm_full["own_section_marks"], pirm_full["own_terms"]), ([], [r"§\s?\d"], []))
        check("papers: its render carries every heading of the source, its seven tables and its three figures",
              ([h["text"] for h in pirm_full["headings"]], pirm_full["html"].count("<table"), pirm_full["html"].count("<img ")),
              ([re.sub(r"[*_`]", "", ln.lstrip("#").strip()) for ln in pirm_lines if ln.startswith("#")], 7, 3))
        check("papers: its figures are the three its own figure record names, md5 for md5",
              sorted((os.path.basename(f["file"]), f["md5"]) for f in pirm_full["figures"]), sorted(pirm_figs))
        check("papers: its six results are one list numbered through, and a subscript written with an underscore is printed as written, not as emphasis",
              ([x.count("<li>") for x in re.findall(r"<ol>.*?</ol>", pirm_full["html"], flags=re.S)], "G_N" in pirm_full["html"], "1/X_d" in pirm_full["html"],
               [x for x in re.findall(r"<i>(.*?)</i>", pirm_full["html"], flags=re.S) if "_" in x]),
              ([6], True, True, []))
        pirm_tables = re.findall(r"<table.*?</table>", pirm_full["html"], flags=re.S)
        check("papers: its ledger is a column of labels and four columns of prose, heading and cells marked to wrap, and its table of counts has no such column",
              (pirm_tables[5].count('<th class="wrap">'), pirm_tables[5].count('<td class="wrap">'), pirm_tables[5].count("<td>"), pirm_tables[1].count('class="wrap"')),
              (4, 32, 8, 0))
        check("papers: its card says the paper as seated, as the twenty-six constants paper's does",
              (pirm_full["note"].startswith("the paper as seated, from the repository's research tree rather than the store"), "as the author wrote it" in pirm_full["note"]),
              (True, False))
    # the eighteenth: the reader's edition of the five-dimensional Vaidya paper, 10.6 MB of text read in chapters:
    # its record carries the title block, abstract and contents and no chapter's text; each chapter, appendix and
    # the references is a file of its own, rendered by the edition's renderer, named by its printed label
    vd = pp[17]
    vd_full = next((p for p in full_papers if p["slug"] == "vaidya"), None)
    vd_src, vd_pdf = "research/warp-drive/paper/reader/PAPER.md", "research/warp-drive/paper/pdf/FIVE-DIMENSIONAL-VAIDYA-READERS-EDITION.pdf"
    vd_raw = open(os.path.join(REPO, vd_src), "rb").read()
    check("papers: the reader's edition is read from the research tree with its last commit and its md5, under its own title and byline",
          (vd["tree"]["path"], vd["tree"]["commit"], vd["md5"], vd["title"], vd["subtitle"], vd["held"]),
          ("research/paper/reader/PAPER.md", _git_last_commit(vd_src), hashlib.md5(vd_raw).hexdigest(),
           "Five-Dimensional Vaidya Black Holes as High-Frequency Limits of Vacuum Spacetimes", "Matthew Lach · Independent Researcher · December 2026", True))
    vd_front, vd_pieces = edition_split(vd_raw.decode("utf-8"))
    check("papers: its source cuts into 12 Parts, 58 chapters, two appendices and the references, and the pieces join to the source byte for byte",
          (sum(1 for c in vd_pieces if c["opens"]), [sum(1 for c in vd_pieces if c["kind"] == k) for k in ("chapter", "appendix", "references")],
           ("\n".join([vd_front] + [c["md"] for c in vd_pieces])).encode("utf-8") == vd_raw),
          (12, [58, 2, 1], True))
    if vd_full:
        vc = vd_full["contents"]
        check("papers: its contents are one entry per Part, chapter and appendix and the references, each with its printed label, title, address, file and md5",
              ([sum(1 for e in vc if e["kind"] == k) for k in ("part", "chapter", "appendix", "references")], vd["contents"],
               all(e["label"] and e["title"] and e["id"] and e["file"] and len(e["md5"]) == 32 for e in vc),
               (vd_full["edition"]["parts"], vd_full["edition"]["chapters"], vd_full["edition"]["appendices"], vd_full["edition"]["references"])),
              ([12, 58, 2, 1], 73, True, (12, 58, 2, 1)))
        check("papers: every address is the one its printed label gives -- chapter-12, appendix-a, part-v, references -- and none is pandoc's",
              (edition_ids_stable(vc), [e["id"] for e in vc if e["label"] in ("12", "Appendix A", "Part V", "References")]),
              ([], ["part-v", "chapter-12", "appendix-a", "references"]))
        moved = [dict(e, title=e["title"] + ", retitled") for e in vc]
        check("papers: a title edited moves no address; an address taken from a title, a repeated one or a renumbered label is refused (negative controls)",
              (edition_ids_stable(moved), bool(edition_ids_stable([dict(vc[1], id="introduction")])), bool(edition_ids_stable([vc[1], vc[1]])),
               bool(edition_ids_stable([dict(vc[1], label="2")])), edition_id("chapter", "12"), edition_id("appendix", "Appendix A"), edition_id("part", "Part V")),
              ([], True, True, True, "chapter-12", "appendix-a", "part-v"))
        vd_files = {e["file"]: e["md5"] for e in vc}
        check("papers: the record carries no chapter's text -- it is under 64 KB -- and each of the 61 chapter files holds its recorded md5",
              (len(json.dumps(vd_full, ensure_ascii=False).encode("utf-8")) < 65536, len(vd_files),
               [f for f, m in vd_files.items() if not os.path.isfile(os.path.join(OUT, f)) or _md5(os.path.join(OUT, f)) != m]),
              (True, 61, []))
        vd_pmd5 = hashlib.md5(open(os.path.join(REPO, vd_pdf), "rb").read()).hexdigest()
        check("papers: its PDF is the file beside its page, the repository's render at the commit that last changed it, and no witness is claimed",
              (vd_full["pdf"]["file"], vd_full["pdf"]["bytes"], vd_full["pdf"]["md5"], vd_pmd5, vd_full["pdf"]["commit"], "witness" in vd_full["pdf"],
               vd_full["pdf"]["release"].startswith("the repository's render, at the commit that last changed it")),
              ("papers/vaidya/FIVE-DIMENSIONAL-VAIDYA-READERS-EDITION.pdf", 20143726, "882a35b269c528babb05eb11e981a4b0", "882a35b269c528babb05eb11e981a4b0",
               _git_last_commit(vd_pdf), False, True))
        vd_own = RESEARCH_PAPERS[vd_src]["own_terms"]
        check("papers: its card says what the text is -- the reader's edition as assembled -- and not that the author wrote it so",
              (vd_full["note"].startswith("the reader's edition as assembled, from the repository's research tree"), "as the author wrote it" in vd_full["note"]), (True, False))
        check("papers: the renderer and pandoc are recorded, and the renderer's md5 is the file's",
              (vd_full["edition"]["renderer"], vd_full["edition"]["renderer_md5"], vd_full["edition"]["pandoc"]),
              ("research/paper/reader/render/build_html.py", _md5(os.path.join(REPO, "research/warp-drive/paper/reader/render/build_html.py")), "3.1.3"))
        check("papers: it cites nothing from the books once its own terms are excused -- its numbered sections, the mathematical bundles and the section sign in its quotation of Hintz",
              (vd_full["book_citations"], sorted(vd_own), unexcused_hits(vd_raw.decode("utf-8"), vd_own)),
              ([], sorted([r"\b[Ss]ections?\s+\d", r"\bbundles?\b", r"§\s?\d"]), []))
        check("papers: its terms are excused narrowly: a lower-case section, a section sign outside the quotation and a member's name still hit (negative controls)",
              (unexcused_hits("as in section 4 of the record", vd_own), unexcused_hits("see §4.2 of the volume", vd_own), unexcused_hits("see Section 4.2 and the bundle", vd_own),
               unexcused_hits("Hintz: the discussion in §3.7 applies with only straightforward notational modifications", vd_own), unexcused_hits("as LW1-ground.py prints", vd_own)),
              ([r"\b[Ss]ections?\s+\d"], [r"§\s?\d"], [], [], [r"LW1-"]))
        vd_rend = subprocess.run(["git", "log", "-1", "--format=%H", "--", "research/warp-drive/paper/reader/render/build_html.py"], cwd=REPO, capture_output=True, text=True).stdout.strip()
        vd_rdate = source_lastmod(["research/warp-drive/paper/reader/render/build_html.py"])
        saved = dict(_SHALLOW)
        _SHALLOW["set"] = {vd_rend}
        vd_bound = source_lastmod(["research/warp-drive/paper/reader/render/build_html.py"])
        _SHALLOW.clear()
        _SHALLOW.update(saved)
        check("papers: a source whose last commit is a shallow clone's boundary is undated, as is one whose bytes are not the record's; its page, PDF and chapters are dated by their own last commits (negative controls)",
              (vd_rdate is None, vd_rend in shallow_commits(), vd_bound, source_lastmod([vd_src], ["0" * 32]), vd_full["lastmod"],
               all(v is None or _W3C_DATE.match(v) for v in vd_full["lastmod"].values())),
              (vd_rend in shallow_commits(), vd_rend in shallow_commits(), None, None, paper_lastmod(vd_full), True))
    # the papers as plain pages: each a second serialisation of its record, at an address of its own, with the
    # tags a scholarly index reads. Checked on the records as data/papers.js holds them
    held_papers = [q for q in full_papers if q.get("held")]
    if held_papers and all(q.get("page") for q in held_papers):
        import xml.etree.ElementTree as ET
        pages = search_pages(full_papers)
        txt = {rel: b.decode("utf-8") for rel, b in pages.items()}
        ppage = {q["slug"]: txt["data/" + q["page"]] for q in held_papers}
        chapter_pages = {"data/" + e["page"] for q in held_papers for e in q.get("contents", []) if e["kind"] != "part"}
        pmeta = {q["slug"]: paper_page_meta(q) for q in held_papers}
        home = open(os.path.join(REPO, "public", "index.html"), encoding="utf-8").read()

        def tag(slug, name):
            return re.findall(r'<meta name="%s" content="([^"]*)">' % name, ppage[slug])

        def ld_of(t):
            return json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', t, re.S).group(1).replace("<\\/", "</"))
        check("pages: every held paper has a plain page in the directory of its PDF and figures, the list links each once in the papers' order, and the index records every file with its md5",
              (len(ppage), re.findall(r'<li><h2><a href="([^"]+)">', txt[PAGES_LIST]), sorted((f["file"], f["md5"]) for f in index["papers"]["pages"]["files"])),
              (18, ["%s/%s" % (q["slug"], PAGE_NAME) for q in held_papers], sorted((rel, hashlib.md5(b).hexdigest()) for rel, b in pages.items())))
        check("pages: a page's citation title is its paper's title, and its one author the name the paper's own title block prints",
              [q["slug"] for q in held_papers if not (tag(q["slug"], "citation_title") == [_attr(q["title"])] and tag(q["slug"], "citation_author") == [SITE_AUTHOR_NAME] and pmeta[q["slug"]]["names_author"])], [])
        check("pages: the date is the one the paper's byline prints, written as a scholarly index reads it; the three papers that print none carry the day each first went onto the site",
              {q["slug"]: (tag(q["slug"], "citation_publication_date") or [None])[0] for q in held_papers},
              {"lowdin": "2026/9/19", "three-body": "2026/9/19", "languages": "2026/9/12", "indexes": "2026/9/20", "closure-law": "2026/9/24", "lattice": "2026/9/24",
               "bracket": "2026/9/24", "polarisation-ratio": "2026/9/24", "tower": "2026/9/24", "order-recovery": "2026/9/24",
               "parent-term-wall": "2026/9/24", "chemical-index": "2026/9/24", "occupation-law": "2026/9/24", "closure-beyond": "2026/9/24",
               "everything-is-relative": "2026/10/16", "constants": "2026/12/4", "pirm": "2026/12/4", "vaidya": "2026"})
        check("pages: exactly those three say so: each prints no date of its own, carries the same day as the date it went online, and states in its footer and in the list what that date is; no other page does",
              (sorted(q["slug"] for q in held_papers if tag(q["slug"], "citation_online_date")), [s for s in FIRST_ON_SITE if pmeta[s]["date"]],
               [s for s in FIRST_ON_SITE if not (tag(s, "citation_online_date") == tag(s, "citation_publication_date") == ["%d/%d/%d" % FIRST_ON_SITE[s]]
                                                 and "The paper prints no date. The date this page gives for it, %s, is the day it first went onto this site" % _day(FIRST_ON_SITE[s]) in ppage[s])],
               sorted(q["slug"] for q in held_papers if "The paper prints no date" in ppage[q["slug"]]),
               txt[PAGES_LIST].count("on this site from "), txt[PAGES_LIST].count(html_escape(SITE_AUTHOR_NAME + " · on this site from " + _day(FIRST_ON_SITE["indexes"])))),
              (sorted(FIRST_ON_SITE), [], [], sorted(FIRST_ON_SITE), 3, 1))
        measured = {s: first_on_site(s) for s in FIRST_ON_SITE}
        check("pages: that day is the date of the first commit that put the paper in data/papers.js, asked of the repository's history (a shallow clone cannot be asked, and says so)",
              {s: (FIRST_ON_SITE[s] if d == "shallow" else d) for s, d in measured.items()}, FIRST_ON_SITE)
        if "shallow" in measured.values():
            print("    (this clone is shallow: the three dates were not measured here)")
        check("pages: a PDF is named only where the paper carries one, by its absolute address in the page's own directory, and the file there has the recorded md5",
              ([q["slug"] for q in held_papers if tag(q["slug"], "citation_pdf_url") != ([SITE_URL + "data/" + q["pdf"]["file"]] if q.get("pdf") else [])],
               [q["slug"] for q in held_papers if q.get("pdf") and (os.path.dirname(q["pdf"]["file"]) != os.path.dirname(q["page"]) or _md5(os.path.join(OUT, q["pdf"]["file"])) != q["pdf"]["md5"])],
               sum(1 for q in held_papers if q.get("pdf"))), ([], [], 15))
        check("pages: no page runs a script: the one script element of each is its JSON-LD, which parses and gives the paper's title, its author, its own address, and a date exactly where the page has one",
              ([rel for rel, t in txt.items() if t.count("<script") != (1 if rel.endswith(".html") and rel not in chapter_pages else 0)],
               [q["slug"] for q in held_papers if not (lambda d: d["name"] == q["title"] and d["author"]["name"] == SITE_AUTHOR_NAME and d["url"] == SITE_URL + "data/" + q["page"]
                                                       and d.get("datePublished") == (lambda t: _ld_date(t) if t else None)(pmeta[q["slug"]]["date"] or pmeta[q["slug"]]["site_date"]))(ld_of(ppage[q["slug"]]))]), ([], []))
        check("pages: each page names its own address as canonical, has a description of %d to %d characters and a cut one is marked, and addresses every figure beside itself, where the file is" % (DESCRIPTION_MIN, DESCRIPTION_CHARS),
              ([q["slug"] for q in held_papers if '<link rel="canonical" href="%sdata/%s">' % (SITE_URL, q["page"]) not in ppage[q["slug"]]],
               [q["slug"] for q in held_papers if not (pmeta[q["slug"]]["description"] and DESCRIPTION_MIN <= len(pmeta[q["slug"]]["description"]) <= DESCRIPTION_CHARS)],
               [q["slug"] for q in held_papers if 'src="data/' in ppage[q["slug"]] or not all(
                   not src.startswith(("/", "..", "data/")) and "://" not in src and os.path.isfile(os.path.join(OUT, os.path.dirname(q["page"]), src)) for src in re.findall(r'<img src="([^"]+)"', ppage[q["slug"]]))],
               sum(len(re.findall(r"<img ", t)) for t in ppage.values()) == sum(1 for q in held_papers for f in q["figures"] if f.get("held"))),
              ([], [], [], True))
        check("pages: every link in a paper's text is a whole address, so it leads from the plain page where it leads from the explorer",
              [q["slug"] for q in held_papers if any(not re.match(r"https?://|mailto:", h) for h in re.findall(r'<a\b[^>]*?href="([^"]*)"', q["html"]))], [])
        # the sitemap names the Warp page twice, by its address and in its own description, by the author's decision of 2026-12-23
        named = lambda rel, t: re.search(r"(?i)\bwarp\b|warp-drive", t.replace("%s%s</loc>" % (SITE_URL, warpmap.PAGE), "", 1).replace(" the warp map,", "", 1) if rel == SITEMAP else t)
        check("pages: outside the paper's own text a page cites nothing from the books, the list cites nothing, and no page names the tree, the sitemap's two mentions of the Warp page excepted -- and a third there, or one on any page, still hits (negative control)",
              ([q["slug"] for q in held_papers if private_hits(re.sub(r'<nav class="ed-contents".*?</nav>', "", paper_page(dict(q, html="")).decode("utf-8"), flags=re.S))], private_hits(txt[PAGES_LIST]),
               [rel for rel, t in txt.items() if named(rel, t)],
               [bool(named(rel, txt[rel] + s)) for rel, s in ((SITEMAP, " the warp map,"), (SITEMAP, "warp-drive"), (PAGES_LIST, " the warp map,"))]), ([], [], [], [True] * 3))
        own_of = {sp["slug"]: sp.get("own_terms") or {} for sp in RESEARCH_PAPERS.values()}
        check("pages: a chapter's page, outside its text, passes the guard with its paper's own terms excused as narrowly as in the text -- its head, its steps and its footer -- and a register named in its footer still hits (negative control)",
              ([rel for q in held_papers if q.get("contents") for rel in sorted(chapter_pages) if rel.startswith("data/" + os.path.dirname(q["page"]) + "/")
                and unexcused_hits(re.sub(r"<article\b.*?</article>", "", txt[rel], flags=re.S), own_of.get(q["slug"], {}))],
               [unexcused_hits(re.sub(r"<article\b.*?</article>", "", txt[rel].replace("</footer>", "register 1706</footer>"), flags=re.S), own_of.get(q["slug"], {}))
                for q in held_papers if q.get("contents") for rel in sorted(chapter_pages)[:1]]),
              ([], [[r"\b[Rr]egisters?\s+\d"]]))
        locs = [e.text for e in ET.fromstring(pages[SITEMAP]).iter("{http://www.sitemaps.org/schemas/sitemap/0.9}loc")]
        check("pages: the sitemap is well-formed and names the explorer, the Warp page, the list, every page, every PDF and every chapter's page, each once, each under the site's address and none needing an escape",
              (locs == [SITE_URL, SITE_URL + warpmap.PAGE, SITE_URL + PAGES_LIST] + [u for q in held_papers for u in [SITE_URL + "data/" + q["page"]] + ([SITE_URL + "data/" + q["pdf"]["file"]] if q.get("pdf") else [])
                                                            + [SITE_URL + "data/" + e["page"] for e in q.get("contents", []) if e["kind"] != "part"]],
               len(locs), len(set(locs)), all(re.fullmatch(r"[A-Za-z0-9:/._-]+", u) and u.startswith(SITE_URL) for u in locs),
               ("Sitemap: %s%s" % (SITE_URL, SITEMAP)) in pages[ROBOTS].decode("utf-8")), (True, 97, 97, True, True))
        # a paper read in chapters: its page is the one a scholarly index reads, and each chapter's page is a page
        # a reader lands on, never a second article
        vq = next((q for q in held_papers if q.get("contents")), None)
        if vq:
            c12 = "data/%s/chapter-12/%s" % (os.path.dirname(vq["page"]), PAGE_NAME)
            check("pages: the reader's edition has its own page with the bibliographic tags, and each of its 61 chapters, appendices and references a page of its own, canonical to itself, linked up, before and after, with no bibliographic tag and no script",
                  (edition_page_faults(vq, pages), len(chapter_pages), len(chapter_pages & set(pages)), c12 in pages), ([], 61, 61, True))
            bad = dict(pages, **{c12: pages[c12].replace(b"<head>", b'<head>\n<meta name="citation_title" content="x">', 1)})
            nos = dict(pages, **{c12: pages[c12].replace(b"</body>", b"<script>1</script></body>", 1)})
            lost = {rel: b for rel, b in pages.items() if rel != c12}
            # Chapter 12 opens no Part, so its masthead is its one <h1>: taken away it has none, and a second added makes two
            noh = dict(pages, **{c12: pages[c12].replace(b'<h1 class="ed-mast">', b'<p class="ed-mast">', 1)})
            twoh = dict(pages, **{c12: pages[c12].replace(b'<article class="paper paper-edition">', b'<article class="paper paper-edition">\n<h1>x</h1>', 1)})
            check("pages: a chapter's page that carries a bibliographic tag or a script, carries no <h1> or two, or is missing, fails (negative controls)",
                  ([f for f in edition_page_faults(vq, bad) if "bibliographic tag" in f], [f for f in edition_page_faults(vq, nos) if "script" in f],
                   edition_page_faults(vq, noh), edition_page_faults(vq, twoh), edition_page_faults(vq, lost)),
                  (["%s: carries a bibliographic tag" % c12], ["%s: carries a script element" % c12],
                   ["%s: carries 0 <h1>, not one" % c12], ["%s: carries 2 <h1>, not one" % c12], ["%s: missing" % c12]))
            check("pages: its own page says 2026 to a scholarly index and 2026-12 to JSON-LD -- its byline prints the month, and no day is supplied -- and it is not dated by the day it went online",
                  (tag(vq["slug"], "citation_publication_date"), ld_of(ppage[vq["slug"]]).get("datePublished"), pmeta[vq["slug"]]["date"], pmeta[vq["slug"]]["site_date"],
                   vq["slug"] in FIRST_ON_SITE, tag(vq["slug"], "citation_online_date")),
                  (["2026"], "2026-12", (2026, 12, None), None, False, []))
            check("pages: the largest plain file is under 10 MB", max(len(b) for b in pages.values()) < 10 * 1024 * 1024, True)
        sm = pages[SITEMAP]
        check("pages: the sitemap holds to the sitemaps.org 0.9 protocol, and names what the records name, each with the record's lastmod",
              (sitemap_faults(sm), sitemap_coverage(sm, full_papers)), ([], ([], [], [])))
        check("pages: the explorer, the Warp page and the list carry no lastmod; every other address is dated exactly where its record is",
              (sitemap_urls(full_papers)[:3], [u for u, d in sitemap_urls(full_papers) if d and not _W3C_DATE.match(d)],
               sum(1 for _u, d in sitemap_urls(full_papers) if d) == sm.count(b"<lastmod>")),
              ([(SITE_URL, None), (SITE_URL + warpmap.PAGE, None), (SITE_URL + PAGES_LIST, None)], [], True))
        check("pages: the Warp page the sitemap names is on the site, is what tools/warpmap.py makes of the map it names, and gives this site's address as its own",
              (warpmap.page_faults(warpmap.read_page() or b""), warpmap.SITE_URL), ([], SITE_URL))
        if vq:
            c12u = (SITE_URL + c12).encode("utf-8")
            first = re.search(rb"<url>.*?</url>\n", sm).group(0)
            many = (b'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                    + b"".join(b"<url><loc>%sp%d</loc></url>\n" % (SITE_URL.encode("utf-8"), k) for k in range(SITEMAP_MAX_URLS + 1)) + b"</urlset>\n")
            check("pages: a sitemap missing a chapter's page, naming a relative address, one outside the site, one twice, an unescaped ampersand, a lastmod not a W3C date, or 50,001 addresses, fails (negative controls)",
                  (sitemap_coverage(re.sub(rb"<url><loc>" + re.escape(c12u) + rb"</loc>.*?</url>\n", b"", sm), full_papers)[0],
                   [bool(sitemap_faults(x)) for x in (sm.replace(b"<loc>" + SITE_URL.encode("utf-8"), b"<loc>", 1),
                                                      sm.replace(b"<loc>" + SITE_URL.encode("utf-8"), b"<loc>https://example.org/", 1),
                                                      sm.replace(first, first + first, 1),
                                                      sm.replace(b"index.html</loc>", b"index.html?a&b</loc>", 1),
                                                      sm.replace(b"</loc></url>", b"</loc><lastmod>13/12/2026</lastmod></url>", 1),
                                                      many)]),
                  ([SITE_URL + c12], [True] * 6))
        # The sitemap's own head (see sitemap_head): what Bing's site scan asked of sitemap.xml read as a page, held
        # here both ways -- as the XML a sitemap reader parses and as the page a checker reads -- with its controls.
        check("pages: the sitemap carries its own head before its first <url>, in the protocol's extension slot -- an XHTML <html lang=\"en\"> with a title, "
              "a description and one <h1> -- and read as a page it has the language, the title, a description of %d to %d characters and the one <h1> Bing's site scan asked of it"
              % (DESCRIPTION_MIN, DESCRIPTION_CHARS),
              (sitemap_head_faults(sm), sitemap_as_page(sm), sm.index(b"<html ") < sm.index(b"<url>"), sm.count(sitemap_head().encode("utf-8"))),
              ([], ("en", SITEMAP_TITLE, SITEMAP_DESCRIPTION, 1), True, 1))
        hd, one = sitemap_head().encode("utf-8"), re.search(rb"<url>.*?</url>\n", sm).group(0)
        bare = sm.replace(hd, b"", 1)
        late = bare.replace(one, one + hd, 1)
        check("pages: a sitemap whose head is missing, stands after a <url>, is doubled, or loses its language, its title or its description, or carries a second <h1> or a "
              "description over %d characters, fails; one with no head still holds to the protocol, which does not ask for one, and one with the head after a <url>, an element "
              "of no namespace or an element of the protocol's own before the first <url>, does not (negative controls)" % DESCRIPTION_CHARS,
              ([bool(sitemap_head_faults(x)) for x in (bare, late, sm.replace(hd, hd + hd, 1), sm.replace(b' lang="en" xml:lang="en"', b"", 1),
                                                       re.sub(rb"<title>.*?</title>", b"", sm, count=1), sm.replace(b'<meta name="description"', b'<meta name="summary"', 1),
                                                       sm.replace(b"</h1>", b"</h1><h1>x</h1>", 1), sm.replace(b'content="Every', b'content="' + b"x" * 20 + b"Every", 1))],
               sitemap_faults(bare),
               [bool(sitemap_faults(x)) for x in (late, bare.replace(one, b'<note xmlns="">x</note>\n' + one, 1), bare.replace(one, b"<changefreq>daily</changefreq>\n" + one, 1))]),
              ([True] * 8, [], [True] * 3))
        # What Bing Webmaster Tools counts as errors on a page (2026-12-22): no <h1>, more than one, and a
        # description outside 25 to 160 characters. Every plain page and the explorer's own page, held to all three.
        desc_of = lambda t: _unescape((re.search(r'<meta name="description" content="([^"]*)">', t) or [None, ""])[1])
        html_pages = dict({rel: t for rel, t in txt.items() if rel.endswith(".html")}, **{"index.html": home})
        check("pages: every page, the explorer's among them, carries exactly one <h1> and a description of %d to %d characters" % (DESCRIPTION_MIN, DESCRIPTION_CHARS),
              ([rel for rel, t in html_pages.items() if len(re.findall(r"<h1\b", t)) != 1],
               [rel for rel, t in html_pages.items() if not DESCRIPTION_MIN <= len(desc_of(t)) <= DESCRIPTION_CHARS], len(html_pages)),
              ([], [], len(chapter_pages) + len(held_papers) + 2))
        # What Bing's guidelines ask of a page's structure besides (2026-12-22): an outline of headings that skips no level
        # going down, and alt text on every image, each figure set with its caption. Every page, the explorer's among them
        def skipped(t):
            lv = [int(x) for x in re.findall(r"<h([1-6])\b", t[t.find("<body"):])]
            return [(a, b) for a, b in zip(lv, lv[1:]) if b > a + 1]
        no_alt = lambda t: re.findall(r'<img\b(?![^>]*\balt="[^"]+")[^>]*>', t)
        # and an alt that describes the whole figure: never a bare label, and every panel a caption names at the start
        # of a sentence named in the alt too (Graphify's second review of PR #145: 16 of 18 such figures missed one)
        mark = re.compile(r"(?:\A|[.!?]\s+)(\([a-h]\)|(?:Centre left|Centre right|Left|Right|Upper|Lower|Top|Bottom|Centre|Inset):|Below,|The inset)")
        def short_alt(t):
            out = re.findall(r'\balt="Fig(?:ure|\.)\s*\d+[a-z]?\.?"', t)
            for f in re.finditer(r"<figure>(.*?)<figcaption>(.*?)</figcaption>", t, re.S):
                a = _unescape((re.search(r'\balt="([^"]*)"', f.group(1)) or [None, ""])[1])
                c = re.sub(r"\AFig(?:ure|\.)\s*\d+[a-z]?\.\s*", "", re.sub(r"\s+", " ", _unescape(re.sub(r"<[^>]+>", "", f.group(2)))).strip())
                ms = mark.findall(c)
                out += [c[:40]] if len(ms) > 1 and any(x not in a for x in ms) else []
            return out
        check("pages: no page skips a heading level going down, every image carries alt text, no alt stops mid-sentence or is a bare label or leaves out a panel its caption names, "
              "and every figure has its caption; an <h3> under the <h1>, an empty alt, an image with none, a label for an alt and an alt naming one panel of two fail (negative controls)",
              ([rel for rel, t in html_pages.items() if skipped(t)], [rel for rel, t in html_pages.items() if no_alt(t)]
               + [rel for rel, t in html_pages.items() if re.search(r'\balt="[^"]*\u2026"', t)]
               + [(rel, x) for rel, t in html_pages.items() for x in short_alt(t)]
               + ([] if len(short_alt('<img src="a.png" alt="Figure 1b"><figure><img src="b.png" alt="(a) A."><figcaption>Figure 2. (a) A. (b) B.</figcaption></figure>')) == 2 else ["controls"]),
               sum(t.count("<figure>") for t in html_pages.values()), sum(t.count("<figcaption>") for t in html_pages.values()),
               skipped("<body><h1>T</h1><h3>S</h3>"), len(no_alt('<img src="a.png" alt=""><img src="b.png">'))),
              ([], [], PAGE_FIGURES, PAGE_FIGURES, [(1, 3)], 2))
        check("pages: on disk every plain file is the one data/papers.js makes, byte for byte",
              [rel for rel, b in pages.items() if not (_page_dest(rel, OUT) and os.path.isfile(_page_dest(rel, OUT)) and open(_page_dest(rel, OUT), "rb").read() == b)], [])
        check("pages: the explorer's own page links the list in its header, where a crawler that runs no script finds it and not only in a closed dialog, names its own address as canonical, and asks for the fonts the plain pages ask for",
              (bool(re.search(r'<header id="topbar">(?:(?!</header>).)*<a [^>]*href="%s"' % re.escape(PAGES_LIST), home, re.S)), '<link rel="canonical" href="%s">' % SITE_URL in home, SITE_FONTS in home), (True, True, True))
        check("pages: a paper that prints no date and is not in the table gets none whatever else its text dates, and a description is cut at a word and marked",
              (paper_page_meta({"html": "<h1>T</h1>\n<p><b>%s</b> — Independent</p>\n<hr>\n<p>Received 3 March 2021.</p>" % SITE_AUTHOR_NAME})["date"],
               paper_page_meta({"html": "<h1>T</h1>\n<p><b>%s</b></p>\n<p>%s · 3 March 2021</p>\n<hr>" % ("word " * 80, SITE_AUTHOR_NAME)})),
              (None, {"date": (2021, 3, 3), "names_author": True, "description": ("word " * 31).strip() + "…", "site_date": None}))
        check("pages: a date the byline prints comes before the table: a paper named in it that prints one carries the printed date and no other",
              (lambda m: (m["date"], m["site_date"]))(paper_page_meta({"slug": "lowdin", "html": "<h1>T</h1>\n<p><b>%s</b> · 3 March 2021</p>\n<hr>" % SITE_AUTHOR_NAME})),
              ((2021, 3, 3), None))
    check("papers: the inline tags a paper writes as HTML are set as markup where they are bare and balanced, a code span and anything else in angle brackets stay text, and an abstract's wrapper is not printed",
          [md_to_html(t, {"img": lambda a, b: ""})[0] for t in ("z<sup>q</sup> and <X>", "`a<sup>b</sup>` and <b>open", "<div class='abstract'><b>Abstract.</b> A < B.</div>")],
          ["<p>z<sup>q</sup> and &lt;X&gt;</p>", "<p><code>a&lt;sup&gt;b&lt;/sup&gt;</code> and &lt;b&gt;open</p>", '<p class="abstract"><b>Abstract.</b> A &lt; B.</p>'])
    check("papers: so read, the three-body paper's abstract and the lattice paper's superscript print no tag as text, and the index paper's <X> is still text",
          tuple(next((q["html"].count(x) for q in full_papers if q["slug"] == sl), None) for sl, x in (("three-body", "&lt;div"), ("three-body", '<p class="abstract"><b>Abstract.</b>'), ("lattice", "&lt;sup&gt;"), ("lattice", "<sup>q</sup>"), ("indexes", "&lt;X&gt;"))),
          (0, 1, 0, 1, 2))
    check("papers: a byline is the name in bold and then the middle dot; a standfirst that itself prints a middle dot is not one, and the occupation-law paper's card carries its byline",
          (_paper_byline("# T\n\n**The rule ν = n − a·√r is a minimum.**\n\n**A. Author** · Somewhere · 1 January 2026\n"),
           next((q["subtitle"] for q in full_papers if q["slug"] == "occupation-law"), None)),
          ("A. Author · Somewhere · 1 January 2026", "Matthew Lach · Independent Researcher · 24 September 2026"))
    # a loose list: before this was read, each item of a numbered list written with blank lines between
    # its items was a list of its own, and a browser numbered every one of them 1
    check("papers: a list written with blank lines between its items is one list; a list of the other kind, a paragraph or a rule ends it",
          [md_to_html(t, {"img": lambda a, b: ""})[0] for t in ("1. a\n\n2. b\n\n3. c\n", "1. a\n\n- b\n", "- a\n\n- b\n\ntext\n\n- c\n", "1. a\n\n---\n\n2. b\n")],
          ["<ol><li>a</li><li>b</li><li>c</li></ol>", "<ol><li>a</li></ol>\n<ul><li>b</li></ul>", "<ul><li>a</li><li>b</li></ul>\n<p>text</p>\n<ul><li>c</li></ul>", "<ol><li>a</li></ol>\n<hr>\n<ol><li>b</li></ol>"])
    # a column of prose: every cell of a table had been set on one line, which suits a table of figures and made
    # a table of sentences a few lines each several screens wide (the tower paper's verification record 5,347 px
    # in a frame of 648). A column wraps when its longest body cell, read as text, is over PROSE_CELL characters
    check("papers: a table's column wraps when a cell of its body is over %d characters as text -- heading and every cell marked; at the limit it does not, and markup is not counted" % PROSE_CELL,
          [md_to_html(t, {"img": lambda a, b: ""})[0].count('class="wrap"') for t in (
              "| a | b |\n|---|---|\n| 1 | " + "x" * PROSE_CELL + " |\n",
              "| a | b |\n|---|---|\n| 1 | " + "x" * (PROSE_CELL + 1) + " |\n| 2 | y |\n",
              "| a | b |\n|---|---|\n| 1 | **" + "x" * (PROSE_CELL - 2) + "** |\n",
              "| a | b |\n|---|---|\n| " + "x" * (PROSE_CELL + 1) + " | " + "y" * (PROSE_CELL + 1) + " |\n")],
          [0, 3, 0, 4])
    check("papers: so marked, the tower paper's verification record is three columns of prose and its table of counts none, and in every paper each cell opened is closed",
          ([(t.count('<th class="wrap">'), t.count("<th>")) for q in full_papers if q["slug"] == "tower" for t in re.findall(r"<table.*?</table>", q["html"], flags=re.S)][-1:],
           [(t.count('class="wrap"'), t.count("<td>")) for q in full_papers if q["slug"] == "tower" for t in re.findall(r"<table.*?</table>", q["html"], flags=re.S)][2:3],
           all(q["html"].count("<td") == q["html"].count("</td>") and q["html"].count("<th") - q["html"].count("<thead") == q["html"].count("</th>") for q in full_papers if q.get("html"))),
          ([(3, 0)], [(0, 42)], True))
    check("papers: the tower paper's eight established results and the order-recovery paper's six are each one numbered list, as written",
          [[x.count("<li>") for x in re.findall(r"<ol>.*?</ol>", q["html"], flags=re.S)] for slug in ("tower", "order-recovery") for q in full_papers if q["slug"] == slug],
          [[8], [6, 2, 4, 3]])
    check("papers: an identifier inside a link's target is left to the link: one anchor, its URL whole",
          [_md_inline(t, {"img": lambda a, b: ""}).count("<a ") for t in ("[Deser](https://arxiv.org/abs/gr-qc/0411023v3)", "[Deser](https://arxiv.org/abs/gr-qc/0411023)", "see gr-qc/0411023v3", "doi:10.1007/JHEP02(2016)020.", "X ⊆ cl[L](X); cl[b](X) = X")], [1, 1, 1, 1, 0])
    check("papers: a figure is set as <figure> with its caption, the caption a paragraph of its own or the image's, and an image with no "
          "alt text, or only a label, takes its caption's first sentence, whole and without its label, and the first sentence of each panel the caption names; a mark inside a sentence names no panel; "
          "an image with no caption, a caption the paper gives no label, or a paragraph that opens \"Figure 4 shows\" under the image or after it, is left; a caption written as alt text is shown "
          "and its alt follows the rule, a bare label is not shown; a panel's label takes the paragraph under it that opens with its mark, and no other; a list of figures fills each item's alt; a subtitle two levels under the title is set in its <hgroup>, one level under it is not; ***Label.** text* nests",
          (_figures(['<p><img src="a.png" alt=""></p>', '<p><b>Figure 1.</b> A cat &amp; a "dog".</p>', '<p>Text.</p>']),
           _figures(['<p><img src="b.png" alt="B"> <i>Figure 2. A bird.</i></p>']),
           _figures(['<p><img src="c.png" alt=""></p>', '<p>Text.</p>']),
           _figures(['<p><img src="d.png" alt=""></p>', '<p><i>(b) The same.</i></p>']),
           _figures(['<p><img src="f.png" alt="Figure 5. A cow &amp; a calf." loading="lazy"></p>', '<p><img src="g.png" alt="Figure 1b"></p>']),
           _figures(['<ul><li>Fig. 3 <img src="e.png" alt=""> — a fish.</li><li>plain</li></ul>']),
           _figures(['<p><img src="h.png" alt=""></p>', '<p>Figure 4 shows the cat.</p>']),
           _figures(['<p><img src="i.png" alt=""> Figure 4 shows it.</p>']),
           _figures(['<p><img src="j.png" alt=""></p>', '<p><b>Figure 6.</b> A dog at rest, 2.5 m from Fig. 2. Left: as drawn; right: as measured.</p>']),
           _figures(['<p><img src="k.png" alt=""></p>', '<p><b>Figure 7.</b> (a) Cats by age. Most are young. (b) Dogs by age, all old. The bars are counts.</p>']),
           _figures(['<p><img src="l.png" alt=""></p>', '<p><b>Figure 8.</b> The pair (a) and its mirror. Left: the pair. Right: the mirror (b) of it. The inset shows both.</p>']),
           _figures(['<p><img src="m.png" alt="Figure 2a"></p>', '<p><b>Figure 2.</b> (a) A hen. She sits.</p>']),
           _figures(['<p><img src="n.png" alt="Figure 9b"></p>', '<p><i>(b) A cat seen from above. It sleeps.</i></p>']),
           _figures(['<p><img src="o.png" alt="Figure 9b"></p>', '<p><i>(c) Not its caption.</i></p>']),
           _subtitle('<h1 id="t">T</h1>\n<h3 id="s">S</h3>\n<h2 id="x">X</h2>'), _subtitle('<h1 id="t">T</h1>\n<h2 id="s">S</h2>'),
           _md_inline("***Figure 1.** (a) The chain.*", {"img": lambda a, b: ""})),
          (['<figure><img src="a.png" alt="A cat &amp; a &quot;dog&quot;."><figcaption><b>Figure 1.</b> A cat &amp; a "dog".</figcaption></figure>', '<p>Text.</p>'],
           ['<figure><img src="b.png" alt="B"><figcaption><i>Figure 2. A bird.</i></figcaption></figure>'],
           ['<p><img src="c.png" alt=""></p>', '<p>Text.</p>'],
           ['<p><img src="d.png" alt=""></p>', '<p><i>(b) The same.</i></p>'],
           ['<figure><img src="f.png" alt="A cow &amp; a calf." loading="lazy"><figcaption><b>Figure 5.</b> A cow &amp; a calf.</figcaption></figure>', '<p><img src="g.png" alt="Figure 1b"></p>'],
           ['<ul><li>Fig. 3 <img src="e.png" alt="a fish."> — a fish.</li><li>plain</li></ul>'],
           ['<p><img src="h.png" alt=""></p>', '<p>Figure 4 shows the cat.</p>'],
           ['<p><img src="i.png" alt=""> Figure 4 shows it.</p>'],
           ['<figure><img src="j.png" alt="A dog at rest, 2.5 m from Fig. 2. Left: as drawn; right: as measured."><figcaption><b>Figure 6.</b> A dog at rest, 2.5 m from Fig. 2. Left: as drawn; right: as measured.</figcaption></figure>'],
           ['<figure><img src="k.png" alt="(a) Cats by age. (b) Dogs by age, all old."><figcaption><b>Figure 7.</b> (a) Cats by age. Most are young. (b) Dogs by age, all old. The bars are counts.</figcaption></figure>'],
           ['<figure><img src="l.png" alt="The pair (a) and its mirror. Left: the pair. Right: the mirror (b) of it. The inset shows both."><figcaption><b>Figure 8.</b> The pair (a) and its mirror. Left: the pair. Right: the mirror (b) of it. The inset shows both.</figcaption></figure>'],
           ['<figure><img src="m.png" alt="A hen."><figcaption><b>Figure 2.</b> (a) A hen. She sits.</figcaption></figure>'],
           ['<figure><img src="n.png" alt="A cat seen from above."><figcaption><i>(b) A cat seen from above. It sleeps.</i></figcaption></figure>'],
           ['<p><img src="o.png" alt="Figure 9b"></p>', '<p><i>(c) Not its caption.</i></p>'],
           '<hgroup><h1 id="t">T</h1>\n<p class="subtitle" id="s">S</p></hgroup>\n<h2 id="x">X</h2>', '<h1 id="t">T</h1>\n<h2 id="s">S</h2>',
           "<i><b>Figure 1.</b> (a) The chain.</i>"))
    check("papers: a header that is not flat key: value lines is not taken as front matter, and the text renders whole",
          (_front_matter("---\ntitle: x\n- y\n---\nbody\n"), _front_matter("---\ntitle: \"a \\\"b\\\"\"\nauthor: 'c''d'\n---\nbody\n"), _front_matter("no header\n")),
          (({}, "---\ntitle: x\n- y\n---\nbody\n"), ({"title": 'a "b"', "author": "c'd"}, "body\n"), ({}, "no header\n")))
    check("papers: no backslash escape of any paper survives its render outside code, as GitHub reads them",
          [p["slug"] for p in full_papers if p.get("held") and _MD_ESCAPE.search(re.sub(r"<(pre|code)\b[^>]*>.*?</\1>", "", p["html"], flags=re.S))], [])
    check("papers: no table cell of any paper is cut at an escaped pipe",
          [p["slug"] for p in full_papers if p.get("held") and re.search(r"\\(</t[dh]>|\|)", p["html"])], [])
    for q in full_papers:
        if q.get("held") and q["slug"] in SITE_PAPERS[4:14]:
            check("papers: %s cites nothing from the books, measured by the guard with its own section marks excluded" % q["slug"],
                  (q["book_citations"], q["own_terms"]), ([], []))
    lang = next((p for p in full_papers if p["slug"] == "languages"), None)
    if lang:
        check("papers: the hierarchy law paper cites nothing from the books, measured by the guard with its own section marks excluded",
              (lang["book_citations"], sorted(lang["own_section_marks"])), ([], sorted(_OWN_SECTION_MARKS)))
        check("papers: its render carries every heading of the source", len(lang["headings"]), sum(1 for ln in open(research_path("research/warp-drive/paper/THE-HIERARCHY-LAW.md", warp_root), encoding="utf-8") if ln.startswith("#")))
    check("papers: no path or note the site prints names the research tree's directory or a field",
          [(p["slug"], [h for h in private_hits(json.dumps({k: v for k, v in p.items() if k not in ("html", "book_citations", "own_section_marks", "own_terms")}))
                        if h not in next((s.get("own_terms", set()) for s in RESEARCH_PAPERS.values() if s["slug"] == p["slug"]), set())]) for p in full_papers if p.get("held")],
          [(p["slug"], []) for p in full_papers if p.get("held")])
    check("papers: every figure a held paper cites is carried with its ledger md5", all(p["figures_ok"] for p in pp if p["held"]), True)
    check("papers: the three-body paper cites 3 figures, the Löwdin paper 3 or more",
          (pp[1]["figures"], pp[0]["figures"] >= 3), (3, True))
    html_l, heads_l = md_to_html(open(os.path.join(MEMBERS, "THE-LOWDIN-SOLUTION-2.md"), encoding="utf-8").read(), {"img": lambda a, b: ""})
    src_heads = [ln.lstrip("#").strip() for ln in open(os.path.join(MEMBERS, "THE-LOWDIN-SOLUTION-2.md"), encoding="utf-8") if ln.startswith("#")]
    check("papers: the render carries every heading of the Löwdin paper", len(heads_l), len(src_heads))
    check("papers: no raw markdown heading survives the render", "\n#" in html_l, False)
    fd = index["figure_data"]["equation"]
    check("figure data: one point per scored measured channel", len(fd["rows"]), index["fixtures"]["equation_report"]["channels"])
    check("meta: cite line names the author, the title and the edition", (SITE_AUTHOR in index["meta"]["cite"]["text"], SITE_TITLE in index["meta"]["cite"]["text"]), (True, True))
    check("meta: the site is The Master Index", index["meta"]["title"], "The Master Index")
    nd = index.get("nuclides")
    if nd:
        check("nuclides: 3,558 nuclides of AME2020 Table I, the file's md5 the ledger's own", (nd["nuclides"], nd["source"]["md5"] == nd["source"]["md5_recorded"], bool(nd["source"]["md5_recorded"])), (3558, True, True))
        check("nuclides: 126 species with their banked levels travel with the table", nd["species"], 126)
        cw = nd.get("ciaaw") or {}
        check("nuclides: the CIAAW tables travel with it, 84 weights over 289 isotopes, each file's md5 recorded",
              (cw.get("weights"), cw.get("isotopes"), len(cw.get("weights_md5") or ""), len(cw.get("compositions_md5") or ""), cw.get("doi")),
              (84, 289, 32, 32, "10.1515/pac-2019-0603"))
        cb = ciaaw_block()["fixtures"]
        check("nuclides: water's molar mass from the standard atomic weights, and the most abundant isotopes",
              (cb["water_molar"], cb["revised_2024"], cb["most_abundant"]),
              (18.015, 3, {"1": 1, "6": 12, "7": 14, "8": 16, "26": 56, "40": 90, "82": 208, "92": 238}))
    iso = (index.get("particle_index") or {}).get("isotopes")
    if iso:
        check("isotopes: the site's own index, 3,558 on 3,558 cells at (4, 295, 18), E = 0, the table the ledger's own", (iso["members"], iso["cells"], iso["cell"], iso["E"], iso["site_own"], iso["source_ok"], iso["refused"]), (3558, 3558, {"channel": 4, "height": 295, "width": 18}, 0, True, True, 7))
    check("meta: the edition history is carried, oldest first, every row with a date", all(r["date"] for r in index["meta"]["history"]) and len(index["meta"]["history"]) >= 1, True)
    # the short hash is the build's own length, whatever git is configured to: with core.abbrev forced to 7 both
    # places the build asks git for one still give SHORT_HASH, git's bare %h gives 7 (the negative control), and the
    # history the last build wrote carries that length too, so a record and a rebuild cannot disagree on it
    _saved = {k: os.environ.get(k) for k in ("GIT_CONFIG_COUNT", "GIT_CONFIG_KEY_0", "GIT_CONFIG_VALUE_0")}
    try:
        os.environ.update(GIT_CONFIG_COUNT="1", GIT_CONFIG_KEY_0="core.abbrev", GIT_CONFIG_VALUE_0="7")
        _forced = (len(_git_last_commit("tools/webindex.py") or ""), sorted({len(r["commit"]) for r in _git_history()}))
        _bare = subprocess.run(["git", "log", "-1", "--format=%h", "--", "tools/webindex.py"], cwd=REPO,
                               capture_output=True, text=True).stdout.strip()
    finally:
        for _k, _v in _saved.items():
            if _v is None:
                os.environ.pop(_k, None)
            else:
                os.environ[_k] = _v
    _written = ((read_index(OUT) or {}).get("meta") or {}).get("history") or []
    check("meta: every short hash is %d characters with git told 7; bare %%h is 7 (negative control); the written history %d" % (SHORT_HASH, SHORT_HASH),
          (_forced, len(_bare), sorted({len(r["commit"]) for r in _written})), ((SHORT_HASH, [SHORT_HASH]), 7, [SHORT_HASH]))
    t = index["totals"]
    check("elements populated (LW1-ground.py)", t["populated"], 108)
    check("elements CSV-only (Z = 109 to 120)", t["csv_only"], 12)
    check("rows exported = COORDINATES-2.13 rows", t["rows"], len(spectra.rows))
    check("measured rows", t["measured"],
          sum(1 for r in spectra.rows if r["grade"] == "measured"))
    check("exact rows", t["exact"],
          sum(1 for r in spectra.rows if r["grade"] == "exact"))
    check("witnessed rows", t["witnessed"],
          sum(1 for r in spectra.rows if r["witness"] == "witnessed"))
    pt = full["particles"]
    check("particles: the structural window is [119, 918] m_e (paper section 2)", pt["window"]["m_e"], [119, 918])
    check("particles: the window's occupants, muon and pion, in m_e", [pt["window"]["occupants"]["muon"], pt["window"]["occupants"]["pion"]], [207, 273])
    check("particles: the muon mass PDG 206.7683 from fault 14f-04", pt["muon"]["mass_m_e"]["PDG"], 206.7683)
    check("particles: 27 constants of Lambda_phys parsed", pt["constants"]["count"], 27)
    check("particles: mucf.py's status table read (rows)", len(pt["muon"]["instrument"]["status_table"]) >= 10, True)
    check("particles: the four exotic systems of PART K", [x["system"] for x in pt["antimatter"]["reduced_mass"]["systems"]],
          ["positronium", "hydrogen, antihydrogen", "muonic hydrogen", "antiprotonic helium"])
    check("particles: antiprotonic helium's cell (35, 33)", pt["antiprotonic_helium"]["cell"], [35, 33])
    check("particles: ten PROSE-ONLY rows carried", len(pt["prose_only"]), 10)
    check("particles: neutrino, gluon, Higgs are absent from the corpus",
          [pt["absent"]["terms"][t]["occurrences"] for t in ("neutrino", "gluon", "Higgs")], [0, 0, 0])
    rf = index["references"]
    check("references: the NIST ASD DOI is the corpus's own", rf["nist_asd"]["doi"], "10.18434/T4W30F")
    check("references: arXiv identifiers found (at least 40)", len(rf["arxiv"]) >= 40, True)
    check("references: DOIs found (at least 6)", len(rf["doi"]) >= 6, True)
    check("references: B.1 maps at least 24 species to a compilation", len(rf["spectra_sources"]["by_species"]) >= 24, True)
    lat = index["lattice"]
    check("lattice: sites = 8 * sum Z (charge 1..Z by l 0..7 for every element)",
          lat["sites"], 8 * sum(range(1, lat["Z_max"] + 1)))
    check("lattice: known cells = measured + exact rows", len(lat["known"]),
          sum(1 for r in spectra.rows if r["grade"] in ("measured", "exact")))
    check("lattice: measured cells", lat["counts"]["measured"],
          sum(1 for r in spectra.rows if r["grade"] == "measured"))
    c = index["closure"]
    check("closure held (section 6)", c["held"], 90)
    check("closure admitted", c["admitted"], 126)
    check("closure E", c["E"], 36)
    check("denied cells listed", len(c["denied"]), 36)
    d = c["decomposition"]
    check("the thirty-six decompose 25 forbidden (section 6.1.1)", d["forbidden"], 25)
    check("the thirty-six decompose 11 deferred (section 6.1.1)", d["deferred"], 11)
    check("by subshell: 1d 10, 1p 5, 2d 10, 3d 10, helium's slot 1",
          d["by_subshell"], {"1d": 10, "1p": 5, "2d": 10, "3d": 10,
                             "1s, the slot helium vacates": 1})
    check("every denied cell carries a definition",
          sorted((x["p"], x["g"]) for x in c["denied_cells"]),
          sorted(tuple(x) for x in c["denied"]))
    pl = c["placement"]
    check("E with helium at group 18 (Register 448)", pl["helium_at_18"]["E"], 36)
    check("E with helium at group 2 (Register 448)", pl["helium_at_2"]["E"], 20)
    check("E prices the placement at sixteen cells", pl["priced"], 16)
    check("helium at group 2: the twenty are the 2d and 3d rows",
          pl["helium_at_2"]["denied"],
          [[2, g] for g in range(3, 13)] + [[3, g] for g in range(3, 13)])
    check("axes carry a status", all(a["status"] in STATUS_LEGEND
                                    for a in index["axes"]), True)
    # one status per quantity: the axis table's C(Z) is the instrument's own
    # (RECOVERED), so the ion, channel and cell plates cannot badge it apart
    # from the solver, the provenance dialog and docs/POPULATE.md
    check("axes: C(Z) carries collapse_C's status (RECOVERED)",
          [a["status"] for a in index["axes"] if a["axis"] == "C(Z)"],
          [populate.RECOVERED])
    check("every source md5 matches its record",
          all(s["ok"] for s in index["sources"]), True)
    k = element_record(19, spectra)
    check("K: closure cell held", k["closure"]["cell_held"], True)
    check("K: Janet cell", list(k["janet_cell"]), [4, 0])
    h = element_record(1, spectra)
    check("H I s: equation returns exactly 0 (register 5193)",
          [ch["delta_equation"] for ch in h["channels"] if ch["l"] == 0][0], 0.0)
    og = element_record(118, spectra)
    check("Og: CSV-only, not populated", og["populated"], False)
    check("Og: period 7 group 18", (og["period"], og["group"]), (7, 18))
    uue = element_record(119, spectra)
    zrows = [m for ch in uue["channels"] for m in ch["measured"]]
    check("Z = 119: every row is a filled one, says so, and holds the equation's shift and bound",
          ({m["B_csv_reading"] for m in zrows}, [(m["delta"], m["B_csv"]) for m in zrows[:4]],
           index["b_column"]["meaning"]["filled"]),
          ({"filled"}, [(6.03693, 7), (5.6763, 6), (4.82728, 4), (3.65947, 2)], FILLED_ROW))
    bare = populate.Spectra(populate.DEFAULT_SPECTRA, filled=None)
    check("Z = 119 as the file was built: every B a bare 0, named as a zero and not read as a bound",
          {(populate.csv_B_reading(r), populate.csv_bound(r), r["B"]) for r in bare.channels(119)}, {("zero", None, "0")})
    check("only the rows of Z = 119 and 120 are filled",
          {int(r["Z"]) for r in spectra.rows if r.get("filled")}, {119, 120})
    check("Z = 119: every channel is outside the equation's domain (Z > 103)",
          all(ch["domain"]["validated"] is False for ch in uue["channels"]), True)
    na = element_record(11, spectra)
    na1 = [m for ch in na["channels"] if ch["charge"] == 1 for m in ch["measured"]]
    check("Na I: six rows carry the range of their series' defects, none read as a bound",
          sorted(m["B_csv_range"] for m in na1 if m["B_csv_reading"] == "range"),
          [3e-05, 0.00015, 0.0005, 0.00466, 0.02475, 0.02842])
    check("Na I: the series limit is READ, 41449.451 cm^-1", (na["series_limit"]["value"], na["series_limit"]["status"]),
          (41449.451, populate.READ))
    check("Na I: in the equation's domain; Fe IV outside it (open-shell core at 16 parents)",
          ([ch["domain"]["validated"] for ch in na["channels"] if ch["charge"] == 1 and ch["l"] == 0],
           [ch["domain"]["reasons"] for ch in element_record(26, spectra)["channels"]
            if ch["charge"] == 4 and ch["l"] == 0]),
          ([True], [["open-shell core at 16 parents"]]))
    check("Fe: the record's Lambda cells, 14, of which 5 composable within iron; H has none (one subshell)",
          (element_record(26, spectra)["lambda8_cells"]["count"], element_record(26, spectra)["lambda8_cells"]["composable_within"],
           element_record(1, spectra)["lambda8_cells"]["count"]), (14, 5, 0))
    check("Og carries the record's cells (predicted); Z = 119 has none in the record's table",
          (element_record(118, spectra)["lambda8_cells"]["predicted"], element_record(119, spectra)["lambda8_cells"]),
          (True, None))
    rf = element_record(104, spectra)
    check("Rf: the ground level is NIST's lone level, its ionisation energy ab initio (6.02)",
          (rf["ground_basis"]["levels_held_by_nist"], rf["ground_basis"]["ionisation_energy_eV"]), (1, "(6.02)"))
    check("only Lr to Hs carry a ground basis",
          [z for z in range(1, 109) if element_record(z, spectra)["ground_basis"]], [103, 104, 105, 106, 107, 108])
    check("layout rows", len(index["layout"]), 120)
    check("manifest rows", len(index["manifest"]), 120)

    # --- the relativistic limit and the bounds facet -------------------------
    rel = index["relativistic"]
    check("relativistic: eleven elements read from the paper", len(rel["eleven"]), 11)
    check("relativistic: the eleven resolve to Z in LW1-ground.py",
          all(e["Z"] in populate.LW1.GROUND for e in rel["eleven"]), True)
    check("relativistic: r2-scf entrant table agrees, in order",
          [e["symbol"] for e in rel["sources"]["scf_audit"]["entrants"]],
          [e["symbol"] for e in rel["eleven"]])
    check("relativistic: every one of the eleven carries an entrant channel",
          all("entrant" in e for e in rel["eleven"]), True)
    check("relativistic: the paper's eleven line names the same eleven",
          all(e["symbol"] in rel["sources"]["paper"]["eleven_text"] for e in rel["eleven"]), True)
    check("relativistic: thorium sentence read", bool(rel["thorium"]), True)
    check("relativistic: instrument recorded as held once the record is recovered", rel["instrument"]["held"], bool(rel.get("record")))
    rec = rel.get("record")
    rp = rel.get("repair")
    check("repair: present exactly when the record is", bool(rp), bool(rec))
    if rp:
        check("repair: status RECOVERED, never READ", rp["status"], populate.RECOVERED)
        check("repair: the displaced set is Th, Rf and Ubn -- Th and Rf witnessed, Ubn beyond the last measured element",
              (rp["displaced"], rp["witnessed"], rp["unwitnessed"]), (["Th", "Rf", "Ubn"], ["Th", "Rf"], ["Ubn"]))
        check("repair: at Th the c -> inf entrant departs from nature, at Rf it is the observed channel",
              [d["against_nature"].split(";")[0] for d in rp["detail"] if d["symbol"] in ("Th", "Rf")],
              ["the c \u2192 \u221e entrant departs from the observed channel", "the c \u2192 \u221e entrant is the observed channel"])
        check("repair: the paper's eleven are carried, superseded, and one of them (Rf) is displaced here",
              (rp["paper_eleven"], rp["paper_eleven_displaced_here"]), (["Mn", "Zn", "Ag", "Cd", "Nd", "Pm", "Sm", "Lu", "Hg", "Lr", "Rf"], ["Rf"]))
        check("repair: at eight of the eleven the restart table holds the observed channel", rp["paper_eleven_restart_holds_observed"], 8)
        check("repair: the reconstruction's Hartree-Fock displaced set contains the record's three",
              (rp["reconstruction"]["record_set_within"], rp["reconstruction"]["hf_displaced"]), (True, ["Ce", "Hf", "Th", "Rf", "Ubn"]))
        if rp["scorer"]:
            check("repair: the record's scorer gives 96 of 107 steps at either setting, 73 and 76 configurations",
                  {k: (v["config"], v["step"]) for k, v in rp["scorer"].items()}, {"chain": ("73/107", "96/107"), "chain_cinf": ("76/107", "96/107")})
            check("repair: the step failures swap Rf for Th between the settings",
                  (sorted(set(rp["scorer"]["chain"]["step_failures"]) - set(rp["scorer"]["chain_cinf"]["step_failures"])),
                   sorted(set(rp["scorer"]["chain_cinf"]["step_failures"]) - set(rp["scorer"]["chain"]["step_failures"]))), ([104], [90]))
        check("repair: layout flags exactly the repaired set, and the paper's eleven apart",
              (sorted(e["symbol"] for e in index["layout"] if e["relativistic"]), sum(1 for e in index["layout"] if e["paper_eleven"])),
              (["Rf", "Th", "Ubn"], 11))
    if rec:
        check("record: status RECOVERED, never flattened; the instrument is lowdin/rt", (rec["status"], rec["instrument"].startswith("lowdin/rt")), (populate.RECOVERED, True))
        check("record: four tables -- the chain to 120, the sealed comparison table and restart rows at c -> inf to 108, the chain at c -> inf to 120",
              {k: v["rows"] for k, v in rec["tables"].items()}, {"chain": 119, "restart137": 107, "restart_cinf": 107, "chain_cinf": 119})
        check("record: the record's runs and the extensions are labelled as such", {k: v["kind"] for k, v in rec["tables"].items()}, {"chain": "record", "restart137": "record", "restart_cinf": "extension", "chain_cinf": "extension"})
        sm = rec["summary"]
        check("record: the paper's eleven reproduce from the chain against the sealed comparison table", sm["displaced"]["paper"], ["Mn", "Zn", "Ag", "Cd", "Nd", "Pm", "Sm", "Lu", "Hg", "Lr", "Rf"])
        check("record: at a genuine c -> inf the chain moves at Th, Rf and Ubn; the restart rows at Nd, Pm, Sm, Th, Lr", (sm["displaced"]["chain_cinf"], sm["displaced"]["restart_cinf"]), (["Th", "Rf", "Ubn"], ["Nd", "Pm", "Sm", "Th", "Lr"]))
        check("record: the chain's row against every sealed step the sessions printed: 112 witnessed, 112 reproduce (5 whole rows channel by channel), 6 unwitnessed", (sm["sealed_check"].get("exact", 0) + sm["sealed_check"].get("exact+order", 0) + sm["sealed_check"].get("entrant+depth (margin differs: F61.1)", 0), sm["sealed_check"].get("exact+order", 0), sm["sealed_check"].get("unwitnessed", 0)), (113, 5, 6))
        check("record: at eight of the eleven the sealed comparison table's entrant is the observed one", sum(1 for d in sm["displaced_detail"]["paper"] if d["at_other"] == d["observed"]), 8)
        check("record: thorium takes 6d at c = 137.035999 in both modes and 5f at c -> inf in both", sm["thorium"], {"chain": "6d", "restart137": "6d", "restart_cinf": "5f", "chain_cinf": "5f"})
        check("record: the chain's entrant is the observed gain at 96 of 107 steps to Z = 108, the scorer's own figure", (sm["steps_agreeing_with_observed"]["agree"], sm["steps_agreeing_with_observed"]["scored"]), (96, 107))
        check("record: no chain row differs from a sealed step; the margins that differ are the pre-guard rows (F61.1)", (sm["sealed_check"].get("DIFFERS", 0), sm["sealed_check"].get("entrant only", 0)), (0, 0))
        check("record: the ledger holds 28 files, one partial, and two sealed digests match", (rec["ledger"]["files"], rec["ledger"]["statuses"].get("RECOVERED-PARTIAL"), sorted(rec["ledger"]["sealed_matches"])), (28, 1, ["cinf.py", "t7b_hf.py"]))
        check("record: a caveat carries the finding on the eleven, in the site's words", any(c["id"] == "record-eleven" for c in index["caveats"]), True)
    check("relativistic: the paper's eleven flagged exactly eleven",
          sum(1 for e in index["layout"] if e["paper_eleven"]), 11)
    check("relativistic: Th is not among the paper's eleven", 90 in {e["Z"] for e in rel["eleven"]}, False)
    figs = index["figures"]
    check("figure 5 held and md5 matches extracted/LEDGER.tsv",
          bool(figs) and all(f["ok"] for f in figs), True)
    walk = rel["walk"]
    check("walk: LOWDIN-WALK.tsv read into the relativistic block", walk is not None, True)
    if walk:
        lw = walk_module()
        check("walk: status RECONSTRUCTED, never flattened", walk["status"], populate.RECON)
        flds = sorted(walk["fields"])
        check("walk: the fields held", flds, sorted(k for k in ("lx", "hf") if k in walk["fields"]))
        check("walk: primary field is hf when held, else lx",
              walk["primary"], "hf" if "hf" in walk["fields"] else "lx")
        settings = walk["summary"]["settings"]
        for fld in flds:
            keys = sorted(k for k in settings if k.startswith(fld + ":"))
            check(f"walk {fld}: two settings, 137.035999 and inf", keys, [f"{fld}:137.035999", f"{fld}:inf"])
            check(f"walk {fld}: 119 rows per setting, Z = 2 to 120",
                  [(settings[k]["rows"], settings[k]["Z_first"], settings[k]["Z_last"]) for k in keys],
                  [(119, 2, 120), (119, 2, 120)])
            # every local-exchange row converged; three Hartree–Fock rows at c = 137.035999 did
            # not (Ts, Og, Ubn: the open 7p and 8s shells' multipliers against the closed shells
            # of their ℓ under the energy-dependent Koelling–Harmon operator settle at a residual
            # of 10⁻⁶ rather than 10⁻⁷), and the table says so on the row -- the fixture is the
            # measured record, never a flattened one
            check(f"walk {fld}: rows not converged, as the table records them",
                  [settings[k]["not_converged"] for k in keys],
                  [[], []] if fld == "lx" else [["Ts", "Og", "Ubn"], []])
            ents = walk["fields"][fld]["entrants"]
            check(f"walk {fld}: one entrant row per Z", [e["Z"] for e in ents], list(range(2, 121)))
            disp = [e["symbol"] for e in ents if e["displaced"]]
            cp = walk["summary"]["fields"][fld]
            check(f"walk {fld}: displaced set is the summary's", disp, [d["symbol"] for d in cp["displaced"]])
            check(f"walk {fld}: the summary's eleven are the paper's", cp["eleven"], lw.ELEVEN_1706)
            check(f"walk {fld}: in/not-in/missing partition the record's eleven and the displaced",
                  (sorted(cp["in_eleven"] + cp["eleven_not_displaced"]),
                   sorted(cp["in_eleven"] + cp["not_in_eleven"])),
                  (sorted(lw.ELEVEN_1706), sorted(disp)))
            check(f"walk {fld}: the thorium control is reported", cp["thorium"] is not None, True)
        check("walk: table rows are the settings' rows", walk["table"]["rows"], 119 * 2 * len(flds))
        check("walk: table md5 is the file's", walk["table"]["md5"], _md5(WALK_TSV))
        prim = walk["fields"][walk["primary"]]["entrants"]
        check("walk: layout flags exactly the primary field's displaced",
              sorted(e["symbol"] for e in index["layout"] if e["walk_displaced"]),
              sorted(e["symbol"] for e in prim if e["displaced"]))
        check("walk: the c constant is register 1701's", walk["c"]["c137"], 137.035999)
        check("walk: instruments carried with python, RECONSTRUCTED",
              all(index["instruments"][n]["status"] == populate.RECON and index["instruments"][n]["python"]
                  for n, _f, _s in WALK_INSTRUMENTS), True)
        check("walk: the primary field's not_reproduced is stated",
              bool(walk["not_reproduced"]), True)
    lim = index["limits"]
    check("limits: distinct bound notes", lim["distinct_notes"], 22)
    check("limits: every note classified", lim["unclassified"], [])
    check("limits: kind counts sum to the rows",
          sum(k["count"] for k in lim["kinds"]), len(spectra.rows))
    check("limits: layout counts sum to the rows",
          sum(sum(e["limits"].values()) for e in index["layout"]), len(spectra.rows))
    check("limits: no unclassified in any layout entry",
          any("unclassified" in e["limits"] for e in index["layout"]), False)

    # --- the data protocol ---------------------------------------------------
    check("manifest names .js files only",
          all(m["file"].endswith(".js") for m in index["manifest"]), True)
    h["walk"] = walk_block()[1].get(1)      # the build attaches the walk rows before serialising
    h["record_walk"] = record_walk_block()[1].get(1)   # and the record's own walk beside it
    h["isotopes"] = nuclides_by_element().get(1)          # and the element's nuclides, for the nested view
    body = _compact(h).encode("utf-8")
    blob = wrap_element(1, body)
    nbz = nuclides_by_element()
    check("nested isotopes: every nuclide of the table but the neutron sits under its element, 3,557 over 118 elements",
          (sum(len(b["rows"]) for b in nbz.values()), sum(1 for b in nbz.values() if b["rows"])), (3557, 118))
    check("nested isotopes: iron holds 32 nuclides, 45Fe to 76Fe; hydrogen 1H to 7H; Z = 119 and 120 none",
          (len(nbz[26]["rows"]), nbz[26]["rows"][0]["name"], nbz[26]["rows"][-1]["name"], [r["name"] for r in nbz[1]["rows"]], nbz[119]["rows"], nbz[120]["rows"]),
          (32, "45Fe", "76Fe", ["1H", "2H", "3H", "4H", "5H", "6H", "7H"], [], []))
    check("nested isotopes: measured and estimated counted apart, 2,549 and 1,008 (the neutron the 2,550th measured)",
          (sum(b["measured"] for b in nbz.values()), sum(len(b["rows"]) - b["measured"] for b in nbz.values())), (2549, 1008))
    check("element wrapper opens with the protocol prefix",
          blob.decode("utf-8").startswith(
              "window.__mi = window.__mi || {}; "
              "(window.__mi.el = window.__mi.el || {})[1] = {"), True)
    check("element wrapper unwraps to its payload",
          unwrap(blob.decode("utf-8"), 1) == body.decode("utf-8"), True)
    check("element payload md5 is the manifest's payload_md5",
          index["manifest"][0]["payload_md5"], hashlib.md5(body).hexdigest())
    check("element file md5 is the manifest's md5",
          index["manifest"][0]["md5"], hashlib.md5(blob).hexdigest())
    itext = json.dumps(index, ensure_ascii=False, indent=1, allow_nan=False)
    check("index wrapper unwraps to its payload",
          unwrap(wrap_index(itext)) == itext, True)

    # --- the equation block --------------------------------------------------
    eq = index["equation"]
    check("equation E0 is populate.E0", eq["E0"], populate.E0)
    check("equation E1 is populate.E1", eq["E1"], populate.E1)
    check("equation E0, E1 as docs/POPULATE.md prints them",
          (eq["E0"], eq["E1"]), (0.8297, 0.09))
    check("equation form: two branches out of the docstring", len(eq["form"]), 2)
    check("equation form: p > 0 then p = 0",
          ("where p > 0" in eq["form"][0], "where p = 0" in eq["form"][1]),
          (True, True))
    check("equation exponent", eq["exponent"], "e(Ne) = E0 - E1 ln Ne")

    # --- the instruments -----------------------------------------------------
    ins = index["instruments"]
    check("instruments: the nine with python, then the walk's ten, in order",
          [n for n, r in ins.items() if r.get("python")],
          [n for n, *_ in INSTRUMENTS] + ([n for n, *_ in WALK_INSTRUMENTS] if walk else []))
    check("instruments: the tenth is the construction, text only, held once the record is recovered",
          (ins.get("lowdin_construction", {}).get("python"),
           ins.get("lowdin_construction", {}).get("held"),
           bool(ins.get("lowdin_construction", {}).get("text"))),
          (None, bool(rel.get("record")), True))
    parses = True
    for name, rec in ins.items():
        if not rec.get("python"):
            continue
        try:
            ast.parse(rec["python"])
        except SyntaxError:
            parses = False
    check("instruments: every source parses", parses, True)
    check("instruments: every status is in the legend",
          all(r["status"] in STATUS_LEGEND for r in ins.values()), True)
    check("instruments: op_order is cypher.py's",
          ins["op_order"]["file"], "tools/cypher.py")
    check("instruments: collapse_C is RECOVERED",
          ins["collapse_C"]["status"], populate.RECOVERED)
    check("instruments: n0_of is RECOVERED (the reading reproduces the B column)",
          ins["n0_of"]["status"], populate.RECOVERED)

    # --- the caveats, as reviewed 2026-10-17 ----------------------------------
    cv = {c["id"]: c for c in index["caveats"]}
    check("caveats: eleven, each with a state and a review date",
          (len(cv), all(c.get("state") in ("repaired", "measured", "standing", "open")
                        and c.get("reviewed") for c in cv.values())), (11, True))
    check("caveats: every repaired caveat keeps what it said before",
          all(c.get("was") for c in cv.values() if c["state"] == "repaired"), True)
    l8 = index["lambda8_elements"]
    check("Lambda: the record's element cells reproduce every figure it prints (118, 247, 4,325, 982, 3,686, 18,288)",
          (l8["elements"], l8["subshells"], l8["cells"], l8["composable_within"], l8["composable_across"], l8["tests"]),
          (118, 247, 4325, 982, 3686, 18288))
    check("Lambda: the mapping caveat is repaired and keeps what it said before",
          (cv["lambda8-mapping"]["state"], bool(cv["lambda8-mapping"].get("was"))), ("repaired", True))
    check("caveats: the stale claim that measurement stops at 108 is gone from the text",
          "because measurement does" in cv["above-108"]["text"], False)
    bc = index["b_column"]
    check("B column: 101,303 bounds, 25 ranges, 3,504 filled; aufbau reproduces every bound",
          (bc["readings"], bc["aufbau_reproduces"], bc["integer_rows"]),
          ({"bound": 101303, "range": 25, "filled": 3504}, 101303, 101303))
    check("B column: on the observed table 1,104 of 99,687 rows differ",
          (bc["observed_differs"], bc["observed_compared"]), (1104, 99687))
    rr = bc["range_recomputed"]
    check("B column: the 25 ranges recompute from NIST's levels, 25 of 25; R_inf gives none",
          (rr["delta_is_median"], rr["B_is_range"], rr["delta_with_R_inf"], rr["limits_equal_nist"]),
          (25, 25, 0, 9))
    ed = index["equation_domain"]
    check("domain: the record's first two exclusions reproduce exactly",
          (ed["cells"]["by_first_exclusion"]["Z > 103"], ed["cells"]["by_first_exclusion"]["charge > 10"]),
          (24312, 61748))
    check("domain: the record's 51 measured exclusions reproduce (24, 15, 12)",
          (ed["measured"]["out"]["rows"], ed["measured_out_reasons"]),
          (51, {"open-shell core at 3 parents": 24, "open-shell core at 16 parents": 15,
                "charge > 10": 12}))
    check("domain: the in-region rms is the record's 0.147",
          round(ed["measured"]["in, before the 2026-08-14 fetch"]["rms"], 3), 0.147)

    # --- the fixtures ----------------------------------------------------------
    fx = index["fixtures"]
    er = fx["equation_report"]
    check("equation report: channels compared", er["channels"], 358)
    check("equation report: skipped", er["skipped"], 0)
    check("equation report: rms", round(er["rms"], 4), 0.1809)
    check("equation report: R2", round(er["R2"], 4), 0.9656)
    check("equation report: median |error|", round(er["median_abs_error"], 4), 0.0587)
    l4 = [b for b in er["by_l"] if b["l"] == 4]
    check("equation report: l = 4 n = 36 rms 0.0139",
          (l4[0]["n"], round(l4[0]["rms"], 4)) if l4 else None, (36, 0.0139))
    # the same figures as populate.equation_report prints them, so the
    # replicate and the instrument cannot drift apart silently
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        populate.equation_report(spectra)
    m = re.search(r"channels compared: (\d+).*?rms ([\d.]+)\s+R2 ([\d.]+)\s+"
                  r"median \|error\| ([\d.]+)", buf.getvalue(), re.S)
    printed = (int(m.group(1)), m.group(2), m.group(3), m.group(4)) if m else None
    check("equation report: populate.equation_report prints the same",
          printed, (er["channels"], "%.4f" % er["rms"], "%.4f" % er["R2"],
                    "%.4f" % er["median_abs_error"]))

    cl = fx["closure"]
    check("closure fixture: periodic 90 / 126 / E 36",
          (cl["periodic"]["held"], cl["periodic"]["admitted"], cl["periodic"]["E"]),
          (90, 126, 36))
    check("closure fixture: periodic equals the index's closure block",
          (cl["periodic"]["held"], cl["periodic"]["admitted"], cl["periodic"]["E"]),
          (c["held"], c["admitted"], c["E"]))
    check("closure fixture: Janet, the elements' cells, E = 0",
          cl["janet"]["E"], 0)
    check("closure fixture: Janet, the elements' cells, 19 held over box 32",
          (cl["janet"]["held"], cl["janet"]["admitted"], cl["janet"]["box"]),
          (19, 19, 32))
    check("closure fixture: Janet, cypher.py's own fixture, 22 / 40 / E 0",
          (cl["janet_cypher_fixture"]["held"], cl["janet_cypher_fixture"]["box"],
           cl["janet_cypher_fixture"]["E"]), (22, 40, 0))

    ct = fx["collapse_table"]["by_l"]
    check("collapse table: three l, nine Z each",
          [(b["l"], len(b["rows"])) for b in ct], [(1, 9), (2, 9), (3, 9)])
    check("collapse table: C = 0.5 at each Janet boundary",
          [b["rows"][4]["C"] for b in ct], [0.5, 0.5, 0.5])
    check("collapse table: 0 four below, 1 four above",
          [(b["rows"][0]["C"], b["rows"][8]["C"]) for b in ct],
          [(0.0, 1.0)] * 3)
    check("hydrogenic zero: channel_delta(1, 1, 0) == 0.0",
          fx["hydrogenic_zero"]["delta_equation"], 0.0)
    check("pauli: He I ns B = 1, Be I ns B = 2",
          [r["B"] for r in fx["pauli"]["rows"]], [1, 2])
    sm = fx["coefficient_roundtrip_sample"]["rows"]
    check("coefficient sample: 12 rows", len(sm), 12)
    check("coefficient sample: starts at He I ns, mult 1 (H has no measured row)",
          (sm[0]["Z"], sm[0]["charge"], sm[0]["l"], sm[0]["mult"]), (2, 1, 0, 1))
    check("coefficient sample: in (Z, charge, l, mult) order",
          [(r["Z"], r["charge"], r["l"], r["mult"]) for r in sm]
          == sorted((r["Z"], r["charge"], r["l"], r["mult"]) for r in sm), True)
    check("coefficient sample: delta_equation is channel_delta's",
          all(r["delta_equation"] == populate.channel_delta(r["Z"], r["charge"], r["l"])
              for r in sm), True)
    check("coefficient sample: every row grade measured",
          all(any(int(x["Z"]) == r["Z"] and int(x["charge"]) == r["charge"]
                  and int(x["l"]) == r["l"] and int(x["mult"]) == r["mult"]
                  and x["grade"] == "measured" for x in spectra.by_z[r["Z"]])
              for r in sm), True)

    print()
    print("fixtures checked: %d  failed: %d" % (len(ran), len(fails)))
    print()
    print("SELFTEST OK" if not fails else "SELFTEST FAILED: " + ", ".join(fails))
    return 0 if not fails else 1


def read_index(out_dir=OUT):
    """The index payload back out of data/index.js, or None."""
    path = os.path.join(out_dir, "index.js")
    if not os.path.exists(path):
        return None
    with open(path, encoding="utf-8") as fh:
        text = unwrap(fh.read())
    return None if text is None else json.loads(text)


def _edition_spec(slug):
    """The source path and the spec of a paper read in chapters, or (None, None)."""
    return next(((rel, spec) for rel, spec in RESEARCH_PAPERS.items() if spec["slug"] == slug and spec.get("edition")), (None, None))


def verify_edition(q, out_dir=OUT):
    """A paper read in chapters against its record and its source: every chapter file the record names, held
    against its md5, and none the record does not name; the source and the renderer against the md5s the record
    carries; and, where pandoc is the version the record names, the text rendered again from the source and held
    against the files byte for byte. Where pandoc is missing or another version, it says so and does not render:
    another version may set the same source differently, which would be no drift of the site's. Returns the
    number of faults."""
    bad = 0
    d = os.path.join(out_dir, PAGES_DIR, q["slug"])
    named = {os.path.basename(e["file"]) for e in q["contents"]}
    stray = sorted(f for f in (os.listdir(d) if os.path.isdir(d) else []) if f.endswith(".js") and f not in named)
    for f in stray:
        bad += 1
        print("  STRAY CHAPTER FILE %s/%s: not in the paper's contents" % (os.path.relpath(d, out_dir), f))
    held = {}
    for e, _p, _n in edition_steps(q):
        f = os.path.join(out_dir, e["file"])
        got = open(f, "rb").read() if os.path.isfile(f) else None
        if got is None or hashlib.md5(got).hexdigest() != e["md5"]:
            bad += 1
            print("  CHAPTER FILE data/%s  %s" % (e["file"], "missing" if got is None else "md5 %s, the record names %s" % (hashlib.md5(got).hexdigest(), e["md5"])))
            continue
        c = edition_unwrap(got, q["slug"], e["id"])
        if c is None:
            bad += 1
            print("  CHAPTER FILE data/%s  not a chapter file of %s/%s" % (e["file"], q["slug"], e["id"]))
            continue
        held[e["id"]] = c["html"]
    n = len(edition_steps(q))
    print("  %-52s %d of %d chapter files as recorded" % ("data/%s/%s/<id>.js" % (PAGES_DIR, q["slug"]), len(held), n))
    rel, spec = _edition_spec(q["slug"])
    if rel is None:
        bad += 1
        print("  %s: no source names this paper as read in chapters" % q["slug"])
        return bad
    src, renderer = research_path(rel, None), os.path.join(REPO, spec["edition"]["renderer"])
    stale = []
    if not os.path.isfile(src) or _md5(src) != q["md5"]:
        stale.append("its source text (%s) has changed since the build" % public_path(rel))
    if not os.path.isfile(renderer) or _md5(renderer) != q["edition"]["renderer_md5"]:
        stale.append("the edition's renderer has changed since the build")
    if stale:
        bad += 1
        print("  STALE %s: %s; rebuild it with  python3.11 tools/webindex.py --paper %s" % (q["slug"], " and ".join(stale), q["slug"]))
        return bad
    pv, want = pandoc_version(), q["edition"]["pandoc"]
    if pv is None:
        print("  NOT RENDERED %s: pandoc is not on the path, so the text was not rendered again from its source; the record "
              "names pandoc %s, and the chapter files were checked against their recorded md5s only" % (q["slug"], want))
        return bad
    if pv != want:
        print("  NOT RENDERED %s: pandoc %s is on the path and the text was rendered with pandoc %s; another version may set "
              "the same source differently, so it was not rendered again, and the chapter files were checked against their "
              "recorded md5s only" % (q["slug"], pv, want))
        return bad
    with open(src, "rb") as fh:
        front_md, pieces = edition_split(fh.read().decode("utf-8"))
    bodies = edition_render([front_md] + [c["md"] for c in pieces], renderer)
    drift = [] if _subtitle(bodies[0]) == q["html"] else ["the front matter"]
    ids = [edition_id(c["kind"], c["label"]) for c in pieces]
    if ids != [e["id"] for e, _p, _n in edition_steps(q)]:
        drift.append("the contents")
    drift += [i for i, b in zip(ids, bodies[1:]) if i in held and held[i] != b]
    if drift:
        bad += 1
        print("  RENDER DRIFT %s: rendered again from its source with pandoc %s, %s differ%s from what the site carries"
              % (q["slug"], pv, ", ".join(drift[:6]) + (" and %d more" % (len(drift) - 6) if len(drift) > 6 else ""), "s" if len(drift) == 1 else ""))
    else:
        print("  %-52s ok (rendered again from its source with pandoc %s: the same, byte for byte)" % (public_path(rel), pv))
    return bad


def verify(out_dir=OUT):
    """public/data/ against the sources: every element .js file's md5 against
    the manifest, the payload inside each wrapper against its own md5, and the
    manifest's count against the layout."""
    index = read_index(out_dir)
    if index is None:
        print("no readable %s -- run without --verify first"
              % os.path.join(out_dir, "index.js"))
        return 1
    bad = 0
    for m in index["manifest"]:
        p = os.path.join(out_dir, m["file"])
        got = _md5(p) if os.path.exists(p) else None
        if got != m["md5"]:
            bad += 1
            print("  MISMATCH %s  manifest %s  on disk %s" % (m["file"], m["md5"], got))
            continue
        with open(p, encoding="utf-8") as fh:
            payload = unwrap(fh.read(), m["Z"])
        pm = (hashlib.md5(payload.encode("utf-8")).hexdigest()
              if payload is not None else None)
        if pm != m["payload_md5"]:
            bad += 1
            print("  BAD WRAPPER %s  payload md5 %s  manifest %s"
                  % (m["file"], pm, m["payload_md5"]))
    stray = [f for f in os.listdir(os.path.join(out_dir, "elements"))
             if not f.endswith(".js")]
    if os.path.exists(os.path.join(out_dir, "index.json")):
        stray.append("index.json")
    if stray:
        print("  %d file(s) of another format under data/: %s"
              % (len(stray), ", ".join(sorted(stray)[:6])))
    print("element files: %d  mismatched: %d  layout rows: %d"
          % (len(index["manifest"]), bad, len(index["layout"])))
    if len(index["manifest"]) != len(index["layout"]):
        bad += 1
        print("  manifest and layout disagree on the element count")
    for s in index["sources"]:
        print("  %-52s %s" % (s["file"], "ok" if s["ok"] else "MD5 DRIFT"))
    walk = (index.get("relativistic") or {}).get("walk")
    if walk:
        got = _md5(WALK_TSV) if os.path.exists(WALK_TSV) else None
        if got != walk["table"]["md5"]:
            bad += 1
            print("  MISMATCH %s  index %s  on disk %s" % (walk["table"]["file"], walk["table"]["md5"], got))
        else:
            print("  %-52s ok (the walk table the index was built from)" % walk["table"]["file"])
    for d in index.get("downloads", []):
        if not d.get("md5"):
            continue
        p = os.path.join(out_dir, d["file"][len("data/"):] if d["file"].startswith("data/") else d["file"])
        got = _md5(p) if os.path.exists(p) else None
        if got != d["md5"]:
            bad += 1
            print("  MISMATCH %s  index %s  on disk %s" % (d["file"], d["md5"], got))
        else:
            print("  %-52s ok (download, md5 as the index records it)" % d["file"])
    for f in index.get("figures", []):
        p = os.path.join(out_dir, f["file"])
        got = _md5(p) if os.path.exists(p) else None
        if got != f["md5"] or got != f["md5_recorded"]:
            bad += 1
            print("  MISMATCH %s  manifest %s  ledger %s  on disk %s" % (f["file"], f["md5"], f["md5_recorded"], got))
        else:
            print("  %-52s ok (extracted/LEDGER.tsv md5)" % f["file"])
    # a paper carries one PDF: one left under an earlier name would be served beside the paper's own
    for q in (index.get("papers") or {}).get("papers", []):
        pdir = os.path.join(out_dir, "papers", q["slug"])
        named = os.path.basename(q["pdf"]["file"]) if q.get("pdf") else None
        extra = sorted(f for f in (os.listdir(pdir) if os.path.isdir(pdir) else []) if f.lower().endswith(".pdf") and f != named)
        if extra:
            bad += 1
            print("  STRAY PDF papers/%s: %s (the paper carries %s)" % (q["slug"], ", ".join(extra), named))
    # data/papers.js is the file the index records, and each plain page is what search_pages() makes of it
    pb = index.get("papers") or {}
    if pb.get("md5"):
        pj = os.path.join(out_dir, PAPERS_JS)
        got = _md5(pj) if os.path.exists(pj) else None
        if got != pb["md5"]:
            bad += 1
            print("  MISMATCH %s  index %s  on disk %s" % (pb["file"], pb["md5"], got))
    full = read_papers(out_dir)
    pages = None
    if pb.get("pages") is None:
        print("  no plain pages recorded: an index written before the papers had pages of their own")
    elif full is None:
        bad += 1
        print("  %s is not readable, so the plain pages cannot be checked against it" % PAPERS_JS)
    else:
        for q in full:
            if q.get("contents"):
                bad += verify_edition(q, out_dir)
        try:
            pages = search_pages(full, out_dir)
        except ValueError as ex:
            pages = None
            bad += 1
            print("  PLAIN PAGES not checked: %s" % ex)
    if pages is not None:
        recorded = {f["file"]: f["md5"] for f in pb["pages"]["files"]}
        wrong = 0
        for rel, blob in pages.items():
            dest = _page_dest(rel, out_dir)
            got = None if dest is None or not os.path.isfile(dest) else open(dest, "rb").read()
            if dest is not None and got != blob:
                wrong += 1
                print("  PLAIN PAGE %s  %s" % (rel, "missing" if got is None else "not what data/papers.js makes"))
            if recorded.get(rel) != hashlib.md5(blob).hexdigest():
                wrong += 1
                print("  PLAIN PAGE %s  the index records md5 %s, data/papers.js makes %s" % (rel, recorded.get(rel), hashlib.md5(blob).hexdigest()))
        for rel in sorted(set(recorded) - set(pages)):
            wrong += 1
            print("  PLAIN PAGE %s  recorded in the index and not made by data/papers.js" % rel)
        for rel in stray_pages(pages, out_dir):
            wrong += 1
            print("  STRAY PAGE %s: a plain page the records do not make" % rel)
        sm = _page_dest(SITEMAP, out_dir)
        if sm and os.path.isfile(sm):
            with open(sm, "rb") as fh:
                smb = fh.read()
            for f in sitemap_faults(smb) + sitemap_head_faults(smb):
                wrong += 1
                print("  SITEMAP %s" % f)
        bad += wrong
        print("plain pages: %d files (a page for each of %d papers, %d chapter pages, the list, the sitemap, the robots file)  wrong: %d"
              % (len(pages), pb["pages"]["count"], pb["pages"].get("chapter_pages", 0), wrong))
    # the Warp page is made by tools/warpmap.py and not from data/, but the sitemap names it
    if os.path.abspath(out_dir) == os.path.abspath(OUT):
        bad += warpmap.verify()
    print("VERIFY OK" if bad == 0 else "VERIFY FAILED")
    return 0 if bad == 0 else 1


def rebuild_paper(slug, out_dir=OUT, log=print):
    """--paper SLUG: one paper read in chapters, rebuilt from its source and nothing else -- its chapter files,
    its PDF, its record in data/papers.js, every plain page, the sitemap, and the papers block and the papers'
    downloads in data/index.js -- with every other record and every other block of the index kept as the last
    full build wrote them, byte for byte. It is how such a paper is rebuilt when its text changes, and where a
    full build cannot be run as the site was built (a shallow clone: see "What a rebuild needs" in
    docs/WEB-INDEX.md). The index's own stamps (built, commit, history) stay the full build's; the papers block
    records the rebuild beside them. Returns an exit status."""
    rel, spec = _edition_spec(slug)
    if rel is None:
        print("--paper takes a paper read in chapters: %s" % ", ".join(sp["slug"] for sp in RESEARCH_PAPERS.values() if sp.get("edition")))
        return 2
    full, index = read_papers(out_dir), read_index(out_dir)
    if full is None or index is None or not index.get("papers"):
        print("no %s and %s to rebuild the paper into -- run a full build first" % (os.path.join(out_dir, PAPERS_JS), os.path.join(out_dir, "index.js")))
        return 1
    path = research_path(rel, None)
    with open(path, "rb") as fh:
        raw = fh.read()
    rec = edition_record(rel, spec, path, raw, out_dir, True, log, None)
    order = [PAPER_SLUGS[fn] for fn in PUBLIC_PAPERS] + [sp["slug"] for sp in RESEARCH_PAPERS.values()] + [sl["slug"] for sl in PAPER_SLOTS]
    full = sorted([q for q in full if q["slug"] != slug] + [rec], key=lambda q: order.index(q["slug"]) if q["slug"] in order else len(order))
    for q in full:
        if q.get("held"):
            q["lastmod"] = paper_lastmod(q)
    block = papers_summary(full, out_dir, True, log)
    block["rebuilt"] = {"paper": slug, "built": _dt.datetime.now(_dt.timezone.utc).isoformat(timespec="seconds"), "commit": _git_head(),
                        "note": "this paper was rebuilt alone with --paper, its record, chapter files, plain pages and the sitemap with it; "
                                "every other block of the index is the full build's, whose stamps the index's meta carries"}
    old = index.get("downloads", [])
    at = next((k for k, d in enumerate(old) if d["file"] == "data/" + PAPERS_JS), len(old))
    keep = [d for d in old if not (d["file"] == "data/" + PAPERS_JS or d["file"].startswith("data/%s/" % PAGES_DIR))]
    index["downloads"] = keep[:at] + paper_downloads(block) + keep[at:]
    index["papers"] = block
    index = public_obj(index)
    with open(os.path.join(out_dir, "index.js"), "w", encoding="utf-8") as fh:
        fh.write(wrap_index(json.dumps(index, ensure_ascii=False, indent=1, allow_nan=False)))
    n = rec["edition"]
    log("rebuilt %s from %s (md5 %s): %d parts, %d chapters, %d appendices and the references, rendered with pandoc %s; "
        "data/papers.js %d bytes, %d plain files" % (slug, public_path(rel), rec["md5"], n["parts"], n["chapters"], n["appendices"], n["pandoc"],
                                                      block["bytes"], len(block["pages"]["files"])))
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out", default=OUT)
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--verify", action="store_true")
    ap.add_argument("--warp-root", default=WARP_ROOT,
                    help="the research/warp-drive tree the particle indexes are read from "
                         "(default: the repository's own); absent, the site carries none")
    ap.add_argument("--warp-commit", default=None,
                    help="the commit the tree at --warp-root is at, recorded in the index "
                         "beside the commit its own STATE.json stamps")
    ap.add_argument("--with-particles", action="store_true",
                    help="build the Particles block and the muon balance's instruments; "
                         "off by default because the paper they read is not released")
    ap.add_argument("--pages", action="store_true",
                    help="write the papers' plain pages, the list, the sitemap and the robots file again from "
                         "data/papers.js as it stands, without a build (a build writes them too)")
    ap.add_argument("--paper", metavar="SLUG",
                    help="rebuild one paper read in chapters from its source (its chapter files, its record, every plain page "
                         "and the sitemap), keeping every other block of data/ as the last full build wrote it")
    args = ap.parse_args(argv)
    global WARP_COMMIT
    WARP_COMMIT = args.warp_commit
    if args.selftest:
        return selftest(args.warp_root)
    if args.verify:
        return verify(args.out)
    if args.paper:
        return rebuild_paper(args.paper, args.out)
    if args.pages:
        full = read_papers(args.out)
        if full is None or any(q.get("held") and not q.get("page") for q in full):
            print("no %s that names each paper's page -- run a build first" % os.path.join(args.out, PAPERS_JS))
            return 1
        pages = write_search_pages(full, args.out)
        print("wrote %d plain files from %s: a page for each of %d papers, the list, the sitemap, the robots file"
              % (len(pages), os.path.join(args.out, PAPERS_JS), sum(1 for q in full if q.get("held"))))
        return 0
    spectra = populate.Spectra(populate.DEFAULT_SPECTRA)
    index = build(spectra, out_dir=args.out, with_particles=args.with_particles, warp_root=args.warp_root)
    t = index["totals"]
    print("wrote %s: %d elements (%d populated, %d CSV-only), %d rows, "
          "%d measured" % (args.out, len(index["layout"]), t["populated"],
                           t["csv_only"], t["rows"], t["measured"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
