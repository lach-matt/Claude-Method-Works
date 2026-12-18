"""WP-L4: containment of the independent FLOAT letters at many points of the four test cells (WP-D's pilot chunk
L00/c00234, seed 1).  lie5c (RIG-S1's code, no code shared with the engine) gives every order-six complex word at the
points; the real-word sums (letters6.real_level, the same triangle bound the cells use) give lie5c's FLOAT levels
lev_<kind>_3 and LR4 at each point; each must be <= the cell's stored upper end (PROVED about the table) for every point
inside the cell.  Grid: t in {-0.1249, -0.0625, -0.0001}, s in {-0.3749, -0.3125, -0.2501}, x three per cell (1e-4 inside
each end and the centre): 27 points per cell, 108 in all.  Negative control: the order-two levels (L2, LR2 of the cell,
measured from the same chunk) in place of the order-six ones must fail at some point.
usage: val6dense.py OUT.json CELLS_AND_UPPER.npz"""
import sys, os, json, time, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import val6 as V

TG = [-0.1249, -0.0625, -0.0001]
SG = [-0.3749, -0.3125, -0.2501]
XG = [-0.9999, -0.9375, -0.8751, -0.8749, -0.8125, -0.7501, -0.7499, -0.6875, -0.6251, -0.6249, -0.5625, -0.5001]
N = 6


def main():
    out, upf = sys.argv[1], sys.argv[2]
    sys.path.insert(0, V.ENG)
    import tmk as TK
    TK.set_order(3)
    import che as CH, letters6 as L6
    swap = False                                   # x <= 0: chart side A
    rp = {'R': V.reps('R', 4, swap, CH, L6)}
    for k in L6.KINDS:
        rp[k] = V.reps(k, 3, swap, CH, L6)
    wanted = {k: set(v.values()) for k, v in rp.items()}
    c0 = time.process_time()
    raw = V.lie_reference(1, TG, SG, XG, N, wanted)
    P = len(TG) * len(SG) * len(XG)
    ref = {}
    for k, mp in rp.items():
        for lab, rw in mp.items():
            a = np.asarray(raw[(k,) + rw], float).reshape(-1)
            assert a.shape == (P,), a.shape
            ref[(k,) + lab] = a
    lev = {k: L6.real_level(k, 3, CH.ZR, ref, swap, P) for k in L6.KINDS}
    lev['R4'] = L6.real_level('R', 4, ['T'], ref, swap, P)
    pts = np.array(list(itertools.product(TG, SG, XG)))
    U = np.load(upf); bx = U['box']
    rec = dict(grid=dict(tg=TG, sg=SG, xg=XG), points=P, upper=upf, cells=[])
    allok = True; negfail = True
    for ci, b in enumerate(bx):
        ins = np.all((pts >= b[:, 0]) & (pts <= b[:, 1]), axis=1)
        r = dict(cell=ci, box=b.tolist(), npts=int(ins.sum()))
        for name, cu, key in [('LR4', U['LR4'][ci], 'R4')] + [('lev_%s_3' % k, U['lev_%s_3' % k][ci], k) for k in L6.KINDS]:
            pm = float(lev[key][ins].max())
            r[name] = dict(cell_upper=float(cu), lie5c_max=pm, lie5c_min=float(lev[key][ins].min()), contains=bool(cu >= pm),
                           ratio=float(cu / pm))
            allok &= bool(cu >= pm)
        l4f = max(float(lev[k][ins].max()) for k in L6.KINDS)
        r['neg_L2'] = dict(L2=float(U['L2'][ci]), lie5c_L4x_max=l4f, fails=bool(U['L2'][ci] < l4f))
        r['neg_LR2'] = dict(LR2=float(U['LR2'][ci]), lie5c_LR4_max=float(lev['R4'][ins].max()),
                            fails=bool(U['LR2'][ci] < lev['R4'][ins].max()))
        negfail &= r['neg_L2']['fails'] and r['neg_LR2']['fails']
        rec['cells'].append(r)
    rec['all_contained'] = allok; rec['negative_control_fails_everywhere'] = negfail
    rec['cpu'] = time.process_time() - c0; rec['vmhwm_mb'] = V.vm('VmHWM:')
    json.dump(rec, open(out, 'w'), indent=1)
    for r in rec['cells']:
        print('cell %d (%d points): ' % (r['cell'], r['npts']) + '  '.join(
            '%s %.1f/%.1f=%.2f%s' % (n, r[n]['cell_upper'], r[n]['lie5c_max'], r[n]['ratio'], '' if r[n]['contains'] else ' OUT')
            for n in ['LR4', 'lev_P_3', 'lev_G1_3', 'lev_G2_3', 'lev_G3_3']))
        print('   neg: L2 %.1f vs %.1f fails %s; LR2 %.1f vs %.1f fails %s' % (
            r['neg_L2']['L2'], r['neg_L2']['lie5c_L4x_max'], r['neg_L2']['fails'], r['neg_LR2']['LR2'],
            r['neg_LR2']['lie5c_LR4_max'], r['neg_LR2']['fails']))
    print('all contained: %s; negative control fails at every cell: %s; cpu %.1f vmhwm %d' % (
        allok, negfail, rec['cpu'], rec['vmhwm_mb']))


if __name__ == '__main__':
    main()
