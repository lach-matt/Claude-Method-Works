"""step-4 validation: phic enclosures (method tm) on chosen cells against gres5's floats at the cells' 27 nodes.
usage: vcell.py seed plan.json out.json
plan: list of items {lay, i, j, U, v, x: [x0, x1], hw: [hw_t, hw_s] (global-chart half-widths), edge: 'top'|None,
                     k4: bool, nb: [4, 8]}
Every item: gres5 at 3 x 3 x 3 nodes (both mu), phic at mu = 1 for k <= 3 (each nb), and if k4 at the case mu for k <= 4 (nb 4).
Results are written after each item (the container restarts without warning)."""
import sys, os, json, time, math, resource, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import phic as PH
from phic import CL
import val as VL

CASEMU = {('A', 1): 1e-5, ('A', 2): 3e-5, ('S1', 1): 1e-6, ('S2', 2): 3e-6}
g24 = 2.0 ** -24


def make_cell(it):
    a = CL.CHART.a
    xi = math.asinh((it['U'] + 1.0) / a)
    t = PH.xi_to_t(xi); s = PH.v_to_s(it['v'])
    ht, hs = it['hw']
    # centred on (U, v), then moved inside the element's use box U_ij (so a node at an edge sits on the cell's edge)
    ua, ub = PH.LAY[it['lay']]['use'][it['i']]; va, vb = PH.VUSE[it['j']]
    ta = math.ceil(PH.xi_to_t(ua) / g24) * g24; tb = math.floor(PH.xi_to_t(ub) / g24) * g24
    sa = math.ceil(PH.v_to_s(va) / g24) * g24; sb = math.floor(PH.v_to_s(vb) / g24) * g24
    t0 = round((t - ht) / g24) * g24; s0 = round((s - hs) / g24) * g24
    t0 = min(max(t0, ta), tb - 2 * ht); s0 = min(max(s0, sa), sb - 2 * hs)
    return [[t0, t0 + 2 * ht], [s0, s0 + 2 * hs], list(it['x'])]


def cell_uv(c):
    a = CL.CHART.a
    u = [math.sinh((t + 1.0) * CL.CHART.h + CL.CHART.xa) * a - 1.0 for t in c[0]]
    v = [(s * (CL.CHART.vb - CL.CHART.va) + (CL.CHART.va + CL.CHART.vb)) / 2.0 for s in c[1]]
    return u, v


def main():
    seed = int(sys.argv[1]); plan = json.load(open(sys.argv[2])); outp = sys.argv[3]
    bg = CL.Background(seed)
    res = json.load(open(outp)) if os.path.exists(outp) else []
    done = {r['tag'] for r in res}
    for n, it in enumerate(plan):
        tag = 'v%d_%s%d%d_%d' % (seed, it['lay'], it['i'], it['j'], n)
        if tag in done:
            continue
        c = make_cell(it)
        u, v = cell_uv(c)
        mu_c = CASEMU[(it['lay'], seed)]
        rec = dict(tag=tag, item=it, cell=c, u=u, v=v, mu_case=mu_c)
        print('==', tag, 'cell', c, 'u', u, 'v', v, flush=True)
        # gres5 floats at the 27 nodes
        t0 = time.time()
        recs = VL.run_gres(seed, [c], it['lay'], tag)[0]
        rec['t_gres'] = time.time() - t0
        fl = {}
        for mu in (1.0, mu_c):
            for key in ('v4_Gmax', 'v5_Gmax', 'v4_Gw', 'v5_Gw'):
                m = VL.node_max(recs, (it['i'], it['j']), mu, key)
                fl['%g|%s' % (mu, key)] = None if m is None else [float(x) for x in m]
        rec['float'] = fl
        rec['nnodes'] = int(sum(int(np.asarray(r['mask'], bool).sum()) for r in recs if tuple(r['el']) == (it['i'], it['j'])
                                and abs(r['mu'] - 1.0) < 1e-12))
        print('  gres %.0f s, nodes in element %d' % (rec['t_gres'], rec['nnodes']), flush=True)
        cells = np.array([c], float)
        rec['phic'] = {}
        for nb in it.get('nb', [4]):
            t0 = time.time()
            out, tm = PH.gphi_cells(bg, cells, PH.LAY[it['lay']]['h'][it['i']], PH.HV[it['j']], 1.0, 3, 0, K=3, method='tm', nb=nb)
            el = time.time() - t0
            side = 'sideA' if c[2][1] <= 0 else 'sideB'
            rec['phic']['1|nb%d' % nb] = dict(Gmax=[float(out[k]['Gmax'][0]) for k in range(4)], Gw=[float(out[k]['Gw'][0]) for k in range(4)],
                                              Garg=[int(out[k]['Garg'][0]) for k in range(4)], time=el,
                                              timing={k_: v_ for k_, v_ in tm[side].items()})
            print('  phic mu 1 nb %d: %.0f s' % (nb, el), rec['phic']['1|nb%d' % nb]['Gmax'], rec['phic']['1|nb%d' % nb]['Gw'], flush=True)
        if it.get('k4'):
            t0 = time.time()
            out, tm = PH.gphi_cells(bg, cells, PH.LAY[it['lay']]['h'][it['i']], PH.HV[it['j']], mu_c, 4, 0, K=3, method='tm', nb=4)
            el = time.time() - t0
            side = 'sideA' if c[2][1] <= 0 else 'sideB'
            rec['phic']['%g|nb4' % mu_c] = dict(Gmax=[float(out[k]['Gmax'][0]) for k in range(5)], Gw=[float(out[k]['Gw'][0]) for k in range(5)],
                                                Garg=[int(out[k]['Garg'][0]) for k in range(5)], time=el,
                                                timing={k_: v_ for k_, v_ in tm[side].items()})
            print('  phic mu %g nb 4: %.0f s' % (mu_c, el), rec['phic']['%g|nb4' % mu_c]['Gmax'], rec['phic']['%g|nb4' % mu_c]['Gw'], flush=True)
        rec['maxrss_MB'] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024
        _ru = resource.getrusage(resource.RUSAGE_SELF); rec['cpu_s_cum'] = _ru.ru_utime + _ru.ru_stime
        res.append(rec)
        json.dump(res, open(outp + '.tmp', 'w'), indent=1); os.replace(outp + '.tmp', outp)


if __name__ == '__main__':
    main()
