"""WPE-K: the WPE_PHI file of a rate npz (ko, ao, ki, ai: the chosen pair's rates that enter phi), every pair carrying the same
hat rates (WPE r1/mkpairs.py's rule), optionally scaled.  usage: mkphi.py CASE RATES.npz OUT.npz [SCALE]"""
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpek/code')
from wk import *
case, fn, out = sys.argv[1:4]; sc = float(sys.argv[4]) if len(sys.argv) > 4 else 1.0
d = np.load(fn)
phi_file(case, d['ko'], sc * np.asarray(d['ao'], float), d['ki'], sc * np.asarray(d['ai'], float), out)
Z = load(case); r = np.load(out); k = Z['k']
print(out, 'pairs', len(r['pairs']), 'chosen', k, 'Phi ends', phi_ends(Z, r['nu'], r['tao_%d' % k], r['nv'], r['tai_%d' % k]))
