# tails of a test element's Chebyshev coefficients (field m and s): max over the other two indices per degree
import sys, numpy as np
sys.path.insert(0, '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/solver')
import approx
for fn in sys.argv[1:]:
    C = approx.read_coef(fn)[0]
    for F, nm in [(0, 'R'), (1, 'm'), (4, 's')]:
        h = np.abs(C[F][..., 0])
        st = h.max(axis=(1, 2)); ss = h.max(axis=(0, 2)); sx = h.max(axis=(0, 1))
        print('%s %s | t-deg 30/45/60: %s | sigma-deg 40/60/80/100: %s | x-deg 90/110/124: %s' % (fn.split('/')[-1], nm,
              ' '.join('%.1e' % st[q] for q in (30, 45, 60)), ' '.join('%.1e' % ss[q] for q in (40, 60, 80, 100)), ' '.join('%.1e' % sx[q] for q in (90, 110, 124))))
