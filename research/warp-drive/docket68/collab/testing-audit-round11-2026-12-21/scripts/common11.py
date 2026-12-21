"""Round 11 audit helpers. ROOT is a clean checkout of the audited revision."""
import itertools, json, sys
from pathlib import Path
ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/tmp/claude-0/s/274122499401/scratchpad/waud11")
sys.path.insert(0, str(ROOT))
from computational import cypher_binding as B  # noqa: E402
SRC = {"edition": "audit ground truth", "locator": "law", "generator": "audit", "coding": "exact"}
def spec(coords, order, population, rows, opts=None, free=None):
    s = {"schema": B.SCHEMA, "name": "audit", "predicate": B.PREDICATE, "coordinates": list(coords),
         "value_order": {c: list(v) for c, v in order.items()},
         "population": {"cells": [list(c) for c in population], "source": "p"},
         "rows": [{"cell": list(c), "source": "r"} for c in rows], "roster": "33.1",
         "options": opts or {"statistics_order": min(2, len(coords) - 1)}, "sources": {"p": dict(SRC), "r": dict(SRC)}}
    if free:
        s["orientation_free"] = list(free)
    return s
def unanimous(coords, order, rows, opts=None):
    """Cells all five languages admit from the rows, minus the rows (before the gate)."""
    box = list(itertools.product(*order.values()))
    population = box[:2] + [tuple(r) for r in rows if tuple(r) not in box[:2]]
    parsed = B.validate_binding(spec(coords, order, population, rows, opts))
    sets = B.closures(parsed, [tuple(r) for r in rows])
    return set.intersection(*(sets[l] for l in B.LANGUAGES)) - set(map(tuple, rows)), parsed
def gate_true(coords, order, rows, opts=None):
    """The binding's true set for unobserved cells: unanimous and through the invariant gate."""
    cand, parsed = unanimous(coords, order, rows, opts)
    passed, failed = set(), {}
    for c in cand:
        ok, rep = B.invariants(parsed, [tuple(r) for r in rows], c)
        (passed.add(c) if ok else failed.__setitem__(c, next(k for k in ("affine", "polynomial", "lattice", "hull")
                                                              if isinstance(rep.get(k), dict) and not rep[k]["holds"])))
    return cand, passed, failed
def census(coords, order, rows, held, opts=None, population=None):
    """Each held-out lawful cell asked against the other rows, over the population (default: the box)."""
    import collections
    box = population or list(itertools.product(*order.values()))
    out = collections.Counter()
    for c in held:
        r = B.evaluate(spec(coords, order, box, [x for x in rows if tuple(x) != tuple(c)], opts), list(c))
        out[(r["decision"], r["binary"])] += 1
    return {str(k): v for k, v in sorted(out.items(), key=str)}
