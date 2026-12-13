"""W-DEC pilot: PORT-B's order-2 letter-free parts (frak z', r_sharp, z1u, z2u: supbb.py's ORDER 2 evaluation, order2.py
and lf3.item4 at the equaliser, h 2e-4) evaluated on PORT-B's own cover cells, against the lookup table
sup_s1_S_o2.npz that PORT-B reads them from (its cells: t 0.0625, sigma 0.125, x 0.125 wide).  Each per-cell value is a
proved enclosure on that cell (the same code as the table's), so replacing the table read by it is admissible.
usage: wdo2.py NCELLS [region]   region 'top': cover cells with tau1 within 0.15 of u* (the faces of the proved max)"""
import os, sys, time, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
import wpfrun as WR
import wdproved as WP
import cells3 as C3, order2 as O2, lf3, face as FC


def o2_terms(bg, bx, H='2e-4'):
    out = {k: (np.zeros(len(bx)), np.zeros(len(bx))) for k in ('zp', 'rsharp', 'z1u', 'z2u')}
    for b0 in range(0, len(bx), 128):
        b_ = bx[b0:b0 + 128]
        F, ucx = C3.cell_jets_tmk_shared(bg, b_, 2)
        r = O2.cell_bounds2(bg, b_, F=(F, ucx))
        I3 = lf3.item3(F, ucx[2], ucx[0]); r.update(lf3.item4(I3, r, H, 'opt'))
        for k in out:
            out[k][0][b0:b0 + 128] = np.broadcast_to(r[k][0], (len(b_),)); out[k][1][b0:b0 + 128] = np.broadcast_to(r[k][1], (len(b_),))
    return out


def main():
    n = int(sys.argv[1]); region = sys.argv[2] if len(sys.argv) > 2 else 'top'
    os.chdir(WR.PB); WR.TK.set_order(3)
    bg = WR.CL.Background(1); dom = WR.FC.Domain('A')
    with open(os.path.join(WR.OUT, 'build_s1_A_base.pkl'), 'rb') as f:
        import pickle
        D = pickle.load(f)
    cov = D['cover']
    tr = FC.tau_ranges(cov)
    m = tr[1] >= dom.US_HI - 0.15 if region == 'top' else np.ones(len(cov), bool)
    idx = np.nonzero(m)[0]
    rng = np.random.default_rng(5)
    pick = np.sort(rng.choice(idx, min(n, len(idx)), replace=False))
    T = WR.EP2.Table(os.path.join(WR.PB, 'sup_s1_S_o2.npz'))
    tab = T.upper(cov[pick], ['zp', 'rsharp', 'z1u', 'z2u'])
    c0 = time.process_time()
    o = o2_terms(bg, cov[pick])
    cpu = time.process_time() - c0
    res = dict(region=region, cells_in_region=int(len(idx)), cover=int(len(cov)), n=int(len(pick)), cpu_s=cpu,
               cpu_per_cell=cpu / len(pick), VmHWM_MB=WR.vmhwm_mb())
    for k in ('zp', 'rsharp', 'z1u', 'z2u'):
        r = np.log10(o[k][0] / tab[k])
        res[k] = dict(l10_cell_over_table=[float(np.min(r)), float(np.median(r)), float(np.max(r))],
                      cell_up_med=float(np.median(o[k][0])), table_med=float(np.median(tab[k])))
    print(json.dumps(res, indent=1))
    json.dump(res, open(os.path.join(WR.OUT, 'wdo2_pilot_%s_%d.json' % (region, n)), 'w'), indent=1)


if __name__ == '__main__':
    main()
