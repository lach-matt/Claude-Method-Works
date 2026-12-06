#!/usr/bin/env python3
"""The per-segment convergence criterion (PROD-PREP; I-RULE's plan): from the cell files of a segment (seg_SS/cell_*.bin,
format RULECL3, read and checksummed as cellspot.py does), every cell's history of max |r| per outer step (the spot
values the rule stores in each cell file).  The last entry is the defect before the last correction; a cell passes if
that entry is <= LAST (default 1e-57, two decades below the rule accuracy 1e-55 for p = 52) or the cell has reached the
arithmetic's floor (two consecutive entries within a factor 100 below 1e-80).  Prints the worst cells, the decades
gained per step (min, median), and a histogram of the last entries.
usage: segcheck.py SEGDIR [LAST]"""
import sys, os, glob, math, statistics
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'meas'))
from cellspot import read_cell, lg
d = sys.argv[1]; LAST = float(sys.argv[2]) if len(sys.argv) > 2 else 1e-57
cells = [read_cell(f) for f in sorted(glob.glob(os.path.join(d, 'cell_*.bin')))]
bad = []; gains = []; hist = {}
for c in cells:
    r = [lg(x) for x in c['rmax']]
    g = [a - b for a, b in zip(r, r[1:]) if a > -1e9 and b > -1e9 and a > -80]
    gains += g
    floor = len(r) >= 2 and r[-1] < -80 and r[-2] < -80 and abs(r[-1] - r[-2]) < 2
    passed = r[-1] <= math.log10(LAST) or floor
    hist[int(math.floor(r[-1]))] = hist.get(int(math.floor(r[-1])), 0) + 1
    if not passed: bad.append((c['i'], c['j'], r))
print('%s: %d cells; parameter digest %s' % (d, len(cells), cells[0]['digest'][:16] if cells else '-'))
if gains: print('decades gained per outer step (entries above 1e-80): min %.1f, median %.1f, max %.1f' % (min(gains), statistics.median(gains), max(gains)))
print('last entry log10 histogram: %s' % ', '.join('%d: %d' % (k, hist[k]) for k in sorted(hist)))
worst = sorted(cells, key=lambda c: -lg(c['rmax'][-1]))[:5]
for c in worst: print('  worst: cell (%d,%d) last %.2e; history %s' % (c['i'], c['j'], 10 ** lg(c['rmax'][-1]), ' '.join('%.1e' % 10 ** lg(x) if x else '0' for x in c['rmax'])))
print('CRITERION PASSES (every last entry <= %.0e or at the floor)' % LAST if not bad else 'CRITERION FAILS for %d cells: %s' % (len(bad), bad[:10]))
sys.exit(1 if bad else 0)
