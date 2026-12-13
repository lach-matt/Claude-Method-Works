"""WP-PROV2 pilot only: rewrite a fresh pilot's level 0 (no chunk written yet) to a subset of its cells, through the
run's own wpd.write_level, so that the pilot is small.  usage: cutl0.py WPD_DIR RUN ID[,ID...]
Refuses if any chunk of the run exists.  Never used on a production store."""
import sys, os, glob, json, importlib.util
import numpy as np
wdir, run, ids = sys.argv[1], os.path.abspath(sys.argv[2]), [int(q) for q in sys.argv[3].split(',')]
assert 'wpdp' not in run and 'p1A' not in os.path.basename(run), 'refused: not a pilot'
if glob.glob(os.path.join(run, 'store', '*', '*.npz')):
    sys.exit('refused: %s already has chunks' % run)
spec = importlib.util.spec_from_file_location('wpd', os.path.join(wdir, 'wpd.py')); W = importlib.util.module_from_spec(spec)
sys.argv = [os.path.join(wdir, 'wpd.py')]; spec.loader.exec_module(W)
cfg = W.cfg_load(run); D = W.domain(cfg)
P = np.load(os.path.join(run, 'levels', 'L00.npz'))
box, elem = P['box'][ids], P['elem'][ids]
print('cells', ids, 'boxes', box.tolist(), 'elems', elem.tolist())
n, nc = W.write_level(run, 0, box, elem, -np.ones(len(box), np.int64), np.full((len(box), len(W.QN)), np.inf), cfg, D)
print('level 0 rewritten: %d cells, %d chunks' % (n, nc))
