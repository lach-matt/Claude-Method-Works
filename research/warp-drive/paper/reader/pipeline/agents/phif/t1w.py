"""PHI-F tasks 1-2: the rho^-1 forms and the cell widths at one site (a block of global-chart cells at a corner c0).
usage: t1w.py SITE MU KMAX MODES OUT.json [CFGS] [DEEP] [S2BATCH]
  SITE: u1 (seed 1 S1(2,1) u*), u2 (seed 2 S2(1,0) u*), b2 (seed 2 S2(0,1), chart B), or e:<seed>:<lay>:<i>:<j>:<xb>
        (an ordinary site: the block in the middle of element (i, j) of layout lay, x-block index xb in 0..3)
  MU: a number or 'case' (the element's case mu: A 1e-5 / 3e-5 for seeds 1 / 2, S1 1e-6, S2 3e-6)
  MODES: comma list of PHIC_IRHO settings (r4 = the adopted copy, rinv4, min)
  CFGS: comma list of cell configurations (default all): thin, vc (the validation cell), d0 (the 8 default cells
        (2^-5, 2^-4, 2^-4) tiling the block), t4, s3, x3, sx3, t4sx3 (the wide cells at the corner); a config may be
        prefixed by a mode as mode/config to restrict it to that mode; d0N is the one default tile N = 4a + 2b + c.
The block is c0 + dr * [0, 2 H] per axis, H = (2^-4, 2^-3, 2^-3); every cell lies in it and has c0 as a corner, or (d0)
tiles it.  All cells of one mode go in one batch; if the batch fails (an enclosure assertion), each cell alone."""
import sys, os, json, time, math, resource, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'code'))
import phic as PH
from phic import CL

site, mus, kmax, modes, outp = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4].split(','), sys.argv[5]
cfgs = sys.argv[6].split(',') if len(sys.argv) > 6 and sys.argv[6] != 'all' else ['thin', 'vc', 'd0', 't4', 's3', 'x3', 'sx3', 't4sx3']
deep = sys.argv[7] if len(sys.argv) > 7 else 'auto'
deep = None if deep == 'off' else (deep if deep == 'auto' else int(deep))
s2b = int(sys.argv[8]) if len(sys.argv) > 8 and sys.argv[8] != 'none' else None
g24 = 2.0 ** -24
SITES = {'u1': (1, 'S1', 2, 1, (1.0, 0.14241665601730347, -0.1875), (-1, 1, -1),
                [[0.9375, 1.0], [0.14241665601730347, 0.20491665601730347], [-0.25, -0.1875]]),
         'u2': (2, 'S2', 1, 0, (1.0, -1.0, -0.1875), (-1, 1, -1), [[0.9375, 1.0], [-1.0, -0.9375], [-0.25, -0.1875]]),
         'b2': (2, 'S2', 0, 1, (-0.4913167357444763, 0.4375, 0.5), (1, 1, 1),
                [[-0.4913167357444763, -0.4288167357444763], [0.4375, 0.5625], [0.5, 0.625]])}
CASE = {(1, 'A'): 1e-5, (2, 'A'): 3e-5, (1, 'S1'): 1e-6, (2, 'S2'): 3e-6}
XB = [(-1.0, 1), (-0.5, 1), (0.25, 1), (1.0, -1)]          # x-block corner and direction: [-1,-.75], [-.5,-.25], [.25,.5], [.75,1]
if site.startswith('e:'):
    _, sd, lay, i, j, xb = site.split(':'); seed, i, j, xb = int(sd), int(i), int(j), int(xb)
    cl = PH.element_cells(lay, i, j, 1, 1, 1)[0]
    tm_, sm_ = 0.5 * (cl[0][0] + cl[0][1]), 0.5 * (cl[1][0] + cl[1][1])
    # the block's corner on the 2^-24 grid near the element's centre, the block inside the element where it fits
    c0 = (round((tm_ - 2 ** -4) / g24) * g24, round((sm_ - 2 ** -3) / g24) * g24, XB[xb][0])
    dr = (1, 1, XB[xb][1]); vc = None
else:
    seed, lay, i, j, c0, dr, vc = SITES[site]
mu = CASE[(seed, lay)] if mus == 'case' else float(mus)
H = {'thin': (g24, g24, g24), 'd0': (2 ** -5, 2 ** -4, 2 ** -4), 't4': (2 ** -4, 2 ** -4, 2 ** -4), 's3': (2 ** -5, 2 ** -3, 2 ** -4),
     'x3': (2 ** -5, 2 ** -4, 2 ** -3), 'sx3': (2 ** -5, 2 ** -3, 2 ** -3), 't4sx3': (2 ** -4, 2 ** -3, 2 ** -3)}


def corner_cell(h):
    return [sorted([c0[d], c0[d] + dr[d] * 2 * h[d]]) for d in range(3)]


def cells_of(cfg):
    if cfg == 'vc':
        return [vc] if vc is not None else []
    if cfg == 'd0':
        h = H['d0']; out = []
        for a in range(2):
            for b in range(2):
                for c in range(2):
                    lo = [c0[0] + dr[0] * 2 * h[0] * a, c0[1] + dr[1] * 2 * h[1] * b, c0[2] + dr[2] * 2 * h[2] * c]
                    out.append([sorted([lo[d], lo[d] + dr[d] * 2 * h[d]]) for d in range(3)])
        return out
    return [corner_cell(H[cfg])]


bg = CL.Background(seed)
res = dict(site=site, seed=seed, lay=lay, i=i, j=j, c0=c0, dr=dr, mu=mu, kmax=kmax, deep=str(deep), s2batch=s2b, runs={})
T00 = time.time()
for mode in modes:
    os.environ['PHIC_IRHO'] = mode
    lab, cl = [], []
    for cf in cfgs:
        if '/' in cf:
            m_, cf = cf.split('/')
            if m_ != mode:
                continue
        if len(cf) == 3 and cf.startswith('d0') and cf[2].isdigit():     # one default tile, d0N (N = 4a + 2b + c)
            lab.append(cf); cl.append(cells_of('d0')[int(cf[2])]); continue
        for n_, c in enumerate(cells_of(cf)):
            lab.append('%s%s' % (cf, '' if cf != 'd0' else n_)); cl.append(c)
    if not cl:
        continue
    cl = np.array(cl, float)

    def run(cells):
        r0 = resource.getrusage(resource.RUSAGE_SELF); c0_ = r0.ru_utime + r0.ru_stime; t0 = time.time()
        out, tm = PH.gphi_cells(bg, cells, PH.LAY[lay]['h'][i], PH.HV[j], mu, kmax, 0, K=3, method='tm', nb=4, deep=deep,
                                s2batch=s2b)
        r1 = resource.getrusage(resource.RUSAGE_SELF)
        return out, tm, r1.ru_utime + r1.ru_stime - c0_, time.time() - t0
    rows = {}
    try:
        out, tm, cpu, wall = run(cl)
        for a, lb in enumerate(lab):
            rows[lb] = dict(cell=cl[a].tolist(), Gmax=[float(out[k]['Gmax'][a]) for k in range(kmax + 1)],
                            Gw=[float(out[k]['Gw'][a]) for k in range(kmax + 1)])
        batches = [dict(labels=lab, cpu=cpu, wall=wall, timing=tm)]
    except AssertionError as e:
        print('batch failed (%s); cells one at a time' % e, flush=True)
        batches = []
        for a, lb in enumerate(lab):
            try:
                out, tm, cpu, wall = run(cl[a:a + 1])
                rows[lb] = dict(cell=cl[a].tolist(), Gmax=[float(out[k]['Gmax'][0]) for k in range(kmax + 1)],
                                Gw=[float(out[k]['Gw'][0]) for k in range(kmax + 1)])
                batches.append(dict(labels=[lb], cpu=cpu, wall=wall, timing=tm))
            except AssertionError as e2:
                rows[lb] = dict(cell=cl[a].tolist(), fail=str(e2))
                print('  %s failed: %s' % (lb, e2), flush=True)
    res['runs'][mode] = dict(rows=rows, batches=batches)
    print('%s mu %g mode %s: %d cells, %s' % (site, mu, mode, len(lab), '; '.join('%.0f CPU-s %.0f s' % (b['cpu'], b['wall']) for b in batches)), flush=True)
    for lb, r in rows.items():
        if 'Gmax' in r:
            print('  %-6s Gmax %s | Gw %s' % (lb, ' '.join('%.6g' % g for g in r['Gmax']), ' '.join('%.6g' % g for g in r['Gw'])), flush=True)
    json.dump(res, open(outp, 'w'), indent=1, default=str)
res['total_wall'] = time.time() - T00
json.dump(res, open(outp, 'w'), indent=1, default=str)
