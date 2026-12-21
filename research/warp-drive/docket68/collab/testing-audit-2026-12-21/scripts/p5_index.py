"""Principle 5b: the energy-condition index against the Hawking-Ellis hierarchy."""
import itertools, json, sys, collections
sys.path.insert(0, __import__("os").environ.get("AUDIT_ROOT", "/tmp/claude-0/s/274122499401/scratchpad/waud"))
from common import B, spec, demanded
from computational import necindex as N
names = {tuple(r[1:7]): r[0] for r in N.FAMILY}
rows = N.cells()
coords = N.COORDS
order = {k: list(v) for k, v in N.VALUE_ORDER.items()}
box = list(itertools.product(*order.values()))
out = {"family_rows": len(N.FAMILY), "cells": len(rows), "box": len(box)}
# Established implications between seated conditions (stronger => weaker).
IMPL = [("WEC", "NEC"), ("DEC", "WEC"), ("DEC", "NEC"), ("SEC", "NCC"), ("NEC", "ANEC"), ("ANEC", "AANEC"),
        ("NEC", "AANEC"), ("WEC", "ANEC"), ("semiclassical-NEC", "semiclassical-ANEC"),
        ("semiclassical-ANEC", "semiclassical-AANEC")]
cell = {r[0]: tuple(r[1:7]) for r in N.FAMILY}
def le(a, b): return all(x <= y for x, y in zip(a, b))
align = collections.Counter()
for strong, weak in IMPL:
    a, b = cell[strong], cell[weak]
    align["stronger above weaker" if le(b, a) and a != b else
          "stronger below weaker" if le(a, b) and a != b else "incomparable"] += 1
out["implications_vs_coordinate_order"] = dict(align)
# What the five languages demand from the seated family (combinatorial population).
true_set, sets = demanded(coords, order, rows)
out["demanded"] = {str(c): None for c in sorted(true_set)}
out["admits_by_language"] = {l: len(sets[l] - set(rows)) for l in B.LANGUAGES}
# Orientation: reverse M (pointwise -> averaged) and V; equally valid declarations of the same axes.
for axis in ("M", "V", "T", "B"):
    rev = dict(order, **{axis: order[axis][::-1]})
    t2, s2 = demanded(coords, rev, rows)
    out[f"reverse_{axis}"] = {"demanded": len(t2), "changed": len(true_set ^ t2),
                              "admits_changed": {l: len(sets[l] ^ s2[l]) for l in B.LANGUAGES}}
# Hold out each seated cell (combinatorial population): is each known condition demanded by the rest?
full_rows = rows
dec = collections.Counter(); per = {}
for c in rows:
    others = [x for x in rows if x != c]
    t3, _ = demanded(coords, order, others)
    per[names[c]] = c in t3
out["held_out_demanded"] = per
print(json.dumps(out, indent=1, default=str))
