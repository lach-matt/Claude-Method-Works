#!/usr/bin/env python3
"""Coefficient tails of a pilot's four elements (PROD-PREP): for each element and field, the largest |c_abk| (leading
double part) at the degrees a (t), b (sigma), k (x) listed, the maximum taken over the other two indices; a plateau in
a direction is a floor of the solution (iteration, N1 data or discretisation), a decay is resolution.
usage: tails.py RUN.coef"""
import sys, numpy as np
sys.path.insert(0, '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/solver')
import approx
C = approx.read_coef(sys.argv[1])
for e, Ce in enumerate(C):
    i, j = e // 2 + 1, e % 2 + 1
    for F, nm in enumerate(('R', 'm', 'n', 'W', 's')):
        h = np.abs(Ce[F][..., 0]); nt, ns, nx = h.shape
        st = h.max(axis=(1, 2)); ss = h.max(axis=(0, 2)); sx = h.max(axis=(0, 1))
        pick = lambda n: sorted(set([n // 4, n // 2, (3 * n) // 4, n - 6, n - 1]))
        f = lambda s, n: ' '.join('%d:%.1e' % (q, s[q]) for q in pick(n))
        print('element (%d,%d) %s | t %s | sigma %s | x %s' % (i, j, nm, f(st, nt), f(ss, ns), f(sx, nx)))
