"""per cell: the jets' order-0 TMK hull of each field, R^2, and where the reciprocal fails. usage: d2_jets.py I J CELL [CELL..]"""
import sys, time, warnings
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpgf/diag')
from setup import *
import tmk as TK, cells3 as C3, bjet as BJ, phic as PH
from bjet import BJet
from che import mul, smul
TK.set_order(3)
i, j = int(sys.argv[1]), int(sys.argv[2])
bg, grid, cells, batches = gcells(i, j)
def hull(t):
    rho, lo, hi = t._hull3(); return float(lo[0]), float(hi[0]), float(rho[0]), float(np.abs(t.c[0]).max())
for c in [int(a) for a in sys.argv[3:]]:
    t0 = time.process_time()
    with warnings.catch_warnings(record=True) as w:
        warnings.simplefilter('always')
        F, (Ut, Vt, Xt) = C3.cell_jets_tmk_shared(bg, cells[c:c + 1], 3)
    t1 = time.process_time()
    print('cell', c, cells[c].tolist(), 'jets %.1f CPU-s' % (t1 - t0), 'warnings', [str(x.message) for x in w], 'diag', {k: v for k, v in bg.diag.items() if k != 'seed'}, bg.diag.get('seed'))
    ub = Ut.to_ball(); vb = Vt.to_ball()
    print('   u in [%.6g, %.6g]  v in [%.6g, %.6g]' % (float((ub.mid - ub.rad).ravel()[0]), float((ub.mid + ub.rad).ravel()[0]), float((vb.mid - vb.rad).ravel()[0]), float((vb.mid + vb.rad).ravel()[0])))
    for k in ('R', 'm', 'n', 'W', 's'):
        v0 = F[k].c[0]
        lo, hi, rho, cm = hull(v0)
        print('   %s value hull [%.6g, %.6g] spread %.4g |c0| %.4g rad %.3g ; max|jet coeff mid| %.3g' % (k, lo, hi, rho, cm, float(v0.rad[0]),
              float(np.abs(F[k].c.c).max())))
    R = F['R']; Rsq = mul(R, R)
    lo, hi, rho, cm = hull(Rsq.c[0])
    print('   R^2 value hull [%.6g, %.6g] spread %.4g' % (lo, hi, rho))
