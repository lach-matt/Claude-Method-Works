"""W-DEC: PORT-B's order-2 letter-free parts per cover cell (supbb.py's ORDER 2 evaluation f: cells3 order-2 jets, order2.
cell_bounds2, lf3.item4 at the equaliser with h = 2e-4; an AssertionError in a batch is split down to single cells, and a
failing single cell gets +inf, exactly as supbb.evaluate).  Each value is a proved upper bound at every point of the cell
(the theorem behind the lookup table sup_s1_S_o2.npz, applied to the cover cell itself).  Resumable; saves as it goes.
usage: wdo2cov.py DTAU [MAXCELLS]   cells with tau1_hi >= u* - DTAU, nearest u* first"""
import os, sys, time, json, pickle
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np
import wpfrun as WR
import cells3 as C3, order2 as O2, lf3, face as FC
NM = ('zp', 'rsharp', 'z1u', 'z2u')
H = '2e-4'


def f(bg, b_):
    F, ucx = C3.cell_jets_tmk_shared(bg, b_, 2)
    r = O2.cell_bounds2(bg, b_, F=(F, ucx))
    I3 = lf3.item3(F, ucx[2], ucx[0]); r.update(lf3.item4(I3, r, H, 'opt'))
    return {k: np.broadcast_to(np.asarray(r[k][0], float), (len(b_),)).copy() for k in NM}


def evaluate(bg, bx):
    try:
        return f(bg, bx)
    except AssertionError:
        if len(bx) == 1:
            return {k: np.array([np.inf]) for k in NM}
        h = len(bx) // 2
        A, B = evaluate(bg, bx[:h]), evaluate(bg, bx[h:])
        return {k: np.concatenate([A[k], B[k]]) for k in NM}


def main():
    dt = float(sys.argv[1]); maxc = int(sys.argv[2]) if len(sys.argv) > 2 else 10 ** 9
    os.chdir(WR.PB); WR.TK.set_order(3)
    SEED = int(os.environ.get('WD_SEED', '1'))
    bg = WR.CL.Background(SEED); dom = FC.Domain('A')
    with open(os.path.join(WR.OUT, 'build_s%d_A_base.pkl' % SEED), 'rb') as fh:
        cov = pickle.load(fh)['cover']
    tr = FC.tau_ranges(cov)
    idx = np.nonzero(tr[1] >= dom.US_HI - dt)[0]
    idx = idx[np.argsort(-tr[1][idx], kind='stable')][:maxc]
    fn = os.path.join(WR.OUT, 'o2cov_s%d_A_base.npz' % SEED)
    done = {}
    if os.path.exists(fn):
        z = np.load(fn)
        assert np.array_equal(z['cover_boxes'][z['idx']], cov[z['idx']])
        for j, i in enumerate(z['idx']):
            done[int(i)] = {k: float(z[k][j]) for k in NM}
    todo = np.array([i for i in idx if int(i) not in done], int)
    print('region tau1_hi >= %g: %d cells; done %d; todo %d' % (dom.US_HI - dt, len(idx), len(done), len(todo)), flush=True)
    c0 = time.process_time(); T0 = time.time()
    def save():
        ii = np.array(sorted(done), int)
        np.savez(fn + '.tmp.npz', idx=ii, cover_boxes=cov, h=H, **{k: np.array([done[int(i)][k] for i in ii]) for k in NM})
        os.replace(fn + '.tmp.npz', fn)
    for b0 in range(0, len(todo), 64):
        ii = todo[b0:b0 + 64]
        r = evaluate(bg, cov[ii])
        for j, i in enumerate(ii):
            done[int(i)] = {k: float(r[k][j]) for k in NM}
        if (b0 // 64) % 8 == 7 or b0 + 64 >= len(todo):
            save()
            print('%d/%d cells, cpu %.0f s, wall %.0f s, VmHWM %.0f MB' % (b0 + len(ii), len(todo), time.process_time() - c0,
                                                                         time.time() - T0, WR.vmhwm_mb()), flush=True)
    save()
    print(json.dumps(dict(cells=len(done), cpu_s=time.process_time() - c0, inf=int(sum(np.isinf(v['zp']) for v in done.values())))))


if __name__ == '__main__':
    main()
