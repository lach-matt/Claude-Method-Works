"""recompute contract's L2 child/parent quantiles on a store with levels 0 and 1, from the chunks alone (no contract.py)"""
import sys, os, numpy as np, hashlib
run = sys.argv[1]
def ld(f):
    assert hashlib.sha256(open(f,'rb').read()).hexdigest() == open(f+'.sha256').read().split()[0], f
    return dict(np.load(f))
P1 = ld(run + '/levels/L01.npz'); P0 = ld(run + '/levels/L00.npz')
def letter(lev, P, q):
    v = np.full(len(P['box']), np.nan)
    for c in range(int(P['nchunk'])):
        Z = ld('%s/store/L%02d/c%05d.npz' % (run, lev, c)); v[Z['id']] = Z[q]
    return v
for q in ('L1', 'L2', 'L3', 'LR0'):
    c = letter(1, P1, q); p0 = letter(0, P0, q)
    assert set(P1['plev'].astype(int)) == {0}
    r = c / p0[P1['parent'].astype(int)]
    raw = letter(1, P1, q + '_raw') / p0[P1['parent'].astype(int)]
    print(q, 'n', len(r), 'min %.4f median %.4f max %.4f' % (r.min(), np.median(r), r.max()), 'raw==stored', bool(np.array_equal(raw, r)))
