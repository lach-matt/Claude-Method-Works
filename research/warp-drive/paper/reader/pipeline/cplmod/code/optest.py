"""opnorm_top (dilation) against sqrt(gram_top(B)) for the off-diagonal bulk blocks on one box (computed)"""
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cpl, cells as CL, tmk as TK
TK.set_order(3)
seed = int(sys.argv[1]); case = sys.argv[2]; c = np.array([float(v) for v in sys.argv[3].split(',')]); k = int(sys.argv[4])
c = np.round(c / 2.0 ** -24) * 2.0 ** -24
bx = np.array([[[ci - 2.0 ** -k, ci + 2.0 ** -k] for ci in c]])
bg = CL.Background(seed)
orig = cpl.opnorm_top
alt = lambda B: np.sqrt(np.maximum(cpl.gram_top(B), 0))
r1 = cpl.cell_quantities(bg, bx, [case], N=4, mmax=0, want=('B',))
cpl.opnorm_top = alt
r2 = cpl.cell_quantities(bg, bx, [case], N=4, mmax=0, want=('B',))
for kk in sorted(r1):
    if kk.startswith('B_') and kk[2] != kk[4]:
        print(kk, 'dilation %.6f  gram %.6f' % (r1[kk][0], r2[kk][0]))
