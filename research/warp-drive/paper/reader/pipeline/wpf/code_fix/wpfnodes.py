"""WPF: the node stage of wpfrun.py alone (the cover, face tables and port, then wpfrun.node_stage; no query).
For (1, D_A), whose wpfrun ran before the node stage existed.  usage: wpfnodes.py SEED DOM [NNODES]
writes out/wpfnodes_sSEED_DOM.json"""
import sys, os, time, json
import numpy as np
import wpfrun as WR


def main():
    SEED, DOM = int(sys.argv[1]), sys.argv[2]
    NN = int(sys.argv[3]) if len(sys.argv) > 3 else 1000
    T0 = time.time(); C0 = time.process_time()
    st = WR.NodeStub(WR.dump_paths(SEED, DOM)[0])
    MUD = {(1, 'A'): '1e-05', (2, 'A'): '3e-05', (1, 'S'): '1e-06', (2, 'S'): '3e-06'}[(SEED, DOM)]
    assert abs(float(MUD) / st.mu - 1) < 1e-12
    lg = open(os.path.join(WR.OUT, 'wpfnodes_s%d_%s.log' % (SEED, DOM)), 'a')
    def log(s):
        print(s, flush=True); lg.write(s + '\n'); lg.flush()
    os.chdir(WR.PB)
    WR.TK.set_order(3)
    bg = WR.CL.Background(SEED); dom = WR.FC.Domain(DOM)
    cs = WR.ChartStub(st)
    prov, L = WR.aleph_providers(st, cs)
    ro = WR.PH.PLRate(st.sg['g_uu'], st.sg['g_a_o'], -10.0); ri = WR.PH.PLRate(st.sg['g_vv'], st.sg['g_a_i'], 0.5)
    wt = WR.PH.Weight(ro, ri, dom.ustar if DOM == 'A' else -1.1, 3.5)
    if DOM == 'S': wt.us = WR.PH._fr(dom.US_HI)
    E = WR.EntryAleph(bg, dom, (64, 32, 8), SEED, MUD, WR.CASES[(SEED, DOM)][3], prov, 'sup_s%d_S_o2.npz' % SEED, h='2e-4', rule='C', Z0=6.7,
                      y0h_frac=WR.YF[(SEED, DOM)], phi_sup=lambda a_, b_: wt.sup_arr(a_, b_), nref=12, rtol=0.02,
                      max_cells=60000, log=log)
    log('EntryAleph built: %d cover cells, %.0fs wall' % (len(E.cover), time.time() - T0))
    E.port(log)
    res = dict(case=[SEED, DOM], mu=MUD, s1=prov['s1'].up(), HMAX=st.scal('w_HMAX'), cover_cells=len(E.cover))
    res['nodes'], pick = WR.node_stage(E, st, cs, dom, NN, log)
    res['wall_s'] = time.time() - T0; res['cpu_s'] = time.process_time() - C0; res['VmHWM_MB'] = WR.vmhwm_mb()
    json.dump(res, open(os.path.join(WR.OUT, 'wpfnodes_s%d_%s.json' % (SEED, DOM)), 'w'), indent=1, default=float)
    log('node stage: %s' % json.dumps(res['nodes']))
    log('DONE (%d, %s) cpu %.0fs wall %.0fs VmHWM %.0f MB' % (SEED, DOM, res['cpu_s'], res['wall_s'], res['VmHWM_MB']))


if __name__ == '__main__':
    main()
