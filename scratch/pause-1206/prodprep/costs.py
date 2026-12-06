#!/usr/bin/env python3
"""Cost of the production of (1, D_A) by the rule on this machine (PROD-PREP), from measured c_P, c_I and setup per node
(rule's own diagnostics), for the segment plan of sec:appc-parameters and a choice of (N_o, N_i).  Also the hand-off
points (column, xi, u) and the disk per segment (cell files, element records, element file).
usage: costs.py CP CI SETUP [NO NI] [THREADS EFF]"""
import sys, math
a = sys.argv[1:]
cP, cI, su = float(a[0]), float(a[1]), float(a[2])
No, Ni = (int(a[3]), int(a[4])) if len(a) > 4 else (9, 25)
th, eff = (int(a[5]), float(a[6])) if len(a) > 6 else (4, 0.9)
pxi, pv, M, nc, nr = 26, 39, 184, 32, 30
XI0 = -math.asinh(4500); XIE = -3421 / 500; W = (XIE - XI0) / nc
u = lambda xi: -1 + math.sinh(xi) / 500
nodes = (pxi + 1) * (pv + 1) * (M + 1)
cell = nodes * (No * cP + No * Ni * cI + su) * 1e-6
segs = [(0, 16), (16, 24), (24, 28), (28, 30), (30, 31), (31, 32)]
# element nodes owned per segment: elements (i, .) with xi-boxes [-9.105, -7.891], [-8.13, -6.842], N_t = 104, N_s = 136
def owned(seg):
    c0, c1 = seg; n = 0
    for lo, hi in ((-9.105, -7.891), (-8.13, -6.842)):
        m, h = (lo + hi) / 2, (hi - lo) / 2
        for k in range(105):
            x = m - h * math.cos(math.pi * k / 104)
            col = next((i for i in range(nc) if x <= XI0 + (i + 1) * W), nc - 1)
            if c0 <= col < c1: n += 137 * 2          # two v-elements, 137 v-nodes each
    return n
rec = 16 + 5 * (M + 1) * 48                         # one element-node record in a cell file
cellfile = 48 * (4 * (pv + 1) * (M + 1) + 5 * (pxi + 1) * (M + 1) + (pxi + 1) * (M + 1)) + 300
elem_int = 40.5                                     # compact bytes per integer (I-RULE)
print('per node: c_P %.1f us, c_I %.2f us, setup %.1f us; per cell (%d nodes) at (N_o, N_i) = (%d, %d): %.0f s cpu'
      % (cP, cI, su, nodes, No, Ni, cell))
print('seg cols    hand-off at col, xi, u      cells  core-h  wall-h(%d thr, %.0f%%)  elem nodes  disk: cells+records, elem file'
      % (th, 100 * eff))
tc = tw = 0; peak = 0; elem_total = 0
for s, (c0, c1) in enumerate(segs):
    n = (c1 - c0) * nr; ch = n * cell / 3600; wh = ch / (th * eff); tc += ch; tw += wh
    en = owned((c0, c1)); dc = n * cellfile + en * rec; de = en * 5 * (M + 1) * elem_int; elem_total += de
    peak = max(peak, dc + elem_total)
    print('%d  %2d-%-2d   %2d, %.5f, %.3f   %4d   %6.1f   %6.1f              %6d      %.2f GB + %.2f GB'
          % (s, c0, c1 - 1, c1, XI0 + c1 * W, u(XI0 + c1 * W), n, ch, wh, en, dc / 1e9, de / 1e9))
print('total %.1f core-h, %.1f h wall (%.1f days); element files %.2f GB; disk peak (cells of one segment + element files so far) %.2f GB'
      % (tc, tw, tw / 24, elem_total / 1e9, peak / 1e9))
print('hand-off file: %d integers, about %.1f MB compact' % (nr * 4 * (pv + 1) * (M + 1), nr * 4 * (pv + 1) * (M + 1) * elem_int / 1e6))
