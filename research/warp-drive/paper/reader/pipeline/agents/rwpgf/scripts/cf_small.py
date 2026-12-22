"""R-WP-GF check 9: C_f's route under the fix, one residue cell.  As cmd_cf of wpd_l4_gf.py (042da6c7) with
--cf-phic fast: l4/phic_fast.py (1871c3b7, read in place) installed as the module phic with s2batch 1 before prodbg,
then prodbg.gphi_element_prod's call PH.gphi_cells(bg, cells, h_down, hv_down, mu_up(case mu), kmax 4, 0, K 3, 'tm', nb 4)
on one cell of element (I, J)'s G^Phi cover: MODE orig (prodbg as it is) or fix (gffix.install('all') and
gphi_gf.Robust(PH.gphi_cells, 2), as cmd_cf installs them).  usage: cf_small.py I J CELL MODE"""
import sys, os, time, importlib.util, hashlib
from fractions import Fraction
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
R = S + '/rwpgf'
PF = S + '/wpl4/patch/l4/phic_fast.py'
assert hashlib.md5(open(PF, 'rb').read()).hexdigest() == '1871c3b74fdd4bd7de196cbdbe73f8f2'
for p in (R + '/tree/code/eng', R + '/tree/code'):
    sys.path.insert(0, p)
sys.path.append(R + '/tree_gf/gf')
import numpy as np
spec = importlib.util.spec_from_file_location('phic', PF); m = importlib.util.module_from_spec(spec); sys.modules['phic'] = m
spec.loader.exec_module(m)
m._gphi_cells_orig = m.gphi_cells
def _gc(*a, **kw):
    kw.setdefault('s2batch', 1); return m._gphi_cells_orig(*a, **kw)
m.gphi_cells = _gc
sys.path.insert(0, R + '/scripts')
from common import case, gcover, CFG
import prodbg as PB
assert PB.PH is m
import k3b as KB
i, j, cid, mode = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
dec = KB.CASES[(CFG['case'][0], CFG['case'][1])]['mu']
mu = float(dec)
if Fraction(mu) < Fraction(dec): mu = float(np.nextafter(mu, np.inf))
bg, grid, cells, batches = gcover(i, j)
if mode == 'fix':
    import gffix as GF, gphi_gf as GG
    GF.install('all')
    PB.PH.gphi_cells = GG.Robust(PB.PH.gphi_cells, 2)
print('element (%d,%d) cell %d box %s; case mu %s -> %r; mode %s' % (i, j, cid, cells[cid].tolist(), dec, mu, mode), flush=True)
t0 = time.process_time()
try:
    out, tm = PB.PH.gphi_cells(bg, cells[cid:cid + 1], bg.h_down, bg.hv_down, mu, 4, 0, K=3, method='tm', nb=4)
    print('  bounded: Gmax per k %s, Gw per k %s, %.1f CPU-s' % ([float(out[k]['Gmax'][0]) for k in range(5)], [float(np.max(out[k]['Gw'])) for k in range(5)], time.process_time() - t0))
    if mode == 'fix':
        print('  Robust provenance', PB.PH.gphi_cells.prov, 'refused', PB.PH.gphi_cells.refused)
except AssertionError as ex:
    import traceback
    tb = traceback.extract_tb(sys.exc_info()[2])
    print('  REFUSED after %.1f CPU-s: %s at %s' % (time.process_time() - t0, ex, ['%s:%d' % (os.path.basename(f.filename), f.lineno) for f in tb[-4:]]))
