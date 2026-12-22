"""Write the offset index (items 615-616) as a cypher-binding/0.3 question, from lemmas/offset_index.py.

Each row is a cell of the record: the bulk index's unit cell of twenty-four universes (bulk5_index K1, K2) and
position 2, the far side of our plane at clause (B).  The coordinates say where the cell sits (b2_steps, p2_thirds,
law), how the record fixes its offset (offset_rule; junction is position 2's side, so it also says the side) and the
field content, log2 against ours, that a measure term needs for that offset to be wholly the measure term
(content_log2, offset_index O4).  The rows are computed by
offset_index.compute(), imported by path, never typed.  Position 2's two readings (the measure term read as x, or as
its side total 2x) are each a row coded uncertain: which reading holds is open (ell_cocycle C5).

law and offset_rule are categorical.  The engine reads every declared order as ranks; orientation_free frees the
direction of an order, not its betweenness, and that limit is stated with the binding.

Usage: python3 make_offset_binding.py   (writes OFFSET-INDEX.binding.json and CANDIDATES.json here).  Stdlib only.
"""
import contextlib
import importlib.util
import io
import itertools
import json
import os
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
LEMMA = os.path.join(os.path.dirname(HERE), "lemmas", "offset_index.py")

COORDS = ["b2_steps", "p2_thirds", "law", "offset_rule", "content_log2"]
# b2_steps      i, whole steps of 2b (bulk5_index K2)
# p2_thirds     3j, the 2P line in thirds (K2)
# law           the plane's law, the record's order (bulk5_index LAW_ORDER)
# offset_rule   how the record fixes the offset: measured (item 201), kept_ratio (with the tension, K1, a
#               construction K7 calls an unseen axis), junction (B = 0, p2_offset V5, on position 2's side of our
#               plane, radius 2 l), measure_term (O5: the offset is the measure term of the cell's own fields; no row
#               has it)
# content_log2  log2 of the field content (sum of c4) the offset needs to be wholly its measure term, against ours
ORDER = {
    "b2_steps": [0, 1],
    "p2_thirds": [0, 1, 2, 3],
    "law": ["ours", "min", "mirror"],
    "offset_rule": ["measured", "kept_ratio", "junction", "measure_term"],
    "content_log2": [-2, 0, 3, 4],
}
GEN = "lemmas/offset_index.py compute(), items 615-616, 2026-12-22"
SOURCES = {
    "box": {"edition": "this binding, item 616", "locator": "every combination of the declared values",
            "generator": "itertools.product over value_order", "coding": "exact"},
    "ours_measured": {"edition": "warp record item 201; offset_index O2-O4",
                      "locator": "our plane: offset measured, measure term and content ours (exponent 0)",
                      "generator": GEN, "coding": "exact"},
    "unit_cell_kept": {"edition": "bulk5_index K1, K2 (items 245-246); offset_index O1-O4",
                       "locator": "23 universes: offset x 2^s with the tension; content factor 4^(-i)",
                       "generator": GEN, "coding": "exact"},
    "p2_as_x": {"edition": "p2_offset V5; ell_cocycle C5; offset_index O4",
                "locator": "position 2: radius 2 l, x = d1/2, measure term 1/16 read as x: content 8",
                "generator": GEN + "; which reading holds is open", "coding": "uncertain"},
    "p2_as_2x": {"edition": "p2_offset V5; ell_cocycle C5; offset_index O4",
                 "locator": "position 2: radius 2 l, x = d1/2, measure term 1/16 read as 2x: content 16",
                 "generator": GEN + "; which reading holds is open", "coding": "uncertain"},
}
CANDIDATES = {
    "Q2b": ([1, 0, "ours", "kept_ratio", -2], "control: the 2b row itself (one 2b step, a quarter)"),
    "U2b": ([1, 0, "ours", "kept_ratio", 0], "2b with our content under the kept ratio"),
    "M2b": ([1, 0, "ours", "measure_term", 0], "2b's offset its own measure term, our content (O5)"),
    "P2ours": ([0, 0, "ours", "junction", 0], "position 2's side carrying our field content"),
    "P2x": ([0, 0, "ours", "junction", 3], "position 2 read as x: eight times our content"),
}


def _lemma():
    spec = importlib.util.spec_from_file_location("oi_lemma", LEMMA)
    mod = importlib.util.module_from_spec(spec)
    with contextlib.redirect_stdout(io.StringIO()):
        spec.loader.exec_module(mod)
    return mod


def _int(x):
    x = F(x)
    if x.denominator != 1:
        raise ValueError("not a whole value: %s" % x)
    return int(x)


def rows():
    o = _lemma().compute()
    out = []
    for c in sorted(o["cells"], key=lambda c: (c["i"], c["j"], o["laws"].index(c["law"]))):
        ours = c["g"] == 0 and c["s"] == 0 and c["law"] == "ours"
        out.append({"cell": [_int(c["i"]), _int(3 * c["j"]), c["law"],
                             "measured" if ours else "kept_ratio", _int(c["content"])],
                    "source": "ours_measured" if ours else "unit_cell_kept"})
    p = o["p2"]
    for key, value in (("p2_as_x", p["content_as_x"]), ("p2_as_2x", p["content_as_2x"])):
        out.append({"cell": [0, 0, "ours", "junction", _int(value)], "source": key})
    return out


def binding():
    box = [list(c) for c in itertools.product(*(ORDER[k] for k in COORDS))]
    return {"schema": "cypher-binding/0.3", "name": "offset-index-item616", "predicate": "demanded-by-other-rows",
            "coordinates": COORDS, "value_order": ORDER, "population": {"cells": box, "source": "box"},
            "rows": rows(), "sources": SOURCES, "roster": "33.1", "options": {"statistics_order": 2},
            "orientation_free": ["law", "offset_rule"]}


if __name__ == "__main__":
    with open(os.path.join(HERE, "OFFSET-INDEX.binding.json"), "w", encoding="utf-8") as f:
        json.dump(binding(), f, indent=1, ensure_ascii=False)
        f.write("\n")
    with open(os.path.join(HERE, "CANDIDATES.json"), "w", encoding="utf-8") as f:
        json.dump({k: {"cell": c, "meaning": m} for k, (c, m) in CANDIDATES.items()}, f, indent=1)
        f.write("\n")
    print("rows", len(rows()), "box", len(binding()["population"]["cells"]))
