"""PHI-F: stage2r (PHIC_S2ROWS=1) against stage2t (the adopted stage 2) on the same stage-1 data, inside one gphi_cells call.
usage: tcmp.py SITE MU KMAX IRHO DEEP OUT.json [NCELL]
  SITE u1 / u2 / b2 (the validation cell; with NCELL > 1, NCELL default cells (2^-5, 2^-4, 2^-4) tiling the block from c0)
Every k: max over words and cells of |GJ_r - GJ_t| / GJ_t, and the same for Gw; CPU of each stage 2."""
import sys, os, json, time, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'code'))
import phic as PH
from phic import CL

site, mus, kmax, irho, deep, outp = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4], sys.argv[5], sys.argv[6]
ncell = int(sys.argv[7]) if len(sys.argv) > 7 else 1
deep = None if deep == 'off' else (deep if deep == 'auto' else int(deep))
os.environ['PHIC_IRHO'] = irho
SITES = {'u1': (1, 'S1', 2, 1, (1.0, 0.14241665601730347, -0.1875), (-1, 1, -1),
                [[0.9375, 1.0], [0.14241665601730347, 0.20491665601730347], [-0.25, -0.1875]]),
         'u2': (2, 'S2', 1, 0, (1.0, -1.0, -0.1875), (-1, 1, -1), [[0.9375, 1.0], [-1.0, -0.9375], [-0.25, -0.1875]]),
         'b2': (2, 'S2', 0, 1, (-0.4913167357444763, 0.4375, 0.5), (1, 1, 1),
                [[-0.4913167357444763, -0.4288167357444763], [0.4375, 0.5625], [0.5, 0.625]])}
CASE = {(1, 'A'): 1e-5, (2, 'A'): 3e-5, (1, 'S1'): 1e-6, (2, 'S2'): 3e-6}
seed, lay, i, j, c0, dr, vc = SITES[site]
mu = CASE[(seed, lay)] if mus == 'case' else float(mus)
if ncell == 1:
    cells = np.array([vc])
else:
    h = (2 ** -5, 2 ** -4, 2 ** -4); cells = []
    for a in range(4):
        for b in range(2):
            for c in range(2):
                lo = [c0[0] + dr[0] * 2 * h[0] * a, c0[1] + dr[1] * 2 * h[1] * b, c0[2] + dr[2] * 2 * h[2] * c]
                cells.append([sorted([lo[d], lo[d] + dr[d] * 2 * h[d]]) for d in range(3)])
    cells = np.array(cells[:ncell])
rec = dict(site=site, mu=mu, kmax=kmax, irho=irho, deep=str(deep), ncell=len(cells), cmp=[])
_s2r = PH.stage2r


def both(S1, Sd, kmax_, kmin, mu_, nsup, psup, timing, Xm3, rhoP, **kw):
    tt, tr_ = {}, {}
    a = PH.stage2t(S1, Sd, kmax_, kmin, mu_, nsup, psup, tt, Xm3, rhoP, **kw)
    b = _s2r(S1, Sd, kmax_, kmin, mu_, nsup, psup, tr_, Xm3, rhoP, **kw)
    r = dict(side=Sd.side, cpu_t=tt['cpu_stage2t'], cpu_r=tr_['cpu_stage2t'],
             prep_t=tt['cpu_stage2t_prep'], prep_r=tr_['cpu_stage2t_prep'], box_t=tt['cpu_stage2t_boxes'],
             box_r=tr_['cpu_stage2t_boxes'], X_t=tt['cpu_stage2t_X'], X_r=tr_['cpu_stage2t_X'], k={})
    for k in a:
        gt, gr = a[k]['GJ'], b[k]['GJ']
        rel = np.abs(gr - gt) / np.maximum(gt, 1e-300)
        rw = np.abs(b[k]['Gw'] - a[k]['Gw']) / a[k]['Gw']
        r['k'][k] = dict(max_rel_GJ=float(rel.max()), max_rel_Gw=float(rw.max()), max_rel_Gmax=float(
            (np.abs(b[k]['Gmax'] - a[k]['Gmax']) / a[k]['Gmax']).max()), NB=int(a[k]['NB']), NL=int(a[k]['NL']),
            Gmax_t=a[k]['Gmax'].tolist(), Gmax_r=b[k]['Gmax'].tolist(), Gw_t=a[k]['Gw'].tolist(), Gw_r=b[k]['Gw'].tolist())
    rec['cmp'].append(r)
    print(json.dumps({kk: vv for kk, vv in r.items() if kk != 'k'}), flush=True)
    for k, v in r['k'].items():
        print('  k%d NB %d NL %d max rel |r-t|/t: GJ %.3g Gmax %.3g Gw %.3g | Gmax_t %s Gw_t %s' % (
            k, v['NB'], v['NL'], v['max_rel_GJ'], v['max_rel_Gmax'], v['max_rel_Gw'],
            ' '.join('%.6g' % x for x in v['Gmax_t'][:4]), ' '.join('%.6g' % x for x in v['Gw_t'][:4])), flush=True)
    timing.update(tr_)
    return b


PH.stage2r = both
os.environ['PHIC_S2ROWS'] = '1'
bg = CL.Background(seed)
t0 = time.time()
out, tm = PH.gphi_cells(bg, cells, PH.LAY[lay]['h'][i], PH.HV[j], mu, kmax, 0, K=3, method='tm', nb=4, deep=deep)
rec['timing'] = tm; rec['wall'] = time.time() - t0
rec['Gmax'] = [out[k]['Gmax'].tolist() for k in range(kmax + 1)]; rec['Gw'] = [out[k]['Gw'].tolist() for k in range(kmax + 1)]
json.dump(rec, open(outp, 'w'), indent=1, default=str)
print('done', time.time() - t0, flush=True)
