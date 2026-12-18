"""PHI-F: stage 1 with the Ball words per q (PHIC_STACKQ=0) against the eight q stacked (=1), and against the TMK words
(deep off).  usage: tstack.py KMAX NC out.json"""
import sys, os, json, time, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'code'))
import phic as PH
from phic import CL, C3, TK

kmax = int(sys.argv[1]); nc = int(sys.argv[2]); outp = sys.argv[3]
bg = CL.Background(2)
cells = np.array([[[0.0 + 2 ** -4 * a, 2 ** -4 * (a + 1)], [-1.0, -0.875], [-0.25, -0.125]] for a in range(nc)])
TK.set_order(3)
F, (Ut, Vt, Xt) = C3.cell_jets_tmk_shared(bg, cells, kmax)
Sd = PH.Side(F, Ut, Xt, kmax, 'A')
res = {}
S = {}
for lab, deep, st in (('ball_perq', 2, '0'), ('ball_stack', 2, '1'), ('tmk', None, '1')):
    os.environ['PHIC_STACKQ'] = st
    tm = {}
    S[lab] = PH.stage1(Sd, kmax, tm, lin=True, deep=deep)
    res[lab] = tm
    print(lab, json.dumps(tm), flush=True)
a, b, t = S['ball_perq'], S['ball_stack'], S['tmk']
for k in range(kmax + 1):
    dm = np.abs(a['Lmid'][k] - b['Lmid'][k]).max()
    rr = b['Lrad'][k] - a['Lrad'][k]
    rel = np.max(np.abs(rr) / np.maximum(np.abs(a['Lmid'][k]) + a['Lrad'][k], 1e-300))
    # the bound |mid| + rad (low columns) and its ratio to the TMK words' |mid| + sum|lin| + rad
    bb = np.abs(b['Lmid'][k]) + b['Lrad'][k]
    tt = np.abs(t['Lmid'][k]) + np.abs(t['Llin'][k]).sum(axis=0) + t['Lrad'][k]
    big = tt > 1e-12 * tt.max()
    q = bb[big] / tt[big]
    res['k%d' % k] = dict(max_dmid=float(dm), max_rel_drad=float(rel), min_rad_diff=float(rr.min()),
                          ratio_ball_tmk=dict(median=float(np.median(q)), p90=float(np.quantile(q, .9)), max=float(q.max()),
                                              min=float(q.min())),
                          max_bound_ball=float(bb.max()), max_bound_tmk=float(tt.max()))
    print('k', k, json.dumps(res['k%d' % k]), flush=True)
json.dump(res, open(outp, 'w'), indent=1)
