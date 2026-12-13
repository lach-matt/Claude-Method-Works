"""R-WP-GF check 1: one G^Phi cell of a failing element, original blend then the fixed one.  Instruments the real
ProdBackground.cell_jets (wrapping prodbg.nz_cells and bg.poly_other) rather than a copy of its loop.
usage: diag_g.py I J CELL"""
import sys, time, traceback
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpgf/scripts')
from common import *
import tmk as TK, prodbg as PB, phic as PH, gffix as GF
from che import mul
TK.set_order(3)
i, j, cid = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
bg, grid, cells, batches = gcover(i, j)
cell = cells[cid:cid + 1]
print('element (%d,%d) grid %s cell %d box t %s sigma %s x %s' % (i, j, grid, cid, cell[0, 0].tolist(), cell[0, 1].tolist(), cell[0, 2].tolist()))
LOG = []
_nz = PB.nz_cells
def nz_w(J):
    c = J.c
    LOG.append(('w', float(np.abs(c.c).max()), float(np.max(c.rad)), float(np.abs(c.c[:, 0]).max()), float(np.ravel(c.rad[0])[0])))
    return _nz(J)
_po = PB.ProdBackground.poly_other
def po_w(self, i2, j2, cl, N, M, tj, sj, xj):
    G = _po(self, i2, j2, cl, N, M, tj, sj, xj)
    LOG.append(('G', (i2, j2), hull(tj.c[0]), hull(sj.c[0]), {k: float(np.abs(G[k].c.c).max()) for k in G}))
    return G
PB.nz_cells = nz_w; PB.ProdBackground.poly_other = po_w
_rec = TK.TMK.recip
def rec_w(self):
    try:
        return _rec(self)
    except AssertionError:
        rho, lo, hi = self._hull3()
        print('   recip refused: operand hull [%.6g, %.6g] (c0 %.6g, spread %.4g)' % (float(np.min(lo)), float(np.max(hi)), float(np.ravel(self.c[0])[np.argmin(lo)]), float(np.max(rho))))
        if LASTPOW:
            print('   last pow before it: p = %s, input hull [%.6g, %.6g] c0 %.6g, output hull [%.6g, %.6g] c0 %.6g' % LASTPOW[-1])
        raise
TK.TMK.recip = rec_w
LASTPOW = []
_pow = TK.TMK.pow
def pow_w(self, p):
    out = _pow(self, p)
    a = self._hull3(); b = out._hull3()
    k = int(np.argmin(b[1]))
    LASTPOW.append((p, float(np.ravel(a[1])[k]), float(np.ravel(a[2])[k]), float(np.ravel(self.c[0])[k]), float(np.ravel(b[1])[k]), float(np.ravel(b[2])[k]), float(np.ravel(out.c[0])[k])))
    return out
TK.TMK.pow = pow_w

def jets(tag):
    LOG.clear()
    t0 = time.process_time()
    F, (U, V, X) = bg.cell_jets(cell, 3)
    print('[%s] cell_jets N=3: %.1f CPU-s; diag %s' % (tag, time.process_time() - t0, {k: v for k, v in bg.diag.items() if k != 'seed'}))
    # the log: per neighbour a weight entry, then (if kept) a polynomial entry
    nb = [(a, b) for a in range(1, bg.case.nxi + 1) for b in range(1, bg.case.nv + 1) if (a, b) != (i, j)]
    q = 0; it = iter(LOG)
    pend = list(LOG)
    k = 0
    for (a, b) in nb:
        if k >= len(pend): break
        e = pend[k]; k += 1
        if e[0] != 'w': print('   log out of step', e); break
        line = '   neighbour %s: weight max|centre| %.3g max rad %.3g (value: |c| %.3g rad %.3g)' % (((a, b),) + tuple(e[1:]))
        if k < len(pend) and pend[k][0] == 'G' and pend[k][1] == (a, b):
            g = pend[k]; k += 1
            line += '\n      KEPT: its chart t\' [%.4g, %.4g] sigma\' [%.4g, %.4g]; max|G\' jet centre| %s' % (tuple(g[2]) + tuple(g[3]) + ({kk: '%.3g' % v for kk, v in g[4].items()},))
        else:
            line += '  -> dropped/zero'
        print(line)
    for k_ in ('R', 'm', 'n', 'W', 's'):
        lo, hi = hull(F[k_].c[0]); print('   F_%s value [%.6g, %.6g] rad %.3g' % (k_, lo, hi, float(np.ravel(F[k_].c[0].rad)[0])))
    Rsq = mul(F['R'], F['R']).c[0]
    lo, hi = hull(Rsq); print('   R^2 value hull [%.6g, %.6g]  -> recip %s' % (lo, hi, 'refuses' if (lo <= 0 <= hi) else 'ok'))
    return F

def gphi(tag):
    t0 = time.process_time()
    try:
        out, tm = PH.gphi_cells(bg, cell, bg.h_down, bg.hv_down, 1.0, 3, 0, K=3, method='tm', nb=4)
        print('[%s] gphi_cells: %.1f CPU-s; Gmax per |J| %s' % (tag, time.process_time() - t0, [float(out[k]['Gmax'][0]) for k in range(4)]))
        return out
    except AssertionError as ex:
        tb = traceback.extract_tb(sys.exc_info()[2])
        print('[%s] gphi_cells REFUSED after %.1f CPU-s: %s' % (tag, time.process_time() - t0, ex))
        for fr in tb[-6:]:
            print('     %s:%d in %s: %s' % (os.path.basename(fr.filename), fr.lineno, fr.name, fr.line))
        return None

print('== original blend')
jets('orig'); LASTPOW.clear(); gphi('orig')
print('== fixed blend (gffix.install all)')
GF.install('all')
assert PB.ProdBackground.cell_jets is GF.cell_jets_gf
jets('fix'); LASTPOW.clear(); gphi('fix')
r, g, who = GF.residue_cells(bg, cell)
print('gffix.residue_cells: residue %d genuine %d per neighbour %s' % (int(r[0]), int(g[0]), {k: v for k, v in who.items() if v != (0, 0)}))
