"""the original engine on one G^Phi cell: catch the refusal and print the TMK hulls of the operands in phic.Side's frame
at the failing line (constant jet coefficients).  usage: d6_side.py I J CELL   (diagnostic; reads only)"""
import sys, traceback
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpgf/diag')
from setup import *
import tmk as TK, phic as PH
TK.set_order(3)
i, j, c = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
bg, grid, cells, batches = gcells(i, j)
def H(t):
    try:
        t = t.c[0] if hasattr(t, 'N') else t
        rho, lo, hi = t._hull3(); return '[%.6g, %.6g] rad %.3g' % (float(lo.ravel()[0]), float(hi.ravel()[0]), float(np.asarray(t.rad).ravel()[0]))
    except Exception as ex:
        return '?(%s)' % ex
try:
    out, tm = PH.gphi_cells(bg, cells[c:c + 1], bg.h_down, bg.hv_down, 1.0, 3, 0, K=3, method='tm', nb=4)
    print('no refusal: max G', max(float(np.max(out[k]['Gmax'])) for k in range(4)))
except AssertionError as ex:
    tb = sys.exc_info()[2]
    fr = None
    for f, ln in traceback.walk_tb(tb):
        print('  at %s:%d %s' % (f.f_code.co_filename.split('/')[-1], ln, f.f_code.co_name))
        if f.f_code.co_name == '__init__' and 'phic' in f.f_code.co_filename:
            fr = f
    print('refused:', ex)
    if fr is not None:
        L = fr.f_locals
        for nm in ('R', 'Rsq', 'om', 'P', 'Q', 'RP', 'D', 'sD', 'e2Q', 'm', 'n', 'W', 's'):
            if nm in L:
                print('   %-4s constant coefficient %s' % (nm, H(L[nm])))
        if 'Q' in L:
            q = L['Q']
            print('   Q jet: largest |coefficient mid| over the jet %.3g, largest rad %.3g' % (float(np.abs(q.c.c).max()), float(np.max(q.c.rad))))
