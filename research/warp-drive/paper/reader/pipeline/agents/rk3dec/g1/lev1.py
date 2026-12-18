# R-K3-DEC: level-1 test of R-WP-G1's model B (read only, on my sha256-checked copy S/rk3dec/copy).
# For every level-1 cell in a complete chunk: does its v range meet the blend strip [1.9625, 2.0375]?  Its stored letters
# (min(own, parent's), wpd cmd_work) against its level-0 parent's and against the level-0 neighbour-row cell at the
# parent's (t, x) (sigma row 7 of (x,1), row 1 of (x,2)), in decades.  Writes g1/lev1.json.
import sys, json, glob, hashlib
sys.dont_write_bytecode = True
import numpy as np
from fractions import Fraction as Fr
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
C = S + '/rk3dec/copy'
QN = ['L1', 'L2', 'L3', 'LR0', 'LR1', 'LR2', 'LR3']
def sha_ok(f):
    return hashlib.sha256(open(f, 'rb').read()).hexdigest() == open(f + '.sha256').read().split()[0]
VBOX = {1: (Fr(1, 2), Fr(21231, 10000)), 2: (Fr(18769, 10000), Fr(7171, 2000))}
SLO, SHI = 1.9625, 2.0375
P0 = np.load(C + '/levels/L00.npz'); assert sha_ok(C + '/levels/L00.npz')
P1 = np.load(C + '/levels/L01.npz'); assert sha_ok(C + '/levels/L01.npz')
assert np.all(P1['plev'] == 0)
# level-0 letters by id
L0 = {}
for f in sorted(glob.glob(C + '/store/L00/c?????.npz')):
    assert sha_ok(f), f
    Z = np.load(f)
    for i, idx in enumerate(Z['id']):
        L0[int(idx)] = np.array([float(Z[q][i]) for q in QN])
def vr(e, box):
    lo, hi = VBOX[e[1]]; mv, hv = (lo + hi) / 2, (hi - lo) / 2
    return float(mv + hv * Fr(box[1, 0])), float(mv + hv * Fr(box[1, 1]))
# level-0 grid: sigma rows per element
def row_of(e, b0):
    m = np.all(P0['elem'] == e, axis=1)
    sl = np.unique(P0['box'][m, 1, 0]); return int(np.searchsorted(sl, b0[1, 0])), sl
out = []
for f in sorted(glob.glob(C + '/store/L01/c?????.npz')):
    if not sha_ok(f):
        continue
    Z = np.load(f)
    for i, idx in enumerate(Z['id']):
        idx = int(idx); e = tuple(int(q) for q in P1['elem'][idx]); b = P1['box'][idx]; p = int(P1['parent'][idx])
        assert np.array_equal(Z['box'][i], b)
        v0, v1 = vr(e, b); meets = (v1 > SLO) and (v0 < SHI)
        pb = P0['box'][p]; pr, sl = row_of(e, pb)
        nr = pr - 1 if e[1] == 1 else pr + 1
        m = np.all(P0['elem'] == e, axis=1) & (P0['box'][:, 0, 0] == pb[0, 0]) & (P0['box'][:, 2, 0] == pb[2, 0]) & (P0['box'][:, 1, 0] == sl[nr])
        nb = np.nonzero(m)[0]; nid = int(nb[0]) if len(nb) == 1 else None
        own = np.array([float(Z[q][i]) for q in QN]); par = L0.get(p)
        rec = dict(id=idx, elem=e, v=[v0, v1], meets_strip=meets, parent=p, parent_row=pr, k3=float(Z['k3_1A'][i]))
        with np.errstate(divide='ignore', invalid='ignore'):
            if par is not None:
                rec['over_parent'] = dict(zip(QN, np.round(np.log10(own / par), 3).tolist()))
            if nid is not None and nid in L0:
                rec['over_neighbour'] = dict(zip(QN, np.round(np.log10(own / L0[nid]), 3).tolist())); rec['neighbour'] = nid
        out.append(rec)
json.dump(out, open(S + '/rk3dec/g1/lev1.json', 'w'), indent=0)
for flag in (False, True):
    sel = [r for r in out if r['meets_strip'] == flag and 'over_neighbour' in r]
    print('meets strip' if flag else 'no strip point', len(sel), 'cells')
    if sel:
        for q in QN:
            a = np.array([r['over_neighbour'][q] for r in sel]); b = np.array([r['over_parent'][q] for r in sel])
            print('  %-4s over neighbour %+.2f..%+.2f (med %+.2f)   over parent %+.2f..%+.2f' % (q, a.min(), a.max(), np.median(a), b.min(), b.max()))
        k = np.array([r['k3'] for r in sel]); print('  k3 %.4g..%.4g' % (k.min(), k.max()))
