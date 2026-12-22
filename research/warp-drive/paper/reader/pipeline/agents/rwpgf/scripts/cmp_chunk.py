"""R-WP-GF check 4: a chunk recomputed in srun under the patched wpd.py (tree_gf) against the stored chunk of p1A (read
only).  Per cell: residue (my census) or not; bit-identity of every array; for residue cells every upper end new <= stored."""
import sys, json
import numpy as np
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
ch = int(sys.argv[1])
A = np.load(S + '/wpdp/runs/p1A/store/L00/c%05d.npz' % ch)
B = np.load(S + '/rwpgf/srun/store/L00/c%05d.npz' % ch)
C = np.load(S + '/rwpgf/out/census.npz')
ids = A['id']; assert (B['id'] == ids).all()
res = C['l_res'][ids] > 0
ma, mb = json.loads(str(A['meta'])), json.loads(str(B['meta']))
print('chunk %d: %d cells, residue %d; stored failed %d cpu %.1f wpd %s; new failed %d cpu %.1f wpd %s gf %s' % (
    ch, len(ids), res.sum(), ma['failed'], ma['cpu_s'], ma['wpd_md5'][:8], mb['failed'], mb['cpu_s'], mb['wpd_md5'][:8], mb.get('gf_md5')))
keys = [k for k in A.files if k != 'meta']
assert set(keys) == set(k for k in B.files if k != 'meta'), 'array names differ'
ident_cells = np.ones(len(ids), bool)
for k in keys:
    a, b = A[k], B[k]
    eq = np.array([np.array_equal(a[q], b[q]) or (a[q].dtype.kind == 'f' and np.all((a[q] == b[q]) | (np.isnan(a[q]) & np.isnan(b[q])))) for q in range(len(ids))])
    ident_cells &= eq
nr = ~res
print('  non-residue cells bit-identical in every array: %d of %d' % ((ident_cells & nr).sum(), nr.sum()))
print('  residue cells bit-identical in every array: %d of %d' % ((ident_cells & res).sum(), res.sum()))
up = [k for k in keys if k[:1] in 'LH' or k.startswith(('k3_', 'psi'))]
if res.any():
    worse = {k: int((B[k][res] > A[k][res]).sum()) for k in up}
    print('  residue cells: count new > stored per upper end:', {k: v for k, v in worse.items() if v} or 'none')
    print('  residue cells k3: stored', ['%.6g' % x for x in A['k3_1A'][res]])
    print('                    new   ', ['%.6g' % x for x in B['k3_1A'][res]])
    r = B['k3_1A'][res] / A['k3_1A'][res]
    print('  k3 new/stored over residue cells: min %.9f max %.9f' % (r.min(), r.max()))
    lv = [k for k in keys if k.startswith('lev_')]
    if lv:
        d = max(float(np.max(np.abs(B[k][res] - A[k][res]) / np.maximum(np.abs(A[k][res]), 1e-300))) for k in lv)
        print('  lev_ arrays: max relative change over residue cells %.3g' % d)
if (~ident_cells & nr).any():
    q = np.nonzero(~ident_cells & nr)[0]
    print('  NON-IDENTICAL non-residue cells (positions):', q.tolist())
    for k in up:
        d = np.abs(B[k][q] - A[k][q]) / np.maximum(np.abs(A[k][q]), 1e-300)
        if d.max() > 0: print('     %s max rel diff %.3g' % (k, d.max()))
