"""PHI-F: stage2r's CPU with PHIC_S2REAL 0 and 1, alternated (0, 1, 0, 1) on the same stage-1 data, nc cells in one
stage-2 batch (the u2 block's default tiles from the corner), the case mu, k <= 4, deep 2, irho r4.
usage: tcmp2.py NC OUT.json"""
import sys, os, json, time, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'code'))
import phic as PH
from phic import CL

nc = int(sys.argv[1]); outp = sys.argv[2]
os.environ['PHIC_IRHO'] = 'r4'
c0 = (1.0, -1.0, -0.1875); dr = (-1, 1, -1); h = (2 ** -5, 2 ** -4, 2 ** -4); cells = []
for a in range(4):
    for b in range(2):
        for c in range(2):
            lo = [c0[0] + dr[0] * 2 * h[0] * a, c0[1] + dr[1] * 2 * h[1] * b, c0[2] + dr[2] * 2 * h[2] * c]
            cells.append([sorted([lo[d], lo[d] + dr[d] * 2 * h[d]]) for d in range(3)])
cells = np.array(cells[:nc])
rec = dict(nc=nc, runs=[])
_s2r = PH.stage2r


def ab(S1, Sd, kmax_, kmin, mu_, nsup, psup, timing, Xm3, rhoP, **kw):
    outs = {}
    for real in ('0', '1', '0', '1'):
        os.environ['PHIC_S2REAL'] = real
        tm = {}
        r = _s2r(S1, Sd, kmax_, kmin, mu_, nsup, psup, tm, Xm3, rhoP, **kw)
        e = dict(real=real, cpu=tm['cpu_stage2t'], X=tm['cpu_stage2t_X'], prep=tm['cpu_stage2t_prep'], boxes=tm['cpu_stage2t_boxes'])
        rec['runs'].append(e); print(json.dumps(e), flush=True)
        outs.setdefault(real, r)
    a, b = outs['0'], outs['1']
    rec['rel'] = {k: dict(GJ=float(np.max((b[k]['GJ'] - a[k]['GJ']) / a[k]['GJ'])), GJmin=float(np.min((b[k]['GJ'] - a[k]['GJ']) / a[k]['GJ'])),
                          Gw=float(np.max((b[k]['Gw'] - a[k]['Gw']) / a[k]['Gw']))) for k in a}
    print('real 1 vs 0, relative (max, min):', json.dumps(rec['rel']), flush=True)
    timing.update(tm)
    return b


PH.stage2r = ab
bg = CL.Background(2)
out, tm = PH.gphi_cells(bg, cells, PH.LAY['S2']['h'][1], PH.HV[0], 3e-6, 4, 0, K=3, method='tm', nb=4, deep=2)
rec['timing'] = tm
json.dump(rec, open(outp, 'w'), indent=1, default=str)
