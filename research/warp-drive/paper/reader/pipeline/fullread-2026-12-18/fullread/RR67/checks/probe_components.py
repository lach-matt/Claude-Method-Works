"""Which component decides each entry of the points table, and by how much (in units of that component's interval
width) the deciding interval exceeds the next lower integer; locates the one disagreeing entry.
Run from the unit directory: python3 checks/probe_components.py work/points_out.pkl"""
import sys, pickle, numpy as np
P = pickle.load(open(sys.argv[1], 'rb'))['out']
ABS = ['ll', 'ln', 'nn', 'lx', 'nx', 'xx', '11', '22']
for kind, u in ((1, 1e-5), (2, 1e-7)):
    lo, hi = P[kind]['lo'], P[kind]['hi']
    mag = np.maximum(np.abs(lo), np.abs(hi)); M = mag.max(axis=0); v = np.ceil(M / u)
    am = mag.argmax(axis=0)
    print('kind', kind, 'deciding component counts', {ABS[i]: int((am == i).sum()) for i in range(8)})
    ex = mag - (v - 1) * u; wd = hi - lo
    rel = np.where(ex > 0, ex / wd, np.inf)
    for i, ab in enumerate(ABS):
        r = rel[i]; fin = np.isfinite(r)
        if fin.any():
            print('   %s forcing %d entries; smallest excess/width %s' % (ab, int(fin.sum()), np.round(np.sort(r[fin])[:4], 5)))
lo, hi = P[2]['lo'][:, 3, 9, 27], P[2]['hi'][:, 3, 9, 27]
print('second kind, (p, q, r) = (3, 9, 27):')
for i in range(8): print('   f_%s in [%.10e, %.10e]' % (ABS[i], lo[i], hi[i]))
