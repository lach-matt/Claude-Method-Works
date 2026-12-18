"""diagnostic: the assembled ends of a test run against the stub's node values (WPE-K's GridFloatProvider on WPE's
evaluator nodes) on the same cells, name by name.  Prints, per name, ours (max over x pieces of the upper end, or min
of the lower end) and the stub's (max, or min, over what its cell() returns), and the ratio."""
import os, sys, json
from fractions import Fraction as Fr
import numpy as np
sys.dont_write_bytecode = True
CODE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'code')
sys.path.insert(0, os.path.abspath(CODE))
import e2, e2prov

run = os.path.abspath(sys.argv[1]); lev = int(sys.argv[2]) if len(sys.argv) > 2 else 0
cfg = json.load(open(os.path.join(run, 'config.json')))
A = np.load(os.path.join(run, e2.lname(lev), 'assembled.npz'))
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpek')
slabg, ratetest, _ = e2.r2_modules()
import wk
Z = wk.load('1A'); d = np.load(cfg['cover'])
P, _ = wk.provider('1A', rates=(np.asarray(d['ko'], float), np.asarray(d['ao'], float), np.asarray(d['ki'], float),
                                 np.asarray(d['ai'], float)), Z=Z)
ratetest.set_kappa(Fr(1, 100), Fr(1, 100))
T = ratetest.RateTest(P, Z['C'].shape[0] - 1, wk.MU_EXACT['1A'], Fr(float(Z['t1'])), Fr(float(Z['t2'])), wk.USTAR['1A'])
C = slabg.Cells(T.dom)
ids = [C.add(float(a), float(b), float(c), float(dd), int(dp)) for (a, b, c, dd), dp in zip(A['cellbox'], A['depth'])]
print('stub names not in ours:', sorted(set(P.names()) - set(e2.R2_UP + e2.R2_LO)))
print('ours not in stub:', sorted(set(e2.R2_UP + e2.R2_LO) - set(P.names())))
rows = []
for nm in e2.R2_UP + e2.R2_LO:
    if nm not in P.names():
        continue
    iv = P.cell(nm, C, ids)
    lo, hi = np.asarray(iv.lo, float), np.asarray(iv.hi, float)
    ours = np.asarray(A[nm], float)
    if nm in e2.R2_UP:
        o, s = ours.max(axis=-1), hi.max(axis=-1)
    else:
        o, s = ours.min(axis=-1), lo.min(axis=-1)
    for k in range(len(ids)):
        r = o[k] / s[k] if s[k] != 0 else float('nan')
        rows.append((nm, int(A['cells'][k]), float(o[k]), float(s[k]), r, hi.shape))
        flag = '' if ((nm in e2.R2_UP and o[k] >= s[k]) or (nm in e2.R2_LO and o[k] <= s[k])) else '   <-- ours tighter than the stub'
        print('%-7s cell %6d  ours %.6g  stub %.6g  ratio %.4f  stub shape %s%s' % (nm, A['cells'][k], o[k], s[k], r, hi.shape, flag))
print('x pieces ours: ', A[e2.R2_UP[0]].shape)
