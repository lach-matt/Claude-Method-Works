#!/usr/bin/env python3
"""K3-DEC census of p1A's stored k3 over the complete chunks copied into S/k3dec/p1Acopy (read only there; nothing of the
run is touched).  For every cell of every complete chunk of every level present in the copy: element, box, id, the stored
k3_1A, may_1A, and k3 recomputed from the stored (parent-intersected) letters by wpd.k3_case at the run's constants
(k3b.CASES (1, A): theta 11/16, mu 1e-5, s_b 1e-4), compared bit for bit with the stored value.  Leaves are cells with no
child in a later level present in the copy.  Writes census.npz (per cell) and prints the tables.
Labels: the stored k3 upper ends are outward enclosures about p1A's background (PROVED of it, as stored); counts, CPU and
regions are computed; (u, v) are float images of the box centres for location only."""
import sys, os, json, glob
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
RUNC = S + '/k3dec/p1Acopy'
sys.path.insert(0, S + '/wpdp')
sys.dont_write_bytecode = True
import numpy as np
import wpd
QN = wpd.QN
L = 3791.25; THR = 21332.03333333333
cfg = json.load(open(RUNC + '/config.json'))
assert cfg['lref']['1A'] == L and abs(cfg['threshold']['1A'] - THR) < 1e-9
# element boxes (s1A.cfg, read): xi box, v box; u = A sinh(xi) - 1, A = 1/500
EL = {(1, 1): (-1821/200, -7891/1000, 1/2, 21231/10000), (1, 2): (-1821/200, -7891/1000, 18769/10000, 7171/2000),
      (2, 1): (-813/100, -3421/500, 1/2, 21231/10000), (2, 2): (-813/100, -3421/500, 18769/10000, 7171/2000)}
def uv(box, e):
    xl, xh, vl, vh = EL[e]; m, h = (xl + xh) / 2, (xh - xl) / 2; mv, hv = (vl + vh) / 2, (vh - vl) / 2
    t = box[:, 0, :]; s = box[:, 1, :]
    u = np.sinh(m + h * t) / 500 - 1; v = mv + hv * s
    return u, v
levs = sorted(int(os.path.basename(f)[1:3]) for f in glob.glob(RUNC + '/levels/L??.npz'))
rows = []; nbad = 0; nchk = 0
for lev in levs:
    P = dict(np.load(RUNC + '/levels/L%02d.npz' % lev))
    for f in sorted(glob.glob(RUNC + '/store/L%02d/c?????.npz' % lev)):
        assert wpd.complete(f), f
        Z = np.load(f); meta = json.loads(str(Z['meta']))
        ids = Z['id']; assert np.array_equal(Z['box'], P['box'][ids])
        vals = {q: Z[q] for q in QN}
        k3r = wpd.k3_case('1A', vals)[0]
        same = (k3r == Z['k3_1A']) | (np.isinf(k3r) & np.isinf(Z['k3_1A']))
        nbad += int((~same).sum()); nchk += len(ids)
        e = tuple(Z['elem'][0]); u, v = uv(Z['box'], e)
        for i in range(len(ids)):
            rows.append(dict(lev=lev, chunk=meta['chunk'], id=int(ids[i]), parent=int(Z['parent'][i]), plev=int(Z['plev'][i]),
                             e=e, box=Z['box'][i], k3=float(Z['k3_1A'][i]), k3r=float(k3r[i]),
                             may=bool(Z['may_1A'][i]), sure=bool(Z['sure_1A'][i]), cpu=meta['cpu_s'] / meta['ncells'],
                             u=(float(u[i, 0]), float(u[i, 1])), v=(float(v[i, 0]), float(v[i, 1])),
                             let={q: float(Z[q][i]) for q in QN}, raw={q: float(Z[q + '_raw'][i]) for q in QN}))
print('levels in copy:', levs, '; cells read:', len(rows), '; k3 recomputed from stored letters equals stored k3_1A at', nchk - nbad,
      'of', nchk, 'cells (bit for bit)')
# leaves: no child in a later level present
child_of = set()
for r in rows:
    if r['parent'] >= 0: child_of.add((r['plev'], r['parent']))
for r in rows: r['leaf'] = (r['lev'], r['id']) not in child_of
np.savez(S + '/k3dec/census.npz', lev=[r['lev'] for r in rows], id=[r['id'] for r in rows], parent=[r['parent'] for r in rows],
         plev=[r['plev'] for r in rows], elem=np.array([r['e'] for r in rows]), box=np.array([r['box'] for r in rows]),
         k3=[r['k3'] for r in rows], k3r=[r['k3r'] for r in rows], may=[r['may'] for r in rows], leaf=[r['leaf'] for r in rows],
         cpu=[r['cpu'] for r in rows], u=np.array([r['u'] for r in rows]), v=np.array([r['v'] for r in rows]),
         chunk=[r['chunk'] for r in rows],
         let=np.array([[r['let'][q] for q in QN] for r in rows]), raw=np.array([[r['raw'][q] for q in QN] for r in rows]))
TOL = [(1.0, 'L'), (1.08, '1.08 L'), (1.25, '1.25 L'), (1.5, '1.5 L'), (2.0, '2 L')]
print('\nper element and level, leaves with may_1A (all cells of the copy):')
print('elem lev | leaves | hot(thr) | max k3 (all) | max non-hot | median non-hot | ' + ' | '.join('>%s' % n for _, n in TOL) + ' (non-hot)')
for lev in levs:
    for e in sorted(EL):
        R = [r for r in rows if r['lev'] == lev and r['e'] == e and r['leaf'] and r['may']]
        if not R: continue
        k = np.array([r['k3'] for r in R]); hot = k >= THR; nh = k[~hot]
        print('%s %d | %d | %d | %.1f | %.2f | %.1f | ' % (e, lev, len(R), hot.sum(), k.max(), nh.max() if len(nh) else np.nan,
              np.median(nh) if len(nh) else np.nan) + ' | '.join('%d' % (nh > f * L).sum() for f, _ in TOL))
