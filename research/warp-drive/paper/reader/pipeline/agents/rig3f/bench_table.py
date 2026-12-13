"""RIG-FAST: tables of the bnbbench runs (old = rig3c, new = rig3f), CPU ms per cell per level, and the agreement of results."""
import json, os, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
rows = []
for sd, dom in ((1, 'A'), (2, 'A'), (1, 'S'), (2, 'S')):
    f = lambda c: os.path.join(HERE, 'bench', '%s_bnbfull_s%d_%s_K3_dk.json' % (c, sd, dom))
    if not (os.path.exists(f('rig3f')) and os.path.exists(f('rig3c'))): continue
    n, o = json.load(open(f('rig3f'))), json.load(open(f('rig3c')))
    assert [p['n'] for p in n['perlevel']] == [p['n'] for p in o['perlevel']]
    print('(%d, D_%s) dk, n0 %s: old [%.12f, %.12f] new [%.12f, %.12f]; cells %d; CPU old %.1fs new %.1fs (x%.2f)'
          % (sd, dom, n['n0'], o['lower'], o['upper'], n['lower'], n['upper'], n['computed'], o['cpu_total_s'], n['cpu_total_s'], o['cpu_total_s'] / n['cpu_total_s']))
    bo, bn = np.array(o['final_boxes']), np.array(n['final_boxes'])
    same = bo.shape == bn.shape and np.array_equal(bo, bn)
    uo, un, lo_, ln = (np.array(x) for x in (o['final_up'], n['final_up'], o['final_lo'], n['final_lo']))
    if same:
        inter = np.maximum(lo_, ln) <= np.minimum(uo, un)
        wr = (un - ln) / (uo - lo_)
        print('   same final cells: %s; every cell intersects: %s; width new/old in [%.10f, %.10f]; max |up rel diff| %.1e'
              % (same, inter.all(), wr.min(), wr.max(), np.max(np.abs(un / uo - 1))))
    else:
        print('   final cell lists differ')
    for po, pn in zip(o['perlevel'], n['perlevel']):
        k = po['n']
        print('   level %d: %5d cells  old %6.2f ms/cell (jets %6.2f, formula %5.2f)  new %6.2f (jets %5.2f, formula %5.2f)  x%.2f'
              % (po['level'], k, 1e3 * po['cpu_s'] / k, 1e3 * po['jets_s'] / k, 1e3 * po['formula_s'] / k,
                 1e3 * pn['cpu_s'] / k, 1e3 * pn['jets_s'] / k, 1e3 * pn['formula_s'] / k, po['cpu_s'] / pn['cpu_s']))
    ro = sum(p['cpu_s'] for p in o['perlevel'][1:]); rn = sum(p['cpu_s'] for p in n['perlevel'][1:]); kr = sum(p['n'] for p in o['perlevel'][1:])
    print('   refinement total: %d cells, old %.2f ms/cell, new %.2f ms/cell (x%.2f)' % (kr, 1e3 * ro / kr, 1e3 * rn / kr, ro / rn))
