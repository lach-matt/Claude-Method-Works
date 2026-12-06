"""R-SLAB-G diagnostic: S_norm (weight 1) at one K for line depths 0, 1, 2, the Sigma_1 and Sigma_2 parts apart, and for
the slab of largest Sigma_1 contribution the per-line sums at each depth.  usage: snorm_depth.py DUMP2.npz K"""
import sys, math
G = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rslabg/code'
sys.path.insert(0, G)
import numpy as np
from fractions import Fraction as Fr
import validate as V, validate_r2 as VR, integrals as IG
from slabg import Domain, Slabs, HALF
D = V.load(sys.argv[1]); st = VR.setup_r(D); K = int(sys.argv[2])
us_f = float(D['g_ust']); us_fr = Fr(-2) if abs(us_f + 2) < 1e-12 else Fr(-11, 10)
A = IG.Assembly(st['P'], Domain(us_fr), st['uu'], st['vv'], mode='tau')
S1 = Slabs.by_density(-10, us_fr, K, V.logdens(st['ro'], -10.0, us_f))
S2 = Slabs.by_density(HALF, Fr(7, 2), K, V.logdens(st['ri'], 0.5, 3.5))
f1 = lambda g, o: g('so_N'); f2 = lambda g, o: g('si_N')
res = {}
for d in (0, 1, 2):
    q1, L1 = IG.face_sq_up(A, S1, 1, f1, False, depth=d); q2, L2 = IG.face_sq_up(A, S2, 2, f2, False, depth=d)
    s = IG.S_norm(A, S1, S2, f1, f2, weight=False, depth=d)
    res[d] = (q1, q2, L1, L2)
    print('depth %d: o %.6g i %.6g S %.6g | lines %d / %d, base cells %d / %d' % (d, float(s['o']), float(s['i']), float(s['S']), L1.nl, L2.nl, len(L1.base), len(L2.base)), flush=True)
q0 = res[0][0]; k = int(np.argmax(np.asarray(S1.w, float) * np.sqrt(q0)))
print('slab', k, 'of', S1.K, '[%.5f, %.5f]' % (float(S1.e[k]), float(S1.e[k + 1])), 'face sq bound by depth:', [float(res[d][0][k]) for d in (0, 1, 2)])
for d in (0, 1, 2):
    q1, q2, L1, L2 = res[d]
    ids = L1.inc[k]; C = A.C
    hi = A.cellvals(f1, L1.base); hmap = dict(zip(L1.base, hi))
    m = {}
    for i in ids:
        j = L1.line[i]; m[j] = max(m.get(j, 0.0), float(hmap[i]))
    rows = sorted(m)
    print(' depth %d: %d lines meet the slab; top: %s' % (d, len(rows), ['%.3f:%.3g*%.3g' % (float(L1.lo[j]), float(L1.hk(j, k)), m[j]) for j in rows[-4:]]))
    print('   cells meeting the slab: %d; u-range %.4f..%.4f' % (len(ids), min(C.u0[i] for i in ids), max(C.u1[i] for i in ids)))
