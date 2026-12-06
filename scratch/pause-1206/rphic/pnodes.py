"""R-PHI-C: the text's number vs gres's D2 (p over the lattice's 9 x-nodes) at P-RES2's lattice node of the S1(2,1)
maximum, seed 1, (u, v) = (-1.1, 2.2605), at all 9 x-nodes of sub2x.  pmode 'nodes' = p as gres takes it over the
9 x-nodes (reproduces gres v5 at those nodes); 'text' = sup over 41 x-samples of (-1, 1).
usage: pnodes.py out.json"""
import sys, os, json, math, time, numpy as np
CODE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'code')
sys.path.insert(0, CODE)
import phic as PH
from phic import CL
import diag as DG
outp = sys.argv[1]
G = np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sub2x.npz'))
xg = [float(x) for x in G['xg']]
u, v = -1.1, 2.2605
t = PH.xi_to_t(math.asinh((u + 1.0) / CL.CHART.a)); s = PH.v_to_s(v)
bg = CL.Background(1)
lay, i, j = 'S1', 2, 1
res = json.load(open(outp)) if os.path.exists(outp) else {}
res['node'] = (u, v, t, s); res['xg'] = xg
for mu, kmax in ((1.0, 3), (1e-6, 3)):          # k4 at 5 cells would exceed 2.5 GB
    for pmode in ('nodes', 'text'):
        key = '%s|%g' % (pmode, mu)
        if key in res:
            continue
        T0 = time.time(); rec = {}
        for side, xs in (('A', [x for x in xg if x <= 1e-12]), ('B', [x for x in xg if x > 1e-12])):
            D = DG.point_data(bg, [(t, s, x) for x in xs], PH.LAY[lay]['h'][i], PH.HV[j], mu, kmax, pmode=pmode, xnodes=xg, side=side)
            for ic, x in enumerate(xs):
                per = {'0': float(D['G0'][ic])}
                for k in range(1, kmax + 1):
                    b, bw, im = DG.phase_eval(D, k, ic, 4, domain=True)
                    per[str(k)] = (float(b.max()), float(bw), float(D['res'][k]['Gmax'][ic]))
                rec['%.6f' % x] = per
        res[key] = dict(per=rec, time=time.time() - T0,
                        Gmax=[max(rec[x][str(k)][0] if k else rec[x]['0'] for x in rec) for k in range(0, kmax + 1)])
        print(key, 'Gmax', ['%.5g' % g for g in res[key]['Gmax']], '%.0f s' % (time.time() - T0), flush=True)
        json.dump(res, open(outp + '.tmp', 'w'), indent=1); os.replace(outp + '.tmp', outp)
