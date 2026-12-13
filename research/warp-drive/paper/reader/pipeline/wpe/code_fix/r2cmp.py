"""R-WPE: R2 on the R1c cells of a case at a depth, with WPE's ratetest and with code_fix/ratetest (exact rate minimum),
the R1c rates of that depth (WPE's npz, read only).  Prints both max lambda and fail counts and the largest difference.
usage: r2cmp.py CASE DEPTH"""
import sys, time, importlib.util, numpy as np
from fractions import Fraction as Fr
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
sys.path.insert(0, S + '/rwpe/w/m'); sys.path.insert(0, S + '/rwpe/w/r2'); sys.path.insert(0, S + '/rwpe/w/lib')
from stub import provider, MU_EXACT, USTAR
from slabg import grid_cells
def load_mod(name, path):
    sp = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
old = load_mod('rt_old', S + '/rwpe/w/r2/ratetest.py')          # = wpe/r2/ratetest.py with the paths of the copy
new = load_mod('rt_new', S + '/rwpe/code_fix/ratetest.py')
case, DEPTH = sys.argv[1], int(sys.argv[2])
t0 = time.process_time()
P0, Z = provider(case)
N = Z['C'].shape[0] - 1; uu, vv = Z['uu'], Z['vv']; t1, t2 = float(Z['t1']), float(Z['t2'])
R = np.load('%s/wpe/r1/phi_%s_c%d.npz' % (S, case, DEPTH)); Pp = R['pairs']
k = int(np.argmin(np.abs(Pp[:, 0] - t1) + np.abs(Pp[:, 1] - t2)))
Pr, _ = provider(case, rates=(uu, R['tao_%d' % k], vv, R['tai_%d' % k]))
out = {}
for lab, mod in (('WPE', old), ('fix', new)):
    T = mod.RateTest(Pr, N, MU_EXACT[case], Fr(t1), Fr(t2), USTAR[case])
    C, _ = grid_cells(T.dom, uu, vv); ids = list(range(len(C)))
    for d in range(DEPTH):
        nxt = []
        for i in ids:
            nxt.extend(C.children(i) if C.splittable(i) else [i])
        ids = nxt
    r = T.test(C, ids)
    out[lab] = r
    print('%s %s depth %d: %d cells, max lam %.13f, %d fail, cpu %.1f s' % (lab, case, DEPTH, len(ids), r['lam'].max(), int(np.sum(r['lam'] > 1)), time.process_time() - t0), flush=True)
dl = out['fix']['lam'] - out['WPE']['lam']; da = out['fix']['alpha'] - out['WPE']['alpha']; db = out['fix']['beta'] - out['WPE']['beta']
print('lam fix - WPE: min %.3e max %.3e, %d cells differ | alpha differs in %d cells (min diff %.3e), beta in %d (min %.3e)' % (
    dl.min(), dl.max(), int(np.sum(dl != 0)), int(np.sum(da != 0)), da.min(), int(np.sum(db != 0)), db.min()))
hw = int([l for l in open('/proc/self/status') if l.startswith('VmHWM')][0].split()[1]) // 1024
print('cpu %.1f s, VmHWM %d MB' % (time.process_time() - t0, hw))
