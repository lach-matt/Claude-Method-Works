"""phase cover vs the point diagnostic (same p: gres's x-node sup) at the thin cells of diag.py.
usage: t3.py nb full(0/1) kmax"""
import sys, os, json, time, math, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import phic as PH, diag as DG
from phic import CL
nb = int(sys.argv[1]); full = bool(int(sys.argv[2])); kmax = int(sys.argv[3]); pmode = sys.argv[4] if len(sys.argv) > 4 else 'nodes'
djs = sys.argv[5] if len(sys.argv) > 5 else 'out/diag_n16.json'
t, s = -0.18798625, 0.17333335; xs = [-0.25, -0.1875, -0.125]; eps = 2.0 ** -24
bg = CL.Background(1)
pt = DG.p_tables_nodes(bg, t, s, xs, kmax, eps)
cells = np.array([[[t - eps, t + eps], [s - eps, s + eps], [x - eps, x + eps]] for x in xs])
T0 = time.time()
out, tm = PH.gphi_cells(bg, cells, PH.LAY['A']['h'][1], PH.HV[1], 1.0, kmax, 0, K=3, ptab=({k: v[:, None] for k, v in pt.items()} if pmode == 'nodes' else None),
                        method='cover', nb=nb, full=full)
print('time %.1f' % (time.time() - T0), tm)
np.savez('out/t3_nb%d_f%d_%s.npz' % (nb, full, pmode), **{'GJ%d' % k: out[k]['GJ'] for k in out}, **{'Gw%d' % k: out[k]['Gw'] for k in out})
D = json.load(open(djs))
for k in range(0, kmax + 1):
    if k == 0:
        print(0, 'cover', out[0]['Gmax'], 'diag', D['G0'])
        continue
    for ic in range(3):
        dd = D[str(k)][ic]
        print(k, 'x=%g' % xs[ic], 'cover Gmax %.6g (arg %d) Gw %.6g | diag %.6g (arg %d) %.6g | ratio %.4f %.4f | tri %.4g %.4g' % (
            out[k]['Gmax'][ic], out[k]['Garg'][ic], out[k]['Gw'][ic], dd['diag_Gmax'], dd['diag_arg'], dd['diag_Gw'],
            out[k]['Gmax'][ic] / dd['diag_Gmax'], out[k]['Gw'][ic] / dd['diag_Gw'], dd['phic_Gmax'], dd['phic_Gw']))
