"""Shared audit helpers. Read-only use of the program at the audit worktree."""
import itertools, json, os, sys, time
from pathlib import Path
# The audited checkout; AUDIT_ROOT points the same scripts at a later revision.
ROOT = Path(os.environ.get("AUDIT_ROOT", "/tmp/claude-0/s/274122499401/scratchpad/waud"))
sys.path.insert(0, str(ROOT))
from computational import cypher, cypher_binding as B  # noqa: E402

SRC = {"edition": "audit ground truth", "locator": "law", "generator": "audit", "coding": "exact"}


def spec(coords, order, population, rows, opts=None, uncertain=()):
    s = {"schema": B.SCHEMA, "name": "audit", "predicate": B.PREDICATE, "coordinates": list(coords),
         "value_order": {c: list(v) for c, v in order.items()},
         "population": {"cells": [list(c) for c in population], "source": "p"},
         "rows": [{"cell": list(c), "source": "r"} for c in rows]
                 + [{"cell": list(c), "source": "u"} for c in uncertain],
         "roster": "33.1", "options": opts or {"statistics_order": 2},
         "sources": {"p": dict(SRC), "r": dict(SRC), "u": {**SRC, "coding": "uncertain"}}}
    return s


def demanded(coords, order, rows, opts=None, population=None):
    """Cells every language admits from the rows (the binding's 'true' set), minus the rows."""
    box = list(itertools.product(*order.values()))
    parsed = B.validate_binding(spec(coords, order, population or box, rows, opts))
    sets = B.closures(parsed, [tuple(r) for r in rows])
    common = set.intersection(*(sets[l] for l in B.LANGUAGES))
    return common - set(map(tuple, rows)), sets
