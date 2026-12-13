"""R-WP-D test harness: a provisional seed-1 run whose level 0 is exactly WP-D's pilot chunk L00/c00234 (4 cells), made with
wpd.py's own functions (as cmd_init, with level0 replaced); then the launcher runs it unchanged.  usage: mkrun.py W RUN TOL MAXLEV"""
import sys, os, json, time
W, RUN, TOL, MAXLEV = sys.argv[1], os.path.abspath(sys.argv[2]), sys.argv[3], int(sys.argv[4])
sys.path.insert(0, W); sys.argv = ['wpd.py']
import numpy as np, wpd
boxes = np.array([[[-0.125, 0.0], [-0.375, -0.25], [-1.0, -0.875]], [[-0.125, 0.0], [-0.375, -0.25], [-0.875, -0.75]],
                  [[-0.125, 0.0], [-0.375, -0.25], [-0.75, -0.625]], [[-0.125, 0.0], [-0.375, -0.25], [-0.625, -0.5]]])
assert not os.path.exists(os.path.join(RUN, 'config.json'))
os.makedirs(RUN, exist_ok=True)
cfg = dict(version=wpd.VERSION, mode='prov', run=RUN, K=3, N=5, words='full', chunk=4, batch=4, keep_jets=False,
           tol=(TOL if TOL == 'thr' else float(TOL)), maxlev=MAXLEV, created=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()))
cfg.update(seed=1, nt=16, ns=16, nx=16)
D = wpd.domain(cfg)
cfg['background'] = D.digest(); cfg['engine'] = wpd.engine_md5s(); cfg['cases'] = D.cases
cfg['lref'] = {c: wpd.LREF[c] for c in D.cases}; cfg['threshold'] = {c: wpd.threshold(c) for c in D.cases}
elems = np.zeros((len(boxes), 2), np.int64)
keep = np.zeros(len(boxes), bool)
for cs in D.cases:
    keep |= wpd.flags(D, boxes, elems, cs)[0]
cfg['level0'] = dict(cells=int(len(boxes)), kept=int(keep.sum()), note='R-WP-D harness: WP-D pilot chunk L00/c00234')
n, nc = wpd.write_level(RUN, 0, boxes[keep], elems[keep], -np.ones(int(keep.sum()), np.int64), np.full((int(keep.sum()), len(wpd.QN)), np.inf), cfg, D)
wpd.atomic_write_bytes(os.path.join(RUN, 'config.json'), json.dumps(cfg, indent=1).encode())
print('harness init %s: %d cells, %d chunks, tol %r, maxlev %d, background %s' % (RUN, n, nc, cfg['tol'], MAXLEV, cfg['background']))
