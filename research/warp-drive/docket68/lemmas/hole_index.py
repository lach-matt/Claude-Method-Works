#!/usr/bin/env python3
"""hole_index.py -- item 741: an index of all the holes, and the cell our corridor falls in.

M, 741: "And does our corridor perhaps describe a different type of blackhole/wormhole/whitehole that we can formalize a
theory of existence for?"  The method's own way to ask it: put every kind that is known into one index, and see whether
our cell is held, forbidden, or demanded and empty.  The lists are those of item 736 (292 entries); the closing rule is
tools/cypher.py's, R of section 32.4.1, imported and not copied.  The page is EXISTENCE-741.md, section 5.

Four marks, each with its order:
  W  the least sphere met on the way in, against the mouth:  0 none, 1 narrower, 2 as wide, 3 wider (no mouth at all)
  G  the glow:                                               0 none, 1 some
  P  the way through for light:                              0 none, 1 one way, 2 both ways
  T  in time:                                                0 always there, 1 begins or ends, 2 begins and ends
  H1 (computed) THE HELD CELLS.  106 of the 111 closed formulas (W, G and P from catalogue_736.py's own verdicts, T = 0)
     and seven cells in time (rows named below) fill 13 cells of 72.
  H2 (computed) OURS IS EMPTY.  One surface, as wide as the mouth, no glow, one way, that begins and ends: (2, 0, 1, 2).
     The same shape that always was, (2, 0, 1, 0), is held, by six entries: four shapes, two of them the record's own.
  H3 (computed) THE RULE DEMANDS IT.  The closing rule asks for 11 more cells, ours among them.
  H4 (exact) THREE OF THE 11 ARE FORBIDDEN: no mouth, and yet a glow.  A glow sits at a face, so there is none.
  H5 (computed) ONE IS FILLED BY A FORMULA IN THE LISTS: the charged bounce at its cold end, (1, 0, 1, 0).
  H6 (computed) HOW MUCH THE DEMAND IS WORTH.  It asks for 11 of 59 empty cells.  Three of the method's five languages
     ask for ours and two don't.  It rests on no formula of our own: without the record's shapes it stands.
  H7 (computed) TWO MARKS ARE ENOUGH TO TELL THE STILL ONE APART: as wide as the mouth, and no glow.
What it does not claim: that a demanded cell exists.  In the record a demanded cell is a question (predict.py).
ASSUMED: the four marks and their order are the board's choice; a formula stands for its row at one set of numbers.
Run: python3 hole_index.py [--table | --selftest | --mutants]                                  (20 s; mpmath, sympy)
"""
import collections
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)); D68 = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(D68)))
sys.path[:0] = [HERE, os.path.join(ROOT, "tools")]
import catalogue_736 as cat                                                          # noqa: E402
import cypher                                                                        # noqa: E402

MARKS = ("W", "G", "P", "T"); ORDER = {"W": [0, 1, 2, 3], "G": [0, 1], "P": [0, 1, 2], "T": [0, 1, 2]}
OURS = (2, 0, 1, 2)
IN_TIME = {                                                                         # cell: (rows, why)
    (0, 1, 0, 1): (("BH-O01", "WH-T12"), "holes born from a collapse; the same run backwards"),
    (0, 1, 0, 2): (("BH-T53", "BH-T73"), "forms, stands and evaporates"),
    (0, 0, 0, 1): (("BH-T57",), "a cold hole left at the end; Kehle and Unger form one in finite time (2211.15742)"),
    (1, 1, 1, 1): (("WH-T30",), "the bounce whose weight changes, until it is an open wormhole (1902.04232)"),
    (1, 1, 1, 2): (("BH-T72", "WH-T18"), "a black hole that turns white and is gone"),
    (3, 0, 2, 1): (("ELLIS",), "shuts to a black hole, or blows up"),
    (3, 0, 2, 2): (("NULL-DUST",), "made out of a black hole, and there as long as its streams run")}
OWN = {"BH-T62", "BB-5D", "BB-5D-NULL", "TF-5D-NULL", "BRANE-BK-NULL"}                 # the record's own shapes
_memo = {}


def cell_of(v):
    k, least = v["verdict"], v.get("least")
    return {"all three": (0, 1, 0, 0) if least is None else (1, 1, 1, 0), "cold, endless": (0, 0, 0, 0),
            "one surface, cold": (2, 0, 1, 0), "one surface, warm": (2, 1, 1, 0), "open": (3, 0, 2, 0)}.get(k)


def held(own=True):
    if own not in _memo:
        out = collections.defaultdict(list); left = []
        for v in cat.table():
            c = cell_of(v)
            if c is None:
                left.append((v["id"], v["verdict"]))
            elif own or v["id"] not in OWN:
                out[c].append(v["id"])
        ids = {r["id"] for r in cat.rows()}
        for c, (rows, _) in IN_TIME.items():
            assert set(rows) <= ids, rows
            out[c] += list(rows)
        _memo[own] = (dict(out), left)
    return _memo[own]


def demanded(cells, language="order"):
    ix = cypher.Index("holes", list(MARKS), sorted(cells), value_order=ORDER)
    got, _ = getattr(cypher, "op_" + language)(ix, {})
    # the program codes each mark by its place in the order, which here is the mark itself
    return sorted(set(got) - set(cells))


def h1(mut=False):
    cells, left = held(); n = sum(len(v) for c, v in cells.items() if c[3] == 0)
    if mut:
        n -= 1
    return len(cells) == 13 and n == 106 and len(left) == 5, "%d formulas and %d cells in time fill %d of 72 cells; " \
        "%d formulas are left out (no hole, or a broken edge, or the sky's)" % (n, len(IN_TIME), len(cells), len(left))


def h2(mut=False):
    cells, _ = held(); still = cells[(2, 0, 1, 0)]; at = OURS if not mut else (2, 0, 1, 0)
    return at not in cells and len(still) == 6, "still: %s" % ", ".join(still)


def h3(mut=False):
    cells, _ = held(); d = demanded(cells if not mut else [c for c in cells if c[3] == 0])
    return len(d) == 11 and OURS in d and (2, 0, 1, 1) in d, "asked for: " + " ".join("%d%d%d%d" % c for c in d)


def h4(mut=False):
    cells, _ = held(); d = demanded(cells); bad = [c for c in d if c[0] == 3 and c[1] == 1]
    seen = [v["id"] for v in cat.table() if v["verdict"] == ("open" if not mut else "all three") and v.get("glow")]
    return len(bad) == 3 and not seen, "%d of them: a glow is the slope of f at a face, and with no mouth " \
        "f has no zero" % len(bad)


def h5(mut=False):
    M, q, a = 1.0, (1.0 if not mut else .8), .5                                     # R2 = x2 + a2, f = 1 - 2M/R + q2/R2
    f = lambda x: 1 - 2 * M / (x * x + a * a) ** .5 + q * q / (x * x + a * a)
    x0 = (M * M - a * a) ** .5; e = 1e-5
    cold = abs(f(x0)) < 1e-12 and abs(f(x0 + e) - f(x0 - e)) / (2 * e) < 1e-6 and f(0) > 0
    ids = {r["id"]: r for r in cat.rows()}
    return cold and "2104.11376" in ids["BH-T61"]["source"], "BH-T61 at Q = M, a = M/2: cold faces at R = M, and " \
        "inside them a least sphere of half that, where f = %.0f" % f(0)


def h6(mut=False):
    cells, _ = held(); ask = [n for n in ("order", "geometry", "algebra", "statistics", "information")
                              if OURS in demanded(cells, n)]
    less, _ = held(False); still = less.get((2, 0, 1, 0), [])
    if mut:
        less = {c: v for c, v in less.items() if c[0] != 2}
    return ask == ["order", "geometry", "algebra"] and OURS in demanded(less) and len(still) == 3, \
        "asked for by %s; without the record's own shapes it stands on %s" % (", ".join(ask), ", ".join(still))


def h7(mut=False):
    cells, _ = held(); pick = lambda c: (c[0], c[1]) if not mut else (c[0], c[2])
    like = {c for c in cells if pick(c) == pick(OURS)}
    return like == {(2, 0, 1, 0)}, "of the 13 held cells only the still one-surface shape has both"


CHECKS = [("H%d" % i, fn) for i, fn in enumerate((h1, h2, h3, h4, h5, h6, h7), 1)]


def selftest():
    return all(fn()[0] for _, fn in CHECKS)


def main():
    if "--table" in sys.argv:
        cells, left = held(); d = demanded(cells)
        for c in sorted(cells):
            print(c, len(cells[c]), "" if c[3] == 0 else IN_TIME[c][1], ", ".join(cells[c][:8]))
        print("asked for and empty:", d); print("left out:", left); return 0
    if "--mutants" in sys.argv:
        got = [(n, not fn(True)[0]) for n, fn in CHECKS]
        for n, c in got:
            print(n, "caught" if c else "NOT CAUGHT")
        print("mutants: %d of %d caught" % (sum(c for _, c in got), len(got)))
        return 0 if all(c for _, c in got) else 1
    bad = 0
    for n, fn in CHECKS:
        ok, note = fn(); bad += not ok
        print("%-3s %s  %s" % (n, "ok " if ok else "BAD", note))
    print("%s: %d of %d" % ("selftest" if "--selftest" in sys.argv else "checks", len(CHECKS) - bad, len(CHECKS)))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
