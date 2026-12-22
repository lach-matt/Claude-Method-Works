"""RIG-AUD2: the smallest nonzero magnitudes remat produces (cells.py:35-68), to see whether a2ball's or the tail's ETA
omission (ETA only if the float radius is > 0) can matter: intervals of width 2^-7 and 2^-8 whose centre is 0 or the
smallest nonzero grid value (2^-25), and random ones, degree n = 48, M = 9.  Usage: python3 t_remat_small.py CODEDIR"""
import sys, os
CODE = os.path.abspath(sys.argv[1]); sys.path.insert(0, os.path.join(CODE, '..', 'g0')); sys.path.insert(0, CODE)
import numpy as np
import cells as CL
rng = np.random.default_rng(5)
ivs = []
for w in (2.0 ** -7, 2.0 ** -8):
    for c in (0.0, 2.0 ** -25, -2.0 ** -25, 3 * 2.0 ** -25):
        ivs.append((c - w / 2, c + w / 2))
ivs += [(x, x + 2.0 ** -7) for x in rng.uniform(-1, 1, 8)]
mm = mr = np.inf; zero_mid_pos_rad = 0
for lo, hi in ivs:
    B = CL.remat(lo, hi, 48, 9)
    nzm = np.abs(B.mid[B.mid != 0]); nzr = B.rad[B.rad != 0]
    mm = min(mm, nzm.min()); mr = min(mr, nzr.min())
print('intervals %d: smallest nonzero |mid| %.3e, smallest nonzero radius %.3e' % (len(ivs), mm, mr))
