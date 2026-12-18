"""Compare the recomputed point intervals with the printed table, widths and the five f_ll intervals.
Usage: python3 points_compare.py work/tables.pkl work/points_out.pkl"""
import sys, pickle, math
import numpy as np
from fractions import Fraction as Fr
T = pickle.load(open(sys.argv[1], 'rb')); P = pickle.load(open(sys.argv[2], 'rb'))['out']
ABS = ['ll', 'ln', 'nn', 'lx', 'nx', 'xx', '11', '22']
U = {1: 1e-5, 2: 1e-7}
for kind in (1, 2):
    lo, hi = P[kind]['lo'], P[kind]['hi']
    mag = np.maximum(np.abs(lo), np.abs(hi))      # (8,24,24,28)
    M = mag.max(axis=0)
    ratio = M / U[kind]
    vmin = np.ceil(ratio).astype(int)              # smallest integer v with M <= v u (float ratio; margins checked below)
    pr = T['points'][kind]
    diff = pr - vmin
    print('kind', kind, ': printed - recomputed smallest: min', diff.min(), 'max', diff.max(),
          'count !=0:', int((diff != 0).sum()), 'of', diff.size)
    # margins: distance of ratio from the integers
    frac = ratio - np.floor(ratio)
    close = np.minimum(frac, 1 - frac)
    print('   closest approach of max|I|/u to an integer:', close.min(), 'at', np.unravel_index(close.argmin(), close.shape))
    bad = np.argwhere(diff != 0)
    for b in bad[:20]:
        p, q, r = b
        print('   (p,q,r)=', tuple(b), 'printed', pr[p, q, r], 'recomputed', vmin[p, q, r], 'max|I|/u =', ratio[p, q, r],
              'component', ABS[int(mag[:, p, q, r].argmax())])
    print('   max printed', pr.max(), 'at', np.unravel_index(pr.argmax(), pr.shape),
          'max recomputed', vmin.max(), 'at', np.unravel_index(vmin.argmax(), vmin.shape))
    v2 = vmin.copy(); v2[0, 23, 10 if kind == 1 else 6] = -1
    print('   largest other entry (recomputed):', v2.max())
    print('   J^R_0 lower end: min', P[kind]['Rlo'].min(), 'at', np.unravel_index(P[kind]['Rlo'].argmin(), P[kind]['Rlo'].shape))
# widths
W = {}
for kind in (1, 2):
    lo, hi = P[kind]['lo'], P[kind]['hi']
    wd = (hi - lo)                                  # (8,24,24,28)
    W[kind] = wd
    wpq = np.ceil(wd.max(axis=(0, 3)) / 1e-9).astype(int)
    print('widths kind', kind, ': printed - recomputed: min', (T['widths'] - wpq).min(), 'max', (T['widths'] - wpq).max(),
          'count !=0', int((T['widths'] != wpq).sum()))
    print('   max', wpq.max(), 'at', np.unravel_index(wpq.argmax(), wpq.shape))
    ab, r = np.unravel_index(wd[:, 0, 23, :].argmax(), wd[:, 0, 23, :].shape)
    print('   widest interval at (0,23):', ABS[ab], 'r =', r, 'width', wd[ab, 0, 23, r])
    rat = wd.max(axis=(0, 3)) / 1e-9; fr = rat - np.floor(rat)
    print('   closest approach of width/1e-9 to integer:', np.minimum(fr, 1 - fr).min())
both = np.ceil(np.maximum(W[1], W[2]).max(axis=(0, 3)) / 1e-9).astype(int)
print('widths, max over both kinds: printed - recomputed', (T['widths'] - both).min(), (T['widths'] - both).max())
# the five f_ll intervals
for e in T['fll']:
    kind = e['kind']; p, q, r = e['pqr']
    lo = P[kind]['lo'][0, p, q, r]; hi = P[kind]['hi'][0, p, q, r]
    others = max(max(abs(P[kind]['lo'][i, p, q, r]), abs(P[kind]['hi'][i, p, q, r])) for i in range(1, 8))
    plo, phi, poth = float(e['lo']), float(e['hi']), float(e['other'])
    ok = plo <= lo and hi <= phi and others <= poth
    print('kind', kind, (p, q, r), 'recomputed [%.8e, %.8e] other %.5e ; printed [%s, %s] %s ; contains: %s' %
          (lo, hi, others, e['lo'], e['hi'], e['other'], ok))
