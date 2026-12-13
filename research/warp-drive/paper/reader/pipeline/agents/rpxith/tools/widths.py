#!/usr/bin/env python3
"""Resolved widths of given line ranges of chapter 87 in a reader tree (reader's own script).
usage: widths.py TREE a-b [a-b ...]"""
import os, sys
tree = sys.argv[1]; sys.path.insert(0, tree); os.chdir(tree)
import assemble as a
ch = a.load(); numbered, labels, p1 = a.number(ch); final, cnum, order, p2 = a.resolve(numbered, labels)
off = 0
for (f, raw), (g, nl) in zip(ch, numbered):
    assert len(raw) == len(nl), (f, len(raw), len(nl))
    if f.startswith('87-'):
        base = off; rawl = raw
    off += len(nl)
for rg in sys.argv[2:]:
    x, y = map(int, rg.split('-'))
    mx = max(range(x, y + 1), key=lambda i: len(final[base + i - 1]))
    mr = max(range(x, y + 1), key=lambda i: len(rawl[i - 1]))
    over = [(i, len(rawl[i-1]), len(final[base+i-1])) for i in range(x, y+1) if len(final[base+i-1]) > 120 or len(rawl[i-1]) > 120]
    print(rg, 'max raw %d at %d; max resolved %d at %d; over120:' % (len(rawl[mr-1]), mr, len(final[base+mx-1]), mx), over)
for i in (9894, 9895, 10450, 10451, 10452, 10453, 10454, 10455):
    print(i, len(rawl[i-1]), len(final[base+i-1]), final[base+i-1][:70])
