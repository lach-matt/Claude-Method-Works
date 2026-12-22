"""pilot cell 936 (s1, level 0, chunk 234, box [-0.125, 0] x [-0.375, -0.25] x [-1, -0.875]) and its 8 children in the
s1x fixture: the cplc sidecar against mexact's values at the 8 points of grid_t1 (t in {-0.1, -0.03}, sigma in {-0.36,
-0.27}, x in {-0.99, -0.9}), all inside the parent; for each child, the points of grid_t1 that lie in it.
usage: val936.py   (prints a table; exit 1 if any enclosure is below a point value)"""
import os, sys, glob, numpy as np
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = os.path.join(W, 'pilot', 's1x'); MX = os.path.join(W, 'ref', 'mex', 'rig', 'out')
pts = []
for f in sorted(glob.glob(os.path.join(MX, 's1_grid_t1_c*.npz'))):
    Z = np.load(f)
    for p in range(Z['Mf'].shape[1]):
        pts.append(dict(t=None, X=float(Z['X'][p]), it=int(Z['it']), js=int(Z['js'][p * len(Z['js']) // Z['Mf'].shape[1]]),
                        **{q: Z[q][:, p] for q in ('Mf', 'Mp', 'Mm', 'Mpar', 'H')}))
G = np.load(os.path.join(W, 'ref', 'mex', 'rig', 'grid_t1.npz'))
for p in pts:
    p['t'] = float(G['tg'][p['it']]); p['s'] = float(G['sg'][p['js']])
nm = {'Mf': 'M_%d', 'Mp': 'M_%d_p', 'Mm': 'M_%d_m', 'Mpar': 'M_%d_par', 'H': 'H_%d'}
bad = 0
def cells(L):
    Lv = np.load(os.path.join(R, 'levels', 'L%02d.npz' % L))
    for f in sorted(glob.glob(os.path.join(R, 'store', 'L%02d' % L, 'c?????.cplc.npz'))):
        E = np.load(f)
        for r, gid in enumerate(E['id'].tolist()):
            yield gid, Lv['box'][gid], {k: E[k][r] for k in E.files if k != 'meta'}
rows = []
for L in (0, 1):
    for gid, box, E in cells(L):
        inside = [p for p in pts if box[0][0] <= p['t'] <= box[0][1] and box[1][0] <= p['s'] <= box[1][1] and box[2][0] <= p['X'] <= box[2][1]]
        if not inside:
            continue
        worst = (np.inf, '')
        for q, f in nm.items():
            for m in range(4):
                mxv = max(p[q][m] for p in inside)
                bad += E[f % m] < mxv
                worst = min(worst, (E[f % m] / mxv, f % m))
        rows.append((L, gid, len(inside), E['M_0'], max(p['Mf'][0] for p in inside), E['M_3'], max(p['Mf'][3] for p in inside), worst))
print('| level | cell | points | M_0 enclosure | M_0 max at points | M_3 enclosure | M_3 max at points | smallest ratio enclosure / max (quantity) |')
print('|---|---|---|---|---|---|---|---|')
for L, gid, n, a, b, c, d, w in rows:
    print('| %d | %d | %d | %.5g | %.5g | %.5g | %.5g | %.4f (%s) |' % (L, gid, n, a, b, c, d, w[0], w[1]))
print('values below a point: %d' % bad)
sys.exit(1 if bad else 0)
