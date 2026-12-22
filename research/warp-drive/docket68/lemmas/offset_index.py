#!/usr/bin/env python3
"""offset_index.py -- items 615-616: the offset index.  For every cell the record has -- the bulk index's unit cell of
twenty-four universes (items 245-246) and position 2, the far side of our plane at the theorem's clause (B) -- where a
plane's offset (its dark energy) comes from: how the record fixes it, what a measure term of our bulk fields would put
there, and the field content the two need to agree.  Worked in the conversation (computed, exact in powers of 2 where
marked; deduced where marked; not verified by a separate session); 2026-12-22.

  O0 (read) M's words, verbatim in the rulings file: 615, "we need to construct and incorporate an offset index"; 616,
     "Yes, build the offset index and add the works".
  O1 (computed, exact; bulk5_index.UNIT_CELL read by path) The cells.  The unit cell's twenty-four, each (law, g, s):
     G x 2^g, tension and offset x 2^s (bulk5_index K1), with i = g + s/2 whole steps of 2b and j = -s/2 of 2P in thirds
     (K2): i in {0, 1}, j in {0, 1/3, 2/3, 1}, three laws.  Its plane's bulk has ell x 2^(-(g + s)/2) (K1's ell^2 x
     2^-(g+s)).  And position 2's side of our plane: radius 2 l (clause (B), k_R = k_L/2).
  O2 (computed, exact) How the record fixes each offset.  In the unit cell, x 2^s, with the tension: the positions keep
     the offset's ratio to the tension, which K7 calls an unseen axis (plausible for any value, reported, not filled) --
     a construction, not a ruling.  At position 2, derived: the one induced metric's B = 0 (p2_offset V5) gives x = d1/2,
     half ours.  Ours is measured (item 201).
  O3 (computed, exact) What a measure term of our bulk fields puts there.  The one-loop measure term is c4/(16 pi^2 l^4)
     per field (ell_cocycle C3), so with our field content it goes as l^-4: x 2^(2 (g + s)) in the unit cell, and 2^-4
     on position 2's side of radius 2 l.
  O4 (computed, exact) The content factor -- the record's offset over that measure term, the field content (sum of c4)
     a cell needs, against ours, for its offset to be wholly its measure term:
       - the unit cell: 4^(-i), whatever j and the law.  The twelve with i = 0 (our plane and the 2P line) need exactly
         our content; the twelve with i = 1 (one 2b step) need a quarter of it;
       - position 2: 8 (its measure term read as x) or 16 (read as its side total's offset, 2x; ell_cocycle C5).
  O5 (computed, exact) The unseen axis filled.  If every plane's offset is its measure term with our field content, the
     offset's ratio to the tension is 4^i: kept along 2P, x 4 per 2b step -- K7's unseen axis, filled.  And lam, the
     tie's coefficient, is then the same in every cell, where under the kept ratio lam goes as 2^(-i/2): each 2b step
     halves lam^2 (ell_de D4).  The two readings differ exactly on 2b.
  O6 (deduced) What the index decides.  On our plane and the 2P line a measure term with our fields can be the whole
     offset with no classical part.  On a 2b cell it can be so only with a quarter of our c4 sum per step -- or the kept
     ratio, a construction, gives way, and the measure term fills K7.  At position 2 the offset is derived, not kept, so
     its measure term must come from 8 or 16 times our c4 sum: position 2's side carries other fields than ours, as 213
     and 214 have the two sides ("not mirror images of each other").  Where the content is not the needed one, the
     difference is the classical part of the offset, the condition ell_cocycle C6 (1) names.

Imports bulk5_index.py (and through it p2_planck.py and p2_gravity.py) by path.  Stdlib only.
python3 offset_index.py [--selftest | --mutants]
"""
import contextlib
import importlib.util
import io
import os
import re
import sys
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE)
RULINGS = os.path.join(D68, "M-RULINGS-2026-10-03.md")
MUT = {}
WORDS = ((615, "we need to construct and incorporate an offset index"),
         (616, "Yes, build the offset index and add the works"))
_MOD = {}


def _load(path, key):
    if key in _MOD:
        return _MOD[key]
    saved = list(sys.path)
    sys.path[:0] = [os.path.dirname(path), HERE, D68]
    try:
        spec = importlib.util.spec_from_file_location(key, path)
        mod = importlib.util.module_from_spec(spec)
        with contextlib.redirect_stdout(io.StringIO()):
            spec.loader.exec_module(mod)
    finally:
        sys.path[:] = saved
    _MOD[key] = mod
    return mod


def _item(n):
    txt = open(RULINGS, encoding="utf-8").read()
    m = re.search(r"^%d\. .*?(?=^\d{3}\. |\Z)" % n, txt, re.M | re.S)
    return " ".join(m.group(0).split()) if m else ""


def cell(name, law, g, s):
    """O1-O5 for one unit-cell universe; every quantity an exact exponent of 2 against ours."""
    i, j = g + s / 2, -s / 2
    ell = -(g + s) / 2                                         # ell x 2^ell
    record = g if MUT.get("offset_with_G") else s              # O2: offset x 2^s, with the tension
    power = 2 if MUT.get("measure_l2") else 4                  # O3: the measure term goes as l^-4
    measure = -power * ell
    content = record - measure                                 # O4: log2 of the content factor
    ratio_measure = measure - s                                # O5: offset over tension, measure term filling it
    lam_kept = ell + record / 4                                # O5: lam = l / L_DE, L_DE ~ offset^(-1/4)
    return dict(name=name, law=law, g=g, s=s, i=i, j=j, ell=ell, record=record, measure=measure, content=content,
                ratio_measure=ratio_measure, lam_kept=lam_kept)


def position2():
    """O2-O4 at position 2's side of our plane: radius 2 l; x = d1/2 from B = 0 (the leading root, exact)."""
    r2 = 0 if MUT.get("p2_radius_l") else 1                    # radius 2^r2 l
    measure = -4 * r2
    # B = sigma (d1 - 2x) - 4x (d1 + x) = 0, solved by the stable root at the record's d1/sigma, 1e-63
    sig, d1 = 1.0, 1e-63
    b_ = 4 * d1 + 2 * sig
    x = 2 * sig * d1 / (b_ + (b_ * b_ + 16 * sig * d1) ** 0.5)
    record = F(-1) if abs(x / d1 - 0.5) < 1e-12 else None          # x = d1/2: exponent -1
    return dict(name="position 2 (clause B)", ell=F(r2), record=record, measure=F(measure),
                content_as_x=record - measure, content_as_2x=record + 1 - measure)


def compute():
    bi = _load(os.path.join(HERE, "bulk5_index.py"), "oi_bi")
    cells = [cell(n, law, F(g), F(s)) for n, (law, g, s) in bi.UNIT_CELL.items()]
    return dict(cells=cells, p2=position2(), laws=tuple(bi.LAW_ORDER))


def report(o):
    print("offset_index.py -- the offset index (items 615-616)\n")
    print("O1-O5 the unit cell: name, law, i (2b), j (2P), ell, record offset, measure term, content factor, "
          "offset/tension under the measure term, lam under the kept ratio (all log2 against ours)")
    for c in sorted(o["cells"], key=lambda c: (c["i"], c["j"], o["laws"].index(c["law"]))):
        print("  %-18s %-6s i %s j %-4s ell %-5s rec %-5s meas %-5s content %-3s ratio %-3s lam %s"
              % (c["name"], c["law"], c["i"], c["j"], c["ell"], c["record"], c["measure"], c["content"],
                 c["ratio_measure"], c["lam_kept"]))
    p = o["p2"]
    print("O2-O4 %s: ell x 2^%s, record offset 2^%s (x = d1/2), measure term 2^%s; content factor 2^%s as x, 2^%s as 2x"
          % (p["name"], p["ell"], p["record"], p["measure"], p["content_as_x"], p["content_as_2x"]))
    one = sum(c["content"] == 0 for c in o["cells"])
    print("O4 cells whose offset can be wholly our fields' measure term: %d of %d; the rest need a quarter of our "
          "content" % (one, len(o["cells"])))


def checks(o):
    res = []
    add = lambda n, ok: res.append((n, bool(ok)))
    cells, p = o["cells"], o["p2"]
    add("O0 615 and 616 verbatim inside their own items", all(" ".join(t.split()) in _item(n) for n, t in WORDS))
    add("O1 twenty-four cells: i in {0, 1}, j in {0, 1/3, 2/3, 1}, three laws, each pair once per law",
        len(cells) == 24 and {c["i"] for c in cells} == {0, 1}
        and {c["j"] for c in cells} == {F(0), F(1, 3), F(2, 3), F(1)}
        and len({(c["law"], c["i"], c["j"]) for c in cells}) == 24)
    add("O2-O3 ours: ell, offset and measure term all ours (exponent 0)",
        any(c["g"] == 0 and c["s"] == 0 and c["ell"] == 0 and c["record"] == 0 and c["measure"] == 0 for c in cells))
    add("O4 the content factor is 4^(-i) in every cell: twelve need our content, twelve a quarter of it",
        all(c["content"] == -2 * c["i"] for c in cells) and sum(c["content"] == 0 for c in cells) == 12
        and sum(c["content"] == -2 for c in cells) == 12)
    add("O4 2P keeps the content (the full 2P cell needs exactly ours); 2b alone needs a quarter",
        any(c["i"] == 0 and c["j"] == 1 and c["content"] == 0 for c in cells)
        and any(c["i"] == 1 and c["j"] == 0 and c["content"] == -2 for c in cells))
    add("O4 position 2: radius 2 l, measure term 1/16, x = d1/2; content factor 8 as x, 16 as 2x",
        p["ell"] == 1 and p["measure"] == -4 and p["record"] == -1 and p["content_as_x"] == 3
        and p["content_as_2x"] == 4)
    add("O5 the measure term fills K7's ratio with 4^i; under the kept ratio lam goes as 2^(-i/2) (2b halves lam^2)",
        all(c["ratio_measure"] == 2 * c["i"] for c in cells) and all(c["lam_kept"] == -c["i"] / 2 for c in cells))
    return res


MUTANTS = {"offset_with_G": "the record's offset scaled with G, not with the tension (O2, O4)",
           "measure_l2": "the measure term taken as l^-2, not l^-4 (O3, O4, O5)",
           "p2_radius_l": "position 2's side given our radius l, not 2 l (O4)"}


def selftest():
    r_ = checks(compute())
    for n, ok in r_:
        print("  [%s] %s" % ("ok" if ok else "FAIL", n))
    k = sum(ok for _, ok in r_)
    print("selftest: %d/%d" % (k, len(r_)))
    return k == len(r_)


def mutants():
    caught = 0
    for kk, desc in MUTANTS.items():
        MUT.clear()
        MUT[kk] = True
        try:
            failed = sorted({n.split()[0] for n, ok in checks(compute()) if not ok})
        except Exception as ex_:
            failed = ["raised %s" % type(ex_).__name__]
        MUT.clear()
        caught += bool(failed)
        print("  mutant %-15s %-60s %s" % (kk, desc, "caught by " + ", ".join(failed) if failed else "NOT CAUGHT"))
    print("mutants: %d/%d caught" % (caught, len(MUTANTS)))
    return caught == len(MUTANTS)


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(0 if selftest() else 1)
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    report(compute())
