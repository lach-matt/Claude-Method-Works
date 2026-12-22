#!/usr/bin/env python3
"""N_o and N_i from the measured defect histories (PROD-PREP).  Reads the cell files of the column-0 run (meas/oA/seg_00,
(N_o, N_i) = (11, 25)) and of the N_i runs (meas/oB*/seg_00, cell (0,0), N_o = 8), exactly (cellspot.read_cell).
Entry k of a history is max|r| at the start of outer step k, i.e. the defect after k - 1 steps; so entry 10 of the
column-0 run is the defect of the production's (9, 25) result in that cell, and entry 11 shows whether one more step
still gains (the floor).  For each row: the steps needed to bring the defect below 1e-55 (the rule accuracy for p = 52,
three decades below the quantum) and below 1e-57 (two decades more), and the floor."""
import sys, os, glob, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cellspot import read_cell, lg
D = os.path.dirname(os.path.abspath(__file__))
def steps_to(r, t):                       # number of outer steps after which the defect is <= 10^t (entry index - 1)
    for k, x in enumerate(r):
        if x <= t: return k
    return None
print('column 0, (N_o, N_i) = (11, 25): defect after k outer steps, k = 0..10 (log10), per row')
rows = sorted((read_cell(f) for f in glob.glob(os.path.join(D, 'oA', 'seg_00', 'cell_*.bin'))), key=lambda c: c['j'])
allg = []
for c in rows:
    r = [lg(x) if x else -999 for x in c['rmax']]
    g = [a - b for a, b in zip(r, r[1:]) if a > -80 and b > -999]
    allg += g
    print('row %2d: %s | after 9: %.1e, after 10: %.1e | steps to 1e-55: %s, to 1e-57: %s, to 1e-75: %s | gains min %.1f med %.1f'
          % (c['j'], ' '.join('%6.1f' % x for x in r), 10 ** r[9] if len(r) > 9 else float('nan'), 10 ** r[10] if len(r) > 10 else float('nan'),
             steps_to(r, -55), steps_to(r, -57), steps_to(r, -75), min(g) if g else 0, sorted(g)[len(g) // 2] if g else 0))
if rows:
    s55 = [steps_to([lg(x) if x else -999 for x in c['rmax']], -55) for c in rows]
    s57 = [steps_to([lg(x) if x else -999 for x in c['rmax']], -57) for c in rows]
    fl = [lg(c['rmax'][10]) for c in rows if len(c['rmax']) > 10 and c['rmax'][10]]
    print('rows measured %d; max steps to 1e-55: %s, to 1e-57: %s; defect after 10 steps (the floor): %.1e .. %.1e'
          % (len(rows), max(s for s in s55 if s is not None), max(s for s in s57 if s is not None), 10 ** min(fl), 10 ** max(fl)))
print('\ncell (0,0) against N_i (N_o = 8; N_i = 25 from the column-0 run):')
for d in sorted(glob.glob(os.path.join(D, 'oB*'))):
    for f in glob.glob(os.path.join(d, 'seg_00', 'cell_*.bin')):
        c = read_cell(f); r = [lg(x) if x else -999 for x in c['rmax']]
        g = [a - b for a, b in zip(r, r[1:]) if a > -80 and b > -999]
        print('N_i = %s: %s | gains %s' % (os.path.basename(d)[2:], ' '.join('%6.1f' % x for x in r), ' '.join('%.1f' % x for x in g)))
