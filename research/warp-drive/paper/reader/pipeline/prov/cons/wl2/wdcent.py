"""W-DEC: PORT-B's face-table integrands at the CENTRES of the cover cells (degenerate boxes, thin enclosures of point
values), beside the cell enclosures the face tables are built from.  Splits the face tables' excess over sampled values
into (i) the cell enclosure (cell upper bound over the value at the cell's centre) and (ii) what point sampling at the
cover's 24,921 centres finds against the evaluator's 13,320 nodes.  Uses the cached base build (wdnodes.py).

usage: wdcent.py SEED DOM   writes out/wdcent_sSEED_DOM.npz"""
import sys, os, time, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
import wpfrun as WR
import wdproved as WP
import cs3


def main():
    SEED, DOM = int(sys.argv[1]), sys.argv[2]
    T0 = time.time(); C0 = time.process_time()
    st = WR.NodeStub(WR.dump_paths(SEED, DOM)[0])
    MUD = {(1, 'A'): '1e-05'}[(SEED, DOM)]
    lg = open(os.path.join(WR.OUT, 'wdcent_s%d_%s.log' % (SEED, DOM)), 'a')
    def log(s):
        print(s, flush=True); lg.write(s + '\n'); lg.flush()
    os.chdir(WR.PB)
    WR.TK.set_order(3)
    bg = WR.CL.Background(SEED); dom = WR.FC.Domain(DOM)
    cs = WR.ChartStub(st)
    prov, L = WR.aleph_providers(st, cs)
    ro = WR.PH.PLRate(st.sg['g_uu'], st.sg['g_a_o'], -10.0); ri = WR.PH.PLRate(st.sg['g_vv'], st.sg['g_a_i'], 0.5)
    wt = WR.PH.Weight(ro, ri, dom.ustar, 3.5)
    E = WP.build(bg, dom, SEED, DOM, MUD, prov, wt, dict(WP.DEF), log, cache=os.path.join(WR.OUT, 'build_s%d_%s_base.pkl' % (SEED, DOM)))
    bx = E.cover
    ctr = 0.5 * (bx[:, :, 0] + bx[:, :, 1])
    P = np.stack([ctr, ctr], axis=2)
    _, sure = dom.flags(P)
    log('cover %d cells, %d centres provably inside D^kappa' % (len(bx), int(sure.sum())))
    c0 = time.process_time()
    Qc = E.cellbounds(P, tier=True, soft=True)
    log('centres: cellbounds cpu %.0fs, failed %d' % (time.process_time() - c0, int(Qc['fail'].sum())))
    c0 = time.process_time()
    Ic = E.face_terms(P)
    e1, e7 = E._ells(Ic)
    kL = Ic['kdirL']
    b1 = E._br(Ic, kL[0], kL, E.su2, e1); b7 = E._br(Ic, kL[0], kL, E.su2, e7)
    log('centres: face terms and brackets cpu %.0fs' % (time.process_time() - c0))
    used = sorted(int(c) for c in np.unique(E.SEL))
    out = dict(sure=sure, If3=Qc['If3'], Ih3=Qc['Ih3'], If3_cell=E.Qcover['If3'], Ih3_cell=E.Qcover['Ih3'], b1=b1, b7=b7,
               b1_cell=E.b1L2, b7_cell=E.b7L2, K=Ic['K'], K_cell=E.Iface['K'], used=np.array(used), fail=Qc['fail'])
    for c in used:
        v0c = cs3.form_v0w0(Qc, *E.cands[c])[0]; v0x = cs3.form_v0w0(E.Qcover, *E.cands[c])[0]
        out['v0sq_%d' % c] = v0c; out['v0sq_cell_%d' % c] = v0x
        # point-sampled face tables (centres inside D^kappa only) against the cell tables
        m = sure & ~Qc['fail']
        Pm = P[m]
        for nm, v_pt, ft in (('FTf3', v0c ** 2 * Qc['If3'], E.T3['FTf3'][c]), ('FTh3', v0c ** 2 * Qc['Ih3'], E.T3['FTh3'][c]),
                             ('FT1L2', v0c ** 3 * b1, E.T3['FT1L2'][c]), ('FT7L2', v0c ** 3 * b7, E.T3['FT7L2'][c])):
            out['pt_%s_%d' % (nm, c)] = WR.FC.FaceTable(Pm, v_pt[m], E.slabs, E.bgrid).FT
            out['cell_%s_%d' % (nm, c)] = ft
    out['SEL'] = E.SEL; out['slabs'] = E.slabs; out['bgrid'] = E.bgrid
    fn = os.path.join(WR.OUT, 'wdcent_s%d_%s.npz' % (SEED, DOM))
    np.savez_compressed(fn, **out)
    log('DONE wdcent cpu %.0fs wall %.0fs VmHWM %.0f MB -> %s' % (time.process_time() - C0, time.time() - T0, WR.vmhwm_mb(), fn))


if __name__ == '__main__':
    main()
