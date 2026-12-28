"""The reading of the 99 rows for the tube round the hole (item 828, F2), and the 12 steps that have no row: loader.

Data in walk_rows_828.txt, first part, one row a line:  key | station (L: large end) | speaks of | comes in | goes out |
verdict | why | what it would need | question.  Second part, a step without a row:  step | station | comes in | goes
out | what happens, by which law | how sure | page | question.
Verdicts: TRUE (says it of the tube as worded) / WORD (true after a small change of words or one new number) / HOLE
(true of the hole at the centre, not of the way) / SILENT (stands by itself; its subject isn't in the tube, and nothing
has to take its place) / ANEW (the tube says otherwise, or the trip needs something else in its place)."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
A, B = open(os.path.join(HERE, "walk_rows_828.txt"), encoding="utf-8").read().split("\n=====\n")


def cut(text, names):
    out = []
    for line in text.strip().split("\n"):
        f = [x.strip() for x in line.split(" | ")]
        assert len(f) == len(names), line
        out.append(dict(zip(names, f)))
    return out


def rows():
    return cut(A, "key st speaks inn out verdict why needs q".split())


def norow():
    return cut(B, "step st inn out law sure page q".split())
