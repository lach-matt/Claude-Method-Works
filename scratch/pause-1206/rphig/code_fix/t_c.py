"""PHI-G test (c) on tB2: phic.gphi_cells (unchanged phic.py, through prodbg's dispatcher) on thin cells of an element's
chart at one (t, sigma) point and the x-nodes {-0.25, -0.1875, -0.125}, with p as gres takes it (phic.p_tables_x), at
mu = 1, k <= 3, against gres5's FLOAT samples (variant v5, NPH = 4 phases per axis) of the same numbers at the same point
on the same g-hat (gres_prod.py: gres5 with prodfl's float jets of g-hat).  As phic's own selftest: the enclosure must
contain the floats (Gmax_k >= float, Gw_k >= float), and the ratios show how tight it is."""
import sys, os, time, json, glob, subprocess, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import prodbg as PB
from prodbg import PH, TK
HERE = PB.HERE
D = HERE + '/tB2'
case = PB.Case(D + '/case.txt', HERE + '/tB2.cfg', '1A', digests=D + '/digests.txt')
g24 = 2.0 ** -24
XS = (-0.25, -0.1875, -0.125)
L = PB.LAYOUTS['1A']
c1, d = float(L['c'][0]), float(L['d'])
points = [('P1 interior', 1, 1, float(case.el[(1, 1)]['m'] - Fr(45, 100) * case.el[(1, 1)]['h']) if False else None, 1.0)]
from fractions import Fraction as Fr
E11 = case.el[(1, 1)]
points = [('P1 element (1,1) interior', 1, 1, float(E11['m'] - Fr(45, 100) * E11['h']), 1.0),
          ('P2 element (2,1) on the xi-strip', 2, 1, c1 + 0.3 * d, 1.0)]
which = sys.argv[1:] or ['P1', 'P2']
ch = PB.CL.CHART
ok = True
out = {}
for (name, i, j, xi, v) in points:
    if name.split()[0] not in which:
        continue
    E = case.el[(i, j)]
    t_el = round((xi - float(E['m'])) / float(E['h']) / g24) * g24
    s_el = round((v - float(E['mv'])) / float(E['hv']) / g24) * g24
    xi_c = float(E['m']) + float(E['h']) * t_el; v_c = float(E['mv']) + float(E['hv']) * s_el
    tg = np.array([(xi_c - ch.xa) / ch.h - 1.0]); sg = np.array([(2 * v_c - ch.va - ch.vb) / (ch.vb - ch.va)]); xg = np.array(XS)
    wd = HERE + '/gres_' + name.split()[0]
    os.makedirs(wd, exist_ok=True)
    np.savez(wd + '/grid.npz', tg=tg, sg=sg, xg=xg)
    env = dict(os.environ, GRES_BS='2', GRES_NPH='4', GRES_K5='3', GRES_NOG='1', GRES_LAYOUTS='A', OMP_NUM_THREADS='1',
               OPENBLAS_NUM_THREADS='1', MKL_NUM_THREADS='1', PYTHONDONTWRITEBYTECODE='1')
    if not glob.glob(wd + '/out/*.npz'):
        r = subprocess.run([sys.executable, HERE + '/cpujob.py', sys.executable, HERE + '/gres_prod.py', D, HERE + '/tB2.cfg', '1A', '1',
                            wd + '/grid.npz', '1', wd + '/out'], env=env, capture_output=True, text=True, timeout=5400)
        print(r.stdout[-2000:], r.stderr[-1500:])
    recs = [rr for f in sorted(glob.glob(wd + '/out/*.npz')) for rr in np.load(f, allow_pickle=True)['res']]
    fl = [rr for rr in recs if tuple(rr['el']) == (i - 1, j - 1) and rr['mu'] == 1.0]
    assert len(fl) == 1, [(rr['el'], rr['mu']) for rr in recs]
    fl = fl[0]
    print('%s: xi %.6f v %.6f; element chart (t, sigma) = (%.8f, %.8f); gres records for elements %s' % (
        name, xi_c, v_c, t_el, s_el, sorted({tuple(rr['el']) for rr in recs})))
    bg = case.bg(i, j)
    T0 = time.process_time()
    pt = PH.p_tables_x(bg, t_el, s_el, XS, 3)
    cells = np.array([[[t_el - g24, t_el + g24], [s_el - g24, s_el + g24], [x - g24, x + g24]] for x in XS])
    res, tm = PH.gphi_cells(bg, cells, bg.h_down, bg.hv_down, 1.0, 3, 0, K=3, ptab={k_: v_[:, None] for k_, v_ in pt.items()},
                            method='tm', nb=4)
    cpu = time.process_time() - T0
    rows = []
    for k in range(4):
        gm, gw = float(res[k]['Gmax'].max()), float(res[k]['Gw'].max())
        fm, fw = float(fl['v5_Gmax'][k][0]), float(fl['v5_Gw'][k][0])
        good = gm >= fm and gw >= fw
        ok &= good
        rows.append(dict(k=k, Gmax=gm, float_Gmax=fm, Gw=gw, float_Gw=fw, contains=good))
        print('  k %d: Gmax %.6g / float %.6g = %.4f   Gw %.6g / float %.6g = %.4f   %s' % (k, gm, fm, gm / fm, gw, fw, gw / fw,
              'contains' if good else 'DOES NOT CONTAIN'))
    print('  phic (p_tables_x + gphi_cells on 3 thin cells): %.1f CPU-s' % cpu)
    out[name] = dict(rows=rows, cpu=cpu, t_el=t_el, s_el=s_el)
print('TEST (c):', 'PASS' if ok else 'FAIL')
json.dump(out, open(HERE + '/t_c_%s.json' % '_'.join(which), 'w'), indent=1)
